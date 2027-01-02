# Meal Planner: project notes

Every session reads this file whole: it holds what the next one would break without knowing it. The rest is in git and `GO.md`.
Make a line here shorter for each you add; no dates or stories.

## Working agreements

**Todos live in `I:/todo-inbox`** on the PC, not in this repo. `python I:/todo-inbox/todo.py` prints this project's queue, top first;
`python I:/todo-inbox/todo.py done ID "what came of it"` takes a finished one off. The user adds to it on the Go page (PC and phone).

Before you draw or change anything Matthew sees, one line of text too: read `I:/go/DESIGN.md` (on this PC), his guide for all his apps.
What stands here under The screen goes first.

**Always push when you're finished.** His phone gets the app from GitHub Pages, so work that isn't pushed doesn't exist. Commit and `git push` at
the end, and bump `CACHE_VERSION` in `docs/sw.js` whenever `docs/index.html` changes, or installed PWAs keep the old build.

**The repo is public.** Never commit `food-library.json`, `Blank Sheet - Sheet2.csv` (his data, gitignored) or any personal number.

## What this is

A meal planner PWA for one person, phone first. The whole app is [docs/index.html](docs/index.html) (some 4,400 long lines: HTML, CSS, JS and the
solver's Web Worker source inline). No build step, no package.json: edit the HTML, reload.

- [docs/sw.js](docs/sw.js), the service worker. Navigations are network-first for at most `WAIT_MS` (1.5 s), then the kept app opens and the update
  waits for the next time; everything else is stale-while-revalidate. An error page (400 and up) is neither shown as the app nor kept,
  nor a page that stalls or breaks off halfway: the network has answered once the whole page is in.
  A new version fetches its files with `cache:'reload'`: GitHub lets the browser keep an old page ten minutes.
  His other Pages apps share the origin, and so the list of caches: delete only names that start with `meal-planner-`.
- [docs/manifest.webmanifest](docs/manifest.webmanifest), `docs/icons/`: the PWA shell.

**Two walls against a script in a name** (the assistant names foods from web pages, and the API key is in localStorage).
(1) Screens are HTML strings, so every name that lands in one goes through `esc()`: foods, goals, units, tabs, presets, tags. Numbers are drawn
without it, because `onlyNumbers()` in `applyLibrary` makes them numbers when a library comes in: a new numeric field goes in `NUMBERS`.
(2) The Content-Security-Policy at the top of the page: no handler in an attribute (`oninput=`: use a listener), no `eval`, only the servers in `connect-src`, pictures only from here or as `data:`.

## Core model

**Goals** (`S.goals`, seeded from `DEF_GOALS`) drive everything. The `type` decides how one is judged:

| type | meaning |
|---|---|
| `range` | value must land in `goal ± range` (calories; anchors the solver, can't be disabled) |
| `min` / `max` | summed metric floor / ceiling |
| `avg_min` / `avg_max` | calorie-weighted average floor / ceiling (health score) |
| `count_min` | at least N foods from `targetCategory` |
| `variety_min` / `variety_max` | weekly food-family diversity, from per-food `vtags` |

`enabled === false` means off, `undefined` means on. `goalsPlanned()` drops what is off, and a floor (`min`, `avg_min`) that over half of the library has no number for (temporary foods and To buy decide nothing: a day over is judged by the same goals): that one is
counted and shown ("not planned yet") but neither planned nor loosened. `effGoals()`, the workers, `allGoalsMet` and the past days go by it; `goalsOn()` is only for what is shown.

**Health and Sugar Equivalent are a pair.** `sugar` is a `max` goal (35 points a day): the grams of sugar a sweetener stands in for, times a badness
weight (`SUGAR_RUBRIC`, which the assistant gets too). `health` is the catch-all for what no other goal measures, scored as if the other enabled goals' metrics
didn't exist; `aiHealthNote()` builds that ignore-list. His library has Fiber, Saturated Fat and Sodium as goals (`fiber`, `satfat`, `sodium`),
so health there means processing, whole-food content and micronutrients. Add a goal like that, and the foods need new health scores: stored ones stay.
Snacks of protein isolate and added fibre anchor with candy (0.15–0.20): agreed with him.

**A min/max goal can follow the day** (`per`, `rate`): `'weight'` is `rate` per kg of body weight (protein, 1.5), `'cal'` is `rate` per 1,000 calories of
the day's target **plus logged exercise** (fiber 14, saturated fat 11), `''` is one number (sodium 2,300). `baseThr(g)` is today's number; `g.threshold` is only
the stand-in until the weight is known, so never read it for a goal that may follow. What was eaten, or a widened window, never moves these goals.
`restThr(g)`, the number before exercise, sizes the steps and is what Goals shows. The weight is `S.body.wt`, settled when the day starts.
`guideGoal()` in `mergeGoals` hands the guideline to a saved goal without `per`; the goal dialog always writes one, so his own choice stays.

**Per-food metrics** live in `f.extras[goalId]`; one that is not there is a gap (`hasMetric`): `getMetric` counts it as `g.default`, screens show "–" (`isGap`) and sort it last, the assistant sees "?". Never store the default for it.
A goal added is by itself a field in the food forms and a property in the assistant's tools: that is the point. Change a food through `patchFood(id, to)` only.

**Parked goals.** Weekly cost and both variety goals are off: they made each food entry a chore. Turned on in Goals, all of it is back.
**A goal that is off is invisible to the assistant** (`metricGoalsOn()`, `aiVarietyOn()`), so it never invents values for one, and to the forms:
`extrasFromForm(form, prev)` carries its stored value through an edit. A slider stops at every .05 and counts only once moved: .62 stays .62.

## The solver

One search, `day()` in the `WORKER_CODE` string: is there a finished day with these foods in it and at most `T` steps? That is a **template literal**: a stray backtick or `${` in it, a comment's too, and the whole app fails to parse.

Five callers, all with `dayQuestion()`; in the worker `planner()` works out once what all of them need:
`precompute` (which foods can start a plan; only for a day not started, `precompDue()`; it sends no plate, as a waiting tap may fill it meanwhile),
`startIncFeasCompute` (which can still be added, once `dayStarted()`: food eaten, a food skipped, or a step held),
`startRestrictCompute` (the bars), `ensurePushCosts` (the +N) and `askFewest` (the fewest steps of the day itself).

- **It never counts plans, it asks whether one exists** (`fits()`): find a plan, then one for each food not yet in any. Counting covered 21 of 90 foods in a
  million plans. So `canFinish` is certain; `truncated` (the sweep's 6 s ran out) puts the cards on the estimate.
- **Hashes.** Answers are cached against `precompHash()` / `incFeasHash()`: what changes feasibility goes in there, or stale plans are served. An answer is filed
  under the hash of when it **started**, and dropped and asked again if the state moved on. `renderBanner` restarts whatever is stale, so code that changes a
  goal, a food or exercise only calls `render()`; `dayChanged()` saves too and asks at once. A precompute that throws is not retried for the same hash (`_precompFailed`).
- **Workers.** `spawnWorker` ends each one once it has answered (Chrome never collects them, 9 MB each) and takes a message without an `id` as the last:
  a run that sends several puts an `id` on all but its last (push mode). Starting one costs more than most answers: one good question, not thirty small ones.
- **The page must stay quick:** a tap draws the cards from `computeFeasibilityDP` before any worker answers. `allFoods()` and `getFoodById()` build the whole
  library at each call: never in a loop over foods (`maxServingsOf(f)` takes the food for that reason).
- **Variety goals need a bound**, as they go wrong only on a whole plate: `weekOfFamilies()`, `most()`, `tooMuch()` say the best the calories left can still
  make of it. A bound may be too hopeful, never too strict. Whether the day can finish has no time limit, so a new goal type needs such a bound too.
- **A food at its `maxServings`** is in no plan, but he may tap it and the card's rule holds: `full` asks for one more, and only that food's own answer counts.
- **1e-9.** Decimals add up a hair off; a plate at a limit is **within** it: worker, `allGoalsMet`, `goalInfo` and the estimate allow 1e-9 (calories are whole: only the worker), and so must a new comparison.
- **Three ways to an answer, in turns:** `weigh()` adds the limits up by weights and proves most a "no" at once, `mend()` changes the last plan found and is quick with a "yes", `walk()` tries every plate and
  settles the rest. Only `weigh` and `walk` may say no, only a plate that `price()` passed is a yes. Without the first two, twice his foods took 6 s and more for a tap.
- A new goal type or step rule goes into `thr()` and `price()` (they repeat `applySteps`' arithmetic and the goal tests), a line for `weigh` and `mend` if it adds up over servings, and `tools/solver-check.js`, which knows each by itself.

**The colour bar** on a card answers one of two questions, chosen in Goals (`lk('barMode')`): `'health'`, or `'restrict'` (default): how many other foods that still
fit would no longer fit with this one. Green rules out nothing. `edgeHtml(f)` draws it, `edgeSay(f)` says it. `restrict[id]` is exact and leaves out a second
serving of the food itself. "Do A and B go together" is one question for both, kept in `pair[]`. The servings asked about are counted before the
search starts, and the deadline is checked per *node*. A question cut short reports **nothing**: the bar stays striped (`.edge.none`, `partial`), never an undercount.

## Relaxation steps and the score  (the app's central idea)

A goal is never relaxed by a number of its own. Every goal has a **fixed step** (`relaxStep(g)`: about 10% of its target rounded to 1/2/5, at least 1 for a whole number: it may be a count; or an explicit
`g.relaxStep`; calories 50, his ask), and a day holds **whole step counts**: `S.relaxSteps = {goalId: n}`.

- `applySteps(g, n)`: `range` goals **widen** and the target never moves; the others slide their threshold, floored at 0. The step size comes from the **raw**
  goal in `S.goals`; passing a relaxed copy from `effGoals()` into `relaxStep`/`effRange` counts twice.
- The score (the 🔓 at the top) is the steps **held right now**, `totalSteps(S.relaxSteps)`: a food tried and taken off costs nothing. `relaxScore` in the slate is it, for `HIST`.
- **A few steps is a normal day**: the goals are strict guideline numbers on purpose. Don't loosen a goal to bring the score down, nor draw up to `FEW_STEPS` (3)
  as a warning. `relaxTone(n)` is the one ladder, green / amber / red (0–3 / 4–6 / 7+); a card's +N is coloured by the day it would make (held + N).
- By **day**, never a running total: `weekRelaxDays()`, drawn by `weekHtml`; `weekRelaxAvg()` is the only weekly figure.

**One question answers every loosening: the fewest steps, over all goals together, a finished day can do with** (push mode raises `T` until a plan
exists). Don't bring back a search that goes goal by goal: it stops too high.

**The +N on a card that doesn't fit** (`S.push`, `ensurePushCosts`, `fillPush`): the fewest steps with that food in the day, less the steps held now. Counted from
the unrelaxed goals, as a food can make a held step unnecessary, so N can be +0 or negative. The dialog swaps in the same whole set (`p.steps`), so card, button
and resulting score agree: keep that. A search out of time shows `≥N`, never a guess; an unknown N hides the badge, and a tap then asks for that one food.

**The day always holds the fewest steps it can finish with, and never dead-ends.** `renderBanner` calls `settleSteps()`: no finished day from here
(`incFeas.canFinish` false), then the steps are taken by themselves, no button, no warning; steps held, then a new set only if it is fewer (a tie never swaps goals).
`_settled` is the state (`stepsKey()`) last answered for, written after the new steps are in. A question dropped by a dialog leaves it alone, and the next render asks anew.

## The screen  (one page, his choice)

One column, phone first. The skeleton in the HTML holds everything a finger can be in (the exercise field, the sort list), and `render()` fills the boxes around it.
What can be pressed in those boxes goes in through `draw(el, html)`, which changes only what differs: answers come in after a tap, and a mouse click is lost if its
card is replaced between press and release. `#top` is filled anew on purpose: kept, its bars would slide. Top to bottom:

- `#top`, always in view: calories, the other goals (first 7), three buttons (assistant, add, menu). `renderTop`. Before the calories the way to Home, his page of
  all apps (from `I:/hub/home-button.html`), hidden until Home has opened the app on that device (`home-page` in localStorage).
- `#day`, opened by the button under it: exercise, sleep, skip tracking, the goals in words, the week (a tap opens Skip tracking). `renderDay`, `weekHtml`.
- `#notices`: not saved, tracking only. No box for steps loosened: the 🔓 has the number.
- `#plate`, last tapped first: the order of the keys of `S.servings` is the order he ate in, so add through `serveOne`. While the mouse or the focus is on it nothing
  there changes place, or a second press on + meets another food.
- `#foods`. A card shows every goal's number; `foodTone` colours only what stands out per calorie over the library (an average: red to .20, amber to .45, green from .80; his ask).
- `openFoodSheet(id)`, behind ⋯ or a long press: one food's numbers, the day with one more, whether it fits and why not (`fillSheetSay`), skip, edit, delete.
  `openMenu()` holds everything else: names only, what resets or ends apart.

`goalInfo(g, st)` is a goal against the day, in numbers, words and tone: use it wherever a goal is shown. A miss too small for the digits (.548 of .55) shows as the
last number that is still a miss. A button names its action in `data-act`, looked up in `ACT` by one listener; a card is `data-food`.
**Nothing may live in a hover text alone:** a phone has none. A button drawn under 44 px goes in the `pointer:coarse` list, which widens its press unseen.

**Dialogs** go through `openModal`: the same title drawn again keeps its scroll place, so a list redraws by opening itself. The phone's Back closes one (`_closer`, a `CloseWatcher`). Parts: `fg()` (the label
holds its control), `.row`, `.picks`, a checkbox is a switch, `.mactions` last, always in view, with what saves or closes. Delete sits in the Edit of a thing, not in the
list, and asks first; only a temporary food goes unasked, with Undo. A dialog is called what the menu calls it. `foodFields()` is the one form for Add and Edit; Compare uses `valsHtml()`.
- **One can stay open for days**, and `S` be loaded anew under it: at a new day or another window's save `refreshDialog()` draws again or closes what speaks of today.
  What a dialog saves it looks up in `S` then, by id, never by place in a list, and it writes only the fields that were changed (`changes(form)`).
  A list there must hold what is stored, also when that is gone (`catOpts`): else it shows its first line, and Save stores that.
- `settleSteps()` waits while one is open, the chat excepted, so `closeModal()` ends with a `render()`.
- A swipe stays in it (`overscroll-behavior` on `#overlay` and `.mbox`): else the page behind slides, and a pull at its top reloads the app. A scroll that begins on a slider puts its number back (`_slid`).

**Taps that wait.** A tap made while the check runs, the first food of a day too, is kept in `_waiting`, named in the banner, and taken as a fresh tap after (`nextTap`).
Cancel in the loosen dialog (`_asking`) drops that food's other taps; a food deleted or archived meanwhile is passed over. The day changed under that question
(the assistant, another device): it stays open and is asked anew (`_askAgain`), and a press on its old button does nothing. A day that ends meanwhile, here or on the
other device, counts them on that day, unasked (`countWaiting`). They are in `lk('waiting')` too: `takeWaiting` counts on the day of the tap what a closed window
left, and a window's own when another one ended the day. Change the list only through `keepWaiting()` and read it through `waiting()`, or a tap counts twice.

**A quick second press** (under `TWICE_MS`, 0.4 s) at the same place counts only on the same thing: Close pressed twice ate the food behind it. One capture listener knows
a thing by its dialog's title and its `data-` id, so a button a list draws again carries an id, never its place. `.click()` and keys pass (`detail` 0): only a real press tries it (`real_presses` in `press-check`).
A place is the whole of what was pressed, but beside a dialog only the finger's spot: that is the whole window.

**A wide window** (from 1,100 px, `WIDE`) has the day at the left, always open (`dayShown()`), the foods at the right as cards or as a table: two screens, his choice.
`#btn-view` switches, `lk('view')` keeps it per browser. It is the same skeleton: `#side` is `display:contents` on the phone, so nothing there may count on that box; the wide look is
one block at the end of the styles. `rowHtml()` is `cardHtml()` as a line: what one shows of a food, the other shows too, and a row is a `.fc[data-food]` like a card.
A column's head sorts (`sortBy`, `sortCol`): `S.sort` can be any goal, each way (`fiber_asc`). `showSort()` keeps the list of orders right and touches it only when wrong: he may have it open.

**Keys, on the PC:** letters typed on the page find the food (`findFood`: the start of its name, else of its words), Enter adds it, Escape lets go or closes a dialog.
Nothing on the screen says so. Tab in a dialog makes `#app` `inert` (never the opening: that styles every card anew). `scroll-margin` keeps what has the focus, a button too, clear of `#top` and the table's head.

**To buy** is a second kind of put away: `f.archived` is `'shop'` (`toBuy(f)`), `true` for archived, so whatever hides an archived food hides it too. He marks a food when he
has just eaten the last of it, so what was eaten stays: `allFoods()` still gives it, `archiveFood` marks it skipped for the day. Archive does take a food off
today's plate, with Undo (`unarchive`; `ofToday`, `backToday`; the assistant's too). `tidyDay()` holds the same two rules for a library that comes in (shared, file, Import). It stays in its group: `foodsIn()` counts it. `openToBuy` keeps a bought food's row until it closes.

**Temporary foods** (`isTemp(f)`) carry `tempTag(f)` wherever their name shows, and a 🗑 on the card, bright on a dimmed one too. `deleteTempFood()` asks nothing and leaves an 8 s Undo (`showUndo`).

## Automatic calorie goal  (Weight)

`S.body` holds a profile, the weigh-ins and its own calorie log per day. With `body.on` the app writes the calorie goal's **target** (`g.goal`); the solver just sees another number.
Run `node tools/body-sim.js` before changing a constant in `BODY`: the weekly loss must land on the chosen pace, sloppy logging too, and
the goal must not climb when nothing is logged.

- **Estimate.** `bodyFilter(b, today)`, a pure function of `S.body`: a Kalman filter over calendar days, `w` true weight (lb), `T` burn *before logged exercise*. A finished
  day moves `w` by `(eaten − exCals − T)/3500`; a weigh-in pulls both. The prior for `T` is Mifflin-St Jeor × activity (`bodyPrior`).
- **History is hindsight.** `trace` (the chart, the "est" beside a weigh-in) is rewritten by a backward pass with all that was learned since. Today's `w`, `T` and target come from the forward pass only.
- **Unlogged days.** Logged means at least `BODY.LOGGED × T`. Otherwise the day is taken to be like recent logged ones (`habit`), so food never logged ends up in `T`. With no
  recent log it is weight-neutral and teaches `T` nothing (`a=0`): without that the goal runs away upward. A run of them widens the variance quadratically (`gap`).
- **Skip tracking** (`toggleSkipDay`, a calendar of four weeks) is **not** an unlogged day: `s:1` in `body.days` is a wide unknown around weight-neutral (`SD_SKIP`; around
  what was logged if that is more than `T`), outside `habit`, teaches `T` nothing and is out of the week (`HIST[d].skip`). Today it is `S.skipDay` (`'track'`: only tracking before, and again once taken back): `trackingMode` is on, no steps held, in a join too.
- **Target.** `bodyEstimate()` = `T − rate·3500/7`, to the nearest 10, never under `body.floor`. `applyAutoGoal()` settles it **when a day starts**, at most `BODY.SLEW` cal a day
  from the last (`band`), and never moves it once something is eaten. A changed setting clears `goal/goalDate/band`, which makes a jump; Save or Enter with only a weigh-in typed does what Log does.
- **`body.days`** (`{r,e,g,x,s}` per date) is filled by `syncBodyDays()` in `finalizeHistory()`, on or off: `HIST` ends at 60 days and re-prices from the library, the model needs a year as eaten, counted back from the last weigh-in (`bodyFrom`).
  `syncBodyDays` keeps an `x` or `s` written after a day is frozen, or alone.
- **Ate extra to sleep** (`toggleSleepSnack`) writes `body.snack` cal as `x` on **yesterday's** record and nothing else: no food logged, today's window untouched. **It is written off
  as a loss** (his decision): nothing takes it back out of a later target. So it is counted as eaten and kept out of `habit`; unmarked, it would sink into `T` and be repaid. A skipped day is not taken back either.

## Days and the week

Dates are **local** calendar days (`localDateStr`). `S.dayDate` pins the `day_YYYY-MM-DD` key the state in memory belongs to, and `saveDayState()` writes to *that*, never to "today".
`rolloverIfNeeded()` compares it with `todayStr()` and swaps slates: in `render()`, on coming back, each minute, and before a press (a capture listener) or the exercise field counts: what adds goes on the new day, what takes off, skips or ends on the day still on the screen.
`finalizeHistory()` folds a day key into `HIST` and deletes it.
A slate is `servings`, `exCals`, `excluded`, `trackingMode`, `skipDay`, `relaxSteps`, `relaxScore` and the `temp` foods.

- A date can come by twice (ended early twice, a flight west): the second slate's food is added to that date's record. Two windows can put the same slate away at once, and that must
  not be added: `nth` in a slate says how many were before it, `times` in the record how many it holds. Whatever starts a slate sets `nth` from `slatesIn()`.
- **End the day** writes `lk('dayShift') = {from, to}`: `todayStr()` returns `to` while the real date is still `from`. It expires by itself; the next real day can be an earlier date, and the food goes along.
- `weekWindowDates()` = today plus the latest days tracked to `QUALIFY_PCT` (90%) of goals, up to 7, without untracked and skipped ones, never past the last "Start the week over".
  `HIST` keeps raw servings, so weekly budgets re-price, plus a frozen `completionPct` and `relaxScore`.

## Persistence

- **localStorage is the data** (`mpv7_` prefix via `lk()`): library, `day_…`, `hist`, `body`, `precomp`. IndexedDB (`mpv7-lib`) holds the file handle and that file's last text.
  `initPersistentStorage()` asks the browser to keep it (`_persisted`).
- **Two windows share it**, and `saveState()` writes everything a window holds. Each change of a key in `MARKED` leaves a new `mark`, and a window that meets a mark it does not know
  (`isBehind`) loads first: `rolloverIfNeeded()`. A new key that holds data belongs in `MARKED`; write through `LS.set`. What comes back late (a worker, the assistant, a file) must not
  `saveState()` before `isBehind()` or `rolloverIfNeeded()` was asked. Chrome tells of the other's save some 20 ms late, so what a window does unasked must not `saveState()` at all:
  the planner's steps go through `keepSteps()` into `lk('settled')`, for that very slate. Read a stored slate through `slateOf()`, or they are missing.
- **A save can fail** (all his Pages apps share 5 MB): `LS.set` returns false after dropping the cached plans, and `_unsaved` puts "Not saved" in the notices. Delete an old copy only after `LS.set` of the new said true.
- **A library with one bad entry is refused whole** (`isLibrary()`), before anything changes: once saved, such an entry leaves the app empty at every launch. A field the screens
  cannot do without belongs in that check. A linked file that fails it is left alone, with a banner.
- `body` and the past days (`HIST`, the "Start the week over" date) ride in the library file and the export. `applyLibrary` takes a file's `body` only without weigh-ins here, its past days only without
  foods or past days here, and a day the browser has itself stays. Today's plate is only in the PC's copy.
- **The linked `food-library.json`** is written after every `saveState()`, all through `writeLibraryFile()`. It reads the file first: a text other than the last one both held (`keptFile()`: `libFileBase` in IndexedDB,
  `_file` while a save fails) is another browser's, and `takeFile()` joins the two. A browser with nothing of its own takes the file whole. A failed write shows in Library (`_fileFailed`).
- **Don't nag about a lapsed file permission**, nor ask at launch. It parks the handle in `_lapsedHandle`, silent unless `haveLocalLibrary()` is false; the banner comes only when a write finds the
  permission gone, with "Not now" (`_reauthMuted`). `reauthLibFile(handle)` is the one way back.

### Shared with the PC

Every browser of his holds the same foods, goals, weigh-ins, past days and day, by itself; the sort, the bar's question and the AI key stay each one's own. The PC's copy is the shared one, localStorage what works offline.
`lk('pcCopy')`: `true` joined, `'off'` switched off in Library and backup, else it joins (`joinIn`), only at the Pages address, so a test on another one never does.
`shareDoc()` (`libraryData()` plus the day) goes to `tools/pc-copy/serve.py` through `tailscale serve` on https port 8445: 1 s after a change, on leaving or returning, at launch; in view it looks
every 15 s. Silent when the PC is away. That file is the backup too, older ones in `tools/pc-copy/data/days/` (gitignored).
  Import of one brings foods and goals back on every device; a weigh-in or a past day goes back in as `brought_back` in `check.py` does it.

- The server takes a save only on top of the newest `rev`; else the app gets the other copy and `joinDocs(base, mine, theirs)` joins them, `base` being the last common copy (`lk('sync')`).
  Field by field the later change; servings and exercise **add up**, so a wrong base counts food twice. Without one the larger number counts, past days too, and an empty day never wins.
  A plate under a later date goes back to the real one on each device by itself (a flight west, a day ended twice): `left` and `once` there count it once.
- So a save on its way is kept (`sent`), the server names the last it took of each device (`acks`), and one not answered goes again unchanged under the same `id`: a new one would count its food twice.
  No room for the base: IndexedDB holds it, its name stays in `lk('sync')`; `await findSync()`, then read it through `syncKept()`.
- Copies are compared as seen from the same day (`asOf`). What a device works out by itself (`SETTLED`, frozen calories, scores) is no change (`changedSince`), or an idle PC would end the phone's day; only the score of a day over in both is.
  A new field that is worked out and not entered belongs in that list. A setting of the target (`SETTINGS`) from the other copy: `unsettle()`, and it is worked out anew.
- `takeDoc()` saves the outcome as another window would, and `rolloverIfNeeded()` loads it. All of it or nothing: a key it writes goes in `before` too.
- **Joining: the phone goes first** (his ask: nothing on it may be lost). One in use (`HIST` over 2 days) puts its own before the copy, a new one adds to it. Any other browser waits for a copy with a `rev` (0: from before sharing,
  the phone's goes over it), then takes it whole; what it had goes to `data/aside/` first. Ticked by hand, it asks first. While shared, a linked file is only written.
- `pcSilent()`: two days without the PC (never reached: from the first try, `pcTried`), or Chrome in the way, is a dot on the menu button and words in the menu, where nothing moves the cards.
- **The server** answers only the Pages origin and, over Tailscale, only the user's own login: keep both checks. No request may wait for `tailscale status` (30 s on a full PC): `data/tailnet.json` keeps its answer (`Owner`).
  A damaged copy is answered with the newest older one that reads (`Store.newest`). New code comes with a restart. `setup.cmd` there he runs himself, once.
- **No new copy for days?** `data/asked.json` says when a phone or a PC last asked and what came of it (what is not Android counts as PC); no line of the phone's: it never got here.
  Chrome asks before the app may reach the PC, and once refused it fails like a PC that is off: `pcBlocked` and `setPcCopy()` look the permission up, and the line in Library and backup says so.

## AI assistant

**Two answer, Claude first** (his ask: it runs on his plan, the key costs by the question). While shared, `aiOnPc()` asks the PC's `/status`, and `/ask` (`ask_claude` in `serve.py`) gets the whole chat each time;
no PC or no time there: OpenAI goes on, and a grey line says so. Both answers have one form, `aiTake()` does what they ask. After Claude the OpenAI thread is dropped, and `aiWhole()` tells it the chat so far.
Claude there may search the web and nothing else (`items()` drops the answer of a newer program with more tools), and no `@` reaches it: keep both, or a web page or a chat could read this PC. Asked again only when a tool went wrong.
Tumble Trainer's Coach asks `/ask` and `/status` too (`coachPcFetch` in `I:/Workout App/app.js`): change neither's form for this app alone.

OpenAI Responses API, key and model in localStorage; `prevId` chains turns. Tools: `web_search` and those in `AI_DOES` (`strict:false`, or OpenAI may demand every field). No schema holds Claude's answers: a number goes through `aiNum()`. The prompt holds the enabled goals, the library less the archived, and what was eaten.

- **Photos** (`aiPhoto`) are drawn anew at 1,600 px as JPEG, without the place in the file, kept only in the open chat.
  The file field needs `capture`: Android 14 has no camera without.
- `AI.owed`: tool results the server has not had yet (a connection cut halfway). It refuses every message until they come.
- A message that never got there comes back (`AI.unsent`); every ask ends in words, a tool's result or a ⚠ line. New chat ends one under way (`AI.ask`). A tool's line has the numbers, so no words after it is no fault.
- Another key or model in Setup ends the thread (`aiForget`). An answer on its way still does what it asks, but hands on no thread (`AI.thread`).
- `aiFoods()` gives every food a name of its own ("Chili (temp 2)") for the prompt, the tools and `aiFindFood`. Only the whole name changes a food, as it was last told (`AI.told`); a part goes back as missed, with the names it is in.
  A temporary food saved for good moves from `S.temp` to `S.custom` under its id, whichever tool asks: a second one would leave what was eaten on the first.
- It does what he says he did (his ask: eaten, exercise, a weigh-in, archive, delete, move, a goal's number), and only when his own message says so. What he ate counts without the question a tap gets (`aiServe`); a new day since the message logs nothing (`aiLate`).
  A delete asks nothing, so its line has Undo: a function in the tool's result (`food` is one too), which JSON keeps from the assistant.
- **Add to today** under a food it added (his ask) is a tap on its card: it may wait, and a question over the chat goes back to it (`_toChat`, with what was typed). Of the taps that wait, only those foods' are taken while the chat is open.

## Testing

While you work, run what the change touches. At the end once `python tools/all-check.py`: all of these, two seeds each, three side by side, 4 minutes (`--only press,plan` for some).

| check | time | run it after a change to |
|---|---|---|
| `node tools/names-check.js` | 1 s | anything: it finds calls to functions that no longer exist, which kill only the screens that call them |
| `node tools/body-sim.js` | 7 s | the weight estimate: made-up dieters |
| `node tools/solver-check.js` | 9 s; 30 on a full PC | the worker, a goal type, a step rule, the rough estimate: 1,500 made-up days, half with odd numbers, against every possible plate |
| `python tools/press-check.py SEED` | 1 min | a screen, a form or saving: Save in every form untouched, swipes with real touch, the keyboard open, then random presses while the assistant answers late. `--wide` too (odd seed: the table) |
| `python tools/plan-check.py SEED` | 35 s | tapping, loosening, `settleSteps`, `goalInfo`, the food page, the week's lines, the worker: eats days by the cards, some with parked, self-made or half-filled goals, and holds the page to its word |
| `python tools/days-check.py SEED` | 40 s | the day boundary, `HIST`, the week, `syncBodyDays`, `applyAutoGoal`, the backup: lives through months, without the planner |
| `python tools/ai-check.py SEED` | 20 s | the assistant, against a stand-in as strict as OpenAI's server; an odd seed has Claude on the PC too |
| `python tools/open-check.py` | 40 s | `docs/sw.js`: opens the app without network, on a slow or broken one, and over updates. The other checks shut the service worker out |
| `python tools/file-check.py` | 15 s | Export, Import, the linked file: the real download and file chooser, a second window or browser saving meanwhile |
| `python tools/pc-copy/check.py SEED` | 40 s | the server, `libraryData`, `applyLibrary`, the day's fields, the day boundary, sharing: three devices at random, a date that comes twice, a full browser, no planner |
| `python tools/pc-copy/both-check.py SEED` | 45 s | waiting taps, `settleSteps`, what a day holds: two devices on one day, with the planner |

`solver-check` and `body-sim` cut functions out of the HTML by name: a renamed one stops them with "not found". A new button or dialog is in `press-check` by itself, a new check goes in `jobs()`.

For anything else: Playwright for Python. Serve `docs/` from a thread (a worker needs a real server and real time), open it with `service_workers='block'`, and wait in `page.evaluate` for
`!_computing && !_incComputing && !_restrictWorker` (top-level `let`s are visible there). `wait_for_function` uses `eval`, which the page refuses: poll in `page.evaluate`.
Closing Chrome can take 15 s: print and `os._exit(0)`. A lost click or double press shows only with the real mouse or touch (`real_touch` in `press-check`).
