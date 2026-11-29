"""Check the published sweep intervals and stage totals against exact prime counts."""

import csv
from math import isqrt
from pathlib import Path


def prime_count(n):
    """Count primes up to n by sieving the distinct integer quotients of n."""
    if n < 2:
        return 0
    root = isqrt(n)
    quotients = [n // i for i in range(1, root + 1)]
    quotients.extend(range(n // (root + 1), 0, -1))
    counts = {v: v - 1 for v in quotients}
    for p in range(2, root + 1):
        if counts[p] == counts[p - 1]:
            continue
        # Remove composites with least prime factor p. Descending order keeps
        # counts[v // p] at its value from before this prime was processed.
        before = counts[p - 1]
        square = p * p
        for v in quotients:
            if v < square:
                break
            counts[v] -= counts[v // p] - before
    return counts[n]


def check_coverage(path):
    previous = 13_991
    previous_count = prime_count(previous)
    total = 0
    stages = ("room_formula", "individual_ratio", "direct_factorization")
    with path.open(encoding="ascii", newline="") as source:
        for row in csv.DictReader(source):
            first, last = int(row["first_population"]), int(row["last_population"])
            if first != previous + 1 or last < first:
                raise ValueError(f"Gap, overlap or reversed interval at {first:,} to {last:,}")
            count = prime_count(last)
            interval = count - previous_count
            certified = [int(row[field]) for field in stages]
            if int(row["prime_count"]) != interval or int(row["exceptions"]) != 0:
                raise ValueError(f"Prime count or exception total differs at {last:,}")
            if min(certified) < 0 or sum(certified) != interval:
                raise ValueError(f"Witness-stage totals differ at {last:,}")
            print(f"{first:,} to {last:,}   {interval:,} primes")
            total += interval
            previous, previous_count = last, count
    if previous != 10_000_000_000:
        raise ValueError(f"Expected coverage through ten billion, found {previous:,}")
    print(f"All intervals and stage totals agree for {total:,} primes.")


if __name__ == "__main__":
    check_coverage(Path(__file__).with_name("coverage.csv"))
