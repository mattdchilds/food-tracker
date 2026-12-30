"""Keep the copy of the meal planner that the phone and the PC's browser share (:8781), and ask Claude for its assistant.

    python tools/pc-copy/serve.py                                  127.0.0.1:8781
    tailscale serve --bg --https=8445 http://127.0.0.1:8781        the phone's way in
    setup.cmd                                                      both, now and at every start of Windows

The app (docs/index.html, "Shared with the PC") posts what an export holds and the day, on top of the copy it last had.
Another device was first: nothing is written, the app gets that copy, puts the two together and posts again.

    GET  /copy              {ok, saved, rev, acks, lib}     the newest copy that can be read; lib is null when there is none yet
    GET  /copy?have=REV     the same, without lib when REV is still the newest
    POST /copy              {rev, by, id, lib}: the copy it was made from, the device, a name for this save
                            {ok, taken: true, saved, rev}, or what GET gives when rev is not the newest any more
    POST /copy              {aside: lib}: what a browser held before it took the shared copy; kept under aside/, never handed out
                            {ok, saved}
rev: a number that only grows, 0 for a copy from before they were shared. acks: the last save taken of each device, so
one that never heard the answer can tell. Both are kept in the file, beside the library.

    GET  /status    {ok, app, saved, ai}     no data in it; ai: there is a Claude on this PC
    POST /ask       {instructions, tools, talk: [{who, text, photos}]}: the whole chat so far, nothing of it is kept here
                    {ok, output}: what Claude says and which of the app's tools it wants used, in the form of OpenAI's answers
    any address opened in a browser      a page that says when it last copied and what to do on the phone, no data in it

data/ (gitignored: this repo is public) holds the newest copy and, under days/, up to KEEP older ones: the last of
each earlier day, and any that the next save would have replaced with fewer foods and weigh-ins. tailnet.json: see Owner.
asked.json: when a phone or a PC last asked for the copy, by what came of it. No new copy, and no line of the phone's either:
it never got here (Tailscale off, Chrome blocks it, the app not opened).

Who gets data: only pages from the app's own address, and through `tailscale serve` only Matthew's own login
(it names the caller in Tailscale-User-Login; the header cannot be sent from outside through it).

Claude is the command-line one of the VS Code extension, on Matthew's plan (his ask, 2026-12-29), as in Lights' tools/wish.py: no key, an empty
folder, no settings. It can search the web and answer, nothing else: no WebFetch, as a web page could have it open an address on this
PC. No @ reaches it: that program puts the text of a file named so, @C:/..., into the talk by itself.
"""
import argparse
import datetime
import glob
import json
import os
import shutil
import subprocess
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
ORIGIN = 'https://mattdchilds.github.io'
APP_ONLY = 'Only the meal planner is answered'
PAGE = """<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Meal library copy</title>
<style>:root{color-scheme:light dark}body{font:17px/1.5 system-ui;max-width:32em;margin:2em auto;padding:0 1em}</style>
<h1>The PC side works</h1><p>%s</p><p>Nothing needs doing on this page.</p></html>"""
TO_DO = """Nothing has been sent to it yet. Open Meal Planner, then its menu, Library and backup, and turn on
<b>Same on phone and PC</b>. If Chrome asks about devices on your local network, allow it."""
POST_MAX = 4 << 20
ASK_MAX = 48 << 20                              # a chat with its photos
MODEL, EFFORT, ANSWER = 'opus', 'low', 140      # seconds one answer may take: the app gives up after 150 (PC_WAIT)
KEEP = 60
DEVICES = 30                                    # of so many the last save is remembered
AHEAD = 7                                       # days: a device whose clock is that wrong would end everybody's day
LOCAL = ('localhost', '127.0.0.1')
PROXIED = ('X-Forwarded-For', 'X-Forwarded-Host', 'X-Forwarded-Proto', 'Tailscale-User-Login', 'Tailscale-User-Name')
MU = threading.RLock()                          # held while the copy is read too: Windows replaces no file that is open


