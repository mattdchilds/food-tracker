// Simulated dieters for the weight/maintenance estimator in docs/index.html.
//   node tools/body-sim.js
// Pulls BODY, bodyPrior and bodyFilter straight out of the app (no copy to keep
// in step), feeds them a synthetic person whose true burn the estimator is not
// told, and has that person log whatever target the estimator produces. What
// matters is the last column: the weight actually lost per week over weeks 9-16
// should sit near the chosen pace whatever the true burn is. It also checks the
// history (the chart's line): the estimate of each past day as revised by
// everything learned since must sit closer to the true weight than the
// estimate made on the day.
'use strict';
const fs = require('fs'), path = require('path');
const html = fs.readFileSync(path.join(__dirname, '..', 'docs', 'index.html'), 'utf8');
const a = html.indexOf('const BODY = {'), z = html.indexOf('// Copy each finalized day');
if (a < 0 || z < a) throw new Error('estimator not found in docs/index.html');
// Remembered per date and step: the filter walks the same few hundred days
// millions of times, and working a date out was most of the run.
const dates = {};
const addDays = (ds, n) => (dates[n] ??= new Map()).get(ds) ?? newDate(ds, n);
function newDate(ds, n) {
  const r = new Date(Date.parse(ds + 'T00:00:00Z') + n * 864e5).toISOString().slice(0, 10);
  dates[n].set(ds, r); return r;
}
const { BODY, bodyPrior, bodyFrom, bodyFilter } =
  new Function('addDays', html.slice(a, z) + '\nreturn {BODY, bodyPrior, bodyFrom, bodyFilter};')(addDays);

let seed = 1;
const rnd = () => { seed = (seed * 1664525 + 1013904223) % 4294967296; return seed / 4294967296; };
const gauss = () => { let u = 0; for (let i = 0; i < 12; i++) u += rnd(); return u - 6; };

// under: share of calories never logged. weekendSkip: weekends unlogged and 400 over.
// snackOdds: chance a night ends with a 300 cal sleep snack, eaten on top of the
// day's food; mark: whether the 🌙 button is pressed for it (x on that day).
// A marked snack is written off: the burn estimate stays true and the loss is
// slower by exactly what was eaten. Unmarked, it is absorbed into the burn and
// the target quietly comes down to repay it.
// skipOdds: chance of a day he does not track, eating skipOver above his burn on
// it, with half of a day's food logged before he gave up on it. trip: a week away
// like that, the tenth, nothing logged. mark: whether Skip tracking is set for them (s).
function sim({ trueT0, weeks = 16, weighEvery = 3.5, under = 0, weekendSkip = false, noLog = false, scaleSd = 1.5, rate = 1.25, floor = 1500, snackOdds = 0, mark = true, skipOdds = 0, skipOver = 0, trip = false, s = 1 }) {
  seed = s;
  const b = { heightIn: 68, age: 40, sex: 'm', activity: 1.3, weights: [], days: {} };
  const k = 4.536 * b.activity, W0 = 185;
  let w = W0, d = '2030-01-01', next = weighEvery, goal = null, w8 = 0, jump = 0, lo = 1e9, hi = 0;
  const truth = {}, then = {};
  b.weights.push({ d, lb: Math.round((w + gauss() * scaleSd) * 10) / 10 });
  for (let day = 0; day < weeks * 7; day++) {
    const est = bodyFilter(b, d);
    truth[d] = w; then[d] = est.w;
    const target = Math.max(floor, Math.round((est.T - rate * BODY.LB_CAL / 7) / 10) * 10);
    const g = goal === null ? target : Math.max(goal - BODY.SLEW, Math.min(goal + BODY.SLEW, target));
    if (goal !== null) jump = Math.max(jump, Math.abs(g - goal));
    goal = g; lo = Math.min(lo, g); hi = Math.max(hi, g);
    // What goes into the app follows the target (the planner sees to that); what
    // is really eaten is that plus whatever never gets logged.
    const weekend = day % 7 >= 5, logged = goal + gauss() * 120;
    const snack = snackOdds && rnd() < snackOdds ? 300 : 0;
    const away = trip && day >= 63 && day < 70, skip = away || skipOdds && rnd() < skipOdds, burn = trueT0 + k * (w - W0);
    const eat = skip ? burn + skipOver + gauss() * 400 : logged / (1 - under) + (weekend && weekendSkip ? 400 : 0) + snack;
    if (!noLog && !(weekend && weekendSkip)) b.days[d] = { r: Math.round(logged), e: 0, g: goal };
    if (skip) b.days[d] = { r: away ? 0 : Math.round(logged / 2), e: 0, g: goal, ...(mark ? { s: 1 } : {}) };
    if (snack && mark) b.days[d] = { ...b.days[d], x: snack };
    w += (eat - burn) / BODY.LB_CAL;
    d = addDays(d, 1);
    if (day + 1 >= next) { b.weights.push({ d, lb: Math.round((w + gauss() * scaleSd) * 10) / 10 }); next += weighEvery * (0.6 + 0.8 * rnd()); }
    if (day + 1 === 56) w8 = w;
  }
  const e = bodyFilter(b, d);
  let hThen = 0, hNow = 0, hN = 0;
  for (const p of e.trace) if (p.d in truth) { hThen += Math.abs(then[p.d] - truth[p.d]); hNow += Math.abs(p.w - truth[p.d]); hN++; }
  return { hThen: hThen / hN, hNow: hNow / hN, late: (w8 - w) / (weeks - 8), errT: e.T - (trueT0 + k * (w - W0)), errW: e.w - w, jump, lo, hi, prior: bodyPrior(b, W0) };
}

