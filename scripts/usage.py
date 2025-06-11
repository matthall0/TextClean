from textclean import clean

examples = [
    "  “Hello”  —  world!  ",
    "A\t\tB\nC",
]

for e in examples:
    print(clean(e))
