"""Does the copy on the PC hold what the phone holds, does a wiped phone get all of it back, does each browser join by itself without a loss on the phone, and do three devices that
share it end up with the same day, with every tap of each in it once?

    python tools/pc-copy/check.py [SEED [ROUNDS]]

The app in a hidden browser against serve.py itself, on a port and in a folder of its own: his copy and his server are not touched,
nothing leaves the PC. Not in it: Tailscale, and Chrome's question about devices on the network. Made-up foods only.
"""
import json
import os
import random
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
# One at a time put into a sound copy: each would leave the app empty or stop the sharing, so each is refused
DAMAGE = """() => { const out = [], whole = () => JSON.parse(JSON.stringify(shareDoc()));
  const say = (what, hurt) => { const d = whole(); hurt(d); if (isLibrary(d) !== (what === 'nothing')) out.push(what); };
  say('nothing', d => {}); say('tags as text', d => { d.custom[0].vtags = 'a'; }); say('changed tags as text', d => { Object.values(d.overrides)[0].vtags = 'a'; });
  say('no foods', d => { delete d.custom; }); say('no goals', d => { d.goals = null; }); say('no plate', d => { d.day.servings = null; });
  say('skipped as text', d => { d.day.excluded = 'a'; }); say('no temporary foods', d => { d.day.temp = null; }); say('an empty day', d => { d.body.days['2026-01-01'] = null; });
  const odd = whole(); Object.values(odd.hist)[0].servings = null; try { joinDocs(null, whole(), odd); } catch { out.push('a past day without its plate stops the sharing'); }
  const [base, skip, plan] = [whole(), whole(), whole()]; base.day.trackingMode = true; Object.assign(skip.day, {skipDay: 'track', trackingMode: true, relaxSteps: {}}); Object.assign(plan.day, {trackingMode: false, relaxSteps: {cal: 3}});
  for (const last of [true, false]) { const d = joinDocs(base, skip, plan, last).day; if (!d.skipDay || !d.trackingMode || d.relaxSteps.cal) out.push('skipped here, planned again there: the skipped day is planned'); }
  return out; }"""
LIB = '() => JSON.parse(JSON.stringify(libraryData()))'
WEEK = "() => [weekRelaxDays(), weekRelaxAvg(), S.goals.find(g => g.id === 'cal').goal]"
SEND = "async () => { patchFood('c2', f => ({...f, cal: f.cal + 1})); saveState(); await sendPcCopy(); }"
# A clock that can be put forward: the day changes while an app is open, or closed
CLOCK = """{ const D = Date; let add = +(localStorage.getItem('test-days') || 0);
  window.daysOn = n => { add = n; localStorage.setItem('test-days', n); };
  window.Date = class extends D { constructor(...a) { if (a.length) super(...a); else super(D.now() + add * 864e5); } static now() { return D.now() + add * 864e5; } }; }"""
FULL = """left => { const put = n => { try { localStorage.setItem('other-app', 'x'.repeat(n)); return true; } catch { return false; } };
  localStorage.removeItem('other-app'); let has = 0; for (let step = 4 << 20; step > 0; step >>= 1) if (put(has + step)) has += step; put(has - left); }"""
SETTLE = """async () => { for (let i = 0; i < 2; i++) { _pcFailed = 0; await sendPcCopy(); while (_pcBusy) await new Promise(r => setTimeout(r, 20)); } }"""
ALL = """() => { const {at, ...d} = shareDoc(), order = o => Array.isArray(o) ? o.map(order) : o && typeof o === 'object'
  ? Object.fromEntries(Object.keys(o).sort().map(k => [k, order(o[k])])) : o; return order(JSON.parse(JSON.stringify(d))); }"""
wrong = 0
met = {'taken': 0, 'another was first': 0, 'unheard': 0, 'late': 0}


def same(what, is_, should=True):
    global wrong
    wrong += is_ != should
    print(('ok     ' if is_ == should else 'WRONG  ') + what + ('' if is_ == should else '\n       is     %.300s\n       should %.300s' % (is_, should)))


def slow_and_full(phone, back):
    """A save that lands only after the phone gave up on it, and a browser without room for the common copy."""
    net, tap = {'is': 'on'}, "id => { forceAddServing(id); }"
    p, q = phone(net), back('two that share a day', None)
    p.on('dialog', lambda d: d.accept())
    p.evaluate('() => setPcCopy(true)')
    ate = "() => ['c1', 'c2', 'c3'].map(servingsOf)"
    was = p.evaluate(ate)
    net['is'] = 'late'
    p.evaluate(tap, 'c1')
    p.evaluate(SETTLE)
    net['is'] = 'on'
    for pg in (p, q, p):
        pg.evaluate(SETTLE)
    same('a save that arrives late: that food counts once', [p.evaluate(ate), q.evaluate(ate)], [[was[0] + 1, was[1], was[2]]] * 2)

    p.evaluate("""() => { const put = n => { try { localStorage.setItem('other-app', 'x'.repeat(n)); return true; } catch { return false; } };
      let has = 0; for (let step = 4 << 20; step > 100; step >>= 1) if (put(has + step)) has += step;
      put(has - JSON.stringify(shareDoc()).length / 2); }""")
    p.evaluate(tap, 'c2')
    q.evaluate(tap, 'c3')
    for pg in (p, q, p, q):
        pg.evaluate(SETTLE)
    want = [was[0] + 1, was[1] + 1, was[2] + 1]
    same('no room for the common copy: it shares all the same', [p.evaluate(ate), q.evaluate(ate)], [want] * 2)
    p.evaluate("() => render()")
    same('  and does not say that nothing is saved', 'Not saved' in p.evaluate("() => document.getElementById('notices').textContent"), False)
    p.evaluate("() => removeServing('c2')")
    for pg in (p, q):
        pg.evaluate(SETTLE)
    p.reload()
    p.evaluate(tap, 'c3')
    for pg in (p, q):
        pg.evaluate(SETTLE)
    want = [was[0] + 1, was[1], was[2] + 2]
    same('  taken off, closed, opened, tapped', [p.evaluate(ate), q.evaluate(ate)], [want] * 2)

    p.evaluate("() => { localStorage.removeItem('other-app'); daysOn(30); rolloverIfNeeded(); forceAddServing('c1'); }")
    p.evaluate(SETTLE)                                            # refused: its clock is a month ahead
    p.evaluate("() => { daysOn(0); rolloverIfNeeded(); forceAddServing('c2'); }")
    for pg in (p, q):
        pg.evaluate(SETTLE)
    same('a clock put right again: it shares', [q.evaluate("() => servingsOf('c2')"), q.evaluate(ate)], [p.evaluate("() => servingsOf('c2')"), p.evaluate(ate)])
    same('  and nothing is left waiting', 'Newer changes' in p.evaluate('() => pcCopyLine()'), False)


