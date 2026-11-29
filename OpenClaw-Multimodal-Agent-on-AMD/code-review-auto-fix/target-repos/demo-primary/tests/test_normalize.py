from linkcheck.normalize import normalize_url


def test_scheme_case_insensitive():
    assert normalize_url("HTTP://example.com") == normalize_url("http://example.com")


def test_host_case_insensitive():
    assert normalize_url("http://Example.com") == normalize_url("http://example.com")


def test_trailing_slash_stripped():
    assert normalize_url("http://example.com/path/") == normalize_url("http://example.com/path")


def test_root_path_untouched():
    assert normalize_url("http://example.com/") == "http://example.com/"
