"""Tonight's run (2026-11-29): the shipped 26B on #547's newest head, then on 1.1.20, CPU only, 8 and 4 cores.

  python -B tonight.py            (from anywhere; close other programs first)

1. Reads #547's head from GitHub and puts .claude/worktrees/bench-547 at it, with test_models-547.patch applied.
2. Gives it the CPU-only runner: the one built for ec68630 if packaging/llm is unchanged since then, else builds one.
3. Runs v557/run_all.py on bench-547, then on bench-1120 (v1.1.20, already patched, runner installed).
Results: v557/results/<commit>/, log: v557/run_all.log and tonight.log beside this file.
"""
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = Path('D:/git/lastbook')
B547 = REPO / '.claude/worktrees/bench-547'
B1120 = REPO / '.claude/worktrees/bench-1120'
OLD_RUNNER = REPO / '.claude/worktrees/pr547-cpu/derived/llm/bin-win'     # built from ec68630's packaging/llm
OLD_RUNNER_SRC = 'ec68630'
TOOLS = 'D:\\buildtools\\lastbook-llm'
WORK = 'D:\\buildtools\\lastbook-llm\\work-pr547'
DATA = 'D:/LastbookData'
V557 = HERE / 'v557'
log = open(HERE / 'tonight.log', 'a', encoding='utf-8')


def say(s):
    line = time.strftime('%Y-%m-%d %H:%M:%S ') + s
    print(line, flush=True)
    log.write(line + '\n')
    log.flush()


def git(*args, cwd=REPO, check=True):
    r = subprocess.run(['git', *args], cwd=cwd, capture_output=True, text=True, encoding='utf-8')
    if check and r.returncode:
        raise SystemExit(f'git {" ".join(args)} failed: {r.stderr.strip()}')
    return r.stdout.strip()


def install_runner(dest):
    dest.mkdir(parents=True, exist_ok=True)
    for f in dest.iterdir():
        f.unlink()
    src_changed = subprocess.run(['git', 'diff', '--quiet', OLD_RUNNER_SRC, 'HEAD', '--', 'packaging/llm'],
                                 cwd=B547).returncode != 0
    if not src_changed:
        say(f'packaging/llm unchanged since {OLD_RUNNER_SRC}: reusing that runner')
        for f in OLD_RUNNER.iterdir():
            shutil.copy2(f, dest / f.name)
    else:
        say('packaging/llm changed: building the runner from this head (takes a while)')
        bash = r'C:\Program Files\Git\bin\bash.exe'
        with open(HERE / 'tonight-build.log', 'w', encoding='utf-8') as f:
            r = subprocess.run([bash, 'packaging/llm/build_llm_windows.sh'], cwd=B547, stdout=f, stderr=subprocess.STDOUT,
                               env=dict(os.environ, TOOLS=TOOLS, W=WORK))
        if r.returncode:
            raise SystemExit('runner build failed, see tonight-build.log')
        for f in Path(WORK.replace('\\', '/') + '/bin-win').iterdir():
            shutil.copy2(f, dest / f.name)
    (dest / 'ggml-vulkan.dll').unlink(missing_ok=True)      # CPU only
    say(f'runner in {dest}: {len(list(dest.iterdir()))} files, Vulkan removed')


def prepare_547():
    head = subprocess.run(['gh', 'pr', 'view', '547', '--repo', 'Immortal-Protocols/lastbook', '--json', 'headRefOid',
                           '--jq', '.headRefOid'], capture_output=True, text=True, encoding='utf-8').stdout.strip()
    if len(head) != 40:
        raise SystemExit('could not read #547 head from GitHub')
    git('fetch', '-q', 'https://github.com/qbattersby/lastbook.git', head)
    if not B547.exists():
        git('worktree', 'add', '--detach', str(B547), head)
    else:
        git('checkout', '--force', '--detach', head, cwd=B547)
    git('checkout', '--', '.', cwd=B547)      # drop last run's patch
    r = subprocess.run(['git', 'apply', str(V557 / 'test_models-547.patch')], cwd=B547, capture_output=True, text=True,
                       encoding='utf-8')
    if r.returncode:
        raise SystemExit(f'test_models-547.patch does not apply to {head[:8]}: {r.stderr.strip()}')
    say(f'#547 head {head[:8]} ({git("log", "-1", "--format=%cd %s", cwd=B547)}), patch applied')
    install_runner(B547 / 'derived/llm/bin-win')
    return head


def run(checkout):
    say(f'run_all on {checkout.name}')
    r = subprocess.run([sys.executable, '-B', str(V557 / 'run_all.py'), '--checkout', str(checkout), '--data', DATA])
    say(f'run_all on {checkout.name} ended with exit {r.returncode}')


if os.name == 'nt':
    import ctypes
    ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | 0x00000001)   # no idle sleep during the night
if '--prepare-only' in sys.argv:      # set up bench-547 and stop (for a smoke test)
    prepare_547()
    sys.exit(0)
say('tonight.py start')
try:
    prepare_547()
    run(B547)
except SystemExit as e:
    say(f'#547 skipped: {e}')
assert 'LASTBOOK_TEST_THREADS' in (B1120 / 'llm_local.py').read_text(encoding='utf-8'), '1.1.20 checkout lost its patch'
run(B1120)
with open(HERE / 'TONIGHT-SUMMARY.md', 'w', encoding='utf-8') as f:
    subprocess.run([sys.executable, '-B', str(V557 / 'summarize.py')], stdout=f)
say('done; table in TONIGHT-SUMMARY.md')