def no_room(phone):
    """A browser without room, closed for good in the middle: what was eaten or taken off stays so. Opened again is a second page on the same storage, as the first would still save."""
    net = {'is': 'on'}
    p, q = phone(net), phone()
    for pg in (p, q):
        pg.on('dialog', lambda d: d.accept())
        pg.evaluate('() => setPcCopy(true)')
    p.evaluate("""() => { S.servings = {}; dayChanged(); }""")
    once, ate = "async () => { _pcFailed = 0; await sendPcCopy(); while (_pcBusy) await new Promise(r => setTimeout(r, 20)); }", "() => ['c1', 'c2', 'c3'].map(servingsOf)"

    def settle(*pages):
        for pg in pages:
            pg.evaluate(SETTLE)

    def again(pg):
        new = pg.context.new_page()
        new.on('pageerror', lambda e: same('no error on the page: %s' % e, False))
        new.goto(PAGE)
        pg.close()
        return new
    settle(p, q)
    p.evaluate(FULL, 200)
    net['is'] = 'off'
    p.evaluate("() => { S.exCals = 10; dayChanged(); }")
    p.evaluate(once)
    p.evaluate(FULL, 200)                                 # another app took what the common copy left free
    net['is'] = 'on'
    got = []
    for f in ('c1', 'c2', 'c1'):
        p.evaluate('id => forceAddServing(id)', f)
        settle(p, q)
        got.append(q.evaluate(ate))
    same('no room for the common copy: each tap reaches the other device', got, [[1, 0, 0], [1, 1, 0], [2, 1, 0]])
    net['is'] = 'off'
    p.evaluate("() => { removeServing('c1'); removeServing('c2'); }")
    p.evaluate(once)
    same('  the common copy is not in localStorage', p.evaluate("() => !!LS.get(lk('sync'), null).name"))
    p = again(p)
    net['is'] = 'on'
    settle(p, q, p, q)
    same('  taken off without the PC, closed and opened: it stays off', [pg.evaluate(ate) for pg in (p, q)], [[1, 0, 0]] * 2)

    p.evaluate("() => localStorage.removeItem('other-app')")
    settle(p, q)
    net['is'] = 'off'
    day, had = p.evaluate("() => { forceAddServing('c1'); forceAddServing('c3'); const h = HIST[S.dayDate]?.servings || {}; return [S.dayDate, [h.c1 || 0, h.c3 || 0]]; }")
    q.evaluate("""() => { for (let i = 0; i < 10; i++) { S.temp.push({id: 'big' + i, name: 'Big ' + 'x'.repeat(200), cal: 100, extras: {}}); S.servings['big' + i] = 1; }
      forceAddServing('c3'); endDayNow(); }""")
    settle(q)
    for _ in range(2):                                            # the second time without the common copy, which makes room as it goes
        p.evaluate(FULL, 200)
        p.evaluate(once)
    p.evaluate(FULL, 600)
    net['is'] = 'on'
    was = p.evaluate(ALL)
    p.evaluate(once)
    p = again(p)
    same('no room for the past days that come in, and closed: all is as it was', p.evaluate(ALL), was)
    p.evaluate("() => localStorage.removeItem('other-app')")
    settle(p, q, p)
    see = "d => { const s = HIST[d]?.servings || {}; return [S.dayDate > d, s.c1, s.c3, Object.keys(s).filter(k => k.startsWith('big')).length]; }"
    same('  room again: what both ate is there, once', [pg.evaluate(see, day) for pg in (p, q)], [[True, had[0] + 2, had[1] + 2, 10]] * 2)
    q.evaluate("() => { for (let i = 0; i < 10; i++) S.temp.push({id: 'more' + i, name: 'More ' + 'x'.repeat(200), cal: 100, extras: {}}); forceAddServing('more1'); }")
    settle(q)
    p.evaluate(FULL, 600)
    settle(p)
    same('no room for what comes in beside the common copy: that one makes room', p.evaluate("() => [S.temp.length, servingsOf('more1'), !!LS.get(lk('sync'), null).name]"), [10, 1, True])
    p.evaluate("() => localStorage.removeItem('other-app')")
    settle(p, q)


def gone_meanwhile(phone):
    """A food deleted after its day was over, before the other device's half of that day came in; and a temporary food brought back with Undo on both."""
    nets = [{'is': 'on'}, {'is': 'on'}]
    p, q = [phone(n) for n in nets]
    for pg in (p, q):
        pg.on('dialog', lambda d: d.accept())
        pg.evaluate('() => setPcCopy(true)')
    see = """d => { S.custom.push({id: 'soup', name: 'Soup', cal: 1000, extras: {}}); const whole = completionPctFor({...HIST[d], relaxSteps: {}}); S.custom.pop();
      return [HIST[d].servings, S.body.days[d].r, HIST[d].completionPct === whole, !!getFoodById('soup')]; }"""
    for both in (False, True):
        p.evaluate("""() => { S.custom.push(...[['soup', 1000], ['roll', 330]].filter(([id]) => !getFoodById(id)).map(([id, cal]) => ({id, name: id, cal, extras: {}})));
          S.servings = {}; S.temp = []; S.excluded = {}; S.exCals = 0; S.relaxSteps = {}; dayChanged(); }""")
        for pg in (p, q, p):
            pg.evaluate(SETTLE)
        for n in nets:
            n['is'] = 'off'
        day = p.evaluate("() => { const d = S.dayDate; forceAddServing('soup'); endDayNow(); S.custom = S.custom.filter(f => f.id !== 'soup'); dayChanged(); return d; }")
        q.evaluate("both => { forceAddServing('roll'); endDayNow(); if (both) S.custom = S.custom.filter(f => f.id !== 'soup'); dayChanged(); }", both)
        for n in nets:
            n['is'] = 'on'
        for pg in (p, q, p, q):
            pg.evaluate(SETTLE)
        same('a food deleted %s after its day, before both halves of that day met: its calories and the score still count it' % ('on both' if both else 'on one'),
             [pg.evaluate(see, day) for pg in (p, q)], [[{'soup': 1, 'roll': 1}, 1330, True, False]] * 2)

    p.evaluate("() => { S.temp.push({id: 'cake', name: 'Cake', cal: 500, category: '', extras: {}}); forceAddServing('cake'); }")
    for pg in (p, q):
        pg.evaluate(SETTLE)
    for pg in (p, q):
        pg.evaluate("() => { deleteTempFood('cake'); clearTimeout(_undoTimer); }")
    for pg in (p, q, p):
        pg.evaluate(SETTLE)
    undo = "() => document.querySelector('#undo button').click()"
    p.evaluate(undo)
    for pg in (p, q):
        pg.evaluate(SETTLE)
    q.evaluate(undo)
    for pg in (q, p):
        pg.evaluate(SETTLE)
    same('a temporary food deleted on both, Undo on both: it is back once', [pg.evaluate("() => [S.temp.filter(f => f.id === 'cake').length, servingsOf('cake'), computeStats().rawCal]") for pg in (p, q)], [[1, 1, 500]] * 2)


def no_copy(data):
    for folder in (data, os.path.join(data, 'days')):
        for n in os.listdir(folder):
            if n.endswith('.json'):
                os.remove(os.path.join(folder, n))


def two_months_away(phone, up, down, data):
    """A day too old by now to be among the past ones, still open in the PC's copy, and a new phone takes that copy:
    Weight has to count the day there as it does on the phone that ate it."""
    no_copy(data)
    a, b = phone(), phone()
    for pg in (a, b):
        pg.on('dialog', lambda d: d.accept())
    a.evaluate('() => setPcCopy(true)')
    a.evaluate("""() => { S.temp.push({id: 'pie', name: 'Pie', cal: 700, extras: {}}); S.exCals = 120; patchFood('c1', f => ({...f, cal: 410}));
      patchFood(BASE_FOODS[0].id, o => ({...o, cal: 345})); for (const id of ['c1', 'c1', 'pie', BASE_FOODS[0].id]) forceAddServing(id); }""")
    a.evaluate(SETTLE)
    see = "d => [S.dayDate > d, !!HIST[d], S.body.days[d] || null]"
    day, ate = a.evaluate("() => [S.dayDate, frozen(dayState())]")
    b.evaluate("() => { localStorage.clear(); localStorage.setItem('mpv7_pcCopy', '\"off\"'); localStorage.setItem('test-days', 61); }")    # never opened before
    b.reload()
    b.evaluate('() => setPcCopy(true)')
    same('a new phone after two months: Weight has the last day of the old one', b.evaluate(see, day), [True, False, ate])
    a.evaluate("() => { daysOn(61); rolloverIfNeeded(); }")
    for pg in (a, b, a):
        pg.evaluate(SETTLE)
    same('  and the old one, back again, agrees', [pg.evaluate(see, day) for pg in (a, b)], [[True, False, ate]] * 2)


