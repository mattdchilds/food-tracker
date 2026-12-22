# GO.md: the /go journal

Written by `/go` sessions (`.claude/skills/go/SKILL.md`). Matthew's own queue is the phone inbox (`python I:/todo-inbox/todo.py`).

## For Matthew

What waits on your eyes or a decision. Delete an entry once answered.

- **Start the automatic calorie goal (1 minute, on the phone).** Open the app, scroll the top
  button row to **⚖ Weight**, enter height, age, sex and today's weigh-in, press Save. The
  target appears at once and the Calories bar gets a small "auto" tag. To judge: is the first
  target one you can live on? It starts from "mostly sitting" and 1.25 lb a week, and will not
  go below the "Lowest target allowed" field (1500 as shipped), so the opening number may well
  be that floor. The pace and the floor are both in the same dialog. Age and sex are asked
  because the formula needs them and I did not have them.
- **🌙 Ate extra to sleep: is 300 the right size?** The button (next to exercise Presets)
  counts 300 cal on yesterday for the weight estimate and changes nothing else; you do not log
  the snack as food. Change the number in ⚖ Weight ("Sleep-snack size") if your usual snack
  is bigger or smaller. Ten seconds.
- **Proposal: keep the weigh-ins on the PC over Tailscale.** Today they live in the phone's
  browser storage and nowhere else (phones cannot link the library file; the only copy out is
  📚 Library → Export). A small endpoint beside the to-do inbox could take a copy every time
  the app saves and hand it back after a reinstall. It needs a new `tailscale serve` port and
  a service that starts with the PC, so I did not set it up unasked. To judge: do you want
  it? If yes, add a to-do saying so.

