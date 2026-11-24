"""Check the finite prime-reduction certificate using only integer arithmetic."""

import argparse
import csv
from math import isqrt
from pathlib import Path
import subprocess


HERE = Path(__file__).resolve().parent
LAST = 13_991


def listed_failures():
    with (HERE / "small-exceptions.csv").open(newline="", encoding="ascii") as source:
        failures = [int(row["population"]) for row in csv.DictReader(source)]
    if len(failures) != 202 or failures != sorted(set(failures)):
        raise ValueError("Unexpected length or ordering in the small-exception table")
    if failures[0] != 3 or failures[-1] != LAST:
        raise ValueError("Unexpected endpoints in the small-exception table")
    return failures


def check_products(failures):
    small = [1, 2, *failures]
    primes = [p for p in small if p > 1 and all(p % d for d in range(2, isqrt(p) + 1))]
    expected = {b * p for b in small for p in primes if b * p > LAST}
    if (max(primes), len(expected), max(expected)) != (6971, 6510, 97531261):
        raise ValueError("The listed failures give unexpected boundary products")
    seen = set()
    with (HERE / "reduction-witnesses.csv").open(newline="", encoding="ascii") as source:
        rows = csv.DictReader(source)
        for row in rows:
            n, a, b, c, u, v, w = (int(row[key]) for key in ("population", "a", "b", "c", "u", "v", "w"))
            if n in seen or min(a, b, c, u, v, w) < 1 or a + b + c != n or u + v + w != n:
                raise ValueError(f"Invalid populations, rooms or duplicate row at {n}")
            if a * b != (u + v) * w or u * v != (a + b) * c or a * b == u * v:
                raise ValueError(f"The slips fail to reverse at {n}")
            seen.add(n)
    if seen != expected:
        raise ValueError("The witness populations differ from the required boundary products")
    print(f"All {len(seen):,} products have positive witnesses; largest {max(seen):,}.")


def recount_failures(failures, executable):
    requested = "".join(f"{n}\n" for n in failures)
    run = subprocess.run([str(executable.resolve())], input=requested, capture_output=True, text=True, check=True)
    rows = [tuple(map(int, line.split())) for line in run.stdout.splitlines()]
    if rows != [(n, 0) for n in failures]:
        raise ValueError("The independent divisor enumeration disagrees on a small exception")
    print(f"Independent divisor enumeration confirms zero pairs at all {len(rows)} listed failures.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--recount", type=Path, help="path to the compiled pair_recount program")
    args = parser.parse_args()
    failures = listed_failures()
    check_products(failures)
    if args.recount:
        recount_failures(failures, args.recount)