def a_date_twice(phone, up, down, data):
    """The day ended early twice leaves food under a date two days on, and the next morning that plate goes back to the real date, which has a record by then."""
    def begin():
        no_copy(data)
        nets = [{'is': 'on'}, {'is': 'on'}]
        dev = [phone(n) for n in nets]
        for pg in dev:
            pg.on('dialog', lambda d: d.accept())
            pg.evaluate('() => setPcCopy(true)')
        day = dev[0].evaluate("""() => { patchFood(BASE_FOODS[0].id, o => ({...o, cal: 300})); patchFood(BASE_FOODS[1].id, o => ({...o, cal: 200})); endDayNow();
          forceAddServing(BASE_FOODS[0].id); endDayNow(); forceAddServing(BASE_FOODS[1].id); S.exCals = 30; dayChanged(); return addDays(S.dayDate, -1); }""")
        for pg in dev + dev:
            pg.evaluate(SETTLE)
        return nets, dev, day
    see = "d => [BASE_FOODS.slice(0, 3).map(f => HIST[d].servings[f.id] || 0), HIST[d].exCals, S.body.days[d].r, S.body.days[d].e, Object.keys(S.servings).length]"
    nets, dev, day = begin()
    dev[0].evaluate("() => { daysOn(1); rolloverIfNeeded(); }")
    for pg in dev + dev:
        pg.evaluate(SETTLE)
    same('a date that comes by twice, on one device: Weight has both plates', dev[1].evaluate(see, day), [[1, 1, 0], 30, 500, 30, 0])
    for again in (0, 1):
        nets, dev, day = begin()
        for n in nets:
            n['is'] = 'off'
        for pg, i in zip(dev, (1, 2)):
            pg.evaluate("i => { patchFood(BASE_FOODS[2].id, o => ({...o, cal: 100})); daysOn(1); rolloverIfNeeded(); forceAddServing(BASE_FOODS[i].id); daysOn(2); rolloverIfNeeded(); }", i)
        if again:
            dev[0].evaluate("() => forceAddServing(BASE_FOODS[1].id)")
        for n in nets:
            n['is'] = 'on'
        for pg in dev + dev:
            pg.evaluate(SETTLE)
        same('  on both, out of reach of each other: each food once' + (', and the one eaten again today' if again else ''), [pg.evaluate(see, day) for pg in dev], [[[1, 2, 1], 30, 800, 30, again]] * 2)
    nets, dev, day = begin()
    dev[0].evaluate("() => { daysOn(1); rolloverIfNeeded(); }")
    dev[1].evaluate("() => endDayNow()")
    for pg in dev + dev:
        pg.evaluate(SETTLE)
    same('  on one, while the other ends that later day: each food once', [pg.evaluate("d => [HIST[d].servings, HIST[addDays(d, 1)].servings, S.servings].map(r => Object.values(r).filter(n => n).length)", day) for pg in dev], [[2, 0, 0]] * 2)


def still_waiting(phone):
    """A food tapped while the planner is still at it (here it never answers), and then the day ends: it counts on that day."""
    p, q = phone(), phone()
    for pg in (p, q):
        pg.on('dialog', lambda d: d.accept())
        pg.evaluate('() => setPcCopy(true)')
    for pg in (p, q, p, q):
        pg.evaluate(SETTLE)
    ate = "d => HIST[d]?.servings.c1 || 0"
    for how, end in (('here', p), ('on the other device', q)):
        day, was = p.evaluate("() => { const was = servingsOf('c1') + (HIST[S.dayDate]?.servings.c1 || 0); tapFood('c1'); return [S.dayDate, was]; }")
        same('a tap that waits for the planner', p.evaluate("() => _waiting"), ['c1'])
        end.evaluate("() => endDayNow()")
        for pg in (q, p, q):
            pg.evaluate(SETTLE)
        same('  the day ended %s: it counts on that day, and not on the next' % how,
             [[pg.evaluate(ate, day), pg.evaluate("() => [servingsOf('c1'), _waiting.length]")] for pg in (p, q)], [[was + 1, [0, 0]]] * 2)


def by_itself(phone, up, down, data):
    """Nobody switches anything on: the phone's own goes first, every other browser waits for it and then takes the shared copy."""
    kept, aside = os.path.join(data, 'food-library-copy.json'), os.path.join(data, 'aside')
    no_copy(data)
    own = "n => { S.custom.push({id: n, name: n, cal: 100, extras: {}}); patchFood('c1', f => ({...f, cal: 999})); saveState(); }"
    foods, line = "() => S.custom.map(f => f.id).sort()", '() => pcCopyLine()'
    pc = phone(itself='PC')
    pc.evaluate(FILL)
    pc.evaluate(own, 'pc')
    was = pc.evaluate(ALL)
    pc.evaluate(SETTLE)
    old = {k: v for k, v in pc.evaluate(LIB).items() if k != 'hist'}
    old['custom'] = old['custom'][:3]
    same('by itself: the PC waits for the phone, nothing there yet', [os.path.exists(kept), pc.evaluate(line)[:6]], [False, 'Starts'])
    with open(kept, 'w', encoding='utf-8') as f:
        json.dump(old, f)
    pc.evaluate(SETTLE)
    same('  and with a copy from before sharing', [pc.evaluate(ALL) == was, os.path.exists(aside)], [True, False])
    a = phone(itself='Android')
    a.evaluate("() => LS.set(lk('pcCopy'), 'off')")
    a.evaluate(FILL)
    a.evaluate("() => { forceAddServing('c1'); logWeight(todayStr(), 171); saveState(); LS.set(lk('pcCopy'), true); }")   # as the phone has it from the old switch
    mine = a.evaluate(ALL)
    a.reload()
    a.evaluate(SETTLE)
    same('  the phone goes first and loses nothing', a.evaluate(ALL), mine)
    pc.evaluate(SETTLE)
    same('  then the PC has what the phone has', pc.evaluate(ALL), mine)
    put = os.listdir(aside) if os.path.exists(aside) else []
    with open(os.path.join(aside, put[0]), encoding='utf-8') as f:
        same('  and what it had is put aside, once', [len(put), 'pc' in [x['id'] for x in json.load(f)['custom']]], [1, True])
    pc.evaluate("() => forceAddServing('c2')")
    for pg in (pc, a):
        pg.evaluate(SETTLE)
    same('  a food eaten on the PC is on the phone', a.evaluate("() => servingsOf('c2')"), 1)
    want = a.evaluate(foods)

    empty = phone(itself='PC')
    empty.evaluate(SETTLE)
    same('an empty browser gets it all', empty.evaluate(ALL), a.evaluate(ALL))
    net = {'is': 'off'}
    new = phone(net, 'Android')
    new.evaluate("() => { S.custom.push({id: 'new', name: 'new', cal: 100, extras: {}}); logWeight(addDays(todayStr(), -1), 176); saveState(); }")
    new.evaluate(SETTLE)
    never = "() => [pcSilent(), document.getElementById('btn-menu').classList.contains('dot')]"
    same('a new phone that does not reach the PC: not a word at first', new.evaluate(never), ['', False])
    new.evaluate("() => { LS.set(lk('pcTried'), Date.now() - 3 * 864e5); markPcSilent(); }")
    same('  after three days: the dot, and that nothing is shared yet', new.evaluate(never), ['Nothing shared yet', True])
    a.evaluate("() => { S.goals.find(g => g.type === 'min').rate = 1.9; dayChanged(); }")
    a.evaluate(SETTLE)
    net['is'] = 'on'
    new.evaluate(SETTLE)
    same('a new phone gets it all, the goals too, and keeps the food and the weight it had',
         [new.evaluate(foods), new.evaluate("() => S.goals.find(g => g.type === 'min').rate"), new.evaluate("() => S.body.weights.some(w => w.lb === 176)")],
         [sorted(want + ['new']), 1.9, True])
    net = {'is': 'off'}
    used = phone(net, 'Android')
    used.evaluate(FILL)
    used.evaluate(own, 'used')
    net['is'] = 'on'
    for pg in (used, a, pc):
        pg.evaluate(SETTLE)
    same('a phone in use that comes later: its foods and numbers go first, and nothing of the others is lost',
         [[pg.evaluate(foods), pg.evaluate("() => getFoodById('c1').cal")] for pg in (used, a, pc)], [[sorted(want + ['new', 'used']), 999]] * 3)

    pc.evaluate('() => setPcCopy(false)')
    pc.reload()
    pc.evaluate(SETTLE)
    same('switched off it stays off', pc.evaluate('() => pcCopyOn()'), False)
    dot = "() => [document.getElementById('btn-menu').classList.contains('dot'), (openMenu(), /Not shared since/.test(document.querySelector('[data-act=library]').textContent)), closeModal()].slice(0, 2)"
    down()
    a.evaluate(SETTLE)
    same('the PC off for a moment: not a word', a.evaluate(dot), [False, False])
    a.evaluate("() => LS.set(lk('pcHeard'), Date.now() - 3 * 864e5)")
    a.evaluate(SETTLE)
    same('  for three days: a dot on the menu, and since when in it', a.evaluate(dot), [True, True])
    up()
    a.evaluate(SETTLE)
    same('  back: both gone', a.evaluate(dot), [False, False])

    def joins(end):
        net = {'is': 'off'}
        n = phone(net, 'PC')
        n.on('dialog', lambda q: q.accept())
        n.evaluate(FILL)
        if end:
            n.evaluate("() => endDayNow()")
        net['is'] = 'on'
        for pg in (n, a):
            pg.evaluate(SETTLE)
        return n
    a.on('dialog', lambda q: q.accept())
    a.evaluate("() => { forceAddServing('c1'); forceAddServing('c3'); }")
    a.evaluate(SETTLE)
    now = "() => [S.dayDate, S.servings]"
    was = a.evaluate(now)
    n = joins(True)
    same('a PC that had ended its day joins: the day of the phone goes on', [n.evaluate(now), a.evaluate(now)], [was] * 2)
    a.evaluate("() => endDayNow()")
    a.evaluate(SETTLE)
    n = joins(False)
    same('the phone ends its day, then a PC joins: what was eaten that day stays', [pg.evaluate("d => HIST[d].servings", was[0]) for pg in (n, a)], [was[1]] * 2)


