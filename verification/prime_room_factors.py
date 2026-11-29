"""Exact local bounds for prime factorizations on the conic through 37."""

from itertools import product
from math import gcd, prod


def factors(x, y):
    return (x, y, x + y, y - x, x + 2*y, 2*x + 3*y, 2*x + y, 4*x + 5*y)


def norm(x, y):
    return 3*x*x + 7*x*y + 5*y*y


ROOMS = ((0, 7), (1, 2), (4, 3), (3, 5), (6, 4), (0, 2))
SMALL = {2: 6, 3: 4, 5: 3, 7: 3}


def valuation(value, prime, cap):
    count = 0
    while count < cap and value % prime == 0:
        value //= prime
        count += 1
    return count


def minimal_profiles(prime, cap):
    modulus = prime**cap
    # The two charts partition primitive projective pairs over Z/modulus.
    directions = [(u, 1) for u in range(modulus)]
    directions.extend((1, v) for v in range(0, modulus, prime))
    profiles = {
        tuple(valuation(linear, prime, cap) for linear in factors(x, y))
        for x, y in directions if norm(x, y) % prime
    }
    return sorted(
        v for v in profiles
        if not any(w != v and all(a <= b for a, b in zip(w, v)) for w in profiles)
    )


def room_counts(extra):
    return tuple(2 + (i in (1, 5)) + extra[j] + extra[k]
                 for i, (j, k) in enumerate(ROOMS))


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d*d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def normalized(x, y):
    units, content = [], []
    for linear in factors(x, y):
        unit = linear
        for p in SMALL:
            while unit % p == 0:
                unit //= p
        units.append(unit)
        content.append(linear // unit)
    return tuple(content), tuple(units)


def finite_bounds():
    profiles = [minimal_profiles(p, cap) for p, cap in SMALL.items()]
    for p, choices in zip(SMALL, profiles):
        print(f"minimal {p}-adic profiles ({len(choices)}): {choices}")
    patterns = set()
    for choice in product(*profiles):
        extra = tuple(map(sum, zip(*choice)))
        patterns.add(room_counts(extra))
    optimum = min((max(o), sum(o)) for o in patterns)
    least_sum = min(map(sum, patterns))
    best = sorted(o for o in patterns if (max(o), sum(o)) == optimum)
    print("minimum maximum, then minimum total:", optimum)
    print("unconstrained minimum total:", least_sum)
    print("all jointly optimal six-room patterns:", best)
    return set(best)


def search_example(bound, best):
    for y in range(2, bound + 1):
        for x in range(max(1, (3*y)//10 + 1), (9*y + 19)//20):
            if gcd(x, y) != 1:
                continue
            cs, atoms = normalized(x, y)
            counts = room_counts(tuple(sum(valuation(c, p, c.bit_length()) for p in SMALL)
                                       for c in cs))
            if counts not in best or not all(map(is_prime, atoms)):
                continue
            pop = norm(x, y)
            if not is_prime(pop):
                continue
            rooms = tuple(factors(x, y)[j]*factors(x, y)[k]*(3 if i in (1, 5) else 1)
                          for i, (j, k) in enumerate(ROOMS))
            a, b, c, u, v, w = rooms
            assert a+b+c == u+v+w == pop
            assert a*b == (u+v)*w and u*v == (a+b)*c and a*b != u*v
            modulus = prod(p**(1+max(valuation(c, p, c.bit_length()) for c in cs))
                           for p in SMALL)
            print(f"witness X={x}, Y={y}, population={pop}, rooms={rooms}")
            print(f"contents={cs}, primes={atoms}, counts={counts}, CRT modulus={modulus}")
            return
    raise ValueError(f"no example found through height {bound}")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--example-height", type=int)
    args = parser.parse_args()
    optimal_patterns = finite_bounds()
    if args.example_height:
        search_example(args.example_height, optimal_patterns)
