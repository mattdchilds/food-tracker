"""Export, Import and the linked library file, in a hidden browser: a real download and file chooser, and for the
linked file a real file handle in the browser's own storage (only the picker and the permission are stand-ins).

    python tools/file-check.py [--page docs/index.html]
"""
import argparse
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
URL = 'https://meals.test/'      # no such place: the page is handed over below, nothing leaves the PC
INIT = r"""
(() => {
  window.__alerts = []; window.alert = t => __alerts.push(t);
  window.__asked = []; window.__yes = true; window.confirm = t => { __asked.push(t); return __yes; };
  FileSystemFileHandle.prototype.queryPermission = async () => localStorage.getItem('__perm') || 'granted';
  FileSystemFileHandle.prototype.requestPermission = async () => { localStorage.removeItem('__perm'); return 'granted'; };
  const root = () => navigator.storage.getDirectory();
  window.__file = async () => (await (await root()).getDirectoryHandle('dir', {create: true})).getFileHandle('lib.json', {create: true});
  window.showOpenFilePicker = async () => [await __file()]; window.showSaveFilePicker = __file;
  window.__write = async t => { const w = await (await __file()).createWritable(); await w.write(t); await w.close(); };
  window.__read = async () => { try { return await (await (await (await (await root()).getDirectoryHandle('dir')).getFileHandle('lib.json')).getFile()).text(); } catch { return ''; } };
  window.__gone = async () => (await root()).removeEntry('dir', {recursive: true});
  window.__names = t => { try { return JSON.parse(t).custom.map(f => f.name).join(); } catch { return t; } };
  window.__until = async ok => { const end = performance.now() + 8000; while (!await ok()) { if (performance.now() > end) return false; await new Promise(r => setTimeout(r, 50)); } return true; };
  window.__add = (id, name) => { S.custom.push({id, name, cal: 300, maxServings: 3, extras: {pro: 20, health: .6, sugar: 3}}); dayChanged(); };
  window.__says = () => { openLibraryModal(); const t = document.querySelector('#mbox .say').innerText; closeModal(); return t; };
  window.__hide = () => Object.defineProperty(document, 'visibilityState', {get: () => 'hidden', configurable: true});
})();
"""


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--page', default=os.path.join(HERE, '..', 'docs', 'index.html'))
    a = a.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    html = open(a.page, encoding='utf-8').read()
    from playwright.sync_api import sync_playwright
    wrong, count = [], [0]

    def check(what, got, want=True):
        count[0] += 1
        if got != want:
            wrong.append('%s: %r, not %r' % (what, got, want))

    folder = tempfile.TemporaryDirectory()
    tmp = folder.name
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chromium')

        def browser():
            c = b.new_context(viewport={'width': 412, 'height': 840}, service_workers='block')
            c.route('**/*', lambda r: r.fulfill(body=html, content_type='text/html; charset=utf-8') if r.request.url == URL else r.abort())
            c.add_init_script(INIT)
            return c

        def window(c):
            g = c.new_page()
            g.on('pageerror', lambda e: wrong.append('error: ' + str(e)[:200]))
            g.goto(URL)
            return g

        def file_is(g, what, names):
            g.evaluate('n => __until(async () => __names(await __read()) === n)', names)
            check(what, g.evaluate('async () => __names(await __read())'), names)

        def here(g):
            return g.evaluate('__names(JSON.stringify(libraryData()))')

        def choose(g, path=None):
            g.evaluate('openLibraryModal()')
            with g.expect_file_chooser() as f:
                g.click('#lbtn-import')
            if path:
                f.value.set_files(path)
            return f.value

        stored = "JSON.stringify(LS.get(dayKeyFor(todayStr()), {}).servings || {})"

        # Export, and Import in an empty browser
        out, bad = os.path.join(tmp, 'out.json'), os.path.join(tmp, 'bad.json')
        g = window(browser())
        g.evaluate("() => { __add('c1', 'Apple é <b>'); __add('c2', 'Bread'); openLibraryModal(); }")
        with g.expect_download() as d:
            g.click('#lbtn-export')
        d.value.save_as(out)
        lib = json.load(open(out, encoding='utf-8'))
        check('the export is what is here', g.evaluate('t => JSON.stringify(t) === JSON.stringify(libraryData())', lib))
        two = browser()
        g = window(two)
        choose(g, out)
        g.evaluate('__until(() => S.custom.length)')
        check('imported', g.evaluate('t => Object.keys(t).filter(k => JSON.stringify(t[k]) !== JSON.stringify(libraryData()[k])).join()', lib), '')
        for text in ('', 'hello', '[1]', '{"custom":[{"id":"c9","cal":1}]}'):
            with open(bad, 'w', encoding='utf-8') as f:
                f.write(text)
            g.evaluate('() => { __alerts.length = 0; }')
            choose(g, bad)
            g.evaluate('__until(() => __alerts.length)')
            check('refused: ' + text, (g.evaluate('__alerts.length'), here(g)), (1, 'Apple é <b>,Bread'))

        # A weigh-in on a day there never was is left out: saved, it kept the app empty at every launch
        odd = os.path.join(tmp, 'odd.json')
        with open(odd, 'w', encoding='utf-8') as f:
            json.dump({**lib, 'body': {**lib['body'], 'weights': [{'d': '2026-12-01', 'lb': 180}, {'d': '2026-99-99', 'lb': 181}, {'d': '2026-11-31', 'lb': 250}]}}, f)
        n = window(browser())
        choose(n, odd)
        n.evaluate('__until(() => S.custom.length)')
        n.reload()
        check('a day there never was', n.evaluate("[document.querySelectorAll('#foods [data-food]').length > 1, S.body.weights.map(m => m.d).join()]"), [True, '2026-12-01'])

        # Import asks before it goes over foods that are here, and not in an empty browser
        lone = os.path.join(tmp, 'lone.json')
        with open(lone, 'w', encoding='utf-8') as f:
            json.dump({**lib, 'custom': [{'id': 'z1', 'name': 'Zucchini', 'cal': 20}]}, f)
        check('nothing asked until now', g.evaluate('__asked.length'), 0)
        for yes, names in ((False, 'Apple é <b>,Bread'), (True, 'Zucchini')):
            g.evaluate('yes => { __yes = yes; __asked.length = 0; }', yes)
            choose(g, lone)
            g.evaluate('__until(() => __asked.length)')
            g.wait_for_timeout(300)
            check('Import over foods, answered %s' % yes, (g.evaluate('__asked.length'), here(g)), (1, names))
        choose(g, out)
        g.evaluate('__until(() => S.custom.length === 2)')

        # Only goals of his own here: it asks too
        n = window(browser())
        n.evaluate("() => { S.goals.push({id: 'pot', name: 'Potassium', type: 'min', threshold: 3400, unit: 'mg', default: 100}); dayChanged(); __yes = false; }")
        n.reload()
        n.evaluate('() => { __yes = false; }')
        choose(n, out)
        n.evaluate('__until(() => __asked.length)')
        n.wait_for_timeout(300)
        check('Import over goals alone', n.evaluate("[__asked.length, S.goals.some(g => g.id === 'pot'), S.custom.length].join()"), '1,true,0')

        # Another window saves while the file is being chosen, or read
        w = window(two)
        g.evaluate('__hide()')
        f = choose(g)
        w.evaluate("() => { serveOne('c1'); serveOne('c1'); dayChanged(); }")
        f.set_files(out)
        g.wait_for_timeout(500)
        check('eaten in another window, then Import', g.evaluate(stored), '{"c1":2}')
        for how in ('writeLibraryFile()', 'pickLibFile()'):
            c = browser()
            g = window(c)
            g.evaluate("async () => { __add('c1', 'Apple'); await newLibFile(); }")
            w = window(c)
            w.wait_for_timeout(1200)     # past its own first save
            g.evaluate("""how => { __hide(); const real = readLibFile;
              window.readLibFile = async h => { const x = await real(h); await new Promise(r => setTimeout(r, 500)); return x; };
              window.__p = how === 'pickLibFile()' ? pickLibFile() : writeLibraryFile(); }""", how)
            w.evaluate("() => { serveOne('c1'); serveOne('c1'); dayChanged(); }")
            g.evaluate('() => window.__p')
            check('eaten in another window during ' + how, g.evaluate(stored), '{"c1":2}')

        # The planner of a window nobody touches gives steps back just after a food was tapped in another, before Chrome told it: the food stays.
        # The steps it kept count for the plate they were worked out for, also once that day is over, and for no other
        c = browser()
        w, g = window(c), window(c)
        g.evaluate("() => { askFewest = () => {}; __add('c1', 'Apple'); __add('c2', 'Bread'); serveOne('c1'); S.relaxSteps = {sugar: 9}; dayChanged(); }")
        w.evaluate("() => { const real = askFewest; askFewest = (id, then) => real(id, m => { askFewest = () => {}; window.__then = () => then(m); }); }")
        check('the other window asks for fewer steps', w.evaluate('__until(() => window.__then)'))
        g.evaluate("() => { serveOne('c2'); dayChanged(); }")
        w.evaluate('async () => { __hide(); await __until(isBehind); const real = isBehind; isBehind = () => false; __then(); isBehind = real; }')
        check('eaten just before the other window let go of its steps', g.evaluate(stored), '{"c1":1,"c2":1}')
        check('and that plate keeps the steps saved with it', g.evaluate('totalSteps(slateOf(todayStr()).relaxSteps)'), 9)
        kept = '() => { const x = slateOf(todayStr()); return [totalSteps(x.relaxSteps), x.relaxScore, LS.get(dayKeyFor(todayStr())).relaxScore].join(); }'
        g.evaluate("() => { S.relaxSteps = {sugar: 2}; dayChanged(); S.relaxSteps = {sugar: 1}; keepSteps(); }")
        check('steps kept by themselves', g.evaluate(kept), '1,1,2')
        g.evaluate("() => { LS.set(dayKeyFor('2020-01-01'), LS.get(dayKeyFor(todayStr()))); }")
        check('and not for another day', g.evaluate("() => slateOf('2020-01-01').relaxScore"), 2)
        g.evaluate("() => { LS.del(dayKeyFor('2020-01-01')); const d = addDays(todayStr(), -1), k = dayKeyFor(d); localStorage.setItem(k, localStorage.getItem(dayKeyFor(todayStr()))); LS.set(lk('settled'), {...LS.get(lk('settled')), k}); finalizeHistory(); }")
        check('a day over keeps them too', g.evaluate("() => HIST[addDays(todayStr(), -1)].relaxScore"), 1)
        g.evaluate("() => { S.relaxSteps = {sugar: 2}; serveOne('c1'); S.relaxSteps = {sugar: 3}; dayChanged(); }")
        check('a plate saved since has its own', g.evaluate(kept), '3,3,3')

        # A link from v92, which kept only the file's time: a food deleted without permission stays deleted. An empty file is filled
        g = window(browser())
        g.evaluate("async () => { __add('c1', 'Apple'); __add('c2', 'Bread'); await newLibFile(); await __until(() => !_libSaveTimer); await writeLibraryFile(); }")
        g.evaluate("async () => { LS.set(lk('fileAt'), (await (await __file()).getFile()).lastModified); await IDB.del('libFileBase'); localStorage.setItem('__perm', 'prompt'); }")
        g.reload()
        g.evaluate("async () => { await __until(() => _lapsedHandle); S.custom.pop(); dayChanged(); await reauthLibFile(_lapsedHandle); }")
        file_is(g, 'linked by v92, deleted since', 'Apple')
        g.evaluate("async () => { await __write(''); __add('c3', 'Corn'); }")
        file_is(g, 'an empty file is filled', 'Apple,Corn')
        # The file is the only copy left
        g.evaluate("async () => { await __until(() => !_libSaveTimer); await writeLibraryFile(); localStorage.clear(); localStorage.setItem('__perm', 'prompt'); }")
        g.reload()
        g.evaluate("async () => { await __until(() => _lapsedHandle); await reauthLibFile(_lapsedHandle); }")
        check('an empty browser gets the file', here(g), 'Apple,Corn')
        file_is(g, 'and the file still has it', 'Apple,Corn')
        g.evaluate("() => { S.custom = []; dayChanged(); }")
        file_is(g, 'the last food deleted here', '')

        # The linked file: written, gone, back, written by somebody else, without permission, damaged
        g = window(browser())
        g.evaluate("async () => { __add('c1', 'Apple'); await newLibFile(); __add('c2', 'Bread'); }")
        file_is(g, 'a change goes to the file', 'Apple,Bread')
        g.evaluate("async () => { await __gone(); __add('c3', 'Corn'); await __until(() => /cannot be saved/.test(__says())); }")
        check('the folder is gone, and it says so', 'cannot be saved' in g.evaluate('__says()'))
        g.evaluate("async () => { await __file(); __add('c4', 'Date'); }")
        file_is(g, 'the folder is back', 'Apple,Bread,Corn,Date')
        g.evaluate("__until(() => /also saved/.test(__says()))")
        check('and it says so', 'also saved' in g.evaluate('__says()'))
        g.evaluate("async () => { const d = JSON.parse(await __read()); d.custom = [{id: 'o1', name: 'Other', cal: 100}]; await __write(JSON.stringify(d)); }")
        g.reload()
        g.evaluate("__until(() => S.custom.length === 1)")
        check('written by somebody else, it comes in', here(g), 'Other')
        g.evaluate("localStorage.setItem('__perm', 'prompt')")
        g.reload()
        g.evaluate("async () => { await __until(() => _lapsedHandle); __add('c5', 'Egg'); }")
        g.wait_for_timeout(1200)
        file_is(g, 'no permission: the file stays', 'Other')
        g.evaluate("() => { openLibraryModal(); document.getElementById('lbtn-reauth2').click(); }")
        file_is(g, 'permission again', 'Other,Egg')

        # Another browser writes the same file: neither one's changes are lost, nor does a deleted food come back
        other = "async ([add, gone]) => { const d = JSON.parse(await __read()); d.custom = d.custom.filter(f => f.name !== gone); if (add) d.custom.push({id: add, name: add, cal: 100}); await __write(JSON.stringify(d)); }"
        drop = "n => { S.custom = S.custom.filter(f => f.name !== n); dayChanged(); }"
        g.evaluate(other, ['Pear', 'Other'])
        g.evaluate("__add('c7', 'Fish')")
        file_is(g, 'both added while open, one deleted there', 'Egg,Pear,Fish')
        check('and here too', here(g), 'Egg,Pear,Fish')
        g.evaluate(other, ['Rice', 'Pear'])
        g.evaluate(drop, 'Fish')
        file_is(g, 'one deleted on each side', 'Egg,Rice')
        g.evaluate("async () => __write((await __read()) + ' ')")
        g.evaluate(drop, 'Rice')
        file_is(g, 'the file only touched, one deleted here', 'Egg')
        g.evaluate("async () => { S.custom.push({id: 'c8', name: 'Ham', cal: 200}); saveState(); clearTimeout(_libSaveTimer); }")   # closed before the file had it
        g.evaluate(other, ['Soup', ''])
        g.reload()
        file_is(g, 'closed too early, and the other wrote', 'Egg,Soup,Ham')
        g.evaluate("localStorage.setItem('__perm', 'prompt')")
        g.reload()
        g.evaluate("async () => { await __until(() => _lapsedHandle); __add('c9', 'Kiwi'); }")
        g.evaluate(drop, 'Ham')
        g.evaluate(other, ['Lime', 'Soup'])
        g.evaluate("() => { openLibraryModal(); document.getElementById('lbtn-reauth2').click(); }")
        file_is(g, 'permission again, and the other wrote', 'Egg,Lime,Kiwi')
        check('and here too, by permission', here(g), 'Egg,Lime,Kiwi')
        g.evaluate("async () => { await __until(() => !_libSaveTimer); await writeLibraryFile(); await __write('{half'); __add('c10', 'Milk'); }")
        g.wait_for_timeout(1500)
        file_is(g, 'damaged while open: left alone', '{half')
        g.evaluate("newLibFile()")
        file_is(g, 'a new file goes over what was there', 'Egg,Lime,Kiwi,Milk')

        g.evaluate("__write('{oops')")
        g.reload()
        g.evaluate("async () => { await __until(() => /damaged/.test(document.getElementById('lib-banner').innerText)); __add('c6', 'Fig'); }")
        g.wait_for_timeout(1200)
        file_is(g, 'a damaged file is left alone', '{oops')
        check('and the foods are here', here(g), 'Egg,Lime,Kiwi,Milk,Fig')
        print('%d things checked, %d wrong' % (count[0], len(wrong)))
        for x in wrong:
            print('* ' + x)
        sys.stdout.flush()
        folder.cleanup()
        os._exit(1 if wrong else 0)      # closing the browser can take 15 s


main()
