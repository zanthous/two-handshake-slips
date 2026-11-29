"""Verify prime populations on the height-two positive definite conic."""

from argparse import ArgumentParser
from itertools import product
from math import atan, gcd, isqrt, pi, sqrt


def prime_flags(bound):
    prime = bytearray(b"\1") * (bound + 1)
    prime[:2] = b"\0\0"
    for divisor in range(2, isqrt(bound) + 1):
        if prime[divisor]:
            start = divisor * divisor
            prime[start::divisor] = bytes((bound - start) // divisor + 1)
    return prime


def prime_populations(prime, content):
    bound = len(prime) - 1
    found = set()
    for y in range(2, isqrt(content * bound // 5) + 1):
        for x in range(1, y):
            norm = 3*x*x + 7*x*y + 5*y*y
            if norm > content * bound:
                break
            p, remainder = divmod(norm, content)
            if remainder or not prime[p] or gcd(x, y) > 1:
                continue
            a, b, c = x*(4*x+5*y), 3*y*(x+y), (x+2*y)*(y-x)
            u, v, w = (y-x)*(2*x+3*y), (2*x+y)*(x+2*y), 3*x*(x+y)
            if gcd(a,b,c,u,v,w) != content:
                continue
            assert min(a,b,c,u,v,w) > 0
            assert a+b+c == u+v+w == norm
            assert a*b == (u+v)*w and u*v == (a+b)*c and a*b != u*v
            assert p not in found
            found.add(p)
    return found


def census(bound):
    prime = prime_flags(bound)
    first = prime_populations(prime, 1)
    second = prime_populations(prime, 3)
    assert first == second
    residues = {s*s % 11 for s in range(1, 11)}
    split = sum(prime[s::11].count(1) for s in residues)
    print("prime bound, all primes, primes split in Q(sqrt(-11)), successful primes")
    print(bound, prime.count(1), split, len(first))
    print("observed density", len(first)/prime.count(1))
    print("predicted limiting density", atan(sqrt(11)/17)/pi)


def multiply(z, w):
    # Coordinates in the integral basis 1, omega with omega^2=omega-3.
    a, b = z
    c, d = w
    return a*c - 3*b*d, a*d + b*c + b*d


def exact_power_sample(last_exponent):
    generators = ((4, 1), (2, 3), (5, 2), (1, 4))
    flags = prime_flags(last_exponent)
    print("base, successful exponents, successful prime exponents")
    for count in range(1, len(generators)+1):
        factors = generators[:count]
        base = 1
        orientations = []
        for a, b in factors:
            base *= a*a + a*b + 3*b*b
            orientations.append(((a, b), (a+b, -b)))
        generators_at_base = []
        for choices in product(*orientations):
            z = (1, 0)
            for factor in choices:
                z = multiply(z, factor)
            generators_at_base.append(z)
        powers = [(1,0)] * len(generators_at_base)
        hits = prime_hits = 0
        for exponent in range(1, last_exponent+1):
            powers = [multiply(z, w) for z, w in zip(powers, generators_at_base)]
            if any(a < b < 2*a or 2*a < b < a for a, b in powers):
                hits += 1
                prime_hits += flags[exponent]
        print(base, hits, prime_hits)
    print("denominators", last_exponent, flags.count(1))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("bound", nargs="?", type=int, default=10_000_000)
    parser.add_argument("--power-sample", type=int, help="also check every exponent through this bound by integer arithmetic")
    args = parser.parse_args()
    if args.bound < 11:
        parser.error("choose a bound of at least 11")
    census(args.bound)
    if args.power_sample:
        if args.power_sample < 2:
            parser.error("choose an exponent limit of at least 2")
        exact_power_sample(args.power_sample)
