from linkcheck.fetcher import check_url
from linkcheck.normalize import normalize_url


def check_urls(urls, fetch=check_url):
    seen = set()
    results = []
    for url in urls:
        key = normalize_url(url)
        if key in seen:
            continue
        seen.add(key)
        results.append(fetch(url))
    return results