def closed_waiting(phone):
    """The app closed for good while a tap still waits: it waits on when opened that day, counts on its own day when opened later, and once with two windows."""
    p = phone()
    tap, now = "() => { tapFood('c1'); return S.dayDate; }", "() => [servingsOf('c1'), _waiting.length]"
    p.evaluate(FILL)
    p.evaluate("() => forceAddServing('c1')")
    p.evaluate(tap)
    day = p.evaluate(tap)
    p.reload()
    same('closed while two taps wait, opened again: they wait on', p.evaluate(now), [1, 2])
    p.reload()
    p.evaluate("() => { toggleExclude('c1'); countWaiting(); toggleExclude('c1'); }")
    p.reload()
    same('  dropped, closed, opened: they do not come back', p.evaluate(now), [1, 0])
    p.evaluate(tap)
    w = p.context.new_page()
    w.goto(p.url)
    same('a second window opened while a tap waits: it waits there', [w.evaluate(now), p.evaluate("() => { countWaiting(); return [servingsOf('c1'), _waiting.length]; }")], [[1, 1], [1, 0]])
    w.evaluate("() => { countWaiting(); dayChanged(); }")
    p.evaluate("() => render()")
    same('  and counts once', [w.evaluate(now), p.evaluate(now)], [[2, 0]] * 2)
    w.close()
    p.evaluate(tap)
    p.evaluate("() => daysOn(1)")
    p.reload()
    same('closed while a tap waits, opened the next day: it counts on its own day', p.evaluate("d => [HIST[d]?.servings.c1, S.dayDate > d, servingsOf('c1'), _waiting.length]", day), [3, True, 0, 0])
    p.evaluate("() => { tapFood('c1'); LS.del(dayKeyFor(S.dayDate)); daysOn(2); }")
    p.reload()
    same('  also when it was the first food of that day', p.evaluate("d => { const r = HIST[addDays(d, 1)]; return [r?.servings.c1, r?.calGoal > 0, servingsOf('c1')]; }", day), [1, True, 0])


def ended_in_the_other_window(phone):
    """A tap waits in one window while the other ends the day: it counts on the day it was tapped, a temporary food too, and not on the next."""
    p = phone()
    p.evaluate(FILL)
    w = p.context.new_page()
    w.goto(p.url)
    w.on('dialog', lambda d: d.accept())
    has = "() => ['mark', 'waiting'].map(k => localStorage.getItem(lk(k)))"

    def do(pg, what, *arg):
        """Chrome tells one window of the other's save some 20 ms late: closer than a hand can come, so it waits for that first."""
        for _ in range(200):
            if p.evaluate(has) == w.evaluate(has):
                break
            p.wait_for_timeout(15)
        return pg.evaluate(what, *arg)
    look = "() => { if (rolloverIfNeeded()) render(); }"
    do(p, """() => { S.temp.push({id: 'stew', name: 'Stew', cal: 500, category: '', extras: {}}); patchFood('c1', f => ({...f, cal: 100, extras: {sugar: 45}})); dayChanged(); }""")
    do(w, "() => { rolloverIfNeeded(); forceAddServing('c1'); }")
    day = do(p, "() => { rolloverIfNeeded(); S.relaxSteps = {sugar: 12}; saveState(); for (const id of ['stew', 'c1', 'stew']) tapFood(id); return S.dayDate; }")
    do(w, "() => { rolloverIfNeeded(); endDayNow(); }")
    for pg in (p, w):
        do(pg, look)
    same('taps that wait here, the day ended in the other window: they count on their own day, once',
         [do(pg, "d => [HIST[d].servings, S.body.days[d].r, S.servings, _waiting.length]", day) for pg in (p, w)], [[{'c1': 2, 'stew': 2}, 1200, {}, 0]] * 2)
    same('  and it is judged by the goals as they were loosened', do(p, """d => { const r = HIST[d], by = relaxSteps => completionPctFor({...r, relaxSteps});
      return [r.completionPct === by({sugar: 12}), by({sugar: 12}) > by({}), r.relaxScore]; }""", day), [True, True, 12])
    day = do(p, "() => { tapFood('c3'); return S.dayDate; }")
    do(w, "() => { tapFood('c2'); dayChanged(); }")
    do(p, look)
    same('  the other window only saved: both wait on, each in its own', [do(pg, "() => waiting()") for pg in (p, w)], [['c3'], ['c2']])
    for pg in (p, w):
        pg.evaluate("() => daysOn(2)")
    for pg in (w, p, w):
        do(pg, look)
    same('  midnight, the other window first: each counts on its own day', [do(pg, "d => [HIST[d].servings, S.servings, _waiting.length]", day) for pg in (p, w)], [[{'c2': 1, 'c3': 1}, {}, 0]] * 2)


def target_of_both(phone):
    """The target settled anew on both while apart, a weigh-in there and another setting here: the one they end with is made of both."""
    nets = [{'is': 'on'}, {'is': 'on'}]
    p, q = [phone(n) for n in nets]
    for pg in (p, q):
        pg.on('dialog', lambda d: d.accept())
        pg.evaluate('() => setPcCopy(true)')
    see = "() => [S.body.floor, S.body.weights.at(-1).lb, S.body.goal, S.goals.find(g => g.id === 'cal').goal, S.body.goal === bodyEstimate().target]"
    form = """v => { openBodyModal(); document.querySelector('#mbox [name=floor]').value = v; document.querySelector('#mbox form').requestSubmit(); closeModal(); }"""
    for first, floor in ((p, 2200), (q, 2400)):
        p.evaluate("""() => { S.servings = {}; Object.assign(S.body, {on: true, sex: 'm', age: 40, heightIn: 70, activity: 1.25, rate: .5, floor: 1500, weights: [], days: {}, goal: 0, goalDate: '', wtDate: '', band: null});
          logWeight(todayStr(), 180); bodyChanged(); }""")
        for pg in (p, q, p):
            pg.evaluate(SETTLE)
        for n in nets:
            n['is'] = 'off'
        p.evaluate(form, floor)
        q.evaluate("() => { logWeight(todayStr(), 179); bodyChanged(); }")
        for n in nets:
            n['is'] = 'on'
        other = q if first is p else p
        for pg in (other, first, other, first):                  # the one that comes second joins them
            pg.evaluate(SETTLE)
        same('the lowest target raised here, a weigh-in there, joined %s: the target keeps to both' % ('here' if first is p else 'there'), [pg.evaluate(see) for pg in (p, q)], [[floor, 179, floor, floor, True]] * 2)


def put_away(phone):
    """Eaten on one device while the other, apart, archives the food or marks it to buy: as when one device did both."""
    p, q = phone(), phone()
    for pg in (p, q):
        pg.on('dialog', lambda d: d.accept())
        pg.evaluate('() => setPcCopy(true)')
    p.evaluate("""() => { for (const id of ['away', 'shop']) S.custom.push({id, name: id, cal: 100, extras: {}}); dayChanged(); }""")
    for pg in (p, q, p, q):
        pg.evaluate(SETTLE)
    q.evaluate("() => { for (const id of ['away', 'shop']) forceAddServing(id); }")
    p.evaluate("() => { archiveFood('away'); archiveFood('shop', 'shop'); dayChanged(); }")
    for pg in (p, q, p, q):
        pg.evaluate(SETTLE)
    see = """() => [['away', 'shop'].map(id => [servingsOf(id), isExcluded(id)]),
      computeStats().rawCal === addUp(plateOf({servings: S.servings, temp: S.temp}), []).rawCal]"""
    same('eaten here, put away there: archived is off the plate, to buy stays on it and is skipped; today counts what the week will',
         [pg.evaluate(see) for pg in (p, q)], [[[[0, False], [1, True]], True]] * 2)


