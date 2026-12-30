# GO.md: the /go journal

Written by `/go` sessions (`.claude/skills/go/SKILL.md`). Matthew's own queue is the phone inbox (`python I:/todo-inbox/todo.py`).
Every go reads most of this. Past ten entries, fold the oldest into **In short** (what still binds, or saves a next go time) and take them out: git keeps the story.

## For Matthew

What waits on your eyes or a decision. Delete an entry once answered.

- **A new goal that waits until your foods have numbers for it?** From three small snags first-time users had, tried and ready, made-up foods in the pictures.
  1. Add a goal like potassium, and today the day loosens it to 0 at once (🔓 15) and says "done"; with one food filled in, most cards go dim. New: it waits until half of the foods have a number, and "Fill in 25 foods" opens the assistant with the question typed.
  2. Archive in Edit food says so and can be undone, as To buy does. 3. Export says "✓ In Downloads" on its button; today nothing on the screen tells.
  `I:/go/data/shown/meals-stranger-20261230/`. Yes, or which ones.

## Projects

None now.

## Menu

Candidate free-time work, one line each.

- [low] **A photo already on the phone cannot be sent to the assistant.** By design, 2026-12-28: the camera button opens the camera only, so a screenshot of a menu stays out (the PC takes any picture). A long press, or Android's own choice between both: he would see it, a proposal.
- [low] **White words on the blue buttons are a little faint.** Measured 2026-12-28: a contrast of 3.2, and 4.5 is what small text wants (Save, Log, Send). A darker blue behind them: he would see it, a proposal.
- [low] **The list of orders above the foods is small for a finger.** Measured 2026-12-28: 32 pixels high, and just under it a miss adds a food. Taller, it moves the first cards down: a proposal.
- [low] **A food tapped just after midnight can count for yesterday.** Found by Codex, played 2026-12-30 while only tracking: until the app looks at the clock (each minute) a tap goes to the day before. `rolloverIfNeeded()` before a press does anything, and before the exercise field.
- [low] **After 61 days away, the last day logged is lost to Weight.** Found by Codex, played 2026-12-30: `finalizeHistory` drops days over 60 old before `syncBodyDays` has copied their calories. At 60 days all is there.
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
- [medium] Seen in the bug check of 2026-12-23: archiving a food eaten today takes it off today's plate, calories and all, without a word (Delete does too, but asks first). He would notice a change: a proposal.
- [low] **"Only track today" does not say that it adds the food.** Seen 2026-12-27 with first-time users: for a soup already eaten, one could not tell what it does, the other took it and stopped the planning for the day with it. Other words: he would see it, a proposal.
- [low] **A day far over its calories says "all goals met ✓".** Seen 2026-12-27: 2,303 of 1,750, with 14 steps loosened. True by the loosened goals, odd to read: a proposal.
- [low] **The note "Only tracking" pushes the cards down under the finger.** Seen 2026-12-27: a first-time user's next tap added a wrong food. A place for it that moves nothing: a proposal.
- [low] **"New foods start at" in a goal also changes old foods without a number.** Read in the code, 2026-12-28: `getMetric` falls back to it for every food that has none of its own. Other words, or old foods left alone: he would see it, a proposal.
- [low] A chart or line in ⚖ Weight for calories logged per day against the target, from `body.days`: the data is already kept.
- [low] The estimator ignores today's food until the day finalizes; a weigh-in taken the morning after a big untracked day reads as scale noise. Looked at with his real days on 2026-12-28: nothing odd, but four weigh-ins are too few to judge it by.
- [low] Seen 2026-12-24: when two sets of goals cost equally few steps, the app takes the first it finds. Which goals he would rather loosen (sodium or protein, say) is his to say: a proposal.

- [low] Proposal: Save in Weight says nothing when it is done: the dialog stays open and, with nothing changed, looks exactly the same (2026-12-24, `press-check` seed 31). Close it like the other dialogs, or a mark on the button.

## Done and dead ends

Newest first: date, item, what came of it. Older than these: **In short**, below.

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

