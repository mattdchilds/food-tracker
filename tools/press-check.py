"""Presses everything in the app at random, in a hidden browser, and watches for faults.

    python tools/press-check.py [SEED] [--seconds 50] [--wide] [--page docs/index.html] [--lib FILE]

A press, a number or name typed, a day that goes by, a reload; the assistant is a stand-in that uses every tool, and its answers come while other things are pressed. After each: no error, what
is on the screen reads as words and numbers and fits the window, what is changed in place is as if drawn anew, a redraw takes nothing from under the finger, what is in memory is saved, a finished day keeps its
calories, a reload brings back the same day, and the steps held are the fewest that will do. What it reports is a lead, with the
presses before it: on a full PC "never settles" may only be slow. Two seeds at a time, each a process of its own.
--wide is the PC's window, with the day at the left and the foods as cards (an even seed starts there) or as a table (an odd one).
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

INIT = r"""
(() => {
  const R = Date, off = () => +(localStorage.getItem('__off') || 0);
  window.Date = class extends R { constructor(...a) { a.length ? super(...a) : super(R.now() + off()); } static now() { return R.now() + off(); } };
  window.__asked = 0;
  window.confirm = () => { window.__asked++; return (window.__r || Math.random)() < .7; };
})();
"""

PAGE = r"""
window.__rnd = seed => () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
window.__kcal = () => allFoods().reduce((n, f) => n + f.cal * servingsOf(f.id), 0);
window.__hist = d => { const r = HIST[d]; return r ? plateOf(r).reduce((n, [f, s]) => n + f.cal * s, 0) : 0; };
window.__state = () => JSON.stringify([S.goals, S.overrides, S.custom, S.exercisePresets, S.categories, S.sort, S.body, S.servings, S.exCals, S.excluded, S.trackingMode, S.skipDay, S.relaxSteps, S.temp, S.dayDate]);
window.__idle = () => {
  if (dialogOpen()) { closeModal(); return false; }   // each tap that waited may ask something, the last one too: no to all. While one asks, the steps wait. The redraw, and the day's own question, come a moment after
  return !_computing && !_incComputing && !_restrictWorker && !_pushWorker && !_fewest && !_waiting.length;
};
window.__drawn = new Set();
{ const real = draw; window.draw = (el, html, ready) => {                   // changed in place must be the same as drawn anew
  real(el, html, ready);
  const t = document.createElement('template'); t.innerHTML = html; ready?.(t.content);
  const a = [...el.childNodes], b = [...t.content.childNodes], i = a.findIndex((x, i) => !b[i] || !x.isEqualNode(b[i]));
  if (a.length !== b.length || i >= 0) __drawn.add('changed in place is not what it should show: ' + el.id + ' ' + (a[i]?.textContent || '').slice(0, 80));
}; }
window.__faults = () => {
  const out = [...__drawn], text = document.body.innerText;
  const odd = text.match(/.{0,40}(NaN|undefined|\bnull\b|Infinity|\[object).{0,30}/); if (odd) out.push('odd words: ' + odd[0]);
  if (document.documentElement.scrollWidth > innerWidth) out.push('page wider than the window');
  const box = document.getElementById('mbox'), open = !document.getElementById('overlay').classList.contains('h');
  if (open && box.scrollWidth > box.clientWidth + 1) out.push('dialog wider than the window: ' + box.querySelector('h2')?.textContent);
  if (open && box.querySelector('[name=cal]')) for (const e of box.querySelectorAll('form input')) if (e.value && e.value === e.defaultValue && !e.validity.valid) out.push('the food form refuses what the food has: ' + e.name.slice(0, 12) + ' ' + e.value);
  const date = open && document.getElementById('wt-date'); if (date && date.max !== todayStr()) out.push('Weight is open for ' + date.max + ', today is ' + todayStr());
  const keep = {goals: S.goals, overrides: S.overrides, custom: S.custom, exPresets: S.exercisePresets, categories: S.categories, sort: S.sort, body: S.body};
  const flat = gs => JSON.stringify(mergeGoals(gs).map(g => Object.entries(g).sort()));   // opening gives a goal its unused defaults back
  for (const [k, v] of Object.entries(keep)) { const was = localStorage.getItem(lk(k));
    if (was !== null && was !== JSON.stringify(v) && !(k === 'goals' && flat(JSON.parse(was)) === flat(v))) out.push('not saved: ' + k); }
  const day = slateOf(S.dayDate);
  if (day) for (const k of ['servings', 'exCals', 'excluded', 'trackingMode', 'skipDay', 'relaxSteps', 'temp'])
    if (JSON.stringify(day[k]) !== JSON.stringify(S[k])) out.push('not saved: today, ' + k);
  if (S.skipDay && (!S.trackingMode || totalSteps(S.relaxSteps))) out.push('a day not tracked is still planned');
  const all = new Set(allFoods().map(f => f.id)), any = new Set(allFoods({includeArchived: true}).map(f => f.id));
  for (const [id, n] of Object.entries(S.servings)) if (!(Number.isInteger(n) && n > 0)) out.push('servings of ' + id + ': ' + n); else if (!all.has(id)) out.push('eaten, but not among the foods');
  for (const id in S.excluded) if (!any.has(id)) out.push('skipped, but not among the foods');
  for (const [id, n] of Object.entries(S.relaxSteps)) if (!(Number.isInteger(n) && n > 0)) out.push('steps of ' + id + ': ' + n);
  for (const f of allFoods()) if (!(f.cal >= 0) || !f.name) out.push('a food without calories or name: ' + JSON.stringify(f).slice(0, 120));
  for (const g of S.goals) { const by = g.per === 'cal' ? dayCal(S.exCals) / 1000 : g.per === 'weight' ? (S.body.wt || 0) * .45359237 : 0;   // so much per 1,000 cal or kg, a 0 too
    if (by > 0 && g.rate >= 0 && Math.abs(baseThr(g) - g.rate * by) > .51) out.push(`goal ${g.id}: ${g.rate} by ${g.per}, but today ${baseThr(g)}`); }
  const by = sortCol(), own = document.getElementById('sort-sel').selectedOptions[0];
  if (!own || own.dataset.col === '' && own.textContent.slice(0, -2) !== (by.g ? shortName(by.g) : 'Name')) out.push('the list of orders says ' + own?.textContent + ', sorted by ' + S.sort);
  if (by.g) { const gaps = sortFoods(allFoods()).map(f => isGap(f, by.g)), i = gaps.indexOf(true); if (i >= 0 && gaps.lastIndexOf(false) > i) out.push('a food without a number stands before one that has it, sorted by ' + S.sort); }
  const big = document.querySelector('#top-cal .big')?.textContent; if (big !== num(__kcal())) out.push(`the top says ${big}, eaten is ${num(__kcal())}`);
  return out;
};
window.__step = async (rnd) => {
  const pick = a => a[Math.floor(rnd() * a.length)], wait = () => new Promise(r => setTimeout(r, 0));
  const over = document.getElementById('overlay'), open = !over.classList.contains('h');
  const before = __state(), day = S.dayDate, ate = __kcal(), asked = __asked, at = document.activeElement, old = __hist(day);
  const title0 = open ? document.querySelector('#mbox h2')?.textContent.slice(0, 22) || '?' : 'main page';
  const due = _waiting.reduce((n, id) => { const f = getFoodById(id); return n + (f && !f.archived && !isExcluded(id) && id !== _asking ? f.cal : 0); }, 0);   // tapped, the planner still at it: counts if the day ends now
  const key = k => document.activeElement.dispatchEvent(new KeyboardEvent('keydown', {key: k, bubbles: true, cancelable: true}));
  const early = []; let said, press = false, dom = document.body.innerHTML;
  if (rnd() < (open ? .02 : .04)) {                                      // time goes by, also with a dialog open
    const h = pick([5, 24, 24, 24, 72]); localStorage.setItem('__off', +(localStorage.getItem('__off') || 0) + h * 36e5);
    said = `${h} hours later`; window.dispatchEvent(new Event('focus'));
  } else if (!open && rnd() < .14) {                                     // straight to what is behind the menu
    const act = pick(['goals', 'goals', 'weight', 'weight', 'tabs', 'library', 'compare', 'presets', 'variety', 'sleep', 'skipdays', 'day', 'endday', 'resetday', 'resetweek']);
    said = 'menu, ' + act; ACT[act]();
    if (act === 'compare' && S.trackingMode && /right now/.test(document.getElementById('mbox').textContent) && allFoods().filter(f => !isExcluded(f.id)).length > 1) early.push('only tracking, and Compare says that nothing fits');
  } else if (open && rnd() < .06) { const esc = rnd() < .5; said = esc ? 'Escape' : 'beside the dialog'; if (esc) key('Escape'); else over.click(); if (_back) early.push('closed, and the focus not given back'); }
  else if (!open && rnd() < .06) {                                       // a food by its name, as on the PC
    const f = pick(allFoods().filter(f => !f.archived)), plain = f.name.trim(); key('Escape'); [...plain].forEach(key); said = 'typed ' + plain;
    const at = document.activeElement, hit = getFoodById(at.dataset.food);
    if (hit ? hit.name.trim().toLowerCase() !== plain.toLowerCase() : at.dataset.act !== 'fold') early.push(`typed ${plain}, found ${hit?.name || at.tagName}`);
    key('Enter');
  }
  else {
    const skip = '#lbtn-open2,#lbtn-new2,#lbtn-import,#lbtn-export,#lbtn-reauth2,#lbtn-unlink2,#pc-copy,#lib-banner *';
    const seen = [...(open ? document.getElementById('mbox') : document.body).querySelectorAll('button,input,select,textarea,[data-food]')]
      .filter(e => !e.disabled && !e.readOnly && !e.matches(skip) && e.getClientRects().length && (open || !e.closest('#overlay')));
    const cards = seen.filter(e => e.matches('.fc')), dots = seen.filter(e => e.closest('.fc') && !e.matches('.fc')), rest = seen.filter(e => !e.closest('.fc'));
    const r = rnd(), from = open ? seen : r < .35 && cards.length ? cards : r < .5 && dots.length ? dots : rest;
    const fields = open ? seen.filter(e => e.matches('input,select')) : [], e = fields.length && rnd() < .45 ? pick(fields) : pick(from);
    const title = open ? document.querySelector('#mbox h2')?.textContent + ': ' : '';
    const label = (e.getAttribute('aria-label') || e.closest('label')?.innerText || e.innerText || e.id || e.name || e.tagName).replace(/\s+/g, ' ').slice(0, 45);
    const set = v => { e.value = v; e.dispatchEvent(new Event('input', {bubbles: true})); e.dispatchEvent(new Event('change', {bubbles: true})); said = `${title}${label} = ${v}`; };
    if (e.matches('select')) set(pick([...e.options]).value);
    else if (e.matches('input') && e.type !== 'checkbox') set(
      e.type === 'number' ? pick(['', '0', '1', '2', '7.5', '180', '250', '600', '-5', '99999', String(+(+e.value * 1.1).toPrecision(4)), e.value])
      : e.type === 'range' ? pick(['0', '.35', '.6', '1']) : e.type === 'date' ? pick(['', addDays(todayStr(), -3), addDays(todayStr(), -1), todayStr(), addDays(todayStr(), 2)])
      : pick(['', '  ', 'Chili', 'A "b" <i>c</i> & \'d\'', 'Peanut butter, crunchy, no added sugar, from the big jar', 'Zoete', e.value]));
    else { press = e.type !== 'checkbox' && !e.matches('[data-bar][aria-pressed=true]') && !(e.type === 'submit' && e.form && !e.form.checkValidity()); said = title + (e.matches('.fc') ? 'card ' : '') + label;
      if (e.closest('#foods,#plate') && !_waiting.length && rnd() < .4) {         // an answer of the planner while the button is down
        render(); dom = document.body.innerHTML; if (!e.isConnected) early.push('a redraw takes away what is being pressed: ' + label); }
      e.click(); }
  }
  const form = open && !press && document.querySelector('#mbox form'), send = form && form.querySelector('[type=submit]');
  if (send && !send.disabled && rnd() < .3 && form.checkValidity()) { said += ', ' + send.innerText; send.click(); }
  await wait(); await wait(); await wait();
  const out = [...early, ...__faults()], app = document.getElementById('app'), up = !over.classList.contains('h');
  if (up && app.contains(document.activeElement)) out.push('a dialog is open, and Enter would press what is behind it');
  const box = document.getElementById('mbox'), page = document.documentElement, ex = document.getElementById('ex-input');
  if (page.scrollWidth > page.clientWidth || up && box.scrollWidth > box.clientWidth) out.push('it slides sideways');
  if (ex.value <= 5000 && ex.scrollWidth > ex.clientWidth) out.push('the exercise field cuts off its number');
  if (up) key('Tab');
  if (app.inert !== up) out.push(up ? 'Tab leaves the dialog' : 'the page stays dead behind a closed dialog');
  const kept = __hist(day) + (S.dayDate < day ? __kcal() : 0);          // ended early twice: the next real day is an earlier date, and takes the food along
  if (S.dayDate !== day && ate + due + old > 0 && Math.abs(kept - ate - due - old) > 1e-6) out.push(`day ${day}: ${ate} eaten, ${due} tapped (${old} before) but the week holds ${kept}`);
  if (press && !/^(Ask the assistant: (New chat|Send|Take a photo)|Weight: (Log|Save))$/.test(said) && asked === __asked && at === document.activeElement && before === __state() && dom === document.body.innerHTML) out.push('press does nothing: ' + said);
  return {said, out, where: title0 + (said.endsWith(send && ', ' + send.innerText || '\0') ? ' (sent)' : '')};
};
window.__untouched = () => {                                               // Save in a form where nothing was changed changes nothing, one number changed only that
  const out = [], kinds = ['goals', 'overrides', 'custom', 'temp', 'categories', 'exercisePresets', 'body'], snap = () => JSON.parse(JSON.stringify(kinds.map(k => S[k])));
  const send = () => document.querySelector('#mbox form').dispatchEvent(new Event('submit', {cancelable: true}));
  const holds = (what, open) => { const was = snap(); open(); send(); snap().forEach((now, i) => { if (!same(was[i], now)) out.push(`Save with nothing changed changes ${kinds[i]}: ${what}`); }); closeModal(); };
  const odd = {id: 'z1', name: 'Its group is gone', cal: 200, extras: {}, category: 'cat-gone'}, goal = {id: 'cg_z', name: 'Its group is gone', unit: '', type: 'count_min', threshold: 0, default: 0, targetCategory: 'cat-gone'};
  S.custom.push(odd); S.goals.push(goal);
  if (S.body.on) applyAutoGoal(true);                                        // any Save in Weight works the target out anew, and his copy may hold the one of this morning
  for (const gone of ['', 'snacks']) {                                       // a group deleted here, or on the other device while a food was put in it
    S.categories = S.categories.filter(c => c.id !== gone);
    for (const f of allFoods({includeArchived: true})) holds(f.name, () => openEditModal(f.id));
    for (const g of [...S.goals]) holds(g.name, () => openGoalEditModal(g.id));
    for (const c of [...S.categories]) holds(c.name, () => openCategoryModal(c.id));
    if (S.body.heightIn) holds('Weight', openBodyModal);                     // before that its switch stands on, to be saved
    holds('Variety', openVarietyModal); holds('Edit activities', showPresetEditor);
  }
  const one = (open, field, get, should) => { open(); document.querySelector(`#mbox [name=${field}]`).value = 3; send(); const is = JSON.stringify(get()); closeModal(); if (is !== should) out.push(`only ${field} changed to 3, but now ${is}`); };
  one(() => openEditModal('z1'), 'cal', () => S.custom.find(f => f.id === 'z1'), JSON.stringify({...odd, cal: 3}));
  one(() => openGoalEditModal('cg_z'), 'gparam1', () => { const {threshold, targetCategory} = S.goals.find(g => g.id === 'cg_z'); return [threshold, targetCategory]; }, '[3,"cat-gone"]');
  const undo = () => document.querySelector('#undo button').click(), soup = {id: 'z2', name: 'Soup', cal: 90, extras: {}};
  S.custom.find(f => f.id === 'z1').archived = true;
  openEditModal('z1'); document.getElementById('btn-archfood').click(); undo();
  if (getFoodById('z1').archived !== true) out.push('Undo of Archive brings out a food that was archived before');
  S.temp.push(soup); S.relaxSteps = {cal: 1};
  deleteTempFood('z2'); toggleSkipDay(todayStr()); undo();
  if (!S.temp.includes(soup) || totalSteps(S.relaxSteps)) out.push('Undo of a deleted food, on a day skipped meanwhile: not there, or steps are held');
  toggleSkipDay(todayStr()); S.temp = S.temp.filter(f => f !== soup);
  for (const on of [true, false]) { S.trackingMode = on; toggleSkipDay(todayStr()); ACT.plan(); if (!S.trackingMode) out.push('Plan again plans a skipped day'); loadState(); toggleSkipDay(todayStr()); if (S.trackingMode !== on || S.skipDay) out.push('a skipped day taken back: only tracking was ' + on + ', now ' + S.trackingMode); }
  return out;
};
window.__rest = () => new Promise(done => {                                  // the day has come to rest: is it right?
  const out = [];
  if (S.trackingMode) return done(out);
  const started = dayStarted(), h = incFeasHash(), held = totalSteps(S.relaxSteps);
  if (started ? !S.incFeas || S.incFeas.hash !== h : !precompIsValid()) out.push('the cards answer for another day');
  if (barMode() === 'restrict' && S.restrict && S.restrict.hash !== h) out.push('the edges answer for another day');
  for (const id in S.relaxSteps) if (!S.goals.some(g => g.id === id && g.enabled !== false)) out.push('steps held for a goal that is off or gone');
  if (!started) return done(out);
  let m = null;
  const w = spawnWorker(ev => {                                              // an empty plate is not loosened, whatever the goals ask
    if (!ev.data.finished) { if (ev.data.steps) m = ev.data; return; }
    w.terminate();
    if (m && m.total !== held && (held || hasEaten())) out.push(`${held} steps held, ${m.total} would do`);
    if (!m && hasEaten() && !document.getElementById('recompute-banner').textContent.includes('cannot finish')) out.push('no way to finish, and no word of it');
    done(out);
  }, () => done(['the planner failed']));
  w.postMessage({...pushQuestion([null], goalsWithRungs()), budgetMs: Infinity});
});
window.__looks = () => { const h = id => { const c = document.getElementById(id).cloneNode(true); c.querySelectorAll('.edge').forEach(e => e.remove());
  c.querySelectorAll('.push').forEach(e => { if (/^≥|^$/.test(e.textContent)) e.remove(); }); return c.innerHTML; };
  const sorted = (k, v) => v && typeof v === 'object' && !Array.isArray(v) ? Object.fromEntries(Object.entries(v).sort()) : v;
  const state = JSON.parse(__state()); state[0] = mergeGoals(state[0]);       // opening gives a goal its unused defaults back
  return {state: JSON.stringify(state, sorted), top: h('top-cal') + h('top-goals'), plate: h('plate'), foods: h('foods'), notices: h('notices'), banner: document.getElementById('recompute-banner').textContent}; };
"""


def assistant(rng, late):
    """Stands in for the assistant's server: a tool or two to use first, then a few words. Its answers go in `late`: the day goes on meanwhile."""
    def answer(route):
        body = json.loads(route.request.post_data or '{}')
        done = any(i.get('type') == 'function_call_output' for i in body.get('input', []))
        names = re.findall(r'^- (.+?): \d+ cal,', body.get('instructions', ''), re.M) or ['Chili']
        some = lambda: rng.sample(names, min(len(names), rng.choice([1, 1, 2])))
        calls = rng.sample([
            ('add_food', {'name': rng.choice(['Chili', 'Taco <b>', names[0]]), 'cal': rng.choice([250, 611.4]), 'extras': {'pro': 12.5, 'sugar': rng.choice([4, -3])}, 'maxServings': rng.choice([2, 12]), 'permanent': rng.random() < .4,
                          'eaten': rng.choice([0, 0, 1, 3])}),
            ('update_foods', {'updates': [{'food': rng.choice(names), 'cal': rng.choice([320, 5200]), 'extras': {'pro': 9, 'health': .5}}, {'food': 'No such food', 'cal': 3}]}),
            ('log_eaten', {'foods': [{'food': f, 'servings': rng.choice([1, 1, 2, -1])} for f in some()]}),
            ('log_eaten', {'foods': [{'food': f} for f in some()]}),
            ('log_exercise', {'cal': rng.choice([150, 320, -100])}),
            ('log_weight', {'lb': rng.choice([171.4, 176])}),
            ('put_away', {'foods': some(), 'how': rng.choice(['archive', 'delete', 'delete'])}),
            ('set_goal', rng.choice([{'goal': 'pro', 'number': 1.5, 'per': 'weight'}, {'goal': 'pro', 'number': 90, 'per': 'day'}, {'goal': 'sodium', 'number': 1900, 'per': 'day'}, {'goal': 'cal', 'number': 1900, 'per': 'day'}])),
            ('add_food', {'name': '', 'cal': 'x', 'extras': None})], rng.choice([1, 1, 2, 3]))
        out = [{'type': 'message', 'content': [{'type': 'output_text', 'text': 'Done.'}]}] if done else \
              [{'type': 'function_call', 'name': n, 'call_id': 'c%d' % i, 'arguments': json.dumps(c)} for i, (n, c) in enumerate(calls)]
        said = '' if done else 'the assistant: ' + '; '.join('%s %s' % (n, json.dumps(c)[:110]) for n, c in calls)
        late.append((said, lambda: route.fulfill(json={'id': 'r%d' % rng.randrange(10**6), 'output': out}, headers={'Access-Control-Allow-Origin': '*'})))
    return answer


def real_presses(pg, fault):
    """With the real mouse, as .click() passes the guard against a quick second press. Then Tab backwards: nothing that has the focus lies under the bar at the top."""
    pg.evaluate("() => { window.__tracked = S.trackingMode; S.trackingMode = true; S.servings = {}; saveState(); render(); }")
    at = """() => { const r = [...document.querySelectorAll('#foods .fc')].find(e => !isExcluded(e.dataset.food) && e.getBoundingClientRect().top > 300).getBoundingClientRect(); return [r.left + 30, r.top + 12]; }"""
    for how, second, want in [('beside', 'a food', 1), ('beside', 'there again', 0), ('Close', 'there again', 0)]:
        pg.wait_for_timeout(450)
        pg.evaluate("() => { S.servings = {}; saveState(); render(); scrollTo(0, 0); ACT.menu(); }")
        card, box = pg.evaluate(at), pg.evaluate("() => { const r = document.querySelector('#mbox .btn-cancel').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }")
        first = box if how == 'Close' else [5, 5]
        pg.evaluate("() => { window.__at = []; addEventListener('click', e => __at.push(e.timeStamp), {capture: true}); }")
        for x, y in (first, card if second == 'a food' else first):
            pg.mouse.click(x, y)
        ate, gap = pg.evaluate("() => [Object.values(S.servings).reduce((a, b) => a + b, 0), __at.at(-1) - __at[0]]")
        if pg.evaluate('dialogOpen()') or gap < 400 and ate != want:
            fault('a dialog closed by %s, then quickly %s: %d eaten, not %d' % (how, second, ate, want))
    for what in pg.evaluate("""() => [...document.querySelectorAll('#foods button')].filter(b => { scrollTo(0, 1e6); b.focus(); const r = b.getBoundingClientRect(); return !b.contains(document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2)); })
            .slice(0, 3).map(b => 'has the focus, but is covered: ' + (b.getAttribute('aria-label') || b.innerText))"""):
        fault(what)


def real_touch(b, html, lib, fault):
    """With a real finger, on a page of its own: a swipe in a dialog, or beside it, leaves the page behind where it was, and one that begins on a slider leaves its number.
    With the keyboard open nothing lies over the field he types in."""
    ctx = b.new_context(viewport={'width': 412, 'height': 480}, has_touch=True, is_mobile=True, service_workers='block')
    ctx.route('**/*', lambda r: r.fulfill(body=html, content_type='text/html; charset=utf-8') if r.request.url == URL else r.abort())
    pg = ctx.new_page()
    pg.on('pageerror', lambda e: fault('error, by touch: ' + str(e)[:200]))
    pg.goto(URL)
    cdp = ctx.new_cdp_session(pg)

    def swipe(x, y, dx, dy):
        cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x, 'y': y}]})
        for i in range(1, 9):
            cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [{'x': x + dx * i / 8, 'y': y + dy * i / 8}]})
            pg.wait_for_timeout(12)
        cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
        pg.wait_for_timeout(250)

    pg.evaluate("""d => { if (d) applyLibrary(d); S.trackingMode = true; for (let i = 0; i < 12; i++) S.custom.push({id: 'zt' + i, name: 'Touch ' + i, cal: 100, category: '', extras: {health: .65}}); saveState(); render(); }""", lib)
    for act in ('menu', 'goals', 'newfood'):
        for what, end, dy in (('down', 0, 150), ('up', 1e6, -150), ('beside it', 0, -30)):
            x, y = pg.evaluate("""([act, end]) => { closeModal(); scrollTo(0, 300); ACT[act](); const m = document.getElementById('mbox'), r = m.getBoundingClientRect(); m.scrollTop = end; return [r.left + r.width / 2, r.top]; }""", [act, end])
            swipe(x, y / 2 + 15 if what == 'beside it' else y + 25 if dy > 0 else 400, 0, dy)
            slid = pg.evaluate('scrollY') - 300
            if slid or not pg.evaluate('dialogOpen()'):
                fault('a swipe %s in the dialog %s moves the page behind by %d' % (what, act, slid))
    for what, dx, dy in (('down', 0, 130), ('up', 0, -130), ('aslant', 20, 130), ('sideways', 80, 0)):
        x, y = pg.evaluate("""() => { closeModal(); openEditModal('zt0'); const e = document.querySelector('#mbox [name=ex_health]'); e.scrollIntoView({block: 'center'}); const r = e.getBoundingClientRect(); return [r.left + r.width * .15, r.top + r.height / 2]; }""")
        swipe(x, y, dx, dy)
        n, moved, says = pg.evaluate("() => { const e = document.querySelector('#mbox [name=ex_health]'); return [e.value, !!e.dataset.moved, e.closest('label').querySelector('output').textContent]; }")
        if (n == '0.65') != (what != 'sideways') or moved != (what == 'sideways') or float(says) != float(n):
            fault('a swipe %s that begins on a slider at 0.65: now %s, it says %s, %s' % (what, n, says, 'moved' if moved else 'not moved'))
    for height in (500, 360):                                    # the keyboard takes half the screen: the field he types in is in view, and its Go key does what Save does
        pg.set_viewport_size({'width': 412, 'height': height})
        for what in pg.evaluate("""() => {
          const out = [], field = 'input:not([type=checkbox],[type=range],[type=file])', shown = (x, y, e) => e.contains(document.elementFromPoint(x, y));
          const forms = {newfood: ACT.newfood, food: () => openEditModal('zt0'), weight: ACT.weight, variety: openVarietyModal, activities: showPresetEditor, group: () => openCategoryModal(S.categories[0].id), setup: openAISettingsModal,
            'new goal': () => openGoalEditModal(null)};
          for (const g of S.goals) forms['goal ' + g.id] = () => openGoalEditModal(g.id);
          const look = (name, root, still) => { const all = [...document.querySelectorAll(root + ' ' + field)].filter(e => e.getClientRects().length && !e.readOnly); if (!all.length) out.push('no field to type in: ' + name);
            for (const e of all) { if (!still) { e.focus(); e.scrollIntoViewIfNeeded(); } const r = e.getBoundingClientRect(), x = r.left + r.width / 2;
              if (!shown(x, r.top + 3, e) || !shown(x, r.bottom - 3, e)) out.push(`with the keyboard open, covered: ${name}, ${e.name || e.id || e.className}`); } };
          closeModal(); _dayOpen = true; render(); look('exercise', '#day');
          for (const [name, open] of Object.entries(forms)) { open(); look(name, '#mbox');
            for (const f of document.querySelectorAll('#mbox form')) if (!f.querySelector('button:not([type=button])')?.matches('.pri')) out.push('the Go key does not what Save does: ' + name); }
          LS.set(lk('ai_key'), 'none'); AI.msgs = []; openAIModal(); look('chat', '#mbox');
          AI.msgs = [...Array(14)].map((_, i) => ({role: i % 2 ? 'assistant' : 'user', content: 'words '.repeat(20)})); renderChatLog(); look('chat, grown since', '#mbox', true);
          AI.msgs = []; closeModal(); return out; }"""):
            fault('%s (%d high)' % (what, height))
    ctx.close()


