"""Exact finite checks for fixed-quadratic-fields.md, in the field Q(sqrt(10))."""
from fractions import Fraction as Q
from math import isqrt

from sympy import divisor_count, factorint

from prime_multiples import slope_intervals


def add(P, Qpoint):
    if P is None:
        return Qpoint
    if Qpoint is None:
        return P
    x, y = P
    u, v = Qpoint
    if x == u and y == -v:
        return None
    slope = ((3*x*x - 140*x + 1600)/(2*y) if P == Qpoint else (v-y)/(u-x))
    w = slope*slope + 70 - x - u
    return w, slope*(x-w)-y


def ratio(P):
    square = P[0] / 40
    r, d = isqrt(square.numerator), isqrt(square.denominator)
    assert Q(r*r, d*d) == square
    return r, d


def check_area(r, d):
    """Bound exp(2 L_s) using rational intervals for sqrt(10)."""
    A, B = d*d-r*r, r*d
    delta = B*B + 4*A*A
    f = isqrt(delta//40)
    assert delta == 40*f*f
    den = 10**14
    u = isqrt(10*den*den)
    roots = Q(u, den), Q(u+1, den)

    def absolute_interval(a, b):
        lo, hi = sorted(a + b*t for t in roots)
        if lo <= 0 <= hi:
            raise ValueError("increase precision at a sector endpoint")
        return sorted((abs(lo), abs(hi)))

    def slope_image(t):
        a, b = 2*A*t.denominator-B*t.numerator, 2*f*t.numerator
        lo, hi = absolute_interval(a, -b)
        lower, upper = absolute_interval(a, b)
        return lo/upper, hi/lower

    bound = Q(1)
    for left, right in slope_intervals(r, d):
        l1, l2 = slope_image(left)
        r1, r2 = slope_image(right)
        bound *= max(l2/r1, r2/l1)
    return bound


def main():
    P = Q(10), Q(100)
    R = P
    for _ in range(4):
        R = add(R, R)
    H = max(abs(R[0].numerator), R[0].denominator)
    resultant = 2**36 * 3**2 * 5**14
    assert H**3 > 2**900 * 400 * resultant
    print("The canonical-height lower bound at 16P passed.")
    R = None
    for n in range(1, 10):
        R = add(R, P)
        if n % 2 == 0:
            continue
        r, d = ratio(R)
        print(f"n = {n}, opening ratio {r}/{d} and its reciprocal")
        if n > 7:
            assert max(r, d) > 10**16
            continue
        delta = (r*d)**2 + 4*(r*r-d*d)**2
        f = isqrt(delta // 40)
        assert delta == 40*f*f
        contents = [int(divisor_count(abs(a*(b-a)*(a*a+a*b-b*b)))) for a,b in ((r,d), (d,r))]
        print("  conductor factors", factorint(f), "divisor counts", *contents)
        if n == 3:
            for a,b in ((r,d), (d,r)):
                limit = check_area(a,b)
                assert limit < 7
                print(f"  exp(2 L) < {float(limit) + 1e-7:.7f}")


if __name__ == "__main__":
    main()
