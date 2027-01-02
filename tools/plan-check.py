"""Eats made-up days by the cards, in a hidden browser, and holds the app to what each card said.

    python tools/plan-check.py [SEED] [--seconds 30] [--page docs/index.html] [--lib FILE]

A tap on a card that fits asks nothing and costs no step; one with +N asks, and the score moves by exactly N; and who only
taps what fits ends the day with every goal met. Before each tap the food's page is read: the day it promises, the foods it rules out and
the goals it loosens have to be what comes of it, and no goal's words may go against its own numbers. The first tap often comes before the planner has answered. In between a food is taken off or skipped, exercise typed. Each day has a calorie
target, goals and food values of its own, made up around his library (the PC copy, when it is there); a third have the variety and cost
goals on, over a made-up week, and there the lines under the week have to say what the goals do; a third have goals he would add himself, typed into the
dialog, of every kind and size, some with numbers for a few foods only: those wait, unloosened, until half of the foods have one. Now and then a food
is archived in its Edit and brought back with Undo. Real taps on the real page: solver-check looks at
the planner by itself. Two seeds at a time, each a process of its own.
"""
import argparse
import json
import os
import random
import re
import sys
import time
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
COPY = os.path.join(HERE, 'pc-copy', 'data', 'food-library-copy.json')     # his foods as the phone last sent them; not in git
URL = 'https://meals.test/'      # no such place: the page is handed over below, nothing leaves the PC