def asked_anew(pg, idle, fault):
    """A food that does not fit asks, and the day changes under the question: by the assistant, or another window. It asks anew, and no tap is lost or taken by the old numbers."""
    for how in ('weigh-in', 'more eaten', 'taken off', 'another window'):
        pg.evaluate("""() => { closeModal(); HIST = {}; S.goals = mergeGoals([]); S.servings = {}; S.excluded = {}; S.relaxSteps = {}; S.temp = []; S.custom = []; S.trackingMode = S.skipDay = false; S.exCals = 0; S.body.on = false;
          for (const [id, cal] of [['qa', 300], ['qb', 300], ['qbig', 1500], ['qc', 400], ['qd', 200]]) S.custom.push({id, name: id, cal, maxServings: 9, extras: {pro: cal / 10, health: .8, sugar: 0}, category: ''});
          S.goals.find(g => g.id === 'cal').goal = 2000; S.goals.forEach(g => { if (g.id !== 'cal') g.enabled = false; }); S.servings = {qa: 1, qb: 1}; dayChanged(); }""")
        idle()
        pg.evaluate("tapFood('qbig')")
        pg.wait_for_timeout(100)
        if not pg.evaluate("!!document.getElementById('btn-relax-add')"):
            fault('the food that does not fit asks nothing')
            continue
        pg.evaluate("""how => { AI.day = S.dayDate; AI.date = S.dayDate; window.__sure = document.getElementById('btn-relax-add');
          if (how === 'weigh-in') aiExecTool('log_weight', {lb: 171}); else if (how !== 'another window') aiExecTool('log_eaten', {foods: [{food: 'qa', servings: how === 'taken off' ? -1 : 1}]});
          else { const k = dayKeyFor(S.dayDate), d = JSON.parse(localStorage.getItem(k)); d.servings.qa = 2; localStorage.setItem(k, JSON.stringify(d)); localStorage.setItem(lk('mark'), '"elsewhere"'); __sure.click(); } }""", how)
        now = pg.evaluate('[S.servings.qbig || 0, totalSteps(S.relaxSteps), dialogOpen()]')
        if how != 'taken off' and now != [0, 0, True]:
            fault('the day changed by %s under a question: %s, and it should still ask' % (how, now))
        for _ in range(100):
            if pg.evaluate("!_askAgain && !_computing && !_incComputing && !document.getElementById('relax-wait')"):
                break
            pg.wait_for_timeout(20)
        n = pg.evaluate("() => { const b = dialogOpen() && document.getElementById('btn-relax-add'); if (!b) return null; const n = +b.innerText.match(/[(](.*)[)]/)?.[1]; b.click(); return n; }")
        idle()
        big, held = pg.evaluate('[S.servings.qbig || 0, totalSteps(S.relaxSteps)]')
        if big != 1 or held != (n or 0) or (n is None) != (how == 'taken off'):
            fault('the day changed by %s under a question: %d added, %d steps held, the button said %s' % (how, big, held, n))


