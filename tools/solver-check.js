// The planner in docs/index.html against trying every possible day.
//   node tools/solver-check.js [cases] [first seed]
// Pulls the worker, the step rules and the "all goals met" test straight out of
// the app, makes up small days (a few foods, every type of goal, something eaten,
// skips, exercise, steps held, weekly variety, half of them with the odd numbers the forms allow) and works each one out by listing
// every plate that can still come of it. The amounts are counted in whole
// thousandths, so nothing here hangs on how a computer adds 0.1 and 0.2. Then:
// which foods still fit, whether the day can finish, what each food rules out,
// the +N of each food that does not fit, the fewest steps the day itself can do
// with (what a stuck day is loosened by), and whether a plate is done must all
// be what the list says, and the rough estimate may not turn down what fits. It knows each goal type by itself (short(), below), so
// a new type or step rule needs a line there too.
'use strict';
const fs = require('fs'), path = require('path');
const html = fs.readFileSync(path.join(__dirname, '..', 'docs', 'index.html'), 'utf8');
function cut(from, to) {
  const a = html.indexOf(from), z = html.indexOf(to, a);
  if (a < 0 || z < 0) throw new Error('not found in docs/index.html: ' + (a < 0 ? from : to));
  return html.slice(a, z);
}
const worker = {};
new Function('self', new Function(cut('const WORKER_CODE = `', '\n// ═══') + '\nreturn WORKER_CODE;')())(worker);
function ask(data) {
  const out = [];
  worker.postMessage = m => out.push(m);
  worker.onmessage({ data: structuredClone(data) });
  return out;
}
const app = new Function(`
  let S = {}, week = 1, trail = {}, foods = [];
  const weekWindowDates = () => Array(week), trailVariety = () => trail;
  const allFoods = () => foods, servingsOf = id => S.servings[id] || 0;
  const REPEAT_FLOOR = 3, isVarietyGoal = g => g.type.startsWith('variety');
  const isExcluded = id => !!S.excluded[id];
  ${cut('function maxServingsOf(', '\n')}
  ${cut('function isTemp(', '\n')}
  ${cut('function isGap(', '\n')}
  ${cut('function getMetric(', 'function sortFoods(')}
  ${cut('function computeFeasibilityDP(', '// ═══')}
  ${cut('function addUp(', '// ═══')}
  ${cut('function isAvg(', '// Variety is weekly')}
  ${cut('function slugTag(', '\nconst DEF_VARIETY')}
  ${cut('function tooOften(', '// What the worker needs')}
  ${cut('function varietyWorkerCtx(', '// ═══')}
  ${cut('function baseThr(', 'function perText(')}
  ${cut('function niceStep(', '// The day\'s score is')}
  // the week and today, as the app's own adds them up
  function varietyStats() {
    const n = {...trail.tagServings}; let total = trail.total;
    for (const f of foods) if (S.servings[f.id]) { total += S.servings[f.id]; for (const t of vtagsOf(f)) n[t] = (n[t]||0) + S.servings[f.id]; }
    return {tagServings: n, total, distinct: Object.keys(n).length};
  }
  return {set: d => { S = d.S; week = d.week; trail = d.trail; foods = d.foods; }, baseThr, relaxStep, applySteps, goalsWithSteps,
          getFoodCategory, vtagsOf, varietyWorkerCtx, rough: () => computeFeasibilityDP(foods.filter(f => !isExcluded(f.id))), done: () => { const s = computeStats(); return allGoalsMet(s.sums, s.avgs); }};
`)();

let seed = 1;
const rnd = () => { seed = (seed * 1664525 + 1013904223) % 4294967296; return seed / 4294967296; };
const int = (a, b) => a + Math.floor(rnd() * (b - a + 1)), odds = p => rnd() < p, pick = a => a[int(0, a.length - 1)];
const mil = x => Math.round(x * 1000); // whole thousandths

