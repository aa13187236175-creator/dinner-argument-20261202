#!/usr/bin/env python3
"""Write one dinner table argument line to /output/entry.txt.

Entry for make.fun's "The Dinner Table Argument Line" bounty: a
single sentence stating an unpopular food opinion sharp enough to
start an argument over dinner — the kind of line a guest would
actually blurt out mid-meal.
"""

import os

LINE = ("Pineapple on pizza is not the crime; the real crime is people "
        "who order plain cheese and then steal half your toppings.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
