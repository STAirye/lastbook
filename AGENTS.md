# Lastbook Development Guide for Agents

A Python desktop app (3.11+) that bundles offline manuals, videos, maps, and an optional local LLM.

## Run from Source

```bash
# Linux (Ubuntu/Arch/Fedora)
python3 -m venv --system-site-packages .venv
.venv/bin/pip install -r packaging/linux/requirements_linux.txt
bash packaging/linux/run_source_linux.sh --data /path/to/LastbookData

# macOS (Apple Silicon)
python3 -m venv .venv
.venv/bin/pip install -r packaging/requirements_macos.txt
.venv/bin/python app/main.py --data /path/to/LastbookData

# Windows
python -m venv .venv
.venv\Scripts\pip install -r packaging\requirements_app.txt
.venv\Scripts\python app\main.py --data C:\path\to\LastbookData
```

## Testing

Run unit tests before PRs:

```bash
python3 -B -m unittest app.tests.test_readable app.tests.test_bridge app.tests.test_setup app.tests.test_data_folder app.tests.test_what_ships app.tests.test_update app.tests.test_address_search app.tests.test_topic_search app.tests.test_chat_steps app.tests.test_validate_topics app.tests.test_libq app.tests.test_video_transcripts app.tests.test_video_moments app.tests.test_video_watched app.tests.test_library_extract app.tests.test_shell_macos app.tests.test_run_source_linux app.tests.test_i18n_catalogs app.tests.test_page_tables
```

Notes:
- `test_topic_search`, `test_video_moments`, `test_video_watched` require Node; skipped if missing.
- `test_shell_macos` requires PyObjC; skipped on non-mac.
- `test_run_source_linux` requires bash; skipped on Windows.
- After packaging changes, run the platform build (it ends with a package scan that must pass).
- After guide changes in `content/`, run `python3 tools/validate_topics.py --data /path/to/LastbookData`.

## Build

```bash
# macOS
bash packaging/llm/build_llm_macos.sh       # optional: local LLM runner
bash packaging/build_app_macos.sh           # Lastbook.app

# Windows (Git Bash)
bash packaging/llm/build_llm_windows.sh     # local LLM runner
PY=/c/path/to/python.exe bash packaging/build_app_windows.sh
PY=/c/path/to/python.exe bash packaging/build_setup_windows.sh

# Linux
bash packaging/llm/build_llm_linux.sh
bash packaging/linux/build_app_linux.sh
```

## Platform-Specific Gotchas

### Windows
- Python 3.11–3.14 do not enable UTF-8 mode by default. Explicitly pass `encoding='utf-8'` to all `open()`, `Path.read_text()`, and `Path.write_text()` calls. Test changes with `PYTHONUTF8=0` or an older Python to catch encoding bugs.
- WebView2 requires three DLLs from NuGet package `Microsoft.Web.WebView2` 1.0.3856.49 in `app/webview2/`.
- libzim is pinned to 3.13.0 because Windows Smart App Control blocks 3.13.1.

### Linux
- Run via `packaging/linux/run_source_linux.sh` (not directly) to get the custom GStreamer source for video playback.
- Use `--system-site-packages` for the venv.
- Videos require AV1 decoding (`gstreamer1.0-plugins-bad` or equivalent). Without it, AV1 videos fail or show black video with sound.
- Check videos without the window: `bash packaging/linux/run_source_linux.sh --check /path/to/LastbookData`.

### macOS
- Uses the system Python. CPython 3.11.18 is pinned for builds (earlier 3.11 releases lack TLS root handling for the compromised eMudhra CA).

## Architecture Highlights

- **No listening port.** The desktop app opens no network port. Communication uses an in-memory bridge: `app/bridge.py` via WKURLSchemeHandler (macOS), WebView2 `WebResourceRequested` (Windows), or WebKitGTK `URISchemeRequest` (Linux).
- **Network is strictly controlled.** Only `engine/setup/download.py` opens connections, and only to allow-listed HTTPS hosts. Every downloaded file is verified via SHA-256 against the manifest.
- **Data layout:** `library-data/catalog.json` is the library; the app creates a `derived/` folder for indexes and caches. Access via `--data` or `LASTBOOK_DATA`.

## Coding Rules

1. **Always specify encoding.** Python 3.15+ defaults to UTF-8 mode (PEP 686), but this project supports 3.11+. Explicitly pass `encoding='utf-8'` to text I/O calls.
2. **No hidden sockets.** New dependencies must work fully offline. Verify no sockets, servers, or telemetry. Document in PRs with license and `THIRD_PARTY_NOTICES.md` update.
3. **Placeholders in tests.** Never use real paths in tests. Use `/path/to/lastbook` and `C:\Users\you\app-test`.
4. **UTF-8 everywhere.** All project text files (Python, `web/`, `content/`, JSON, Markdown) are UTF-8.

## Useful Commands

```bash
# Validate guides in content/
python3 tools/validate_topics.py --data /path/to/LastbookData

# Find/read a cited page
python3 tools/libq.py --data /path/to/LastbookData search "boil water"

# Compare pack file lists
python3 packaging/compare_packs.py

# Check pack integrity
python3 packaging/verify_packs.py

# Build packs (derived only, gitignored)
python3 packaging/build_packs.py build Small
python3 packaging/build_packs.py map TX           # Texas state map
```

## Working Style

- **Do not assume anything.** If a request is unclear, or a fact, file, or choice is missing, ask clarifying questions before answering or changing anything.

## Heavy Test Runs

- **Every test that uses the full 26B model** (whenever it is available) **must be approved by the user first**, and the request must state an ETA. Those runs take over the PC and stop the user from using it, so do not start one without an explicit yes.
- **Test runs with smaller models are approved by default**, so run them without asking.

## Agent skills

### Issue tracker

Local markdown under `.scratch/<feature>/` (local only, never committed). See `docs/agents/issue-tracker.md`.

### Triage labels

The five default roles: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: `GLOSSARY.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.

### Upstream PR workflow

Before building an upstream PR that changes code (above all a refactor or a move into a shared module), follow `docs/agents/upstream-pr-workflow.md`: the #629 pattern, with fixture-first tests, nothing dropped silently, known gaps as `expectedFailure`, and the three ways to prove the output did not change.
