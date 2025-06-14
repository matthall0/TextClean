import sys
from . import clean


def main(argv=None):
    argv = argv or sys.argv[1:]
    if not argv:
        data = sys.stdin.read()
        print(clean(data))
        return 0
    for path in argv:
        with open(path, "r", encoding="utf-8") as f:
            print(clean(f.read()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
