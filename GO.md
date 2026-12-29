# GO.md: the /go journal

Written by `/go` sessions (`.claude/skills/go/SKILL.md`). Matthew's own queue is the phone inbox (`python I:/todo-inbox/todo.py`).
Every go reads most of this. Past ten entries, fold the oldest into **In short** (what still binds, or saves a next go time) and take them out: git keeps the story.

## For Matthew

What waits on your eyes or a decision. Delete an entry once answered.

- **Two foods you use have no fiber, saturated fat or sodium yet, so the day counts them as 0.** The Casa Mamita burrito and the Apple, in the copy of Dec 28 (they show dashes); three foods to buy have the same gap. Tell the assistant "fill in what is missing" and look over its numbers, one minute. Only you can, it runs on your key.

## Projects

None now.

## Menu

Candidate free-time work, one line each.

- **Sorted by least sodium, foods without a sodium number come first.** Read in the code, 2026-12-28: a missing number sorts as 0 and so looks like the best. At the end of the list instead: he would see it, a proposal.
- **A photo already on the phone cannot be sent to the assistant.** By design, 2026-12-28: the camera button opens the camera only, so a screenshot of a menu stays out (the PC takes any picture). A long press, or Android's own choice between both: he would see it, a proposal.
- **A new goal makes every food stop fitting at first.** Seen 2026-12-28 with 3,400 mg of potassium at least: all foods count as 0 of it, so every card is dim with +17, and nothing says why (the cards show dashes). A line that the foods have no numbers for it yet, and that the assistant can fill them in: he would see it, a proposal.
- **White words on the blue buttons are a little faint.** Measured 2026-12-28: a contrast of 3.2, and 4.5 is what small text wants (Save, Log, Send). A darker blue behind them: he would see it, a proposal.
- **The list of orders above the foods is small for a finger.** Measured 2026-12-28: 32 pixels high, and just under it a miss adds a food. Taller, it moves the first cards down: a proposal.
- **The assistant's answers can show raw signs and long web addresses.** Read in the code, 2026-12-28: they are put up as plain text, so a word in bold comes with its stars, a source with its whole address. Not seen, no real answer was tried. He would see it: a proposal.
- **A sodium limit of 0 is loosened one milligram at a time.** Seen 2026-12-28: a card then says +748, and calories, protein and fiber give way instead (a step is a tenth of the goal, and of 0 that is 1). Nobody eats no sodium, so rare; a step fit for the unit would do it. He would see it, a proposal.
- **After more than a year without a weigh-in, the next one starts the weight estimate over.** By the rule, 2026-12-28: the year counts back from the last weigh-in, so a new one after such a gap stands alone and the burn is the formula's again. Cannot happen before 2028.
- **A last tap may reach the PC only later, once the data grows.** Measured 2026-12-27: with a made-up year of weigh-ins and days a save is 55 KB. Above 60 (`syncPc`, `keepalive`) the browser may drop one still on its way when the app closes, and it goes at the next opening.
  Nothing is lost. Sending only what changed, or the past days in fewer letters, would keep it small; the server has to follow. Not before he is near it (31 KB on 2026-12-25, before the past days were in it).
