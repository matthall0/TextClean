from textclean.core import clean, normalize_whitespace, unify_quotes, unify_dashes
from textclean import strip_urls

def test_normalize_whitespace_basic():
    assert normalize_whitespace(" a\t b\n c ") == "a b c"

def test_unify_quotes():
    assert unify_quotes("“hi” — ‘there’").count('"') == 2 and "'" in unify_quotes("‘there’")

def test_unify_dashes():
    assert unify_dashes("a–b — c").count('-') >= 2

def test_clean_all():
    s = "  “foo”\n—  bar  "
    assert clean(s) == '"foo" - bar'
    # control chars removed
    assert clean("a\x00b\x1fc") == "a b c".replace(" ", " ").replace("  ", " ")

def test_strip_urls():
    s = "note see https://example.com and http://foo.bar/x"
    assert strip_urls(s).strip().startswith("note see") and "http" not in strip_urls(s)
