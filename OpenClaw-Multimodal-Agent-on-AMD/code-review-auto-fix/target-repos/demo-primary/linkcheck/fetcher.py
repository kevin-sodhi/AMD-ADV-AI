import requests

TIMEOUT_SECONDS = 5


def check_url(url):
    try:
        response = requests.get(url, timeout=TIMEOUT_SECONDS)
        return {"url": url, "status": response.status_code, "ok": response.ok}
    except requests.RequestException as exc:
        return {"url": url, "status": None, "ok": False, "error": str(exc)}
