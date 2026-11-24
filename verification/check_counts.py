"""Check the archived per-prime table, optionally against a fresh headerless sweep."""

import argparse
import codecs
import csv
import gzip
from itertools import takewhile, zip_longest
from math import isqrt
from pathlib import Path


LIMIT = 10_000_000
ARCHIVE = Path(__file__).with_name("pair_counts_to_10000000.csv.gz")


def primes_through(limit):
    prime = bytearray(b"\x01") * (limit + 1)
    prime[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if prime[p]:
            start = p * p
            prime[start::p] = bytes((limit - start) // p + 1)
    return (p for p in range(2, limit + 1) if prime[p])


def counts(path):
    with gzip.open(path, "rt", encoding="ascii", newline="") as source:
        rows = csv.reader(source)
        if next(rows, None) != ["prime", "pairs"]:
            raise ValueError("Unexpected census header")
        for prime, pairs in rows:
            yield int(prime), int(pairs)


def check_archive(path):
    total = rows = last_zero = last_one = 0
    for expected, row in zip_longest(primes_through(LIMIT), counts(path)):
        if row is None or row[0] != expected or row[1] < 0:
            raise ValueError(f"Invalid census row {row!r}, expected prime {expected}")
        prime, pairs = row
        total += pairs
        rows += 1
        if pairs == 0:
            last_zero = prime
        if pairs == 1:
            last_one = prime
    if (rows, total, last_zero, last_one) != (664579, 18695965, 6971, 523597):
        raise ValueError(f"Unexpected census summary: {(rows, total, last_zero, last_one)}")
    print(f"{rows:,} prime rows; {total:,} reversible pairs")
    print(f"Last zero: {last_zero:,}. Last single: {last_one:,}.")


def compare(path, new_path, bound):
    expected = takewhile(lambda row: row[0] <= bound, counts(path))
    with new_path.open("rb") as raw:
        bom = raw.read(2)
    encoding = "utf-16" if bom in (codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE) else "utf-8-sig"
    with new_path.open(encoding=encoding, newline="") as source:
        fresh = ((int(p), int(k)) for p, k in csv.reader(source))
        compared = 0
        for saved, new in zip_longest(expected, fresh):
            if saved != new:
                raise ValueError(f"Counts differ: archived {saved!r}, fresh {new!r}")
            compared += 1
    print(f"Fresh enumeration agrees on all {compared:,} primes through {bound:,}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, default=ARCHIVE)
    parser.add_argument("--compare", type=Path, help="CSV produced by handshake --all-prime-counts")
    parser.add_argument("--through", type=int, default=LIMIT, help="upper bound of that CSV")
    args = parser.parse_args()
    if not 2 <= args.through <= LIMIT:
        parser.error(f"--through must be between 2 and {LIMIT}")
    check_archive(args.archive)
    if args.compare:
        compare(args.archive, args.compare, args.through)