- **Saving a food that was deleted elsewhere meanwhile says nothing.** Read in the code, 2026-12-27: what was typed is lost without a word (`patchFood` finds no food). A word, or the food back: he would see it, a proposal.
- **The foods that still fit are scattered down the page.** Seen 2026-12-25 with three foods eaten: 6 of 33 fit, over three and a half screens. A sort "Fits first" would gather them, but must not move cards under his finger after each tap: a proposal.
- Proposal: Edit opened from Library and backup goes back to that list on Save, not to the food page, for going through many foods.
- Proposal: a Keep button in ✎ Edit of a temporary food, to make it permanent. Today it has to be typed in again.
- Proposal: a launch without the permission for the linked library file (PC) says so only in Library and backup, also when foods change after it. A banner at the first
  changed food or goal would tell him; it would also be one more nag, and nothing is lost meanwhile (the browser's copy wins).
- Seen in the bug check of 2026-12-23: archiving a food eaten today takes it off today's plate, calories and all, without a word (Delete does too, but asks first). He would notice a change: a proposal.
- **"Only track today" does not say that it adds the food.** Seen 2026-12-27 with first-time users: for a soup already eaten, one could not tell what it does, the other took it and stopped the planning for the day with it. Other words: he would see it, a proposal.
- **A day far over its calories says "all goals met ✓".** Seen 2026-12-27: 2,303 of 1,750, with 14 steps loosened. True by the loosened goals, odd to read: a proposal.
- **The note "Only tracking" pushes the cards down under the finger.** Seen 2026-12-27: a first-time user's next tap added a wrong food. A place for it that moves nothing: a proposal.
- **"New foods start at" in a goal also changes old foods without a number.** Read in the code, 2026-12-28: `getMetric` falls back to it for every food that has none of its own. Other words, or old foods left alone: he would see it, a proposal.
- A chart or line in ⚖ Weight for calories logged per day against the target, from `body.days`: the data is already kept.
- The estimator ignores today's food until the day finalizes; a weigh-in taken the morning after a big untracked day reads as scale noise. Looked at with his real days on 2026-12-28: nothing odd, but four weigh-ins are too few to judge it by.
- Seen 2026-12-24: when two sets of goals cost equally few steps, the app takes the first it finds. Which goals he would rather loosen (sodium or protein, say) is his to say: a proposal.

- Proposal: Save in Weight says nothing when it is done: the dialog stays open and, with nothing changed, looks exactly the same (2026-12-24, `press-check` seed 31). Close it like the other dialogs, or a mark on the button.

## Done and dead ends

Newest first: date, item, what came of it. Older than these: **In short**, below.

- **2026-12-28, Check, bugs: v110's changes, then the screens, dialogs, assistant and Weight read through.** **Three small faults, mended, `CACHE_VERSION` v111:**
  (1) New since v110's dashes: a food without a health number, its slider put at exactly 0.50 by hand: the dialog said 0.50, Save kept the dash.
  (2) A message to the assistant that failed was gone when the next one had been begun in the field meanwhile. Now it comes back in front of it.
  (3) "New foods start at" in a goal took a number below 0, and then Add a food refused every food (`press-check` 601 found it).
  Proof: (1) and (2) played in a hidden browser, wrong before, right after; cases in `pc-copy/check.py` and `ai-check` (it types ahead now). (3) by `press-check` 601 once more.
  **`pc-copy/check.py` could fail by itself:** pages of its earlier cases stayed open, and one could put its old plate into the store that `together` had just emptied. Made to happen once; it closes them first now.
  All clean: `check.py` 431 and 432, `ai-check` 71 and 72, `press-check` 601 and 602 `--wide`, `plan-check` 631, `days-check` 421, `both-check` 311, `file-check`, `open-check`, `names-check`, `body-sim`, `solver-check`. Codex: nothing found.
  Not covered: his phone, the real assistant. The sharing itself was not read again.

- **2026-12-28, his to-do 0d04: the four small surprises, approved.** All live, `CACHE_VERSION` v110: dashes for numbers a food does not have; the assistant names the foods it changed and opens with one short hint; Back closes the open dialog; Import asks before it replaces foods, Reset the day names what goes.
  Proof: a hidden browser with his foods, phone and PC size: six dialogs closed by Chrome's close request (Escape, the app's own key shut out), twice each, the dialog that asks to loosen too; both Reset questions; one, six and no foods named by the assistant's tool; looked at.
  **`file-check` had gone blind there:** Playwright says no to a question by itself, so its "eaten in another window, then Import" imported nothing. It says yes now, and has four cases of its own (not asked in an empty browser, no, yes, goals alone).
  `press-check` 592 `--wide` found 357.50000000000006 cut off in the exercise field: it had typed that itself, a tenth more than 325. Short numbers now, clean.
  The rest once, clean: `press-check` 591, `plan-check` 621, `days-check` 411, `ai-check` 61, `both-check` 301, `check.py` 421, `open-check`, `names-check`, `body-sim`, `solver-check`.
  Codex: two finds, both true, both mended: Import went over goals of one's own unasked when there were no foods yet (a case in `file-check` now), and Edit still showed a goal's "New foods start at" as if it were the food's number.
  After that once more, clean: `press-check` 593 and 594 `--wide`, `check.py` 422, `ai-check` 62, `file-check`, `names-check`.
  Not covered: the Back button of a real phone. From the design go before: two windows saving within some 20 ms lose one of the two saves, as Chrome tells one late of the other's; no hand is that quick, and `ai-check` waits 100 ms there.

