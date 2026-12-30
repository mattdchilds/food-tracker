"""Talks to the assistant at random, in a hidden browser, against a stand-in for OpenAI's server and, with an odd seed, for Claude on the PC, which is asked first.

    python tools/ai-check.py [SEED] [--asks 60] [--page docs/index.html]

The stand-in is strict where the real one is: a tool whose fields may be left out says so (strict: false, or OpenAI may demand them all), a message goes on from an answer it gave to the same key and model, and
brings the result of every tool that answer used; its photos are JPEGs, the ones just added and no others. It answers in words, with tools, not at all, or halfway, and while it
is busy the chat is closed, Setup changed, New chat pressed, a day ends, or a second window saves. The check keeps books of its own of the
foods, of what was eaten and burned, the weigh-ins and a goal, and holds what the assistant is told of them to those. After each ask: no request refused, every tool that got here done once and none that did not, all saved, and
the chat ends in words or has the message and its photos back. No food and no key of his is in it.
"""
import argparse
import json
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PHOTO = os.path.join(HERE, '..', 'docs', 'icons', 'icon-512.png')
URL, API, PC = 'https://meals.test/', 'https://api.openai.com/v1/responses', 'https://desktop.tail595cdb.ts.net:8445/'      # no such page, and nothing leaves the PC
CLOCK = """(() => { const R = Date, off = () => +(localStorage.getItem('__off') || 0);
  window.Date = class extends R { constructor(...a) { a.length ? super(...a) : super(R.now() + off()); } static now() { return R.now() + off(); } }; })();"""
# Name, calories, protein of what the assistant sees; and whether storage holds the same as the memory
FOODS = """() => { const of = l => l.map(f => [f.name, f.cal, f.extras?.pro ?? 0]).sort(), day = LS.get(dayKeyFor(S.dayDate), {});
  const pro = S.goals.find(g => g.id === 'pro');
  return {kept: of(allFoods().filter(f => !isTemp(f))), temp: of(S.temp), day: S.dayDate,
    own: {eaten: Object.fromEntries(allFoods().filter(f => servingsOf(f.id)).map(f => [f.name, servingsOf(f.id)])), burned: S.exCals, field: +document.getElementById('ex-input').value,
      weighed: Object.fromEntries(S.body.weights.map(w => [w.d, w.lb])), goal: [pro.per, pro.per ? pro.rate : pro.threshold]},
    saved: JSON.stringify([S.custom, S.overrides, S.temp, S.servings, S.exCals, mergeGoals(S.goals), S.body.weights]) === JSON.stringify([LS.get(lk('custom'), []), LS.get(lk('overrides'), {}), day.temp || [],
      day.servings || {}, day.exCals || 0, mergeGoals(LS.get(lk('goals'), S.goals)), LS.get(lk('body'), S.body).weights])}; }"""
CHAT = """() => ({busy: AI.busy, field: document.getElementById('chat-inp')?.value, photos: AI.photos.length,
  drawn: document.querySelectorAll('#chat-photos button').length, lines: [...document.querySelectorAll('.chat-msg')].map(e => e.innerText)})"""


