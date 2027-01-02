"""Two devices on one day, with the planner at work on both: do they agree, on the fewest steps, with every tap in it once?

    python tools/pc-copy/both-check.py [SEED [SECONDS [PAGE]]]

A phone and a wide window, each a hidden browser, against serve.py in a folder of its own (his copy is only read, for his foods; nothing
leaves the PC). Both tap, loosen, take off, skip, change foods and goals, stop planning and end days at random, now and then out of
reach, unheard or closed. Then, at rest: the same on both, cards and their +N too, equal to the taps counted beside it, no save while nobody
touches it, and the steps held are the fewest. check.py tries the sharing much harder, without the planner. Two seeds at a time.
"""
import importlib.util
import json
import os
import random
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from collections import Counter

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import serve                                                    # noqa: E402
from check import ALL, SETTLE                                   # noqa: E402

spec = importlib.util.spec_from_file_location('plan_check', os.path.join(HERE, '..', 'plan-check.py'))
plan = importlib.util.module_from_spec(spec)
spec.loader.exec_module(plan)
PAGE, COPY = plan.PAGE, plan.COPY
sys.stdout.reconfigure(encoding='utf-8')
URL = serve.ORIGIN + '/food-tracker/'
BOOK = r"""
window.__book = JSON.parse(localStorage.getItem('test-book') || '{"add":{},"taps":0,"asked":0,"adds":0}');
{ const keep = () => localStorage.setItem('test-book', JSON.stringify(__book)), n = (id, d) => { id = S.dayDate + ' ' + id; __book.add[id] = (__book.add[id] || 0) + d; keep(); };
  const add = forceAddServing, count = countWaiting, off = removeServing, ask = openRelaxDialog, tap = tapFood;
  forceAddServing = id => { __book.adds++; n(id, 1); add(id); };
  removeServing = id => { if (servingsOf(id)) n(id, -1); off(id); };
  countWaiting = () => {                                // a day that ends under a waiting tap: what it adds, and what a dialog still asked
    const was = {...S.servings}, all = _waiting.length; count(); let k = 0;
    for (const id in S.servings) { const d = servingsOf(id) - (was[id] || 0); if (d) { k += d; n(id, d); } }
    __book.adds += k; __book.asked += all - k; if (all) keep(); };
  if (ACT.less === off) ACT.less = removeServing;
  tapFood = id => { tap(id); if (dialogOpen() && _asking === id) { __book.asked++; keep(); } };
}
window.__least = () => new Promise(done => {
  let m = null;
  if (!hasEaten() || S.trackingMode) return done(null);
  const w = spawnWorker(e => { if (e.data.finished) done(m ? m.total : -1); else if (e.data.steps) m = e.data; }, e => done('error ' + e));
  w.postMessage({...pushQuestion([null], goalsWithRungs()), budgetMs: Infinity});
});
0;
"""
seed, secs = int(sys.argv[1]), float(sys.argv[2]) if len(sys.argv) > 2 else 35
rng, found, did, trail = random.Random(seed), {}, Counter(), []

def fault(what, more=''):
    did['faults'] += 1
    found.setdefault(what, [0, list(trail), str(more)[:1500]])[0] += 1

