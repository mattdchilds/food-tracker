"""Keep a copy of the phone's meal library and weigh-ins on this PC (:8781).

    python tools/pc-copy/serve.py                                  127.0.0.1:8781
    tailscale serve --bg --https=8445 http://127.0.0.1:8781        the phone's way in
    setup.cmd                                                      both, now and at every start of Windows

The app (docs/index.html, "Copy on the PC") posts what 📚 Library → Export would write, and asks for it back
on a phone that has no library of its own.

    GET  /copy      {ok, saved, lib}     the newest copy that can be read; lib is null when there is none yet
    POST /copy      the library          {ok, saved}
    GET  /status    {ok, app, saved}     no data in it
    any address opened in a browser      a page that says when it last copied and what to do on the phone, no data in it

data/ (gitignored: this repo is public) holds the newest copy and, under days/, up to KEEP older ones: the last of
each earlier day, and any that the next save would have replaced with fewer foods and weigh-ins. tailnet.json: see Owner.

Who gets data: only pages from the app's own address, and through `tailscale serve` only Matthew's own login
(it names the caller in Tailscale-User-Login; the header cannot be sent from outside through it).
"""
import argparse
import datetime
import json
import os
import subprocess
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
ORIGIN = 'https://mattdchilds.github.io'
APP_ONLY = 'Only the meal planner is answered'
PAGE = """<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Meal library copy</title>
<style>:root{color-scheme:light dark}body{font:17px/1.5 system-ui;max-width:32em;margin:2em auto;padding:0 1em}</style>
<h1>The PC side works</h1><p>%s</p><p>Nothing needs doing on this page.</p></html>"""
TO_DO = """Nothing has been sent to it yet. Open Meal Planner on your phone and tap 📚 Library (swipe the row of buttons at
the top to find it), then tick <b>Keep a copy on my PC</b>. If Chrome asks about devices on your local network, allow it."""
POST_MAX = 4 << 20
KEEP = 60
LOCAL = ('localhost', '127.0.0.1')
PROXIED = ('X-Forwarded-For', 'X-Forwarded-Host', 'X-Forwarded-Proto', 'Tailscale-User-Login', 'Tailscale-User-Name')
MU = threading.Lock()


class Owner:
    """Who may ask from another device: `who` is (this PC's Tailscale name, its owner's login), (None, None) until
    Tailscale has said it once. Its command takes 4 to over 30 s on a full PC and the phone gives up after 15, so no
    request waits for it: the last answer is kept in a file and asked for again beside the requests."""
    def __init__(self, folder):
        self.path = os.path.join(folder, 'tailnet.json')
        self.mu = threading.Lock()              # held while tailscale is being asked
        self.at = 0.0
        try:
            with open(self.path, encoding='utf-8') as f:
                name, login = json.load(f)
            self.who = (name, login)
        except (OSError, ValueError, TypeError):
            self.who = (None, None)

    def ask(self):
        """At the start, and at a request while it is not known: 30 s apart, one at a time."""
        if time.time() - self.at > 30 and self.mu.acquire(blocking=False):
            threading.Thread(target=self.learn, daemon=True).start()

    def learn(self):
        try:
            s = json.loads(subprocess.run(['tailscale', 'status', '--json'], capture_output=True, timeout=60).stdout)
            who = (s['Self']['DNSName'].rstrip('.').lower(), s['User'][str(s['Self']['UserID'])]['LoginName'].lower())
            if all(who) and who != self.who:
                self.who = who
                os.makedirs(os.path.dirname(self.path), exist_ok=True)
                with open(self.path + '.tmp', 'w', encoding='utf-8') as f:
                    json.dump(who, f)
                os.replace(self.path + '.tmp', self.path)
        except Exception:                       # noqa: BLE001 - no tailscale, or signed out: what was known stays
            pass
        finally:
            self.at = time.time()
            self.mu.release()


def size(lib):
    """The fewer of these a save holds than the one before, the likelier it came from the wrong browser."""
    body = (lib or {}).get('body')
    return len((lib or {}).get('custom') or []) + len((body if isinstance(body, dict) else {}).get('weights') or [])


class Store:
    def __init__(self, folder):
        self.folder = folder
        self.path = os.path.join(folder, 'food-library-copy.json')

    def saved(self):
        try:
            return int(os.path.getmtime(self.path) * 1000)
        except OSError:
            return None

    def load(self, path):
        """The library in that file; None: no file, or a crash of the PC left it damaged."""
        try:
            with open(path, encoding='utf-8') as f:
                lib = json.load(f)
        except (FileNotFoundError, ValueError):
            return None
        return lib if isinstance(lib, dict) else None

    def newest(self):
        """(the library, when it was saved): the copy, or the newest of the older ones when that is gone or damaged."""
        days = os.path.join(self.folder, 'days')
        older = [os.path.join(days, n) for n in os.listdir(days)] if os.path.isdir(days) else []
        for path in [self.path] + sorted(older, key=os.path.getmtime, reverse=True):
            lib = self.load(path)
            if lib:
                return lib, int(os.path.getmtime(path) * 1000)
        return None, None

    def write(self, lib):
        text = json.dumps(lib, ensure_ascii=False, indent=1)
        with MU:
            days = os.path.join(self.folder, 'days')
            os.makedirs(days, exist_ok=True)
            tmp = self.path + '.tmp'
            with open(tmp, 'w', encoding='utf-8') as f:
                f.write(text)
                f.flush()
                os.fsync(f.fileno())
            old = self.load(self.path)          # a damaged one is not worth keeping
            if old:
                at = datetime.datetime.fromtimestamp(self.saved() / 1000)
                name = None
                if at.date() != datetime.date.today():
                    name = 'food-library-%s.json' % at.date()
                elif size(lib) < size(old):
                    name = 'food-library-%s.json' % at.strftime('%Y-%m-%d-%H%M%S')
                if name:
                    os.replace(self.path, os.path.join(days, name))
                    for gone in sorted(os.listdir(days))[:-KEEP]:
                        os.remove(os.path.join(days, gone))
            os.replace(tmp, self.path)
        return self.saved()


