# GO.md: the /go journal

Written by `/go` sessions (`.claude/skills/go/SKILL.md`). Matthew's own queue is the phone inbox (`python I:/todo-inbox/todo.py`).
Every go reads most of this. Past ten entries, fold the oldest into **In short** (what still binds, or saves a next go time) and take them out: git keeps the story.

## For Matthew

What waits on your eyes or a decision. Delete an entry once answered.

Nothing now.

## Projects

None now.

## Menu

Candidate free-time work, one line each.

- [low] **A photo already on the phone cannot be sent to the assistant.** By design, 2026-12-28: the camera button opens the camera only, so a screenshot of a menu stays out (the PC takes any picture). A long press, or Android's own choice between both: he would see it, a proposal.
- [low] **White words on the blue buttons are a little faint.** Measured 2026-12-28: a contrast of 3.2, and 4.5 is what small text wants (Save, Log, Send). A darker blue behind them: he would see it, a proposal.
- [low] **The list of orders above the foods is small for a finger.** Measured 2026-12-28: 32 pixels high, and just under it a miss adds a food. Taller, it moves the first cards down: a proposal.
- [low] **Two open windows saving almost at once can lose a food.** Cause found 2027-01-02: the window he is not using saves by itself once its planner has the fewest steps (`settleSteps`), and Chrome tells it of the other's save some 20 ms late, so `isBehind()` says no and its old copy goes over the new food. Caught in `ai-check` 7002 (1 run in 7): 2 ms after the first window's save. Most likely `ai-check` 124 too. To mend: that save must not write what it did not work out itself, or only the window in use does it.
- [low] **OpenAI's answers can show raw signs and long web addresses.** Read in the code, 2026-12-28: they are put up as plain text, so a word in bold comes with its stars, a source with its whole address. Claude is told to write neither; only for when the PC is away. He would see it: a proposal.
- [low] **A sodium limit of 0 is loosened one milligram at a time.** Seen 2026-12-28: a card then says +748, and calories, protein and fiber give way instead (a step is a tenth of the goal, and of 0 that is 1). Nobody eats no sodium, so rare; a step fit for the unit would do it. He would see it, a proposal.
- [low] **After more than a year without a weigh-in, the next one starts the weight estimate over.** By the rule, 2026-12-28: the year counts back from the last weigh-in, so a new one after such a gap stands alone and the burn is the formula's again. Cannot happen before 2028.
- [low] **A last tap may reach the PC only later, once the data grows.** Measured 2026-12-27: with a made-up year of weigh-ins and days a save is 55 KB. Above 60 (`syncPc`, `keepalive`) the browser may drop one still on its way when the app closes, and it goes at the next opening.
  Nothing is lost. Sending only what changed, or the past days in fewer letters, would keep it small; the server has to follow. Not before he is near it (38 KB on 2026-12-30, 57 past days in it, and 60 is the most it keeps).
