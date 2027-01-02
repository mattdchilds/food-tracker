"""Lives through made-up months in the app, in a hidden browser, and keeps its own books beside it.

    python tools/days-check.py [SEED] [--seconds 35] [--page docs/index.html]

Meals, exercise, sleep snacks, days he does not track (today's and past ones, and taken back), weigh-ins, days ended early, midnights with the app open or closed, a press before the app has looked at
the clock, days not opened at all, once two months of them, the clock going forward and back, a flight west, a second window, a food that gets other calories or is put away, temporary foods, and now and then a wiped browser
that gets its backup back. After each step, against the books: today's plate, every past day (servings, exercise, steps), the
week, the calories the weight estimate goes by, and the calorie target, which moves at most 20 a day and never once he has eaten.
The planner is left out (days are only tracked): solver-check and press-check look at that. Made-up numbers only.
"""
import argparse
import os
import random
import sys
import time
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
URL = 'https://meals.test/'      # no such place: the page is handed over below, nothing leaves the PC
EAST, WEST = 'America/New_York', 'America/Los_Angeles'

LOOK = r"""() => { if (!_dayOpen) ACT.day(); return {day: S.dayDate, today: todayStr(), plate: S.servings, ex: S.exCals, steps: totalSteps(S.relaxSteps), target: S.goals.find(g => g.id === 'cal').goal,
  hist: Object.fromEntries(Object.entries(HIST).map(([d, r]) => [d, {plate: r.servings, ex: r.exCals, steps: r.relaxScore, pct: r.completionPct, kcal: Math.round(addUp(plateOf(r), []).rawCal)}])),
  log: S.body.days, weights: S.body.weights.length, week: weekRelaxDays().map(d => [d.date, d.score]), avg: weekRelaxAvg(),
  once: (() => { const d = dayState(), r = pastDay(HIST[S.dayDate], d); return same(r, pastDay(r, d)); })(),
  drawn: [...document.querySelectorAll('#week .days b')].map(b => b.textContent).filter(Boolean).map(Number),
  keys: Object.keys(localStorage).filter(k => /^mpv7_day_/.test(k)).map(k => k.slice(9))}; }"""


def add(plate, more):
    for i, n in more.items():
        plate[i] = plate.get(i, 0) + n


class Books:
    """What the app should hold, kept without looking at how it does it."""

    def __init__(self, now, cal):
        self.now, self.zone, self.cal = now, EAST, cal          # cal: food id -> calories
        self.shift, self.reset, self.past, self.log, self.weighed = None, '', {}, {}, set()
        self.day, self.slates, self.starts = self.real(), 0, 0     # how many days were put away, and how often one began: going back to a date too
        self.clear()

    def clear(self):
        self.plate, self.ex, self.steps, self.skip = {}, 0, 0, False

    def real(self):
        return self.now.astimezone(ZoneInfo(self.zone)).date()

    def kcal(self, plate):
        return sum(self.cal[i] * n for i, n in plate.items())

    def turn(self, opened=True):
        """The app is looked at: is it another day?"""
        real = self.real()
        day = self.shift[1] if self.shift and self.shift[0] == real and self.shift[1] > real else real
        if day > self.day:
            if opened:
                rec = self.past.setdefault(self.day, {'plate': {}, 'ex': 0, 'steps': 0})
                add(rec['plate'], self.plate)
                rec['ex'] += self.ex
                rec['steps'] = max(rec['steps'], self.steps)
                self.log.setdefault(self.day, {}).update(r=round(self.kcal(rec['plate'])), e=rec['ex'])
                if self.skip or 's' in self.log[self.day]:
                    rec['skip'] = self.log[self.day]['s'] = 1
            self.clear()
            self.slates += 1
        self.starts += day != self.day
        self.day = day                                           # an earlier date than it was: the plate comes along
        self.past = {d: r for d, r in self.past.items() if d >= day - timedelta(60)}

    def week(self, pct):
        out, n = [(self.day, self.steps)], 1                     # today has its place in the seven, also when it is not tracked
        for i in range(1, 31):
            d = self.day - timedelta(i)
            if n < 7 and d in self.past and pct[d] >= .9 and str(d) >= self.reset and not self.past[d].get('skip'):
                out.append((d, self.past[d]['steps']))
                n += 1
        return [[str(d), n] for d, n in reversed(out[1:] if self.skip else out)]


