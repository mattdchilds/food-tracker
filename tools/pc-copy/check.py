"""Does the copy on the PC hold what the phone holds, and does a wiped phone get all of it back?

    python tools/pc-copy/check.py

The app in a hidden browser against serve.py itself, on a port and in a folder of its own: his copy and his server are not touched,
nothing leaves the PC. Not in it: Tailscale, and Chrome's question about devices on the network. Made-up foods only.
"""
import json
import os
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import serve                                                    # noqa: E402

PAGE = serve.ORIGIN + '/food-tracker/'
FILL = """() => {
  for (let i = 1; i <= 12; i++) S.custom.push({id: 'c' + i, name: 'Food "' + i + '" é <b>', cal: 100 + i * 20, extras: {protein: i}});
  S.custom[3].archived = true; S.custom[4].archived = 'shop';
  patchFood(allFoods()[0].id, () => ({name: 'Renamed', cal: 333}));
  Object.assign(S.body, {on: true, heightIn: 70, age: 40, rate: .8});
  for (let i = 20; i > 0; i -= 4) logWeight(addDays(todayStr(), -i), 180 - i / 10);
  for (let i = 1; i < 30; i++) Object.assign(HIST, normHist({[addDays(todayStr(), -i)]: {servings: {c1: 2, c2: 3}, exCals: i * 10, completionPct: 1, relaxScore: i % 4, calGoal: 2000}}));
  LS.set(lk('hist'), HIST); syncBodyDays(); LS.set(lk('week_reset'), addDays(todayStr(), -5));
  applyAutoGoal(true); dayChanged(); }"""
LIB = '() => JSON.parse(JSON.stringify(libraryData()))'
WEEK = "() => [weekRelaxDays(), weekRelaxAvg(), S.goals.find(g => g.id === 'cal').goal]"
SEND = 'async () => { _pcSent = null; await sendPcCopy(); }'
wrong = 0


def same(what, is_, should=True):
    global wrong
    wrong += is_ != should
    print(('ok     ' if is_ == should else 'WRONG  ') + what + ('' if is_ == should else '\n       is     %.300s\n       should %.300s' % (is_, should)))


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    from playwright.sync_api import sync_playwright
    with open(os.path.join(HERE, '..', '..', 'docs', 'index.html'), encoding='utf-8') as f:
        html = f.read()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as data, sync_playwright() as p:
        kept, days = os.path.join(data, 'food-library-copy.json'), os.path.join(data, 'days')
        srv, port = None, 0

        def up():
            nonlocal srv, port
            srv = serve.make(port, data)
            port = srv.server_address[1]
            threading.Thread(target=srv.serve_forever, args=(.05,), daemon=True).start()

        def down():
            srv.shutdown()
            srv.server_close()

        def hand(r):
            q = r.request
            if q.url == PAGE:
                return r.fulfill(body=html, content_type='text/html; charset=utf-8')
            if ':8445/copy' not in q.url:
                return r.abort()
            ask = urllib.request.Request('http://127.0.0.1:%d/copy' % port, q.post_data_buffer, {'Origin': serve.ORIGIN}, method=q.method)
            try:
                with urllib.request.urlopen(ask, timeout=10) as a:
                    code, body = a.status, a.read()
            except urllib.error.HTTPError as e:
                code, body = e.code, e.read()
            except OSError:
                return r.abort()
            r.fulfill(status=code, body=body, headers={'Content-Type': 'application/json', 'Access-Control-Allow-Origin': serve.ORIGIN})

        browser = p.chromium.launch()

        def phone():
            c = browser.new_context(viewport={'width': 412, 'height': 840}, service_workers='block')
            c.add_init_script('window.Worker = class { postMessage() {} terminate() {} };')      # no planner
            c.route('**/*', hand)
            pg = c.new_page()
            pg.on('pageerror', lambda e: same('no error on the page: %s' % e, False))
            pg.goto(PAGE)
            return pg

        def on_pc():
            try:
                with open(kept, encoding='utf-8') as f:
                    return json.load(f)
            except (OSError, ValueError):
                return {}

        def arrives(what, pg):
            for _ in range(60):
                if on_pc() == pg.evaluate(LIB):
                    break
                pg.wait_for_timeout(100)
            same(what, on_pc(), pg.evaluate(LIB))

        def back(what, foods=12):
            pg = phone()
            said = pg.evaluate('() => setPcCopy(true)')
            same(what, [said[:12], pg.evaluate('() => S.custom.length')], ['Brought back', foods])
            return pg

        def cal(n):
            return "() => { patchFood('c1', f => ({...f, cal: %d})); dayChanged(); }" % n

        up()
        a = phone()
        a.evaluate(FILL)
        same('switched on, without a word', a.evaluate('() => setPcCopy(true)'), '')
        arrives('the PC holds what the phone holds', a)
        a.evaluate(cal(777))
        arrives('a change goes by itself', a)
        down()
        a.evaluate(cal(666))
        a.wait_for_timeout(3600)
        same('PC off: the line in Library says that changes wait', 'Newer changes' in a.evaluate('() => pcCopyLine()'))
        up()
        a.evaluate("() => document.dispatchEvent(new Event('visibilitychange'))")
        arrives('they go on the return to the app', a)
        down()
        a.evaluate(cal(555))
        up()
        a.reload()
        arrives('and at the next launch', a)

        want, week = a.evaluate(LIB), a.evaluate(WEEK)
        b = back('a wiped phone gets its foods back')
        got = b.evaluate(LIB)
        for k in want:
            same('  the same as before: ' + k, got.get(k), want[k])
        same('  the same week and calorie target', b.evaluate(WEEK), week)
        b.reload()
        same('  still so after a reload', b.evaluate(LIB), want)
        c = phone()
        c.evaluate('() => { logWeight(addDays(todayStr(), -1), 176); dayChanged(); }')
        c.evaluate('() => setPcCopy(true)')
        same('weighed on the wiped phone first: that one is added', len(c.evaluate(LIB)['body']['weights']), len(want['body']['weights']) + 1)
        d = phone()
        d.evaluate("() => { S.custom.push({id: 'n', name: 'Typed first', cal: 100, extras: {}}); dayChanged(); }")
        d.evaluate('() => setPcCopy(true)')
        aside = [n for n in os.listdir(days)]
        same('a food typed on it first: the PC keeps the full copy aside', [len(on_pc()['custom']), len(aside)], [1, 1])

        a.evaluate(SEND)
        with open(kept, 'wb') as f:
            f.write(b'\0' * 2000)                                # what a hard crash of the PC can leave
        back('the copy is damaged: an older one comes back')
        with open(kept, 'wb') as f:
            f.write(b'\0' * 2000)
        a.evaluate(SEND)
        same('a damaged copy is replaced by the next one sent', len(on_pc().get('custom', [])), 12)
        os.utime(kept, (time.time() - 90000,) * 2)               # yesterday's, so it is put aside first
        real = serve.os.replace

        def cut(src, dst):
            if src.endswith('.tmp'):
                raise OSError('the PC went off here')
            real(src, dst)
        serve.os.replace = cut
        a.evaluate(SEND)
        serve.os.replace = real
        same('cut off in the middle of a save: no copy in place', os.path.exists(kept), False)
        back('  and still a wiped phone gets its foods back')
        print('%d wrong' % wrong)
        sys.stdout.flush()
        down()
    os._exit(1 if wrong else 0)


if __name__ == '__main__':
    main()