class Owner:
    """Who may ask from another device: `who` is (this PC's Tailscale name, its owner's login), (None, None) until
    Tailscale has said it once. Its command takes 4 to over 30 s on a full PC and the phone gives up after 15, so no
    request waits for it: the last answer is kept in a file and asked for again beside the requests."""
    def __init__(self, folder):
        self.path = os.path.join(folder, 'tailnet.json')
        self.mu = threading.Lock()              # held while tailscale is being asked
        self.at = 0.0
        try:
            with open(self.path, encoding='utf-8') as f:
                name, login = json.load(f)
            self.who = (name, login)
        except (OSError, ValueError, TypeError):
            self.who = (None, None)

    def ask(self):
        """At the start, and at a request while it is not known: 30 s apart, one at a time."""
        if time.time() - self.at > 30 and self.mu.acquire(blocking=False):
            threading.Thread(target=self.learn, daemon=True).start()

    def learn(self):
        try:
            s = json.loads(subprocess.run(['tailscale', 'status', '--json'], capture_output=True, timeout=60).stdout)
            who = (s['Self']['DNSName'].rstrip('.').lower(), s['User'][str(s['Self']['UserID'])]['LoginName'].lower())
            if all(who) and who != self.who:
                self.who = who
                os.makedirs(os.path.dirname(self.path), exist_ok=True)
                with open(self.path + '.tmp', 'w', encoding='utf-8') as f:
                    json.dump(who, f)
                os.replace(self.path + '.tmp', self.path)
        except Exception:                       # noqa: BLE001 - no tailscale, or signed out: what was known stays
            pass
        finally:
            self.at = time.time()
            self.mu.release()


def size(lib):
    """The fewer of these a save holds than the one before, the likelier it came from the wrong browser."""
    body = (lib or {}).get('body')
    return len((lib or {}).get('custom') or []) + len((body if isinstance(body, dict) else {}).get('weights') or [])


class Store:
    def __init__(self, folder):
        self.folder = folder
        self.path = os.path.join(folder, 'food-library-copy.json')

    def saved(self):
        try:
            return int(os.path.getmtime(self.path) * 1000)
        except OSError:
            return None

    def load(self, path):
        """The library in that file; None: no file, or a crash of the PC left it damaged."""
        try:
            with open(path, encoding='utf-8') as f:
                lib = json.load(f)
        except (FileNotFoundError, ValueError):
            return None
        return lib if isinstance(lib, dict) else None

    def newest(self):
        """The copy, or the newest of the older ones when that is gone or damaged: {saved, rev, acks, lib}."""
        days = os.path.join(self.folder, 'days')
        older = [os.path.join(days, n) for n in os.listdir(days)] if os.path.isdir(days) else []
        for path in [self.path] + sorted(older, key=os.path.getmtime, reverse=True):
            lib = self.load(path)
            if lib:
                return {'saved': int(os.path.getmtime(path) * 1000), 'rev': lib.pop('rev', 0), 'acks': lib.pop('acks', {}), 'lib': lib}
        return {'saved': None, 'rev': 0, 'acks': {}, 'lib': None}

    def aside(self, lib):
        folder = os.path.join(self.folder, 'aside')
        os.makedirs(folder, exist_ok=True)
        with MU:
            name = 'food-library-%s' % datetime.datetime.now().strftime('%Y-%m-%d-%H%M%S-%f')
            with open(os.path.join(folder, name + '.json'), 'w', encoding='utf-8') as f:
                json.dump(lib, f, indent=1)
                f.flush()
                os.fsync(f.fileno())
            for gone in sorted(os.listdir(folder))[:-KEEP]:
                os.remove(os.path.join(folder, gone))

    def write(self, lib, rev, by, name_of_save):
        """The new rev, or None: another device saved since the copy `rev`."""
        with MU:
            now = self.newest()
            if rev != now['rev']:
                return None
            acks = {k: v for k, v in now['acks'].items() if k != by}
            acks = dict(list(acks.items())[1 - DEVICES:] + [(by, name_of_save)])
            rev = max(rev + 1, int(time.time() * 1000))             # past any copy that a crash of the PC has cost
            days = os.path.join(self.folder, 'days')
            os.makedirs(days, exist_ok=True)
            tmp = self.path + '.tmp'
            with open(tmp, 'w', encoding='utf-8') as f:
                json.dump({**lib, 'rev': rev, 'acks': acks}, f, indent=1)    # as \u escapes: half an emoji in a name cannot be written as UTF-8
                f.flush()
                os.fsync(f.fileno())
            old = self.load(self.path)          # a damaged one is not worth keeping
            if old:
                at = datetime.datetime.fromtimestamp(self.saved() / 1000)
                name = None
                if at.date() != datetime.date.today():
                    name = 'food-library-%s.json' % at.date()
                elif size(lib) < size(old):
                    name = 'food-library-%s.json' % at.strftime('%Y-%m-%d-%H%M%S')
                if name:
                    os.replace(self.path, os.path.join(days, name))
                    for gone in sorted(os.listdir(days))[:-KEEP]:
                        os.remove(os.path.join(days, gone))
            os.replace(tmp, self.path)
        return rev


