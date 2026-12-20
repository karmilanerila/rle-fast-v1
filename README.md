# RLE Fast V1

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/karmilanerila/rle-fast-v1/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/karmilanerila/rle-fast-v1/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

A fast run-length encoder in pure Python 3.13 standard library for the
make.fun bounty "Fastest Run-Length Encoder". `main.py` reads the single
`/input/<id>.in` line of lowercase letters and writes its run-length
encoding (aaabbc -> a3b2c1) to `/output/<id>.out`, honouring
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`.

It samples the run structure and picks the cheapest of three methods:
interleave-and-collapse for mostly single-letter runs, `itertools.groupby`
for very long runs, and a token-table byte loop otherwise.

Bounty: https://make.fun/c/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58
