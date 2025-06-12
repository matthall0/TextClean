# TextClean

A tiny Python utility library for cleaning up messy text: trim, normalize
whitespace, unify quotes/dashes, and strip noise for quick preprocessing.

Quick usage

```
pip install -e .  # optional, local dev

from textclean import clean
print(clean('  “Hello” — world  '))  # -> "Hello" - world
```
