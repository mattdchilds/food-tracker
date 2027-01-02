# GO.md: the /go journal

Written by `/go` sessions (`.claude/skills/go/SKILL.md`). Matthew's own queue is the phone inbox (`python I:/todo-inbox/todo.py`).
Every go reads most of this. Past ten entries, fold the oldest into **In short** (what still binds, or saves a next go time) and take them out: git keeps the story.

## For Matthew

What waits on your eyes or a decision. Delete an entry once answered.

None now.

## Projects

None now.

## Menu

Candidate free-time work, one line each.

- [low] **A photo already on the phone cannot be sent to the assistant.** By design, 2026-12-28: the camera button opens the camera only, so a screenshot of a menu stays out (the PC takes any picture). A long press, or Android's own choice between both: he would see it, a proposal.
- [low] **White words on the blue buttons are a little faint.** Measured 2026-12-28: a contrast of 3.2, and 4.5 is what small text wants (Save, Log, Send). A darker blue behind them: he would see it, a proposal.
- [low] **The list of orders above the foods is small for a finger.** Measured 2026-12-28: 32 pixels high, and just under it a miss adds a food. Taller, it moves the first cards down: a proposal.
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

## Done and dead ends

Newest first: date, item, what came of it. Older than these: **In short**, below.

- **2027-01-02, his to-do 4bd9: "Add to today" in the chat, under a food the assistant added.** `CACHE_VERSION` v139 (4afeac7).
  It is a tap on the food's card: it waits while the planner checks ("Adding…"), a food that does not fit asks as always, and after that question the chat is back with what was being typed. Then it reads "Add one more" with the number in today.
  Not under a food he said he ate (in today already), nor one skipped, archived or deleted since. Two foods can be added one after the other without leaving the chat.
  By choice: steps are now worked out while the chat is open too, or a day that is stuck would answer the button wrongly. A tap on a card that still waits asks nothing over the chat, as before.
  Proof: `added_in_chat` in `press-check`; looked at on 412 x 840 and 1,600 x 900. `all-check` 14743: 16 of 17 clean. The other, `check` 14744, had 2 wrong (which two was cut off its print); four runs of it after that: three clean, one with
  "taps that wait here, the day ended in the other window" wrong. That one also goes wrong in v138 when three run at once: two windows saving at almost the same time, the known limit. No chat is open there.
  No Codex review: its plan had no hours left. Not covered: his phone, the real Claude with the new half sentence in its prompt.

- **2027-01-02, Check, bugs: the phone's keyboard open in every form, and the long press.** `CACHE_VERSION` v138 (d1b0b37).
  Each field of each form, the exercise field too, tapped and then the window cut to what a keyboard leaves, at three phone sizes: nothing lay over the field in any of them, and the keyboard's Go key does what Save does.
  **One small fault, mended:** with 420 pixels or less to see (split screen with the keyboard open, a small phone) a chat that grew, or a photo, pushed the field he types in below the screen's edge: the rule of v126 that the chat gives way stopped there. It holds at every height now.
  With a photo and 300 or less the dialog slides by up to 63 pixels, the field stays in view. On his phone at its usual size nothing differs.
  The long press: no way found to make one in a hidden browser (held, and Chrome's own gesture), so read only.
  The last two versions, which went out without a review, read line by line: nothing found.
  A trap: messages made up for the chat need `role` `assistant` and `content`, else the chat stays empty and every trial of it passes.
  Proof: `press-check` types in every form with the keyboard open; it finds this fault on v137 and the one of v126 on v125. `all-check` 90210: all 17 clean. No Codex review: its plan had no hours left.
  Not covered: his phone and its real keyboard.

- **2027-01-02, Check, bugs: the phone's screen with real touch** (never tried before: `press-check` clicks by script, the PC's window had the real mouse). `CACHE_VERSION` v137 (c2fb66e).
  Taps, swipes and holds sent to a hidden browser of the phone's size as a finger makes them, over the cards, the dialogs and the sliders. **Two faults, mended:**
  a scroll of a food form that began on a slider changed its number: the form scrolled, and health went from 0.65 to 0.15; Save kept that. It goes back now once the touch turns out a scroll. A tap or a drag sideways still sets it.
  A swipe in a dialog with nothing more to scroll, or beside it, moved the page behind by as much. At the top of the page that same pull is what makes Chrome load the app anew (read, not seen: a hidden browser has no such pull), and what was typed would be gone.
  His data: 76 foods in nine daily copies (12-23 to today), no health score differs between them.
  Proof: `real_touch` in `press-check`: 11 faults on v136, none now. `all-check` 36560: all 17 clean. No Codex review: its plan had no hours left.
  Not covered: his phone; the long press (the hidden browser makes a tap of it), the pull itself, the keyboard coming up.