function makeDay() {
  const cats = ['meals', 'snacks', 'greens'], tags = ['bean', 'nut', 'grain', 'dairy', 'fruit'];
  const foods = Array.from({ length: int(3, 6) }, (_, i) => ({
    id: 'f' + i, name: 'food ' + i, cal: odds(.05) ? 0 : int(4, 60) * 10, meal: odds(.4), category: odds(.8) ? pick(cats) : '',
    maxServings: pick([undefined, 1, 2, 3]), vtags: odds(.7) ? [...new Set([pick(tags), pick(tags)])] : undefined,
    extras: { a: int(0, 300) / 10, b: int(0, 120) / 10, ...(odds(.8) ? { h: int(0, 20) / 20 } : {}), l: int(0, 20) / 20 },
  }));
  const goals = [{ id: 'cal', type: 'range', goal: int(8, 20) * 100, range: int(1, 4) * 25, relaxStep: pick([undefined, 50]) }];
  const add = (p, g) => { if (odds(p)) goals.splice(int(0, goals.length), 0, { default: 0, ...g }); };
  add(.8, { id: 'a', type: 'min', ...(odds(.3) ? { per: 'cal', rate: int(20, 60), threshold: 1 } : { threshold: int(100, 900) / 10 }) });
  add(.8, { id: 'b', type: 'max', ...(odds(.3) ? { per: 'weight', rate: int(1, 5) / 10, threshold: 1 } : { threshold: int(50, 400) / 10 }) });
  add(.7, { id: 'h', type: 'avg_min', threshold: int(6, 14) / 20, default: .5 });
  add(.3, { id: 'l', type: 'avg_max', threshold: int(6, 14) / 20 });
  add(.6, { id: 'n', type: 'count_min', threshold: int(1, 3), targetCategory: 'meals' });
  add(.2, { id: 'n2', type: 'count_min', threshold: int(1, 2), targetCategory: pick(['greens', '']) });
  const vary = odds(.25);
  if (vary) { add(.8, { id: 'vd', type: 'variety_min', threshold: int(2, 8) }); add(.8, { id: 'vr', type: 'variety_max', threshold: int(4, 12) * 5 }); }
  const S = { goals, exCals: odds(.3) ? int(1, 5) * 100 : 0, body: { wt: 180 }, categories: cats.map(id => ({ id })), servings: {}, excluded: {}, relaxSteps: {} };
  for (const f of foods) { if (odds(.3)) S.servings[f.id] = int(1, f.maxServings || 2); if (odds(.1)) S.excluded[f.id] = true; }
  for (const g of goals) if (odds(.3)) S.relaxSteps[g.id] = int(1, 4);
  const trail = { tagServings: {}, total: 0 };
  if (vary) for (const t of tags) if (odds(.4)) { trail.tagServings[t] = int(1, 4); trail.total += trail.tagServings[t]; }
  const d = { S, foods, trail, week: vary ? int(1, 7) : 1 };
  if (odds(.6)) aim(d);
  if (odds(.5)) odd(d);
  return d;
}

// What the forms allow and a tidy day never has: calories like 357, numbers to three decimals, a gap where the goal has a
// "New foods start at", a limit of 0, a food lowered to fewer servings than were eaten, one of up to six, an average that goes to 10
function odd(d) {
  const { S, foods } = d, many = pick(foods);
  for (const f of foods) {
    if (odds(.7)) f.cal = Math.max(0, f.cal + int(-9, 9));
    for (const k in f.extras) { if (odds(.4)) f.extras[k] = Math.max(0, mil(f.extras[k]) + int(-49, 49)) / 1000; if (odds(.1)) delete f.extras[k]; }
    if (S.servings[f.id] && odds(.15)) S.servings[f.id] = (f.maxServings || 2) + 1;
  }
  if (odds(.3)) many.maxServings = int(4, 6);
  for (const g of S.goals) {
    if (g.type === 'range') { if (odds(.4)) { g.goal += int(-9, 9); g.range = int(0, 60); } continue; }
    if (g.type.startsWith('variety')) continue;
    if (odds(.3) && g.type !== 'count_min') g.default = int(0, 3000) / 1000;
    if (odds(.1) && !g.per) g.threshold = 0;
    else if (g.type.startsWith('avg') && odds(.3)) { g.threshold = Math.round(g.threshold * 1e4) / 1000; for (const f of foods) if (g.id in f.extras) f.extras[g.id] = mil(f.extras[g.id] * 10) / 1000; }
    else if (g.type !== 'count_min' && !g.per && odds(.4)) g.threshold = Math.max(0, mil(g.threshold) + int(-49, 49)) / 1000;
  }
}

// Set the goals around one plate that can still be reached, some right at its
// amounts: random goals alone make mostly days that cannot finish.
function aim(d) {
  const { S, foods } = d;
  app.set(d);
  const p = foods.map(f => { const n = S.servings[f.id] || 0; return n + (S.excluded[f.id] ? 0 : int(0, Math.max(0, (f.maxServings || 2) - n))); });
  for (const g of S.goals) {
    const a = amount({ ...g, goal: 0 }, p, d), up = pick([1, 1, 1.1, 1.4]), avg = a.cal ? a.sum / a.cal / 1000 : 0;
    delete g.per;
    if (g.type === 'range') g.goal = Math.max(100, foods.reduce((t, f, i) => t + f.cal * p[i], 0) - S.exCals + int(-2, 2) * 25);
    if (g.type === 'min') g.threshold = Math.round(a.sum / up / 100) / 10;
    if (g.type === 'max') g.threshold = Math.round(a.sum * up / 100) / 10;
    if (g.type === 'avg_min') g.threshold = Math.floor(avg * 20 + 1e-6) / 20;
    if (g.type === 'avg_max') g.threshold = Math.ceil(avg * 20 - 1e-6) / 20;
    if (g.type === 'count_min') g.threshold = Math.max(0, a - int(0, 1));
    if (odds(.6)) delete S.relaxSteps[g.id];
  }
}