def added_in_chat(pg, idle, fault, shot=None):
    """The button under a food the assistant added: a tap on its card, from the chat. It waits for the planner, asks when the food does not fit, and the chat comes back with what was typed."""
    pg.evaluate("""() => { closeModal(); HIST = {}; S.goals = mergeGoals([]); S.servings = {}; S.excluded = {}; S.relaxSteps = {}; S.temp = []; S.trackingMode = S.skipDay = false; S.exCals = 0; S.body.on = false;
      S.custom = [['qa', 300], ['qb', 200], ['qc', 400]].map(([id, cal]) => ({id, name: id, cal, maxServings: 9, extras: {}, category: ''}));
      S.goals.find(g => g.id === 'cal').goal = 2000; S.goals.forEach(g => { if (g.id !== 'cal') g.enabled = false; }); dayChanged();
      AI.msgs = [{role: 'user', content: 'A soup and a cake'}]; AI.day = S.dayDate; openAIModal();
      const call = (name, a) => ({type: 'function_call', name, call_id: name, arguments: JSON.stringify(a)});
      aiTake([call('add_food', {name: 'Soup', cal: 300, extras: {}}), call('add_food', {name: 'Cake', cal: 2600, extras: {}, permanent: true}), call('add_food', {name: 'Eaten', cal: 100, extras: {}, eaten: 1})]);
      renderChatLog(); document.getElementById('chat-inp').value = 'half a wo'; }""")
    says = lambda: pg.evaluate("""() => ({chat: chatOpen(), asks: dialogOpen() && !!document.getElementById('btn-relax-add'), field: document.getElementById('chat-inp')?.value, buttons: [...document.querySelectorAll('[data-eat]')].map(b => b.innerText.replace(/\\s+/g, ' ').trim()),
      ate: Object.fromEntries(allFoods().filter(f => servingsOf(f.id)).map(f => [f.name, servingsOf(f.id)]))})""")

    def calm(ready):
        for _ in range(400):
            if pg.evaluate("!_computing && !_incComputing && !_fewest && !_waiting.length") and ready(says()):
                return
            pg.wait_for_timeout(20)

    def want(what, **to):
        now = says()
        if any(now[k] != v for k, v in to.items()):
            fault('food added in the chat, %s: %s, and not %s' % (what, now, to))

    want('before', buttons=['Add to today', 'Add to today'], ate={'Eaten': 1})
    pg.locator('[data-eat]').first.click()                       # while the planner is still at the new foods
    calm(lambda n: 'Soup' in n['ate'])
    want('one that fits', chat=True, field='half a wo', buttons=['Add one more 1', 'Add to today'], ate={'Eaten': 1, 'Soup': 1})
    for answer in ('.btn-cancel', '#btn-relax-add'):
        pg.evaluate('_press = null')
        pg.locator('[data-eat]').last.click()
        calm(lambda n: n['asks'] and pg.evaluate("!document.getElementById('relax-wait')"))
        want('one that does not fit', chat=False, asks=True)
        if shot and answer == '.btn-cancel':
            pg.screenshot(path=shot + '-asks.png')
        pg.evaluate('_press = null')
        pg.click('#mbox ' + answer)
        calm(lambda n: n['chat'])
        want('after ' + answer, chat=True, field='half a wo', buttons=['Add one more 1', 'Add to today' if answer == '.btn-cancel' else 'Add one more 1'], ate={'Eaten': 1, 'Soup': 1, **({} if answer == '.btn-cancel' else {'Cake': 1})})
        if shot:
            pg.screenshot(path=shot + answer.strip('.#') + '.png')
    pg.evaluate("() => { aiExecTool('put_away', {foods: ['Soup'], how: 'delete'}); renderChatLog(); }")
    want('deleted since', buttons=['Add one more 1'])
    pg.evaluate("() => { closeModal(); AI.msgs = []; AI.unsent = ''; }")
    idle()