def open_meanwhile(phone):
    """A food's Edit or its page open on one device while the other changes or archives that food."""
    p, q = phone(), phone()
    for pg in (p, q):
        pg.on('dialog', lambda d: d.accept())
        pg.evaluate('() => setPcCopy(true)')
    p.evaluate("""() => { for (const id of ['both', 'gone']) S.custom.push({id, name: id, cal: 100, category: 'meals', maxServings: 2, extras: {pro: 1, health: .62, cost: 3}}); dayChanged(); }""")
    for pg in (p, q, p, q):
        pg.evaluate(SETTLE)
    q.evaluate("() => { openEditModal('both'); document.querySelector('#mbox [name=cal]').value = 150; }")
    p.evaluate("() => { patchFood('both', f => ({...f, name: 'Both', extras: {...f.extras, pro: 30, cost: 4}})); dayChanged(); }")
    for pg in (p, q):
        pg.evaluate(SETTLE)
    q.evaluate("() => document.querySelector('#mbox form').requestSubmit()")
    for pg in (q, p):
        pg.evaluate(SETTLE)
    same('a food changed there while Edit is open here: Save changes only what was typed',
         [pg.evaluate("() => { const f = getFoodById('both'); return [f.name, f.cal, f.extras]; }") for pg in (p, q)], [['Both', 150, {'pro': 30, 'health': .62, 'cost': 4}]] * 2)
    same("a food's page open while the assistant changes that food: the page has the new number, and its buttons stay", q.evaluate("""() => {
      const now = () => document.querySelectorAll('#sheet-rows b')[0].textContent, close = () => document.querySelector('#mbox .btn-cancel');
      openFoodSheet('both'); const was = [now(), close()]; aiUpdateFoods({updates: [{food: 'Both', cal: 170}]}); return [was[0], now(), was[1] === close()]; }"""), ['150', '170', True])
    q.evaluate("() => openFoodSheet('gone')")
    p.evaluate("() => { archiveFood('gone'); dayChanged(); }")
    for pg in (p, q):
        pg.evaluate(SETTLE)
    same('a food archived there while its page is open here: the page closes, nothing can be added on it', q.evaluate('() => dialogOpen()'), False)
    same('a slider of a number the food does not have: left alone it stays a gap, put back in the middle by hand it is .5', q.evaluate("""() => [false, true].map(moved => {
      patchFood('both', f => ({...f, extras: {pro: 30}})); openEditModal('both'); const e = document.querySelector('#mbox [name=ex_health]');
      if (moved) for (const v of [.55, .5]) { e.value = v; e.dispatchEvent(new Event('input', {bubbles: true})); }
      document.querySelector('#mbox form').requestSubmit(); return getFoodById('both').extras.health ?? null; })"""), [None, .5])
    for pg in (q, p):
        pg.evaluate(SETTLE)


def brought_back(phone, post, kept):
    """An older copy of the PC's (data/days/) through Import: foods and goals as they were then, on every device, and no day or weigh-in lost.
    Those Import leaves alone, so a lost weigh-in or a wrong past day is mended as one more device would: GET /copy, POST it on its rev."""
    p, q = phone(), phone()
    for pg in (p, q):
        pg.on('dialog', lambda d: d.accept())
        pg.evaluate('() => setPcCopy(true)')
    for pg in (p, q, p, q):
        pg.evaluate(SETTLE)
    p.evaluate(SEND)
    q.evaluate(SETTLE)
    with open(kept, 'rb') as f:
        old = f.read()
    was, lists = json.loads(old), ('goals', 'overrides', 'custom', 'exercisePresets', 'categories')
    q.evaluate("""() => { S.custom = S.custom.filter(f => f.id !== 'c12'); S.custom.push({id: 'later', name: 'Later', cal: 100, extras: {}}); S.categories.push({id: 'cat_x', name: 'Later'});
      patchFood('c1', f => ({...f, cal: 9})); patchFood(BASE_FOODS[0].id, f => ({...f, name: 'Wrong'})); S.goals.find(g => g.type === 'min').rate = 9;
      logWeight(addDays(todayStr(), -2), 175); forceAddServing('c1'); }""")
    for pg in (q, p):
        pg.evaluate(SETTLE)
    before = p.evaluate(ALL)
    p.evaluate('() => openLibraryModal()')
    with p.expect_file_chooser() as f:
        p.click('#lbtn-import')
    f.value.set_files({'name': 'food-library-2026-01-01.json', 'mimeType': 'application/json', 'buffer': old})
    for _ in range(50):
        if p.evaluate("() => !S.custom.some(f => f.id === 'later')"):
            break
        p.wait_for_timeout(100)
    p.evaluate('() => closeModal()')
    for pg in (p, q, p, q):
        pg.evaluate(SETTLE)
    got = [pg.evaluate(ALL) for pg in (p, q)]
    same('an older copy brought back with Import: its foods and goals, on both', [[g[k] for k in lists] for g in got], [[was[k] for k in lists]] * 2)
    same('  today, the past days and the weigh-ins stay as they were', [[g[k] for k in ('day', 'hist', 'body')] for g in got], [[before[k] for k in ('day', 'hist', 'body')]] * 2)

    now = json.loads(post(None, 'GET')[1])
    lib, day = now['lib'], sorted(now['lib']['hist'])[-3]
    lib['body']['weights'] = [w for w in lib['body']['weights'] if w['d'] != day] + [{'d': day, 'lb': 174}]
    lib['hist'][day]['servings'] = {'c3': 1}
    del lib['hist'][day]['completionPct'], lib['body']['days'][day]['r']
    code = post(json.dumps({'rev': now['rev'], 'by': 'repair', 'id': 'repair', 'lib': lib}).encode())[0]
    for pg in (p, q, p, q):
        pg.evaluate(SETTLE)
    see = """d => [S.body.weights.find(w => w.d === d)?.lb, HIST[d].servings, HIST[d].completionPct > 0, S.body.days[d].r]"""
    same('a weigh-in and a past day put right in the copy on the PC: both devices take them', [code] + [pg.evaluate(see, day) for pg in (p, q)], [200] + [[174, {'c3': 1}, True, 160]] * 2)
    same('  and hold the same', p.evaluate(ALL), q.evaluate(ALL))


