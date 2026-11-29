"""Count the Gaussian rotations used in projected-seatings.md, using exact integers."""
from argparse import ArgumentParser
from collections import Counter
from math import gcd, isqrt

from sympy import isprime, primerange


def directions(maximum_gap):
    for a in range(1, isqrt(maximum_gap // 4) + 1):
        for b in range(max(1, (a + 19) // 20), a // 5 + 1):
            norm = a*a + b*b
            if 4*norm <= maximum_gap and gcd(a, b) == 1:
                yield a, b, norm


def locally_square(value, ell, residues):
    parity = 0
    while value % ell == 0:
        value //= ell
        parity ^= 1
    if parity:
        return False
    return value % 8 == 1 if ell == 2 else value % ell in residues


def count(population, maximum_gap, test_limit):
    totals = [0, 0, 0]
    example = None
    tests = [(ell, {x*x % ell for x in range(1, ell)}) for ell in primerange(2, test_limit+1)]
    obstructions = Counter()
    highest = 0
    last_candidate = None
    for a, b, norm in directions(maximum_gap):
        z = (population*b*pow(a, -1, norm)) % norm
        step = norm
        if norm % 2:
            if z % 2 == 0:
                z += norm
            step *= 2
        assert z % 2
        quartic = (a*a-b*b)**2 + 64*a*a*b*b
        split = pow(quartic, (population - 1) // 2, population) == 1
        for gap in range(z, maximum_gap+1, step):
            real, rem1 = divmod((a*a-b*b)*population + 2*a*b*gap, norm)
            imag, rem2 = divmod((a*a-b*b)*gap - 2*a*b*population, norm)
            assert rem1 == rem2 == 0 and real % 2 == imag % 2 == 1
            first = (real+gap)//2, (real-gap)//2, population-real
            last = (population+imag)//2
            left, right, other = first
            assert min(first) > 0 and 0 < last < population
            assert left*right == last*(population-last) != other*real
            assert right*(a+b) == (population-last)*(a-b)
            disc = (population-last)**2 - 4*other*real
            assert disc > 0 and (4*norm*norm*disc-gap*gap*quartic) % population == 0
            totals[0] += 1
            totals[1] += split
            root = isqrt(disc)
            if root*root == disc:
                second = ((population-last+root)//2, (population-last-root)//2, last)
                assert min(second) > 0 and second[0]*second[1] == other*real
                totals[2] += 1
                if example is None:
                    example = first, second
            elif split and tests:
                obstruction = next((ell for ell, residues in tests
                                    if not locally_square(disc, ell, residues)), test_limit+1)
                obstructions[obstruction] += 1
                if obstruction > highest:
                    highest = obstruction
                    last_candidate = a, b, gap, first, last, disc
    print(f"p={population} M={maximum_gap} projected={totals[0]} "
          f"nonzero squares mod p={totals[1]} integer squares={totals[2]}")
    if example:
        print("First exact pair", *example)
    if last_candidate is not None:
        print("Nonsquares passing at p, by first obstructing prime:", sorted(obstructions.items()))
        print("Largest first obstruction (bound+1 means unresolved):", highest, last_candidate)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("population", type=int, nargs="?", default=1_000_000_007)
    parser.add_argument("maximum_gap", type=int, nargs="?", default=1_000_000)
    parser.add_argument("--local-tests", type=int, default=0,
                        help="test local squarehood at primes up to this bound for nonsquares passing at p")
    args = parser.parse_args()
    if not isprime(args.population) or args.population <= 2:
        parser.error("the population must be an odd prime")
    if not 1 <= args.maximum_gap <= args.population // 1000:
        parser.error("use a positive opening gap at most p/1000")
    count(args.population, args.maximum_gap, args.local_tests)