// What goal g looks at on this plate, and whether a (loosened) copy of g turns it down
function amount(g, p, d) {
  let cal = 0, sum = 0, n = 0, all = d.trail.total;
  const tags = g.type.startsWith('variety') && { ...d.trail.tagServings };
  d.foods.forEach((f, i) => {
    if (!p[i]) return;
    const v = mil(f.extras[g.id] ?? g.default);
    cal += f.cal * p[i]; all += p[i];
    sum += p[i] * (g.type.startsWith('avg') ? v * f.cal : v);
    n += p[i] * (g.targetCategory ? app.getFoodCategory(f) === g.targetCategory : !!f.meal);
    if (tags) for (const t of app.vtagsOf(f)) tags[t] = (tags[t] || 0) + p[i];
  });
  if (g.type === 'range') return Math.abs(cal - d.S.exCals - g.goal);
  if (g.type === 'count_min') return n;
  if (g.type === 'variety_min') return Object.keys(tags).length;
  if (g.type === 'variety_max') return { top: Math.max(0, ...Object.values(tags).filter(c => c >= 3)), all };
  return { sum, cal };
}
const short = {
  range: (g, a) => a > g.range,
  min: (g, a) => a.sum < mil(g.threshold),
  max: (g, a) => a.sum > mil(g.threshold),
  avg_min: (g, a) => a.cal > 0 && a.sum < mil(g.threshold) * a.cal,
  avg_max: (g, a) => a.cal > 0 && a.sum > mil(g.threshold) * a.cal,
  count_min: (g, a) => a < g.threshold,
  variety_min: (g, a) => a < g.threshold,
  variety_max: (g, a) => a.top * 100 > g.threshold * a.all,
};
const met = (goals, am) => !goals.some((g, k) => short[g.type](g, am[k]));
// The fewest steps each goal needs for a plate, added up; rungs = goal -> its loosened copies
const stepsFor = (rungs, am) => rungs.reduce((t, r, k) => {
  let n = 0;
  while (short[r.g.type](r[n] ??= app.applySteps(r.g, n), am[k])) n++;
  return t + n;
}, 0);

const tally = {}, wrong = {};
let shown = 0;
function same(what, got, want, at) {
  tally[what] = (tally[what] || 0) + 1;
  if (JSON.stringify(got) === JSON.stringify(want)) return;
  wrong[what] = (wrong[what] || 0) + 1;
  if (shown++ < 5) console.log(`WRONG, seed ${at}: ${what} is ${JSON.stringify(got)}, should be ${JSON.stringify(want)}`);
}

function check(at) {
  seed = at * 7919;
  const d = makeDay(), { S, foods } = d;
  app.set(d);
  const goals = app.goalsWithSteps(S.relaxSteps), eaten = foods.map(f => S.servings[f.id] || 0);
  let plates = [eaten];
  foods.forEach((f, i) => {
    const room = S.excluded[f.id] ? 0 : Math.max(0, (f.maxServings || 2) - eaten[i]);
    plates = plates.flatMap(p => Array.from({ length: room + 1 }, (_, s) => p.map((x, j) => j === i ? x + s : x)));
  });
  const ams = new Map(plates.map(p => [p, S.goals.map(g => amount(g, p, d))]));
  const ok = plates.filter(p => met(goals, ams.get(p)));
  const adds = i => p => p[i] > eaten[i], fits = foods.map((f, i) => ok.some(adds(i)));
  // A food at its limit is in no plan, but a tap still asks for one more: those plates, by food
  const over = foods.map((f, i) => !S.excluded[f.id] && eaten[i] > 0 && eaten[i] >= (f.maxServings || 2)
    && plates.map(p => S.goals.map(g => amount(g, p.map((x, j) => j === i ? x + 1 : x), d))));
  const goesIn = foods.map((f, i) => over[i] ? ok.length > 0 && over[i].some(am => met(goals, am)) : fits[i]);
  const base = { foods: foods.map(f => ({ ...f, _cat: app.getFoodCategory(f), _vt: app.vtagsOf(f) })), goals, exCals: S.exCals,
    currentServings: S.servings, excludedIds: Object.keys(S.excluded), variety: app.varietyWorkerCtx(goals) };

  same('the plate is done', app.done(), met(goals, S.goals.map(g => amount(g, eaten, d))), at);
  const [feas] = ask(base);
  same('the day can finish', feas.canFinish, ok.length > 0, at);
  foods.forEach((f, i) => same(over[i] ? 'one more of a food at its limit fits' : 'a food still fits', feas.feasMap[f.id], goesIn[i], at));
  const rough = app.rough(); // the cards while the worker is at it: may let in too much, never too little
  foods.forEach((f, i) => { if (goesIn[i]) same('what fits passes the rough estimate', rough[f.id], true, at); });
  const [bars] = ask({ ...base, mode: 'restrict' });
  if (fits.some(Boolean)) foods.forEach((f, i) => { if (fits[i])
    same('what a food rules out', bars.restrict?.[f.id], foods.filter((_, j) => j !== i && fits[j] && !ok.some(p => adds(i)(p) && adds(j)(p))).length, at); });
  const ids = foods.filter((f, i) => !goesIn[i] && !S.excluded[f.id]).map(f => f.id);
  const sweep = { ...base, mode: 'push', goals: S.goals.map(g => ({ ...g, base: g.type === 'range' ? g.range : app.baseThr(g), step: app.relaxStep(g) })) };
  const rungs = S.goals.map(g => Object.assign([], { g }));
  // The answer m for the days that end on one of these plates' amounts
  const fewest = (what, m, days) => {
    same(what, m?.total, days.reduce((t, am) => Math.min(t, stepsFor(rungs, am)), Infinity), at);
    if (m?.steps) { const g = app.goalsWithSteps(m.steps); same('those steps are enough', days.some(am => met(g, am)), true, at); }
  };
  const push = ask({ ...sweep, ids });
  for (const id of ids) {
    const i = foods.findIndex(f => f.id === id);
    fewest('the +N of a food', push.filter(x => x.id === id).pop(), over[i] || plates.filter(adds(i)).map(p => ams.get(p)));
  }
  fewest('the fewest steps of the day', ask({ ...sweep, ids: [null], budgetMs: Infinity })[0], [...ams.values()]);
}

