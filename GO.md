# GO.md: the /go journal

Written by `/go` sessions (`.claude/skills/go/SKILL.md`). Matthew's own queue is the phone inbox (`python I:/todo-inbox/todo.py`).

## For Matthew

What waits on your eyes or a decision. Delete an entry once answered.

- **Turn on sharing in the PC's browser** (you approved it; the browser asks you, so no go can press it). First open Meal Planner on your phone once, so it sends your newest day: the PC's last copy is from Dec 25.
  Still that date under "Same on phone and PC" on the phone after a minute with Tailscale on? The line there says so if Chrome blocks it, and what to press.
  Then on the PC: Meal Planner, menu, Library and backup, "Same on phone and PC". Say yes if Chrome asks about your network, and yes to using the foods there. One minute.

## Projects

None now.

## Menu

Candidate free-time work, one line each.

- **Still no copy from the phone since Dec 25: look who asked.** From 2026-12-28, 02:15 on `tools/pc-copy/data/asked.json` has a line for each device and outcome. No line of the phone after he has used the app with Tailscale on: it is stopped on the phone (Chrome's permission, most likely). A refusal: that is the fault to mend.
- **Nine months without a weigh-in and the weight estimate forgets.** Simulated 2026-12-28 over 800 days: fine with a weigh-in at least every 90 days (within some 50 cal and 2 lb). After the last one falls out of the 365 days (`bodyFilter`, `BODY.KEEP`), it is off by up to 22 lb, then gone, and Weight asks for a first weigh-in. Begin the window at the tenth last weigh-in when that is older, and prune `body.days` by the same date. Cannot happen before autumn 2027.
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
- A chart or line in ⚖ Weight for calories logged per day against the target, from `body.days`: the data is already kept.
- The estimator ignores today's food until the day finalizes; a weigh-in taken the morning after a big untracked day reads as scale noise. Fine so far, worth a second look once real data exists.
- **The assistant's first words offer "tag my library" while variety is off**, where it can do nothing (read in the code, 2026-12-25). Show that sentence only when variety is on: he would see a line less, a proposal.
- Seen 2026-12-24: when two sets of goals cost equally few steps, the app takes the first it finds. Which goals he would rather loosen (sodium or protein, say) is his to say: a proposal.

- **Reset the day also deletes temporary foods, without saying so.** It asks "Clear all eaten foods for today?" and takes the temporary foods and the exercise along (read in the code). He would notice a change: a proposal.
- Proposal: Save in Weight says nothing when it is done: the dialog stays open and, with nothing changed, looks exactly the same (2026-12-24, `press-check` seed 31). Close it like the other dialogs, or a mark on the button.
- Seen 2026-12-24: `search()` and `pushSweep`'s `walk()` are the same tree, one with hard limits, one with a price; now that both start from `setUp()`, one could serve both (some 100 lines).
  Only if the main check and the edges stay as quick: measure processor time first.

## Done and dead ends

Newest first: date, item, what came of it.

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

- **2026-12-28, Check, security: what the phone and the PC take from each other** (new since the check of 12-25: the shared day, skip tracking, the table, To buy, keys). No way found to his key or his library.
  Tried: every kind of value and name in a made-up shared copy (572 cases: markup, a list, an object, nothing, a renamed field), taken in through the switch, every dialog opened, then a reload, on the phone's and the PC's window: none landed as HTML.
  The shared copy does not hold the AI key. The PC's copy still refuses another site, a made-up host name and a call passed on without his login, and is tailnet only. No key, address or weigh-in in what was committed since.
  Mended, damage rather than a way in: (1) a food whose tags were text and not a list left the app empty at every launch (with a variety goal on); such a copy or file is refused whole now, as is a shared copy without its foods, goals or plate.
  (2) Half an emoji in one name (a text cut off in the middle of it) broke every save to the PC, for good and without a word: the PC writes it now.
  Proof: 10 of the 572 failed before, 0 after; his own library and older copies still pass. `pc-copy/check.py` holds both now: 171 clean, `both-check` 71, `press-check` 331 and 332 `--wide`, `plan-check` 121, `days-check` 171, `ai-check` 17, `names-check`, `body-sim`, `solver-check` clean. `CACHE_VERSION` v84. The PC copy program runs the new code (the first restart left it off for two minutes, the second brought it up).
  Not looked at: the real assistant, and his other apps on the same web address, whose pages can read what this one keeps in the browser.

- **2026-12-28, Check, bugs: the wide look on the PC and the six changes of the day before.** Read through, three faults made to happen with a real mouse on v82, all mended.
  (1) **+ pressed twice in Eaten today gave the second serving to another food.** The food pressed jumped to the top of the list and the next one stood under the mouse. Apple, + twice: Apple 2 and Grapes 2; now Apple 3. While the mouse (or the focus) is on that list nothing in it changes place;
  a tap on a card still puts its food first, tried by touch at 412 px too. (2) "Ate extra to sleep" lost a click on its small text when the planner answered between press and release; it is changed in place now. (3) Sorted by a goal, then that goal renamed or deleted: the list of orders over the cards kept the old name.
  Looked at and right: every food found by its name stands clear of the table's head, the table fits at 1100 and 1280 px.
  Proof: the same presses before and after; `press-check` looks at the list of orders now. `names-check`, `body-sim`, `solver-check` OK; `press-check` 321, and 322 and 323 with `--wide`, `plan-check` 111, `days-check` 161, `ai-check` 15, `pc-copy/check.py` 91, `both-check` 61 clean. `CACHE_VERSION` v83. Not seen on his PC.

- **2026-12-27, to-do c1a4, its last step: the wide look on the PC; the to-do is done.** His answer to the three pictures: "I like 1 and 2, as different screens". From 1,100 px the day stands at the left, always in view (calories, eaten today with − and +,
  the goals in words, exercise, sleep, the week), the foods at the right as cards or as a table; one button at the top right switches, and each browser remembers its own. In the table a press on a column's head sorts by it, best first, pressed again the other way.
  Other than in the pictures: the table has ⋯ at the end of a row, as the cards have (a right click works too), and the groups fold there. Goals are in words only (the small bars would say it twice); the calorie window comes back in words when it is loosened. Under 1,100 px (half his screen) it is the phone's column.
  Proof: hidden Chromium with his foods; the phone at 412 px, shut and open, the same picture byte for byte as the version before; 1600 x 900 and 1100 x 700 looked at; 25 checks of what is new, all right. `press-check --wide` (new) seeds 11, 12 and 15 and the phone's 13,
  `plan-check`, `days-check`, `ai-check`, `both-check` and `pc-copy/check.py` seed 5, `solver-check`, `body-sim`, `names-check`: clean. `CACHE_VERSION` v82. Not seen on his own screen. The steps before it are in the entries of the same day below.

- **2026-12-27, to-dos 15a5 and c36d: the six changes he approved ("All b approved", b = the new picture of each pair), and 5555.** Both patches in, by hand where they met newer code.
  Menu: names only, 23 words, all in view, what resets or ends apart. Under the top: exercise first, the explanations gone, "Steps loosened" over the week, a tap on the week opens Skip tracking. Eaten today: a count, the last tapped first, ×2 for a second serving.
  Add a food: "Add to today" (a tap on its card: waits for the planner, asks when it does not fit) beside "To the list". The box for steps loosened and Restore are gone; the goals in words say what a loosened one was, calories with both windows.
  Other than in the pictures: "+200 on Dec 24" without "cal", so Skip tracking (newer than that picture) fits beside it at 412 px; at 360 it goes on a row of its own and the longest goal lines wrap. A food counted at the end of a day goes through `serveOne` too, so the order holds.
  Phone and PC may show Eaten today in another order after both added: the order is no change to share (`same` does not look at it), on purpose, or idle devices would send.
  Proof: hidden Chromium with his foods, 412 and 360 px, 29 checks each, clean. `names-check`, `body-sim`, `solver-check` OK; `press-check` seeds 311 and 312, 900 presses, `plan-check` 101, `days-check` 151 and 152, `ai-check` 13, `pc-copy/both-check.py` 51, `pc-copy/check.py` 81 clean. `CACHE_VERSION` v81. Not seen on his phone.
  5555: nothing to build. The copy server answers over Tailscale as the app needs it (tried); its last copy is of Dec 25, 05:50, so neither device has shared yet. Only he can press the switch: a shorter entry stands under For Matthew.

- **2026-12-27, to-do c1a4, its step by keys** (the look waits on him, this did not). On the PC: type a food's name anywhere on the page and its card is marked and in view ("oatm", or "chip bu" for Chipotle Chicken Burrito); Enter adds it, or asks with its +N; the menu key opens its page.
  Escape closes any dialog. Before, Escape did nothing, Tab went on through the page behind a dialog, and no card could be reached without a mouse. A sort order picked with the mouse no longer takes the letters typed next. Compare goes by keys too. Nothing new stands on the screen.
  Proof: hidden Chromium, 1600 x 900, his foods, by keys: all 34 foods found by name and in view, one that does not fit asked, refused and loosened, a folded group, ten dialogs closed, 40 Tabs, a held Enter counts once.
  Phone, 412 x 840: seven pictures after taps beside the version before: five the same; two only scrolled 50 px differently by the test tool, which heeds the new margin. A real finger at a card half out of view scrolls the same on both, and leaves no ring.
  `press-check` types foods and presses Escape now: seeds 301 and 302, 1,121 presses; `plan-check` 95, `days-check` 141, `ai-check` 12, `pc-copy/check.py` 73, `names-check`, `body-sim`, `solver-check` clean. `CACHE_VERSION` v80. Not seen on his PC.
  `both-check.py` seed 45 stopped on a fault of its own: it chose from a list that held a temporary food of the day before. Mended; seeds 45 and 46 clean.

- **2026-12-27, free time: a tap no longer gets lost when the app is closed right after it** (top of the Menu; made to happen, mended). While the planner checks, a tap was only in memory: swiped away or stopped by the phone, it was gone without a word.
  It is kept in the browser now. Opened again that day it waits on and is then taken as a fresh tap (so it may ask to loosen); opened on a later day it counts on the day it was tapped, unasked, as when a day ends. With two windows it counts once: who takes it over removes it, the other one looks first.
  Proof: `pc-copy/check.py` has six new cases (closed and opened, dropped first, a second window, the next day, the first food of a day), seed 71 clean. `both-check.py` closes a device right after one tap in four now, and no longer writes such a tap off:
  the version before loses one (seed 43), the new one none (seeds 41 to 44; a tap was waiting at 2 of the 23 closings). `names-check`, `body-sim`, `solver-check` OK; `press-check` seeds 281 and 282, 650 presses, `plan-check` 91, `days-check` 131, `ai-check` 9 clean. `CACHE_VERSION` v79. Not seen on his phone.
  Not covered: a dialog that already asked about the food when the app was closed; that tap was asked about and not answered, so it does not count.

- **2026-12-27, free time: phone and PC on one day with the planner at work on both; and a tap that got lost when the day ended, mended.** Sharing was only ever tried at random without the planner. New: `python tools/pc-copy/both-check.py SEED`, a phone and a wide window
  that tap, loosen, skip, change foods and goals, stop planning, end days, lose answers and close. They agree: the same cards, +N and steps, always the fewest, every tap once, no save at rest (seeds 1 to 3, 11 to 13, 21 to 23, 31, 32).
  **Mended, a fault:** a food tapped while the planner was still checking waits in a list, and a day that ended meanwhile (End the day from the menu, or a phone locked right after the tap and opened the next morning) threw that list away: on no day, without a word. It counts on the day it was tapped now.
  Not what a dialog still asks about, nor a food deleted, put away or skipped since. Unasked, so a food that did not fit can be on that day: it was tapped, and the day is over.
  Proof: real presses on the version before, a planner slowed to 0.7 s: two foods tapped, none on any day; now both. The same with the day ended on the other device, in `pc-copy/check.py`.
  Two checks were wrong: `press-check` expected such taps to be lost (seeds 281 and 282 met two); `days-check` seed 131, the same on the version before, judged a past day by today's calories of its foods, not by those frozen.
  `names-check`, `body-sim`, `solver-check` OK; `press-check` 281 and 282, `plan-check` 91, `days-check` 131 and 132, `ai-check` 9 and 10, `pc-copy/check.py` 71 and 72 clean. `CACHE_VERSION` v78. Not seen on his phone.

- **2026-12-27, Check, stranger: the main page, the food form, loosening, To buy, Skip tracking, Weight** (first time here; made-up foods and days, 412 x 840). Three who knew nothing: one Claude said what it saw, another Claude and Codex did the same five errands (a dish and a soup eaten, a burrito tonight, the last Huel, a day not tracked, a weigh-in). Both did all five.
  **Mended, a fault: 18 could become 180.** A new food's boxes held a real 0; a tap in the left 14 pixels put the cursor before it, 18 typed there was saved as 180, elsewhere as "018". The 0 stands behind the field now, as at Calories; the same for a new activity's calories and a goal's "New foods start at".
  Proof: a hidden phone, taps at four places in the box: 180 twice before, 18 four times now; a food saved untouched keeps its numbers, an emptied box is 0. `names-check`, `body-sim`, `solver-check` OK; `press-check` seeds 261 and 262, `plan-check` 81, `days-check` 121, `ai-check` 8 clean. `CACHE_VERSION` v77. Not seen on his phone.
  Presented (For Matthew): three changes, `change.patch` beside the pictures. Tried on the copy: the new form with a food that fits, to the list only, a field refused first, and while only tracking; `press-check` seed 271 clean, before the form's three buttons went into one row.
  **When he says yes:** `git apply --ignore-whitespace`, `CACHE_VERSION`, all checks (`plan-check` too), and "Restore" out of `CLAUDE.md`. It meets the patch of the design check of Dec 25 in `renderDay`: one by hand.
  Only Codex: pressed Log and then Save too in Weight (Menu). Only the Claudes: Skip tracking sounded like today only (his word, from 8ce8; 3 above helps), "Only track today" unclear, a wrong food by a slip or a page that moved. Both: a new food is not on the plate, a day of the week is no button.
  Not a fault: the coloured edge taken for a verdict on the food (his choice, said in Goals). Not tried by them: Goals, groups, the assistant, the library.

- **2026-12-27, Check, speed: a tap, the dialogs, opening, the shared day; and a click that got lost, mended.** Measured in headless Chromium with his foods and a made-up year behind them, slowed 4 times.
  (1) After each tap three or four answers of the planner come in, and each replaced all cards, also when nothing on them had changed. Now only what differs is changed (`draw`). Drawing the cards: 38 ms before, 10 now; the tap on the screen after some 130 ms before, 75 now;
  the page held up by long work after a tap 170 to 900 ms before, 0 to 57 now. Half of the drawing itself was one question to the planner's state and one number format made anew for every card.
  (2) Found on the way: with a mouse, a click was lost when such an answer came between press and release: 4 of 4 when made to happen, 3 of 14 ordinary second clicks within 0.7 s of the first. Now 0 and 0. A finger never lost one, before or now.
  Not a problem: Weight with 182 weigh-ins opens in 77 ms, the other dialogs mostly in under 60, the first of its kind up to 0.4 s; opening the app, first cards after 80 ms (made-up network); a look at the PC every 15 s costs some 10 ms, putting two devices together 20 to 30.
  `press-check` now holds every change in place against the same drawn anew, and lets a redraw come before some presses. Seeds 251 and 252, 934 presses, `plan-check` seed 71, `names-check`, `body-sim`, `solver-check` clean; `days-check` seed 111, `pc-copy/check.py` seed 61 clean.
  `ai-check` seed 6 found an empty chat, the same on the version before, and right: the model was changed in Setup halfway, which begins a new chat, and the late answer had no words. The check knows that case now; seeds 6 and 7 clean. `CACHE_VERSION` v76. Not measured on his phone.

- **2026-12-27, free time: does a food's page keep its word? Yes; two faults in the words, mended.** Only the cards were ever held to what they say, not the page behind ⋯. `plan-check` now reads that page before each tap:
  the day with one more, how many foods it rules out, which goals it loosens. On the version before, seeds 61 and 62, 530 pages, 205 of them with the coloured edges on: every promise kept.
  (1) A goal missed by less than the digits show denied itself: health at .548 stood as "0.55 of 0.55, average needs to reach 0.55" (13 times in 55 days), 139.97 g of 140 as "0 g to go". Now 0.54, and 139.9 with 0.1 g to go; a limit just passed the same way up.
  (2) A page opened while the +N was still being worked out could say "at least 0 steps" or "at least -2 steps", as the card never did. Now "Does not fit today without loosening a goal" until there is a number. Shown by handing the page such an answer, not met by chance.
  `names-check`, `body-sim`, `solver-check` OK; `plan-check` seeds 61 and 62 (295 pages), `press-check` seeds 241 and 242, 864 presses, `pc-copy/check.py` seed 51 clean.
  `days-check` seed 101 and `ai-check` seed 4 found one fault each, the same on the version before, and both the check's own, mended there: a date come by twice (a flight west after midnight) moves the target twice by its 20;
  a new browser in which nothing was changed yet has nothing saved. Clean now, with seeds 102 and 5 too. `CACHE_VERSION` v75.

- **2026-12-27, free time: the assistant after a change in Setup, and a check of its own** (none of the kept checks looked at what it does with an answer). Three faults, read first, then made to happen on the version before.
  (1) Another key in Setup kept the old conversation, which the server gives only to the key it began with: a key of another OpenAI project had every message refused until New chat. A new key starts a new chat now, as a new model did.
  (2) Setup changed while an answer was on its way: that answer brought the old conversation back, and the next message went on with it under the new key or model. It still adds the food it was asked for, and the next message starts anew.
  (3) One empty line in a bulk change stopped it halfway: the foods before it were changed on the screen but not saved, the rest not at all. That line is passed over now.
  New: `python tools/ai-check.py SEED`, 60 asks in some 15 s against a stand-in for OpenAI's server. Seeds 1 and 2 on the version before: 29 and 24 messages refused, and wrong foods in seed 1; seeds 1 to 3 now: none.
  `names-check`, `body-sim`, `solver-check` OK; `press-check` seeds 231 and 232, 1,174 presses, `plan-check` seed 51, `days-check` seed 91, `pc-copy/check.py` seed 41 clean. `CACHE_VERSION` v74.
  Not tried: the real assistant. That a changed model is refused too is the app's own older note, not looked up.

- **2026-12-27, free time: Goals or Food groups left open while the other device, or another window, changes the list** (top of the Menu; made to happen, mended). The rows went by their place in the list. After a goal was deleted elsewhere, a switch did nothing or turned another goal,
  and Edit opened another one. Worse in Food groups: moving a group up could write an empty entry into the list, and the app then opened empty at every start. Rows go by id now, and an open list is drawn again when something came in.
  Beside it: saving a goal turned it on again when it had been turned off elsewhere meanwhile; saving the activities dropped one added elsewhere and brought back one deleted there.
  Proof: two hidden windows on one store, the same script on both builds: 8 of 9 checks wrong before, 0 now, and six more with one window alone are as before.
  `names-check`, `body-sim`, `solver-check` OK; `press-check` seeds 221 and 222, 719 presses, `plan-check` seed 41, `days-check` seed 81, `pc-copy/check.py` seed 31 clean. `CACHE_VERSION` v73.
  Not tried: over the real PC copy with his phone; it comes in by the same way as another window's save. Left: a food deleted elsewhere while its Edit is open here, Save then does nothing and says nothing (read in the code, on the Menu).

- **2026-12-27, Check, bugs: the day shared by phone and PC.** Read through, and two faults made to happen on the version before (`pc-copy/check.py`, new cases), both mended.
  (1) A save the phone had given up on (slow line, app closed right after a tap) could still reach the PC after the phone had sent it anew under another name: that food then counted twice. It goes again under the same name now, and the PC takes one.
  (2) A browser without room for the common copy stopped sharing and said "Not saved", though all was saved. The window remembers that copy now and shares on; only after closing the app does the larger number count, for that one round.
  Proof: seed 21 was 5 wrong before; seeds 21 to 24 are clean, with 36 or so late saves in each of the two runs looked at, and a device whose clock was a month ahead. `names-check`, `body-sim`, `solver-check` OK; `press-check` seeds 211 and 212,
  `plan-check` seed 31, `days-check` seeds 71 and 72 clean, after `days-check` 72 stopped on itself (it had put away every food; it keeps three now). `CACHE_VERSION` v72.
  Not seen: his phone sending. Nothing had come to the PC since the copy of Dec 25 when this was written. Read, not tried: a goal deleted on one device while Goals is open on the other (Menu).

- **2026-12-27, the shared day released (to-do c1a4, first step).** The PC crashed at 18:41, before the go below could commit; its files were whole. The restart had started the copy server on the new code, which refuses what the old app sends (400),
  so until this push the phone's copy was not taken. Read through and tested anew, app unchanged: `names-check`, `body-sim`, `solver-check` OK, `press-check` seeds 201 and 202, `plan-check` seed 21 clean.
  Two checks were wrong, not the app. `pc-copy/check.py` seed 21: a device whose clock is two days ahead of the shared day stays there when another ends the day; the check wanted all on its date. Now it asks for the next day exactly; seeds 21, 23, 24 clean.
  `days-check.py` seed 62 (the version before failed it too): a flight west after midnight brings yesterday's date back on a new, empty plate, and the target may settle anew for it, 10 calories here; the check went by the date alone. Seeds 61, 62, 63 clean.
  The way over Tailscale answers the app's address with the copy and refuses another (403), tried from the PC itself. Not seen: his phone sending.

- **2026-12-27, to-do c1a4, its first step: one day on phone and PC.** The switch "Keep a copy on my PC" is now "Same on phone and PC": what is eaten, loosened, bought, weighed or changed on one is on the other within 15 s, at once on opening it. Changed on both while
  apart: put together, every tap counted once. Ending the day on one ends it on the other. How: `CLAUDE.md`, Shared with the PC. Today's plate is in the PC's copy with it.
  Proof: `tools/pc-copy/check.py`, three hidden devices against `serve.py`, seeds 1 to 8, some 1,400 random steps with devices offline, answers lost (up to 86 a run), apps closed mid-save and days ended: the same on all, and equal to books kept beside them. With the planner on and a copy of
  his foods, 412 x 840 beside 1600 x 900, from today's state (the phone switched on, the PC empty and first): plates put together, the same loosened steps, no save while nobody touches it. That run found that ending the day alone was not sent: mended, in the check now.
  Honest limits: the same food tapped on both while apart counts twice, since nobody can tell it from two servings; one field changed on both keeps the later change. Not seen: the real way over Tailscale, the server is off.
  `names-check`, `body-sim`, `solver-check` OK; `press-check` seeds 191 and 192, `days-check` seeds 51 and 52, `plan-check` seed 13 clean. `CACHE_VERSION` v71.

- **2026-12-27, to-dos 483e and c1a4, and the Home button (0097, sent by Home's go: true, done).** Home button: a house before the calories, back to his front page in the same tab; unseen until Home has opened the app on that device.
  Proof: hidden Chromium with his foods, 412 x 840 and 1600 x 900: hidden for a stranger, there after coming from Home and after a reload, lands on Home, no line of the top wraps for it at 412.
  483e, "can I mark the 25th to 27th afterwards?": yes, no change needed. Tried by taps on both sizes: the two past days with nothing logged and today, still marked after a reload.
  c1a4 is a project now (Projects): three pictures, asked which.
  `names-check`, `body-sim`, `solver-check` OK; `press-check` seeds 181 and 182, 1,173 presses, `plan-check` seed 11, `days-check` seed 41 clean. `CACHE_VERSION` v70. Not seen: the real Home on his phone.

- **2026-12-26, to-do 8ce8: skip tracking a day.** Under the top, beside "Ate extra to sleep": Skip tracking opens the last four weeks as a calendar with the calories logged; a tap skips a day (dashed, "?"), another takes it back. So yesterday, or a week away, can still be marked.
  Skipped today: nothing is planned and nothing is "to go", until Track today. A skipped day is out of the week. For the weight estimate it is a wide unknown around weight-neutral, no longer "a day like the others", and the burn learns nothing from it; the next weigh-ins say
  what it did to the weight, and the chart's line is dashed there. How it works is in `CLAUDE.md`, Automatic calorie goal.
  Proof: `body-sim`, made-up dieters. One day in seven not tracked, eaten at the burn: the burn comes out 4 cal too low when skipped, 101 when not marked. A week away at 800 over the burn: 45 against 109. The price: a skipped day is not taken back out of later targets, so the loss is slower by it (1.09 against 1.24 lb a week).
  Honest limit: whoever eats far over the burn on every skipped day, week after week, still sees part of it end up in the burn (150 cal at 1,000 over, 250 unmarked). One weigh-in cannot say what one day held; it settles the weight, not the calories.
  `names-check`, `solver-check` OK; `days-check` seeds 31 and 32 (it skips days now, by its own books), `plan-check` seed 5, `press-check` seeds 171 and 172 clean, after one false alarm in 172 (a goal's unused default rate back after a reload; that comparison knows it now too).
  `CACHE_VERSION` v69. Not seen on his phone.

- **2026-12-26, free time: does a wiped phone get everything back from the PC? Yes; and two faults on the PC's side, mended.** Tried until now only against a stand-in for the PC. New: `python tools/pc-copy/check.py` (11 s): the app in a hidden browser against `serve.py` itself, on a port and in a folder
  of its own. Changes arrive by themselves, on the return to the app and at the next launch after the PC was off; a wiped browser gets foods, goals, weigh-ins, past days, the week and the calorie target back, exactly; a food typed on it first does not cost the full copy.
  Mended in `serve.py`: (1) a copy damaged by a hard crash gave a wiped phone "The PC did not answer", and the phone's new copies were refused until the next day. (2) A save cut off between putting the old copy aside and the new one in place left none, and a wiped phone got nothing.
  Now the new one is written first, and the newest older copy that can be read stands in. Both made to happen on the build before; his real copy is healthy and reads with the new code. The app is unchanged.
  Found on the way: the server itself is off (For Matthew). Three hard crashes of the PC on Friday evening; none of his servers came up at the start of 22:58, and the start-up switches in Windows were last changed at 23:01, so he probably had them off meanwhile (not known). All stand on again.
  Not in the check: Tailscale, and Chrome's question about devices on the network. The new code runs from the server's next start.

- **2026-12-26, Check, bugs: the first food of the day, tapped at once.** Until the plans of an empty day are ready, the cards go by a rough estimate, and the first food did not wait for them as every later one does. The calorie target moves most mornings, so the
  plans are worked out anew then. With his foods 1 to 4 of 34 look as if they fit and do not: tapped in that moment, or just after a skip or exercise, they went in unasked and
  loosened the goals by 1 to 7 steps. The first tap waits now too, named in the same line, and asks. The wait is short: under 0.1 s on the PC, 0.17 s with it slowed four times.
  Proof: headless Chromium with his foods, each food tapped at once on an empty day, after ten skips and with exercise: 5 wrong before, 0 now; two quick taps both count. `plan-check` makes such hurried first taps now: seeds 2 and 3 found it 3 times each on
  the build before, seeds 2 to 4 are clean. Seed 3 also gave one false alarm, "a food taken off, and the score went up": it was eaten past its daily limit, so no plan can put it back; the check knows that now.
  `names-check`, `solver-check`, `body-sim` OK; `press-check` seeds 161 and 162, 1,190 presses, `days-check` seed 21 clean. `CACHE_VERSION` v68. Not measured on his phone.

- **2026-12-26, free time: does eating by the cards always end in a finished day? Yes, with one hole, mended.** A food eaten up to its "Most servings a day" always looked as if it fitted, whatever the day: one more tap went in unasked and
  the goals were loosened without a word (14 steps to 17 in one made-up day). Its card now follows the rule of every other: it fits, or it shows its +N and asks. Compare offers it only when it fits. One more still can be added, as before.
  New: `python tools/plan-check.py SEED`, a hidden browser that eats whole days by real taps, his foods with other calories and goals of each day's own: what fits asks nothing and costs no step, +N moves the score by exactly N, who taps only what fits ends with every goal met.
  Proof: seed 1 on the build before, 5 of 5 taps past a limit wrong; now seeds 1 to 3, 54 days, some 575 taps, nothing wrong. `solver-check` asks for that one more too: 1,500 days, 1,089 such foods, 0 wrong.
  `names-check`, `body-sim` OK; `press-check` seeds 151 and 152, 552 presses, clean. `CACHE_VERSION` v67. Not in it: the coloured edges, the variety goals (off for him), a tap made while the plans of an empty day are still being worked out. Not seen on his phone.

- **2026-12-25, free time: do the days, the week and the weight log add up over months? They do.** Until now only assumed: the other checks look at one day, or at one midnight's calories. New: `python tools/days-check.py SEED`,
  a hidden browser that lives through one to three made-up months in 40 s and keeps its own books beside the app: meals, exercise, steps, sleep snacks, weigh-ins, temporary and archived foods, new calories for a food, days ended early,
  days not opened, both clock changes, a flight west and back, a second window, a wiped browser with its backup brought back. After each step it compares today's plate, every past day, the week (also as drawn) and its average, the calories the
  weight estimate goes by, and the calorie target (at most 20 a day from the day before, never moved once something is eaten).
  Proof: 9 seeds, some 1,600 steps over about 500 days, nothing wrong in the app; what two runs reported were mistakes of the check itself (two weigh-ins before breakfast may use both ends of the 20; a window nobody came back to is behind).
  The app is unchanged, so no new version. Not in it: the planner (days are only tracked), the linked file, the copy on the PC, whether the weight estimate is right (`body-sim`).

- **2026-12-25, Check, bugs: a damaged library file.** Import of a file with one bad entry (an empty line among the foods or groups) said "Could not read that file", but had already put it in place of his foods:
  the app then showed no foods, at every launch. Other faults (a food, group or activity without a name) were taken and left dead dialogs or "undefined". Now such a file is refused before anything changes (`isLibrary`).
  A linked file (PC) somebody's edit spoiled was read the same way, or, cut off halfway, written over; now it is left alone and a banner says it is damaged. Beside it: a file without a food eaten today, or without a goal that was
  loosened, left a serving or a step behind that nothing showed; they go with it.
  Proof: headless Chromium with his foods, 28 files on both builds: before, 2 left the app empty after a reload and 9 more gave a dead dialog or odd words; now 17 are refused with nothing changed, the rest open clean. The linked file was
  a stand-in, 9 cases. All his own library files and PC copies pass the new check. Read on the way, nothing wrong: the weight estimate, the week, the copy on the PC (last one this morning; the past days come along once the phone has the new version).
  `names-check`, `body-sim`, `solver-check` OK; `press-check` seeds 141 and 142 clean, after one false alarm on both builds (142, "not saved: goals": protein set to one number gets its
  unused default rate back at a reload, the goal is the same; the check knows that now). `CACHE_VERSION` v66. Not seen on his phone.

- **2026-12-25, Check, simplify: the dialogs, the assistant, saving and the library file** (the parts the check of Dec 24 left). `docs/index.html` is some 150 lines shorter and does the same for him.
  (1) Changing a food was written out in five places (built-in, his own, temporary): one, `patchFood`. (2) "Save, ask the planner, draw" stood in fifteen: `dayChanged`. (3) The three notices about the library file were drawn separately: one.
  (4) Only the banner starts the plans of an empty day now, not four other places too. (5) The assistant's tool for food tags is gone: `update_foods` could already set them, and variety is off. (6) Three one-time steps that have long run in his library (snack size, parked goals, old variety numbers) are out; a new browser starts with variety off by itself.
  Proof: headless Chromium with his foods, old and new build beside each other, 68 steps (food edits, archive, to buy, undo, the assistant's tools, goals, import, a day ended, a linked file with its permission lost and given back): storage, screen and file are the same,
  except for a browser with its goals wiped but the old flag left, where variety came back on and now stays off. The assistant was a stand-in, and the changed tag tool was tried by calling it, not by the real one.
  `names-check`, `body-sim`, `solver-check` OK; `press-check` seeds 131 and 132, 825 presses, clean. `CACHE_VERSION` v65. Not seen on his phone. Not looked at: Weight and its chart, the styles.

- **2026-12-25, Check, design: the main page, what opens under the top, the menu and the food page** (first time here). Nothing changed in the app: three changes are built and wait under For Matthew, pictures and `change-v65.patch` (`change.patch` is for the build before the clean-up) in
  `I:/go/data/shown/meals-design-20261225/`. What it costs him today: (1) the menu has 93 words in ten rows, and its last row, Reset the day, lies under Close (739 px in view of 784); two rows repeat buttons that are always at the top. New: 23 words, all in view.
  (2) Exercise, the thing he types there, stands under seven goals and two sentences; that part is 507 px and 139 words, new 389 and 89. (3) Eaten today is in library order in a strip that scrolls sideways, so the food just tapped is often out of sight. New: last tapped first.
  Wrapping the strip over more lines was dropped: every tap on a card would move the cards under his finger.
  Proof, on the copy, headless Chromium with his foods: 16 checks each at 412 and 360 px (order kept over a reload, one less, sleep, exercise, the menu, nothing in the changed parts under 40 px) and `press-check` seed 121, 369 presses, clean; `names-check` OK; the patch applies.
  **When he says yes:** the patch only touches `docs/index.html`. Then `CACHE_VERSION`, all four checks, and in `CLAUDE.md` (The screen) that the order of the keys of `S.servings` is the order he ate in. The food page and the loosen dialog were looked at too: nothing to change.
  Not looked at: the forms, Goals, Library, the assistant, the PC's width.

- **2026-12-25, free time: the goal form keeps the number typed, and three small faults beside it** (four lines of the Menu, all real).
  (1) Add or Edit goal: another "Kind of goal" or "Goes by" put the number back to the saved one, 0 for a new goal, and "at most 0" loosens every day. The number, what it goes by and the food group stay now; by body weight or by
  calories it is written the other way (100 a day is 1.22 per kg at 180 lb), and it holds as typed until the weight is known. (2) Variety, with another window's save in between: the change went into goals no longer in use and
  was lost. Turned off there, its loosened steps now go too, as in Goals. (3) An average with a ceiling was coloured as if high were good; an average on another scale than 0 to 1 gets no colour. He has neither.
  (4) Deleting a group with archived foods in it says how many move to another group.
  Proof: headless Chromium with his foods, 20 checks, the same script on both builds: 17 wrong before, 0 now, no page errors; each of his goals opened, its kind or "Goes by" switched there and back, and saved: unchanged.
  `names-check`, `body-sim`, `solver-check` OK; `press-check` seeds 111 and 112, 877 presses, clean. `CACHE_VERSION` v64. Not seen on his phone.

- **2026-12-25, Check, bugs: the forms (food, goal, group, activities, Weight) and the week.** Five mended, each made to happen on the build before:
  (1) a group whose only food is on To buy said "0 foods" and could be deleted; once bought, the food came back in Snacks and no longer counted as a meal. Foods to buy are counted now, in the list and before Delete (`foodsIn`).
  (2) A new goal "A number of foods" started at "Any marked as a meal", which only the foods the app came with are: of the 8 foods of his own in Meals it counted 1. It starts at the first group; the old choice shows only for a goal that has it.
  (3) Only tracking, with a goal loosened: that goal turned off or deleted, its steps stayed in the day's score and the notice (this was on the Menu). They go with the goal.
  (4) An activity saved without a name was dropped, calories and all, without a word: the name is a required field now. (5) Weight, feet empty and inches filled in: saved as 10 inches tall, and the calorie target moved. Without feet the height is not known.
  Nothing wrong: exercise typed up to 9,000 (settles in 7 s or less on a busy PC). At 15,000, three times what the field allows, the check took 31 s once; left.
  Proof: headless Chromium with his foods, the same script on both builds: 5 wrong before, 0 now, no page errors. `names-check`, `body-sim`, `solver-check` OK; `press-check` seeds 101 and 102, 800 presses, clean. `CACHE_VERSION` v63. Not seen on his phone.
  Not looked at: the assistant, import, saving (done lately), and Variety, which is parked.

- **2026-12-25, free time: the backup holds the past days too** (the Menu's item). The export, the linked file and the copy on the PC held foods, goals and weigh-ins, but not the days behind the week,
  so a new phone or a wiped browser started the week empty. Now the last 60 days go along, with the date of "Start the week over". Only a browser without foods or without past days takes them, and a day of its own stays.
  A file from before still comes in. The line under "Keep a copy on my PC" names the past days. The server on the PC needed nothing.
  Proof: headless Chromium, made-up days, the PC played by a stand-in: a wiped browser with one day of its own, the PC copy brought back, and an export imported into an empty one: the same week, steps and calories.
  A browser in use kept its own days, a file with markup in its days drew none (12 checks). `names-check`, `body-sim`, `solver-check` OK, `press-check` seeds 91 and 92 clean. `CACHE_VERSION` v62.
  Not seen on his phone; 60 days are some 10 to 15 KB, on top of the 31 KB the copy is now.

- **2026-12-25, Check, security: who can reach his key and his food library** (first time here). Looked at: the copy on the PC, what comes in (library files, the PC's copy, the assistant), what the page may reach, the repo and its history.
  Mended: a library file with markup where a number belongs (a food's calories or most servings, a goal's limit, a weigh-in's date) was drawn as HTML, and could run a script beside the OpenAI key. A number that comes in is made
  a number now, and the page has a Content-Security-Policy: no script in drawn HTML runs, and it can reach OpenAI and the PC's copy only. How it works is in `CLAUDE.md`, What this is.
  Nothing wrong: the PC's copy refuses another site, a made-up host name, a call sent on for somebody else and one that does not say where it comes from (6 tries by hand, one more over Tailscale); it listens on this PC only, and is tailnet only.
  No key or weigh-ins found in the repo or its history (searched by pattern); the export does not hold the key.
  Proof: headless Chromium, each of 55 kinds of value in a made-up library poisoned in turn, the menu's dialogs, the food forms and the goal and group editors opened: 12 landed as HTML and 4 ran on the build before, 0 now, also as a list instead of a text.
  A request, an image and a beacon to a strange address: all three left before, none now. His own library passes unchanged; solver, slider, offline start and both allowed addresses work. `names-check`, `body-sim`, `solver-check` OK,
  `press-check` seeds 81 and 82 clean (its waiting used `eval`, which the page now refuses: mended). `CACHE_VERSION` v61, 6234747; the live page opens without a complaint. Not seen on his phone.
  Not looked at: the real assistant, and what a web page it reads could talk it into: at worst wrong numbers on his foods, and the PC keeps older copies.

- **2026-12-25, free time: a dialog left open overnight no longer mixes up days.** Weight stays open after Log. Opened again the next morning it still had yesterday's date and refused today's, so the new weigh-in was
  written over yesterday's without a word. It now stands on the new day; a weight already typed stays, with its date, and today can be chosen. In the same way, each made to happen first: "Does not fit today" could put a temporary
  food of yesterday on the new plate, where it cannot be seen; the food page, Pick activity and Compare went on with yesterday's numbers; Edit goal on Calories put yesterday's automatic target back.
  With the app open in two windows, saving in a dialog after the other had saved lost the change in Weight, and could overwrite or delete the wrong goal or group.
  A second fault, found by `press-check`: a food tapped while the check ran, landing on a plate just emptied, showed 0 calories at the top until the check was done. How it works is in `CLAUDE.md`, The screen.
  Proof: headless Chromium, built-in foods and made-up weigh-ins, 16 checks, 12 wrong on the build before, 0 now; the 0 at the top on the build before, right now. `names-check`, `body-sim`, `solver-check` OK.
  `press-check` lets days go by with a dialog open too now; seeds 71 and 72 clean, after one false alarm (it wanted steps on an empty plate, which is not loosened on purpose, on either build). `CACHE_VERSION` v60. Not seen on his phone.

- **2026-12-24, to-do 9acd: low health scores are red.** The colour of a card's number shared one line for red with the other goals, .08, which no health score ever reaches. For an average it is .20 now: the candy tier
  of the scoring anchors, and the same distance from the end as green (.80). Amber stays up to .45. Cards, the food sheet and Compare all use it.
  Proof: headless Chromium at his phone's size with his foods: .15, .18 and .20 red, .25 to .45 amber, .80 and up green; 6 of 35 foods are red for health, as for protein, fiber and sodium (5 to 8 for each goal). Cards and sheet looked at.
  `names-check`, `body-sim`, `solver-check` OK; `press-check` seeds 61 and 62 clean. `CACHE_VERSION` v59. Not seen on his phone.

- **2026-12-24, free time: the assistant never fails without a word, and late answers no longer save an old copy.** From reading the assistant, saving and the dialogs; each made to happen on the build before.
  (1) No signal, or a wrong key: the message was gone, and "again" told the assistant nothing. It is back in the field now, also after a visit to Setup, and "Failed to fetch" reads "No connection".
  (2) An answer without words (refused, cut short, failed, or six rounds of tools without an end) showed nothing at all; now one line says so. (3) With the app open in two windows, what came back late in the one left
  behind (the assistant's food, the plans of an empty plate, loosened goals) saved that window's old copy over a food and a weigh-in the other had just saved. A temporary food the assistant added just after midnight went to the day before.
  (4) Compare, opened while the check still runs, can end on a food that does not fit: Add to today loosened the goals without asking. It asks now, like a card.
  Proof: headless Chromium with his foods, 17 checks, 12 wrong on the build before, 0 now, no page errors; the chat looked at at his phone's size. The assistant was a stand-in, not the real one.
  `names-check`, `solver-check`, `body-sim` OK; `press-check` seed 51 clean, seed 52 one false alarm (a press on the choice already made; the check passes over it now), played again on a full PC, 133 presses, clean. `CACHE_VERSION` v58. Not seen on his phone.

- **2026-12-24, to-do e88a: a To buy list beside Archive.** ⋯ on a food, "Need to buy": it leaves the cards, the plans, Compare and the assistant, with Undo. "To buy N" stands beside Eaten today
  while there is something on it, and opens the list: Bought on each food (a second press puts it back), All bought. Rows stay where they are until it closes. Library keeps such foods among his foods, "to buy" under the name.
  Unlike Archive, a food eaten today keeps its calories when it goes on the list: that is when he runs out of it.
  Proof: headless Chromium at his phone's size with his foods, 24 checks, all right: eaten calories and plate kept, undo (a skip too), reload, plans, Compare, the list, all bought, undo all edits, archive, the next day and its history.
  `names-check`, `body-sim`, `solver-check` OK; `press-check` seed 41 clean. Seed 42 said "never settles" with five taps waiting: played again on purpose, each tap on a food that does not fit asks its own
  question and all are answered; the check said no to the first only. It now says no to each, and seed 42 is clean. `CACHE_VERSION` v57. Not seen on his phone.

- **2026-12-24, free time: a weigh-in without a date, and taps that wait** (the Menu's two "read, not tried"; both real, and a third beside them). (1) Weight, a weigh-in typed with the date cleared: Save and Enter dropped the
  number without a word, Log only jumped to the wrong field. The date is a required field now, so the browser says what is missing and the number stays. A weight out of range now gets the browser's words from Log too.
  (2) A food tapped twice while the check runs, that no longer fits when its turn comes: Cancel, and the dialog came straight back for the second tap. No to a food now drops its other taps; "Loosen and add" still takes both,
  and other foods behind it still land. (3) A temporary food deleted while its tap waited could leave the foods tapped after it hanging until the next press; one archived meanwhile was eaten all the same. Both are passed over now.
  Proof, headless Chromium with his foods and the real solver, 14 cases, the same script on both builds: 7 wrong before, 0 now, no page errors. The hanging tap depends on timing: seen in 1 of 2 runs on the build before.
  `names-check`, `solver-check`, `body-sim` OK; `press-check` seed 32 clean, seed 31 one lead that the build before does as well (Menu; the check passes over it now). `CACHE_VERSION` v56. Not seen on his phone.
  A false alarm of `press-check` on the way, seed 33, "480 eaten but the week holds 0": after a day ended early twice the next real day is an earlier date, and the food goes along to its plate. Played on both builds, nothing is lost
  and the days are the same; the check counts that plate now (seeds 33 and 34 clean).

- **2026-12-24, Check, simplify: the planner** (first time; the part that changed most). `docs/index.html` is 359 lines shorter and does the same. (1) The question to the worker was built in four places, now `dayQuestion()`.
  (2) Both searches made their own sorted foods, room per food, amounts and starting sums: `setUp()`. (3) Averages with a floor and with a ceiling were two copies of everything: one, with a sign. (4) The rough estimate had one
  loop three times and tried every number of servings, which can never matter (a second serving only takes room): one loop, one serving. (5) A plate was added up in five places: `addUp()` and `plateOf()`. `effGoalCal` is gone.
  Kept on purpose: the empty-day question sends no plate, because a waiting tap can fill it while that run starts.
  Proof: `solver-check` 1,500 days OK; the rough estimate old against new, 18,004 foods on 4,000 made-up days, none differs; both builds in headless Chromium, his foods, 8 past days, six states each with his goals and with
  cost and variety on: 6,670 values (screen, edges, +N, steps, history, weight log), none differs. `press-check` seeds 21 and 22, 644 presses, no faults; `body-sim`, `names-check` OK.
  Processor time on a very full PC, 12 days of his foods, two rounds: main check 313 to 297 ms, edges 858 to 680, +N 854 to 1,047; two more tries at the +N, one slower and one quicker, so not settled. Not measured on his phone.
  Not looked at yet by this check: the dialogs, the assistant, saving and the library file.

- **2026-12-24, free time: the coloured edges are there sooner, and fewer stay striped.** After each tap the planner works out what every food would rule out. It asked "do these two go together" once
  from each side, and threw away what each plan it found said about the other foods. Now each pair is asked once, a plan answers for every two foods in it, and the servings asked about are counted before
  the search starts, not when it comes to them (this also serves the check of what still fits).
  Proof: node, his foods, 26 made-up days, processor time: 3.7 s before, 1.0 now, all 392 counts the same; cut short on purpose after 16 ms it left 158 counts open and gave none wrong. The real app in headless
  Chrome, the same four taps twice on both builds, on a full PC: no count differs, but the build before ran out of time once in each run and left 10 edges striped; now none. `solver-check` (1,500 days), `body-sim`, `names-check` OK.
  `press-check`, two seeds, only 95 presses because the PC was full: two leads, neither from this change (Menu). A try with 99 foods, three times his list, did not finish on the full PC on either build: not measured. Not measured on his phone.

- **2026-12-24, free time: two faults found by gos of other apps, both true, both mended.** (1) An update of Meal Planner deleted the offline copy of every other app on the same web address (Tumble Trainer);
  it now deletes only its own old ones. Proof: headless Chromium, another app's copy and an old one of ours put there first: the build before kept neither, now the other app's stays, ours goes, and the app opens offline.
  Tumble Trainer's own worker already spares ours. `CACHE_VERSION` stays v53: no cached file changed. (2) The PC copy's server asked Tailscale who Matthew is with 8 s of patience and forgot the answer at each start, so on a
  full PC the phone was refused after a start (here the command took 5 and 16 s). It now asks at its start, beside the requests, with 60 s, and keeps the answer in `tools/pc-copy/data/tailnet.json`. Proof: a stand-in Tailscale
  that takes 12 s: the server before still refused the phone after 14 s; now it answers at once after a restart, and after 13 s on a first start ever. Another login, no login, another host and another site stay refused, and a changed
  owner is taken over. The real command filled the file. The server that runs since Dec 21 was left alone (it knows him already); the new code comes with the next start of Windows, with the file in place.
  `names-check`, `solver-check`, `body-sim` and `press-check` OK.

- **2026-12-24, free time: the planner no longer thinks for ever about a variety goal out of reach** (the Menu's item; real, and wider than it said). With variety on, the
  planner only looked at the food families of a finished plate, so when the goal could not be met it tried every plate there is. Both goals did it, "Different families" and "One family at most",
  and also the question for the fewest steps. It now sees at each food whether the calories left can still bring in enough families, or water down the one that is over its share.
  Variety is off on his phone, so he will not have met it; with it off the planner does what it did.
  Proof: node, his foods, made-up weeks with variety on: 24 of 203 days had a question over 3 s on the build before, none of 2,100 now (2.2 s of processor time for the
  slowest whole check, of a share of 10%, otherwise under 0.4); 347 answers both could give are the same. The real app in headless Chrome, 20 families asked for in a day: an empty plate still
  thinking after 12 s and each tap 4 to 9 s before, 0.2 to 0.5 now. `solver-check` has such a day in it now and fails on the build before; it, `body-sim`, `names-check` and `press-check` (two seeds) OK.

- **2026-12-24, free time: everything pressed at random, five small faults mended.** New: `python tools/press-check.py SEED`, a hidden browser that presses, types, lets days go by and reloads, and checks after
  each press for errors, odd words, a dialog too wide, anything not saved, a finished day that lost calories, and that the steps held are the fewest. About 5,000 presses with his foods and the
  built-in ones: saving, days, steps and reloads held up every time. Mended, all but the first two by trying odd combinations by hand after reading: (1) Add a goal: the unit typed after the kind was changed ran into
  an error (nothing lost). (2) Edit goal took any number of food families a week; 180 kept the planner busy for good (Menu). (3) Edit food saved a name of only spaces, a card without a name; the browser now asks for one, also for goals and
  groups, where Save did nothing. (4) A group that a goal counts could be deleted: the goal then read "At least 1 from cat-1798…" and no day could meet it. It says now which goal to change first. (5) Deleting a
  skipped food left its skip behind. Proof: each of (3) to (5) and a goal renamed to spaces made to happen on the build before, gone now; the seeds of (1) and (2) played again; `solver-check`, `body-sim` and `names-check` OK.
  Not a fault: an import without a food eaten today drops its calories from the plate (the servings stay, and count again if the food comes back). The assistant was a stand-in; files, export and the PC copy are not pressed. Not seen on his phone.

- **2026-12-24, free time: Goals, Library and the assistant were dead, and two forms changed what was not touched.** (1) The go before this one (63cc018) deleted `getCategoryName()`
  along with the old step searches; three places still called it. On the live app a press on Goals or Library and backup did nothing, and every message to the assistant failed. Its tests never opened those
  screens. New: `node tools/names-check.js` finds calls to functions that do not exist; it fails on that build and passes now. (2) In Weight, a weigh-in saved with Enter or Save instead of Log
  was taken for a change of settings: today's calorie target went straight to the new estimate, past its 20 a day and also after eating. It now does what Log does; another pace, height or age still
  jumps. (3) Edit food rounded a health score that is not a multiple of .05, whatever was edited. One of his foods has such a score.
  Proof, headless Chrome with his library as the PC holds it, live build beside the new one: the 7 dialogs of the menu by a real press (2 dead before, all open now), 11 more kinds opened by the code,
  what the assistant is told and its two tools (not the real assistant); all 33 foods, 11 goals, activities, groups and variety saved untouched stay the same (one food changed before); a weigh-in by Log,
  Enter and Save, before and after eating, and Save with nothing changed (4 of 9 wrong before, 0 now), no page errors. `node tools/solver-check.js` and `node tools/body-sim.js` OK. Not seen on his phone.

- **2026-12-24, free time: a loosened day holds the fewest steps, not nearly the fewest** (the Menu's "read, not tried"; it was real, and wider). The +N on a card was exact, but a stuck day,
  and the handing back of steps after a food was taken off, went goal by goal and could stop too high. Measured on the build before, 120 made-up days with his library: 58 of 849 loosened
  states held more steps than needed; after taking a food off 8 of 77, by 1 to 4 (10 held where 6 would do). The same five taps in headless Chrome (four foods on, one
  off again): score 5 on the build before, 3 now. One exact question (`askFewest`, the search behind the +N, asked of the day itself) replaces the two searches and the rough estimate
  behind the dialog; 345 lines fewer in the app. A food tapped before its number is known now shows the dialog with a dimmed button until it is, instead of a guess.
  Proof: `node tools/solver-check.js` now also checks the fewest steps of the day against every possible day (1,500 days, nothing wrong) and that the steps given are enough. Headless Chrome with his
  library: far too much eaten, Restore three times quickly, a reload, food off, exercise, 14 skips, a temporary food deleted and undone, a dialog cancelled, three taps at once: every day settled, no errors.
  `node tools/body-sim.js` OK. Speed of the one question, 1,600 made-up plates tried: usually 1 to 2 ms, 0.13 s at the most, 0.4 with a calorie window of 5. Not measured on his phone.
  A dead end on the way: one serving past a food's own limit never comes to the dialog (it goes straight in), so nothing is needed for it there.

- **2026-12-24, Check, speed: a tap, a day that is stuck, opening the app.** Measured in headless Chrome with his library, the page slowed 4 times to stand in for a phone, on a busy PC.
  (1) Every tap held the page for 0.6 to 0.9 s before anything showed, now about 0.05: the rough estimate behind the cards rebuilt the food list some 3,300 times.
  Typing exercise held it 2 to 4.6 s, now 0.1. (2) On a weak signal the app waited for the network although it is kept on the phone: with a server that takes 6 s it opened after 6.2 s,
  now after 1.6. The update is kept and opens the next time; on a good signal it still comes at once. (3) Loosening a day that is too full started a new worker for each of its 15 to 35 questions,
  16.5 ms each of which 0.3 were the answer; one worker now stays for all. With food eaten the plans of an empty plate are no longer worked out: the loosening and the +N waited
  for them. One such day, not slowed: 2 s before, 0.3 to 0.4 now. (4) At launch the bars' sweep started twice (the Menu's item), now once.
  Found on the way, a fault: Restore on a day that had been loosened by itself left "Loosening goals so today can still finish…" up for good with nothing happening. Made to happen on the
  build before with the real button; now the day is loosened again, three times out of three.
  Proof: the build before beside the new one in the same browser, 47 states over the session, the last 5 on the final code (taps, too much, exercise, skips, three taps at once, both ways through the dialog, take off, Restore, empty):
  the same foods, steps, bars and +N in 45; one compared a finished with an unfinished day (played again: the same steps), in one a bar was still striped because its time was up, which two
  copies of one build do as well. `node tools/solver-check.js` and `node tools/body-sim.js` OK; opening with an update, a slow, a failing and no network, no errors.
  Once a step of the comparison did not come back for 46 s, on the new build; the same steps again, on two pages, never paused over 1.3 s (an empty page beside them 0.8). Taken for the full PC, not proven.
  Not a problem: over 124,000 yes or no questions on 29,000 made-up days took 126 ms at the most, the +N run 1 s at the most on 603. Not measured on his phone.

- **2026-12-24, free time: the planner against every possible day.** New: `node tools/solver-check.js`. It makes up small days and lists every plate that can still come of
  each, then compares the worker's answers with the list; until now they had only been compared with older builds of themselves. It found three faults, all mended:
  (1) only the first goal of the kind "A number of foods" counted. With Meals on, a second one (4 snacks a day, say) was shown but never planned for.
  He has only Meals today, so this never touched him. (2) A plate exactly at a limit could count as over it, because decimals add up a hair off
  (11.6 read as 11.600000000000001): a food that fits shown as not fitting, or a +N one too high. The line on the screen already allowed for it, the planner did not. It can
  happen with his foods, half of whose amounts have decimals; not known that it did. (3) The rough estimate, shown while the exact check runs, forgot a food eaten and then skipped.
  Proof: 3,000 made-up days, about 13,500 foods, nothing wrong; the build before fails on the same days (of 1,500: 54 wrong on whether the day can finish, 162 wrong
  +N of 2,929; without a second count goal still 44 and 34). Those days are aimed at the limits, so real ones are hit far less often. Headless Chrome with his library and a second count
  goal added through the dialog: following the cards ended the day with 1 of 4 snacks on the build before, 4 of 4 and "all goals met" now, no errors. `node tools/body-sim.js` OK.
  Not covered by the check: the loosening searches (`relaxNeededFor`, `searchJointRelax`, `autoUnrelax`). Not seen on his phone.

- **2026-12-24, free time: the assistant changes the right food** (the Menu's two "read, not tried"; both were real). Asked to change a food, it looked through the archived
  ones too and took the first name that fitted, then said it was done. Made to happen on the build before: an archived food changed in place of the listed one, by the
  same name or a part of it; one of two half-fitting foods changed by guess; and "chili, 400 cal. No, 450" with a kept Chili in the library changed the kept one for good.
  Now archived foods are out of its reach, a name that fits two changes neither and is reported, and a second food of one name reads "Chili (temp 2)" to the assistant.
  None of his foods share a name or hold another's today, so nothing of his is known to be wrong. Also `sw.js`: a file not in the cache yet never got there (0 of 5, now 5 of 5);
  all the app needs was kept already.
  Proof, headless Chrome: 8 of 10 checks on the tools fail on the build before, all 10 pass now, one of them every listed food of his library changed in one call, each its own;
  a whole chat with a stand-in for OpenAI's server (add, then correct) changes today's food and leaves the kept one. `node tools/body-sim.js` OK. Not tried with the real assistant.

- **2026-12-24, free time: what still fits is asked, not counted.** The check behind the cards counted plans up to a million and, when it hit that, put the cards on the rough
  estimate. It now asks for each food whether one finished day holds it (`coverage()`, which the bars already used), and the relax searches ask one yes or no.
  **On his real days the cards were already right:** 116 days as the app settles them, his library of 2026-12-23, never hit the million. It took random steps held to get
  there: 2 of 159 such days had one card wrong. With the 27 built-in foods 30 of 47 settled days ended on the estimate, no card wrong.
  Speed, node on a busy PC, his library, 354 settled days: 43 ms a check on average against 82, the slowest tenth from about 250 to 80, the middle one the same (12 ms against 12); the
  loosening search 22 ms against 50. In the browser the wait after a tap is about as long as before (the bars' sweep and starting the workers are most of it). Not measured on his phone.
  Counting the first 2,000 or 20,000 plans and then asking was tried: no better, more code.
  Proof: 98 random days (steps, skips, plates too full) against the old count without its limit, no answer different on the 96 it could finish in 6 s; headless Chrome with his library, the old
  build beside the new, 11 states (taps, loosened, taken off, both ways to the dialog, far too much, skips, exercise, reload): the same cards, bars, steps and buttons, no errors; a cut-off
  answer saved by the old build is worked out anew. `node tools/body-sim.js` OK. Leads to: the bars' sweep is now the longest wait, up to 6 s on a hard day.

- **2026-12-23, free time: `node tools/body-sim.js` takes 7 s, not 95** (the Menu's item; both timed on a busy PC, one run each). Nearly all of the time went to
  working out the same dates again, millions of times; the simulator remembers them now. No worker threads: not needed any more. Only the
  simulator's own `addDays` changed, not the app. Proof: every line it prints is the same as before, OK at the end.

- **2026-12-23, free time: three ways to lose saved data, mended** (the Menu's three from the bug check).
  (1) A linked library file on the PC: an edit made in the second before the page closed was gone, because the older file was loaded over it at the next
  launch. The file's own time now tells whether anybody else wrote it; if not, the browser's copy wins. (2) Opening a file that is no
  library wrote the library over it; it is refused now, like Import does. (3) An error page of GitHub's was shown and kept as the app,
  also offline afterwards; the cached app opens instead. Found on the way: what another browser had put in the file lived in memory only until the next
  change here, and Open library file hid the banner that asks for the permission to write. How it works is in `CLAUDE.md`, Persistence.
  Proof, headless Chrome with real browser files (made-up foods, a stand-in for the file picker and for a refused permission): 27 checks on the file (closed at
  once after an add, a delete and a weigh-in, another browser's change, two windows, storage full, storage cleared, permission lapsed, import) and
  9 on the service worker (503, 404, offline after, an update still arrives) all pass; the build before fails 11 of the 27 and 5 of the first 6 of the 9.
  `node tools/body-sim.js` OK. Not tried with a file on his disk.

- **2026-12-23, by a go of the Go page (its to-do 3d67): To-dos is out of the menu.** His ask: one list for all apps, on the Go page (PC and phone), and the old to-do page with its server is gone.
  The menu's rows are all buttons now. Proof: headless Chrome, the menu opens with its other ten rows and no error.

- **2026-12-23: to-do 4f30, the dialogs in the look of the page. The design refresh is finished.** All dialogs drawn anew with one set of parts
  (`CLAUDE.md`, The screen): fields and buttons 40 px or more where most were 20 to 30, Save and Close always in view (the library is 33 foods
  long and Close was under the last), the menu's names, no icons, no hover texts. Edit food is 2 fields wide, 697 px high against 789 with bigger fields.
  Compare shows every number of the card, side by side. Delete moved into Edit for goals and groups; deleting a kept food, a weigh-in or the edits of
  a built-in food now asks first. The weight chart is drawn at the dialog's width, so its type is readable at 360 px (it shrank to 7 px).
  Also: a new goal can no longer be a Range (always judged by calories), and the page shrinks when the phone's keyboard opens, so Save stays above it.
  Proof, headless Chrome with his library of today and the real solver: 24 dialogs at 360 and 412 px, nothing cut off, nothing to tap under 40 px; 127 checks that
  use every button and field and read back what was saved, the +N on card, button and score included; names with HTML in them, 31 screens, none ran;
  `node tools/body-sim.js` OK. Two more checks expected a fiber and fat goal's unused stand-in number to stay as it was; saving refreshes it, as before.
  The keyboard was only imitated by a low window (460 px); not seen on his phone.

- **2026-12-23: Check, bugs: the one page screen and everything that saves.** Five mended, each made to happen on the old build first:
  (1) the app open twice (installed and in a tab): a save in one put its old copy over the other's, so a new food and a weigh-in were gone, and at midnight
  a whole day read 0 calories; (2) a full storage dropped every save without a word; (3) a tap while the check ran was dropped (three foods tapped at once, one
  landed); (4) a date that came by twice (day ended early twice, clock back over midnight) lost its second slate, the whole real day after a double
  End the day; (5) a connection cut after the assistant had added a food left the chat refusing every message. How each works now is in `CLAUDE.md`.
  Proof, headless Chrome with his library of 2026-12-19 and the real solver: the same five cases on the edit keep everything; 18 more checks (two windows
  come to rest and agree on a day that needs steps, storage cleared under an open window, midnight while full, taps behind a dialog, Reset, every menu
  dialog, sheet, exercise, sleep and undo at 360 and 412 px, no page errors); `node tools/body-sim.js` OK. The assistant was a stand-in that refuses as
  OpenAI's server does, not the real one. Not seen on his phone. What else was found is on the Menu.
  Also d3b3: his answer was that it seems to work, and the PC holds a copy of the same day.

- **2026-12-23 — to-do 4f30, the app has the one page look he chose.** Three planned steps in one, since the try-out's code carried all of them: the
  screen, the sheet behind ⋯, and exercise, sleep and week in their new places. Foods start 291 px down with two foods eaten (the old
  top took 45% of the screen), every goal's number is on every card, and what only a hover showed is now said in words.
  Added to the try-out: a tab folds as before, foods of a deleted tab show under Other, the 🗑 on a temporary card, a tap on a skipped food says so,
  two cards a row at 360 px, the weekly lines when cost or variety is on. Fixed on the way: a dialog open while the solver answered could leave
  "Loosening goals" standing after it closed.
  Proof, headless Chrome with his library of 2026-12-19 and the real solver: on six days (empty, two foods, skips with exercise, far too much,
  steps held, tracking) the old and the new page give the same 37 foods, fits, +N, edge colours and steps; 61 checks, at 412 and on the final build at 360 px, that use every
  button, field and menu item and read them back after a reload; layout at 360, 412 and 1280 px; an empty phone. Not seen on his phone.
  Also b5f6 (what is a skip): the question is moot, Skip today is now a button with words. Leads to: the dialogs, the last step.

- **2026-12-22 — to-do 5ca8, temporary foods are marked and go in one tap.** A purple TEMP follows the name on the card, on the plate
  and in ✎ Edit; the card's ✕ is a red 🗑 on such a food. It deletes at once, servings and skip with it, and a bar offers Undo for 8 s.
  Edit has Delete only (Archive did the same thing there). The three try-outs show the mark, with Delete in the sheet behind ⋯.
  Proof, headless Chrome with his library file and the real solver at 360, 412 and 1200 px, 28 checks each: foods added through the form,
  mark and bin on exactly the temporary ones, delete from the card and from Edit, the saved day follows, undo gives back the identical
  day (servings, skip, order, steps), undo after the day has changed does nothing, permanent foods archive and delete as before.
  Found on the way: the bin was dimmed away on a card that no longer fits. Not seen on the phone.

- **2026-12-22 — to-do e0eb, the goals follow his weight and the day's calories after all.** His answer to the entry on 6b89
  below: worth doing even if stricter, a few steps a day is normal. Protein is 1.5 g per kg of the weight the day started with,
  fiber 14 g and saturated fat 11 g per 1,000 cal of target plus exercise, sodium at most 2,300 mg; how it works is in `CLAUDE.md`,
  Core model. ⚙ Goals, Edit has "Goes by" (one number, body weight, the day's calories) for any minimum or maximum. Up to 3 steps now
  reads green, 4 to 6 amber, 7 on red, and the banner under the header is grey up to 3. Why 3: 72 random unplanned plates of his foods
  need 4.2 steps on average with the new goals, 3.5 with the old (81 plates), nearly all sodium, then protein.
  Proof, headless Chrome with his library of 2026-12-19 and the real solver: on an empty plate 33, 33, 31 and 29 of 37 foods fit
  with 0, 300, 500 and 800 cal of exercise (old: 34, 37, 34, 32); every +N on a card has a finished day behind it, and tapping one
  gives that score; 6 plates left half eaten by the old build settle to a day that can finish; a weigh-in after eating leaves protein alone
  until the next day; old saved goals and old library files move over once, a number he types later stays; a past day is judged by its own
  calories; the dialog at 360 and 412 px. `node tools/body-sim.js` still OK. Not seen on the phone.

- **2026-12-21 — to-do 6b89, should goals follow weight or today's calories? Answered; nothing changed in the app.**
  By nutrient: protein goes by body weight (1.2 to 1.6 g per kg, the 2025-2030 US guidelines); fiber (14 g per 1,000 cal)
  and saturated fat (under 10%) go by calories; sodium is one number for every adult (2,300 mg, National Academies 2019);
  health is already an average over calories. Tried with the real solver (the `restrict` sweep on an empty plate, headless
  Chrome, his library copy of 2026-12-19, every sweep complete), fixed goals against fiber and saturated fat scaled by today's
  calories: the same 34 of 37 foods fit with 0, 300 and 500 cal of exercise; at 800 it is 32 fixed, 34 scaled. Dead end
  for that reason: goals that move with the day would buy nearly nothing and shift under food already eaten. His own numbers
  against the guidelines are in the answer on the to-do, not here (the repo is public); two are a little loose, his to change
  in ⚙ Goals. Worth another look only if he often burns 800 or more, or his weight moves by 20 lb.

- **2026-12-21 — to-do d3b3, his answer was an error: "Only the meal planner is answered".** Nothing was broken. He
  had run `setup.cmd` (the server is up since 21:11, the Tailscale port and the Startup shortcut are there) and most likely opened
  the link it prints: any address but `/status` refused a plain visit in JSON. The box in the app is not ticked yet, or
  did not get through: the PC has been sent nothing. Such a visit now gets a page saying the PC side works, when the last
  copy came, or what to tap on the phone. Second find: Chrome asks before the app may reach a Tailscale address, and a refused
  prompt read as "The PC did not answer"; the line under the box now says Chrome is blocking it and where to allow it.
  Proof, headless Chrome 159: the live app on its real address reads the live server once the permission is given
  (read only, nothing was sent) and is stopped without it; the edited `setPcCopy` there names the block, and says the old line when the PC is
  away; the edited server on a test port shows the page before and after a copy with none of the library in it, and still
  refuses a visit that is not a browser's, another host name and another login. **The page is not live yet:** the server on his
  PC was started by him, so it was left running and has the old code until Windows next restarts. Not seen: the tick on the phone
  itself, asked again on the to-do.

- **2026-12-21 — free time, a name could run code (the Menu's first item; fixed).** Food names on the
  card and eaten chip, goal names in the stats row, cards and Compare, units everywhere and the tab
  name in ⚙ Goals were put into the page as HTML. All go through `esc()` now (20 lines). Proof,
  headless Chrome: names, units, a tab and a preset holding an `<img onerror>` and a quote, then 37
  screens drawn (every dialog, each goal's form, the loosen dialog, Compare, the assistant's log, a
  relaxed day, tracking). HEAD: planted elements on all 37, their code ran 101 times; the edit:
  none, 0 times, and the name reads exactly as typed. With his library, 33 screens are the same HTML
  on both builds. With the real solver, a food named that way by `aiExecTool` is tapped, eaten,
  removed and still there after a reload; `design.html` was already safe. Left alone: ids and
  numbers from an imported library file are still drawn raw, which only a file made for the purpose
  could use.

- **2026-12-21 — to-do 4f30, step 1 of the design refresh: three try-outs to choose from.** What is wrong today, seen at
  412 px with his library: the top (goals, exercise, week, sort) takes 45% of the screen before the first food, six of the nine
  buttons are off its right edge, an eaten card cuts off its own skip button, and fiber, saturated fat and sodium are on no
  card. `docs/design.html` is described under **Projects**; the app itself gained only the 🎨 New looks button. Proof,
  headless Chrome with his library: 32 checks (the foods that do not fit and their +N equal the app's on three plates; tap,
  loosen, undo, exercise, sleep, skip, edit, sort, filters, every menu dialog, End day; after all of it localStorage is byte for
  byte what it was, no request to the PC copy even with it switched on, no errors), looked at in 360, 412 and 1280 px and
  with no library. Found on the way: `sw.js` kept any page of the site as the offline copy of the app, so opening the
  try-outs would have replaced it; it now keeps only the app (offline after a visit: the old worker shows the try-out page, the new one the app,
  also when it arrives by update). Not seen on a real phone. Leads to: his choice.

- **2026-12-21 — to-dos d3b3, 779e and ad09: the copy on the PC, and his other answers.**
  d3b3 (he approved the proposal): 📚 Library has "Keep a copy on my PC", off until ticked,
  and `tools/pc-copy/serve.py` receives it; how it behaves is in `CLAUDE.md`, Persistence.
  **Not switched on:** adding a program to Windows' startup and opening the Tailscale port are
  lasting changes to his PC, so `setup.cmd` does both and he runs it; the to-do is asked, not
  done. Proof: 22 checks in headless Chrome, the built page against the real server on test
  ports with a copy of his library (no request while off; PC away, back, next launch, page left at
  once; the copy equals the export; a blank phone gets foods, goals and weigh-ins back plus
  one typed before; a phone with foods is never overwritten), 21 on the server (other
  origins, logins and host names refused, bad bodies refused, older copies kept), and
  `setup.cmd` run in a scratch folder with the Tailscale line and the Startup folder swapped
  out. Not proven: the real path from the phone, where Chrome may ask to allow local network
  access. 779e: the sleep snack is 200; a saved 300 becomes 200 once. ad09: the first
  automatic target looks good to him, nothing to do. Also the Menu's import bug: a library
  loaded with the automatic goal on no longer brings its old calorie target
  (`applyLibrary` ends with `applyAutoGoal()`). b5f6: he did not know what a skip is, so the
  long-press question is asked again on the to-do in plain words.
  `node tools/body-sim.js` still OK.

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
