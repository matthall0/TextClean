import re

_WS_RE = re.compile(r"\s+")

_QUOTE_MAP = {
    "“": '"',
    "”": '"',
    "„": '"',
    "‟": '"',
    "‘": "'",
    "’": "'",
    "‚": "'",
    "‛": "'",
}

_DASH_MAP = {
    "—": "-",
    "–": "-",
}

_TRANS_TABLE = str.maketrans({**_QUOTE_MAP, **_DASH_MAP})
_CTRL_RE = re.compile(r"[\u0000-\u001f\u007f]")


def normalize_whitespace(s: str) -> str:
    return _WS_RE.sub(" ", s).strip()


def unify_quotes(s: str) -> str:
    return s.translate(_TRANS_TABLE)


def unify_dashes(s: str) -> str:
    return s.translate(_TRANS_TABLE)


def clean(s: str) -> str:
    s = _CTRL_RE.sub("", s)
    s = unify_quotes(s)
    s = unify_dashes(s)
    s = normalize_whitespace(s)
    return s