def main():
    a = argparse.ArgumentParser()
    a.add_argument('seed', nargs='?', type=int, default=1)
    a.add_argument('--seconds', type=float, default=50)
    a.add_argument('--wide', action='store_true')
    a.add_argument('--page', default=os.path.join(HERE, '..', 'docs', 'index.html'))
    a.add_argument('--lib', default=COPY if os.path.exists(COPY) else '')
    a = a.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    html = open(a.page, encoding='utf-8').read()

    from playwright.sync_api import sync_playwright
    rng, trail, found, been, late = random.Random(a.seed), [], {}, Counter(), []

    def fault(what):
        if what not in found:
            found[what] = list(trail[-7:])

    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={'width': 1600, 'height': 900} if a.wide else {'width': 412, 'height': 840}, service_workers='block')
        ctx.route('**/*', lambda r: r.fulfill(body=html, content_type='text/html; charset=utf-8') if r.request.url == URL else r.abort())
        ctx.route('https://api.openai.com/**', assistant(rng, late))
        ctx.add_init_script(INIT)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: fault('error: ' + str(e)[:200]))
        pg.on('console', lambda m: m.type == 'error' and 'Failed to load' not in m.text and fault('console: ' + m.text[:200]))

        def answers():                                           # what the assistant was asked comes now
            while late:
                said, go = late.pop(0)
                if said:
                    trail.append(said)
                    been['the assistant'] += 1
                go()
                pg.wait_for_timeout(rng.choice([0, 5, 30]))

        def settle():
            for _ in range(8):                                   # a tool, then its words
                answers()
                if not pg.evaluate('AI.busy'):
                    break
                pg.wait_for_timeout(50)
            try:
                # not wait_for_function: it uses eval, which the page's own rules (its Content-Security-Policy) refuse
                assert pg.evaluate('async () => { const end = performance.now() + 40000; while (!__idle()) { if (performance.now() > end) return false; await new Promise(r => setTimeout(r, 50)); } return true; }')
                return True
            except Exception:
                fault('never settles: ' + pg.evaluate("JSON.stringify({_computing,_incComputing,r:!!_restrictWorker,p:!!_pushWorker,f:!!_fewest,w:_waiting.length,b:document.getElementById('recompute-banner').textContent})") + ' ' + goals())
                return False

        def goals():
            return 'goals ' + pg.evaluate("JSON.stringify([S.servings, S.exCals, S.relaxSteps, S.goals.filter(g => g.enabled !== false).map(g => [g.id, g.type, g.goal ?? g.threshold, g.range, g.per, g.rate])])")

        def load(seed):
            pg.goto(URL)
            pg.evaluate(PAGE)
            pg.evaluate('s => { window.__r = __rnd(s) }', seed)

        load(a.seed)
        lib = json.load(open(a.lib, encoding='utf-8')) if a.lib else None
        if a.wide and a.seed % 2:
            pg.evaluate("LS.set(lk('view'), 'table')")
        pg.evaluate("d => { LS.set(lk('ai_key'), 'none'); if (d) { applyLibrary(d); saveState(); } render(); }", lib)
        for what in pg.evaluate('__untouched()'):
            fault(what)
        pg.evaluate("d => { S.custom = []; S.goals = mergeGoals([]); S.categories = DEF_CATEGORIES.map(c => ({...c})); if (d) applyLibrary(d); saveState(); render(); }", lib)
        real_presses(pg, fault)
        if not a.wide:
            real_touch(b, html, lib, fault)
        asked_anew(pg, settle, fault)
        added_in_chat(pg, settle, fault)
        pg.evaluate("d => { S.custom = []; S.goals = mergeGoals([]); S.body.weights = []; if (d) applyLibrary(d); saveState(); }", lib)
        pg.evaluate("t => { S.servings = {}; S.trackingMode = t; saveState(); render(); document.activeElement.blur(); scrollTo(0, 0); }", pg.evaluate('__tracked'))
        start, n, reloads = time.time(), 0, 0
        while time.time() - start < a.seconds:
            r = pg.evaluate('() => __step(__r)')
            n += 1
            trail.append(r['said'])
            been[r['where']] += 1
            for what in r['out']:
                fault(what)
            if rng.random() < .3:
                pg.wait_for_timeout(rng.choice([20, 100, 400]))
            if rng.random() < .2 and pg.evaluate("() => { if (AI.busy || dialogOpen()) return false; if (!aiKey()) LS.set(lk('ai_key'), 'none'); openAIModal(); document.getElementById('chat-inp').value = 'I ate'; document.getElementById('chat-send').click(); if (__r() < .8) closeModal(); return true; }"):
                trail.append('asks the assistant')
            if rng.random() < .4:
                answers()
            if n % 25 == 0:
                if not settle():
                    continue
                for what in pg.evaluate('__rest()'):
                    fault(what)
                was = pg.evaluate('__looks()')
                load(a.seed * 1000 + n)
                trail.append('reload')
                reloads += 1
                if settle():
                    now = pg.evaluate('__looks()')
                    for k in was:
                        if was[k] != now[k]:
                            i = next((i for i, (x, y) in enumerate(zip(was[k], now[k])) if x != y), min(len(was[k]), len(now[k])))
                            fault('after a reload %s differs' % k)
                            found['after a reload %s differs' % k] += ['was  ' + was[k][max(0, i-80):i+80], 'now  ' + now[k][max(0, i-80):i+80]]
        print('seed %d: %d presses, %d reloads, %d faults' % (a.seed, n, reloads, len(found)))
        print('  ' + ', '.join('%s %d' % x for x in been.most_common(26)))
        for what, how in found.items():
            print('\n* ' + what)
            for h in how:
                print('    ' + h)
        sys.stdout.flush()
        os._exit(1 if found else 0)      # closing the browser can take 15 s


main()