- **2027-01-02, Check, bugs: the assistant's answers coming in while food is tapped** (never tried before: `press-check` had it use two of its tools, `ai-check` leaves the planner out). `CACHE_VERSION` v136.
  Seven runs of random presses with the assistant using every tool, its answers late: some 190 answers among 2,800 presses, nothing wrong with the day after any of them.
  **One fault, found in the code and played with the real mouse, mended:** a food that does not fit asks "Loosen and add", and an answer that came just then, a weigh-in too, closed the question. The tap was lost without a word, and the next press met what lay behind.
  Another device or window changing the same day did the same. The question stays now, works its steps out again, and adds the food by itself if it fits by then. After midnight it closes, as before.
  Left: the assistant changing only the numbers of a food leaves an open question as it was; the steps settle right after the press.
  Proof: played with five of its tools before (four lost the tap) and after (none); `asked_anew` in `press-check` plays four ways the day can change. `all-check` 55600: all 17 clean. No Codex review: its plan had no hours left.
  Not covered: his phone.

- **2027-01-02, Check, bugs: phone and PC in two time zones** (never tried before). `CACHE_VERSION` v135.
  Some 50 made-up trips, each of 90 to 110 steps: the phone in five zones from Honolulu to Tokyo, the PC at home, food, exercise, skips, weigh-ins, days ended early, no network; each food had to be there once.
  **Three faults, mended, all where a date comes by twice** (a flight west over midnight, a day ended twice) and its plate goes back to the real date:
  the other device kept the first plate's calories for Weight; a plate that one device moved back while the other ended that later day counted on both dates; one that both moved back, out of reach of each other, counted twice.
  The second needs a snack after midnight, a flight west and a day without the PC. None of his 59 past days has come by twice, so nothing of his is wrong.
  Proof: `a_date_twice` in `pc-copy/check.py`, all three wrong on v134, right now; the trips that failed, and nine new ones: each food once. `all-check` 51350: 16 of 17 clean.
  The other, `file`, was this change's own fault (a linked file has no day, and the join stopped there), mended; then `file`, `check` and `both` 51352, names: clean, the rest not run again.
  Codex: two finds. True, played before and after, mended: the same food eaten again on the later date hid that both had moved the plate. After it `file`, `check`, `both` 51360, `names`: clean.
  The other, left: both devices Reset, then each logs the same food, counts one. So it does on any day two devices are apart (a serving both take off is one).
  Left, by the rule that an idle device moves nobody: two empty plates may stand on two dates until something is eaten. `times` of a past day may differ by one between devices, which nobody sees.
  Not covered: his phone.