const hist = { then: 0, now: 0, n: 0 };
function mc(label, opts, n = 200) {
  const rs = []; for (let s = 1; s <= n; s++) rs.push(sim({ ...opts, s: s * 7919 }));
  for (const r of rs) { hist.then += r.hThen; hist.now += r.hNow; hist.n++; }
  const col = f => rs.map(f).sort((x, y) => x - y), mean = v => v.reduce((x, y) => x + y) / v.length;
  const late = col(r => r.late), eT = col(r => r.errT), eW = col(r => Math.abs(r.errW));
  console.log(label.padEnd(46) +
    `burn err ${String(Math.round(mean(eT))).padStart(5)}  |wt err| ${mean(eW).toFixed(1)}  goal ${Math.min(...rs.map(r => r.lo))}-${Math.max(...rs.map(r => r.hi))}` +
    `  max step ${Math.max(...rs.map(r => r.jump))}  lost/wk ${mean(late).toFixed(2)} (p5 ${late[Math.floor(n * .05)].toFixed(2)}, p95 ${late[Math.floor(n * .95)].toFixed(2)})`);
  return { late: mean(late), errT: mean(eT) };
}

console.log(`pace 1.25 lb/wk, formula says ${Math.round(sim({ trueT0: 2400 }).prior)} cal/day\n`);
const fails = [];
for (const T of [1950, 2150, 2350, 2550]) for (const we of [3.5, 10]) {
  const r = mc(`true burn ${T}, weigh-in every ~${we} d`, { trueT0: T, weighEvery: we, floor: 0 }).late;
  if (Math.abs(r - 1.25) > 0.15) fails.push(`true burn ${T}/${we}d lost ${r.toFixed(2)}/wk`);
}
const sloppy = mc('10% never logged, weekends unlogged +400', { trueT0: 2500, under: .1, weekendSkip: true, floor: 0 }).late;
if (Math.abs(sloppy - 1.25) > 0.15) fails.push(`sloppy logging lost ${sloppy.toFixed(2)}/wk`);
const snacky = mc('300 cal sleep snack 2 nights in 7, marked', { trueT0: 2300, snackOdds: 2 / 7, floor: 0 });
const writtenOff = 1.25 - 300 * 2 / BODY.LB_CAL;   // 2 nights in 7 at 300 cal
if (Math.abs(snacky.errT) > 25 || Math.abs(snacky.late - writtenOff) > 0.1) fails.push(`marked sleep snacks: burn err ${Math.round(snacky.errT)}, lost ${snacky.late.toFixed(2)}/wk, want ${writtenOff.toFixed(2)}`);
mc('  the same nights, never marked', { trueT0: 2300, snackOdds: 2 / 7, mark: false, floor: 0 });
const off = { trueT0: 2300, skipOdds: 1 / 7, floor: 0 }, away = { trueT0: 2300, trip: true, skipOver: 800, weeks: 12, floor: 0 };
const skipped = mc('one day in 7 not tracked, at burn, skipped', off);
mc('  the same days, not marked', { ...off, mark: false });
if (Math.abs(skipped.errT) > 25 || Math.abs(skipped.late - 1.25 * 6 / 7) > 0.1) fails.push(`skipped days: burn err ${Math.round(skipped.errT)}, lost ${skipped.late.toFixed(2)}/wk`);
const trip = mc('a week away, 800 over the burn, skipped', away), tripUnmarked = mc('  the same week, not marked', { ...away, mark: false });
if (Math.abs(trip.errT) > 0.7 * Math.abs(tripUnmarked.errT)) fails.push(`a skipped week away: burn err ${Math.round(trip.errT)}, not marked ${Math.round(tripUnmarked.errT)}`);
mc('formula 650 too low (true burn 2900), ~10 d', { trueT0: 2900, weighEvery: 10, floor: 0 });
mc('very noisy scale (sd 3 lb)', { trueT0: 2300, scaleSd: 3, floor: 0 });
const none = sim({ trueT0: 2100, noLog: true, floor: 0 });
console.log(`no calorie logs at all: goal stays ${none.lo}-${none.hi} (must not climb), weight err ${none.errW.toFixed(1)} lb`);
if (none.hi - none.lo > 20) fails.push('goal moved with no calorie logs');
console.log(`history, mean |estimate - true weight| per day over every run above: ${(hist.then / hist.n).toFixed(2)} lb as estimated on the day, ${(hist.now / hist.n).toFixed(2)} lb looking back`);
if (!(hist.now < hist.then * 0.9)) fails.push('looking back does not improve the weight history');
// Weighed twice a week for 40 days, then once every `every` days or never again. He eats at his true burn,
// so the weight stays; the log is thrown away by the app's own rule. What must not happen: an estimate that
// is gone, or jumps on the day a weigh-in turns a year old.
function rare(every, s) {
  seed = s;
  const T = 2400, b = { heightIn: 68, age: 40, sex: 'm', activity: 1.3, weights: [], days: {} };
  let d = '2030-01-01', last = null, gone = 0, errT = 0, errW = 0, jump = 0;
  for (let day = 0; day < 800; day++, d = addDays(d, 1)) {
    const seen = day < 40 ? day % 3 === 0 : every && day % every === 0;
    if (seen) b.weights.push({ d, lb: Math.round((185 + gauss() * 1.5) * 10) / 10 });
    const from = bodyFrom(b, d);
    for (const x in b.days) { if (x >= from) break; delete b.days[x]; }
    if (day >= 40 && day % 5 === 0 || day > 360 && day < 420) {
      const e = bodyFilter(b, d);
      if (!e) gone++;
      else {
        errT = Math.max(errT, Math.abs(e.T - T)); errW = Math.max(errW, Math.abs(e.w - 185));
        if (last && !seen && last.day === day - 1) jump = Math.max(jump, Math.abs(e.w - last.w));
        last = { day, w: e.w };
      }
    }
    b.days[d] = { r: Math.round(T + gauss() * 120), e: 0, g: T };
  }
  return { gone, errT, errW, jump };
}
for (const every of [60, 90, 200, 0]) {
  const rs = Array.from({ length: 10 }, (_, i) => rare(every, (i + 1) * 7919)), most = k => Math.max(...rs.map(r => r[k]));
  console.log(`800 days, ${every ? `a weigh-in every ${every}` : 'none after day 40'}: burn off by up to ${Math.round(most('errT'))}, weight by ${most('errW').toFixed(1)} lb, ${most('jump').toFixed(1)} lb at most from one day to the next, days without an estimate ${most('gone')}`);
  if (most('gone') || most('jump') > 0.5) fails.push(`weigh-ins every ${every || '(none)'} days: the estimate is gone or jumps`);
}
console.log(fails.length ? '\nFAIL: ' + fails.join('; ') : '\nOK: achieved loss within 0.15 lb/wk of the pace wherever the formula starts within ~300 cal of the truth');
process.exit(fails.length ? 1 : 0);