- [low] **Saving a food that was deleted elsewhere meanwhile says nothing.** Read in the code, 2026-12-27: what was typed is lost without a word (`patchFood` finds no food). A word, or the food back: he would see it, a proposal.
- [low] **The foods that still fit are scattered down the page.** Seen 2026-12-25 with three foods eaten: 6 of 33 fit, over three and a half screens. A sort "Fits first" would gather them, but must not move cards under his finger after each tap: a proposal.
- [low] Proposal: Edit opened from Library and backup goes back to that list on Save, not to the food page, for going through many foods.
- [low] Proposal: a Keep button in ✎ Edit of a temporary food, to make it permanent. Today it has to be typed in again.
- [low] Proposal: a launch without the permission for the linked library file (PC) says so only in Library and backup, also when foods change after it. A banner at the first
  changed food or goal would tell him; it would also be one more nag, and nothing is lost meanwhile (the browser's copy wins).
- [low] **Archive in the library list drops today's servings without Undo.** Seen 2026-12-30: the food moves to Archived in the same list, Restore brings it back, what was eaten of it today not. Edit food has Undo (v121); there the bar would cover Close.
- [low] **"Only track today" does not say that it adds the food.** Seen 2026-12-27 with first-time users: for a soup already eaten, one could not tell what it does, the other took it and stopped the planning for the day with it. Other words: he would see it, a proposal.
- [low] **A day far over its calories says "all goals met ✓".** Seen 2026-12-27: 2,303 of 1,750, with 14 steps loosened. True by the loosened goals, odd to read: a proposal.
- [low] **The note "Only tracking" pushes the cards down under the finger.** Seen 2026-12-27: a first-time user's next tap added a wrong food. A place for it that moves nothing: a proposal.
- [low] **"New foods start at" in a goal also changes old foods without a number.** Read in the code, 2026-12-28: `getMetric` falls back to it for every food that has none of its own. Other words, or old foods left alone: he would see it, a proposal.
- [low] A chart or line in ⚖ Weight for calories logged per day against the target, from `body.days`: the data is already kept.
- [low] The estimator ignores today's food until the day finalizes; a weigh-in taken the morning after a big untracked day reads as scale noise. Looked at with his real days on 2026-12-28: nothing odd, but four weigh-ins are too few to judge it by.
- [low] Seen 2026-12-24: when two sets of goals cost equally few steps, the app takes the first it finds. Which goals he would rather loosen (sodium or protein, say) is his to say: a proposal.

- [low] Proposal: Save in Weight says nothing when it is done: the dialog stays open and, with nothing changed, looks exactly the same (2026-12-24, `press-check` seed 31). Close it like the other dialogs, or a mark on the button.

- [low] **A fresh browser after two months misses a day in Weight.** Read in the code and by Codex, 2027-01-02: `asOf` folds the day of the PC's copy and drops it as over 60 days old before `body.days` has it. In a browser that held that day itself it is right since v125.

## Done and dead ends

Newest first: date, item, what came of it. Older than these: **In short**, below.

- **2027-01-02, free time: the first minute after midnight, and two months away** (two from the Menu). `CACHE_VERSION` v125.
  The app looks at the clock each minute; until then a press went on the day before. Played on v124 with the real mouse at 0:00:10, worse than the Menu had it: a food tapped went to yesterday; 350 typed as exercise made yesterday's 200 a 3 and today 50;
  "End the day" put the day that had just begun away too. Now every press looks first: what adds counts today, what takes off goes off the plate he sees, "End the day" just shows the new day, and "Loosen and add" asks again for the new day.
  The same look ends a loss between two windows: a press within 100 ms of the other window's save put the old copy over it (steps and a weigh-in gone on v124).
  After 61 days away the last day's calories reach Weight before the past days drop it.
  Proof: eleven presses by hand on both builds; `days-check` presses before the app has looked, and stays away two months once: seven kinds of fault on v124, none now. `all-check` 7001: 16 of 17 clean.
  The other, `ai-check` 7002, comes and goes: 3 of 21 runs here, none of 12 on v124, but a log of every save caught it, and it is no press: the second window's own save, in code this did not touch (Menu).
  Codex: three finds. Two true, played before and after, mended: with another window already on the new day, an old "End the day", − or Reset still touched that new day; a food for today only, tapped after midnight, went nowhere (it comes along to today now).
  The third, a fresh browser after two months away, is on the Menu. After these mends `press` 7011 and 7012, `plan` 7011 and 7012, `days` 7011 to 7013, `names`: clean; the rest not run again.
  `days` 7012 had one fault, the check's own: past a year it expected days that Weight drops by its rule.
  Not covered: his phone.

- **2027-01-01, lead of the search for faults where two windows or devices change something.** `CACHE_VERSION` v124.
  Codex: two finds, both true, each played on v123 first, then mended.
  A tap that waits for the planner while another window ends the day: it went on the next day, and a food for today only was lost. It counts on its own day now, as it did for an app that was closed (`takeWaiting`).
  The lowest target raised on one device and a weigh-in on the other while apart: both kept the target worked out without the new setting (1,910 under a lowest of 2,200). It is worked out anew from both now, as Save in Weight does (`unsettle`).
  Left, read in the code: with a weigh-in on each while apart the shared target stands, and the other weigh-in moves it only the next morning.
  Proof: `ended_in_the_other_window` and `target_of_both` in `pc-copy/check.py`, wrong on v123, right now. `all-check` 124: 16 of 17 clean.
  The other, `ai-check` 124: two foods gone right after a second window saved. Not explained; not seen again in three runs of the same seed here, nor in three on v123. That seed shares with no PC and has no waiting tap, so the two mends do no work in it. On the Menu.
  Codex on this commit: one find, true, played before and after: the tap counted, but the day that was over was then judged without the steps it had loosened, and could drop out of the week. The steps go along with the waiting taps now.
  After that `all-check` 324 with `--only` check, both, days, ai, names: all clean; the rest not run again.
  Not covered: his phone.

- **2027-01-01, lead of the search for faults in what is saved: food lost or counted twice when phone and PC share.** `CACHE_VERSION` v123.
  Codex: four finds, all true, each played on v122 first, then mended; a fifth turned up beside them. Three need a browser with no room left, which his is far from.
  No room for the past days that come in: the phone's own day was gone once the app closed. `takeDoc` saves all or nothing now, and the common copy makes room for the next try.
  No room for the common copy: what was taken off came back after closing. It goes to IndexedDB now. The fifth, same state: what was held there was the live day itself, so a later tap looked like no change and never reached the PC; it is a copy now.
  A food deleted after its day was over, before both halves of that day met: its calories and the score left it out. Undo of a temporary food on both devices: it stood there twice and counted double.
  Proof: `no_room` and `gone_meanwhile` in `pc-copy/check.py`, 5 wrong on v122, none now. `all-check` 99864: 16 of 17 clean. The other, `ai-check` 99864, was a fault of v122 too, mended:
  a food the assistant adds just after midnight, under the name of one that went with the day, was not found by the next call of the same answer. After that line `ai-check` 99864 and 99865 and `names-check`: clean; the rest not run again.
  Codex on this commit: one find, true, played before and after: the same food deleted on both devices; the last common copy still has it. After that `check.py` 99866 and 99867, `names-check`: clean.
  Left: Undo on both while they are apart, within its 8 s, still adds up to two servings (two taps, as far as anybody can tell). Not covered: his phone.

- **2026-12-31, his to-do aba2: Weight says how much he lost since his peak** ("Show weight lost since peak"). `CACHE_VERSION` v122.
  One line under "Weight now, estimated": the pounds lost, the peak and its day (`bodyPeak`). By the estimate on both sides, so one odd reading is no peak; that is why it can differ from the highest weigh-in.
  A heavier day from before the app counts once it is logged there under its date; one over a year before the last weigh-in as the scale had it, with the year only. At the peak itself there is no line.
  In its place went "the last ... lb on ..." below it: the list of weigh-ins starts with that.
  Proof: his own weigh-ins on a copy, phone and PC size, each on one line; a single weigh-in, heaviest today, a peak in summer, one of 2023, one typed in with Log. `all-check` 78978: all 17 clean. Codex: nothing found.
  Not covered: his phone.

- **2026-12-30, his to-do 9579: a new goal waits for numbers, Archive has Undo, Export says where the copy is** ("All approved"). `CACHE_VERSION` v121.
  The patch of the stranger check, as in his pictures. New beside it: Undo of a food that was to buy puts it back there (one `unarchive` with the assistant's), the assistant is told which goal waits, and "Fill in" leaves words of his that never got sent.
  Proof: played at phone and PC size (goal added, waiting, half filled, planned; archive and Undo; the real download). `plan-check` has half-filled goals and Archive with Undo now.
  `all-check` 9201: 16 of 17 clean, `solver-check` stopped as it cuts functions out by name and lacked one; mended. After the last change `--only` the 14 it touches, 9211: clean; `body-sim`, `file-check`, `open-check` not run again.
  Codex: a food for today or to buy counted among the foods until midnight and not after, so a day over could be judged by a goal that had waited (100% became 50%): true, played before and after, mended: the library alone decides.
  And "✓ In Downloads" is also said when the browser is set to ask where to save and that is cancelled: true by the code, left, as those are the words he approved; a page is never told.
  Not covered: his phone, "Fill in" answered by the real assistant.

- **2026-12-30, his to-do c315: the assistant does what he tells it he did** ("Yes all"). `CACHE_VERSION` v120.
  Eaten (also of a food it adds with the same message), exercise, a weigh-in (an earlier date too), archive, delete, move to another group, the number of a goal. Each is a line in the chat; archive and delete have Undo there, which also brings back what was eaten.
  By choice: what he ate counts without asking whether it fits; whole servings (half of one becomes a food for today); today only for food and exercise; not on or off for a goal, nor the calories while Weight sets them: it says so.
  Tried for real with Claude (`ask_claude`, made-up foods, 6 chats, 19 messages): all done right, and nothing logged for "add a chili", yesterday's pizza or "what would two donuts do". 2 to 4 s each, 12 with a search.
  `ai-check` keeps books of all of it now; it caught a weigh-in on February 31, mended before it went out. `all-check` 9101: 13 of 17 clean, the other four faults of the checks, mended there and clean since (`ai-check` 9101, 9102, 9107; `press-check` 9101 with his foods, 9102 `--wide`):
  without his library `press-check` took Weight's first tick for a change, and with it a target settled this morning, which any Save in Weight works out anew, for another; v119 did both too.
  `ai-check` had one food amiss after an Undo with a second window saving, not seen again in 8 runs, 3 of them made to undo often: most likely its flat wait of 100 ms (a save took up to 72 here); it waits for the save now.
  Codex: three leads from the search for faults in time. A tap after midnight and 61 days away: true, on the Menu. The same exercise number on two devices while apart counts once: true, a choice of `joinDay`: the field holds a total, and the same total typed on both is taken for one entry (150 and 200 do add up).
  Codex on this commit: three finds, all true and mended. A delete renamed the foods of the same name behind it, so the next call of that answer took the wrong one (`AI.told` keeps the names as told);
  a weigh-in told before midnight and answered after it went on the new day; Undo of an archived food forgot it was to buy. After that, clean: the three played before and after, `ai-check` 9111 and 9112, `check.py` 9111, `names-check`; the rest not run again.
  Not covered: his phone, OpenAI for real (same tools, same words).

- **2026-12-30, Check, speed: v104 (12-28) beside v119, and a made-up year of data. Nothing slower, nothing to mend; the app is unchanged.**
  Processor time of the page alone (Chrome's own count, so a full PC does not blur it), his copy, phone and table, five rounds: launch 101 ms and 102, a tap with all that follows 58 to 82 and 59 to 79, each dialog and a look at the PC within 1 ms of before.
  365 days logged, 180 weigh-ins and 60 foods more: a tap takes 210 to 250 ms in all, but the part he waits for 14 to 19 (8 to 12 today). It is the foods, twice as many, not the days: more +N, each drawn as it comes in. Not worth more code.
  The assistant, asked for real through `ask_claude` with the foods the app came with: 3 s to add a chili, 6 for "what could I have for dinner", 11 with a web search. Starting the program is under 1 s of it, ending it 0.4: no wait to take out there.
  Not covered: his phone, Tailscale on the way, OpenAI; the planner by itself (measured with v95). No checks run, as `docs/` is the same.

- **2026-12-30, Check, bugs: the assistant asked everyday things for real** (Claude through the server's own `ask_claude`, made-up foods, 24 different chats). **One fault, mended, `CACHE_VERSION` v119.**
  "Save it to my library", of a food it had added for today: `add_food` made a second one. The list held both, and what was eaten stayed on the one gone tomorrow. Nor could it tell which foods are only for today ("I can't tell for sure").
  Now the prompt marks them, `update_foods` has `permanent`, and `add_food` with the name of a temporary food does the same: that very food moves to the library, eaten servings and all. Saved on one device and changed on the other: once, in the library (`joinDocs`).
  Right already: sums of the day, a dinner that fits, brands looked up, "fill in what is missing" (30 foods, no number touched), corrections, a name it does not know, "add another" adds no second one. What it cannot do it says: a question under For Matthew.
  Proof: the same six chats before and after, wrong and right; twins of one name and both joins by hand in a hidden browser; `ai-check` and `pc-copy/check.py` save temporary foods for good now. `all-check` 77038: 16 of 17 clean, `file-check` with one fault, the check's own.
  It damaged the linked file while a write of the app was still on its way, which a full PC makes long; a write slowed on purpose shows the very same. It waits now.
  Codex: one find, true: a number changed on the other device meanwhile was lost at that join; both stay now. After that mend, clean: `file-check`, `check.py`, `both-check`, `days-check`, `ai-check` 77046 and 77047, `names-check`; the rest not run again.
  Not covered: his phone, OpenAI for real (same tools, same words), photos.

- **2026-12-30, free time: the whole test is one command now, `python tools/all-check.py`.** Nothing in the app changed.
  Every go started a dozen commands by hand, two seeds each: ten minutes one after another, and easy to leave one out. Now all 17 runs, three side by side, `open-check` last and alone as it measures seconds: 4 minutes on the full PC, one line each, then what the ones with a fault said.
  Proof: seed 801, all 17 clean, on v118. With made-up checks: a fault, a crash, one that hangs for good (ended, its browser too), one that hangs once (clean the second time) and a wrong name each come out as what they are.
  A fault is never tried again by itself: one that comes and goes is one too. `--at-once` above 3 was not tried.
  Read on the way, looking for faults: loading and saving, past days, skipped days, taps that wait, the loosening, To buy, Undo. Nothing found.

- **2026-12-30, free time: are the numbers of his foods right? Yes, where a label could be found; one food does not agree with itself.** Never looked at before. Nothing in the app or his data changed.
  Ten of the foods he eats, brands and chains, are as on the label or a shop's page of it, to a gram or 10 calories, in what those pages show. Amy's chili mixes two servings: under For Matthew, with the donuts' fiber, where the pages differ.
  Sugar points of the pastries, treats and donuts, worked out from the sweeteners listed: fine by the rubric.
  From search results and shops' pages, not the packages. The table, with what was not found (Huel, Lil' Dippers, Domino's, Chipotle) and not looked up (Quest, what he cooks, archived foods): `I:/go/data/shown/meals-numbers-20261230/numbers.md`.
  A next look need not repeat the ten. No checks run, as `docs/` is the same.

## In short

What the entries before those say that still counts. The whole story: `git show 073bc19:GO.md`. The quick second press and the day counted twice (v85): `git show ed0d279:GO.md`; old once more after an update (v86): `git show b390124:GO.md`; no copy from the phone since Dec 25, neither the PC's fault nor the app's (v87): `git show 779b5e5:GO.md`; the year of the weight estimate (v88): `git show ef845e8:GO.md`; Weight and the styles tidied (v89): `git show 4132b02:GO.md`; the food form that refused what the assistant had given (v90): `git show b02a892:GO.md`; an import that wiped what another window had saved (v91): `git show 49d77ce:GO.md`; the screens never looked at and the press under the ⋯ (v92): `git show 7b6580f:GO.md`; two browsers on one library file (v93): `git show d9013f2:GO.md`; Compare while only tracking, a food put away on one device and eaten on the other (v94): `git show 867c235:GO.md`; the planner with more foods (v95): `git show 732db96:GO.md`; days with cost and variety on, played with made-up families and prices only (v96): `git show 451a887:GO.md`; the app blank on a weak signal, and `open-check` (v97): `git show 8bef574:GO.md`; the assistant stuck on a stalled connection (v98): `git show b1cb444:GO.md`; a goal by weight or calories set to 0 (v99): `git show 1a9903f:GO.md`; goals typed into the dialog, small ones loosened by a tenth (v100): `git show f822c86:GO.md`; dialogs slowed by switching the page behind them off (v101): `git show 07d26cc:GO.md`; the assistant changing Iced coffee when told Coffee (v102; and run `open-check` by itself, it timed out beside two others): `git show 50254c7:GO.md`; long names, small and wide screens, the exercise field that cut its number (v103): `git show 63e65ab:GO.md`; photos for the assistant, how they were tried, and that Android may close the app while the camera is open (v104): `git show a9e7876:GO.md`. Phone and PC sharing by themselves, `data/aside/`, the dot on the menu button (v105), and a day ended early that wiped or ended the other device's (v106): `git show a8c6537:GO.md`. Missing numbers told to the assistant as 0 (v107), and what changes under an open dialog (v108): `git show 1011a6d:GO.md`. Save in Weight and Edit goal that undid the other device's change, and four small leads (v109): `git show d5ff1cc:GO.md`. His real past days, read on 12-28, none counted twice; the log keeps a day's calories as counted then, so it may differ from today's numbers: `git show 6c5cd29:GO.md`. The four small surprises of 0d04, dashes to Import asking first (v110), and that two windows saving within some 20 ms lose one of the two saves: `git show dea8efd:GO.md`. Larger letters on the phone, up to 150%: nothing to mend, and how it was tried: `git show 2ba042c:GO.md`. A health score put at 0.50 by hand, a failed message with the next one begun, a goal's number for new foods below 0 (v111): `git show 7bcd17b:GO.md`. A food without a number sorted and coloured as if it had 0 (v112): `git show 4840a78:GO.md`. New Year and both clock changes, the app left open for days, odd numbers in the forms: no fault, and how each was tried: `git show dd7bf34:GO.md`. What the assistant sends held against OpenAI's guide, `strict: false` and the words of a search (v113): `git show 226f44e:GO.md`. The assistant through Claude on the PC, his ask, and how it was tried for real (v114): `git show ff36eab:GO.md`. Claude on the PC looked at for security: what it reaches, and an answer without a number that spoiled the shared copy (v115): `git show 250cb2a:GO.md`. A score that differed on phone and PC for a day that was over (v116): `git show 209984e:GO.md`. Save in Edit food that moved a food whose group was gone (v117), and goals, groups and the rest on three devices at once, no fault: `git show 1b84921:GO.md`. The sharing, the server and the assistant tidied (v118): `git show a626f95:GO.md`. Strangers in Goals, groups, the library and activities, and the patch that became v121: `git show 88fefec:GO.md`. Import of an older copy from the PC brings foods and goals back, not weigh-ins or past days, tried with his five copies: `git show ad5e707:GO.md`. How things work is in `CLAUDE.md`.

**What Matthew settled**
- The look: one page (4f30); cards and table on the PC "as different screens" (c1a4); the shorter menu, exercise first, last tapped first, "Add to today" (15a5, c36d).
- A few steps loosened is a normal day; goals follow weight and calories even if that is stricter (e0eb). Backing a food out gives the score back (5108).
- The sleep snack is 200, counts on yesterday and is a loss, never taken back (ba96). A day can be skipped, afterwards too (8ce8, 483e). Pace is a number he types, 0 to 2 lb a week (4d7a). The first automatic target looked good to him (ad09).
- The app does not learn what a kind of exercise burns: the scale cannot tell it, not in three years, and an error goes into the burn. "Nevermind then" (d47d): build no learner, do not ask again. The sums, and METs: `git show a327376:GO.md`.
- Temporary foods go in one tap (5ca8); To buy stands beside Archive (e88a); health of .20 and under is red (9acd). To-dos are on the Go page, not in this app (3d67).

**Last checks of each kind:** bugs 12-30, security 12-28, 12-29 (Claude on the PC); speed 12-27, 12-28 (the planner with more foods; taps, dialogs, opening), 12-30 (the same beside v104, a year of data, the assistant); stranger 12-27, 12-30 (Goals, groups, library); design 12-25 (daily screens), 12-28 (the rest; long names, small and wide screens, larger letters; the Menu's ideas put to him); simplify 12-24 (planner), 12-25 (dialogs, assistant, saving), 12-28 (Weight, the styles), 12-30 (sharing, the assistant again): all of the app once.

**Never looked at, or not tried**
- His phone: nothing here was seen or measured on it. Nor the real OpenAI (always a stand-in; Claude was tried for real) and what a web page it reads could talk it into (at worst wrong numbers on his foods).
- His other apps on the same web address can read what this one keeps in the browser, the AI key too.
- Strangers: the table on the PC; the assistant (a go asked it 24 things on 12-30, no stranger did).
- The linked file was tried with a stand-in for the file picker, never on his disk.

**Known limits, left as they are**
- The same food tapped on phone and PC while apart counts twice: nobody can tell it from two servings.
- A food deleted or archived on one device takes with it what the other ate of it today, as it does on one device.
- Who eats far over the burn on every skipped day, for weeks, still sees part of it in the burn (150 cal at 1,000 over; 250 unmarked). Skipped days and snacks make the loss slower by what they were.
- A calorie goal far beyond his foods takes the planner long: 6 s at 12,000, 24 s at 19,000, over 25 s at 99,999; 0.1 s up to 8,000 (v98, and 19,000 the same on v97). A slip of the finger, and typing the right number ends it.
- Exercise of 15,000, three times what the field allows, took the check 31 s once. Up to 9,000: 7 s or less on a busy PC.
- Phone and PC may show Eaten today in another order: sending the order would keep idle devices sending.

**Measured** on the PC, his foods ("slowed" is the page at a quarter of its speed)
- Slowed, after a tap: on the screen in some 75 ms, the cards drawn in 10, the page never held over 57. Weight with 182 weigh-ins opens in 77 ms, first cards at launch after 80. A look at the PC costs 10 ms.
- The planner with his 34 foods in use, 40 made-up days (v95): the check at most 0.03 s, the edges 0.11, the +N of all cards 0.05, the fewest steps 3 ms. The coloured edges are the longest wait once there are more foods.
- `body-sim`: a pace of 1.25 gives 1.17 to 1.32 lb a week with a true burn 300 either side of the formula. The copy for the PC was 31 KB on 12-25; 60 past days add 10 to 15.

**Dead ends**
- Opening faster by leaving out cards below the screen (`content-visibility`): no gain. Half of the first drawing is the PC looking up its fonts, the symbols' too; it takes nearly as long with no card at all.
- Counting plans, or the first 2,000 or 20,000 and then asking: no better than asking at once, and more code.
- Eaten today over several lines: each tap on a card moves the cards under his finger. So does anything new that opens above them.
- Asking GitHub past the browser's cache at every opening: each quick return would wait for the network.
- An unlogged day taken as eaten at the burn: lost weight then looks like a fast metabolism and the goal climbs. Unlogged days as separate noise: 2 lb behind the scale after a gap. No limit on the target: 250 cal in one jump after a weigh-in.

**What the strangers stumbled on that is no fault:** the coloured edge taken for a verdict on the food (his choice, said in Goals). Only Codex: pressed Log and then Save too in Weight. Only the Claudes: "Only track today" unclear (Menu), a wrong food by a slip or a page that moved.

**How faults were found, and missed**
- A function deleted by mistake left Goals, Library and the assistant dead on the live app: the tests had never opened them. Hence `names-check` and `press-check`.
- Most faults were in what two things do at once: a dialog open at midnight, a second window, a tap while the check runs, an answer that comes late. Look there first.
- Make a fault happen on the build before, then play the same on the new one. A report of a check is often the check's own mistake: play it on the build before too.
- Not faults, though a check reported them: a goal set to one number gets its unused default rate back at a reload; a food past its daily limit, taken off, can put the score up; the model changed halfway through an answer leaves an empty chat; a date that comes twice moves the target twice by its 20; two weigh-ins before breakfast may use both ends of the 20.