def forms_meanwhile(phone):
    """A form open and half filled in on one device while the other changes something else in the same thing: both changes stay."""
    p, q = phone(), phone()
    for pg in (p, q):
        pg.on('dialog', lambda d: d.accept())
        pg.evaluate('() => setPcCopy(true)')
    p.evaluate("""() => { S.goals.push({id: 'cg_1', name: 'Potassium', unit: 'mg', type: 'min', threshold: 3400, default: 0, builtin: false, per: ''});
      S.exercisePresets = [{id: 'e1', name: 'Walk', cal: 100}, {id: 'e2', name: 'Run', cal: 300}, {id: 'e3', name: 'Swim', cal: 200}];
      Object.assign(S.body, {on: true, heightIn: 70, age: 40, rate: 1, floor: 1500, snack: 200, activity: 1.25}); logWeight(todayStr(), 180); saveBody(); dayChanged(); }""")
    for pg in (p, q, p, q):
        pg.evaluate(SETTLE)
    body = "() => ['on', 'heightIn', 'age', 'sex', 'activity', 'rate', 'floor', 'snack'].map(k => S.body[k])"
    goal = "id => { const {id: i, builtin, ...g} = S.goals.find(g => g.id === id); return g; }"
    kinds = "() => S.goals.filter(isVarietyGoal).map(g => [g.threshold, g.enabled !== false])"
    acts = "() => S.exercisePresets.map(p => [p.name, p.cal])"
    # what is opened on q, the field typed in there, what p does meanwhile, how it is read, what both should hold
    for what, opens, field, value, does, see, arg, should in (
        ('Weight, the pace here, age and floor there', 'openBodyModal()', '[name=rate]', '0.5', "Object.assign(S.body, {age: 41, floor: 1600}); saveBody()", body, None, [True, 70, 41, 'm', 1.25, .5, 1600, 200]),
        ('Weight, the height here, automatic off there', 'openBodyModal()', '[name=ft]', '6', "S.body.on = false; saveBody()", body, None, [False, 82, 41, 'm', 1.25, .5, 1600, 200]),
        ('Edit goal, the name here, the number there', "openGoalEditModal('cg_1')", '[name=name]', 'K', "S.goals.find(g => g.id === 'cg_1').threshold = 3000", goal, 'cg_1',
         {'name': 'K', 'unit': 'mg', 'type': 'min', 'threshold': 3000, 'default': 0, 'per': ''}),
        ('Edit goal, the number here, the unit there', "openGoalEditModal('cg_1')", '[name=gparam1]', '2500', "S.goals.find(g => g.id === 'cg_1').unit = 'g'", goal, 'cg_1',
         {'name': 'K', 'unit': 'g', 'type': 'min', 'threshold': 2500, 'default': 0, 'per': ''}),
        ('Variety, one number here, the other there', 'openVarietyModal()', '[name=minTags]', '9', "S.goals.find(g => g.type === 'variety_max').threshold = 30", kinds, None, [[9, False], [30, False]]),
        ('Edit activities, a name here; one changed, one gone, one new there', 'showPresetEditor()', '.pe-name', 'Stroll',
         "S.exercisePresets = [{id: 'e1', name: 'Walk', cal: 120}, {id: 'e2', name: 'Run', cal: 350}, {id: 'e4', name: 'Row', cal: 250}]", acts, None, [['Stroll', 120], ['Run', 350], ['Row', 250]])):
        q.evaluate("([field, value]) => { " + opens + "; const e = document.querySelector('#mbox ' + field); e.value = value; e.dispatchEvent(new Event('input', {bubbles: true})); }", [field, value])
        p.evaluate('() => { %s; dayChanged(); }' % does)
        for pg in (p, q):
            pg.evaluate(SETTLE)
        q.evaluate("() => document.querySelector('#mbox form').requestSubmit()")
        q.evaluate("() => closeModal()")
        for pg in (q, p):
            pg.evaluate(SETTLE)
        same(what + ': both stay', [pg.evaluate(see, arg) for pg in (p, q)], [should] * 2)


def together(phone, up, down, data):
    """Three devices, each with a book of its own taps by date and food; now and then one is out of reach, unheard, closed, or a day on."""
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    rnd = random.Random(seed)
    for n in os.listdir(data):
        if n.endswith('.json'):
            os.remove(os.path.join(data, n))
    for n in os.listdir(os.path.join(data, 'days')):
        os.remove(os.path.join(data, 'days', n))
    nets = [{'is': 'on'} for _ in range(3)]
    dev = [phone(n) for n in nets]
    for pg in dev:
        pg.on('dialog', lambda q: q.accept())
    dev[0].evaluate(FILL)
    for pg in dev:
        pg.evaluate('() => setPcCopy(true)')
    start = dev[0].evaluate(ALL)
    same('three devices begin the same', [pg.evaluate(ALL) == start for pg in dev], [True] * 3)
    book = {d: dict(r['servings']) for d, r in start['hist'].items()}
    weights, names, buy, ex, new = {w['d']: [w['lb']] for w in start['body']['weights']}, {}, set(), {}, []
    foods, days = ['c%d' % i for i in range(1, 13) if i not in (4, 5)], 0
    for turn in range(int(sys.argv[2]) if len(sys.argv) > 2 else 160):
        i = rnd.randrange(3)
        pg, do = dev[i], rnd.random()
        if do < .5:
            f = rnd.choice(foods)
            steps = rnd.randrange(1, 9) if rnd.random() < .3 else 0  # what its planner would have loosened by now
            on = pg.evaluate("([id, n]) => { rolloverIfNeeded(); if (n) S.relaxSteps = {protein: n}; forceAddServing(id); return S.dayDate; }", [f, steps])
            book.setdefault(on, {})[f] = book.get(on, {}).get(f, 0) + 1
        elif do < .6:                                             # each takes off only its own foods: two that take off the same serving are one
            f = rnd.choice(foods[i::3])
            on, had = pg.evaluate("id => { rolloverIfNeeded(); const n = servingsOf(id); removeServing(id); return [S.dayDate, n]; }", f)
            if had:
                book[on][f] -= 1
        elif do < .65:
            f = rnd.choice(foods)
            names[f, i] = turn
            pg.evaluate("([id, k, v]) => { rolloverIfNeeded(); patchFood(id, f => ({...f, extras: {...f.extras, [k]: v}})); dayChanged(); }", [f, ['protein', 'health', 'sugar'][i], turn])
        elif do < .68 and i == 0:
            on = pg.evaluate("n => { rolloverIfNeeded(); S.exCals = n; dayChanged(); return S.dayDate; }", turn + 1)
            ex[on] = turn + 1
        elif do < .71:
            d, lb = pg.evaluate("n => { rolloverIfNeeded(); const d = addDays(todayStr(), -n); logWeight(d, 170 + n / 10); dayChanged(); return [d, 170 + n / 10]; }", 30 + turn)
            weights.setdefault(d, []).append(lb)                  # two of one date, apart: either will do
        elif do < .74:
            pg.evaluate("n => { rolloverIfNeeded(); S.custom.push({id: 'new' + n, name: 'New ' + n, cal: 50, extras: {}}); dayChanged(); }", turn)
            new.append('new%d' % turn)
        elif do < .77:
            pg.evaluate("() => { rolloverIfNeeded(); patchFood('c%d', f => ({...f, archived: 'shop'})); dayChanged(); }" % (6 + i))
            buy.add('c%d' % (6 + i))
        elif do < .79 and days < 5:
            pg.evaluate("() => endDayNow()")
            days += 1
        elif do < .82 and days < 5:
            days += 1
            for k, other in enumerate(dev):
                other.evaluate("n => { daysOn(n); }", days)
        elif do < .92:
            nets[i]['is'] = rnd.choice(['on', 'on', 'off', 'deaf', 'late'])
        elif do < .95:
            pg.evaluate("() => { sendPcCopy(); }")                # closed in the middle of it
            pg.reload()
        else:
            for other in dev:
                other.evaluate("() => { _pcFailed = 0; sendPcCopy(); }")
        if rnd.random() < .4:
            pg.evaluate(SETTLE)
    for n in nets:
        n['is'] = 'on'
    for _ in range(3):
        for pg in dev:
            pg.evaluate(SETTLE)
    end = [pg.evaluate(ALL) for pg in dev]
    for k in end[0]:
        for i in (1, 2):
            same('seed %d, %d: the same on all: %s' % (seed, i, k), end[i].get(k), end[0][k])
    print('       saves', met)
    e = end[0]
    ate = {d: r['servings'] for d, r in list(e['hist'].items()) + [(e['day']['date'], e['day'])]}
    def tidy(b):
        return {d: {f: n for f, n in sorted(r.items()) if n} for d, r in sorted(b.items()) if any(r.values())}
    same('every tap of the three is there, once, on its day', tidy(ate), tidy(book))
    got_ex = {d: r['exCals'] for d, r in list(e['hist'].items()) + [(e['day']['date'], e['day'])]}
    same('the exercise too', {d: got_ex.get(d) for d in ex}, ex)
    got = {w['d']: w['lb'] for w in e['body']['weights']}
    same('and the weigh-ins', {d: (got.get(d), weights.get(d)) for d in {**got, **weights} if got.get(d) not in weights.get(d, [])}, {})
    mine = {f['id']: f for f in e['custom']}
    same('what each changed of one food', {k: mine[k[0]]['extras'].get(['protein', 'health', 'sugar'][k[1]]) for k in names}, names)
    same('and the new foods', [f for f in new if f not in mine], [])
    same('what is to buy', {f for f in mine if mine[f].get('archived') == 'shop'} - {'c5'}, buy)
    same('every past day is scored', [d for d, r in e['hist'].items() if r.get('completionPct') is None or 'relaxSteps' in r], [])
    same('its calories frozen as eaten', dev[0].evaluate("() => Object.keys(HIST).filter(d => S.body.days[d]?.r === undefined)"), [])

    day = "() => S.dayDate"
    dev[0].evaluate("n => { daysOn(n); rolloverIfNeeded(); render(); }", days + 1)
    for pg in dev:
        pg.evaluate(SETTLE)
    was = e['day']['date']
    ahead = dev[0].evaluate(day)
    same('midnight on one alone does not end the day of the others', [pg.evaluate(day) for pg in dev[1:]], [was] * 2)
    dev[1].evaluate("() => endDayNow()")
    for pg in dev:
        pg.evaluate(SETTLE)
    ended = dev[1].evaluate("d => addDays(d, 1)", was)           # the clock of the first can be further on than that: it stays there
    same('but End the day does', [pg.evaluate(day) for pg in dev], [max(ahead, ended), ended, ended])

    a, b = dev[1:]                                               # one ends the day before the other has told it what it loosened
    a.evaluate("() => { S.relaxSteps = {}; forceAddServing('c1'); }")
    for pg in (a, b):
        pg.evaluate(SETTLE)
    nets[2]['is'] = 'off'
    b.evaluate("() => { S.relaxSteps = {protein: 2}; saveState(); }")
    a.evaluate("() => endDayNow()")
    a.evaluate(SETTLE)
    nets[2]['is'] = 'on'
    for pg in (b, a, b):
        pg.evaluate(SETTLE)
    same('a day that is over has one score on both', [pg.evaluate("d => [S.dayDate > d, HIST[d].relaxScore]", ended) for pg in (a, b)], [[True, 2]] * 2)


