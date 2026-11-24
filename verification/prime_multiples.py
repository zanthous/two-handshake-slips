"""Check the finite proof for the first twelve multiples of every prime.

With a prime argument, find its least multiplier among the six room ratios.
Only the optional individual-prime search uses SymPy.
"""

from argparse import ArgumentParser
from fractions import Fraction
from itertools import product
from math import gcd, isqrt

from prime_candidates import reduced_basis, room_certificate


Q = Fraction
FAMILIES = ((1, 6), (2, 9), (3, 12))  # r, multiplier bound for r/(r+1) and its inverse
RATIOS = tuple(pair for r, _ in FAMILIES for pair in ((r, r + 1), (r + 1, r)))
DOMAIN = (Q(-3), Q(1))
COEFFICIENT_LIMIT = 12


def population(A, B, x, y):
    return A * (y * y - x * x) - B * x * y


def slope_intervals(r, d):
    """Positive room directions, with all rational equal-slip directions removed."""
    s = Q(r, d)
    edge = 1 / (1 + s)
    corner = (1 - s) / s
    intervals = [(Q(0), edge)]
    if r < d:
        intervals = [(Q(0), min(edge, corner)), (max(edge, min(1, corner)), max(1, corner))]
    for left, right in intervals:
        if left < right:
            cuts = sorted({left, right, *(z for z in (s, 1 - s) if left < z < right)})
            yield from zip(cuts, cuts[1:])


def preimages(x, y, intervals):
    """Open intervals where the ratio of two linear polynomials lies in a target."""
    u, v = x
    w, z = y
    for low, high in intervals:
        cuts = set(DOMAIN)
        for slope, constant in ((u - low*w, v - low*z), (u - high*w, v - high*z), (w, z)):
            if slope:
                root = Q(-constant, slope)
                if DOMAIN[0] < root < DOMAIN[1]:
                    cuts.add(root)
        ordered = sorted(cuts)
        for left, right in zip(ordered, ordered[1:]):
            mid = (left + right) / 2
            denominator = w * mid + z
            if denominator and low < (u * mid + v) / denominator < high:
                yield left, right


def complement(intervals):
    """Closed gaps, including single points between abutting open intervals."""
    end = DOMAIN[0]
    for left, right in sorted(intervals):
        if left >= end:
            yield end, left
        end = max(end, right)
    yield end, DOMAIN[1]