class Handler(BaseHTTPRequestHandler):
    timeout = 30

    def log_message(self, *a):
        pass

    def refuse(self):
        """Why this request is not answered, or None."""
        host = (self.headers.get('Host') or '').rsplit(':', 1)[0].lower()
        if host not in LOCAL or any(self.headers.get(h) for h in PROXIED):
            name, login = self.server.owner.who
            if not login:
                self.server.owner.ask()
            if not login or host != name or (self.headers.get('Tailscale-User-Login') or '').strip().lower() != login:
                return 'Only Matthew’s own devices are answered'
        if self.headers.get('Origin') != self.server.origin and urlparse(self.path).path != '/status':
            return APP_ONLY
        return None

    def send(self, code, obj=None, page=None):
        body = b'' if obj is None else json.dumps(obj).encode('utf-8')
        if page:
            body = page.encode('utf-8')
        try:
            self.send_response(code)
            if self.headers.get('Origin') == self.server.origin:
                self.send_header('Access-Control-Allow-Origin', self.server.origin)
                self.send_header('Access-Control-Allow-Methods', 'GET, POST')
                self.send_header('Access-Control-Allow-Headers', 'Content-Type')
                self.send_header('Access-Control-Allow-Private-Network', 'true')
                self.send_header('Access-Control-Max-Age', '600')
            self.send_header('Vary', 'Origin')
            self.send_header('Content-Type', '%s; charset=utf-8' % ('text/html' if page else 'application/json'))
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.end_headers()
            self.wfile.write(body)
        except (ConnectionAbortedError, ConnectionResetError, BrokenPipeError):
            pass

    def do_OPTIONS(self):
        self.send(403 if self.refuse() else 204)

    def do_GET(self):
        why, path = self.refuse(), urlparse(self.path).path
        if why == APP_ONLY and self.headers.get('Sec-Fetch-Mode') == 'navigate':      # the link that setup.cmd prints
            at = self.server.store.saved()
            return self.send(200, page=PAGE % ('Your meal library was last copied %s.' % datetime.datetime.fromtimestamp(
                at / 1000).strftime('%b %d, %Y, %I:%M %p') if at else TO_DO))
        if why:
            return self.send(403, {'ok': False, 'error': why})
        store = self.server.store
        if path == '/status':
            return self.send(200, {'ok': True, 'app': 'meals-pc-copy', 'saved': store.saved()})
        if path == '/copy':
            try:
                lib, saved = store.newest()
                return self.send(200, {'ok': True, 'saved': saved, 'lib': lib})
            except OSError:
                return self.send(500, {'ok': False, 'error': 'The copy on the PC could not be read'})
        return self.send(404, {'ok': False, 'error': 'not found'})

    def do_POST(self):
        try:
            n = int(self.headers.get('Content-Length') or 0)
        except ValueError:
            n = -1
        raw = self.rfile.read(n) if 0 < n <= POST_MAX else b''
        why = self.refuse()
        if why:
            return self.send(403, {'ok': False, 'error': why})
        if urlparse(self.path).path != '/copy':
            return self.send(404, {'ok': False, 'error': 'not found'})
        try:
            lib = json.loads(raw.decode('utf-8'))
        except (ValueError, RecursionError):
            lib = None
        if not isinstance(lib, dict) or not isinstance(lib.get('goals'), list) or not isinstance(lib.get('custom'), list):
            return self.send(400, {'ok': False, 'error': 'That is not a meal library'})
        try:
            return self.send(200, {'ok': True, 'saved': self.server.store.write(lib)})
        except OSError as e:
            return self.send(500, {'ok': False, 'error': 'Not saved on the PC (%s)' % type(e).__name__})


class Server(ThreadingHTTPServer):
    allow_reuse_address = False                 # on Windows, reuse would let a second launch share the port
    daemon_threads = True


def make(port, folder, origin=ORIGIN):
    srv = Server(('127.0.0.1', port), Handler)
    srv.store, srv.origin, srv.owner = Store(folder), origin, Owner(folder)
    srv.owner.ask()
    return srv


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description='Keep a copy of the meal library on this PC.')
    ap.add_argument('--port', type=int, default=8781)
    ap.add_argument('--data', default=os.path.join(HERE, 'data'))
    ap.add_argument('--origin', default=ORIGIN, help='the page that is answered (for a test)')
    a = ap.parse_args()
    s = make(a.port, a.data, a.origin)
    print('meal library copy -> http://localhost:%d/status   data in %s' % (a.port, a.data), flush=True)
    s.serve_forever()