class Server:
    """What the real one keeps: each answer it gave, to which key and model, and the tools it waits for."""
    def __init__(self, rng):
        self.rng, self.given, self.waiting, self.refused, self.n, self.looked = rng, {}, [], [], 0, None

    def take(self, route):
        q = route.request
        self.waiting.append((route, json.loads(q.post_data), q.headers.get('authorization')))

    def wrong(self, body, key):
        if any(t.get('strict') is not False for t in body['tools'] if t.get('name', 'add_food') != 'add_food'):
            return 'Every field of a tool is required'
        for part in [c for i in body['input'] if i.get('role') == 'user' for c in i['content']]:
            if not (part['type'] == 'input_text' and part['text'] or part['type'] == 'input_image' and part['image_url'].startswith('data:image/jpeg;base64,/9j/')):
                return 'Invalid content'
        prev, came = body.get('previous_response_id'), {i['call_id'] for i in body['input'] if i.get('type') == 'function_call_output'}
        if prev is None:
            return 'No tool call found' if came else None
        was = self.given.get(prev)
        if not was or was['key'] != key:
            return 'Previous response not found'
        if was['model'] != body['model']:
            return 'The thread began with another model'
        return None if came == was['owed'] else 'No tool output found for function call'

    def answer(self, route, body, key, calls, words):
        self.n += 1
        out = [{'type': 'function_call', 'name': n, 'call_id': 'c%d-%d' % (self.n, i), 'arguments': json.dumps(a).replace('"ENDLESS"', '1e999')} for i, (n, a) in enumerate(calls)]
        if self.rng.random() < .2:                                          # it looked something up first: two searches in one, and a page opened
            self.looked = ['bagel %d' % self.n, 'a <b> & c']
            out[:0] = [{'type': 'web_search_call', 'action': {'type': 'search', 'queries': self.looked}},
                       {'type': 'web_search_call', 'action': {'type': 'open_page', 'url': 'https://food.test/'}}]
        if words:
            out.append({'type': 'message', 'content': [{'type': 'output_text', 'text': words}]})
        if 'talk' in body:
            return route.fulfill(json={'ok': True, 'output': out}, headers={'Access-Control-Allow-Origin': '*'})
        self.given['r%d' % self.n] = {'key': key, 'model': body['model'], 'owed': {o['call_id'] for o in out if 'call_id' in o}}
        route.fulfill(json={'id': 'r%d' % self.n, 'status': 'completed', 'output': out}, headers={'Access-Control-Allow-Origin': '*'})


