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

- **A photo already on the phone cannot be sent to the assistant.** By design, 2026-12-28: the camera button opens the camera only, so a screenshot of a menu stays out (the PC takes any picture). A long press, or Android's own choice between both: he would see it, a proposal.
- **A new goal makes every food stop fitting at first.** Seen 2026-12-28 with 3,400 mg of potassium at least: all foods count as 0 of it, so every card is dim with +17, and nothing says why (the cards show dashes). A line that the foods have no numbers for it yet, and that the assistant can fill them in: he would see it, a proposal.
- **White words on the blue buttons are a little faint.** Measured 2026-12-28: a contrast of 3.2, and 4.5 is what small text wants (Save, Log, Send). A darker blue behind them: he would see it, a proposal.
- **The list of orders above the foods is small for a finger.** Measured 2026-12-28: 32 pixels high, and just under it a miss adds a food. Taller, it moves the first cards down: a proposal.
- **OpenAI's answers can show raw signs and long web addresses.** Read in the code, 2026-12-28: they are put up as plain text, so a word in bold comes with its stars, a source with its whole address. Claude is told to write neither; only for when the PC is away. He would see it: a proposal.
- **A sodium limit of 0 is loosened one milligram at a time.** Seen 2026-12-28: a card then says +748, and calories, protein and fiber give way instead (a step is a tenth of the goal, and of 0 that is 1). Nobody eats no sodium, so rare; a step fit for the unit would do it. He would see it, a proposal.
- **After more than a year without a weigh-in, the next one starts the weight estimate over.** By the rule, 2026-12-28: the year counts back from the last weigh-in, so a new one after such a gap stands alone and the burn is the formula's again. Cannot happen before 2028.
- **A last tap may reach the PC only later, once the data grows.** Measured 2026-12-27: with a made-up year of weigh-ins and days a save is 55 KB. Above 60 (`syncPc`, `keepalive`) the browser may drop one still on its way when the app closes, and it goes at the next opening.
  Nothing is lost. Sending only what changed, or the past days in fewer letters, would keep it small; the server has to follow. Not before he is near it (38 KB on 2026-12-29, 57 past days in it).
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

- **2026-12-30, Check, bugs: Save in every form with nothing changed. Edit food changed something all the same: mended, `CACHE_VERSION` v117.** From the oddity of the go before.
  (1) A food whose group is gone (deleted on the other device while a food went into it, or Snacks deleted with archived foods in it) stands under Other, but its Edit showed the first group, Meals, and any Save made it a meal, for a goal that counts meals too.
  Edit says Other now, and leaves it so until another group is picked. (2) Edit goal had the same with a goal whose group is gone: a new number quietly moved it to Meals. It says "a deleted group" now, as Goals does, where the bare id stood.
  (3) Any Save in Edit food also wrote a group and a most-servings the food had never been given, which could go over what the other device had just set. Only what was changed is written now.
  Proof: 47 of his foods, all goals, groups, Weight, Variety and activities opened and saved untouched, with and without the Snacks group: v116 changed foods in both, v117 nothing. `press-check` begins with that now; looked at on the phone's size.
  All once, clean: `press-check` 702 and 703 `--wide`, `plan-check` 721 and 722, `days-check` 501 and 502, `ai-check` 141 and 142, `check.py` 531 and 532, `both-check` 371 and 372, `file-check`, `open-check`, `names-check`, `body-sim`, `solver-check`.
  Left: calories with a decimal (357.5) cannot be saved in Edit food; only a file edited by hand can hold them. Not covered: his phone.

- **2026-12-29, Check, bugs: do goals, groups and the rest survive three devices at once? No fault found, nothing in the app changed.**
  The random sharing run knew only taps, one number of a food, exercise, weigh-ins, new foods and To buy. New in `pc-copy/check.py` (`own_things`): three devices, out of reach or unheard now and then, over ended days, each with goals, groups,
  activities, foods, changed built-in foods, settings of Weight, skipped days and temporary foods of its own, made, changed and deleted. All of it must be there at the end as last left, on all three.
  Proof: seeds 1 to 10 and 521 to 523 of that part alone, 511 and 512 of the whole check, `names-check`: clean. The other checks not run, as `docs/` is the same.
  Read through as well: the dialogs of Goals, groups, Library, activities, Compare and food, the assistant and its server. One oddity, left: a food whose group was deleted on another device stands under Other, and any Save in its Edit puts it in the first group.
  Not covered: two devices changing the same goal or group (one of the two wins, by design), and his phone.