- **2027-01-02, Check, bugs: the PC's window with the real mouse and real keys** (cards and table). `CACHE_VERSION` v134.
  Some 150 presses a run, three runs: cards, + and −, heads, folds, names typed and Enter, a press held while the page draws; each had to reach its own food, once.
  **One fault, on the phone too, mended:** a dialog closed by a press beside it left the whole window deaf for 0.4 s, and each press lost in that time began it anew. The guard against a quick second press took "the same place" for all that lay behind the dialog.
  Lost on v133: 19 presses in three runs; after the mend none. Close, and the same spot pressed twice, are guarded as before.
  **A small one beside it, mended:** with Shift+Tab the ⋯ and a group's name could have the focus under the bar at the top or the table's head (13 of 87 stops at 1,100 x 700, now none).
  Left: on a narrow window To buy and the library banner's buttons still do that; the phone has no Tab. Quick − presses: once a food is gone, the next one moves under the finger and that press is not counted, by design.
  Proof: `press-check` plays both with the real mouse (4 faults on v133, none now). `all-check` 77080: 16 of 17 clean. The other, `press` 77080 (never settles), had typed 99,999 of exercise: the known limit below. `--only press,names` 77090 after it: clean. Codex: nothing found.
  Not covered: his phone.

- **2027-01-02, his to-do 1a27: the assistant says it once, and shorter** (he approved all five points). `CACHE_VERSION` v133.
  The patch kept in `I:/go/data/shown/meals-design-20270102/` went in as it was; what it changes stands in the design entry below.
  Proof: played at 412 x 840 and 1,600 x 900, with five answers of the real Claude (a Big Mac, a food beside one that does not exist, dinner): one to three sentences or three ideas, and no number the app's own line has.
  A long answer starts at its first line, an Undo moves the chat by 0 pixels, the dots move, Setup opens. `all-check` 71200: all 17 clean. Codex: nothing found.
  Not covered: his phone and its keyboard, the new words with OpenAI.

- **2027-01-02, Check, bugs: a skipped day taken back, with "Only tracking" on before** (from the Menu). `CACHE_VERSION` v132.
  Played on v131 with four of his foods eaten twice: planning was on again, and the day loosened by 186 steps by itself. `S.skipDay` remembers it now (`'track'`), over a reload too.
  Found beside it, in the same lines: skipped on one device while the other pressed "Plan again", the day came out skipped and planned at once, with the other's steps if that one was last. A skip wins now (`joinDocs`).
  Left: steps held when "Only tracking" began are let go by a skip and do not come back with it; "Plan again" works them out anew.
  Proof: both played before and after. `press-check`, `both-check` and `pc-copy/check.py` hold the app to it. `all-check` 98100: all 17 clean.
  Codex: one find, true, played with two windows before and after, mended: "Plan again" pressed within 100 ms of a skip in the other window planned the skipped day. After that `--only` press, both, names 98200: all 5 clean; the rest not run again.
  Not covered: his phone.

