"""Classify all four opening ratios in the existing handshake census by quadratic field."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt
from zipfile import ZipFile

import numpy as np

from golden_catalogue import BLOCK, CATALOGUE, read_block, unpack
from prime_candidates import room_certificate

FIELDS = (10, 34, 85)
SMALL = 300
MODULI = (11, 13, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59)
BASE = {(1, 2): 1, (2, 1): 1, (2, 3): 2, (3, 2): 2, (3, 4): 4, (4, 3): 4}


@lru_cache(maxsize=100_000)
def field_mask(r, d):
    discriminant = (r * d)**2 + 4 * (d * d - r * r)**2
    return sum(1 << j for j, k in enumerate(FIELDS)
               if isqrt(k * discriminant)**2 == k * discriminant)


def lookup_tables():
    small = np.zeros((SMALL + 1, SMALL + 1), np.uint8)
    for r in range(1, SMALL + 1):
        for d in range(1, r):
            if gcd(r, d) == 1:
                small[r, d] = small[d, r] = field_mask(r, d)
    tables = []
    for ell in MODULI:
        s = np.arange(ell, dtype=np.int64)
        r, d = s[:, None], s[None, :]
        delta = ((r * d)**2 + 4 * (d*d - r*r)**2) % ell
        residues = np.zeros(ell, np.uint8)
        residues[s*s % ell] = 1
        tables.append(sum(residues[k*delta % ell] << j for j, k in enumerate(FIELDS)))
    return small, tables


def classify(r, d, small, tables):
    result = np.zeros(len(r), np.uint8)
    low = (r <= SMALL) & (d <= SMALL)
    result[low] = small[r[low], d[low]]
    candidates = np.flatnonzero(~low)
    allowed = np.full(len(candidates), 7, np.uint8)
    for ell, table in zip(MODULI, tables):
        allowed &= table[r[candidates] % ell, d[candidates] % ell]
        keep = allowed != 0
        candidates, allowed = candidates[keep], allowed[keep]
    for i in candidates:
        result[i] = field_mask(int(r[i]), int(d[i]))
    return result


def other_opener(r, d, x, y):
    numerator = (y-x) * ((d-r)*y - r*x)
    denominator = (d-r)*y*y - d*x*x
    divisor = np.gcd(numerator, denominator) * np.sign(denominator)
    return numerator // divisor, denominator // divisor


def direct_masks(p, r, d, x, y):
    a, b, c, u, v, w = room_certificate(p, r, d, x, y)
    all_fields, initial = 0, 0
    for opener, total in ((a, p-w), (b, p-w), (u, p-c), (v, p-c)):
        common = gcd(opener, total)
        ratio = opener // common, total // common
        all_fields |= field_mask(*ratio)
        initial |= BASE.get(ratio, 0)
    return all_fields, initial


def run(limit):
    small, tables = lookup_tables()
    totals = Counter()
    field_ratios = set()
    initial_examples = {}
    nonsquares17 = [a for a in range(1, 17) if pow(a, 8, 17) == 16]
    with ZipFile(CATALOGUE) as archive:
        for block in range((limit - 1) // BLOCK + 1):
            primes, counts, shapes = read_block(archive, block)
            owner = np.repeat(np.arange(len(primes)), counts)
            short = unpack(shapes)
            r, d, x, y = short
            all_fields, initial = (np.zeros(len(shapes), np.uint8) for _ in range(2))
            for a, b in ((r, d), (x, y), other_opener(r, d, x, y), other_opener(x, y, r, d)):
                if not np.all((a > 0) & (b > 0) & (a < primes[owner]) & (b < primes[owner])):
                    raise ArithmeticError("unreduced or nonpositive room ratio")
                mask = classify(a, b, small, tables)
                all_fields |= mask
                for (j, h), bit in BASE.items():
                    initial[(a == j) & (b == h)] |= bit
                for bit_index, k in enumerate(FIELDS):
                    hit = ((mask & (1 << bit_index)) != 0) & (primes[owner] <= limit)
                    for key in np.unique(a[hit] * 10_000_001 + b[hit]):
                        field_ratios.add((k, *divmod(int(key), 10_000_001)))
            for i in np.linspace(0, max(0, len(shapes)-1), min(9, len(shapes)), dtype=int):
                pair = direct_masks(int(primes[owner[i]]), *(int(v[i]) for v in short))
                assert pair == (all_fields[i], initial[i])
            masks = np.zeros(len(primes), np.uint8)
            base = np.zeros_like(masks)
            np.bitwise_or.at(masks, owner, all_fields)
            np.bitwise_or.at(base, owner, initial)
            keep = (primes > 6971) & (primes <= limit)
            special = np.isin(primes % 8, (1, 7)) & np.isin(primes % 5, (1, 4)) & np.isin(primes % 17, nonsquares17)
            total_pairs = counts[keep].sum(dtype=np.int64)
            totals["reversal pairs"] += int(total_pairs)
            totals["positive populations"] += int(np.sum(keep & (counts > 0)))
            for caption, condition in (("all", keep), ("progressions", keep & special)):
                for label, test in (
                    ("primes", np.ones(len(primes), bool)), ("any of three fields", masks != 0),
                    ("none of three", masks == 0), ("any of six initial ratios", base != 0),
                    ("only through added ratios", (base == 0) & (masks != 0)),
                    ("field 10", (masks & 1) != 0), ("field 34", (masks & 2) != 0),
                    ("field 85", (masks & 4) != 0),
                ):
                    hits = primes[condition & test]
                    key = f"{caption}: {label}"
                    totals[key] += len(hits)
                    if len(hits) and key not in initial_examples:
                        initial_examples[key] = int(hits[0])
    print(f"6971 < p <= {limit}")
    for key in sorted(totals):
        print(key, totals[key], "first", initial_examples.get(key, "-"))
    print("All ratios found (field, numerator, denominator)")
    for ratio in sorted(field_ratios):
        print(*ratio)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=10_000_000)
    args = parser.parse_args()
    if not (6971 < args.limit <= 10_000_000):
        parser.error("limit must be above 6971 and at most ten million")
    run(args.limit)