- **2026-12-30, Check, bugs: can the older copies on the PC bring back what was lost? Yes for foods and goals; nothing in the app changed.** Assumed until now, never tried.
  Each of his five kept copies (Dec 23 to 29) brought in with Import on one of two made-up devices, his data in Temp only: foods, goals, groups and activities as they were then on both, today, past days and weigh-ins untouched, and there and back again the same to the letter.
  So for "my foods are wrong since yesterday": Library and backup, Import, a file from `tools/pc-copy/data/days/`, on the PC. A new food eaten today goes off the plate with it.
  Import never brings back a lost weigh-in or a past day while the browser has some of its own (by design). A go can: change the newest copy and hand it to the server as one more device would. Both devices took it, calories of that day worked out anew.
  A past day missing on one device comes back from the other by itself. Both ways are in `pc-copy/check.py` now (`brought_back`).
  Proof: 551 and 552 of the whole check, `names-check`: clean. The other checks not run, as `docs/` is the same. Not covered: his phone, the file chooser on it.

- **2026-12-30, Check, stranger: Goals, food groups, the library, activities** (first time there; made-up foods, 412 x 840). **Nothing in the app changed; three mends wait under For Matthew.**
  One Claude and Codex, the same seven errands: a potassium goal and a bagel's number, three meals, sodium off, a group for drinks, Fronen away and back, pickleball, a copy of all foods. Both did the first six; neither could tell whether Export had worked.
  Both met the new goal loosened from 3,000 to 0, then 200. Only the Claude: Archive says nothing, a group's Edit does not say how foods get in, the new goal is out of view after Add (in the patch), a tap on the 🔓 does nothing.
  Fine for both: "Add a goal", the switches, the groups' arrows, Pick activity. A food moved out of Meals no longer counts as a meal: by design, both saw it on the card.
  The patch (`change.patch` in that folder): `goalsPlanned()` leaves out a floor that over half of the foods have no number for. His own seven goals have no gaps and are planned as before.
  Proof, on the copy: played in a hidden browser beside today's build (15 steps against 0; planned again once the foods had numbers; Undo gave the eaten food back), `plan-check` 741 and `press-check` 721 clean, `names-check`. Once he says yes: the rest of the checks, a case in `plan-check`.
  Not covered: his phone, the assistant (no stranger tried it).