def main():
    a = argparse.ArgumentParser()
    a.add_argument('seed', nargs='?', type=int, default=1)
    a.add_argument('--seconds', type=float, default=35)
    a.add_argument('--page', default=os.path.join(HERE, '..', 'docs', 'index.html'))
    a = a.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    html = open(a.page, encoding='utf-8').read()
    rng, trail, faults, done = random.Random(a.seed), [], {}, {}

    def fault(what, detail):
        faults.setdefault(what, (detail, list(trail[-8:])))

    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch()
        # Either clock change can fall in it: a start in September or in January
        start = datetime(2026, rng.choice([1, 9]), rng.randint(5, 25), 13, tzinfo=timezone.utc)
        books, wins = Books(start, {}), []

        def clock():
            for w in wins:
                if w.get('zone') != books.zone:
                    w['cdp'].send('Emulation.setTimezoneOverride', {'timezoneId': books.zone})
                    w['zone'] = books.zone
            wins[0]['pg'].context.clock.set_fixed_time(books.now)

        def window(ctx):
            pg = ctx.new_page()
            pg.on('pageerror', lambda e: fault('error: ' + str(e)[:200], ''))
            pg.on('dialog', lambda d: d.accept())
            wins.append({'pg': pg, 'cdp': ctx.new_cdp_session(pg)})
            clock()
            pg.goto(URL)
            return pg

        def fresh():
            ctx = browser.new_context(viewport={'width': 412, 'height': 840}, service_workers='block')
            ctx.add_init_script('window.Worker = class { postMessage() {} terminate() {} };')     # no planner
            ctx.route('**/*', lambda r: r.fulfill(body=html, content_type='text/html; charset=utf-8') if r.request.url == URL else r.abort())
            wins.clear()
            return window(ctx)

        # Back in the app. "Only tracking": the planner stays out of it, the steps held are the ones set here; a tap that waits for it, or is asked about, counts
        track = "() => { dispatchEvent(new Event('focus')); if (_asking) document.getElementById('btn-track-add').click(); if (!S.trackingMode) { S.trackingMode = true; if (waiting().length) countWaiting(); saveState(); render(); } if (!_dayOpen) ACT.day(); }"

        pg = fresh()
        books.cal = pg.evaluate("() => Object.fromEntries(allFoods().map(f => [f.id, f.cal]))")
        ids = [i for i, c in books.cal.items() if c >= 80]
        pg.evaluate("() => { Object.assign(S.body, {on: true, heightIn: 70, age: 40}); logWeight(todayStr(), 180); applyAutoGoal(true); dayChanged(); }")
        books.weighed.add(books.day)
        settled, before = None, None                             # (day, target, has he eaten, slates, starts) as last seen; (day, target, starts) of the day before

        def check(pg):
            nonlocal settled, before
            s = pg.evaluate(LOOK)
            iso = {date.fromisoformat(d): r for d, r in s['hist'].items()}

            def same(what, is_, should):
                if is_ != should:
                    fault(what, f'on {books.day}: the app says {is_}, the books {should}')
            same('the date', [s['day'], s['today']], [str(books.day)] * 2)
            same("today's plate", [s['plate'], s['ex'], s['steps']], [books.plate, books.ex, books.steps])
            same('the past days', sorted(iso), sorted(books.past))
            for d, r in books.past.items():
                if d in iso:
                    h = iso[d]
                    same(f'a past day', [str(d), h['plate'], h['ex'], h['steps'], h['kcal']], [str(d), r['plate'], r['ex'], r['steps'], round(books.kcal(r['plate']))])
                    if books.log.get(d, {}).get('r', 0) < 700 and h['pct'] >= .9:
                        fault('a day hardly logged counts for the week', f'{d}: {h}')
            year = str(max((d for d in books.weighed if d <= books.day), default=books.day) - timedelta(365))     # older ones go, at the next new day
            same('the calories for the weight estimate', {d: {k: v for k, v in r.items() if k != 'g'} for d, r in s['log'].items() if d >= year},
                 {str(d): r for d, r in sorted(books.log.items()) if str(d) >= year})
            same('the weigh-ins', s['weights'], len(books.weighed))
            if set(books.past) <= set(iso):
                week = books.week({d: r['pct'] for d, r in iso.items()})
                same('the week', s['week'], week)
                same('the week as drawn', s['drawn'], [n for _, n in week])
                same('the average of the week', round(s['avg'], 6), round(sum(n for _, n in week) / max(1, len(week)), 6))
            same('today put away by two windows at once counts once', s['once'], True)
            same('days that were not put away', [k for k in s['keys'] if k != str(books.day)], [])
            if settled:
                day, was, ate, slates, starts = settled
                # After a flight west over midnight the date is back, but on a new, empty plate
                if books.day == day and books.slates == slates and ate and s['target'] != was:
                    fault('the calorie target moved after he had eaten', f'on {day}: {was} to {s["target"]}')
                if books.day != day:
                    before = (day, was, starts)                  # what the day before ended on: today may sit 20 a day from it, a date come by twice counted twice
                if before and abs(s['target'] - before[1]) > 20 * max(1, abs((books.day - before[0]).days), books.starts - before[2]):
                    fault('the calorie target jumped', f'{before[0]}, {before[1]} to {books.day}: {s["target"]}')
            settled = (books.day, s['target'], bool(books.plate), books.slates, books.starts)

        def back(pg):
            """He opens the app, or looks at it again."""
            clock()
            pg.evaluate(track)
            books.turn()

        def did(what):
            done[what] = done.get(what, 0) + 1
            trail.append(f'{books.now.astimezone(ZoneInfo(books.zone)):%Y-%m-%d %H:%M} {what}')

        end, far = time.time() + a.seconds, rng.randint(60, 200)   # far: after so many steps, two months without the app
        while time.time() < end:
            pg = rng.choice(wins)['pg']
            if rng.random() < .15:                               # a press before the app has looked at the clock, or at what the other window saved
                clock()
                books.turn()
                n, f = rng.choice([0, 150, 400]), rng.choice(ids)
                if rng.random() < .3:
                    books.ex = n
                    pg.evaluate("n => { const e = document.getElementById('ex-input'); e.value = n; e.dispatchEvent(new Event('input')); }", n)
                    did('exercise, unlooked')
                elif books.day.toordinal() % 5 or not books.plate:
                    pg.evaluate("id => document.querySelector(`#foods [data-food=\"${id}\"]`).click()", f)
                    add(books.plate, {f: 1})
                    did('a tap, unlooked')
            back(pg)
            r = rng.random()
            light = books.day.toordinal() % 5 == 0               # a day he hardly logs
            if r < .5:
                if light and books.plate:
                    pass
                else:
                    f = rng.choice(ids)
                    pg.evaluate('id => ACT.add(id)', f)
                    add(books.plate, {f: 1})
                    did('eats ' + 'something')
            elif r < .55 and books.plate:
                f = rng.choice(list(books.plate))
                pg.evaluate('id => ACT.less(id)', f)
                books.plate[f] -= 1
                books.plate = {i: n for i, n in books.plate.items() if n}
                did('takes one off')
            elif r < .60:
                books.ex = rng.choice([0, 150, 400])
                pg.evaluate("n => { const e = document.getElementById('ex-input'); e.value = n; e.dispatchEvent(new Event('input')); }", books.ex)
                did('exercise')
            elif r < .65:
                books.steps = rng.randint(0, 5)
                pg.evaluate("n => { S.relaxSteps = n ? {pro: n} : {}; dayChanged(); }", books.steps)
                did('steps')
            elif r < .70:
                d = books.day - timedelta(1)
                rec = books.log.setdefault(d, {})
                if rec.pop('x', None) is None:
                    rec['x'] = 200
                elif not rec:
                    del books.log[d]
                pg.evaluate('() => ACT.sleep()')
                did('sleep snack')
            elif r < .73:
                d = books.day - timedelta(rng.choice([0, 0, 1, 1, 2, 9, 20]))
                if d == books.day:
                    books.skip = not books.skip
                    if books.skip:
                        books.steps = 0
                else:
                    rec, past = books.log.setdefault(d, {}), books.past.get(d, {})
                    if rec.pop('s', None) is None:
                        rec['s'] = past['skip'] = 1
                    else:
                        past.pop('skip', None)
                        if not rec:
                            del books.log[d]
                pg.evaluate('d => { ACT.skipdays(); document.querySelector(`[data-skip="${d}"]`).click(); closeModal(); }', str(d))
                did('skips tracking ' + ('today' if d == books.day else 'a past day'))
            elif r < .77:
                d = books.day - timedelta(rng.choice([0, 0, 0, 1, 4]))
                if d >= start.date():
                    pg.evaluate("([d, lb]) => { logWeight(d, lb); if (d === todayStr() && !hasEaten()) applyAutoGoal(true); dayChanged(); }", [str(d), round(180 + rng.gauss(0, 3), 1)])
                    books.weighed.add(d)
                    did('weigh-in')
            elif r < .79:
                books.shift = (books.real(), books.day + timedelta(1))
                pg.evaluate('() => ACT.endday()')
                did('ends the day')
                books.turn()
            elif r < .80:
                books.reset = str(books.day)
                pg.evaluate('() => ACT.resetweek()')
                did('starts the week over')
            elif r < .83:
                f = rng.choice(ids)
                books.cal[f] = rng.randint(80, 900)
                pg.evaluate('([id, cal]) => { patchFood(id, f => ({...f, cal})); dayChanged(); }', [f, books.cal[f]])
                did('other calories')
            elif r < .87:
                pg.reload()
                books.turn()
                did('closes and opens')
            elif r < .89:
                if len(wins) == 1:
                    pg = window(pg.context)
                    did('a second window')
                else:
                    w = wins.pop(rng.randrange(2))
                    w['pg'].close()
                    pg = wins[0]['pg']
                    did('one window closed')
                    back(pg)
            elif r < .90:
                books.zone = EAST if books.zone == WEST else WEST
                did('flies to ' + books.zone)
                back(pg)
            elif r < .93:                                        # there for today only, but the day it was eaten keeps it
                f = f'temp-{len(books.cal)}'
                books.cal[f] = rng.randint(80, 900)
                pg.evaluate("([id, cal]) => { S.temp.push({id, name: 'Soup', cal, category: S.categories[0].id, extras: {}}); dayChanged(); ACT.add(id); }", [f, books.cal[f]])
                add(books.plate, {f: 1})
                did('a temporary food')
            elif r < .95 and len(ids) > 3:  # put away: gone from today, not from the days before
                f = rng.choice(ids)
                pg.evaluate("id => { archiveFood(id); dayChanged(); }", f)
                books.plate.pop(f, None)
                ids.remove(f)
                did('archives a food')
            elif r < .96:                                        # a new phone: everything back but today's plate
                data = pg.evaluate('() => JSON.stringify(libraryData())')
                old = pg.context
                pg = fresh()
                pg.evaluate('d => { const x = JSON.parse(d); if (!isLibrary(x)) throw new Error("its own backup is refused"); applyLibrary(x); dayChanged(); }', data)
                old.close()
                books.shift = None
                books.clear()
                books.turn(opened=False)
                did('a wiped browser and its backup')
            check(pg)
            # A few hours at a time, by night a jump; now and then days without the app
            far -= 1
            books.now += timedelta(days=rng.randint(61, 70)) if not far else timedelta(minutes=rng.choice([1, 40, 90, 200, 420])) if rng.random() < .97 else timedelta(days=rng.choice([2, 3, 9]))
        print(f'seed {a.seed}: {(books.now - start).days} days from {start:%Y-%m-%d}, {sum(done.values())} steps, {len(faults)} faults')
        print('  ' + ', '.join(f'{k} {n}' for k, n in sorted(done.items(), key=lambda x: -x[1])))
        for what, (detail, how) in faults.items():
            print(f'\n* {what}\n    {detail[:900]}')
            for h in how:
                print('    ' + h)
        sys.stdout.flush()
        os._exit(1 if faults else 0)     # closing the browser can take 15 s


main()
