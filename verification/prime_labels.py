"""Find all positive solutions at a prime, or construct an exact signed solution."""

from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction
from math import gcd, isqrt
import sys

from prime_candidates import reduced_basis, room_certificate
from prime_multiples import population


def canonical(rooms):
    a, b, c, u, v, w = rooms
    return tuple(sorted(((min(a, b), max(a, b), c), (min(u, v), max(u, v), w))))


def signed_scales(p, rooms):
    """Return every possible unreduced population divided by the given prime."""
    a, b, c, u, v, w = rooms
    if (min(rooms) <= 0 or a+b+c != p or u+v+w != p or
            a*b != (u+v)*w or u*v != (a+b)*c or a*b == u*v):
        raise ValueError(f"Invalid pair of histories at {p}: {rooms}")
    scales = set()
    for first in {a, b}:
        divisor = gcd(first, u+v)
        r, d = first // divisor, (u+v) // divisor
        for second in {u, v}:
            divisor = gcd(second, a+b)
            x, y = second // divisor, (a+b) // divisor
            total = (d*d-r*r)*(y*y-x*x) - r*d*x*y
            g = gcd(r, y-x)*gcd(d-r, x)*gcd(r*r+r*d-d*d, d*x-r*y)
            if abs(total) != p*g:
                raise ArithmeticError("The content formula disagrees with the given rooms")
            scales.add(total // p)
    return scales


def positive_solutions(p):
    """Enumerate every unordered pair of positive histories using ratios below sqrt(p)."""
    # The modulus is prime. Distinct positive reduced fractions in this box
    # have nonzero cross-difference strictly smaller than p.
    bound = isqrt(p - 1)
    inverses = [0] + [pow(d, -1, p) for d in range(1, bound + 1)]
    choices = defaultdict(list)
    for d in range(1, bound + 1):
        for r in range(1, bound + 1):
            if r == d or gcd(r, d) != 1:
                continue
            label = (r*inverses[d] - d*inverses[r]) % p
            if label not in (0, 1, p - 1):
                choices[label].append((r, d))

    solutions = set()
    for label, ratios in choices.items():
        if len(ratios) > 2:
            raise ArithmeticError("More roots than the quadratic permits")
        inverse = pow(label, -1, p)
        if inverse < label:
            continue
        for r, d in ratios:
            for x, y in choices.get(inverse, ()):
                rooms = room_certificate(p, r, d, x, y)
                if rooms:
                    if rooms[2] % p != label*rooms[5] % p:
                        raise ArithmeticError("A reconstructed last-room label disagrees")
                    solutions.add(canonical(rooms))
    return solutions


def small_fraction(p, slope):
    """Recover the unique positive reduced fraction of height < sqrt(p), if any."""
    (ux, uy), (vx, vy) = reduced_basis(p, slope)
    bound = isqrt(p - 1)
    candidates = [(ux, uy)] + [(vx + i*ux, vy + i*uy) for i in range(-2, 3)]
    for x, y in candidates:
        if x*y > 0 and max(abs(x), abs(y)) <= bound and gcd(x, y) == 1:
            return abs(x), abs(y)
    return None


def fixed_ratio(p, r, d):
    """Find every positive history pair with the specified reduced opening ratio."""
    from sympy import sqrt_mod

    if not 0 < r < p or not 0 < d < p or gcd(r, d) != 1:
        return set()
    A, B = d*d - r*r, r*d
    if A % p == 0 or p == 2:
        return set()
    result = set()
    inverse = pow(2*A, -1, p)
    for root in sqrt_mod(4*A*A + B*B, p, all_roots=True):
        t = (int(root) - B)*inverse % p
        small = small_fraction(p, t)
        if small:
            rooms = room_certificate(p, r, d, *small)
            if rooms:
                result.add(canonical(rooms))
    return result


def fixed_pencil(p, k, l):
    """Find every positive history pair with (1-s-t)/(st) equal to k/l."""
    from sympy import sqrt_mod

    result = set()
    if p <= 5 or not l or k == -l:
        return result
    parameter = Fraction(k, l)
    # Swapping both opening rooms changes the parameter by this involution.
    for slope in {parameter, -parameter/(parameter + 1)}:
        k, l = slope.numerator, slope.denominator
        A, B = k*k-l*l, k*k+k*l+l*l
        if l % p == 0 or A % p == 0:
            continue
        delta = (k*k-k*l-l*l)*(k*k-5*k*l-5*l*l)
        inverse = pow(2*A, -1, p)
        for root in sqrt_mod(delta, p, all_roots=True):
            residue = (int(root) - B)*inverse % p
            small = small_fraction(p, residue)
            if not small:
                continue
            x, y = small
            denominator = k*x + l*y
            if not denominator:
                continue
            t = Fraction(l*(y-x), denominator)
            if t <= 0:
                continue
            rooms = room_certificate(p, x, y, t.numerator, t.denominator)
            if rooms:
                result.add(canonical(rooms))
    return result


def centered_basis(p, h, A, B):
    """Return the oriented basis used in the finite quadratic-form reduction."""
    (ux, uy), (vx, vy) = reduced_basis(p, h)
    if ux*vy - uy*vx < 0:
        vx, vy = -vx, -vy
    if population(A, B, ux, uy) < 0:
        ux, uy, vx, vy = -uy, ux, -vy, vx
    a = population(A, B, ux, uy) // p
    mixed = (2*A*(uy*vy - ux*vx) - B*(ux*vy + uy*vx)) // p
    centered = a - (a - mixed) % (2*a)
    shift = (centered - mixed) // (2*a)
    return (ux, uy), (vx + shift*ux, vy + shift*uy)


def signed_solution(p):
    """Construct a primitive, nondegenerate signed solution, with all |rooms| < 200p."""
    from sympy import isprime, sqrt_mod

    if p <= 19 or not isprime(p):
        raise ValueError("The signed construction requires a prime above 19")
    for r, divisors in ((1, (1, 2)), (2, (1, 2, 3)), (3, (1, 3, 4, 5))):
        d = r + 1
        A, B = d*d - r*r, r*d
        roots = sqrt_mod(4*A*A + B*B, p, all_roots=True)
        if not roots:
            continue
        h = (int(roots[0]) - B)*pow(2*A, -1, p) % p
        (ux, uy), (vx, vy) = centered_basis(p, h, A, B)
        for i, j in ((1, 0), (1, 1), (-1, 1)):
            x, y = i*ux + j*vx, i*uy + j*vy
            if abs(population(A, B, x, y)) // p not in divisors:
                continue
            for num, den, xx, yy in ((r, d, x, y), (r, d, -y, x),
                                     (d, r, y, x), (d, r, x, -y)):
                rooms = room_certificate(p, num, den, xx, yy, signed=True)
                if rooms is None:
                    continue
                if gcd(*rooms) != 1 or max(map(abs, rooms)) >= 200*p:
                    raise ArithmeticError("Signed witness violates its size or gcd bound")
                return num, den, rooms
        raise ArithmeticError(f"Split family {r}/{d} failed at {p}")
    raise ArithmeticError(f"No discriminant split at {p}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("prime", type=int)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--signed", action="store_true",
                      help="construct one signed witness using SymPy")
    mode.add_argument("--audit-pairs", action="store_true",
                      help="read six positive rooms per line and report raw population multipliers")
    mode.add_argument("--pencil", type=int, nargs=2, metavar=("K", "L"),
                      help="find all positive pairs with (1-s-t)/(st) = K/L")
    args = parser.parse_args()
    p = args.prime
    if args.audit_pairs:
        seen = set()
        positive_unit = negative_unit = 0
        minimum = None
        for line in sys.stdin:
            rooms = tuple(map(int, line.split()))
            scales = signed_scales(p, rooms)
            pair = canonical(rooms)
            if pair in seen:
                raise ValueError(f"Repeated pair: {pair}")
            seen.add(pair)
            positive_unit += 1 in scales
            negative_unit += -1 in scales
            smallest = min(map(abs, scales))
            minimum = smallest if minimum is None else min(minimum, smallest)
        print(f"{len(seen)} pairs, {positive_unit} with raw total +p, "
              f"{negative_unit} with raw total -p, minimum absolute multiplier {minimum}")
    elif args.signed:
        print(signed_solution(p))
    else:
        if p < 2 or any(p % k == 0 for k in range(2, isqrt(p) + 1)):
            parser.error("Choose a prime population")
        if args.pencil and not args.pencil[1]:
            parser.error("Choose a nonzero denominator for the conic parameter")
        result = fixed_pencil(p, *args.pencil) if args.pencil else positive_solutions(p)
        for left, right in sorted(result):
            print(left, right)
        print(f"{len(result)} unordered pairs of histories")