PAGE = r"""
window.__open = () => !document.getElementById('overlay').classList.contains('h');
window.__settle = async () => {                         // the cards, their +N and the steps have come to rest
  const end = performance.now() + 60000, busy = () => _computing || _incComputing || _restrictWorker || _pushWorker || _fewest || _waiting.length;
  for (let calm = 0; calm < 2; calm = busy() ? 0 : calm + 1) { if (performance.now() > end) return false; await new Promise(r => setTimeout(r, 15)); }
  return true;
};
window.__look = () => {
  const st = computeStats();
  return {score: totalSteps(S.relaxSteps), met: hasEaten() && allGoalsMet(st.sums, st.avgs), cal: st.rawCal, ate: Object.values(S.servings).reduce((a, b) => a + b, 0),
    plate: Object.keys(S.servings), banner: document.getElementById('recompute-banner').textContent,
    dialog: __open() ? document.getElementById('mbox').innerText.replace(/\s+/g, ' ') : '',
    cards: [...document.querySelectorAll('[data-food]')].map(c => { const f = getFoodById(c.dataset.food), n = servingsOf(f.id);
      return {id: f.id, name: f.name, fits: !c.matches('.no'), skip: c.matches('.skip'), push: c.querySelector('.push')?.textContent || '', full: n >= maxServingsOf(f), over: n > maxServingsOf(f)}; })};
};
window.__day = async (lib, d) => {                         // a fresh day with goals and foods of its own
  if (__open()) closeModal();
  applyLibrary(lib);
  S.servings = {}; S.exCals = 0; S.excluded = {}; S.relaxSteps = {}; S.trackingMode = false; S.temp = []; S.body.on = false;
  HIST = {}; LS.del(lk('week_reset'));
  if (d.week) {                                         // the parked goals on, families and prices for the foods, some days behind him
    const w = d.week;
    for (const g of S.goals) if (g.id in w.goals) { g.enabled = w.goals[g.id] > 0; if (g.enabled) g.threshold = w.goals[g.id]; }
    for (const [id, [tags, cost]] of Object.entries(w.foods)) patchFood(id, x => ({...x, vtags: tags.length ? tags : undefined, extras: {...x.extras, cost}}));
    w.days.forEach((servings, i) => { HIST[addDays(todayStr(), -1 - i)] = {servings, exCals: 0, temp: [], completionPct: 1, relaxScore: 0}; });
  }
  LS.set(lk('hist'), HIST); _trailCache = null;
  LS.set(lk('barMode'), d.edges ? 'restrict' : 'health');
  S.categories.forEach(c => c.collapsed = false);
  for (const g of S.goals) { if (g.id === 'cal') { g.goal = d.cal; g.range = d.range; } if (g.id === 'meals') g.enabled = d.meals; else if (d.off.includes(g.id)) g.enabled = false; }
  for (const [id, by] of Object.entries(d.foods)) { const f = getFoodById(id); if (f) patchFood(id, x => ({...x, cal: Math.round(f.cal * by), maxServings: d.most[id]})); }
  const own = d.own || [];                              // both-check has none
  if ('wt' in d) S.body.wt = d.wt;
  for (const o of own) {                              // a goal of his own, by hand, and then the foods' numbers for it
    openGoalEditModal();
    const form = document.querySelector('#mbox form'), put = (name, v, what) => { const e = form.elements[name]; e.value = v; e.dispatchEvent(new Event(what, {bubbles: true})); };
    put('type', o.type, 'change'); put('name', o.name, 'input'); put('unit', o.unit, 'input');
    if (o.group) put('targetCategory', o.group, 'input');
    if (o.per) put('per', o.per, 'change');
    put('gparam1', o.v, 'input');
    if (!form.checkValidity()) throw new Error('the goal dialog refuses ' + JSON.stringify(o).slice(0, 90));
    form.requestSubmit(); closeModal();
    const g = S.goals.at(-1);
    if (g.name !== o.name) throw new Error('the goal dialog adds nothing');
    for (const [id, v] of Object.entries(o.foods)) patchFood(id, x => ({...x, extras: {...x.extras, [g.id]: v}}));
    await new Promise(r => setTimeout(r, 3));           // its id is the time
  }
  dayChanged();
  return S.goals.slice(-own.length || S.goals.length).filter(g => (g.type === 'min' || g.type === 'max') && restThr(g) >= .7 && (g.per || restThr(g) % 1 || restThr(g) >= 10) && relaxStep(g) > restThr(g) * .15)
    .map(g => `${g.type} ${restThr(g)}: ${relaxStep(g)} a step`);
};
window.__goals = () => { const st = computeStats(); return goalsOn().map(g => { const i = goalInfo(g, st); return `${g.name} ${i.now} / ${i.aim}`; }); };
window.__sheet = id => {                                // what a food's page says of today, and of the day with one more of it
  openFoodSheet(id);
  const box = document.getElementById('mbox'), say = box.querySelector('#sheet-say').textContent;
  const day = [...box.querySelectorAll('.sh-row:not(.h)')].map(r => r.children[0].textContent + ' ' + r.children[2].textContent);
  closeModal();
  return {say, day, steps: {...S.relaxSteps}};
};
window.__clash = () => {                                // the words of a goal against the two numbers beside them, as he reads them
  const st = computeStats(), n = t => +t.replace(/[^\d.-]/g, '');
  return goalsOn().map(g => [g, goalInfo(g, st)]).filter(([g, i]) => i.now !== '–' && (g.type === 'range' ? / to go|over/.test(i.say) && /^0 /.test(i.say)
    : i.cap ? (i.tone === 'bad') !== (n(i.now) > n(i.aim)) : (i.tone === 'ok') !== (n(i.now) >= n(i.aim)))).map(([g, i]) => `${g.name} ${i.now} / ${i.aim}: ${i.say}`);
};
window.__waits = () => {                                // a floor most foods have no number for: not planned, not loosened, and the day says how many are missing
  renderDay(computeStats());                            // drawn only while it is open
  const all = allFoods().filter(f => !f.archived && (f.isBase || f.isPerm)), rows = [...document.querySelectorAll('#day-goals .a-line')], out = [];
  for (const g of S.goals) {
    if (g.enabled === false || !['min', 'avg_min'].includes(g.type) || g.default) continue;
    const none = all.filter(f => f.extras?.[g.id] === undefined).length, waits = none > all.length / 2;
    const row = rows.find(l => l.firstChild.textContent.startsWith(g.name + ' ')), say = row?.querySelector('button')?.textContent || '';
    if (say !== (waits ? `Fill in ${none} foods` : '') || dayQuestion().goals.some(x => x.id === g.id) === waits || waits && S.relaxSteps[g.id]) out.push(`${g.name}, ${none} of ${all.length} without: "${say}", ${S.relaxSteps[g.id] || 0} steps`);
  }
  const was = goalsPlanned().length, temp = S.temp;        // foods of today are gone when the day is judged: they decide nothing
  S.temp = [...temp, ...all.map(f => ({id: 'gap ' + f.id, name: 'x', cal: 100, extras: {}}))];
  if (goalsPlanned().length !== was) out.push('foods for today only change which goals are planned');
  S.temp = temp;
  return out;
};
window.__putBack = id => {                              // Archive in Edit food, then Undo: in its old place on the plate too
  const now = () => JSON.stringify([Object.entries(S.servings), Object.keys(S.excluded).sort(), S.custom.find(f => f.id === id), S.overrides[id]]), was = now();
  openEditModal(id);
  document.getElementById('btn-archfood').click();
  const gone = !servingsOf(id) && !!getFoodById(id).archived, bar = document.getElementById('undo');
  bar?.querySelector('button').click();
  return gone && bar && now() === was ? '' : `${gone ? '' : 'still there; '}${was} / ${now()}`.slice(0, 400);
};
window.__week = () => {                                 // the lines under the week, red or amber just when that goal is missed as it stands today
  if (S.skipDay) return [];
  const box = document.createElement('div'); box.innerHTML = weekHtml(computeStats());
  const line = name => [...box.querySelectorAll('.a-line')].find(l => l.firstChild.textContent.startsWith(name + ' ')), out = [];
  const families = {}; let all = 0;
  for (const day of [...weekWindowDates().slice(1).map(d => HIST[d]), S]) for (const [id, n] of Object.entries(day.servings)) {
    const f = getFoodById(id); if (!f || !n) continue;
    all += n; for (const t of vtagsOf(f)) families[t] = (families[t] || 0) + n;
  }
  for (const g of S.goals.filter(g => g.enabled !== false)) {
    if (g.weekly) { const l = line(g.name + ' this week'), spent = trailingSpend(g) + computeStats().sums[g.id], miss = spent > g.threshold + 1e-9;
      if (!l || !!l.querySelector('b.c-bad') !== miss || / over$/.test(l.textContent) !== miss) out.push(`${miss ? 'missed' : 'met'}: ${l?.textContent}`); }
    if (g.type === 'variety_min') { const l = line('Food families'), miss = Object.keys(families).length < effThr(g);
      if (!l || !!l.querySelector('b.c-warn') !== miss) out.push(`${miss ? 'missed' : 'met'}: ${l?.textContent}`); }
    if (g.type === 'variety_max') { const l = line('Most eaten family'), miss = Object.values(families).some(n => n >= 3 && n * 100 > effThr(g) * all + 1e-7);
      if (!l || !!l.querySelector('b.c-bad') !== miss) out.push(`${miss ? 'missed' : 'met'}: ${l?.textContent}`);
      else if (miss && +l.textContent.match(/, (\d+)%/)[1] <= effThr(g)) out.push(`red, but no number above the limit: ${l.textContent}`); }
  }
  return out;
};
window.__hurry = (skip, ex, pick) => {                  // on the empty plate, before the planner has answered: skips, exercise, and a tap on a card that seems to fit
  for (const id of skip) ACT.skip(id);
  if (ex) { const e = document.getElementById('ex-input'); e.value = ex; e.dispatchEvent(new Event('input', {bubbles: true})); }
  const fits = [...document.querySelectorAll('[data-food]:not(.no):not(.skip)')], c = fits[Math.floor(pick * fits.length)];
  if (!c) return null;
  const name = getFoodById(c.dataset.food).name, early = _computing || _incComputing;
  c.click();
  return {name, early};
};
0;                                                      // a function as the last value would be called
"""