def main():
    a = argparse.ArgumentParser()
    a.add_argument('seed', nargs='?', type=int, default=1)
    a.add_argument('--asks', type=int, default=60)
    a.add_argument('--page', default=os.path.join(HERE, '..', 'docs', 'index.html'))
    a = a.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    html, rng, faults, trail = open(a.page, encoding='utf-8').read(), random.Random(a.seed), {}, []
    srv = Server(rng)

    def fault(what):
        if what not in faults:
            faults[what] = trail[-6:]

    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        ctx = p.chromium.launch().new_context(viewport={'width': 412, 'height': 840}, service_workers='block')
        ctx.route('**/*', lambda r: r.fulfill(body=html, content_type='text/html; charset=utf-8') if r.request.url == URL else r.abort())
        ctx.route(API, srv.take)
        if a.seed % 2:
            def on_pc(route):
                if route.request.method == 'OPTIONS':
                    route.fulfill(status=204, headers={'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'Content-Type'})
                elif route.request.url == PC + 'ask':
                    srv.take(route)
                elif route.request.url == PC + 'status' and rng.random() < .8:
                    route.fulfill(json={'ok': True, 'ai': rng.random() < .9}, headers={'Access-Control-Allow-Origin': '*'})
                else:
                    route.abort()
            ctx.route(PC + '**', on_pc)
        ctx.add_init_script(CLOCK)
        pg, other = ctx.new_page(), ctx.new_page()
        for w in (pg, other):
            w.set_default_timeout(5000)
            w.on('pageerror', lambda e: fault('error: ' + str(e)[:200]))
            w.goto(URL)
        pg.evaluate("() => { LS.set(lk('ai_key'), 'key-1'); openAIModal(); }")
        if a.seed % 2:
            pg.evaluate("LS.set(lk('pcCopy'), true)")

        def until(ok, what):
            end = time.time() + 20
            while not ok():
                if time.time() > end:
                    fault('waited in vain: ' + what)
                    return False
                pg.wait_for_timeout(15)
            return True

        def chat():
            pg.evaluate("() => { if (!dialogOpen() || !document.getElementById('chat-inp')) openAIModal(); }")
            return pg.evaluate(CHAT)

        def setup():
            pg.evaluate("() => { if (!dialogOpen() || !document.getElementById('btn-ai-cfg')) openAIModal(); }")
            pg.click('#btn-ai-cfg')
            field, to = ('key', 'key-%d' % rng.randrange(9)) if rng.random() < .5 else ('model', 'gpt-%d' % rng.randrange(9))
            pg.fill('#mbox [name=%s]' % field, to)
            pg.click('#mbox [type=submit]')
            return 'Setup, %s %s' % (field, to)

        # Three things about photos that the asks below do not meet
        see = """async () => { const c = new OffscreenCanvas(40, 40); await aiPhoto(await (c.getContext('2d'), c.convertToBlob()));
          const i = new Image(); i.src = AI.photos[0].url; await i.decode(); const x = new OffscreenCanvas(40, 40).getContext('2d'); x.drawImage(i, 0, 0);
          return x.getImageData(20, 20, 1, 1).data[0]; }"""
        if pg.evaluate(see) < 250:
            fault('a see-through photo goes out dark')
        if pg.evaluate("""async () => { const c = new OffscreenCanvas(40, 40); c.getContext('2d'); const b = await c.convertToBlob(), work = [aiPhoto(b), aiPhoto(new Blob(['no']))];
          document.getElementById('btn-ai-new').click(); await Promise.all(work); return AI.photos.length + AI.msgs.length + AI.opening; }"""):
            fault('a photo still opening at New chat comes into the new one')
        pg.evaluate("AI.unsent = 'Came back'; renderChatLog()")
        pg.fill('#chat-inp', '')
        pg.evaluate('renderChatLog()')
        if pg.evaluate(CHAT)['field']:
            fault('words cleared by hand come back')
        pg.evaluate("AI.unsent = ''; document.getElementById('chat-inp').value = ''")

        now = pg.evaluate(FOODS)
        kept, temp, day, own = {n: [c, x] for n, c, x in now['kept']}, {}, now['day'], now['own']
        built_in, back = set(pg.evaluate('BASE_FOODS.map(f => f.name)')), None       # back: what the last Undo in the chat brings back

        def names():
            return sorted([*kept, *temp])

        def tools():
            """Some tools to use, and what the books hold once they are used."""
            calls, todo, free = [], [], sorted(temp)
            none = rng.choice(['ENDLESS', '200 kcal', ' ', {}, [5]])            # where a number belongs: that food is left as it is
            if rng.random() < .2:
                calls.append(('add_food', {'name': 'Never', 'extras': {}, **rng.choice([{}, {'cal': none}, {'cal': 5, 'extras': {'pro': none}}])}))
            for _ in range(rng.choice([1, 1, 2, 3])):
                cal, pro = rng.randrange(50, 900), rng.randrange(60)
                if free and rng.random() < .25:                             # one of today saved for good, by either tool: the same food, not a second one
                    name = free.pop(rng.randrange(len(free)))
                    calls.append(('add_food', {'name': name, 'cal': cal, 'extras': {'pro': pro}, 'permanent': True}) if rng.random() < .5 else
                                 ('update_foods', {'updates': [{'food': name, 'cal': cal, 'extras': {'pro': pro}, 'permanent': True}]}))
                    todo.append((name, cal, pro, calls[-1][0]))
                elif rng.random() < .5:
                    srv.n += 1
                    name, keep = 'Food %d <i>&' % srv.n, rng.random() < .4
                    calls.append(('add_food', {'name': name, 'cal': cal, 'extras': {'pro': pro}, 'permanent': keep}))
                    todo.append((name, cal, pro, keep))
                else:
                    ups = [(n, cal + i, pro) for i, n in enumerate(rng.sample(names(), min(len(names()), rng.randrange(1, 5))))]
                    list_ = [{'food': n, 'cal': c, 'extras': {'pro': x}} for n, c, x in ups]
                    if rng.random() < .3:                                   # something that is no change, among them
                        list_.insert(rng.randrange(len(list_) + 1), rng.choice([None, {}, 'Bagel', {'food': 'No such food', 'cal': 5}, {'food': names()[0]}, {'food': names()[0], 'cal': none}, {'food': names()[0], 'cal': 5, 'extras': {'pro': none}}]))
                    part = rng.choice(names())[:-1]                         # a part of a name is no name: that food stays as it is
                    if rng.random() < .5 and part.strip().lower() not in {n.lower() for n in names()}:
                        list_.append({'food': part, 'cal': 5})
                    calls.append(('update_foods', {'updates': list_}))
                    todo += [(n, c, x, None) for n, c, x in ups]
            return calls, todo

        def deeds(today, late):
            """What he told it he did, after those: the calls, and the books at once. Late: the day he asked on is over, and nothing is logged."""
            nonlocal back
            calls = []
            if rng.random() < .5:
                list_ = []
                for name in rng.sample(names(), rng.randrange(1, 4)):
                    n = rng.choice([1, 1, 2, 3, -1, -2, 0, 1.5, 'two', 99])
                    list_.append({'food': name, 'servings': n})
                    if not late and type(n) is int and 0 < abs(n) <= 20:
                        own['eaten'][name] = own['eaten'].get(name, 0) + n
                        if own['eaten'][name] <= 0:
                            del own['eaten'][name]
                calls.append(('log_eaten', {'foods': list_ + rng.choice([[], [], [None], [{'food': 'No such food', 'servings': 1}]])}))
            if rng.random() < .3:
                n = rng.choice([50, 120, 300, -80, 0, 9999, 'ENDLESS', '300 kcal'])
                calls.append(('log_exercise', {'cal': n}))
                if not late and type(n) is int and n and own['burned'] + n <= 5000:
                    own['burned'] = own['field'] = max(0, own['burned'] + n)
            if rng.random() < .3:
                lb, when = rng.choice([180.4, 181, 20, 'ENDLESS', '181 lb']), rng.choice([None, None, '2026-02-31', '2199-01-01', 'Monday'])
                calls.append(('log_weight', {'lb': lb, **({'date': when} if when else {})}))
                if when is None and lb in (180.4, 181):
                    own['weighed'][asked] = lb                  # the day he said it
            if rng.random() < .3:
                n, per = rng.choice([90, 120, 1.6, -5, 'ENDLESS']), rng.choice(['day', 'weight', 'cal', 'week'])
                calls.append(('set_goal', {'goal': 'pro', 'number': n, 'per': per}))
                if per != 'week' and n not in (-5, 'ENDLESS'):
                    own['goal'] = [{'day': ''}.get(per, per), n]
            if rng.random() < .3 and len(kept) > 12:
                how, some = rng.choice(['archive', 'delete']), rng.sample(names(), rng.randrange(1, 3))
                calls.append(('put_away', {'foods': some + rng.choice([[], some[:1], ['No such food']]), 'how': how}))
                gone = [n for n in some if (n not in built_in if how == 'delete' else n in kept)]
                back = (today, [(n, n in temp, (temp if n in temp else kept).pop(n), own['eaten'].pop(n, 0)) for n in gone]) if gone else back
            return calls

        for ask in range(a.asks):
            if rng.random() < .12:
                trail.append(setup())
            elif rng.random() < .08:
                chat()
                pg.click('#btn-ai-new')
                trail.append('New chat')
            chat()
            srv.looked = None
            text, ahead, refused, arrived, anew, ended = 'Ask %d' % ask, '', len(srv.refused), False, False, False
            asked, back, anew_day = day, None, False
            photos = rng.choice([0, 0, 1, 2])
            if photos and rng.random() < .2:                                # only photos, no words
                text = ''
            pg.fill('#chat-inp', text)
            for _ in range(photos):
                pg.set_input_files('#chat-file', PHOTO)
            until(lambda: pg.evaluate('AI.photos.length') == photos and not pg.evaluate('AI.opening'), 'the photos')
            if photos == 2 and rng.random() < .3:                           # one taken off again
                pg.click('#chat-photos button')
                photos = 1
            pg.click('#chat-send')
            trail.append('%s, %d photos' % (text or 'no words', photos))
            first = True
            for turn in range(9):
                if not until(lambda: srv.waiting or not pg.evaluate('AI.busy'), 'an answer or a next request'):
                    break
                if not srv.waiting:
                    break
                route, body, key = srv.waiting.pop()
                on_pc = 'talk' in body
                if on_pc:
                    mine = [t for t in body['talk'] if t['who'] == 'user'][-1]
                    sent = len(mine['photos'])
                    if mine['text'] != (text or 'Add this food.'):
                        fault('the PC is asked something else')
                else:
                    sent = sum(c['type'] == 'input_image' for i in body['input'] if i.get('role') == 'user' for c in i['content'])
                want = photos if on_pc or not arrived else 0
                if not on_pc and not body.get('previous_response_id'):      # it knows nothing of this chat: all of it goes along
                    want = max(photos, pg.evaluate('AI.msgs.reduce((n, m) => n + (m.photos?.length || 0), 0)'))
                if sent != want:
                    fault('%d photos sent' % sent)
                if first:                                                   # what it is told of each food: a number nobody gave is no 0
                    told = body['instructions'].splitlines()
                    for name, (cal, pro) in [*kept.items(), *temp.items()]:
                        if name.startswith(('Food', 'Other')) and not any(l.startswith('- %s: %d cal, pro %d, health ?, sugar ? [' % (name, cal, pro)) for l in told):
                            fault('told wrong of a food: ' + next((l for l in told if l.startswith('- %s:' % name)), name + ', not at all'))
                    if 'Exercise burned today: %d cal' % own['burned'] not in told or any(not any(l.startswith('- %s ×%d (' % e) for l in told) for e in own['eaten'].items()):
                        fault('told wrong of what was eaten or burned')
                first = False
                if rng.random() < .3:                                       # meanwhile
                    what = rng.choice(['close', 'setup', 'window', 'day', 'new chat', 'typing'])
                    if what in ('close', 'setup'):                          # the field goes with the dialog
                        ahead = ''
                    if what == 'close':
                        pg.evaluate('closeModal()')
                    elif what == 'typing':                                  # the next message, before this one is answered
                        chat()
                        ahead = 'Ahead %d' % ask
                        pg.fill('#chat-inp', ahead)
                    elif what == 'setup':
                        what, anew = setup(), True
                    elif what == 'window':
                        mark = "LS.get(lk('mark'), null)"                   # Chrome tells one window of another's save some 20 ms late, on a full PC later: closer than a hand can come
                        until(lambda: other.evaluate(mark) == pg.evaluate(mark), 'the save, in the second window')
                        srv.n += 1
                        kept['Other %d' % srv.n] = [111, 7]
                        other.evaluate("""n => { rolloverIfNeeded(); S.custom.push({id: 'o' + n, name: 'Other ' + n, cal: 111, maxServings: 2, category: 'meals', extras: {pro: 7}}); saveState(); }""", srv.n)
                        until(lambda: other.evaluate(mark) == pg.evaluate(mark), "the second window's save")
                    elif what == 'day':
                        pg.evaluate("localStorage.setItem('__off', +(localStorage.getItem('__off') || 0) + 864e5)")
                    elif what == 'new chat':                                # no answer comes any more: the way out of a stalled one
                        chat()
                        pg.evaluate('_press = null')                         # Save in Setup stood at the same place: that soon after it the app takes no press
                        pg.click('#btn-ai-new')
                        ended = True
                    trail.append('meanwhile: ' + what)
                    if ended:
                        break
                why = None if on_pc else srv.wrong(body, key)
                if why:
                    srv.refused.append(why)
                    fault('refused: ' + why)
                    route.fulfill(status=400, json={'error': {'message': why}}, headers={'Access-Control-Allow-Origin': '*'})
                    continue
                r = rng.random()
                if r < .12:
                    trail.append('cut off')
                    route.abort()
                elif r < .18:
                    trail.append('too busy')
                    route.fulfill(status=503 if on_pc else 429, json={'ok': False, 'error': 'Claude is busy' if on_pc else {'message': 'Rate limit'}}, headers={'Access-Control-Allow-Origin': '*'})
                elif r < .24:
                    trail.append('no words')
                    arrived = True
                    srv.answer(route, body, key, [], '')
                elif r < .65:
                    calls, todo = tools()
                    trail.append('tools: ' + json.dumps(calls)[:300])
                    arrived = True
                    today = pg.evaluate('todayStr()')
                    if today != day:
                        gone, day = set(temp), today
                        temp.clear()
                        todo = [t for t in todo if t[3] not in (None, 'update_foods') or t[0] not in gone]
                    for name, cal, pro, keep in todo:
                        if keep:
                            temp.pop(name, None)
                        (kept if keep or (keep is None and name in kept) else temp)[name] = [cal, pro]
                    if today != asked and not anew_day:
                        anew_day, own['eaten'], own['burned'], own['field'] = True, {}, 0, 0
                    more = deeds(today, today != asked)
                    if more:
                        calls += more
                        trail.append('and: ' + json.dumps(more)[:400])
                    srv.answer(route, body, key, calls, rng.choice(['', 'Here.']))
                else:
                    trail.append('words')
                    arrived = True
                    srv.answer(route, body, key, [], 'Done with %d.' % ask)
            c = chat()
            if c['busy']:
                fault('still busy')
                break
            empty = not c['lines'] or c['lines'][0].startswith('Try “')
            if ended:
                if not empty or c['field'] != ahead:
                    fault('New chat did not end the one before')
            elif empty and anew and trail[-1] == 'no words':                # Setup began a new chat, and what came after it said nothing
                pass
            elif empty or text and c['lines'][-1] == text:
                fault('ends without a word')
            if not ended and len(srv.refused) == refused and c['field'] != ' '.join(t for t in ('' if arrived else text, ahead) if t):
                fault('the field holds "%s", the message %s, typed since: "%s"' % (c['field'], 'got there' if arrived else 'did not', ahead))
            if c['photos'] != c['drawn'] or not ended and c['photos'] != (0 if arrived else photos) or ended and c['photos']:
                fault('%d photos wait, %d drawn' % (c['photos'], c['drawn']))
            looked = [l for l in c['lines'] if l.startswith('🔍')]
            if any('“' not in l for l in looked) or srv.looked and not (ended or anew) and looked[-1:] != ['🔍 Searched the web: “%s”, “%s”' % tuple(srv.looked)]:
                fault('says of a search: %s' % looked[-2:])
            pg.fill('#chat-inp', '')
            pg.evaluate("AI.unsent = ''; AI.photos = []; renderChatLog(); rolloverIfNeeded()")
            now = pg.evaluate(FOODS)
            if now['day'] != day:
                day = now['day']
                temp.clear()
            if now['day'] != asked and not anew_day:
                own['eaten'], own['burned'], own['field'] = {}, 0, 0
            if back and rng.random() < .6 and pg.locator('[data-undo]').count():     # New chat and Setup take the button along
                pg.evaluate('_press = null')
                pg.locator('[data-undo]').last.click()
                trail.append('Undo')
                for name, was_temp, food, n in back[1]:
                    if was_temp and back[0] != day:
                        continue
                    (temp if was_temp else kept)[name] = food
                    if n and back[0] == day:
                        own['eaten'][name] = n
                now = pg.evaluate(FOODS)
            if now['own'] != own:
                fault('eaten, burned, weighed or the goal: %s' % [(k, now['own'][k], own[k]) for k in own if now['own'][k] != own[k]])
                own = now['own']
            for what, mine in (('kept', kept), ('temp', temp)):
                if now[what] != sorted([n, *v] for n, v in mine.items()):
                    odd = [f for f in now[what] if [f[1], f[2]] != mine.get(f[0])], [n for n in mine if n not in {f[0] for f in now[what]}]
                    trail.append('odd, missing: %s' % (odd,))
                    fault('%s foods are not as asked' % what)
                    mine.clear()
                    mine.update({n: [c_, x] for n, c_, x in now[what]})
            if not now['saved']:
                fault('not saved')
        print('seed %d: %d asks, %d answers of OpenAI, %d foods, %d refused' % (a.seed, ask + 1, len(srv.given), len(kept) + len(temp), len(srv.refused)))
        for what, before in faults.items():
            print('FAULT', what, *('\n      ' + t for t in before))
        print('OK' if not faults else '%d kinds of fault' % len(faults), flush=True)
        os._exit(1 if faults else 0)                                        # closing Chrome can take 15 s


if __name__ == '__main__':
    main()