class Asked:
    def __init__(self, folder):
        self.path = os.path.join(folder, 'asked.json')
        self.last = {}                          # when each line was last written: a device in view asks every 15 s
        try:
            with open(self.path, encoding='utf-8') as f:
                self.lines = dict(json.load(f))
        except (OSError, ValueError, TypeError):
            self.lines = {}

    def note(self, agent, what):
        line = '%s: %s' % ('phone' if 'Android' in agent else 'PC', what)
        with MU:
            if line in self.last and time.time() - self.last[line] < 600:
                return
            self.last[line] = time.time()
            self.lines[line] = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
            try:
                os.makedirs(os.path.dirname(self.path), exist_ok=True)
                with open(self.path, 'w', encoding='utf-8') as f:
                    json.dump(self.lines, f, indent=1, ensure_ascii=False)
            except OSError:                     # only a note: the answer goes out all the same
                pass


def find_claude():
    got = glob.glob(os.path.expanduser('~/.vscode/extensions/anthropic.claude-code-*/resources/native-binary/claude.exe'))
    return max(got, key=os.path.getmtime) if got else shutil.which('claude')


FORM = {'type': 'object', 'required': ['calls', 'say'], 'properties': {'say': {'type': 'string'}, 'calls': {'type': 'array', 'items': {
    'type': 'object', 'required': ['name', 'arguments'], 'properties': {'name': {'type': 'string'}, 'arguments': {'type': 'object'}}}}}}
HOW = """%s

THE APP'S TOOLS, as JSON schemas. You use one by putting it in "calls" (name, arguments); the app does it at once, before "say" is read:
%s

ANSWER: "calls", empty when nothing is to be done, and "say", the words shown in the chat, said as if the calls are done. If one fails you are asked once more, with what the app said of it. "say" is one to three short sentences of plain text in a small box on a phone: no markdown, no web addresses; name a source in a word or two.

THE CHAT SO FAR ("App" is what the app did with your calls). Answer the last message."""
CLAUDES = threading.BoundedSemaphore(2)


class NoAnswer(Exception):
    pass


