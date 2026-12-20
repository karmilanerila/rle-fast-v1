#!/usr/bin/env python3
"""Fastest Run-Length Encoder entry.

Reads the single /input/<id>.in file (one line of lowercase letters)
and writes its run-length encoding to /output/<id>.out, honouring
MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR when set.

Method, chosen by sampling equal-adjacency density in two windows:
- mostly single-letter runs: interleave a "1" after every letter with
  bytearray slice assignment, then collapse multi-letter runs with one
  regex pass whose replacement is a precomputed table lookup;
- very long runs: itertools.groupby with a precomputed token table;
- otherwise: a plain byte loop appending precomputed tokens.
"""
import os


def encode(d):
    n = len(d)
    if n == 0:
        return b""
    if n >= 20000:
        eq = 0
        tot = 0
        for s in (d[:4096], d[n // 2:n // 2 + 4096]):
            eq += sum(a == b for a, b in zip(s, s[1:]))
            tot += len(s) - 1
        e = eq / tot
    else:
        e = 0.0
    if e < 0.15:
        import re
        table = {(bytes([c]) + b"1") * k: bytes([c]) + str(k).encode()
                 for c in range(97, 123) for k in range(2, 19)}

        def fix(m):
            x = m[0]
            try:
                return table[x]
            except KeyError:
                return x[:1] + str(len(x) // 2).encode()

        out = bytearray(2 * n)
        out[::2] = d
        out[1::2] = b"1" * n
        # re.sub accepts the bytearray directly; no extra copy of the
        # interleaved buffer before the collapse pass.
        return re.sub(rb"(?P<c>[a-z])1(?:(?P=c)1)+", fix, out)
    tokens = [[]] * 97 + [[bytes([c]) + str(k).encode() for k in range(19)]
                           for c in range(97, 123)] + [[]] * 5
    if e > 0.90:
        from itertools import groupby
        out = []
        ap = out.append
        for c, g in groupby(d):
            k = len(list(g))
            try:
                ap(tokens[c][k])
            except IndexError:
                ap(bytes([c]) + str(k).encode())
        return b"".join(out)
    out = []
    ap = out.append
    prev = d[0]
    k = 1
    it = iter(d)
    next(it)
    for c in it:
        if c == prev:
            k += 1
        else:
            try:
                ap(tokens[prev][k])
            except IndexError:
                ap(bytes([prev]) + str(k).encode())
            prev = c
            k = 1
    try:
        ap(tokens[prev][k])
    except IndexError:
        ap(bytes([prev]) + str(k).encode())
    return b"".join(out)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name, = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    with open(os.path.join(in_dir, name), "rb") as fh:
        d = fh.read()
    if d.endswith(b"\n"):
        d = d[:-1]
        if d.endswith(b"\r"):
            d = d[:-1]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-2] + "out"), "wb") as fh:
        fh.write(encode(d))


if __name__ == "__main__":
    main()