def main():
    a = argparse.ArgumentParser()
    a.add_argument('seed', nargs='?', type=int, default=1)
    a.add_argument('--seconds', type=float, default=30)
    a.add_argument('--page', default=os.path.join(HERE, '..', 'docs', 'index.html'))
    a.add_argument('--lib', default=COPY if os.path.exists(COPY) else '')
    a = a.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    html = open(a.page, encoding='utf-8').read()

    from playwright.sync_api import sync_playwright
    rng, trail, found, did = random.Random(a.seed), [], {}, Counter()

    def fault(what, more=''):
        did['faults'] += 1
        found.setdefault(what, [0, list(trail), more])[0] += 1

    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={'width': 412, 'height': 840}, service_workers='block')
        ctx.route('**/*', lambda r: r.fulfill(body=html, content_type='text/html; charset=utf-8') if r.request.url == URL else r.abort())
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: fault('error: ' + str(e)[:200]))
        pg.goto(URL)
        pg.evaluate(PAGE)
        lib = json.load(open(a.lib, encoding='utf-8')) if a.lib else pg.evaluate('libraryData()')

        def rest():
            if not pg.evaluate('__settle()'):
                fault('never settles')
            for c in pg.evaluate('__clash()'):
                fault('a goal’s words do not go with its numbers', c)
            for c in pg.evaluate('__waits()'):
                fault('a goal that waits for numbers, or should not', c)
            for c in pg.evaluate('__week()'):
                fault('a line under the week does not go with its goal', c)
            return pg.evaluate('__look()')

        def tap(card):
            page = pg.evaluate('id => __sheet(id)', card['id'])
            pg.evaluate("id => document.querySelector(`[data-food='${CSS.escape(id)}']`).click()", card['id'])
            return page

        def kept(page, card, was, now):                      # what the food's page said, against the day that came of the tap
            steps = pg.evaluate('({...S.relaxSteps})')
            did['pages'] += 1
            if 'moves today' in page['say']:
                said = sum(int(x.replace('−', '-')) for x in re.findall(r' ([+−]\d+)(?=[,.])', page['say'].split(': ', 1)[1]))
                if said != now['score'] - was['score']:
                    fault('the goals on the page of a food do not add up to what it cost', page['say'])
            if steps != page['steps']:
                return
            day = pg.evaluate('__goals()')
            if day != page['day']:
                fault('the day with one more is another than its page said', str([x for x in zip(page['day'], day) if x[0] != x[1]]))
            open_ = lambda look: {c['id'] for c in look['cards'] if c['fits'] and not c['skip'] and not c['full']} - {card['id']}
            m = re.search(r'rules out (nothing else|(\d+) of the (\d+))', page['say'])
            if m:
                did['edges'] += 1
                lost = len(open_(was) - open_(now))
                if int(m[2] or 0) != lost or m[3] and int(m[3]) != len(open_(was)):
                    fault('a food rules out another number than its page said', '%s It was %d of %d' % (page['say'], lost, len(open_(was))))

        start = time.time()
        while time.time() - start < a.seconds:
            ids = pg.evaluate('allFoods().map(f => f.id)')
            day = {'cal': rng.randrange(1500, 2600, 10), 'range': rng.choice([25, 75, 75, 150]), 'meals': rng.random() < .3, 'edges': rng.random() < .5,
                   'off': rng.sample(['sugar', 'fiber', 'satfat', 'sodium'], rng.choice([0, 0, 1, 2])),
                   'foods': {i: rng.uniform(.7, 1.4) for i in ids}, 'most': {i: rng.choice([1, 2, 2, 3]) for i in ids}}
            if rng.random() < .35:
                kinds = ['grains', 'dairy', 'fruit', 'meat', 'beans', 'nuts', 'shake', 'pizza', 'greens', 'soup']
                day['week'] = {'goals': {'cost': rng.choice([0, 40, 70]), 'vdiv': rng.choice([0, 6, 8, 12]), 'vrep': rng.choice([0, 20, 25, 40])},
                               'foods': {i: [rng.sample(kinds, rng.choice([0, 1, 1, 2, 3])), rng.randrange(20, 600) / 100] for i in ids},
                               'days': [{i: rng.choice([1, 1, 2]) for i in rng.sample(ids, min(len(ids), rng.randint(3, 7)))} for _ in range(rng.randint(0, 7))]}
                did['weeks'] += 1
            day['own'], day['wt'] = [], rng.choice([0, 172.4])
            if rng.random() < .35:
                for n in range(rng.choice([1, 1, 2, 3])):
                    size, kind = rng.choice([.9, 2.4, 9, 28, 420, 3400]), rng.choice(['min', 'min', 'max', 'max', 'avg_min', 'avg_max', 'count_min'])     # what a day of it is, about
                    per, v = '', size
                    if kind == 'count_min':
                        v = rng.choice([1, 2, 3])
                    elif kind[:3] == 'avg':
                        v = round(size / 5 * rng.uniform(.7, 1.3), 2)
                    elif rng.random() < .3 and day['wt']:
                        per = rng.choice(['weight', 'cal'])
                        v = round(size / (78 if per == 'weight' else 2), 2)
                    day['own'].append({'name': 'Own %d' % n, 'unit': rng.choice(['', 'mg', 'g']), 'type': kind, 'v': v, 'per': per,
                                       'group': rng.choice(pg.evaluate('S.categories.map(c => c.id)')) if kind == 'count_min' else '',
                                       'foods': {} if kind == 'count_min' else {i: rng.choice([0, 1, 1, 1]) * float('%.2g' % (size / 5 * rng.uniform(.2, 2))) for i in ids}})
                    if kind in ('min', 'avg_min') and rng.random() < .6:
                        few, own = rng.random(), day['own'][-1]
                        own['foods'] = {i: v for i, v in own['foods'].items() if rng.random() < few}
                        did['goals with gaps'] += 1
                did['own goals'] += len(day['own'])
            for c in pg.evaluate('([l, d]) => __day(l, d)', [lib, day]):
                fault('a step is far more than a tenth of its goal', c)
            trail[:] = ['%d ± %d cal%s, off: %s' % (day['cal'], day['range'], ', 2 meals' if day['meals'] else '', ' '.join(day['off']) or 'none')]
            if 'week' in day:
                trail.append('the week: %s, %d days behind' % (', '.join('%s %d' % x for x in day['week']['goals'].items() if x[1]) or 'no goals', len(day['week']['days'])))
            for o in day['own']:
                trail.append('own goal: %s %s %s %s' % (o['type'], o['v'], o['per'], o['group']))
            did['days'] += 1
            tame = rng.random() < .4                         # taps only what fits, and never past a food's limit
            if rng.random() < .6:
                skip, ex = rng.sample(ids, rng.choice([0, 0, 2, 5])), rng.choice([0, 0, 150, 400])
                h = pg.evaluate('([s, e, p]) => __hurry(s, e, p)', [skip, ex, rng.random()])
                now = rest()
                if h:
                    trail.append('skip %d, exercise %d, and at once a tap on %s' % (len(skip), ex, h['name']))
                    did['hurried' if h['early'] else 'hurried, but too late'] += 1
                    if now['dialog']:
                        did['hurried, asked'] += 1
                        pg.evaluate('closeModal()')
                        now = rest()
                    elif now['ate'] != 1:
                        fault('a hurried tap was not counted')
                    elif now['score']:
                        fault('a hurried first tap cost steps, unasked', '0 to %d' % now['score'])
            else:
                now = rest()
            for _ in range(40):
                was = now
                if was['met'] and rng.random() < .5 or not was['cards'] or 'cannot finish' in was['banner']:
                    break
                r = rng.random()
                fit = [c for c in was['cards'] if c['fits'] and not c['skip'] and not c['full']]
                full = [c for c in was['cards'] if c['fits'] and not c['skip'] and c['full']]
                no = [c for c in was['cards'] if not c['fits']]
                if not tame and r < .06 and was['plate']:
                    i = rng.choice(was['plate'])
                    trail.append('one off: ' + i)
                    pg.evaluate("id => document.querySelector(`#plate [data-act=less][data-id='${CSS.escape(id)}']`).click()", i)
                    now = rest()
                    if now['score'] > was['score'] and not any(c['id'] == i and (c['over'] or c['skip']) for c in was['cards']):   # those no plan can put back
                        fault('a food taken off, and the score went up', '%d to %d' % (was['score'], now['score']))
                elif not tame and r < .08 and was['plate']:
                    i = rng.choice(was['plate'])
                    trail.append('archived and back: ' + i)
                    said = pg.evaluate('id => __putBack(id)', i)
                    did['archived and back'] += 1
                    if said:
                        fault('Undo of Archive leaves another day', said)
                    now = rest()
                elif not tame and r < .12:
                    if rng.random() < .5 and fit:
                        c = rng.choice(fit)
                        trail.append('skip ' + c['name'])
                        pg.evaluate("id => { ACT.skip(id); if (__open()) closeModal(); }", c['id'])
                    else:
                        ex = rng.choice([0, 150, 400])
                        trail.append('exercise %d' % ex)
                        pg.evaluate("v => { const e = document.getElementById('ex-input'); e.value = v; e.dispatchEvent(new Event('input', {bubbles: true})); e.dispatchEvent(new Event('change', {bubbles: true})); }", ex)
                    now = rest()
                elif not tame and r < .3 and no:
                    c = rng.choice(no)
                    trail.append('tap %s (%s)' % (c['name'], c['push']))
                    page = tap(c)
                    now = rest()
                    did['+N'] += 1
                    if not now['dialog']:
                        fault('a card that does not fit went in unasked')
                        continue
                    n = pg.evaluate("document.getElementById('btn-relax-add')?.innerText || ''")
                    if not n:
                        trail.append('cannot go in at all')
                        pg.evaluate('closeModal()')
                    else:
                        if c['push'] and '≥' not in c['push'] and '(%s)' % c['push'] not in n:
                            fault('the card and its button do not agree', c['push'] + ' / ' + n)
                        pg.evaluate("document.getElementById('btn-relax-add').click()")
                        n = int(n.split('(')[1].strip(')').replace('−', '-'))
                    now = rest()
                    if n != '' and now['score'] != was['score'] + n:
                        fault('the score moved by another number than the card said', '%d %+d, is %d' % (was['score'], n, now['score']))
                    elif n != '':
                        kept(page, c, was, now)
                elif fit or full:
                    c = rng.choice(full if full and not tame and rng.random() < .1 or not fit else fit)
                    if tame and c['full']:
                        break
                    trail.append('tap %s%s' % (c['name'], ' (past its limit)' if c['full'] else ''))
                    page = tap(c)
                    now = rest()
                    kind = ' past its limit' if c['full'] else ''
                    did['fits' + kind] += 1
                    if now['dialog']:
                        if c['fits']:
                            fault('a card%s that fits asked something' % kind, now['dialog'][:150])
                        pg.evaluate('closeModal()')
                        now = rest()
                    elif now['ate'] != was['ate'] + 1:
                        fault('a tap was not counted')
                    else:
                        kept(page, c, was, now)
                    if now['score'] > was['score']:
                        fault('a card%s that fits cost steps, unasked' % kind, '%d to %d' % (was['score'], now['score']))
                else:
                    break
            if now['met']:
                did['finished'] += 1
            elif tame and now['ate'] and not any(c['fits'] and not c['full'] and not c['skip'] for c in now['cards']):
                fault('nothing fits any more, and the goals are not met')
        print('seed %d: %s' % (a.seed, ', '.join('%s %d' % x for x in did.items())))
        for what, (n, how, more) in found.items():
            print('\n* %s (%d times)  %s' % (what, n, more))
            for h in how:
                print('    ' + h)
        sys.stdout.flush()
        os._exit(1 if found else 0)      # closing the browser can take 15 s


if __name__ == '__main__':
    main()
