# Meal Planner — project notes

## Working agreements

**Todos live in `I:/todo-inbox`** on the PC, not in this repo.
`python I:/todo-inbox/todo.py` prints this project's queue, top first; when a todo is
done, `python I:/todo-inbox/todo.py done ID "what came of it"` takes it off. The user
adds to it on the Go page (PC and phone); this app has no button for it.
It is a queue, not a log. (Git history is the log.)

Before you draw or change anything Matthew sees, one line of text too: read `I:/go/DESIGN.md` (on this PC), his guide for all his apps. What stands here under The screen goes first.

**Always push when you're finished.** The app is served to the user's phone from
GitHub Pages, so work that isn't pushed doesn't exist. Commit and `git push` at
the end of a session, and bump `CACHE_VERSION` in `docs/sw.js` whenever
`docs/index.html` changes, or installed PWAs keep serving the cached build.

## What this is

A single-file personal meal planner PWA. The whole app is
[docs/index.html](docs/index.html) (~3.6k lines, long lines — HTML, CSS, JS,
and the solver's Web Worker source all inline). GitHub Pages serves `docs/` at
the repo's Pages URL; the user installs it on their phone.

- [docs/sw.js](docs/sw.js) — service worker. Navigations are network-first for at most
  `WAIT_MS` (1.5 s; then the cached app opens and the update is kept for the next time),
  everything else stale-while-revalidate. `CACHE_VERSION` gates the cache. An error
  page (400 and up) is neither shown as the app nor kept: the cached app opens instead.
  A new version fetches its files with `cache:'reload'`: GitHub lets the browser keep a page ten minutes, and the old one got into the new cache.
  His other Pages apps share the origin and so the list of caches: delete only names that start with `meal-planner-`.
- [docs/manifest.webmanifest](docs/manifest.webmanifest), `docs/icons/` — PWA shell.
- `food-library.json`, `Blank Sheet - Sheet2.csv` — the user's real data,
  gitignored. Never commit them.
- Root-level `meal-planner*.html` files were the pre-PWA prototypes; deleted
  2026-08-04. They're in git history if a v-number is ever wanted back.

There is no build step and no package.json. Edit the HTML, reload. Three checks run in node, four in a hidden browser (Testing, below).

The screens are HTML strings, so every name that lands in one goes through `esc()`: foods,
goals and their units, tabs, presets, tags. The assistant names foods from web pages, and
the API key is in localStorage, where a script smuggled in by a name could read it.
Numbers are drawn without it: `onlyNumbers()` in `applyLibrary` makes sure a library that comes in (a file, the PC's copy) holds
numbers there, so a new numeric field goes in `NUMBERS`. The second wall is the Content-Security-Policy at the top of the page:
no handler in an attribute runs (`oninput=`: use a listener), no `eval`, and only the addresses in `connect-src` can be reached,
so a new server goes in there. Playwright's `wait_for_function` uses `eval`: poll in `page.evaluate` instead.

## Core model

**Goals** (`S.goals`, seeded from `DEF_GOALS`) drive everything. Each has a
`type` that decides how it's evaluated:

| type | meaning |
|---|---|
| `range` | value must land in `goal ± range` (calories; anchors the solver, can't be disabled) |
| `min` / `max` | summed metric floor / ceiling |
| `avg_min` / `avg_max` | calorie-weighted average floor / ceiling (health score) |
| `count_min` | at least N foods from `targetCategory` |
| `variety_min` / `variety_max` | weekly food-family diversity, judged from per-food `vtags` |

**Health and Sugar Equivalent are a pair.** `sugar` is a built-in `max` goal
(35 pts/day) scored in weighted points, not grams: each sweetener counts as the
grams of sugar it stands in for times a badness weight (`SUGAR_RUBRIC`, which is
also what the AI assistant is given). `health` is the catch-all for whatever no
other goal measures — score it as if every other enabled goal's metric didn't
exist, so a dessert isn't marked down twice for being sweet. `aiHealthNote()`
builds that ignore-list from the goals that are on, so adding a goal narrows
health by itself: the user's library carries Fiber, Saturated Fat and Sodium as
added goals (ids `fiber`, `satfat`, `sodium`, since 2026-12-19) and health there
means processing, whole-food content and micronutrients only. Stored health
scores are not rewritten when a goal is added — re-score the foods too. Snacks built
from protein isolates and added fibre anchor with candy (0.15–0.20): their
protein, fibre and low sugar are other goals' business and nothing else
recommends them (agreed with the user, 2026-12-19).

**A min/max goal can follow the day** (`per`, `rate`; the user's ask, to-do e0eb): `per:'weight'`
is `rate` per kg of body weight (protein, 1.5), `per:'cal'` is `rate` per 1,000 calories of the day's
target **plus logged exercise** (fiber 14, saturated fat 11, a tenth of the calories), `''` is one
number (sodium, 2,300 for everybody). `baseThr(g)` works out today's number; `g.threshold` is only the
stand-in until the weight is known, so never read it for a goal that may follow. Never what was eaten,
nor a widened window, moves these goals. `restThr(g)`, the number before exercise, sizes the steps and
is what Goals shows. The weight is `S.body.wt`, settled when the day starts, like the calorie target.
`guideGoal()` in `mergeGoals` hands the guideline to a saved goal that has no `per` yet; every save from the
goal dialog writes one, so his own choice stays.

`enabled === false` means off — `effGoals()` drops those, which removes them
from the workers, the DP fallback, and `precompHash()` in one place. `undefined` means on (back-compat).

**Per-food metrics** live in `f.extras[goalId]`; `getMetric(f,g)` falls back to
`g.default`. Adding a goal automatically adds a field to the food forms and a
property to the AI's tool schema — that coupling is the point, and it's why
parking unused goals (below) matters.

**The solver** is a branch-and-bound search whose source is the
`WORKER_CODE` string, spawned via blob URL. Five call sites: `precompute`
(which foods can start a plan; only for a day not started, `precompDue()`), `startIncFeasCompute` (which foods can still be
added; it answers for the day as soon as `dayStarted()`: food eaten, a food
skipped, or a step held), `startRestrictCompute` (`mode:'restrict'`, below),
`ensurePushCosts` (`mode:'push'`, the +N on cards, below),
and `askFewest` (that same mode with one question, for a day that is stuck or loosened, below). All five send
`dayQuestion()`, and in the worker `setUp()` makes the tables both searches read: what a question or a search needs to know goes in there, once. It never counts plans:
`coverage()` asks whether one exists (The card colour bar, below), so `canFinish` is certain, and `truncated`
(the sweep over the foods ran out of its 6 s) puts the cards on the estimate. Results are
cached against `precompHash()` / `incFeasHash()` — if you add anything that
changes feasibility, fold it into those hashes or you'll serve stale plans.
A worker's answer is filed under the hash taken when it **started**; if the state
has moved on by the time it finishes, it is dropped and run again. `renderBanner`
restarts whatever is stale (precompute, exact feasibility, the bars' sweep), so
code that changes a goal, a food or exercise only has to call `render()`; `dayChanged()` saves too and asks the
workers at once. `patchFood(id, to)` is the one way to change a food, wherever it is kept. A precompute
that throws is not restarted for the same hash (`_precompFailed`); the estimate stands in.

`spawnWorker` terminates each worker once it has answered, because Chrome never collects
a finished one (about 9 MB each, two or three per tap). It takes a message without an `id`
as the last one, so a run that sends several must put an `id` on all but its last, as
`pushSweep` does. Starting a worker costs many times what most answers do:
ask one good question, not thirty small ones.

The page itself must stay quick too: a tap draws the cards from `computeFeasibilityDP` before any worker answers.
`allFoods()` and `getFoodById()` build the whole library at every call, so neither belongs inside a loop over foods;
`maxServingsOf(f)` takes the food for that reason.

The two variety goals can go wrong only on a whole plate, so the search has to look ahead for them or it tries every
plate there is (until 2026-12-24 it did, and an unreachable one never ended): `weekOfFamilies()` keeps the week's families
for `search()` and `pushSweep` both, and `most()` / `tooMuch()` say the best that the calories left can still make of it. A bound
there may be too hopeful, never too strict. The question whether the day can finish has no time limit, so a new goal type needs such a bound too.

**A food at its `maxServings`** is in no plan, but he may still tap it, and that tap follows the rule of every card: it fits, or it asks with its +N.
So the check asks for one more of it (`full` in `setUp()`), and only that food's own answer counts: what else such a plan holds may fit no other day.

Decimals add up a hair off in floating point, so a plate exactly at a limit is **within** it: the worker, `allGoalsMet`,
`goalInfo` and the rough estimates all allow 1e-9. A new comparison with a limit needs the same, or the screen says done
and the planner says no.

Note `WORKER_CODE` is a **template literal**: a stray backtick or `${` anywhere
inside it (a comment is enough) ends the string and the whole app fails to parse.

## The screen  (one page, his choice of 2026-12-23, to-do 4f30)

One column, phone first. The skeleton in the HTML holds everything a finger can be in (the exercise field, the sort list)
and `render()` only fills the boxes around it, so a solver answer never takes a field away while he types. Whatever in those boxes can be
pressed goes in through `draw(el, html)`, which changes only what differs: three or four answers come in after a tap, and a mouse click with a redraw
between press and release is lost if its card was replaced (and laying out all cards anew was most of the work). `#top` is filled anew on purpose: kept, its bars would slide. Top to bottom:

- `#top`, always in view: calories, the other goals (the first 7), three buttons (assistant, add, menu). `renderTop`.
  Before the calories, the way back to Home, his front page of all apps (to-do 0097; copied from `I:/hub/home-button.html`):
  hidden until Home has opened the app on that device (`home-page` in localStorage), so nobody else sees it.
- `#day`, opened by the button under it: exercise, sleep, skip tracking, the goals in words (a loosened one says what it was), the week (a tap on it opens Skip tracking). `renderDay`, `weekHtml`.
- `#notices` (not saved, tracking only; no box for steps loosened: the 🔓 at the top has the number), `#plate` (last tapped first: the order of the keys of `S.servings` is the order he ate in, so add a serving through `serveOne`; while the mouse or the focus is on the plate nothing there changes place, or a second press on a + meets another food), `#foods`. A card shows every goal's number; `foodTone` colours
  only what stands out per calorie over the library.
- `openFoodSheet(id)`, behind ⋯ or a long press: one food's numbers, the day with one more of it, whether it fits and why
  not (`fillSheetSay`, written again as answers come in), and skip, edit, delete. `openMenu()` holds everything else.

`goalInfo(g, st)` is a goal against the day, in numbers, words and tone; use it wherever a goal is shown. A miss too small for the digits shown
(.548 of .55) shows as the last number that is still a miss, so the number never denies the words beside it. A button names its
action in `data-act` and one listener looks it up in `ACT`; a card is `data-food`. **Nothing may live in a hover text alone:**
a phone has none. A dialog can stay open for days (the phone is put away with it), and `S` be loaded anew under it: at a new day or another window's save
`refreshDialog()` draws again or closes what speaks of today, and what a dialog saves it looks up in `S` then (by id, never by its place in a list), never in what it held when it opened. `settleSteps()` waits while a dialog is open, so `closeModal()` ends with a `render()`.
A tap made while the exact check or the plans of an empty day are worked out (the first food too: the rough estimate lets in too much) is kept in `_waiting`, named in the banner, and taken as a fresh tap when the check is done (`nextTap`);
Cancel in the loosen dialog (`_asking`) drops that food's other waiting taps, and a food deleted or archived meanwhile is passed over.
A day that ends (midnight, End the day, here or on the other device) while a tap still waits counts it on that day, unasked (`countWaiting`).
Each window's waiting taps are in `lk('waiting')` too, for an app closed for good meanwhile: the next one opened takes them over (`takeWaiting`), on the day they were
tapped. So change the list only through `keepWaiting()` and read it through `waiting()`, which drops what another window has taken: else a tap counts twice.

**A wide window** (from 1,100 px, `WIDE`; to-do c1a4, "I like 1 and 2, as different screens") has the day at the left, always in view and always open (`dayShown()`), and the foods at the right as cards or as a table:
`#btn-view` switches, `lk('view')` keeps it, each browser its own. It is the same skeleton: `#side` is `display:contents` on the phone, so nothing there may count on that box, and all of the wide look stands in one block at the end of the styles.
`rowHtml()` is `cardHtml()` as a line of the table: what one shows of a food, the other shows too. A row is a `.fc[data-food]` like a card, so taps, keys and the checks need nothing of their own.
A column's head sorts (`sortBy`, `sortCol`): `S.sort` can be any goal, each way (`fiber_asc`), and the list of orders over the cards gets a line for one it does not have (`showSort`). `renderFoods` keeps that list right through `showSort()`, which touches it only when it is wrong: he may have it open.

**A quick second press** (under 0.4 s, `TWICE_MS`) at the same place counts only on the same thing: a dialog shut, one opened or a list that moved puts something else there, and
Close pressed twice ate the food behind it. One listener in the capture phase sees every press first and knows a thing by its dialog's title and its `data-` id, so a button that a list draws again
carries an id, never its place in the list. `.click()` and keys pass (`detail` 0), so only a real press (Playwright's mouse or tap) tries it.

**Keys, on the PC** (to-do c1a4): letters typed on the page go to the food of that name (`findFood`: the start of the name, else of its words, "chip bu"), Enter adds it, Escape lets go or closes a dialog.
A food in a folded group marks the group's name; no such food, no mark. Nothing on the screen says so. While a dialog is open `#app` is `inert`, so Tab stays in the dialog and nothing behind it can take the focus; one opened by key gives it back.
A card's `scroll-margin` keeps a found one clear of `#top`, a row's clear of the table's head.

**To buy** (to-do e88a) is a second kind of put away, beside Archive: `f.archived` is `'shop'` (`toBuy(f)`), `true` for archived, so whatever
hides an archived food hides it too. "Need to buy" in the food sheet puts it there; the button beside Eaten today, there only when the list
holds something, opens it (`openToBuy`), and a food bought keeps its row until that closes. He marks a food when he has just eaten the last of it,
so what was eaten stays: `allFoods()` still gives such a food, `archiveFood` marks it skipped for the day, and only the cards leave it out. Archive still
takes a food off today's plate. It stays in its group, so `foodsIn()` counts it there and the group cannot be deleted from under it.

**Dialogs** all go through `openModal`, which keeps the scroll place when the same title is drawn again: so a list redraws itself by
opening itself, without `closeModal()` first. The parts: `fg()` for a field (the label holds its control), `.row` for a line of a list,
`.picks` for a grid of choices, a checkbox is a switch, `.mactions` last, with what saves or closes (it stays in view while the rest scrolls).
Delete sits in the Edit of a food, goal or group, not in the list, and asks first (a weigh-in's ✕ asks too); only a temporary food goes unasked, with Undo. A dialog is called what the
menu calls it, without an icon. `foodFields()` is the one form for Add and Edit; Compare draws the card's numbers through `valsHtml()`.

## The card colour bar

The strip across the top of each food card answers one of two questions, chosen
in Goals and stored in `LS lk('barMode')` (default `'restrict'`):

- `'health'` — the food's health metric, the original behaviour.
- `'restrict'` — **how much of the rest of the day picking it closes off**:
  the number of currently-reachable foods that would no longer fit. Green rules
  out nothing, red rules out nearly everything. `edgeHtml(f)` renders it, `edgeSay(f)` says it.

`restrict[id]` is exact, not a heuristic, and it counts *other* foods — a food
ruling out a second serving of itself isn't included.

Counting plans doesn't work, here or for which foods still fit: on a loose day the tree holds
astronomically many over the same handful of foods, so a 1M-plan budget
covered only 21 of 90 foods. The worker's `coverage()` asks
**existence** questions instead — find one valid plan, then for each food still
unaccounted for look for one plan with it. Every
probe either marks at least one more food or proves that food can't join, so it
terminates in at most one probe per food and each probe stops at its first hit.
The bars ask the same of two foods at a time: "do A and B go together" is one question for both, and
one plan answers it for every two foods it adds, so `pair[]` keeps the answers and none is asked twice.
`probe()` counts the servings it asks about before `search()` starts, which stops at the first plan, and
the deadline is checked per *node* (a probe that proves no plan exists never
completes one, so a plan-completion check would never fire).

A probe cut short by the deadline reports **nothing** for that food rather than
an undercount — the bar stays striped (`.edge.none`) and `partial` is set.
Keep that property: a count with unanswered questions in it would be silently wrong.

## Relaxation steps and the score  (the app's central idea)

A goal is never relaxed by a bespoke number. Every goal has a **fixed step**
(`relaxStep(g)` — a 1/2/5 rounding of ~10% of its target, or an explicit
`g.relaxStep`), and a day's relaxation is stored as **whole step counts**:
`S.relaxSteps = {goalId: n}`.

- Calories carry an explicit `relaxStep: 50` in `DEF_GOALS` (the user's ask,
  2026-12-19); `mergeGoals` hands it to saved goals that lack one.
- `applySteps(g, n)` produces the relaxed goal. `range` goals **widen**
  (`range + n*step`); the target never moves. Everything else slides its
  threshold in its slack direction, floored at 0.
- Step size always comes from the **raw** goal in `S.goals`, so rungs stay the
  same size no matter how far the day is already relaxed. Passing an
  already-relaxed copy from `effGoals()` into `relaxStep`/`effRange` would
  double-count — don't.
- The day's score (the 🔓 at the top) is the steps **held right now**,
  `totalSteps(S.relaxSteps)`; there is no separate score field. **A few steps is a
  normal day**: the goals are the strict guideline numbers on purpose and the
  user expects to go up a few (to-do e0eb), so don't loosen a goal to bring the
  score down, and don't draw up to `FEW_STEPS` (3) as a warning. Try a food, back it out, and once `settleSteps()`
  gives the rung back the score drops with it (the user's ask, to-do 5108; it was
  a high-water mark until 2026-12-14). `saveDayState()` writes the held total as
  `relaxScore` so `HIST` keeps what the day ended on.
- The score is read **per day**, not as a running total: `weekRelaxDays()` gives
  the window's days oldest→newest with each day's score, `weekHtml` draws
  a box with that number per day, and `weekRelaxAvg()` — the one weekly figure
  the UI gives — is their rolling mean. `relaxTone(n)` is the shared
  green / amber / red ladder (0–3 / 4–6 / 7+) for those boxes, today's score;
  a card's +N is coloured by the day it would make (held + N).

**One question answers every loosening: the fewest steps, over all goals together, that a finished day
can do with** (the worker's `pushSweep`). It raises a price ceiling one step at a time until a plan
exists, so the first hit is the minimum. Asked with a food in the day it is the card's +N; asked of the day as it
stands (`askFewest(null)`) it is what a stuck day is loosened by, and what a loosened day may hand back. Until
2026-12-24 a rough estimate and two step-by-step searches did the last two and could stop a few steps too high:
don't bring back a search that tries goals one by one.

**The +N on a card that doesn't fit** is what adding it does to the day's score
(`S.push`, `ensurePushCosts`, `fillPush`): N is the fewest steps with that food in the day, that
total less the steps held now. It is counted from the unrelaxed goals because a
food can make a held step unnecessary, and `settleSteps()` would hand it back;
so N can be +0 or negative. The dialog swaps in the same whole step set
(`p.steps`), so the card, the button and the resulting score agree: keep that.
A search that runs out of time shows `≥N`, never a guess. While the number is
still unknown the badge is hidden, and a tap opens the dialog, which asks for that one food itself.
`pushSweep` repeats `applySteps`' arithmetic and `search()`'s goal tests, so a
new goal type or step rule has to be added there too, and to `tools/solver-check.js`,
which compares them.

**The day always holds the fewest steps it can finish with**, and it is never allowed to dead-end. `renderBanner`
calls `settleSteps()` in two cases: the exact check found no finished day from here (`incFeas.canFinish` false), then the
fewest steps are taken by themselves, no button, no warning; or the day can finish with steps held, then it takes the
new set only if that is fewer (a food taken off, a goal changed), so a tie never swaps one goal for another. `_settled` is the state
(`stepsKey()`) last answered for, written after the new steps are in: Undo of a deleted food brings back a state that is
not that one, so it is asked again. A question dropped by a dialog leaves `_settled` alone and the render after it asks anew.
Only a state that is stuck and answered shows a message.

## Automatic calorie goal  (Weight)

`S.body` holds a profile, the weigh-ins, and its own per-day calorie log; when
`body.on`, the calorie goal's **target** (`g.goal`) is written by the app instead
of by hand. Range, relaxation steps and everything downstream are untouched —
the solver just sees a different number.

- **Estimate.** `bodyFilter(b, today)` is a two-state Kalman filter over calendar
  days from the first weigh-in: `w` true weight (lb), `T` maintenance burn
  *before logged exercise* (cal/day). A finished day moves `w` by
  `(eaten − exCals − T)/3500`; a weigh-in pulls both states toward the scale.
  The prior for `T` is Mifflin-St Jeor × an everyday-activity factor
  (`bodyPrior`); the noise constants live in `BODY` and say what each one blurs.
  It is a pure function of `S.body`: `node tools/body-sim.js` pulls it out of
  the HTML and runs it against simulated dieters. Run that before changing a
  constant — what has to hold is the last column (weight actually lost per week
  lands on the chosen pace, sloppy logging included), and that the goal does not
  climb when nothing is logged.
- **History is hindsight.** `trace` (the chart's line and the "est" beside each
  weigh-in) is not what was believed on each day: a backward Rauch-Tung-Striebel
  pass at the end of `bodyFilter` rewrites every past day with everything
  learned since, so a surprising weigh-in bends the line instead of stepping it
  (to-do a6e7). Today's `w`, `T` and the target come from the forward pass and
  are untouched by it. The sim's last line checks that looking back is closer to
  the true weight than the estimate made on the day.
- **Unlogged days.** A day counts as logged when its calories reach
  `BODY.LOGGED × T`. Otherwise it is assumed to look like recent logged days
  (`habit`), so never-logged food gets absorbed into `T` and the goal still
  produces the intended loss. With no recent log at all the day is weight-neutral
  and teaches `T` nothing (the `a=0` branch) — without that, weight lost during a
  stretch of no logging reads as a fast metabolism and the goal runs away upward.
  Runs of unlogged days widen the weight variance quadratically (`gap`).
- **Skip tracking** (to-do 8ce8; the button under the top opens four weeks as a calendar, a tap skips a day or takes that back,
  `toggleSkipDay`) is for a day out of the ordinary, so it is **not** the unlogged day above: `s:1` in `body.days` makes it an
  unknown around weight-neutral, `SD_SKIP` wide (around what was logged, if that is already more than `T`), outside `habit`, and it teaches `T` nothing.
  The next weigh-ins say what it did to the weight. Like the snack it is not taken back out of a later target. The chart's line is dashed there.
  A skipped day is out of the week (`HIST[d].skip`), whatever was logged. Today it is `S.skipDay` in the day's slate: `trackingMode` goes on with it
  and the steps held are let go. A change of a past day moves today's target only while nothing is eaten, as a weigh-in does.
- **Target.** `bodyEstimate()` = `T − rate·3500/7`, to
  the nearest 10, never under `body.floor`. `applyAutoGoal()` settles it **when
  a day starts** and re-asserts it on launch and after the library file loads.
  It may move at most `BODY.SLEW` cal per day from the previous day's (`band`),
  and a weigh-in logged after eating never changes today's target — a goal that
  shifts under food already eaten can strand the day and charge a relaxation.
  Saving a changed setting clears `goal/goalDate/band`, which makes the next call a jump;
  Save (or Enter) with only a weigh-in typed does what Log does.
- **`body.days`** (`{r,e,g,x,s}` per date) is filled by `syncBodyDays()` at the end
  of `finalizeHistory()`, whether or not the feature is on. It exists because
  `HIST` prunes at 60 days and re-prices from the current library; the weight
  model needs a year of calories frozen as eaten.
- **Ate extra to sleep** (`toggleSleepSnack`) writes `body.snack` cal as `x`
  on **yesterday's** `body.days` record, and that is all it does: the snack was
  eaten after its day was over, so it is not logged as food and today's window,
  plan and settled target never see it (the user's ask, to-do ba96; until
  2026-12-19 it was room above today's window). `bodyFilter` counts `x` as eaten
  on top of whatever the day otherwise is (logged, habit or neutral) and keeps
  it out of `habit`. **The snack is written off as a loss**: nothing takes it
  back out of a later target (the user's decision, 2026-12-19; a set-aside that
  did so was removed). Counting it is what makes that true — an unmarked snack
  is absorbed into `T` like any unlogged food and the target quietly comes down
  to repay it. A second tap removes it.
  `x` and `s` are the fields written after a day is frozen: a date can hold them alone
  (never tracked), and `syncBodyDays` keeps them when the day's food
  arrives later.
- Weigh-ins can't be recomputed, so `body` rides in the library file and the
  JSON export — but `applyLibrary` only adopts a file's copy when this browser
  has no weigh-ins. The past days (`HIST`, and the "Start the week over" date) ride along by the same rule: only a browser
  without foods or without past days of its own takes them, and a day it has itself stays. Today's plate is only in the PC's copy. No personal numbers belong in the source: the repo is public.

## Day boundary

Dates are **local** calendar days (`localDateStr`; the old `toISOString` keys
flipped the day mid-evening in US time zones). `S.dayDate` pins which
`day_YYYY-MM-DD` key the in-memory state belongs to, and `saveDayState()`
writes to *that* key, never to "today" — that was the bug where a PWA left
open past midnight carried yesterday's food into the new day.
`rolloverIfNeeded()` compares `S.dayDate` to `todayStr()` and swaps slates; it
runs at the top of `render()`, on `visibilitychange`/`focus`/`pageshow`, and
once a minute. `finalizeHistory()` deletes a day key once it's folded into
`HIST`. A date can come by twice (ended early twice, a flight west over
midnight): the second slate's food is added to that date's record. Two windows can put the same slate away at once, and that one must not be added
twice: `nth` in a slate says how many were before it on its date, `times` in the record how many it holds (both are left out in the usual case, 0 and 1). Whatever starts a slate sets `nth` from `slatesIn()`.

**End the day** (menu) is the manual boundary: it writes
`lk('dayShift') = {from: realDate, to: nextDate}` and `todayStr()` returns `to`
while the real date is still `from`, so the finished day finalizes through the
normal path and anything eaten afterwards lands on the next slate. The shift
expires by itself when the calendar catches up. `loadDayState()` also carries a
one-time migration that adopts a future-dated (UTC) key as today.

## Weekly window

`weekWindowDates()` = today plus the most recent days tracked to
`QUALIFY_PCT` (90%) of goals, up to 7, leaving out untracked and skipped days and never
crossing the last "Start the week over" marker. `HIST` (localStorage, per date) keeps raw
servings so weekly budgets re-price against the current library, plus a frozen
`completionPct` and that day's `relaxScore`.

## Parked goals

The weekly **cost** budget and both **variety** goals ship disabled — they made
every food entry a chore (a price and family tags per food) for tracking the
user didn't use. Nothing is deleted: flipping them back on in Goals restores the
lines under the week, planner enforcement, the food-form fields, and the AI's `cost` /
`vtags` parameters, all of which key off `enabled`.

Consequence to preserve: **a disabled goal is invisible to the AI assistant** —
`metricGoalsOn()` / `aiVarietyOn()` gate the system prompt and tool schema, so it
never invents values for a parked metric. Forms follow the same rule, and
`extrasFromForm(form, prev)` carries a parked metric's stored value through an
edit instead of dropping it. A slider stops at every .05, so it counts only once it was moved: a food scored .62 stays .62.

## Persistence

- **localStorage** is the source of truth (`mpv7_` prefix via `lk()`): library
  (goals/overrides/custom/categories), per-day state (`day_YYYY-MM-DD`), `hist`, `body`,
  `precomp`.
- **Two windows share it** (the installed app and a browser tab), and `saveState()` writes everything a window holds.
  So every change of a key in `MARKED` leaves a new `mark`, and a window that finds a mark it does not know
  (`isBehind`) loads before it does anything else: `rolloverIfNeeded()`, on a return to the app, each minute, each
  `render()`, and 100 ms after the other's save. A new key that holds data belongs in `MARKED`; write through `LS.set`.
  A window in the background does not hear the other's save, so what comes back late (a worker's answer, the assistant's) must not
  `saveState()` before `isBehind()` or `rolloverIfNeeded()` was asked: it would put the old copy over the new.
- **A save can fail** (no room: all of the user's Pages apps share one 5 MB). `LS.set` returns false, drops the cached
  plans to make room, and what still fails is in `_unsaved`, which puts "Not saved" in the notices. Delete an old
  copy only after `LS.set` of the new one said true.
- **IndexedDB** (`mpv7-lib`) stores only the File System Access handle.
- `initPersistentStorage()` requests `navigator.storage.persist()` once at
  launch. Since localStorage *is* the data, this — not the linked file — is what
  actually keeps it safe; browsers grant it to installed PWAs. The Library modal
  reports the result (`_persisted`).
- The linked `food-library.json` is a backup mirror, written fire-and-forget on
  every `saveState()`. Permission can lapse between sessions; the app never
  auto-prompts (a surprise browser dialog every launch was worse).
- **At launch the linked file is read only when somebody else wrote it.** `lk('fileAt')` is the file's time
  when it and this browser last held the same. Still that time: what is here is as new or newer (an edit made in the
  second before the app closed never reached the file) and goes out. Another time: another browser wrote it, and it
  comes in and is saved here at once. While a save fails here (`_unsaved`) no time is kept, so the file is read next time.
  Linking writes to the file, so `pickLibFile` refuses one that `isLibrary()` does not know.
- **A library with one bad entry is refused whole** (`isLibrary()`: a food, goal, group or activity without an id or a name, a food without
  calories, tags that are no list, a goal of an unknown kind; in the PC's copy also a day, foods or goals missing), before anything changes: once saved, such an entry can leave the app empty at every launch. A linked file that
  fails it at launch is left alone, not written over, and a banner says so. A new field the screens cannot do without belongs in that check.
- **Don't nag about a lapsed file permission.** A lapse parks the handle in
  `_lapsedHandle` (not `_libFileHandle`, so no write is attempted). At launch it
  is *silent* unless `haveLocalLibrary()` is false — only then is the file the
  one copy of the data and worth interrupting for. The banner otherwise appears
  when a write finds the permission gone (not after a launch without it: `saveLibraryToFile` stops first), carries a "Not now"
  (`_reauthMuted`, session-scoped), and the status plus a Re-authorize button
  live in Library. `reauthLibFile(handle, action)` is the one re-grant path.
- **Shared with the PC** (Library → "Same on phone and PC", off until ticked; to-dos d3b3 and c1a4). Every browser with the switch
  on holds the same foods, goals, weigh-ins, past days and day; the sort, the bar's question and the AI key stay each one's own.
  `shareDoc()` (`libraryData()` plus the day) goes to `tools/pc-copy/serve.py` through `tailscale serve` on https port 8445: 1 s after a
  change, on leaving or returning, at launch; in view it looks every 15 s. Silent when the PC is away. The PC's file is the backup too.
  - The server takes a save only on top of the newest `rev`; else the app gets the other's copy and `joinDocs(base, mine, theirs)` puts both
    together. `base`, the last common copy, is in `lk('sync')`. One side changed: taken. Both: field by field, the later change; servings and
    exercise **add up**, so the base must be right or food counts twice. That is why a save on its way is kept (`sent`) and the server names the
    last one it took of each device (`acks`): an app closed right after a tap never hears the answer. One not answered may still land later, so it goes
    again unchanged, under the same `id`; a new `id` for it would count its food twice. No room for the base: the window remembers it (`_sync`) and leaves a name in
    `lk('sync')`, so another window's save makes it void; read it through `syncKept()`. Without a base the larger number counts.
  - Copies are compared as seen from the same day (`asOf`), the later of the two. What a device works out by itself at a new day (`SETTLED`, frozen
    calories, scores) is no change (`changedSince`), so a PC left on cannot end the day of a phone still on yesterday's; End the day does.
    A new field that is worked out and not entered belongs in that list, or idle devices send for nothing.
  - `takeDoc()` saves the outcome as another window would, and `rolloverIfNeeded()` loads it: dialogs, workers and waiting taps need nothing of their own.
  - Ticked in a browser without a library (`haveLocalLibrary()`): the PC's copy comes in. With one: it asks, and yes replaces what is there.
    A copy with `rev` 0 is from before sharing; the phone's goes over it. While shared, a linked file is written, not read.
  Older copies are kept under `tools/pc-copy/data/days/` (gitignored). The server answers only the
  Pages origin and, over Tailscale, only the user's own login: keep both checks.
  **No new copy for days?** `data/asked.json` says when a phone or a PC last asked and what came of it (every device not on Android counts as PC). No line of the phone's: it never
  got here. The line in Library and backup says when Chrome is what blocks it (`pcBlocked`).
  `tailscale status` can take over 30 s on a full PC, so no request waits for it: `data/tailnet.json` keeps its last
  answer over a restart (`Owner`).
  An address of it opened in a browser gets a page of words with no data (he opened the
  link `setup.cmd` prints and took the JSON refusal for a fault). A running server keeps
  its old code until Windows restarts it. Chrome asks before the app may reach the PC;
  once refused it fails like a PC that is off, so `setPcCopy()` looks the permission up.
  A copy that is gone or damaged (a hard crash of the PC) is answered with the newest older one that can be read (`Store.newest`).
  `python tools/pc-copy/check.py SEED` (20 s) wipes a phone and brings it back, then lets three devices tap, go offline, lose answers, close
  and change days at random against books of its own, with `serve.py` itself in a folder of its own: run it with two seeds
  after a change to the server, `libraryData`, `applyLibrary`, the day's fields, the day boundary or anything in this part. The planner is not in it:
  `python tools/pc-copy/both-check.py SEED` (45 s) has it, two devices eating one day at random: the same steps, the fewest, the same cards, every tap once.
  Run that after a change to waiting taps, `settleSteps` or what a day holds.
  `tools/pc-copy/setup.cmd` is the one-time switch-on (Startup shortcut plus
  `tailscale serve`), and the user runs it himself.
- Day state is ephemeral by design: `servings`, `exCals`, `excluded`,
  `trackingMode`, `skipDay`, `relaxSteps`, `relaxScore`, `temp` foods.
- Temp foods (`isTemp(f)`) carry `tempTag(f)` wherever their name shows, and a 🗑 on the card beside ⋯
  (to-do 5ca8): skipping a food that is gone tomorrow is deleting it. `deleteTempFood()` asks nothing and leaves
  an 8 s Undo bar (`showUndo`). The bin stays bright on a dimmed card.

## AI assistant

OpenAI Responses API, key + model in localStorage, `prevId` chains turns. `AI.owed` holds tool results the server
has not had yet (a connection cut off halfway): it refuses every message until they come, so they go with the next.
A message that never got there goes back into the field (`AI.unsent`), and every ask ends in words, a tool's result or a ⚠ line.
Another key or model in Setup ends the thread (`aiForget`): the server refuses to go on with it. An answer still on its way then does what it asks for, but hands on no thread (`AI.thread`).
Tools: `web_search`, `add_food` and `update_foods` (which sets tags too, when variety is on). The system prompt embeds the enabled goals, the whole library,
and what's been eaten. The assistant names the food it changes, so `aiFoods()` gives every food it sees
a name of its own ("Chili (temp 2)") for the prompt, the answer of `add_food` and the lookup (`aiFindFood`).
Archived foods are not in it, and a name that fits two foods changes neither: it goes back as missed.

## Testing

`node tools/names-check.js` (a second) finds calls to functions that no longer exist. Run it after every
change: one deleted by mistake kills only the screens that call it, and the two checks below do not open a screen.
`node tools/body-sim.js` checks the weight/maintenance estimator (see Automatic
calorie goal). `node tools/solver-check.js` checks the planner: on 1,500 made-up days
(about 8 s; a count and a first seed can follow) it lists every plate that can still come
of the day and compares what fits, whether the day can finish, the bars, the +N, the fewest steps of the day and "all goals
met". Run it after any change to the worker, a goal type, a step rule or the rough estimate.
It cuts functions out of the HTML by name, so a renamed one stops it with "not found".
`python tools/press-check.py SEED` (a minute, hidden Chrome, his foods from the PC copy when they are there) presses everything
at random and checks after each press that nothing broke, all is saved and a reload gives the same day. Run it after a change to a
screen or to saving, with two seeds, and with `--wide` too (the PC's window; an odd seed starts in the table); a new button or dialog is in it by itself.
`python tools/plan-check.py SEED` (35 s, hidden Chrome, his foods with other calories) eats whole days by the cards: one that fits asks nothing and costs no step,
one with +N moves the score by exactly N, and who taps only what fits ends with every goal met. Before each tap it reads the food's page: the day it promises, how many foods it rules out and which goals it loosens must be what comes of the tap. The first tap often comes before the planner has answered. Run it after a change to tapping, loosening, `settleSteps`, `goalInfo`, the food page or the worker.
`python tools/days-check.py SEED` (40 s, hidden Chrome) lives through one to three made-up months (days ended early, flights, clock
changes, a second window, a backup brought back) and keeps its own books beside the app: past days, the week, `body.days`, the target.
Run it after a change to the day boundary, `HIST`, the week, `syncBodyDays`, `applyAutoGoal` or the backup, with two seeds. The planner is not in it.
`python tools/ai-check.py SEED` (15 s, hidden Chrome, no food of his) talks to the assistant at random, against a stand-in as strict as OpenAI's server about threads and tool results,
with answers cut off, Setup changed, midnight or a second window's save meanwhile, and keeps books of the foods. Run it with two seeds after a change to the assistant.
Everything else:

No harness exists, but headless Chrome is a good one. The pattern used so far:
copy `docs/index.html` to the scratchpad, inject a `<script>` before `</body>`
that calls the app's own functions and reports via `document.title`, then

```
chrome.exe --headless --disable-gpu --no-sandbox --virtual-time-budget=8000 --dump-dom <url>
```

Chrome may print its output and then never exit, or stall under virtual time with
the page's solver worker running: wrap it in `timeout -k 2 15`, give each run its own
`--user-data-dir`, and for synchronous checks leave `--virtual-time-budget` off.

Playwright for Python is installed on the PC and is the easier route for anything
with a worker: serve `docs/` from a thread, open it with `service_workers='block'`,
and wait in `page.evaluate` for `!_computing && !_incComputing && !_restrictWorker` (top-level `let`s
are visible to `page.evaluate`). Closing Chrome can take 15 s, so print the results
and `os._exit(0)` instead; run independent cases as separate processes, about five
at a time.

Synchronous checks work off `file://`. Anything that awaits a **worker** needs a
real server (`python -m http.server`) *and* real time — virtual time expires
while the main thread idles, so run Chrome in the background, have the page
`fetch('/REPORT/...')` its results, and read them out of the server log.
