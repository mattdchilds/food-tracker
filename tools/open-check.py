"""Opening the app on the network a phone has: sw.js in a hidden browser, against a server here that can be
slow, stall or break off halfway, answer with an error page, be off, or hold a new version.

    python tools/open-check.py [--docs docs]
"""
import argparse
import os
import re
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
APP = '/meals/'                  # a folder of the site, as on GitHub Pages
TYPES = {'html': 'text/html; charset=utf-8', 'js': 'text/javascript', 'png': 'image/png', 'webmanifest': 'application/manifest+json'}
ALIVE = "() => typeof render === 'function' && document.querySelectorAll('#foods [data-food]').length > 5 && document.querySelector('meta[name=build]')?.content"


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--docs', default=os.path.join(HERE, '..', 'docs'))
    docs = a.parse_args().docs
    sys.stdout.reconfigure(encoding='utf-8')
    from playwright.sync_api import sync_playwright
    now = {'build': 1, 'net': 'ok', 'broken': '', 'keep': 'no-cache'}
    wrong, count = [], [0]

    class Site(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def do_GET(self):
            net, path = now['net'], self.path.split('?')[0]
            self.close_connection = True
            if net == 'off':
                return
            status, name = 200, path[len(APP):] or 'index.html'
            if path == APP + 'other.html':
                body = b'<title>other</title>another page'
            else:
                try:
                    body = open(os.path.join(docs, *name.split('/')), 'rb').read()
                except OSError:
                    status, body = 404, b'no such file'
            if name == 'index.html':
                body = body.replace(b'<head>', b'<head><meta name="build" content="%d">' % now['build'], 1)
            if name == 'sw.js':
                body = re.sub(rb"CACHE_VERSION = '[^']*'", b"CACHE_VERSION = 'test%d'" % now['build'], body)
            if net == 'error' or name == now['broken']:
                status, body = 503, b'<title>503</title>the site is down'
            if net == 'slow':
                time.sleep(6)
            try:
                self.send_response(status)
                self.send_header('Content-Type', TYPES.get(name.rsplit('.', 1)[-1], 'text/plain'))
                self.send_header('Content-Length', str(len(body)))
                self.send_header('Cache-Control', now['keep'])
                self.end_headers()
                if net in ('stall', 'cut'):
                    self.wfile.write(body[:len(body) // 2])
                    self.wfile.flush()
                    time.sleep(8 if net == 'stall' else .2)
                    if net == 'cut':
                        return
                    body = body[len(body) // 2:]
                self.wfile.write(body)
            except OSError:
                pass             # the browser went away

    site = ThreadingHTTPServer(('127.0.0.1', 0), Site)
    site.daemon_threads = True
    threading.Thread(target=site.serve_forever, daemon=True).start()
    url = 'http://127.0.0.1:%d%s' % (site.server_port, APP)

    def check(what, got, want=True):
        count[0] += 1
        if got != want:
            wrong.append('%s: %r, not %r' % (what, got, want))

    with sync_playwright() as p:
        b = p.chromium.launch(channel='chromium')
        c = b.new_context(viewport={'width': 412, 'height': 840})

        def opened(net, secs=5.0, at=''):
            """Opens the app in a new window: the build that came alive within secs, or None."""
            now['net'] = net
            g = c.new_page()
            end, got = time.time() + secs, None
            try:
                g.goto(url + at, wait_until='commit', timeout=secs * 1000)
                while not got and time.time() < end:
                    got = g.evaluate(ALIVE)
                    g.wait_for_timeout(50)
            except Exception as e:
                got = got or 'no page: ' + str(e).split('\n')[0][:80]
            g.close()
            return got or None

        def ready(build):
            """Waits until the service worker of that build has taken over, with only its own cache left."""
            now['net'] = 'ok'
            g = c.new_page()
            g.goto(url)
            got = g.evaluate("""async want => {
              const reg = await navigator.serviceWorker.ready;
              await reg.update().catch(() => {});
              for (let i = 0; i < 150; i++) {
                const ours = (await caches.keys()).filter(k => k.startsWith('meal-planner-'));
                if (reg.active?.state === 'activated' && ours.join() === want) return true;
                await new Promise(r => setTimeout(r, 100));
              }
              return (await caches.keys()).join(); }""", 'meal-planner-test%d' % build)
            g.close()
            return got

        g = c.new_page()         # another app of the site has a cache too
        g.goto(url + 'other.html')
        g.evaluate("async () => { await (await caches.open('other-app-v1')).put('/x', new Response('x')); }")
        g.close()
        check('the first opening', opened('ok', 15), '1')
        check('it is kept for later', ready(1))
        for net, name in (('off', 'without network'), ('slow', 'on a slow network'), ('error', 'with the site down'),
                          ('stall', 'when the page stalls halfway'), ('cut', 'when the connection breaks off halfway')):
            check('opening ' + name, opened(net), '1')
            check('after that, without network', opened('off'), '1')
        check('opening by index.html, without network', opened('off', at='index.html?x=1'), '1')

        g = c.new_page()         # a page that is not the app: shown, and never in the app's place
        now['net'] = 'ok'
        g.goto(url + 'other.html')
        check('another page of the site', g.title(), 'other')
        g.close()
        check('the app after another page', opened('off'), '1')

        now['build'] = 2
        check('a new version, at once on a good network', opened('ok'), '2')
        check('its service worker takes over', ready(2))
        check('the new version without network', opened('off'), '2')

        now.update(build=3, broken='icons/icon-512.png')
        check('a new version with a file missing', opened('ok'), '3')
        check('after that, without network', opened('off') in ('2', '3'))
        now['broken'] = ''
        check('it is whole the next time', ready(3))

        now['build'] = 4         # it comes too slowly to be waited for, and opens the next time
        g = c.new_page()
        now['net'] = 'slow'
        g.goto(url, wait_until='commit')
        g.wait_for_timeout(7500)
        g.close()
        check('what came slowly opens the next time', opened('off'), '4')

        now.update(build=5, keep='max-age=600')
        opened('ok')
        check('a version the browser may hold ten minutes', ready(5))
        now['build'] = 6
        opened('ok')
        check('an update within those ten minutes', ready(6))
        check('and not the old page once more', opened('off'), '6')

        g = c.new_page()
        now['net'] = 'ok'
        g.goto(url + 'other.html')
        check("the other app's cache is left alone", g.evaluate("async () => !!(await (await caches.open('other-app-v1')).match('/x'))"))
        print('open-check: %d things tried, %d wrong' % (count[0], len(wrong)))
        for w in wrong:
            print('  ' + w)
        sys.stdout.flush()
        os._exit(1 if wrong else 0)


main()
