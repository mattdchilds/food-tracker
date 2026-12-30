"""The app's whole test in one go: every check under Testing in CLAUDE.md, the random ones with two seeds, three side by side.

    python tools/all-check.py [SEED] [--only press,plan] [--at-once 3]

Without SEED it takes one of its own and names it. A line for each check as it ends, then all that the ones with a fault said. open-check goes last and by
itself: it measures seconds. One that hangs is ended and tried once more by itself, as a full PC may have been the reason; one with a fault is not, since a fault that comes and
goes is one too. Ends with 1 if anything is left.
"""
import argparse
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

HERE = os.path.dirname(os.path.abspath(__file__))
PY, HANGS = [sys.executable, '-X', 'utf8'], 300      # seconds: the longest takes about 60 on a quiet PC


def jobs(seed):
    """[(name, command)], the longest first."""
    a, b = str(seed), str(seed + 1)
    two = [(c, *args) for c in ('both', 'check', 'days', 'plan', 'ai') for args in ((a,), (b,))]
    files = {'both': 'pc-copy/both-check.py', 'check': 'pc-copy/check.py'}
    rows = [('press', a), ('press', b, '--wide'), *two, ('file',)]
    out = [(' '.join(r), PY + [os.path.join(HERE, files.get(r[0], r[0] + '-check.py')), *r[1:]]) for r in rows]
    node = [('solver', 'solver-check.js'), ('body', 'body-sim.js'), ('names', 'names-check.js')]
    return out + [(n, ['node', os.path.join(HERE, f)]) for n, f in node] + [('open', PY + [os.path.join(HERE, 'open-check.py')])]


def run(name, cmd):
    """(name, 'ok' | 'FAULT' | 'HANGS', seconds, what it said)"""
    t = time.time()
    p = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
    try:
        said, end = p.communicate(timeout=HANGS)[0], None
    except subprocess.TimeoutExpired:
        # its browser too, or that keeps the pipe open
        subprocess.run(['taskkill', '/T', '/F', '/PID', str(p.pid)], capture_output=True, creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
        said, end = p.communicate()[0], 'HANGS'
    return name, end or ('FAULT' if p.returncode else 'ok'), time.time() - t, said.decode('utf-8', 'replace').strip()


def main():
    a = argparse.ArgumentParser()
    a.add_argument('seed', nargs='?', type=int, default=int(time.time()) // 60 % 100000)
    a.add_argument('--only', default='')
    a.add_argument('--at-once', type=int, default=3)
    a = a.parse_args()
    sys.stdout.reconfigure(encoding='utf-8', line_buffering=True)
    only, todo = [x for x in a.only.split(',') if x], jobs(a.seed)
    unknown = set(only) - {n.split()[0] for n, _ in todo}
    if unknown:
        sys.exit('no such check: ' + ', '.join(sorted(unknown)))
    todo = [j for j in todo if not only or j[0].split()[0] in only]
    cmds, t, bad, again = dict(todo), time.time(), [], []

    def tell(r):
        print('%-5s %3.0f s  %s' % (r[1], r[2], r[0]))
        if r[1] != 'ok':
            bad.append(r)

    print('seed %d, %d runs' % (a.seed, len(todo)))
    with ThreadPoolExecutor(a.at_once) as pool:
        for f in as_completed([pool.submit(run, *j) for j in todo if j[0] != 'open']):
            r = f.result()
            again.append(r[0]) if r[1] == 'HANGS' else tell(r)
    for name in again + (['open'] if 'open' in cmds else []):
        if name in again:
            print('HANGS once, tried again by itself: ' + name)
        tell(run(name, cmds[name]))
    for r in bad:
        print('\n===== %s: %s\n%s' % (r[0], r[1], r[3][-6000:]))
    print('\n%s, %.0f s' % ('%d of %d with a fault' % (len(bad), len(todo)) if bad else 'All %d clean' % len(todo), time.time() - t))
    sys.stdout.flush()
    os._exit(1 if bad else 0)


if __name__ == '__main__':
    main()