- **2026-12-28, free time, design: larger letters on the phone** (never looked at before). 15 screens and dialogs with his foods, all text at 130 and 150% on his size (412 wide), 130% at 360 wide, 115% at 343 wide. **Nothing to mend:** no button is out of reach, nothing slides sideways, no number is cut off on the main page.
  What gives: at 150% (or 130% on a narrow screen) "Add to today" is 5 pixels wider than its button, the calories in the Skip tracking calendar touch each other, short goal names on the cards end in dots, the date in Weight loses its last digits.
  How: `-webkit-text-size-adjust` in the page's own styles set from 100% to 130%. That is the worst case: by what is known of Chrome, Android enlarges only longer running text here. Its own setting (`accessibilityFontScaleFactor`) has no effect in a browser on the PC, tried four ways.
  Nothing in the app changed, so no checks were run. Not covered: his phone, and what it really does with that setting.

- **2026-12-28, free time, check: his real past days, the first time they could be looked at** (off the Menu). All 57 days in the PC's copy, read only. **None was counted twice:** a day added to itself would hold only even numbers of servings, and each day with food has at least one food at 1 or 3.
  Then the app opened on that copy in a hidden browser: the week takes the right days (Dec 27, empty, is left out), weight, burn and target agree with each other, the calendar shows what the log holds.
  The steps kept since Dec 23 fit what was eaten. Before that they cannot be held to today's goals, which were others then.
  Not a fault: 24 days up to Dec 11 have more calories in the weight log than in the day. Two foods are seen to have had more calories in an older file, two more fit the difference to the calorie; the log keeps a day as it was counted then, the day goes by today's numbers.
  All 24 lie before the first weigh-in, so the estimate does not read them. A weigh-in entered for an earlier date would make it read them, at the old numbers.
  Nothing in the app changed, so no checks were run. Not covered: his phone's screen.

- **2026-12-28, free time, bugs: Weight and Edit goal undid what was changed elsewhere; photos; a PC never reached.** Begun by go 016bd1, which was cut off; finished by the next.
  (1) Save in Weight, Edit goal, Variety and Edit activities wrote the whole form as it had opened, over what the other device or window had changed meanwhile. Now it writes only the fields that were changed (`changes(form)`); in a goal its kind, number and what it goes by count as one.
  A food's open page takes over the numbers the assistant gives it meanwhile; before, only once opened again.
  (2) Four leads from the gos' reviewers, all true, all mended: a photo still opening at New chat came into the new chat; words that came back after a failed message and were cleared came back again; a see-through picture went out black;
  a device that has never reached the PC had no dot, however long. After two days it has one now, and the menu says "Nothing shared yet".
  Proof: the forms on v108 (wrong) and v109 (right) in a hidden browser, the photos the same way. `pc-copy/check.py` has nine new cases, `ai-check` three. `CACHE_VERSION` v109.
  All once, clean: `check.py` 411, `ai-check` 51 and 52, `press-check` 571 and 572 `--wide`, `plan-check` 601, `days-check` 401, `both-check` 291, `file-check`, `open-check`, `names-check`, `body-sim`, `solver-check`. Codex: nothing found.
  **His phone shares:** `asked.json` has its save of 12-28, 11:07, 57 past days in it, and the PC was answered after that. The entry about Chrome's question is off his list.
  Not covered: his phone, the real assistant. An activity deleted here and changed there stays, as everywhere in the sharing.

- **2026-12-28, Check, bugs: what changes under an open dialog.** Read: goals, groups, activities, Edit, Compare, Library, Weight, the assistant's tools. **Two faults, mended:**
  (1) **Save in Edit food put back every number it had opened with.** What the assistant filled in meanwhile (chat closed, Edit opened, then its answer), or the other device changed, was undone. Now Save writes only the fields that were changed.
  (2) A food's page stayed open when that food was archived on the other device or in another window. "Add to today" there added it unseen: 0 on the screen, 450 in the day's record. The page closes now.
  Proof: both played in a hidden browser with two windows, v107 wrong, v108 right. `pc-copy/check.py` has them as cases between two devices: 401 clean. `CACHE_VERSION` v108.
  The rest once, clean: `press-check` 561 and 562 `--wide`, `plan-check` 591, `days-check` 391, `ai-check` 49, `both-check` 281, `file-check`, `open-check`, `names-check`, `body-sim`, `solver-check`.
  Not covered: his phone, the real assistant. Edit goal and Weight still save their whole form (Menu).

