# linkcheck

Takes a list of URLs (`urls.txt`, one per line, `#` for comments), checks each
one's HTTP status, and reports which are OK vs. broken while skipping
duplicate URLs.

## Run

```bash
pip install -r requirements.txt
python -m linkcheck.cli urls.txt
```

## Verify

```bash
python verify.py
```

Runs two independent gates:
- **Gate A (correctness)** — `tests/test_normalize.py`
- **Gate B (performance budget)** — `tests/test_perf.py`, checking 20 URLs finishes well under the time a purely sequential implementation would take