// A full list of foods and more families asked for than the calories can hold. Until
// 2026-12-24 the planner tried every plate there is and never came back. The 12
// smallest foods, 1,860 calories, are the most families that fit: two steps from 14.
function outOfReach() {
  const foods = Array.from({ length: 40 }, (_, i) => ({ id: 'f' + i, cal: 100 + 10 * i, extras: {}, _cat: '', _vt: ['t' + i] }));
  const goals = [{ id: 'cal', type: 'range', goal: 1900, range: 50 }, { id: 'vd', type: 'variety_min', threshold: 14 }];
  const day = { foods, goals, variety: { repeatFloor: 3, trailCounts: {}, trailTotal: 0 } }, what = 'families out of reach';
  const [m] = ask({ ...day, mode: 'push', ids: [null], budgetMs: 5000, goals: goals.map(g => ({ ...g, base: g.range || g.threshold, step: g.range || 1 })) });
  same(what, m.total, 2, 'none');
  if (m.steps) same(what, ask(day)[0].canFinish, false, 'none'); // this one has no time limit
}

// More than twice the foods he has. Until 2026-12-28 the planner ran out of its 6 s on 4 of
// these 10 days, and the cards kept to the rough estimate; now all ten take under a second.
function longList() {
  const what = 'a long list is answered in time';
  for (let q = 0; q < 10; q++) {
    seed = 1000 + q;
    const foods = Array.from({ length: 80 }, (_, i) => { const cal = int(4, 60) * 10, sweet = odds(.3);
      return { id: 'f' + i, cal, _cat: '', _vt: [], maxServings: int(1, 3), extras: { pro: Math.round(cal * int(1, sweet ? 4 : 12) / 100), health: int(sweet ? 1 : 6, sweet ? 9 : 19) / 20,
        sugar: sweet ? int(4, 25) : int(0, 4), fiber: int(0, 40) / 1000 * cal, satfat: int(0, 35) / 1000 * cal, sodium: int(0, 30) / 10 * cal } }; });
    const goals = [{ id: 'cal', type: 'range', goal: 1500 + 100 * q, range: 75 }, { id: 'pro', type: 'min', threshold: 115 }, { id: 'health', type: 'avg_min', threshold: .55 },
      { id: 'sugar', type: 'max', threshold: 35 }, { id: 'fiber', type: 'min', threshold: 25 }, { id: 'satfat', type: 'max', threshold: 22 }, { id: 'sodium', type: 'max', threshold: 2300 }];
    same(what, ask({ foods, goals })[0].truncated, false, 'long ' + q);
  }
}

const cases = +process.argv[2] || 1500, first = +process.argv[3] || 1;
for (let i = first; i < first + cases; i++) check(i);
outOfReach();
longList();
for (const w in tally) console.log(`${w}: ${tally[w]} checked, ${wrong[w] || 0} wrong`);
const bad = Object.keys(wrong).length;
console.log(bad ? 'FAILED' : 'OK');
process.exit(bad ? 1 : 0);