- **2027-01-02, Check, bugs: every Undo, with something else done in between.** `CACHE_VERSION` v131.
  17 things that can be taken back (delete, archive, to buy, skip, sleep, the assistant's own), each with 12 things between (a meal, exercise, a weigh-in, a second window, midnight, Reset ...), his foods, a made-up day;
  after the Undo the day had to be the one without either. Three faults, mended: each Undo put the food at the front of the plate, as if eaten last; Archive pressed in Edit of a food already archived, then Undo, brought it out among the cards;
  a temporary food deleted, today skipped, then Undo: the skipped day held loosened goals again.
  Left, by the rule "if it is still that day": Undo after midnight or End the day brings the food back, not what was eaten of it the day before; Undo after Reset puts its servings on the emptied day.
  Proof: the same played again: only those two rules still differ. `plan-check` and `press-check` play the three. `all-check` 41300: 16 of 17 clean.
  The other, `press` 41300 ("13 steps held, 10 would do", and not after a reload), was the check's own fault, mended: the last tap that had waited opened its dialog just then, and with one open the steps wait by rule.
  The mend of 49301 (security, below) had taken it for a redraw that came late; its wait is gone again. Found by asking the page which dialog stood open.
  Codex: one find, true, mended: a food tapped again between the two had moved, and took the one brought back along to the front. After that `--only` press, plan, ai, check, names: clean; the rest not run again.
  Not covered: his phone; Undo on two devices beyond what `pc-copy/check.py` plays.

## In short

What the entries before those say that still counts. The whole story: `git show 073bc19:GO.md`. The quick second press and the day counted twice (v85): `git show ed0d279:GO.md`; old once more after an update (v86): `git show b390124:GO.md`; no copy from the phone since Dec 25, neither the PC's fault nor the app's (v87): `git show 779b5e5:GO.md`; the year of the weight estimate (v88): `git show ef845e8:GO.md`; Weight and the styles tidied (v89): `git show 4132b02:GO.md`; the food form that refused what the assistant had given (v90): `git show b02a892:GO.md`; an import that wiped what another window had saved (v91): `git show 49d77ce:GO.md`; the screens never looked at and the press under the ⋯ (v92): `git show 7b6580f:GO.md`; two browsers on one library file (v93): `git show d9013f2:GO.md`; Compare while only tracking, a food put away on one device and eaten on the other (v94): `git show 867c235:GO.md`; the planner with more foods (v95): `git show 732db96:GO.md`; days with cost and variety on, played with made-up families and prices only (v96): `git show 451a887:GO.md`; the app blank on a weak signal, and `open-check` (v97): `git show 8bef574:GO.md`; the assistant stuck on a stalled connection (v98): `git show b1cb444:GO.md`; a goal by weight or calories set to 0 (v99): `git show 1a9903f:GO.md`; goals typed into the dialog, small ones loosened by a tenth (v100): `git show f822c86:GO.md`; dialogs slowed by switching the page behind them off (v101): `git show 07d26cc:GO.md`; the assistant changing Iced coffee when told Coffee (v102; and run `open-check` by itself, it timed out beside two others): `git show 50254c7:GO.md`; long names, small and wide screens, the exercise field that cut its number (v103): `git show 63e65ab:GO.md`; photos for the assistant, how they were tried, and that Android may close the app while the camera is open (v104): `git show a9e7876:GO.md`. Phone and PC sharing by themselves, `data/aside/`, the dot on the menu button (v105), and a day ended early that wiped or ended the other device's (v106): `git show a8c6537:GO.md`. Missing numbers told to the assistant as 0 (v107), and what changes under an open dialog (v108): `git show 1011a6d:GO.md`. Save in Weight and Edit goal that undid the other device's change, and four small leads (v109): `git show d5ff1cc:GO.md`. His real past days, read on 12-28, none counted twice; the log keeps a day's calories as counted then, so it may differ from today's numbers: `git show 6c5cd29:GO.md`. The four small surprises of 0d04, dashes to Import asking first (v110), and that two windows saving within some 20 ms lose one of the two saves: `git show dea8efd:GO.md`. Larger letters on the phone, up to 150%: nothing to mend, and how it was tried: `git show 2ba042c:GO.md`. A health score put at 0.50 by hand, a failed message with the next one begun, a goal's number for new foods below 0 (v111): `git show 7bcd17b:GO.md`. A food without a number sorted and coloured as if it had 0 (v112): `git show 4840a78:GO.md`. New Year and both clock changes, the app left open for days, odd numbers in the forms: no fault, and how each was tried: `git show dd7bf34:GO.md`. What the assistant sends held against OpenAI's guide, `strict: false` and the words of a search (v113): `git show 226f44e:GO.md`. The assistant through Claude on the PC, his ask, and how it was tried for real (v114): `git show ff36eab:GO.md`. Claude on the PC looked at for security: what it reaches, and an answer without a number that spoiled the shared copy (v115): `git show 250cb2a:GO.md`. A score that differed on phone and PC for a day that was over (v116): `git show 209984e:GO.md`. Save in Edit food that moved a food whose group was gone (v117), and goals, groups and the rest on three devices at once, no fault: `git show 1b84921:GO.md`. The sharing, the server and the assistant tidied (v118): `git show a626f95:GO.md`. Strangers in Goals, groups, the library and activities, and the patch that became v121: `git show 88fefec:GO.md`. Import of an older copy from the PC brings foods and goals back, not weigh-ins or past days, tried with his five copies: `git show ad5e707:GO.md`. The assistant asked 24 everyday things for real, and a food saved for good that stood there twice (v119); `all-check` and how it was tried; the numbers of ten foods he eats held against their labels, all right but Amy's chili, which mixes two servings (a next look need not repeat them, the table is in `I:/go/data/shown/meals-numbers-20261230/numbers.md`): `git show a99d4ec:GO.md`. Speed of v119 beside v104, and with a made-up year of data: nothing slower, a tap's wait 14 to 19 ms then (8 to 12 today), and how it was measured: `git show 5c437bd:GO.md`. The assistant does what he says he did (c315, v120), what it does by choice, and how it was tried with the real Claude: `git show 3531468:GO.md`. A new goal that waits for numbers, Undo of Archive, and "✓ In Downloads", said too when he cancels the browser's question where to save (9579, v121): `git show 16128ed:GO.md`. Weight says how much he lost since his peak, by the estimate (aba2, v122): `git show a48947f:GO.md`. Food lost or counted twice when sharing with no room left in the browser, or deleted after its day (v123), and a waiting tap or a setting of the target while another window or device acts (v124): `git show 7065b74:GO.md`. The first minute after midnight, and two months away (v125): `git show b95db15:GO.md`. The assistant looked at for its design, and its buttons under the phone's keyboard (v126): `git show e0d1827:GO.md`. A window nobody uses that put its old plate over a food just tapped in another, and that two saves by hand within 20 ms still can (v127): `git show 00fab06:GO.md`. His 58 real days replayed tap by tap, nothing to mend, longest wait 0.47 s (need not be repeated), and a new browser after two months (v128); the planner tidied again, the whole script read (v129): `git show efdb348:GO.md`. Markup in every name and number of a copy, 2,088 copies with one wrong value each, and a weigh-in on a day there never was that emptied the app (v130): `git show 501d8e3:GO.md`. How things work is in `CLAUDE.md`.

**What Matthew settled**
- The look: one page (4f30); cards and table on the PC "as different screens" (c1a4); the shorter menu, exercise first, last tapped first, "Add to today" (15a5, c36d).
- A few steps loosened is a normal day; goals follow weight and calories even if that is stricter (e0eb). Backing a food out gives the score back (5108).
- The sleep snack is 200, counts on yesterday and is a loss, never taken back (ba96). A day can be skipped, afterwards too (8ce8, 483e). Pace is a number he types, 0 to 2 lb a week (4d7a). The first automatic target looked good to him (ad09).
- The app does not learn what a kind of exercise burns: the scale cannot tell it, not in three years, and an error goes into the burn. "Nevermind then" (d47d): build no learner, do not ask again. The sums, and METs: `git show a327376:GO.md`.
- Temporary foods go in one tap (5ca8); To buy stands beside Archive (e88a); health of .20 and under is red (9acd). To-dos are on the Go page, not in this app (3d67).

**Last checks of each kind:** bugs 12-30, 01-02 (his real days replayed; every Undo; a skip taken back; the PC's window by real mouse and keys; two time zones; the assistant's late answers; real touch; the keyboard open), security 12-28, 12-29 (Claude on the PC), 01-02 (what came since, wrong values in every field of a copy); speed 12-27, 12-28 (the planner with more foods; taps, dialogs, opening), 12-30 (the same beside v104, a year of data, the assistant); stranger 12-27, 12-30 (Goals, groups, library); design 12-25 (daily screens), 12-28 (the rest; long names, small and wide screens, larger letters; the Menu's ideas put to him), 01-02 (the assistant); simplify 12-24 (planner), 12-25 (dialogs, assistant, saving), 12-28 (Weight, the styles), 12-30 (sharing, the assistant again), 01-02 (the planner again, all of it read).

**Never looked at, or not tried**
- His phone: nothing here was seen or measured on it (real touch was played in a hidden browser, the keyboard as a window of half the height; a long press no hidden browser makes: by the code it only opens the food's page). Nor the real OpenAI (always a stand-in; Claude was tried for real) and what a web page it reads could talk it into (at worst wrong numbers on his foods).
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
