"""Exact positive near-reversals, modular lifts and the three-digit toy problem."""
from argparse import ArgumentParser
from math import gcd, isqrt

from prime_candidates import reduced_basis


def digit_rows(p):
    """All three-digit power-of-two bases and their marked first histories."""
    bits = p.bit_length()-1
    for k in range(bits//3+1, bits//2+1):
        d = 1 << k
        h, j = divmod(p, d)
        yield d, h, j


def defect(p, rooms):
    a, b, c, u, v, w = rooms
    if not (min(rooms) > 0 and a+b+c == u+v+w == p and a*b == (p-w)*w
            and c*(p-c) != w*(p-w)):
        raise ArithmeticError(f"invalid first reversal or equal target slips: {rooms}")
    return c*(p-c)-u*v


def two_handshakes(p):
    if p <= 11 or p % 3 == 0:
        raise ValueError("the construction needs a total above 11 coprime to 3")
    if p % 3 == 1:
        h = (p+2)//3
        rooms = h, 2*h-4, 2, 3, 2*h-3, h-2
        expected = 1
    else:
        h = (p-2)//3
        rooms = 2*h, 3, h-1, 2*h-1, h+1, 2
        expected = -2
    if defect(p, rooms) != expected:
        raise ArithmeticError("incorrect slip difference")
    return rooms


def slopes(p, r, d):
    from sympy import sqrt_mod
    D = (r*d)**2 + 4*(d*d-r*r)**2
    inv = pow(2*d, -1, p)
    return [int((s-d*r)*inv % p) for s in sqrt_mod(D, p, all_roots=True)]


def row_data(p, r, d, j, u):
    h, remainder = divmod(p-r*j, d)
    if remainder:
        raise ArithmeticError("point outside the first-history congruence")
    c = (d-r)*(h-j)
    return r*h, d*j, c, u, d*h-u, r*j


def record(p, rooms, best):
    a, b, c, u, v, w = rooms
    if min(rooms) <= 0 or c == w or c+w == p:
        return
    q, rem = divmod(defect(p, rooms), p)
    if rem:
        raise ArithmeticError("the modular lift lost divisibility")
    sign = (q > 0)-(q < 0)
    if sign not in best or abs(q) < abs(best[sign][0]):
        best[sign] = q, rooms


def exhaustive_lifts(p, r, d, slope, best):
    """Both modular branches are passed separately. Positive j and u are below p."""
    start = p*pow(r, -1, d) % d if d > 1 else 0
    last = (p-1)//(r+d) if r < d else (p-1)//r
    for j in range(start or d, last+1, d):
        u = slope*j % p
        record(p, row_data(p, r, d, j, u), best)


def adjacent_to_roots(a, b, c):
    """Integer neighbours on both sides of every real root, without floating point."""
    if a == 0:
        if b:
            n = -c//b
            yield from (n, n+1)
        return
    delta = b*b-4*a*c
    if delta < 0:
        return
    root = isqrt(delta)
    for signed in {root, -root}:
        n = (-b+signed)//(2*a)
        # Replacing sqrt(delta) with its floor moves the real root by < 1/2.
        yield from (n-1, n, n+1)


def coeffs(at_zero, at_one, at_minus_one):
    return (at_one+at_minus_one)//2-at_zero, (at_one-at_minus_one)//2, at_zero


def tangent_lifts(p, r, d, slope, radius, best):
    # (j,u)=offset+Z*B1+Z*B2. Every point obeys both linear congruences.
    start = p*pow(r, -1, d) % d if d > 1 else 0
    offset = start, slope*start % p
    (u1, j1), (u2, j2) = reduced_basis(p, (d*slope) % p, spacing=d)
    B1, B2 = (j1, u1), (j2, u2)

    def lattice_point(i, k):
        return (offset[0]+i*B1[0]+k*B2[0], offset[1]+i*B1[1]+k*B2[1])

    def polynomial(i, k):
        _, _, c, u, v, _ = row_data(p, r, d, *lattice_point(i, k))
        q, rem = divmod(c*(p-c)-u*v, p)
        if rem:
            raise ArithmeticError("nonintegral lattice polynomial")
        return q

    C = polynomial(0, 0)
    A, B, _ = coeffs(C, polynomial(1, 0), polynomial(-1, 0))
    E, F, _ = coeffs(C, polynomial(0, 1), polynomial(0, -1))
    H = polynomial(1, 1)-A-B-C-E-F
    D = (r*d)**2 + 4*(d*d-r*r)**2
    K = r*(d-r)*(d*d-d*r-r*r)
    if H*H-4*A*E != D or A*F*F-H*B*F+E*B*B+D*C != K*p:
        raise ArithmeticError("incorrect affine quadratic invariants")
    for i in range(radius+1):
        for k in range(-radius, radius+1):
            if gcd(i, k) != 1 or (i == 0 and k < 0):
                continue
            # Complete (i,k) to a unimodular basis: i*n-k*m=1.
            if k == 0:
                m, n = 0, 1
            else:
                n = pow(i, -1, abs(k))
                m = (i*n-1)//k
            aa = A*i*i+H*i*k+E*k*k
            b0, b1 = B*i+F*k, 2*A*i*m+H*(i*n+k*m)+2*E*k*n
            c1, c2 = B*m+F*n, A*m*m+H*m*n+E*n*n
            # On the row with index s, the defect divided by p is
            # aa*t^2+(b0+b1*s)*t+(C+c1*s+c2*s^2).
            # Its discriminant vanishes exactly on a tangent row.
            tangencies = adjacent_to_roots(b1*b1-4*aa*c2, 2*b0*b1-4*aa*c1, b0*b0-4*aa*C)
            rows = {s+step for s in tangencies for step in (-1, 0, 1)}
            for s in rows:
                for t in adjacent_to_roots(aa, b0+b1*s, C+c1*s+c2*s*s):
                    point = lattice_point(i*t+m*s, k*t+n*s)
                    record(p, row_data(p, r, d, *point), best)


def check_short_constructions(limit):
    from pair_model import primes_through
    primes = [int(p) for p in primes_through(limit)]
    toy_failures = []
    distinct_failures = []
    for p in primes:
        marked = list(digit_rows(p))
        if not marked:
            toy_failures.append(p)
        if len(marked) != sum(d*d <= p < d**3 for d in
                              (1 << k for k in range(1, p.bit_length()))):
            raise ArithmeticError("base count")
        distinct = 0
        for d, h, j in marked:
            if not (0 < j < d <= h < d*d and gcd(h, j) == 1 and p == d*h+j):
                raise ArithmeticError("base representation")
            a, b, c, w = h, d*j, (d-1)*(h-j), j
            if not (a+b+c == p and a*b == (p-w)*w and c+w < p):
                raise ArithmeticError("digit first history")
            if (c == w) != (p == d*d+d-1):
                raise ArithmeticError("equal final rooms in the toy")
            distinct += c != w
        if not distinct:
            distinct_failures.append(p)
        if p > 11:
            two_handshakes(p)
    if toy_failures != [p for p in (2, 3, 11, 13) if p <= limit]:
        raise ArithmeticError(f"unexpected toy exceptions: {toy_failures}")
    if distinct_failures != [p for p in (2, 3, 5, 11, 13, 19, 71) if p <= limit]:
        raise ArithmeticError(f"unexpected distinct-slip toy exceptions: {distinct_failures}")
    print(f"Checked the digit toy and short constructions at {len(primes):,} primes through {limit:,}.")


if __name__ == "__main__":
    from sympy import isprime
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("primes", nargs="*", type=int)
    cli.add_argument("--check-through", type=int, default=0)
    cli.add_argument("--radius", type=int, default=5, help="primitive basis directions for tangent rows")
    cli.add_argument("--exhaustive", action="store_true", help="test every lift for the stated ratios")
    cli.add_argument("--ratio", type=str, action="append", help="try r/d; default 1/2, 2/3 and 3/4")
    cli.add_argument("--height", type=int, help="try every reduced opening 0 < r < d up to this denominator")
    args = cli.parse_args()
    if args.radius < 1 or (args.height is not None and args.height < 2):
        cli.error("choose a positive direction radius and a height of at least two")
    if args.check_through:
        check_short_constructions(args.check_through)
    if args.height and args.ratio:
        cli.error("choose either --height or explicit ratios")
    if args.height:
        ratios = [(r, d) for d in range(2, args.height+1) for r in range(1, d) if gcd(r, d) == 1]
    else:
        ratios = []
        for item in args.ratio or ["1/2", "2/3", "3/4"]:
            try:
                r, d = map(int, item.split("/"))
            except ValueError:
                cli.error("write each opening ratio as two integers r/d")
            ratios.append((r, d))
    for p in args.primes:
        if p <= 17 or not isprime(p):
            cli.error("the modular construction takes primes above 17")
        best = {}
        for r, d in ratios:
            if not (0 < r < p and 0 < d < p and r != d and gcd(r, d) == 1):
                cli.error("each ratio must be reduced, positive, unequal to one and smaller than p in both coordinates")
            for slope in slopes(p, r, d):
                if args.exhaustive:
                    exhaustive_lifts(p, r, d, slope, best)
                else:
                    tangent_lifts(p, r, d, slope, args.radius, best)
        print(f"p={p}, digit witnesses={len(list(digit_rows(p)))}, two-handshake rooms={two_handshakes(p)}")
        for sign in sorted(best):
            print("  signed error / p and rooms:", *best[sign])
        if not best:
            print("  No positive modular lift found in the chosen search.")