def own_things(phone, up, down, data):
    """Three devices at once, each with goals, groups, activities, foods and past days of its own that no other touches: so all of it must be there at the end as it was last left."""
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    rnd = random.Random(seed * 7 + 3)
    for folder in (data, os.path.join(data, 'days')):
        for n in os.listdir(folder) if os.path.isdir(folder) else ():
            if n.endswith('.json'):
                os.remove(os.path.join(folder, n))
    nets = [{'is': 'on'} for _ in range(3)]
    dev = [phone(n) for n in nets]
    for pg in dev:
        pg.on('dialog', lambda q: q.accept())
    dev[0].evaluate(FILL)
    for pg in dev:
        pg.evaluate('() => setPcCopy(true)')
        pg.evaluate("""() => { window.put = (list, o) => { const at = S[list].findIndex(x => x.id === o.id); if (at < 0) S[list].push(o); else S[list][at] = {...S[list][at], ...o}; };
          window.drop = (list, id) => { S[list] = S[list].filter(x => x.id !== id); }; }""")
    base = dev[0].evaluate("() => BASE_FOODS.map(f => f.id)")
    lists = {k: {} for k in ('goals', 'categories', 'exercisePresets', 'custom')}
    over, skips, body, eaten, days, kept = {}, {}, {}, {}, 0, set()
    made = {'goals': "{id: 'g%s', name: 'Goal %s', type: 'max', unit: 'mg', threshold: %d, per: '', default: 0, builtin: false}", 'categories': "{id: 'k%s', name: 'Group %s %d', collapsed: false}",
            'exercisePresets': "{id: 'e%s', name: 'Sport %s', cal: %d}", 'custom': "{id: 'f%s', name: 'Own %s', cal: %d, extras: {}}"}
    for turn in range(int(sys.argv[2]) if len(sys.argv) > 2 else 120):
        i = rnd.randrange(3)
        pg, do, one = dev[i], rnd.random(), '%d%d' % (i, rnd.randrange(3))

        def on(js):
            return pg.evaluate("() => { rolloverIfNeeded(); const got = (() => { %s })(); dayChanged(); return got; }" % js)
        if do < .4:
            kind = rnd.choice(list(lists))
            book, now = lists[kind], lists[kind].get(one)
            if now and rnd.random() < .3:
                on("drop('%s', '%s');" % (kind, now['id']))
                del book[one]
            else:
                book[one] = on("const o = %s; put('%s', o); return o;" % (made[kind] % (one, one, turn + 1), kind))
        elif do < .5:
            f = base[i + 3 * rnd.randrange(3)]
            over[f] = None if over.get(f) and rnd.random() < .4 else turn + 100
            on("delete S.overrides['%s'];" % f if over[f] is None else "patchFood('%s', o => ({...o, cal: %d}));" % (f, turn + 100))
        elif do < .6:
            d = pg.evaluate("n => { rolloverIfNeeded(); return addDays(todayStr(), -n); }", 8 + i + 3 * rnd.randrange(3))
            # the days move on: a date is the device's that skipped it first
            if skips.get(d, (i,))[0] == i:
                skips[d] = (i, on("toggleSkipDay('%s'); return !!HIST['%s'].skip;" % (d, d)))
        elif do < .66:
            k = ['rate', 'floor', 'snack'][i]
            body[k] = [.5 + turn / 1000, 1000 + turn, 100 + turn][i]
            on("S.body.%s = %s; saveBody();" % (k, body[k]))
        elif do < .74:
            f = 't%s-%d' % (one, turn)
            d = on("S.temp.push({id: '%s', name: 'Temp %s', cal: 90, maxServings: 2, category: '', extras: {}}); forceAddServing('%s'); return S.dayDate;" % (f, f, f))
            eaten.setdefault(d, {})[f] = 1
        elif do < .78:
            f, d = pg.evaluate("i => { rolloverIfNeeded(); return [S.temp.find(f => f.id.startsWith('t' + i))?.id, S.dayDate]; }", i)
            if f and rnd.random() < .5:                 # saved for good by the assistant: the same food, with what was eaten of it
                on("aiExecTool('add_food', {name: 'Temp %s', cal: 90, extras: {}, permanent: true});" % f)
                kept.add(f)
            elif f:
                on("deleteTempFood('%s');" % f)
                eaten[d].pop(f)
        elif do < .84:
            f = 'c%d' % (1 + i)
            d = on("forceAddServing('%s'); return S.dayDate;" % f)
            eaten.setdefault(d, {})[f] = eaten.get(d, {}).get(f, 0) + 1
        elif do < .86 and days < 4:
            days += 1
            if rnd.random() < .5:
                pg.evaluate("() => endDayNow()")
            else:
                for other in dev:
                    other.evaluate("n => { daysOn(n); }", days)
        elif do < .94:
            nets[i]['is'] = rnd.choice(['on', 'on', 'off', 'deaf', 'late'])
        else:
            for other in dev:
                other.evaluate("() => { _pcFailed = 0; sendPcCopy(); }")
        if rnd.random() < .3:
            pg.evaluate(SETTLE)
    for n in nets:
        n['is'] = 'on'
    for _ in range(3):
        for pg in dev:
            pg.evaluate(SETTLE)
    end = [pg.evaluate(ALL) for pg in dev]
    for k in end[0]:
        same('own things, seed %d: the same on all: %s' % (seed, k), [e.get(k) for e in end[1:]], [end[0][k]] * 2)
    e = end[0]
    for kind, book in lists.items():
        ids = {'goals': 'g', 'categories': 'k', 'exercisePresets': 'e', 'custom': 'f'}[kind]
        got = {o['id'][1:]: o for o in e[kind] if o['id'][0] == ids and o['id'][1:].isdigit()}
        same('  each has its own: ' + kind, got, book)
    same('  and foods that came with the app', {f: (e['overrides'].get(f) or {}).get('cal') for f in over}, over)
    same('  settings of Weight', {k: e['body'][k] for k in body}, body)
    same('  days skipped', {d: [bool(e['hist'].get(d, {}).get('skip')), bool(e['body']['days'].get(d, {}).get('s'))] for d in skips}, {d: [v[1]] * 2 for d, v in skips.items()})
    ate = {d: r for d, r in list(e['hist'].items()) + [(e['day']['date'], e['day'])]}
    same('  temporary foods, eaten and there', {d: {f: (ate[d]['servings'].get(f), f[0] != 't' or [t['id'] for t in (e['custom'] if f in kept else ate[d]['temp'])].count(f) == 1) for f in b} for d, b in eaten.items() if d in ate},
         {d: {f: (n, True) for f, n in b.items()} for d, b in eaten.items()})
    same('  and only those saved for good are in the library', sorted(o['id'] for o in e['custom'] if o['id'][0] == 't'), sorted(kept))
    same('  and none that was deleted', [f for d, r in ate.items() for f in r['servings'] if f[0] == 't' and f not in eaten.get(d, {})], [])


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

        def post(body, method='POST', path='copy', origin=serve.ORIGIN):
            ask = urllib.request.Request('http://127.0.0.1:%d/%s' % (port, path), body, {'Origin': origin}, method=method)
            try:
                with urllib.request.urlopen(ask, timeout=10) as a:
                    return a.status, a.read()
            except urllib.error.HTTPError as e:
                return e.code, e.read()

        def hand(r):
            q = r.request
            if q.url == PAGE:
                return r.fulfill(body=html, content_type='text/html; charset=utf-8')
            if ':8445/copy' not in q.url:
                return r.abort()
            try:
                code, body = post(q.post_data_buffer, q.method)
            except OSError:
                return r.abort()
            if q.method == 'POST' and code == 200:
                met['taken' if b'"taken"' in body else 'another was first'] += 1
            r.fulfill(status=code, body=body, headers={'Content-Type': 'application/json', 'Access-Control-Allow-Origin': serve.ORIGIN})

        browser = p.chromium.launch()

        def phone(net=None, itself=None):
            """net: {'is': 'on', 'off', 'deaf' or 'late'}; deaf: what is sent arrives, the answer does not;
            late: neither, until the next save that gets through, just before it"""
            # itself: 'Android' or 'PC', a browser that joins by itself; the others are switched on by the check
            c = browser.new_context(viewport={'width': 412, 'height': 840}, service_workers='block',
                                    user_agent='Mozilla/5.0 (Linux; Android 10; K) Chrome/140' if itself == 'Android' else None)
            if not itself:
                c.add_init_script("localStorage.getItem('mpv7_pcCopy') ?? localStorage.setItem('mpv7_pcCopy', '\"off\"')")
            c.add_init_script('window.Worker = class { postMessage() {} terminate() {} };')      # no planner
            c.add_init_script('{ const every = setInterval; window.setInterval = (f, ms) => ms === 15000 ? 0 : every(f, ms); }')  # it looks when the check says so
            c.add_init_script(CLOCK)

            def through(r):
                mode = net['is'] if net and ':8445/copy' in r.request.url else 'on'
                if mode == 'off':
                    return r.abort()
                if mode == 'deaf':
                    class Lost:
                        request = r.request

                        @staticmethod
                        def fulfill(**k):
                            met['unheard'] += 1
                            r.abort()
                        abort = staticmethod(r.abort)
                    return hand(Lost)
                if net and ':8445/copy' in r.request.url and r.request.method == 'POST':
                    if mode == 'late':
                        net.setdefault('held', []).append(r.request.post_data_buffer)
                        return r.abort()
                    for body in net.pop('held', []):
                        met['late'] += 1
                        post(body)
                hand(r)
            c.route('**/*', through)
            pg = c.new_page()
            pg.on('pageerror', lambda e: same('no error on the page: %s' % e, False))
            pg.goto(PAGE)
            return pg

        def on_pc():
            try:
                with open(kept, encoding='utf-8') as f:
                    d = json.load(f)
                return {k: v for k, v in d.items() if k not in ('rev', 'acks', 'day', 'at')}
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
            same(what, [said[:12], pg.evaluate('() => S.custom.length')], ['Brought back', foods or a.evaluate('() => S.custom.length')])
            return pg

        def cal(n):
            return "() => { patchFood('c1', f => ({...f, cal: %d})); dayChanged(); }" % n

        up()
        # The assistant's way to Claude, with a stand-in for it: who is answered, and what the app hears when Claude is not there
        chat, real_ask = json.dumps({'instructions': 'Hi', 'tools': [], 'talk': [{'who': 'user', 'text': 'Chili'}]}).encode(), serve.ask_claude

        def no_time(d, exe):
            raise serve.NoAnswer('Claude has no time now')
        for what, claude, does, body, origin, should in (
                ('is answered', 'x', lambda d, exe: [d['talk'][0]['text']], chat, serve.ORIGIN, (200, {'ok': True, 'output': ['Chili']})),
                ('from another page is refused', 'x', real_ask, chat, 'https://other.test', (403, {'ok': False, 'error': serve.APP_ONLY})),
                ('that is no chat is refused', 'x', real_ask, b'{"talk": []}', serve.ORIGIN, (400, {'ok': False, 'error': 'That is not a chat'})),
                ('without a Claude on the PC says so', None, real_ask, chat, serve.ORIGIN, (503, {'ok': False, 'error': 'No Claude on the PC'})),
                ('at the plan\'s limit says so', 'x', no_time, chat, serve.ORIGIN, (503, {'ok': False, 'error': 'Claude has no time now'}))):
            srv.claude, serve.ask_claude = (lambda c=claude: c), does
            code, said = post(body, path='ask', origin=origin)
            same('a question ' + what, (code, json.loads(said)), should)
            same('  and /status knows of Claude', json.loads(post(None, 'GET', 'status')[1])['ai'], bool(claude))
        serve.ask_claude = real_ask

        def told(*tools):
            try:
                return serve.items(b'\n'.join(json.dumps(m).encode() for m in (
                    {'type': 'system', 'subtype': 'init', 'tools': tools}, {'type': 'result', 'structured_output': {'calls': [], 'say': 'Hi'}})))[0]['content'][0]['text']
            except serve.NoAnswer:
                return None
        same('a Claude that can search counts, one that can read files too does not', [told('StructuredOutput', 'WebSearch'), told('WebSearch', 'Read')], ['Hi', None])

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
        said = d.evaluate('() => setPcCopy(true)')                # the question is answered with no
        same('a food typed on it first: it asks, and no leaves both as they are',
             [said[:9], d.evaluate('() => [S.custom.length, pcCopyOn()]'), len(on_pc()['custom'])], ['Still off', [1, False], 12])
        d.on('dialog', lambda q: q.accept())
        d.evaluate('() => setPcCopy(true)')
        same('  and yes brings the foods, goals and days of the others', d.evaluate(ALL), a.evaluate(SETTLE) or a.evaluate(ALL))

        same('a copy with one damaged entry is refused, a sound one is not', a.evaluate(DAMAGE), [])
        name = "async n => { patchFood('c12', f => ({...f, name: n + (n === 'Half' ? '\\ud83c' : '')})); saveState(); await sendPcCopy(); }"
        was = a.evaluate("() => getFoodById('c12').name")
        a.evaluate(name, 'Half')
        same('half an emoji in a name does not stop the sharing', [f['name'] for f in on_pc()['custom'] if f['id'] == 'c12'], ['Half\ud83c'])
        a.evaluate(name, was)

        os.utime(kept, (time.time() - 90000,) * 2)               # yesterday's, so the next save puts it aside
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
        slow_and_full(phone, back)
        no_room(phone)
        gone_meanwhile(phone)
        still_waiting(phone)
        closed_waiting(phone)
        ended_in_the_other_window(phone)
        target_of_both(phone)
        put_away(phone)
        open_meanwhile(phone)
        forms_meanwhile(phone)
        brought_back(phone, post, kept)

        with open(kept, encoding='utf-8') as f:
            was = {k: v for k, v in json.load(f).items() if k not in ('rev', 'acks', 'day', 'at')}
        with open(kept, 'w', encoding='utf-8') as f:
            json.dump(was, f)
        e = phone()
        e.evaluate(FILL)
        e.evaluate("() => { logWeight(todayStr(), 171); saveState(); LS.set(lk('pcCopy'), true); }")
        e.reload()
        arrives('switched on before there was sharing, the copy from then too: the phone goes on, and over it', e)
        with open(os.path.join(data, 'asked.json'), encoding='utf-8') as f:
            same('the PC notes who asked and what came of it', {'PC: GET, answered', 'PC: POST, saved'} <= set(json.load(f)))
        for part in (two_months_away, a_date_twice, by_itself, together, own_things):
            for c in browser.contexts:                               # one still open looks again a second later, and puts its old plate where these begin anew
                c.close()
            part(phone, up, down, data)
        print('%d wrong' % wrong)
        sys.stdout.flush()
        down()
    os._exit(1 if wrong else 0)


if __name__ == '__main__':
    main()
