from urllib.parse import urlsplit, urlunsplit


def normalize_url(url):
    parts = urlsplit(url.strip())
    scheme = parts.scheme.lower()
    path = parts.path
    if path != "/" and path.endswith("/"):
        path = path[:-1]
    return urlunsplit((scheme, parts.netloc, path, parts.query, parts.fragment))
