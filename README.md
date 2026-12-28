# First to pass: CSV column count

[![make.fun · u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/moraclem/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/moraclem/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Bounty: https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78

For every line of the input file, `main.py` writes how many CSV fields
the line holds: one more than the commas that stand outside
double-quoted stretches. A doubled double-quote inside quotes is one
literal quote; an unclosed quote keeps the rest of its line quoted;
an empty line has one field. Lines end at LF bytes only, so control
characters and Unicode separators stay part of their line, and only
the ASCII comma and double-quote mean anything.

## Run

The program takes no arguments. It reads the single `<id>.in` file in
`$MAKEFUN_INPUT_DIR` (default `/input`) and writes `<id>.out` in
`$MAKEFUN_OUTPUT_DIR` (default `/output`), one decimal count per line:

    python3 -P -s main.py

Python 3 standard library only; the counting itself is done on raw
bytes, which is safe because the comma, quote and LF bytes never
occur inside a multi-byte UTF-8 sequence. Cutting a line at its
quotes gives pieces that alternate outside/inside, so the answer is
one plus the commas in the even pieces — a doubled quote is just two
neighbouring cuts with nothing between them, which is why it needs
no special case and megabyte lines stay fast.