def reduced_forms(discriminant):
    for a in range(1, isqrt(discriminant // 3) + 1):
        for b in range(1 - a, a + 1):
            c, remainder = divmod(b*b - discriminant, 4*a)
            if not remainder and gcd(a, b, c) == 1:
                yield a, b, c


def division_lines(A, B, a, b, c):
    """For every possible basis mod 3, pull back x=y and x=-y to coefficients."""
    cases = set()
    residues = tuple(product(range(3), repeat=2))
    for (ux, uy), (vx, vy) in product(residues, repeat=2):
        det = (ux*vy - uy*vx) % 3
        if not det:
            continue
        aa = population(A, B, ux, uy)
        cc = population(A, B, vx, vy)
        bb = population(A, B, ux + vx, uy + vy) - aa - cc
        if any(value % 3 for value in (aa - det*a, bb - det*b, cc - det*c)):
            continue
        def line(sign):
            return frozenset((i, j) for i, j in residues
                             if ((ux - sign*uy)*i + (vx - sign*vy)*j) % 3 == 0)
        cases.add((line(1), line(-1)))
    return cases


def covered_intervals(r, limit, a, b, c, plus, minus):
    d = r + 1
    A, B = d*d - r*r, r*d
    direct = tuple(slope_intervals(r, d))
    inverse = tuple(slope_intervals(d, r))
    for j in range(COEFFICIENT_LIMIT + 1):
        for i in range(-COEFFICIENT_LIMIT, COEFFICIENT_LIMIT + 1):
            if gcd(i, j) != 1 or (j == 0 and i < 0):
                continue
            multiple = abs(a*i*i + b*i*j + c*j*j)
            if multiple > limit and (r != 3 or multiple > 3*limit or multiple % 3):
                continue
            k = 2*a*i + b*j
            x = (k + B*j, -2*A*j)
            y = (-2*A*j, k - B*j)
            neg_y = (-y[0], -y[1])
            residue = (i % 3, j % 3)
            if multiple <= limit or residue in plus:
                yield from preimages(x, y, direct)
            if multiple <= limit or residue in minus:
                yield from preimages(neg_y, x, direct)
            if multiple <= limit:
                yield from preimages(y, x, inverse)
                yield from preimages(x, neg_y, inverse)


def check_family(r, limit):
    d = r + 1
    A, B = d*d - r*r, r*d
    cases_checked = isolated = 0
    candidate_sizes = set()
    for a, b, c in reduced_forms(4*A*A + B*B):
        cases = division_lines(A, B, a, b, c) if r == 3 else [((), ())]
        for plus, minus in cases:
            cases_checked += 1
            vertex = Q(-7*B, 2*(7*A + 6*a))
            covered = covered_intervals(r, limit, a, b, c, plus, minus)
            for left, right in complement(covered):
                peak = max(left, min(right, vertex))
                if 7*population(A, B, peak, 1) < 6*a*(1 + peak*peak):
                    continue
                if left != right:
                    raise ArithmeticError(f"Uncovered interval {left}, {right} at {(r,a,b,c)}")
                isolated += 1
                size, remainder = divmod(population(A, B, left.numerator, left.denominator), a)
                if not remainder:
                    candidate_sizes.add(size)
                    if size > 17 and all(size % k for k in range(2, isqrt(size) + 1)):
                        raise ArithmeticError(f"Uncovered prime {size} at {(r,a,b,c)}")
    return cases_checked, isolated, sorted(candidate_sizes)


def direct_witness(n, r, d):
    """Independent exhaustive search using n=dk+rl and the quadratic for u,v."""
    for k in range(1, (n - 1) // d + 1):
        l, remainder = divmod(n - d*k, r)
        c = (d - r)*(k - l)
        if remainder or c <= 0:
            continue
        a, b, w = r*k, d*l, r*l
        discriminant = (d*k)**2 - 4*(n - c)*c
        if discriminant < 0 or a*b == (n - c)*c:
            continue
        z = isqrt(discriminant)
        if z*z == discriminant and (d*k - z) % 2 == 0:
            u = (d*k - z) // 2
            v = d*k - u
            if u > 0:
                return a, b, c, u, v, w
    return None


def first_direct(p, limit=12):
    for m in range(1, limit + 1):
        for r, d in RATIOS:
            rooms = direct_witness(m*p, r, d)
            if rooms is not None:
                return m, r, d, rooms
    return None


def has_any_seating(n):
    """List the two receipts for every ordered choice of the last room."""
    seen = set()
    for c in range(1, n - 1):
        for a in range(1, (n - c) // 2 + 1):
            slips = (a*(n-c-a), (n-c)*c)
            if slips[0] != slips[1] and slips[::-1] in seen:
                return True
            seen.add(slips)
    return False


def check_certificate(p, result):
    m, r, d, rooms = result
    a, b, c, u, v, w = rooms
    if not (1 <= m <= 12 and min(rooms) > 0 and gcd(*rooms) == 1
            and a*d == r*(u + v) and a + b + c == u + v + w == m*p
            and a*b == (u + v)*w and u*v == (a + b)*c and a*b != u*v):
        raise ArithmeticError(f"Invalid witness for {p}: {result}")


def verify_proof():
    if any(has_any_seating(n) for n in range(1, 18)) or not has_any_seating(18):
        raise ArithmeticError("The first successful party size should be 18")
    if any(has_any_seating(7*m) for m in range(1, 12)) or not has_any_seating(84):
        raise ArithmeticError("The first successful multiple of seven should be 84")
    print("All room arrangements checked: first success 18, first successful multiple of 7 is 84")
    expected_counts = {1: (4, 6), 2: (8, 4), 3: (10, 17)}
    for r, limit in FAMILIES:
        cases, points, sizes = check_family(r, limit)
        if (cases, points) != expected_counts[r]:
            raise ArithmeticError(f"Interval certificate counts changed for {r}/{r+1}")
        print(f"{r}/{r+1} and inverse: bound {limit}, {cases} basis cases, "
              f"{points} isolated gaps, integral candidate sizes {sizes}")
    for p in (2, 3, 5, 7, 11, 13, 17, 193, 14753):
        result = first_direct(p)
        if result is None or (p in (193, 14753) and result[0] != 12):
            raise ArithmeticError(f"Small-prime check failed at {p}")
        check_certificate(p, result)
        print(f"p = {p}: {result[0]}p, rooms {result[3][:3]} and {result[3][3:]}")


def least_multiplier(p):
    """Exhaust all primitive witnesses up to 12p for the six designated ratios."""
    from sympy import isprime, sqrt_mod

    if not isprime(p):
        raise ValueError("The guest count must be prime.")
    if p <= 17:
        return first_direct(p)
    best = None
    for r, d in RATIOS:
        A, B = d*d - r*r, r*d
        roots = sqrt_mod(4*A*A + B*B, p, all_roots=True)
        if not roots:
            continue
        # |F|/(x²+y²) is a sinusoid in twice the angle, up to absolute value.
        # On each sign interval it attains its minimum at an endpoint.
        endpoints = {t for interval in slope_intervals(r, d) for t in interval}
        minimum = min(abs(population(A, B, t, 1)) / (1 + t*t) for t in endpoints)
        content_bound = abs(r*(d - r)*(r*r + r*d - d*d))
        limit = best[0] - 1 if best else 12
        radius_sq = int(limit*p*content_bound / minimum)
        for root in roots:
            slope = (int(root) - B) * pow(2*A, -1, p) % p
            (ux, uy), (vx, vy) = reduced_basis(p, slope)
            # Cramer's rule bounds both coefficients in the Euclidean disk.
            imax = isqrt(radius_sq * (vx*vx + vy*vy)) // p
            jmax = isqrt(radius_sq * (ux*ux + uy*uy)) // p
            for j in range(jmax + 1):
                for i in range(-imax, imax + 1):
                    x, y = i*ux + j*vx, i*uy + j*vy
                    if x*y <= 0 or x*x + y*y > radius_sq or gcd(x, y) != 1:
                        continue
                    x, y = abs(x), abs(y)
                    content = gcd(r, y-x)*gcd(d-r, x)*gcd(r*r+r*d-d*d, d*x-r*y)
                    m, remainder = divmod(abs(population(A, B, x, y)), content*p)
                    if remainder or not 1 <= m <= limit:
                        continue
                    rooms = room_certificate(m*p, r, d, x, y)
                    if rooms is not None:
                        best = m, r, d, rooms
                        check_certificate(p, best)
                        if m == 1:
                            return best
                        limit = m - 1
    if best is None:
        raise ArithmeticError(f"No witness through 12p found at {p}")
    return best


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("prime", type=int, nargs="?")
    args = parser.parse_args()
    if args.prime is None:
        verify_proof()
    else:
        m, r, d, rooms = least_multiplier(args.prime)
        print(f"Multiplier {m}, population {m*args.prime}, opening ratio {r}/{d}")
        print(f"Rooms {rooms[:3]} and {rooms[3:]}, slips {rooms[0]*rooms[1]} and {rooms[3]*rooms[4]}")
