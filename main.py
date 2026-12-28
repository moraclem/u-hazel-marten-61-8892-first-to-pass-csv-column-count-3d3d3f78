"""Count CSV fields on every line of the single input file.

Only two bytes carry meaning here: the comma and the double-quote.
A quote flips whether we are inside a quoted stretch, except that a
doubled quote while inside is one literal quote and changes nothing.
A comma seen while outside ends a field, so a line holds one field
more than its outside commas. Lines end at LF bytes and nowhere
else; the file ends with an LF, and an empty last line therefore
shows up as two LFs in a row.
"""

import os


def fields_in(line):
    """Field count of one line (bytes without its trailing LF).

    Cutting the line at every double-quote gives pieces that alternate
    outside, inside, outside, ... starting outside, so the outside
    commas are exactly the commas in the even-numbered pieces. The
    doubled-quote rule needs no special case here: a doubled quote
    inside quotes is two neighbouring cuts with an empty piece
    between them, the flag ends up back where it started, and no
    comma can hide between two neighbouring bytes. Counting commas
    piece by piece keeps the work in C even on megabyte lines with
    tens of thousands of quotes, where a byte-at-a-time Python loop
    risks the time cap on a slow grader.
    """
    if b'"' not in line:
        return line.count(b",") + 1
    commas = 0
    for index, piece in enumerate(line.split(b'"')):
        if index % 2 == 0:
            commas += piece.count(b",")
    return commas + 1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    names.sort()
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as handle:
        data = handle.read()
    if data:
        lines = data.split(b"\n")
        if data.endswith(b"\n"):
            lines.pop()  # the final LF ends the last line; none follows
    else:
        lines = []  # no bytes, no lines
    answers = [str(fields_in(line)) for line in lines]
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as handle:
        if answers:
            handle.write(("\n".join(answers) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