- **2026-12-28, free time, bug: the assistant was told that a missing number is a 0.** A food entered before fiber and sodium were goals went into its list as "sodium 0", like water, and health nobody gave as 0.50. Asked to fill in what is missing, it could not see what.
  Two ways made such a gap a real 0 for good: Save in Edit, whatever was changed there, and a number the assistant left out when it added a food.
  Now a gap is a "?" in its list and stays a gap until somebody fills it; 0 typed or emptied by hand is a 0. A new food typed in still stores 0 for a field left empty. Sums and cards are the same as before.
  Proof: played on v106 (wrong) and v107 (right) in a hidden browser: the list, five edits, a food added by hand and by the assistant. `ai-check` holds the list to its own books now: 47 finds it on v106, 47 and 48 clean. `CACHE_VERSION` v107.
  The rest once, clean: `press-check` 551 and 552 `--wide`, `plan-check` 581, `days-check` 381, `open-check`, `file-check`, `pc-copy/check.py` 381, `both-check` 271, `names-check`, `body-sim`, `solver-check`.
  Not covered: the real assistant, and gaps that were stored as 0 before today: nothing tells those from a real 0.

- **2026-12-28, Check, bugs: the new sharing between phone and PC.** Read whole, then joins played that no check had: two PC windows at once, eight dialogs open, a tap still waiting, PC and phone a day apart, a day ended early. The new photos of the assistant were only read, nothing found.
  **Two faults, mended, both when a day had been ended early:** (1) The phone ended its day, then a PC joined: the empty day of the PC went over what the phone had eaten, and it was gone on both. (2) A PC that had ended its own day joined: that ended the phone's day too.
  Now an empty day never wins over one with food, and a PC that takes the shared copy lets go of its own early end. A new phone with food of its own on that day adds it (the larger number of each food).
  Proof: `pc-copy/check.py` has both as new cases: wrong on v105, clean on v106 (371). `CACHE_VERSION` v106.
  The rest once, clean: `both-check` 261, `press-check` 541 and 542 `--wide`, `plan-check` 571, `days-check` 371, `ai-check` 45, `file-check`, `open-check`, `names-check`, `body-sim`, `solver-check`.
  Not covered: his phone, which still has not asked the PC for anything (`asked.json`).

- **2026-12-28, his to-do f3c4: phone and PC share by themselves.** The sharing was there, but each browser had to be ticked by hand, and the PC's never was. Now each joins at its first opening. The PC's copy is the shared one, the browser's own what works offline.
  The phone's foods and days go first; the PC's browser waits for them, then takes them whole, and what it had is put aside on the PC (`data/aside/`). His old library file holds 12 foods, all of them in the phone's copy of Dec 25.
  Two days without the PC, or Chrome in the way: an orange dot on the menu button, the reason in the menu. `CACHE_VERSION` v105, and the server is new too.
  Proof: `pc-copy/check.py` has it as new cases (old copy there or none, a PC browser with foods, an empty one, a new phone, a phone in use that comes late, switched off, three days of silence): 361 clean.
  The rest once, clean: `both-check` 251, `press-check` 531 and 532 `--wide`, `plan-check` 561, `days-check` 361, `ai-check` 43, `file-check`, `open-check`, `names-check`, `body-sim`, `solver-check`. Dot and menu looked at in three sizes.
  Not covered: his phone, and Chrome's question. `asked.json` had no line of the phone's yet: look there next.

