# demo-primary answer key (not for the agents to see)

This file is your private reference — keep the walkthrough notes here, not as
docstrings in the source files. Source-file comments are exactly what the
`readability` and `performance` reviewer agents will read, so any file under
`target-repos/demo-primary/` that names a bug outright defeats the exercise.

## Dependency map

```
linkcheck/cli.py
    └── linkcheck/runner.py
            ├── linkcheck/fetcher.py
            │       └── requests            (external package)
            └── linkcheck/normalize.py
                    └── urllib.parse        (stdlib)

tests/test_normalize.py
    └── linkcheck/normalize.py

tests/test_perf.py
    └── linkcheck/runner.py                  (injects its own fake fetch —
                                               does NOT touch fetcher.py,
                                               so tests never hit the network)

verify.py
    └── pytest, run as a subprocess against tests/          (not imported directly)

requirements.txt
    └── requests, pytest                     (the only two external deps)
```

Read order for understanding the codebase: `normalize.py` → `fetcher.py` →
`runner.py` (ties the two together + adds dedup) → `cli.py` (the entry point,
uses only `runner.py`). `verify.py` sits outside this chain entirely — it
doesn't import `linkcheck` at all, it just shells out to `pytest`.

## File-by-file walkthrough

### `linkcheck/normalize.py`
- `urlsplit` breaks a URL into 5 pieces: scheme (`http`), netloc
  (`example.com`), path (`/foo`), query, fragment.
- `.strip()` removes stray whitespace from copy-pasted URLs.
- `scheme.lower()` normalizes `HTTP://` → `http://`.
- The `if` block strips a trailing slash from the path, unless the path is
  just `/` (so `example.com/` stays `example.com/`, but `example.com/foo/`
  becomes `example.com/foo`).
- `urlunsplit` reassembles the 5 pieces back into a URL string.
- **The bug**: `parts.netloc` is passed through untouched — never lowercased.
  So `Example.com` and `example.com` normalize to two different strings,
  which is what breaks dedup. Caught by
  `tests/test_normalize.py::test_host_case_insensitive`.

### `linkcheck/fetcher.py`
- The only function that actually hits the network. `timeout=5` prevents a
  hung connection from freezing the whole run.
- `response.ok` is `requests`' built-in shorthand for "status code is under
  400."
- The `try/except` catches anything network-related (DNS failure, connection
  refused, timeout) and turns it into a normal `{"ok": False, "error": ...}`
  result instead of crashing — so one bad URL doesn't kill the whole batch.
- This function is clean on purpose — it's the seam we inject a fake version
  of in tests, so it's kept simple and swappable.

### `linkcheck/runner.py`
- `fetch=check_url` is **dependency injection** — the real fetcher is the
  default, but `test_perf.py` passes in `fake_fetch` instead so tests don't
  hit the real network.
- The loop dedupes using the normalized key (this is where the correctness
  bug actually bites — two differently-cased URLs get different keys and
  both get checked).
- **The bug**: this is a plain sequential `for` loop — each `fetch(url)`
  blocks until it returns before the next one starts. Fixing it means
  running these concurrently (e.g. `ThreadPoolExecutor.map`), which is what
  Gate B is timing. Caught by
  `tests/test_perf.py::test_check_urls_runs_within_budget`
  (budget 0.4s; sequential baseline measured at ~1.08s for 20 URLs).

### `linkcheck/cli.py`
Written deliberately messy — short variable names (`p`, `f`, `u`, `r`, `x`),
string concatenation instead of f-strings, no docstrings, everything (read
file → filter → run → format → print) crammed into one `main()`. Nothing
here is *wrong*, it's just unpleasant to read and maintain — that's the
`readability` reviewer's job to flag, not a test's. Not gated by any test.

### `verify.py`
Shells out to `pytest` (via `subprocess.run`) rather than importing and
calling test functions directly — this keeps `verify.py` simple and means it
behaves exactly like a human typing `pytest` themselves would. `cwd=REPO_ROOT`
pins the working directory to `demo-primary/` regardless of where `verify.py`
gets invoked from (important once an agent calls it from some other
directory). Exit code 0 from `pytest` = pass, anything else = fail;
`raise SystemExit(0 if a and b else 1)` at the bottom makes the whole script
itself exit non-zero if either gate is red — the standard convention CI/agents
rely on to know "this failed."

## Verified baseline

2026-08-16, both via system Python and via `uv run`: Gate A fails on
`test_host_case_insensitive`, Gate B fails at 1.08s (budget 0.4s). Both gates
must go green after the Fixer's patch, without either fix breaking the other
gate.
