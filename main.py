"""Sum the squares of the even integers on one line.

The grader puts the single test line in <input>/<id>.in and expects the answer
in <output>/<id>.out.  Values can exceed 64 bits (up to 1,000 digits), so the
arithmetic is Python's exact integer arithmetic.
"""

import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(n for n in os.listdir(in_dir) if n.endswith(".in"))
    case = name[:-3]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    total = 0
    even_digits = b"02468"
    for token in data.split():
        if token[-1] in even_digits:
            value = int(token)
            total += value * value
    with open(os.path.join(out_dir, case + ".out"), "w", encoding="ascii") as fh:
        fh.write(str(total) + "\n")


if __name__ == "__main__":
    main()