- **2026-12-28, his to-do ba63: photograph food for the assistant.** A camera button left of the message field; on the phone it opens the camera, on the PC it asks for a picture. The photos stand above the field, each with a ✕,
  go with the next message (words are not needed) and come back with one that never got there. `CACHE_VERSION` v104.
  The assistant is told to read a label's own numbers, to take a plate as one food and say what it took it for and how much, and not to add again what the library has.
  Read up: OpenAI lists pictures, web search and tools for the model the app names; that all three go in one request it does not say in so many words. A photo goes as 1,600 px on the long side.
  Proof: a hidden browser at phone, small phone and PC size: a 12-megapixel photo stored sideways arrives upright, 1,200 x 1,600, without the phone's details; a broken file says so. `ai-check` adds photos to its asks now: 41 and 42 clean.
  The rest once: `press-check` 522 `--wide`, `plan-check` 551, `days-check` 351, `open-check`, `file-check`, `pc-copy/check.py` 351, `both-check` 241, `names-check`, `body-sim`, `solver-check`, all clean.
  `press-check` 521 said "Take a photo" does nothing: it cannot see a file chooser. Excused like Send, and clean then.
  Not covered: his phone's camera, and the real assistant, so how good its guesses from a photo are. Android can close the app while the camera is open when memory is short; the chat is then gone.

## In short

What the entries before those say that still counts. The whole story: `git show 073bc19:GO.md`. The quick second press and the day counted twice (v85): `git show ed0d279:GO.md`; old once more after an update (v86): `git show b390124:GO.md`; no copy from the phone since Dec 25, neither the PC's fault nor the app's (v87): `git show 779b5e5:GO.md`; the year of the weight estimate (v88): `git show ef845e8:GO.md`; Weight and the styles tidied (v89): `git show 4132b02:GO.md`; the food form that refused what the assistant had given (v90): `git show b02a892:GO.md`; an import that wiped what another window had saved (v91): `git show 49d77ce:GO.md`; the screens never looked at and the press under the ⋯ (v92): `git show 7b6580f:GO.md`; two browsers on one library file (v93): `git show d9013f2:GO.md`; Compare while only tracking, a food put away on one device and eaten on the other (v94): `git show 867c235:GO.md`; the planner with more foods (v95): `git show 732db96:GO.md`; days with cost and variety on, played with made-up families and prices only (v96): `git show 451a887:GO.md`; the app blank on a weak signal, and `open-check` (v97): `git show 8bef574:GO.md`; the assistant stuck on a stalled connection (v98): `git show b1cb444:GO.md`; a goal by weight or calories set to 0 (v99): `git show 1a9903f:GO.md`; goals typed into the dialog, small ones loosened by a tenth (v100): `git show f822c86:GO.md`; dialogs slowed by switching the page behind them off (v101): `git show 07d26cc:GO.md`; the assistant changing Iced coffee when told Coffee (v102; and run `open-check` by itself, it timed out beside two others): `git show 50254c7:GO.md`; long names, small and wide screens, the exercise field that cut its number (v103): `git show 63e65ab:GO.md`. How things work is in `CLAUDE.md`.

**What Matthew settled**
- The look: one page (4f30); cards and table on the PC "as different screens" (c1a4); the shorter menu, exercise first, last tapped first, "Add to today" (15a5, c36d).
- A few steps loosened is a normal day; goals follow weight and calories even if that is stricter (e0eb). Backing a food out gives the score back (5108).
- The sleep snack is 200, counts on yesterday and is a loss, never taken back (ba96). A day can be skipped, afterwards too (8ce8, 483e). Pace is a number he types, 0 to 2 lb a week (4d7a). The first automatic target looked good to him (ad09).
- Temporary foods go in one tap (5ca8); To buy stands beside Archive (e88a); health of .20 and under is red (9acd). To-dos are on the Go page, not in this app (3d67).

**Last checks of each kind:** bugs, security 12-28; speed 12-27, 12-28 (the planner with more foods; taps, dialogs, opening); stranger 12-27; design 12-25 (daily screens), 12-28 (the rest; long names, small and wide screens, larger letters; the Menu's ideas put to him); simplify 12-24 (planner), 12-25 (dialogs, assistant, saving), 12-28 (Weight, the styles): all of the app once.

**Never looked at, or not tried**
- His phone: nothing here was seen or measured on it. Nor the real assistant (always a stand-in) and what a web page it reads could talk it into (at worst wrong numbers on his foods).
- His other apps on the same web address can read what this one keeps in the browser, the AI key too.
- Strangers: Goals, groups, the assistant, the library.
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
