# GO.md: the /go journal

Written by `/go` sessions (`.claude/skills/go/SKILL.md`). Matthew's own queue is the phone inbox (`python I:/todo-inbox/todo.py`).
Every go reads most of this. Past ten entries, fold the oldest into **In short** (what still binds, or saves a next go time) and take them out: git keeps the story.

## For Matthew

What waits on your eyes or a decision. Delete an entry once answered.

- **If Chrome asks whether Meal Planner may reach devices on your network, press Allow**, on the phone and on the PC. Only you can. Everything else happens by itself: open it on the phone first, with Tailscale on, then on the PC.
  An orange dot on the menu button means it is not getting through; the menu then says why.
- **Two foods you use have no fiber, saturated fat or sodium yet, so the day counts them as 0.** Seen in the copy of Dec 25. Tell the assistant "fill in what is missing" and look over its numbers, one minute. Only you can, it runs on your key.

## Projects

None now.

## Menu

Candidate free-time work, one line each.

- **A photo already on the phone cannot be sent to the assistant.** By design, 2026-12-28: the camera button opens the camera only, so a screenshot of a menu stays out (the PC takes any picture). A long press, or Android's own choice between both: he would see it, a proposal.
- **A food without a number for a goal shows 0, like a real 0.** Seen in the copy of Dec 25: 2 foods in use and 35 put away have none for fiber, saturated fat and sodium, and come back as free of salt when restored.
  A "–" on the card and in Edit instead (`hasMetric` knows): he would see it, a proposal.
- **A new goal makes every food stop fitting at first.** Seen 2026-12-28 with 3,400 mg of potassium at least: all foods count as 0 of it, so every card is dim with +17, and nothing says why. A line that the foods have no numbers for it yet, and that the assistant can fill them in: he would see it, a proposal.
- **White words on the blue buttons are a little faint.** Measured 2026-12-28: a contrast of 3.2, and 4.5 is what small text wants (Save, Log, Send). A darker blue behind them: he would see it, a proposal.
- **The assistant's Setup explains itself at too great length.** Seen 2026-12-28: five lines, with names out of the code (web_search). Two short sentences would do: a proposal.
- **The list of orders above the foods is small for a finger.** Measured 2026-12-28: 32 pixels high, and just under it a miss adds a food. Taller, it moves the first cards down: a proposal.
- **Still no copy from the phone since Dec 25: look who asked.** From 2026-12-28, 02:03 on `tools/pc-copy/data/asked.json` has a line for each device and outcome. No line of the phone after he has used the app with Tailscale on: it is stopped on the phone (Chrome's permission, most likely). A refusal: that is the fault to mend.
  The PC's "That is not a meal library" of 07:29 that day came 8 s after a go's commit and restart: most likely its own trial, not his browser.
- **The assistant's answers can show raw signs and long web addresses.** Read in the code, 2026-12-28: they are put up as plain text, so a word in bold comes with its stars, a source with its whole address. Not seen, no real answer was tried. He would see it: a proposal.
- **A sodium limit of 0 is loosened one milligram at a time.** Seen 2026-12-28: a card then says +748, and calories, protein and fiber give way instead (a step is a tenth of the goal, and of 0 that is 1). Nobody eats no sodium, so rare; a step fit for the unit would do it. He would see it, a proposal.
- **After more than a year without a weigh-in, the next one starts the weight estimate over.** By the rule, 2026-12-28: the year counts back from the last weigh-in, so a new one after such a gap stands alone and the burn is the formula's again. Cannot happen before 2028.
- **A last tap may reach the PC only later, once the data grows.** Measured 2026-12-27: with a made-up year of weigh-ins and days a save is 55 KB. Above 60 (`syncPc`, `keepalive`) the browser may drop one still on its way when the app closes, and it goes at the next opening.
  Nothing is lost. Sending only what changed, or the past days in fewer letters, would keep it small; the server has to follow. Not before he is near it (31 KB on 2026-12-25, before the past days were in it).
- **Weight and Edit goal save their whole form, also what was not touched.** Read in the code, 2026-12-28: with one of them open and half typed, a setting changed on the other device meanwhile goes back to the old one. Rare; Edit food had the same and shows the way (`news` in `openEditModal`).
- **A food's open page keeps its old numbers when the assistant changes them.** Read in the code, 2026-12-28: the card behind it is right, the page only once opened again. `refreshDialog()` after a tool would do, but it also closes a question about loosening.
- **The assistant does not say which foods it changed.** Read in the code, 2026-12-28: the chat says "Updated 1 food", without its name. The name in that line: he would see it, a proposal.
- **Saving a food that was deleted elsewhere meanwhile says nothing.** Read in the code, 2026-12-27: what was typed is lost without a word (`patchFood` finds no food). A word, or the food back: he would see it, a proposal.
- **Import replaces all foods and goals without asking first.** Read in the code, 2026-12-25: a wrong pick (an old export) takes the place of what is there, with no way back in the app. A question first, or Undo: he would see it, a proposal.
- **The foods that still fit are scattered down the page.** Seen 2026-12-25 with three foods eaten: 6 of 33 fit, over three and a half screens. A sort "Fits first" would gather them, but must not move cards under his finger after each tap: a proposal.
- Proposal: the phone's Back button closes an open dialog. Today it leaves the app, whatever is open (`openModal` pushing a history entry, `popstate` closing; look first at Chrome's `CloseWatcher`, made for this).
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
- The estimator ignores today's food until the day finalizes; a weigh-in taken the morning after a big untracked day reads as scale noise. Fine so far, worth a second look once real data exists.
- **The assistant's first words offer "tag my library" while variety is off**, where it can do nothing (read in the code, 2026-12-25). Show that sentence only when variety is on: he would see a line less, a proposal.
- Seen 2026-12-24: when two sets of goals cost equally few steps, the app takes the first it finds. Which goals he would rather loosen (sodium or protein, say) is his to say: a proposal.