from playwright.sync_api import sync_playwright
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as data, sync_playwright() as p:
    os.makedirs(os.path.join(data, 'days'), exist_ok=True)
    srv = serve.make(0, data)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, args=(.05,), daemon=True).start()
    html = open(sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, '..', '..', 'docs', 'index.html'), encoding='utf-8').read()
    assert html.count('\nloadState();\n') == 1
    html = html.replace('\nloadState();\n', '\n' + BOOK + '\nloadState();\n')     # from the first moment: a tap left waiting may count at once
    b = p.chromium.launch()
    nets, dev, sent = ['on', 'on'], [], [0]

    def post(q):
        a = urllib.request.Request('http://127.0.0.1:%d/copy%s' % (port, '?' + q.url.split('?')[1] if '?' in q.url else ''), q.post_data_buffer, {'Origin': serve.ORIGIN}, method=q.method)
        try:
            with urllib.request.urlopen(a, timeout=10) as r: return r.status, r.read()
        except urllib.error.HTTPError as e: return e.code, e.read()

    def route(i):
        def hand(r):
            q = r.request
            if q.url == URL: return r.fulfill(body=html, content_type='text/html; charset=utf-8')
            if ':8445/copy' not in q.url or nets[i] == 'off': return r.abort()
            code, body = post(q)
            if q.method == 'POST': sent[0] += 1; did['saves'] += 1; did['another first'] += b'"taken"' not in body
            if code != 200: fault('refused', body)
            if nets[i] == 'deaf': did['unheard'] += 1; return r.abort()
            r.fulfill(status=code, body=body, headers={'Content-Type': 'application/json', 'Access-Control-Allow-Origin': serve.ORIGIN})
        return hand
    for i, (w, h) in enumerate([(412, 840), (1600, 900)]):
        c = b.new_context(viewport={'width': w, 'height': h}, service_workers='block')
        c.route('**/*', route(i))
        c.add_init_script("localStorage.getItem('mpv7_pcCopy') ?? localStorage.setItem('mpv7_pcCopy', '\"off\"')")     # switched on below
        pg = c.new_page()
        pg.on('pageerror', lambda e, i=i: fault('error on %d: %s' % (i, str(e)[:200])))
        pg.on('dialog', lambda d: d.accept())
        pg.goto(URL); pg.evaluate(PAGE)
        dev.append(pg)
    lib = json.load(open(COPY, encoding='utf-8')) if os.path.exists(COPY) else dev[0].evaluate('libraryData()')

    def rest():
        for t in range(12):
            was = sent[0]
            for pg in dev:
                if not pg.evaluate('__settle()'): fault('never settles', pg.evaluate("[_computing,_incComputing,!!_restrictWorker,!!_pushWorker,!!_fewest,_waiting.length]"))
                pg.evaluate(SETTLE)
            if sent[0] == was and t:
                did['rounds to rest %d' % t] += 1
                return True
        fault('the two never come to rest')
    def close(i):
        n = dev[i].evaluate("() => { sendPcCopy(); return _waiting.length; }")
        trail.append('%d closed and opened, %d taps waiting' % (i, n)); did['reload'] += 1; did['closed under a waiting tap'] += n > 0
        dev[i].reload(); dev[i].evaluate(PAGE)
    for pg in dev: pg.evaluate('() => setPcCopy(true)')
    start = time.time()
    while time.time() - start < secs:
        for i in (0, 1): nets[i] = 'on'
        for pg in dev: pg.evaluate('closeModal()')
        rest()
        ids = dev[0].evaluate('allFoods().filter(f => !isTemp(f)).map(f => f.id)')     # one of yesterday's temporary foods is gone today
        day = {'cal': rng.randrange(1500, 2600, 10), 'range': rng.choice([25, 75, 75, 150]), 'meals': rng.random() < .3, 'edges': rng.random() < .5,
               'off': rng.sample(['sugar', 'fiber', 'satfat', 'sodium'], rng.choice([0, 0, 1, 2])),
               'foods': {i: rng.uniform(.7, 1.4) for i in ids}, 'most': {i: rng.choice([1, 2, 2, 3]) for i in ids}}
        trail[:] = ['%d ± %d, off %s' % (day['cal'], day['range'], day['off'])]
        dev[0].evaluate('([l, d]) => __day(l, d)', [lib, day])
        rest()
        first = dev[0].evaluate('S.dayDate')
        for pg in dev: pg.evaluate("() => { __book = {add: {}, taps: 0, asked: 0, adds: 0}; localStorage.setItem('test-book', JSON.stringify(__book)); }")
        taps = [0, 0]
        did['days'] += 1
        for part in range(rng.choice([2, 3, 4])):
            for _ in range(rng.randrange(4, 16)):
                i = rng.randrange(2); pg = dev[i]; r = rng.random()
                if r < .5 and rng.random() < .35: r = rng.uniform(.77, .91)
                if r < .5:
                    calm = rng.random() < .5
                    if calm: pg.evaluate('__settle()')
                    look = pg.evaluate('__look()')
                    if look['dialog']: pg.evaluate('closeModal()')
                    cards = [c for c in look['cards'] if not c['skip'] and (c['fits'] and not c['full'] or rng.random() < .15)]
                    if not cards: continue
                    c = rng.choice(cards)
                    trail.append('%d%s taps %s %s' % (i, '' if calm else ' at once', c['name'] + ' ' + c['id'][-5:], c['push']))
                    taps[i] += 1
                    pg.evaluate("id => document.querySelector(`[data-food='${CSS.escape(id)}']`).click()", c['id'])
                    did['taps'] += 1
                    if rng.random() < .25: close(i)
                    elif rng.random() < .5: pg.evaluate('__settle()')
                elif r < .6:
                    n = pg.evaluate("""() => { const a = document.getElementById('btn-relax-add'); if (!dialogOpen() || !a || a.disabled) return false; a.click(); return true; }""")
                    if n: trail.append('%d loosens and adds' % i); did['loosened'] += 1
                elif r < .68:
                    mine = [f for k, f in enumerate(ids) if k % 2 == i]
                    x = pg.evaluate("ids => { const id = ids.find(x => servingsOf(x)); if (id) document.querySelector(`#plate [data-act=less][data-id='${CSS.escape(id)}']`).click(); return id; }", mine)
                    if x: trail.append('%d one off %s' % (i, x)); did['off'] += 1
                elif r < .73:
                    x = rng.choice(ids); trail.append('%d skips %s' % (i, x))
                    pg.evaluate("id => { toggleExclude(id); }", x)
                elif r < .77:
                    x = rng.choice([0, 150, 400]); trail.append('%d exercise %d' % (i, x))
                    pg.evaluate("v => { const e = document.getElementById('ex-input'); e.value = v; e.dispatchEvent(new Event('input', {bubbles: true})); e.dispatchEvent(new Event('change', {bubbles: true})); }", x)
                elif r < .81:
                    x = rng.choice(ids); n = rng.randrange(50, 600); trail.append('%d %s is %d cal' % (i, x, n))
                    pg.evaluate("([id, n]) => { patchFood(id, f => ({...f, cal: n})); dayChanged(); }", [x, n])
                elif r < .83:
                    trail.append('%d tracks or plans' % i); did['tracking'] += 1
                    pg.evaluate("() => { if (S.skipDay) ACT.track(); else if (S.trackingMode) ACT.plan(); else { enterTrackingMode(); render(); } }")
                elif r < .85:
                    n = 'tmp%d' % rng.randrange(10**9); trail.append('%d temp %s, eaten' % (i, n)); did['temp'] += 1
                    pg.evaluate("([n, c]) => { S.temp.push({id: n, name: n, cal: c, extras: {}, category: S.categories[0].id}); S.trackingMode ? forceAddServing(n) : dayChanged(); }", [n, rng.randrange(50, 700)])
                elif r < .855:
                    trail.append('%d skips the day or takes it back' % i); did['skip day'] += 1
                    pg.evaluate('() => toggleSkipDay(todayStr())')
                elif r < .865:
                    x = rng.choice(ids); trail.append('%d to buy %s' % (i, x)); did['buy'] += 1
                    pg.evaluate("id => { if (toBuy(getFoodById(id))) setToBuy([id], false); else setToBuy([id], true); }", x)
                elif r < .88:
                    x = rng.choice(['fiber', 'satfat', 'sodium', 'protein', 'sugar']); f = rng.choice([.6, .8, 1.25, 1.6]); trail.append('%d goal %s times %s' % (i, x, f)); did['goal'] += 1
                    pg.evaluate("([id, f]) => { const g = S.goals.find(g => g.id === id); if (g) { if (g.per) g.rate = +(g.rate * f).toFixed(2); g.threshold = Math.round(g.threshold * f); dayChanged(); } }", [x, f])
                elif r < .89:
                    if pg.evaluate("todayStr() >= addDays(localDateStr(new Date()), %d)" % (serve.AHEAD - 1)): continue    # the server takes no day further ahead
                    trail.append('%d ends the day' % i); did['ended'] += 1
                    pg.evaluate("() => endDayNow()")
                elif r < .91:
                    close(i)
                elif r < .96:
                    nets[i] = rng.choice(['on', 'off', 'deaf']); trail.append('%d %s' % (i, nets[i]))
                else:
                    trail.append('%d looks' % i)
                    pg.evaluate("() => { _pcFailed = 0; sendPcCopy(); }")
                if rng.random() < .3: pg.wait_for_timeout(rng.choice([30, 200, 700, 1300]))
            for i, pg in enumerate(dev):
                nets[i] = 'on'
                pg.evaluate('__settle()')
                if rng.random() < .5: pg.evaluate("() => { const a = document.getElementById('btn-relax-add'); if (dialogOpen() && a && !a.disabled) a.click(); }")
                pg.evaluate('dialogOpen() && closeModal()')
            trail.append('-- rest')
            rest(); did['rests'] += 1
            for i, pg in enumerate(dev):
                if pg.evaluate('dialogOpen()'): did['asked late'] += 1; pg.evaluate('closeModal()')
            rest()
            A, B = [pg.evaluate(ALL) for pg in dev]
            for k in A:
                if A[k] != B.get(k): fault('not the same on both: ' + k, '%s\n %s' % (json.dumps(A[k])[:600], json.dumps(B.get(k))[:600]))
            books = [pg.evaluate('__book') for pg in dev]
            want = Counter()
            for x in books:
                for f, n in x['add'].items(): want[f] += n
            want = {f: n for f, n in want.items() if n}
            is_ = {d + ' ' + f: n for d, l in [(A['day']['date'], A['day'])] + list(A['hist'].items()) for f, n in l['servings'].items() if n and d >= first}
            if is_ != want: fault('the plate is not what was tapped', 'is %s want %s' % (is_, want))
            for i, x in enumerate(books):
                if x['adds'] < taps[i] - x['asked']: fault('a tap went nowhere', '%d: %s taps %d' % (i, x, taps[i]))
            score = [pg.evaluate('totalSteps(S.relaxSteps)') for pg in dev]
            if A['day'].get('skipDay') and (not A['day']['trackingMode'] or score[0]): fault('a day not tracked is still planned', A['day'])
            least = dev[0].evaluate('__least()')
            did['scored %s' % ('stuck' if least == -1 else 'some' if score[0] else '0')] += 1
            if least not in (None, -1) and score[0] != least: fault('not the fewest steps', '%s least %s, held %s' % (score, least, A['day']['relaxSteps']))
            c0, c1 = [pg.evaluate("() => { const l = __look(); return [l.cards.map(c => c.id + (c.fits ? ' fits' : ' ' + c.push)).sort(), l.banner, l.met]; }") for pg in dev]
            if c0 != c1: fault('the cards differ', [x for x in zip(c0[0], c1[0]) if x[0] != x[1]][:6] + [c0[1:], c1[1:]])
    print('seed %d: %s' % (seed, ', '.join('%s %d' % x for x in did.items())))
    for what, (n, how, more) in found.items():
        print('\n* %s (%d times)  %s' % (what, n, more))
        for h in how: print('    ' + h)
    sys.stdout.flush(); os._exit(1 if found else 0)