- **2026-12-29, free time, bug: phone and PC kept a different 🔓 number for a day that is over** (off the Menu). **Mended, `CACHE_VERSION` v116.**
  One ended the day before the other had sent what it loosened last. The other kept its own score at the join, and a score was no change to send: so it stayed on that one alone, until something else changed.
  Now the score of a day that was over in the common copy already counts as a change (it can end nobody's day), and score, steps and percentage of a past day come from one device, the one whose plate it is (`joinPast`).
  Days that already differ come right at the next look at the PC, by the same rule. Read in the code, not played with his copies.
  Proof: `both-check` 361 showed it before (2 here, 0 there) and is clean after, though its days differ from run to run; `pc-copy/check.py` has the very case now, and its devices loosen at random too: 501 and 502, clean.
  All once, clean: `press-check` 691 and 692 `--wide`, `plan-check` 711, `days-check` 491, `ai-check` 131, `both-check` 362 and 363, `file-check`, `open-check`, `names-check`, `body-sim`, `solver-check`. Codex: nothing found.
  Not covered: his phone.

- **2026-12-29, Check, security: the assistant through Claude on the PC** (newer than the last security check). **One fault, mended, v115; one wall now watched.**
  What it reaches, asked for real with the server's own start line: the web search and nothing else; no connector, file, skill or memory. It does see his email address and the name of its empty folder: so may a search of its own.
  (1) Nothing holds Claude's answers to the tools' schemas. "200 kcal" or a blank was saved as 0 calories, and an endless number (`1e999`) as none at all: `isLibrary` then refuses the whole library, so no other device takes the shared copy.
  Such a food is now left as it is, and the assistant is told which number and asked again. Made up by hand in a hidden browser, wrong before, right after; `ai-check` sends such answers now. A real one of that kind was never seen.
  (2) The program updates itself. Should a newer one come with more tools, `items()` in `serve.py` lets no answer count, and the grey line says so. `pc-copy/check.py` holds it; a real question passes.
  Fine as they are: who `/ask` answers, a million servings, objects for words, names with HTML in them. Codex: one find, true, mended (the blank).
  Clean: `ai-check` 121 to 124, `check.py` 491, `press-check` 681 and 682 `--wide`, `plan-check` 701, `days-check` 481, `file-check`, `open-check`, `names-check`, `body-sim`, `solver-check`. `both-check` 361 found an older fault, on v114 as well: on the Menu.
  Not covered: his phone, OpenAI for real.

- **2026-12-29, his to-do d47d: could the app learn what each kind of exercise burns? Not from the scale. Told so, he wrote "Nevermind then": dropped, do not ask again.** Nothing in the app changed, so no checks were run.
  Worked out with the app's own weight model, each of the four burns added as an unknown, 120 calories unsure at the start, 3 sessions a week: after a year 117, after three 113. Weighed daily on a steadier scale with a better food log, three years: 90.
  So **do not build a learner, nor keep the kind of exercise per day for one**. A made-up man through the real `bodyFilter`, twice the true burn entered for each session: he still loses 0.77 lb a week from week 5 and 0.80 from week 13, of 0.80 asked: the error goes into the burn.
  What can be known: MET × kg an hour, less resting burn × 1.25 / 24, which the burn holds already. 2024 Compendium, METs: gym 3.5 to 5, gymnastics 3.8, hitting balls 5, tennis 6.8, doubles 4.5 to 6, singles 8.
  **Lead from Tumble Trainer, true:** its Coach uses `/ask` and `/status` of the server here. Read in its code; a line in `CLAUDE.md` now.

- **2026-12-29, his words to this go: "It would be nice if on tailscale it could be replaced with the same ai as this: Cheaper with subscriptions".** Live, `CACHE_VERSION` v114, the PC's server restarted.
  The assistant is Claude on the PC (`/ask` in `serve.py`, as Lights' `wish.py` does it) whenever the PC answers; OpenAI goes on when it does not, with one grey line. Without a key the chat opens too.
  Proof: real Claude through the app in a hidden browser: a food in 4 s, a correction, a label's photo read to the digit, `@C:/...` not opened; over the real Tailscale address a web search in 13 s.
  `ai-check` with an odd seed has a PC that is away, busy or cut off; `pc-copy/check.py` asks `/ask`. Codex: two finds, both true, both mended: a PC that stalled never handed over to OpenAI; photos sent before the switch stayed behind.
  Before it, all of it clean: `ai-check` 111 and 112, `press-check` 661, `plan-check` 691, `days-check` 471, `both-check` 351, `check.py` 481, `file-check`, `names-check`, `body-sim`, `solver-check`; after the two mends `ai-check` 113 to 115, `press-check` 671, `check.py` 483.
  `press-check` 662 `--wide` stopped once at "never settles": 99,999 typed as exercise, the known limit below; clean the second time. `open-check` ran before this change only.
  Tumble Trainer has a to-do for the same, his ask. Not covered: his phone.

- **2026-12-29, Check, bugs: what the assistant sends, held against OpenAI's guide of today** (never done). **Two things out of date, mended, v113:**
  (1) A tool that does not say `strict: false` may be taken as wanting every field. "Change its calories" could so write over a food's other numbers with guesses. Read in the guide, not seen: no key here.
  (2) The words of a search come as a list now, and each page opened came as a search: the chat said "Searched the web" twice and not for what. Played, wrong before, right after.
  Fine as they are: the models named in Setup, the threads, photos. `ai-check` holds both. All checks once, clean (`press-check` 651 and 652 `--wide`, `plan-check` 681, `days-check` 461, `both-check` 341, `check.py` 471, `open-check`, the rest).

- **2026-12-29, Check, bugs: four things never tried. No fault found, nothing in the app changed.**
  (1) New Year and both clock changes: `days-check` started on Dec 20, 2026 and on Feb 27, 2027, 325 made-up days, every day, week and target as in its books.
  (2) The app left open: 450 looks at the PC, 180 taps on and off, 450 dialogs, in the wide window with his foods. Memory after a clean-up stays at 1.5 to 2.0 MB, elements, listeners and workers do not grow.
  (3) What the forms allow and `solver-check` never made up: calories like 357, three decimals, a missing number with "New foods start at", a limit of 0, more eaten than a lowered limit, six servings, an average up to 10. 3,000 days, the planner right in all.
  Half the days of `solver-check` are of that kind now; it takes a tenth longer. (4) The words and bars of such goals: read only, `plan-check` holds them already.
  How to do (1) again: the `start` line in `days-check`. Run: `solver-check` 1 to 1500, clean; the other checks not, as `docs/` is the same. Not covered: his phone.

- **2026-12-28, free time, bug: a food without a number was sorted as if it had 0** (off the Menu). Played with the PC's copy of his foods: under least sodium the Casa Mamita burrito stood first, its sodium a dash. **Four faults of one kind, mended, `CACHE_VERSION` v112:**
  (1) Such a food now stands last in its group, whichever way it is sorted. (2) The colours of a number compare only foods that have it; the gaps had counted as 0, so three foods' fiber (bagel, tenders, one pizza) is red now and was amber.
  (3) With the edge set to health, a food without a health number has the striped edge, not the yellow of a 0.50 nobody gave. (4) Protein ↓ with the protein goal turned into a limit sorted by fiber.
  Proof: old and new build side by side in a hidden browser, the other orders the same food for food; the Sodium head pressed in the PC's table and looked at. `press-check` holds every order by a goal to (1).
  All once, clean: `press-check` 611 and 613 `--wide`, `plan-check` 641, `days-check` 431, `ai-check` 81, `both-check` 321, `check.py` 441, `file-check`, `open-check`, `names-check`, `body-sim`, `solver-check`.
  Codex: one find, true, mended: Protein/Cal ↓ had (4) as well. After that once more, clean: `press-check` 615 and 617 `--wide`, `names-check`.
  Not covered: his phone. His day still counts the gaps as 0 (For Matthew).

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

## In short

What the entries before those say that still counts. The whole story: `git show 073bc19:GO.md`. The quick second press and the day counted twice (v85): `git show ed0d279:GO.md`; old once more after an update (v86): `git show b390124:GO.md`; no copy from the phone since Dec 25, neither the PC's fault nor the app's (v87): `git show 779b5e5:GO.md`; the year of the weight estimate (v88): `git show ef845e8:GO.md`; Weight and the styles tidied (v89): `git show 4132b02:GO.md`; the food form that refused what the assistant had given (v90): `git show b02a892:GO.md`; an import that wiped what another window had saved (v91): `git show 49d77ce:GO.md`; the screens never looked at and the press under the ⋯ (v92): `git show 7b6580f:GO.md`; two browsers on one library file (v93): `git show d9013f2:GO.md`; Compare while only tracking, a food put away on one device and eaten on the other (v94): `git show 867c235:GO.md`; the planner with more foods (v95): `git show 732db96:GO.md`; days with cost and variety on, played with made-up families and prices only (v96): `git show 451a887:GO.md`; the app blank on a weak signal, and `open-check` (v97): `git show 8bef574:GO.md`; the assistant stuck on a stalled connection (v98): `git show b1cb444:GO.md`; a goal by weight or calories set to 0 (v99): `git show 1a9903f:GO.md`; goals typed into the dialog, small ones loosened by a tenth (v100): `git show f822c86:GO.md`; dialogs slowed by switching the page behind them off (v101): `git show 07d26cc:GO.md`; the assistant changing Iced coffee when told Coffee (v102; and run `open-check` by itself, it timed out beside two others): `git show 50254c7:GO.md`; long names, small and wide screens, the exercise field that cut its number (v103): `git show 63e65ab:GO.md`; photos for the assistant, how they were tried, and that Android may close the app while the camera is open (v104): `git show a9e7876:GO.md`. Phone and PC sharing by themselves, `data/aside/`, the dot on the menu button (v105), and a day ended early that wiped or ended the other device's (v106): `git show a8c6537:GO.md`. Missing numbers told to the assistant as 0 (v107), and what changes under an open dialog (v108): `git show 1011a6d:GO.md`. Save in Weight and Edit goal that undid the other device's change, and four small leads (v109): `git show d5ff1cc:GO.md`. His real past days, read on 12-28, none counted twice; the log keeps a day's calories as counted then, so it may differ from today's numbers: `git show 6c5cd29:GO.md`. Larger letters on the phone, up to 150%: nothing to mend, and how it was tried: `git show 2ba042c:GO.md`. How things work is in `CLAUDE.md`.

**What Matthew settled**
- The look: one page (4f30); cards and table on the PC "as different screens" (c1a4); the shorter menu, exercise first, last tapped first, "Add to today" (15a5, c36d).
- A few steps loosened is a normal day; goals follow weight and calories even if that is stricter (e0eb). Backing a food out gives the score back (5108).
- The sleep snack is 200, counts on yesterday and is a loss, never taken back (ba96). A day can be skipped, afterwards too (8ce8, 483e). Pace is a number he types, 0 to 2 lb a week (4d7a). The first automatic target looked good to him (ad09).
- Temporary foods go in one tap (5ca8); To buy stands beside Archive (e88a); health of .20 and under is red (9acd). To-dos are on the Go page, not in this app (3d67).

**Last checks of each kind:** bugs 12-30, security 12-28, 12-29 (Claude on the PC); speed 12-27, 12-28 (the planner with more foods; taps, dialogs, opening); stranger 12-27; design 12-25 (daily screens), 12-28 (the rest; long names, small and wide screens, larger letters; the Menu's ideas put to him); simplify 12-24 (planner), 12-25 (dialogs, assistant, saving), 12-28 (Weight, the styles): all of the app once.

**Never looked at, or not tried**
- His phone: nothing here was seen or measured on it. Nor the real OpenAI (always a stand-in; Claude was tried for real) and what a web page it reads could talk it into (at worst wrong numbers on his foods).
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