- **Reset the day also deletes temporary foods, without saying so.** It asks "Clear all eaten foods for today?" and takes the temporary foods and the exercise along (read in the code). He would notice a change: a proposal.
- Proposal: Save in Weight says nothing when it is done: the dialog stays open and, with nothing changed, looks exactly the same (2026-12-24, `press-check` seed 31). Close it like the other dialogs, or a mark on the button.

## Done and dead ends

Newest first: date, item, what came of it. Older than these: **In short**, below.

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

- **2026-12-28, Check, design: long names, a long chat, small and wide screens.** 22 screens at six sizes (320 to 1,600 wide), and at the phone's with the keyboard up, with 80-letter names, a unit "milligrams", a long web address.
  The phone held up: nothing cut that matters, long words break, the chat too. **Two faults, mended:**
  (1) **With a mouse the exercise field cut off its number:** 1450 read 145, 250 lost a bit of its 0. The arrows of a number field take 15 pixels there. It is 78 wide now, on the phone 62 as before.
  (2) At 320 wide a food's page slid sideways with a long goal name and unit. The name breaks now.
  Proof: 250, 375, 1450 and 5000 measured in the field on v102 (all cut at 1,600) and v103 (none), and looked at. `press-check` watches the field, and for anything that slides sideways. `CACHE_VERSION` v103.
  All checks once, clean: `press-check` 511 and 512 `--wide`, `plan-check` 541, `days-check` 341, `ai-check` 39, `open-check`, `file-check`, `pc-copy/check.py` 341, `both-check` 231, `names-check`, `body-sim`, `solver-check`.
  Not covered: his phone, and larger letters set in Android.

- **2026-12-28, free time, bug: the assistant changed a food that was not meant** (off the Menu). A name it gave that no food has was taken for the only food it is a part of.
  So with Coffee archived, "Coffee" wrote its numbers over Iced coffee; after midnight, yesterday's temporary Chili over Chili con carne. The chat said "Updated 1 food", nothing more.
  Now only the whole name changes a food. The names it is a part of go back to the assistant, to choose from or to ask; the chat says "skipped: Coffee".
  Proof: both cases played in a hidden browser, v101 wrong, v102 right. `ai-check` sends parts of names now: 37 and 38 find it on v101, clean on v102. `CACHE_VERSION` v102.
  The rest once, clean: `press-check` 501 and 502 `--wide`, `plan-check` 531, `days-check` 331, `file-check`, `pc-copy/check.py` 331, `both-check` 221, `names-check`, `body-sim`, `solver-check`.
  `open-check` timed out on 2 of 26 beside two other checks on a full PC (CPU 90%), all 26 right when run alone: run it by itself.
  Not covered: the real assistant (a stand-in here), so whether it then picks the right name or asks.

- **2026-12-28, Check, speed: what changed since yesterday's (v76): taps, dialogs, opening.** Measured in a hidden browser with his foods and a made-up year, slowed 4 times, the old build beside the new.
  Taps, exercise, sorting: as quick as then. **One thing had become slower, mended: every dialog.** Since the keys on the PC, opening one switched the whole page behind it off (`inert`) and closing switched it on, which styled every card anew.
  Now only Tab does that. In ms, v100 and v101: a food's page 59 and 21, the menu 46 and 12, Weight 179 and 78, closing 60 and 25 (taken in two runs; the old build stood at 27, 23, 90, 31 in the first).
  Proof: real keys at phone and PC size: Tab stays in the dialog, Enter and Space press nothing behind it, the focus comes back. `press-check` holds the page to that now. `CACHE_VERSION` v101.
  All other checks once, clean: `press-check` 491 and 492 `--wide`, `plan-check` 521, `days-check` 321 and 322, `ai-check` 36, `open-check`, `file-check`, `pc-copy/check.py` 321, `both-check` 211, `names-check`, `body-sim`, `solver-check`.
  `days-check` 321 did report one at first, on v100 too: "target jumped" by 50. Its own mistake: after a flight west three days had begun, each moved it by 20 at most, and it counted two. It counts the beginnings now.
  Not covered: his phone.

