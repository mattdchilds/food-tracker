# GO.md: the /go journal

Written by `/go` sessions (`.claude/skills/go/SKILL.md`). Matthew's own queue is the phone inbox (`python I:/todo-inbox/todo.py`).
Every go reads most of this. Past ten entries, fold the oldest into **In short** (what still binds, or saves a next go time) and take them out: git keeps the story.

## For Matthew

What waits on your eyes or a decision. Delete an entry once answered.

- **Turn on sharing in the PC's browser** (you approved it; the browser asks you, so no go can press it). First open Meal Planner on your phone once, so it sends your newest day: the PC's last copy is from Dec 25.
  Still that date under "Same on phone and PC" on the phone after a minute with Tailscale on? The line there says so if Chrome blocks it, and what to press.
  Then on the PC: Meal Planner, menu, Library and backup, "Same on phone and PC". Say yes if Chrome asks about your network, and yes to using the foods there. One minute.

## Projects

None now.

## Menu

Candidate free-time work, one line each.

- **White words on the blue buttons are a little faint.** Measured 2026-12-28: a contrast of 3.2, and 4.5 is what small text wants (Save, Log, Send). A darker blue behind them: he would see it, a proposal.
- **The assistant's Setup explains itself at too great length.** Seen 2026-12-28: five lines, with names out of the code (web_search). Two short sentences would do: a proposal.
- **The list of orders above the foods is small for a finger.** Measured 2026-12-28: 32 pixels high, and just under it a miss adds a food. Taller, it moves the first cards down: a proposal.
- **Still no copy from the phone since Dec 25: look who asked.** From 2026-12-28, 02:03 on `tools/pc-copy/data/asked.json` has a line for each device and outcome. No line of the phone after he has used the app with Tailscale on: it is stopped on the phone (Chrome's permission, most likely). A refusal: that is the fault to mend.
- **After more than a year without a weigh-in, the next one starts the weight estimate over.** By the rule, 2026-12-28: the year counts back from the last weigh-in, so a new one after such a gap stands alone and the burn is the formula's again. Cannot happen before 2028.
- **A last tap may reach the PC only later, once the data grows.** Measured 2026-12-27: with a made-up year of weigh-ins and days a save is 55 KB. Above 60 (`syncPc`, `keepalive`) the browser may drop one still on its way when the app closes, and it goes at the next opening.
  Nothing is lost. Sending only what changed, or the past days in fewer letters, would keep it small; the server has to follow. Not before he is near it (31 KB on 2026-12-25, before the past days were in it).
- **The assistant may change a food whose name only contains what it said.** Read in the code, 2026-12-27: asked for "Coffee" with only "Iced coffee" in the list, `aiFindFood` takes that one, and the chat says "Updated 1 food" without its name. The name in that line: he would see it, a proposal.
- **Saving a food that was deleted elsewhere meanwhile says nothing.** Read in the code, 2026-12-27: what was typed is lost without a word (`patchFood` finds no food). A word, or the food back: he would see it, a proposal.
- **The app does not say when the PC stops keeping its copy.** Seen 2026-12-26: off for six hours, and only the line in Library and backup would have shown it. A notice after, say, three days without a copy: he would see it, a proposal.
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
- Seen 2026-12-24: `search()` and `pushSweep`'s `walk()` are the same tree, one with hard limits, one with a price; now that both start from `setUp()`, one could serve both (some 100 lines).
  Only if the main check and the edges stay as quick: measure processor time first.

## Done and dead ends

Newest first: date, item, what came of it. Older than these: **In short**, below.

- **2026-12-28, free time, bug: two browsers on one library file lost each other's foods** (off the Menu, where it was only about re-authorizing). Every save wrote over the file without a look at it:
  a food added in another browser was gone, one deleted there came back. Now each save reads the file first and, when another browser wrote it, joins the two with the sharing's `joinDocs`, against the last text both held (kept in IndexedDB).
  A file damaged while the app is open is left alone too, as at launch. Launch, save and re-authorize are one road now.
  Proof: `file-check` asks 32 things instead of 18. Of the first nine new ones and one old, v92 got ten wrong (some follow from others); now all 32 are right. One of them caught this fix itself: with the browser's storage wiped, it would have emptied the file.
  `names-check`, `body-sim`, `solver-check` OK; `press-check` 411 and 412 `--wide`, `plan-check` 201, `days-check` 251, `ai-check` 26, `pc-copy/check.py` 251, `both-check` 141 clean. `CACHE_VERSION` v93.
  Not covered: a file on his disk with two real browsers (the other one was a stand-in that writes the file). Weigh-ins and past days are still not joined through the file: that is what sharing is for.

- **2026-12-28, Check, design: the screens never looked at** (forms, Goals, Library, groups, activities, the assistant's Setup, Compare). Each opened at 412, 360 and 1600 px, with a long name, with nothing in it, and seven of them as low as with the keyboard up.
  In good order: nothing cut off or sticking out, no field under the buttons. **One fault: a tap just under the ⋯ of a food card ate the food**, as the ⋯ took a finger over 29 px only. Some 90 other buttons were 32 to 40 high.
  Now all but the list of orders take a press over 44 px, on a touch screen only, and look the same. A quick second press beside a small button counts as one at the same place. The last labels of 11 px in the dialogs are 12.
  Proof: real touches in a hidden phone-size Chrome, 5 px under the ⋯: v91 ate the food, v92 opens its page, pressed twice too. Pictures of 16 screens, old and new: 13 the same to the pixel, 3 differ by the larger labels.
  All eleven checks once, clean: `press-check` 401 and 402 `--wide`, `plan-check` 191, `days-check` 241, `ai-check` 25, `pc-copy/check.py` 241, `both-check` 131. `CACHE_VERSION` v92.
  Not covered: his phone (Chrome there helps a finger that just misses, so it may have gone wrong less often), and the look of a long chat: my made-up one was drawn without its words.

- **2026-12-28, Check, bugs: the library file, Export and Import** (no check had ever pressed them). Two faults, both older than this go, both made to happen on v90 and right on v91:
  (1) **An import could wipe what another window had just saved.** With this window out of view while a file was chosen or read, food eaten in the other one was gone (2 servings, then none). The same when a linked file was opened, or read at launch. All three load first now.
  (2) **A library file that could not be written said nothing:** its folder gone, Library went on with "Every change is also saved to your library file". Now it says that the file cannot be saved, and goes back by itself once a save gets through.
  Held: the export is what is here and comes back the same in an empty browser; an empty, wrong or half file is refused; a damaged linked file is left alone; one written elsewhere comes in.
  New: `tools/file-check.py`, 15 s, 18 things, all right. The rest: `names-check`, `body-sim`, `solver-check` OK; `press-check` 391 and 392 `--wide`, `plan-check` 181, `days-check` 231, `ai-check` 24, `pc-copy/check.py` 231, `both-check` 121 clean. `CACHE_VERSION` v91.
  Not covered: the real file picker and a file on his disk (the file was a real one, in the browser's own storage).

- **2026-12-28, free time, bug: a food the assistant gave more than 10 servings a day could not be edited any more** (nor one over 5,000 calories, nor one with a number below 0). Edit food refused to save anything of it, its name too, until that number was changed.
  Found by filling in every form as a hand would. Now the form allows what the food already has, and the assistant can no longer store a number below 0.
  Proof: made to happen on v89 with three such foods, saved without trouble on the new one. The rest held: 78 foods, twice (with the parked goals on too), saved unchanged stay the same; each goal through every kind and what it goes by, saved and reopened; groups, activities; new foods with odd numbers.
  `press-check` watches the food form for it now, and its stand-in assistant gives such numbers. `names-check`, `body-sim`, `solver-check` OK; `press-check` 381, 382 and 383 `--wide`, `plan-check` 171, `days-check` 221, `ai-check` 22 and 23, `pc-copy/check.py` 221, `both-check` 111 clean. `CACHE_VERSION` v90. Not seen on his phone.

- **2026-12-28, Check, simplify: Weight and its chart, the styles** (the two parts no go had tidied). Each of some 900 style values was tried off on four window sizes, over random presses: a dozen lines did nothing or said it twice, and are out.
  In Weight the three copies of "new target, save, draw again" are one (`settle`), and what nothing read or could happen is gone. 4 lines less, so little: both were in good order.
  **A fault came out of it, mended:** the names of loosened goals at the top go blue, amber, red with the 🔓, but from 7 steps on they stayed grey: the style of the names was stronger than the red. Older than this go.
  Proof: old and new page side by side, 25 screens at 412 px and at 1600 as cards and as table: every computed style of 80,000 elements the same, but for those names, now red. The Weight dialog by its buttons (save, log, a wrong number, Enter, another pace, delete): same data, target and words.
  `names-check`, `body-sim`, `solver-check` OK; `press-check` 371 and 372 `--wide`, `days-check` 211 and 212, `plan-check` 161, `ai-check` 21, `pc-copy/check.py` 211, `both-check` 101 clean. `CACHE_VERSION` v89. Not seen on his phone.

- **2026-12-28, free time, bug: long after the last weigh-in the weight estimate jumped, then was gone** (off the Menu). It looked back 365 days from today, so the old weigh-ins dropped out one by one with none in their place.
  Now the year counts back from the last weigh-in (`bodyFrom`), and the log of eaten days is kept as far. The Menu's own idea, the tenth last weigh-in, was tried first and still jumped 10.7 lb in a day.
  Proof: `body-sim` has it as a new case, 800 days, ten made-up people each: with no weigh-in after day 40 the old rule jumped up to 10.8 lb in a day and gave no estimate on 91 of the days looked at; now 0.1 lb and none.
  In the app itself, last weighed 403 days ago: no estimate and no target before, a target after. Not better, and not to be had: without weigh-ins the weight is only counted from the food, off by up to 26 lb after two years (22 before).
  `names-check`, `body-sim`, `solver-check` OK; `days-check` 201 and 202, `pc-copy/check.py` 201 and 202, `press-check` 361 and 362 `--wide`, `plan-check` 151, `ai-check` 20, `both-check` 95 clean. `CACHE_VERSION` v88.

- **2026-12-28, free time: the notes every go reads, made short** (a lead of the Go page's go: true). `CLAUDE.md` 43 to 29 KB, this journal 98 to 17 KB. The guide keeps the rules and the traps, without
  dates and stories; the checks stand in a table with what each is for. 66 entries up to 12-28 are folded into **In short**; the three newest stay whole. For Matthew and Menu are as they were.
  Proof: every function, field and file the guide names is still in the code, and each name of the old guide that is gone was looked at. `docs/` and `tools/` are unchanged, so of the checks only `names-check` was run: OK.
  Not covered: whether a detail left out will be missed. Both as they were: `git show 073bc19:CLAUDE.md`, `git show 073bc19:GO.md`.

- **2026-12-28, free time: why has no copy reached the PC since Dec 25? Not the PC, nor the app; and what stops it can be seen now.** Three days without a copy while the PC was mostly on, and the last one came some hours before the page got its list of allowed addresses, so that was the first suspect. It is not that:
  the live page, in a hidden Chrome on this PC, reads the copy through Tailscale once the permission is given. Nor the new sharing: his copy of Dec 25 on a server of its own, a made-up phone with the old switch on and three days since then, first the app of Dec 25, then today's: the new one took over and saved at the first opening.
  An app of before Dec 27 still open is refused until it is opened anew. What is left is on the phone: Meal Planner not opened with Tailscale on, or Chrome blocking it. Not known which.
  **Mended:** with the switch on and Chrome blocking, the line in Library and backup blamed the PC ("as soon as the PC answers"); now it says Chrome blocks it and where to allow it. The server notes who asked and what came of it (`asked.json`, no data in it), so the next look does not have to guess.
  Proof: hidden Chrome with the permission refused and given, both lines read, looked at in 412 px. `pc-copy/check.py` has the old switch and the notes as new cases, seed 191 clean; `names-check` (it took a pattern for a function, mended), `body-sim`, `solver-check` OK;
  `press-check` 351 and 352 `--wide`, `plan-check` 141, `days-check` 191, `ai-check` 19, `both-check` 91 clean. `CACHE_VERSION` v87. Not seen on his phone.

- **2026-12-28, bug: right after an update the app could open old once more** (the Menu's first item). Made to happen in a hidden Chrome with a server that lets pages be kept ten minutes, as GitHub does:
  opened, new version put out, opened again within the ten minutes. The new offline copy was filled with the old page, and the second opening and one without network both still showed the old version.
  Now `sw.js` asks for its files past the browser's own cache (`cache:'reload'`): the same steps give the new version at the second opening and without network. `names-check` OK; `index.html` is unchanged, so the other checks were not run.
  Left as it is: the first opening within ten minutes of the last one still shows the page the browser holds, and fetches the update meanwhile. Asking GitHub each time would make every quick return wait for the network. `CACHE_VERSION` v86. Not seen on his phone.

- **2026-12-28, Check, bugs: a quick second press, and a day counted twice** (the Menu's first item, and more behind it). Until now every check pressed with `.click()`, never twice at one place with a real finger or mouse. Everything on eleven screens pressed twice, 0.15 s apart, on v84:
  (1) **The second press landed on what had just come there.** Close, Cancel or an activity pressed twice also ate the food behind the dialog (or asked about it); − twice took off the next food too; Edit twice in Library archived the food, in Goals it could reach Delete; ⋯ or a card with +N opened and shut at once.
  Now a second press within 0.4 s at the same place counts only on the same thing. Four quick taps on a food are still four, + three times is three, a switch goes on and off, two foods one after the other both count, keys as before.
  Proof: 135 things by touch at 412 px and 194 by mouse at 1600: 1 wrong of 329 after (Close in Weight, its second press held up by the busy PC past the 0.4 s: 8 of 8 right when measured), 116 before.
  (2) **A finished day could be counted twice.** `days-check` seed 181 met it once, and not again on either version: two windows open at midnight put the same day away within the same moments, and it stood in the record with double the food and exercise, wrong for the week and the weight estimate. Rare, and older than this go.
  Made to happen on v84 by holding one window up: apple 3 for 2, chips 2 for 1, exercise 300 for 150; now right, a tap that still waited included. `days-check` asks after every step now whether a day put away twice counts once.
  `names-check`, `body-sim`, `solver-check` OK; `press-check` 341 and 345, 342 and 343 `--wide`, `plan-check` 131, `days-check` 181 and 182, `ai-check` 18, `pc-copy/check.py` 181, 183, 184, `both-check` 81 and 83 clean. `CACHE_VERSION` v85. Not seen on his phone.
  Not looked for: whether a day of his was ever doubled (his past days are only on his phone).

## In short

What the entries before those say that still counts. The whole story: `git show 073bc19:GO.md`. How things work is in `CLAUDE.md`.

**What Matthew settled**
- The look: one page (4f30); cards and table on the PC "as different screens" (c1a4); the shorter menu, exercise first, last tapped first, "Add to today" (15a5, c36d).
- A few steps loosened is a normal day; goals follow weight and calories even if that is stricter (e0eb). Backing a food out gives the score back (5108).
- The sleep snack is 200, counts on yesterday and is a loss, never taken back (ba96). A day can be skipped, afterwards too (8ce8, 483e). Pace is a number he types, 0 to 2 lb a week (4d7a). The first automatic target looked good to him (ad09).
- Temporary foods go in one tap (5ca8); To buy stands beside Archive (e88a); health of .20 and under is red (9acd). To-dos are on the Go page, not in this app (3d67).

**Last checks of each kind:** bugs, security 12-28; speed, stranger 12-27; design 12-25 (daily screens), 12-28 (the rest); simplify 12-24 (planner), 12-25 (dialogs, assistant, saving), 12-28 (Weight, the styles): all of the app once.

**Never looked at, or not tried**
- His phone: nothing here was seen or measured on it. Nor his phone sharing its day with the PC (the one-way copy before it did arrive, last on 12-25), nor the real assistant (always a stand-in) and what a web page it reads could talk it into (at worst wrong numbers on his foods).
- His other apps on the same web address can read what this one keeps in the browser, the AI key too.
- Design: a long chat with the assistant. Strangers: Goals, groups, the assistant, the library.
- `plan-check` leaves out the variety goals. The linked file was tried with a stand-in for the file picker, never on his disk.
- A library three times his (99 foods): did not finish on a full PC, not measured.
- Whether a day of his was ever counted twice before v85 (two windows at midnight): his past days are only on his phone.

**Known limits, left as they are**
- The same food tapped on phone and PC while apart counts twice: nobody can tell it from two servings.
- Who eats far over the burn on every skipped day, for weeks, still sees part of it in the burn (150 cal at 1,000 over; 250 unmarked). Skipped days and snacks make the loss slower by what they were.
- Exercise of 15,000, three times what the field allows, took the check 31 s once. Up to 9,000: 7 s or less on a busy PC.
- Phone and PC may show Eaten today in another order: sending the order would keep idle devices sending.

**Measured** on the PC, his foods ("slowed" is the page at a quarter of its speed)
- Slowed, after a tap: on the screen in some 75 ms, the cards drawn in 10, the page never held over 57. Weight with 182 weigh-ins opens in 77 ms, first cards at launch after 80. A look at the PC costs 10 ms.
- The planner: "can the day finish" at most 0.13 s over 29,000 made-up days, the +N of all cards at most 1 s, the fewest steps of a day 1 to 2 ms, at most 0.13 s. The coloured edges are the longest wait.
- `body-sim`: a pace of 1.25 gives 1.17 to 1.32 lb a week with a true burn 300 either side of the formula. The copy for the PC was 31 KB on 12-25; 60 past days add 10 to 15.

**Dead ends**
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