def ask_claude(d, exe):
    """The items of an answer, as OpenAI's Responses API names them: searches, calls of the app's tools, words."""
    parts = [{'type': 'text', 'text': HOW % (d['instructions'], json.dumps(d['tools'], ensure_ascii=False))}]
    for t in d['talk']:
        parts.append({'type': 'text', 'text': '%s: %s' % ({'user': 'User', 'assistant': 'You'}.get(t['who'], 'App'), t['text'])})
        for url in t.get('photos') or []:
            head, data = url.split(',', 1)
            if head != 'data:image/jpeg;base64':
                raise ValueError('photo')
            parts.append({'type': 'image', 'source': {'type': 'base64', 'media_type': 'image/jpeg', 'data': data}})
    for p in parts:
        if 'text' in p:
            p['text'] = p['text'].replace('@', ' at ')
    env = {k: v for k, v in os.environ.items() if not k.startswith(('CLAUDE', 'ANTHROPIC')) or k == 'CLAUDE_CONFIG_DIR'}
    env['CLAUDE_CODE_DISABLE_ATTACHMENTS'] = '1'
    with tempfile.TemporaryDirectory(prefix='meals-ask-', ignore_cleanup_errors=True) as empty:
        p = subprocess.Popen([exe, '-p', '--model', MODEL, '--effort', EFFORT, '--tools', 'WebSearch', '--allowedTools', 'WebSearch', '--strict-mcp-config', '--setting-sources', '',
                              '--disable-slash-commands', '--no-session-persistence', '--json-schema', json.dumps(FORM), '--input-format', 'stream-json', '--output-format', 'stream-json',
                              '--verbose', '--system-prompt', 'You are the assistant inside a meal planner app.'],
                             stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, cwd=empty, env=env, creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
        try:
            told = p.communicate(json.dumps({'type': 'user', 'message': {'role': 'user', 'content': parts}}).encode() + b'\n', ANSWER)[0]
        except subprocess.TimeoutExpired:
            raise NoAnswer('Claude took too long')
        finally:
            p.kill()
            p.wait()
    return items(told)


def items(told):
    """What the program printed, as those items. It updates itself: should a newer one come with more tools than were asked for, no answer of it counts."""
    out, got = [], None
    for line in told.splitlines():
        try:
            m = json.loads(line)
        except ValueError:
            continue
        if m.get('subtype') == 'init' and set(m['tools']) - {'WebSearch', 'StructuredOutput'}:
            raise NoAnswer('Claude on the PC has tools it should not have')
        if m.get('type') == 'assistant':
            out += [{'type': 'web_search_call', 'action': {'type': 'search', 'queries': [c['input'].get('query')]}}
                    for c in m['message']['content'] if c.get('type') == 'tool_use' and c.get('name') == 'WebSearch']
        elif m.get('type') == 'result' and not m.get('is_error'):
            got = m.get('structured_output')
    if not isinstance(got, dict):
        raise NoAnswer('Claude has no time now')        # the plan's limit, or signed out
    out += [{'type': 'function_call', 'call_id': str(i), 'name': c['name'], 'arguments': json.dumps(c['arguments'])} for i, c in enumerate(got['calls'])]
    return out + ([{'type': 'message', 'content': [{'type': 'output_text', 'text': got['say']}]}] if got['say'] else [])


class Handler(BaseHTTPRequestHandler):
    timeout = 30

    def log_message(self, *a):
        pass

    def refuse(self):
        """Why this request is not answered, or None."""
        host = (self.headers.get('Host') or '').rsplit(':', 1)[0].lower()
        if host not in LOCAL or any(self.headers.get(h) for h in PROXIED):
            name, login = self.server.owner.who
            if not login:
                self.server.owner.ask()
            if not login or host != name or (self.headers.get('Tailscale-User-Login') or '').strip().lower() != login:
                return 'Only Matthew’s own devices are answered'
        if self.headers.get('Origin') != self.server.origin and urlparse(self.path).path != '/status':
            return APP_ONLY
        return None

    def send(self, code, obj=None, page=None):
        if urlparse(self.path).path in ('/copy', '/ask') and not page:
            why = (obj or {}).get('error') or ('saved' if (obj or {}).get('taken') else 'answered')
            self.server.asked.note(self.headers.get('User-Agent') or '', '%s, %s' % ('Claude' if self.path == '/ask' else self.command, why))
        body = b'' if obj is None else json.dumps(obj).encode('utf-8')
        if page:
            body = page.encode('utf-8')
        try:
            self.send_response(code)
            if self.headers.get('Origin') == self.server.origin:
                self.send_header('Access-Control-Allow-Origin', self.server.origin)
                self.send_header('Access-Control-Allow-Methods', 'GET, POST')
                self.send_header('Access-Control-Allow-Headers', 'Content-Type')
                self.send_header('Access-Control-Allow-Private-Network', 'true')
                self.send_header('Access-Control-Max-Age', '600')
            self.send_header('Vary', 'Origin')
            self.send_header('Content-Type', '%s; charset=utf-8' % ('text/html' if page else 'application/json'))
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.end_headers()
            self.wfile.write(body)
        except (ConnectionAbortedError, ConnectionResetError, BrokenPipeError):
            pass

    def do_OPTIONS(self):
        self.send(403 if self.refuse() else 204)

    def do_GET(self):
        why, path, query = self.refuse(), urlparse(self.path).path, urlparse(self.path).query
        if why == APP_ONLY and self.headers.get('Sec-Fetch-Mode') == 'navigate':      # the link that setup.cmd prints
            at = self.server.store.saved()
            return self.send(200, page=PAGE % ('Your meals were last saved here %s.' % datetime.datetime.fromtimestamp(
                at / 1000).strftime('%b %d, %Y, %I:%M %p') if at else TO_DO))
        if why:
            return self.send(403, {'ok': False, 'error': why})
        store = self.server.store
        if path == '/status':
            return self.send(200, {'ok': True, 'app': 'meals-pc-copy', 'saved': store.saved(), 'ai': bool(self.server.claude())})
        if path == '/copy':
            try:
                with MU:
                    now = store.newest()
                if query == 'have=%d' % now['rev']:
                    del now['lib']
                return self.send(200, {'ok': True, **now})
            except OSError:
                return self.send(500, {'ok': False, 'error': 'The copy on the PC could not be read'})
        return self.send(404, {'ok': False, 'error': 'not found'})

    def ask(self, raw):
        try:
            d = json.loads(raw.decode('utf-8'))
            good = type(d['instructions']) is str and type(d['tools']) is list and d['talk'] and all(type(t['who']) is type(t['text']) is str for t in d['talk'])
        except (ValueError, RecursionError, KeyError, TypeError):
            good = False
        if not good:
            return self.send(400, {'ok': False, 'error': 'That is not a chat'})
        exe = self.server.claude()
        if not exe or not CLAUDES.acquire(blocking=False):
            return self.send(503, {'ok': False, 'error': 'Claude is busy' if exe else 'No Claude on the PC'})
        try:
            out = ask_claude(d, exe)
        except NoAnswer as e:
            return self.send(503, {'ok': False, 'error': str(e)})
        except Exception as e:                          # noqa: BLE001 - whatever it was, the app is waiting for a word
            return self.send(500, {'ok': False, 'error': 'Claude did not answer (%s)' % type(e).__name__})
        finally:
            CLAUDES.release()
        self.send(200, {'ok': True, 'output': out})

    def do_POST(self):
        asks = urlparse(self.path).path == '/ask'
        try:
            n = int(self.headers.get('Content-Length') or 0)
        except ValueError:
            n = -1
        raw = self.rfile.read(n) if 0 < n <= (ASK_MAX if asks else POST_MAX) else b''
        why = self.refuse()
        if why:
            return self.send(403, {'ok': False, 'error': why})
        if asks:
            return self.ask(raw)
        if urlparse(self.path).path != '/copy':
            return self.send(404, {'ok': False, 'error': 'not found'})
        try:
            d = json.loads(raw.decode('utf-8'))
            aside = 'aside' in d
            lib, rev, by, name = (d['aside'], 0, '', '') if aside else (d['lib'], d['rev'], d['by'], d['id'])
            good = all(isinstance(lib[k], list) for k in ('goals', 'custom')) and type(rev) is int and type(by) is type(name) is str
            ahead = datetime.date.fromisoformat(lib['day']['date']) - datetime.date.today()
        except (ValueError, RecursionError, KeyError, TypeError):
            good = False
        if not good:
            return self.send(400, {'ok': False, 'error': 'That is not a meal library'})
        if ahead.days > AHEAD:
            return self.send(400, {'ok': False, 'error': 'The clock of that device is wrong'})
        store = self.server.store
        try:
            if aside:
                store.aside(lib)
                return self.send(200, {'ok': True, 'saved': store.saved()})
            new = store.write(lib, rev, by[:60], name[:60])
            if new:
                return self.send(200, {'ok': True, 'taken': True, 'saved': store.saved(), 'rev': new})
            with MU:
                now = store.newest()
            return self.send(200, {'ok': True, **now})
        except OSError as e:
            return self.send(500, {'ok': False, 'error': 'Not saved on the PC (%s)' % type(e).__name__})


class Server(ThreadingHTTPServer):
    allow_reuse_address = False                 # on Windows, reuse would let a second launch share the port
    daemon_threads = True


def make(port, folder, origin=ORIGIN):
    srv = Server(('127.0.0.1', port), Handler)
    srv.store, srv.origin, srv.owner, srv.asked = Store(folder), origin, Owner(folder), Asked(folder)
    srv.claude = find_claude
    srv.owner.ask()
    return srv


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description='Keep a copy of the meal library on this PC.')
    ap.add_argument('--port', type=int, default=8781)
    ap.add_argument('--data', default=os.path.join(HERE, 'data'))
    ap.add_argument('--origin', default=ORIGIN, help='the page that is answered (for a test)')
    a = ap.parse_args()
    s = make(a.port, a.data, a.origin)
    print('meal library copy -> http://localhost:%d/status   data in %s' % (a.port, a.data), flush=True)
    s.serve_forever()