- **2026-12-28, free time, test: goals he adds himself.** No check had ever eaten a day with one. `plan-check` now types them into the dialog on a third of its days: every kind, from 0.9 to 3,400, by weight and calories too.
  Cards, +N and food pages kept their word. **One fault, mended:** a small goal loosened by a whole 1 at each step, so 2.4 µg of B12 fell to 1.4 and a limit of 0.9 doubled, where a step is a tenth. Now it is 0.2 and 0.1.
  A whole number under 10 keeps its step of 1, as it may be a count (3 coffees). None of his goals today is that small, so nothing moves for him.
  Proof: `plan-check` 502 on v99 finds the step of 1, v100 is clean on 511 to 514 (38 such goals). The rest once, clean: `press-check` 481 and 482 `--wide`, `days-check` 311, `open-check`, `file-check`,
  `pc-copy/check.py` 311, `both-check` 201, `names-check`, `body-sim`, `solver-check`. `CACHE_VERSION` v100.
  `ai-check` 34 said "still busy": its own doing. It pressed New chat 0.26 s after Save, which stood at the same place, and the app takes no press that quick. It waits its turn now: 34 and 35 clean.
  Not covered: his phone. What a new goal does to foods without a number for it is on the Menu.

- **2026-12-28, free time, bug: a goal by weight or calories set to 0 kept its old number** (off the Menu). The dialog said "Today 0 g", the list went on with the number of before, and so did the day.
  `followThr` took 0 for "not known". Now it asks whether the weight or the calories are known; the old number still stands in until they are.
  Proof: protein, fiber and saturated fat set to 0 in the dialog, in a hidden browser with his foods: v98 kept all three old numbers, v99 has 0, in the list, the day and the cards, and still after a tap. `press-check` holds each such goal to its rate now.
  All other checks once, clean: `press-check` 471 and 472 `--wide`, `plan-check` 261, `days-check` 301, `ai-check` 33, `open-check`, `file-check`, `pc-copy/check.py` 301, `both-check` 191, `names-check`, `body-sim`, `solver-check`. `CACHE_VERSION` v99.
  Not covered: his phone. A limit of 0 on sugar or sodium was right before too; what sodium does with it is on the Menu.

## In short

What the entries before those say that still counts. The whole story: `git show 073bc19:GO.md`. The quick second press and the day counted twice (v85): `git show ed0d279:GO.md`; old once more after an update (v86): `git show b390124:GO.md`; no copy from the phone since Dec 25, neither the PC's fault nor the app's (v87): `git show 779b5e5:GO.md`; the year of the weight estimate (v88): `git show ef845e8:GO.md`; Weight and the styles tidied (v89): `git show 4132b02:GO.md`; the food form that refused what the assistant had given (v90): `git show b02a892:GO.md`; an import that wiped what another window had saved (v91): `git show 49d77ce:GO.md`; the screens never looked at and the press under the ⋯ (v92): `git show 7b6580f:GO.md`; two browsers on one library file (v93): `git show d9013f2:GO.md`; Compare while only tracking, a food put away on one device and eaten on the other (v94): `git show 867c235:GO.md`; the planner with more foods (v95): `git show 732db96:GO.md`; days with cost and variety on, played with made-up families and prices only (v96): `git show 451a887:GO.md`; the app blank on a weak signal, and `open-check` (v97): `git show 8bef574:GO.md`; the assistant stuck on a stalled connection (v98): `git show b1cb444:GO.md`. How things work is in `CLAUDE.md`.

**What Matthew settled**
- The look: one page (4f30); cards and table on the PC "as different screens" (c1a4); the shorter menu, exercise first, last tapped first, "Add to today" (15a5, c36d).
- A few steps loosened is a normal day; goals follow weight and calories even if that is stricter (e0eb). Backing a food out gives the score back (5108).
- The sleep snack is 200, counts on yesterday and is a loss, never taken back (ba96). A day can be skipped, afterwards too (8ce8, 483e). Pace is a number he types, 0 to 2 lb a week (4d7a). The first automatic target looked good to him (ad09).
- Temporary foods go in one tap (5ca8); To buy stands beside Archive (e88a); health of .20 and under is red (9acd). To-dos are on the Go page, not in this app (3d67).

**Last checks of each kind:** bugs, security 12-28; speed 12-27, 12-28 (the planner with more foods; taps, dialogs, opening); stranger 12-27; design 12-25 (daily screens), 12-28 (the rest; long names, small and wide screens); simplify 12-24 (planner), 12-25 (dialogs, assistant, saving), 12-28 (Weight, the styles): all of the app once.

**Never looked at, or not tried**
- His phone: nothing here was seen or measured on it. Nor his phone sharing its day with the PC (the one-way copy before it did arrive, last on 12-25), nor the real assistant (always a stand-in) and what a web page it reads could talk it into (at worst wrong numbers on his foods).
- His other apps on the same web address can read what this one keeps in the browser, the AI key too.
- Larger letters set in Android. Strangers: Goals, groups, the assistant, the library.
- The linked file was tried with a stand-in for the file picker, never on his disk.
- Whether a day of his was ever counted twice before v85 (two windows at midnight): his past days are only on his phone.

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
