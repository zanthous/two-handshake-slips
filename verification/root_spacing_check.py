"""Construct and verify an exact example for square-window-root-spacing.md."""
from argparse import ArgumentParser
from fractions import Fraction
from math import gcd, isqrt, prod
from random import Random

from sympy import isprime, nextprime, sqrt_mod


def mersenne_prime(exponent):
    if exponent < 3 or not isprime(exponent):
        raise ValueError("choose an odd prime Mersenne exponent")
    p = (1 << exponent) - 1
    residue = 4
    for _ in range(exponent - 2):
        residue = (residue * residue - 2) % p
    if residue:
        raise ValueError("the chosen Mersenne number is composite")
    return p


def lifted_root(p, prime):
    root = int(sqrt_mod(p % prime, prime))
    root += prime * (((p - root * root) // prime) * pow(2 * root, -1, prime) % prime)
    assert (root * root - p) % (prime * prime) == 0
    return root


def signed_residues(coefficients, modulus):
    values = [0]
    for a in coefficients:
        values = [(v + sign * a) % modulus for v in values for sign in (-1, 1)]
    return sorted(values)


def circular_gap(ordered, modulus):
    return max(ordered[0] + modulus - ordered[-1],
               max(b - a for a, b in zip(ordered, ordered[1:])))


def construct(exponent=2203, k=12, trials=8, seed=20261128):
    if not (1 <= k <= 20 and trials >= 1):
        raise ValueError("choose 1 to 20 small primes and a positive trial count")
    p = mersenne_prime(exponent)
    primes = []
    ell = k
    while len(primes) < k:
        ell = int(nextprime(ell))
        if ell % 4 == 1 and pow(p, (ell - 1) // 2, ell) == 1:
            primes.append(ell)
    m = prod(primes)
    m2 = m * m
    roots = [lifted_root(p, ell) for ell in primes]
    random = Random(seed)
    best_gap = None
    for _ in range(trials):
        classes = [1 + ell * random.randrange(ell) for ell in primes]
        coefficients = []
        for ell, root, q_class in zip(primes, roots, classes):
            local_modulus = ell * ell
            b = root * pow((m // ell) * q_class, -2, local_modulus) % local_modulus
            coefficients.append(b * (m2 // local_modulus))
        ordered = signed_residues(coefficients, m2)
        gap = circular_gap(ordered, m2)
        if best_gap is None or gap < best_gap:
            best_gap, selected, best_classes = gap, ordered, classes

    modulus = 4 * m2
    q = 0
    for a, d in zip([1, *best_classes], [4, *(ell * ell for ell in primes)]):
        cofactor = modulus // d
        q += a * cofactor * pow(cofactor, -1, d)
    q %= modulus
    # Primality speeds up root finding. The witness is checked by exact division below.
    while q < 2 or not isprime(q) or pow(p, (q - 1) // 2, q) != 1:
        q += modulus
    assert gcd(q, m) == 1
    q2 = q * q
    shift = lifted_root(p, q) * pow(m, -2, q2) % q2
    y = m * q
    period = y * y
    residues = sorted((q2 * v + m2 * shift) % period for v in selected)
    assert len(set(residues)) == 1 << k
    assert all((a * a - p) % period == 0 for a in residues)
    assert circular_gap(residues, period) == best_gap * q2
    floor_root = isqrt(p)
    start = floor_root + 1
    x = start + min((a - start) % period for a in residues)
    D, remainder = divmod(x * x - p, period)
    assert remainder == 0 and D > 0 and x * x <= 121 * p // 100
    assert x * x - D * y * y == p
    print(f"p = 2^{exponent} - 1 (Lucas-Lehmer checked)")
    print(f"{k} small primes = {primes}")
    print(f"q = {q}")
    print(f"choices = {1 << k}, bits of y^2 = {period.bit_length()}")
    print(f"largest gap / mean gap = {float(Fraction(best_gap * (1 << k), m2)):.8f}")
    print(f"D / sqrt(p) = {D / floor_root:.10g}")
    return p, x, D, y


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--exponent", type=int, default=2203)
    parser.add_argument("-k", type=int, default=12)
    parser.add_argument("--trials", type=int, default=8)
    parser.add_argument("--seed", type=int, default=20261128)
    args = parser.parse_args()
    construct(args.exponent, args.k, args.trials, args.seed)
