"""Calculate an exact sum of squares for the even input values."""

import os


def sum_even_squares(data: bytes) -> int:
    """Return the squared sum contribution of each even decimal token."""
    total = 0
    tokens = data.split()
    parse_integer = int
    for token in tokens:
        if token[-1] in b"02468":
            number = parse_integer(token)
            total += number * number
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    filename = next(name for name in os.listdir(in_dir) if name.endswith(".in"))
    case_id = filename[:-3]

    with open(os.path.join(in_dir, filename), "rb") as source:
        answer = sum_even_squares(source.read())

    output_path = os.path.join(out_dir, case_id + ".out")
    with open(output_path, "w", encoding="ascii") as destination:
        destination.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