- **Does a long press still skip a food on your phone? (10 seconds.)** Hold a food card for a
  second. It should turn to the skipped look (↺) and stay that way. If it flickers and comes
  straight back, add a to-do saying so: the app listens for the long press twice (its own
  timer and the browser's long-press event), and on Android the two could cancel out. A test
  browser on the PC never sends the second one, so I could not tell.

## Menu

Candidate free-time work, one line each.

- A food's name is put on its card and eaten chip unescaped (`makeCard`, `renderEaten`; `goalLabel` does the same with goal names): a name holding HTML runs as code, reproduced with `aiExecTool('add_food', …)`. The assistant names foods from web pages and the API key sits in localStorage, so this is worth `esc()` soon.
- 📚 Import JSON (and opening a library file) with the automatic calorie goal on leaves the file's calorie target in force until the next launch or day; reproduced, 1600 became 1900. `applyAutoGoal()` after `applyLibrary()` would do.
- Launch starts the bars' sweep twice: INIT calls `startIncFeasCompute()` directly and again after `initLibFile()`, which cancels the first run. Harmless, a little wasted work; the second is only needed when the file changed something.
- `node tools/body-sim.js` takes over a minute; its rows are independent runs and could go to worker threads. The rows share nothing but the `hist` totals.
- The weight chart is only checked by screenshot at 500px; look at it on a real phone-width viewport once there are a few weigh-ins (headless Chrome will not go under 500px wide).
- A chart or line in ⚖ Weight for calories logged per day against the target, from `body.days`: the data is already kept.
- The estimator ignores today's food until the day finalizes; a weigh-in taken the morning after a big untracked day reads as scale noise. Fine so far, worth a second look once real data exists.

## Done and dead ends

Newest first: date, item, what came of it.

- **2026-12-21 — free time, the empty plate (two bugs, one cause; both fixed).** With nothing
  eaten the app answered from the precompute alone, which knows nothing of skipped foods and
  never gives a step back. (1) Foods skipped before the first bite left cards showing as
  addable that no finished day could hold; tapping one relaxed a goal without the dialog.
  (2) A first food added by relaxing and then backed out left its steps on the 🔓 score (8
  stayed 8) until something else was eaten: the empty-plate half of to-do 5108. The exact
  check now runs whenever `dayStarted()`: food eaten, a food skipped, or a step held. Proof,
  headless Chrome, HEAD against the edit: 16 skip sets on an empty plate with his library,
  10 with wrong cards on HEAD (up to 18 cards), 0 now; the 8 goes back to 0; 176 states over
  8 random runs (half on his library, half on the built-in foods) of taps, skips, removals, exercise and resets, 3 wrong on HEAD, 0 now, 171
  identical in plate, score, verdicts, bars and +N. The other two: a bar HEAD ran out of time
  on, and the plate that followed a tap on a wrong card. The first food after a skip can still
  be tapped at once, as before; on the PC the new check takes up to about 1.9 s behind it.
  Not measured on a phone.

- **2026-12-21 — free time, workers that never ended (found beside the Menu's throwing
  precompute; both fixed).** (1) Only the push worker was ever terminated after answering, and
  Chrome does not collect a finished worker: on the shipped build, headless Chrome held 62 of
  63 after 20 add/remove pairs (after 15, a forced GC freed none), the page grew from 67 to 587 MB,
  about 9 MB a worker and two or three workers a tap; a day that needed relaxing left 92.
  `spawnWorker` now stops each one when it has answered: 0 left, 127 MB and level after the
  same 20 pairs. (2) A precompute that throws did restart itself forever: 41 workers and 81
  full renders in 3 seconds, banner stuck on "Computing". It now stops after one failure per
  state, and any change tries again. Only an injected throw does this; no real input that
  throws is known. Proof beyond those counts: 14 states (taps, exercise, goal edit, four taps
  faster than the workers answer, a day pushed over its window and back) give the same plans,
  bars, +N badges and relax steps on HEAD and the edit; `node tools/body-sim.js` still OK.
  Not measured on a phone.

- **2026-12-21 — free time, stale plans (the Menu's `storePrecomp` item, and a wider one beside
  it).** Both reproduced on the shipped build in headless Chrome. (1) A goal changed while the
  plans were computing got the old goals' plans filed as its own, and saved, so a reload kept
  them: 36 plans shown where the truth was 9, and 8 foods with the wrong verdict. The hash is
  now taken at the start and a run that ends on a changed state is run again. (2) With food on
  the plate, an exercise preset, a goal edit, a food edit or an AI-added food left the exact
  check and the bars' sweep stale for good (every card striped until the next food tapped), and
  Reset day left the bars striped; those callers never restarted them. `renderBanner` now does,
  as it already did for the precompute. Proof: 13 cases on the edit (the race, exercise box and
  preset, goal toggle and edit, food edit, AI add, reset, a triple toggle, a change made in
  tracking mode, a library load mid-run, End day, health bars) each settle, start no further
  workers, and equal a fresh solve; the first eight were also run on HEAD, where six fail.
  `node tools/body-sim.js` still OK.

- **2026-12-21 — to-do 4d7a, pace is a number you type.** The Pace dropdown in ⚖ Weight is a
  decimal field, 0 (hold) to 2 lb a week; the dropdown stopped at 1.5. A blank or out-of-range
  value stops the save instead of falling back to 1.25. Proof, headless Chrome on HEAD and the
  edit: 0, 0.85, 1, 1.1, 1.137 and 2 each save, reopen as typed and move the calorie goal to
  burn minus pace x 500; blank, 2.5 and -1 are refused with the old pace kept; a saved 1.25
  reads back as 1.25 with the same 1,600 target as HEAD. `node tools/body-sim.js` still OK.

- **2026-12-19 — the sleep snack is written off (Matthew, in chat).** Asked whether the target
  should still come down after a marked night, he said no: the snack is a loss and nothing
  adjusts. `sleepSnackInfo`, `SNACK_DAYS`, `SNACK_CAP` and the dialog's set-aside line are
  deleted; the target is burn minus the pace's deficit. Proof: `node tools/body-sim.js`, 300
  cal on 2 nights in 7, marked, now loses 1.08 lb a week (1.25 less the 0.17 eaten) with the
  burn estimate 2 cal off, and the run fails if either drifts; in headless Chrome a tap left
  the estimate's target at 1,790 and 28 marked nights in a row left it at burn minus deficit.
  This supersedes the set-aside described in the two entries below.

- **2026-12-19 — to-do a6e7, the weight history is revised by what is learned later.** Read
  as: the chart's estimated-weight line never moved once drawn. `bodyFilter` now ends with a
  backward (RTS) smoothing pass over `trace`; today's `w`, `T` and the target are the forward
  result, unchanged. Proof: on three random all-logged histories (30, 90, 200 days) the new
  trace equals a brute-force least-squares solve over every day at once to 1e-9 lb, where the
  old trace was 0.6 to 5.7 lb from it; `node tools/body-sim.js` gained a history line (mean
  error against the true weight 0.79 lb as estimated on the day, 0.40 looking back, and it
  fails on the old build), every other row identical; in headless Chrome a 4.6 lb surprise
  weigh-in gave a 1.5 lb one-day step on the old build and 0.16 on the new with the same
  186.4 lb / 2,289 cal / 1,790 target. Matthew confirmed the same day that this was the
  meaning. The Menu item about a big untracked day reading as scale noise is a forward-pass
  matter and still stands.

- **2026-12-19 — to-do ba96, 🌙 Ate extra to sleep goes on yesterday.** The button no longer
  widens today's calorie window; it writes the snack (`body.snack`, 300) as `x` on yesterday's
  line of the weight model's calorie log and a second tap takes it back. `S.insomnia`, `calHi`
  and the solver's `hi` are deleted. The set-aside (`sleepSnackInfo`) stays, reading `x`: he
  did not ask for it to go and without it a marked night slows the loss. Proof: 21 checks in
  headless Chrome on the built page (tap raises the estimated weight by exactly 300/3500 lb,
  moves the burn estimate under 1 cal, leaves today's goal, stats row and solver hash
  identical; undo; an untracked yesterday; a later fold from HIST keeps `x`; a day key saved
  by the old build with its +300 room loads with the plain window; the real solver still finds
  plans), and `node tools/body-sim.js` with two new rows: 300 cal on 2 nights in 7, marked,
  loses 1.21 lb a week against 1.25 with the burn estimate 2 cal off; the same nights never
  marked lose 1.23 but the burn reads 80 low (the snack is absorbed as a slow metabolism).
  The existing rows did not move. Leads to: the For Matthew note on the set-aside.

- **2026-12-14 — to-dos 5108 and b417, the 🔓 score and the dead-end message.** 5108: the
  score is now the rungs held right now (`totalSteps(S.relaxSteps)`), not a high-water mark, so
  trying a food and backing out leaves it at 0; `S.relaxScore` is gone, the day key still saves
  the held total for `HIST`. b417: `searchJointRelax` left calories out, so a plate already over
  the window had no fix and showed "Even relaxing every goal can't finish today"; calories now
  join the search (tried first for removal) and the ladder runs on to 233. Proof, headless
  Chrome against HEAD and the edit: two burritos (2100 cal against 1900±50) gave the old
  message on HEAD, and on the edit auto-relaxed calories +3 and health +1 (the burrito's .55
  health is under the .6 floor, so that rung is real); relaxing protein 3 on one oatmeal and
  letting autoUnrelax hand it back left the chip at 3 on HEAD, 0 on the edit. Leads to: the
  dead-end message can still appear in principle (a probe the worker cannot finish), never
  seen.

- **2026-12-14 — to-do 282e, automatic calorie goal.** Shipped: ⚖ Weight (weigh-in log,
  estimated weight, chart, settings) and 🌙 Ate extra to sleep. The estimate is a two-state
  Kalman filter (weight, maintenance burn) over weigh-ins and each finished day's logged
  calories; the target is burn minus the pace's deficit minus a set-aside for sleep-snack
  nights, settled each morning and moved at most 20 cal a day. Proof: `node tools/body-sim.js`
  (simulated dieters lose 1.17 to 1.32 lb a week against a 1.25 pace across true burns 300
  either side of the formula, 1.25 with 10% never logged and weekends unlogged; the goal does
  not move when nothing is logged), and 41 checks in headless Chrome against the built page
  (goal maths, day rollover into the calorie log, library-file rules, and the real solver
  admitting exactly the foods that fit under the extra room, with no relaxation charged).
  Dead ends on the way, so nobody repeats them: assuming an unlogged day was eaten at
  maintenance made lost weight look like a fast metabolism and the goal climbed until the loss
  stopped (fixed: with no recent log the day teaches the burn nothing); treating unlogged days
  as independent noise left the weight estimate 2 lb behind the scale after a gap (fixed: a
  run's variance grows with its square); an unsmoothed target jumped up to 250 cal on one
  weigh-in (fixed: the 20-a-day limit). Leads to: the three For Matthew entries above.
