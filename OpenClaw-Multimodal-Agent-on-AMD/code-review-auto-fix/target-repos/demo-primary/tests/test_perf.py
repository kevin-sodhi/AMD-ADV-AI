import time
from linkcheck.runner import check_urls

FAKE_LATENCY_SECONDS = 0.05
URL_COUNT = 20
BUDGET_SECONDS = 0.4  # sequential would take ~ URL_COUNT * FAKE_LATENCY_SECONDS = 1.0s


def fake_fetch(url):
    time.sleep(FAKE_LATENCY_SECONDS)
    return {"url": url, "status": 200, "ok": True}


def test_check_urls_runs_within_budget():
    urls = [f"http://example.com/{i}" for i in range(URL_COUNT)]
    start = time.perf_counter()
    results = check_urls(urls, fetch=fake_fetch)
    elapsed = time.perf_counter() - start

    assert len(results) == URL_COUNT
    assert elapsed < BUDGET_SECONDS, f"took {elapsed:.2f}s, budget is {BUDGET_SECONDS}s"