- **2026-12-30, Check, simplify: the sharing with the PC, the server and the assistant** (newer than the last tidying of their kind). **20 lines fewer, nothing for him to see, `CACHE_VERSION` v118.**
  One way to the PC now (`pcFetch`: copy, status, question), one place that reads what the assistant says of a food (`aiFields`), one that lists the days kept in the browser (`slateDates`); second checks of a library that `isLibrary` had already let through are out.
  One difference, by design: an assistant that sets "most servings" to 0 hears that nothing was changed; before, it was told the food was updated.
  Read whole, left as they are: `joinDocs` and what hangs on it, `serve.py` (two short helpers would save some five lines, for a restart).
  Proof: the changed spots played in a hidden browser (a food added and changed with odd numbers, a slate under tomorrow's date, two old ones put away).
  All once, clean: `press-check` 711 and 712 `--wide`, `plan-check` 731 and 732, `days-check` 511 and 512, `ai-check` 151 to 153, `check.py` 541 and 542, `both-check` 381 and 382, `file-check`, `open-check`, `names-check`, `body-sim`, `solver-check`. Codex: nothing found.
  Not covered: his phone, the real PC server from the new build.

- **2026-12-30, Check, bugs: Save in every form with nothing changed. Edit food changed something all the same: mended, `CACHE_VERSION` v117.** From the oddity of the go before.
  (1) A food whose group is gone (deleted on the other device while a food went into it, or Snacks deleted with archived foods in it) stands under Other, but its Edit showed the first group, Meals, and any Save made it a meal, for a goal that counts meals too.
  Edit says Other now, and leaves it so until another group is picked. (2) Edit goal had the same with a goal whose group is gone: a new number quietly moved it to Meals. It says "a deleted group" now, as Goals does, where the bare id stood.
  (3) Any Save in Edit food also wrote a group and a most-servings the food had never been given, which could go over what the other device had just set. Only what was changed is written now.
  Proof: all his foods, goals, groups, Weight, Variety and activities opened and saved untouched, with and without the Snacks group: v116 changed foods in both, v117 nothing. `press-check` begins with that now; looked at on the phone's size.
  All once, clean: `press-check` 702 and 703 `--wide`, `plan-check` 721 and 722, `days-check` 501 and 502, `ai-check` 141 and 142, `check.py` 531 and 532, `both-check` 371 and 372, `file-check`, `open-check`, `names-check`, `body-sim`, `solver-check`. Codex: nothing found.
  Left: calories with a decimal (357.5) cannot be saved in Edit food; only a file edited by hand can hold them. Not covered: his phone.

- **2026-12-29, Check, bugs: do goals, groups and the rest survive three devices at once? No fault found, nothing in the app changed.**
  The random sharing run knew only taps, one number of a food, exercise, weigh-ins, new foods and To buy. New in `pc-copy/check.py` (`own_things`): three devices, out of reach or unheard now and then, over ended days, each with goals, groups,
  activities, foods, changed built-in foods, settings of Weight, skipped days and temporary foods of its own, made, changed and deleted. All of it must be there at the end as last left, on all three.
  Proof: seeds 1 to 10 and 521 to 523 of that part alone, 511 and 512 of the whole check, `names-check`: clean. The other checks not run, as `docs/` is the same.
  Read through as well: the dialogs of Goals, groups, Library, activities, Compare and food, the assistant and its server. One oddity, left: a food whose group was deleted on another device stands under Other, and any Save in its Edit puts it in the first group.
  Not covered: two devices changing the same goal or group (one of the two wins, by design), and his phone.

## In short

What the entries before those say that still counts. The whole story: `git show 073bc19:GO.md`. The quick second press and the day counted twice (v85): `git show ed0d279:GO.md`; old once more after an update (v86): `git show b390124:GO.md`; no copy from the phone since Dec 25, neither the PC's fault nor the app's (v87): `git show 779b5e5:GO.md`; the year of the weight estimate (v88): `git show ef845e8:GO.md`; Weight and the styles tidied (v89): `git show 4132b02:GO.md`; the food form that refused what the assistant had given (v90): `git show b02a892:GO.md`; an import that wiped what another window had saved (v91): `git show 49d77ce:GO.md`; the screens never looked at and the press under the ⋯ (v92): `git show 7b6580f:GO.md`; two browsers on one library file (v93): `git show d9013f2:GO.md`; Compare while only tracking, a food put away on one device and eaten on the other (v94): `git show 867c235:GO.md`; the planner with more foods (v95): `git show 732db96:GO.md`; days with cost and variety on, played with made-up families and prices only (v96): `git show 451a887:GO.md`; the app blank on a weak signal, and `open-check` (v97): `git show 8bef574:GO.md`; the assistant stuck on a stalled connection (v98): `git show b1cb444:GO.md`; a goal by weight or calories set to 0 (v99): `git show 1a9903f:GO.md`; goals typed into the dialog, small ones loosened by a tenth (v100): `git show f822c86:GO.md`; dialogs slowed by switching the page behind them off (v101): `git show 07d26cc:GO.md`; the assistant changing Iced coffee when told Coffee (v102; and run `open-check` by itself, it timed out beside two others): `git show 50254c7:GO.md`; long names, small and wide screens, the exercise field that cut its number (v103): `git show 63e65ab:GO.md`; photos for the assistant, how they were tried, and that Android may close the app while the camera is open (v104): `git show a9e7876:GO.md`. Phone and PC sharing by themselves, `data/aside/`, the dot on the menu button (v105), and a day ended early that wiped or ended the other device's (v106): `git show a8c6537:GO.md`. Missing numbers told to the assistant as 0 (v107), and what changes under an open dialog (v108): `git show 1011a6d:GO.md`. Save in Weight and Edit goal that undid the other device's change, and four small leads (v109): `git show d5ff1cc:GO.md`. His real past days, read on 12-28, none counted twice; the log keeps a day's calories as counted then, so it may differ from today's numbers: `git show 6c5cd29:GO.md`. The four small surprises of 0d04, dashes to Import asking first (v110), and that two windows saving within some 20 ms lose one of the two saves: `git show dea8efd:GO.md`. Larger letters on the phone, up to 150%: nothing to mend, and how it was tried: `git show 2ba042c:GO.md`. A health score put at 0.50 by hand, a failed message with the next one begun, a goal's number for new foods below 0 (v111): `git show 7bcd17b:GO.md`. A food without a number sorted and coloured as if it had 0 (v112): `git show 4840a78:GO.md`. New Year and both clock changes, the app left open for days, odd numbers in the forms: no fault, and how each was tried: `git show dd7bf34:GO.md`. What the assistant sends held against OpenAI's guide, `strict: false` and the words of a search (v113): `git show 226f44e:GO.md`. The assistant through Claude on the PC, his ask, and how it was tried for real (v114): `git show ff36eab:GO.md`. Claude on the PC looked at for security: what it reaches, and an answer without a number that spoiled the shared copy (v115): `git show 250cb2a:GO.md`. A score that differed on phone and PC for a day that was over (v116): `git show 209984e:GO.md`. How things work is in `CLAUDE.md`.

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
