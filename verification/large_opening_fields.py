"""Exact checks for the conic and cubic families of prime handshake reversals."""
from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations
from math import atan, gcd, isqrt, pi, prod, sqrt

import numpy as np
from sympy import Poly, Rational, expand, factorint, isprime, primerange, sieve as prime_sieve, symbols


def conic(x, y):
    first = x*(4*x+5*y), 3*y*(x+y), (x+2*y)*(y-x)
    second = (y-x)*(2*x+3*y), (2*x+y)*(x+2*y), 3*x*(x+y)
    return first, second


def cubic(x, y):
    common = y*y-2*x*y+2*x*x
    first = x*y*(3*y-4*x), 2*y*common, (y-x)*(y-2*x)*(y+2*x)
    second = (y-2*x)*y*(2*y-x), (y-x)*y*(y+2*x), 2*x*common
    return first, second


def quartic(n, d):
    return (n*d)**2 + 4*(d*d-n*n)**2


def check_families():
    x, y = symbols("X Y")
    for histories, population, degrees in (
        (conic, 3*x*x+7*x*y+5*y*y, [4,4,4,4]),
        (cubic, 4*x**3-4*x*x*y-2*x*y*y+3*y**3, [4,8,4,8]),
    ):
        (a, b, c), (u, v, w) = histories(x, y)
        for equality in (a+b+c-population, u+v+w-population, a*b-(u+v)*w, u*v-(a+b)*c):
            assert expand(equality) == 0
        polys = []
        for numerator, denominator in ((a,u+v),(b,u+v),(u,a+b),(v,a+b)):
            fraction = (numerator/denominator).cancel()
            n, d = fraction.as_numer_denom()
            form = Poly(quartic(n, d).subs(y, 1), x)
            assert form.gcd(form.diff()).degree() == 0
            assert all(form.gcd(other).degree() == 0 for other in polys)
            polys.append(form)
        assert [f.degree() for f in polys] == degrees
    polynomial = Poly((4*x**3-4*x*x*y-2*x*y*y+3*y**3).subs(y,1),x)
    assert polynomial.is_irreducible and polynomial.discriminant() == -1200
    z = symbols("Z")
    f = (x*x-y*y)*(2*z-y)-x*z*(z-y)
    assert expand(f.subs(z, Rational(1,2)*x)*4 - (4*y**3-4*y*y*x-2*y*x*x+3*x**3)) == 0


def describe(histories, x, y):
    first, second = histories(x, y)
    p = sum(first)
    assert isprime(p) and p == sum(second)
    a,b,c = first
    u,v,w = second
    assert min(*first,*second) > 0 and a*b == (u+v)*w != u*v == (a+b)*c
    marks = (Fraction(a,u+v),Fraction(b,u+v),Fraction(u,a+b),Fraction(v,a+b))
    support = []
    for mark in marks:
        n,d = mark.as_integer_ratio()
        support.append({ell for ell, exponent in factorint(quartic(n,d)).items() if exponent % 2})
    all_primes = set.union(*support)
    classes = [prod(ell for ell in all_primes if sum(ell in a for a in subset)%2)
               for size in range(1,5) for subset in combinations(support,size)]
    assert len(set(classes)) == 15 and min(classes) > 1
    print(histories.__name__, (x,y), "p", p, "rooms", first, second)
    print("squarefree parts", classes[:4], "least among all 15", min(classes))


def only_forced_squares(n,d):
    common = gcd(n,d)
    n,d = n//common,d//common
    value = quartic(n,d)
    if value % 4 == 0:
        value //= 4
    return all(exponent == 1 for exponent in factorint(value).values())


def density_of_clean_marks(limit):
    """Euler product for the fraction having squarefree marks after removing 4."""
    if limit < 1000:
        raise ValueError("compute all exceptional Euler factors through at least 1000")
    x = symbols("x")
    linear_pairs = ((x,1),(3*(x+1),4*x+5),(1-x,2*x+1),(x+2,2*x+3))
    forms = [Poly(quartic(n,d),x) for n,d in linear_pairs]
    norm = Poly(3*x*x+7*x+5,x)
    exceptional = {int(ell) for f,g in combinations([norm,*forms],2)
                   for ell in factorint(abs(f.resultant(g))) if ell % 60 in (1,17,49,53)}
    assert exceptional == {17,53,61,197,661}

    def allowed_bad_lines(ell):
        bad = set()
        for infinity in (False,True):
            for f in forms:
                # In the second chart only the point at infinity mod ell is new.
                # Reverse four coefficients with their leading/constant positions intact.
                poly = Poly.from_list(f.all_coeffs()[::-1],x) if infinity else f
                q = Poly.from_list(norm.all_coeffs()[::-1],x) if infinity else norm
                for a in ([0] if infinity else range(ell)):
                    if poly.eval(a) % ell or q.eval(a) % ell == 0:
                        continue
                    correction = -int(poly.eval(a)//ell) * pow(int(poly.diff().eval(a)), -1,ell)
                    bad.add((infinity,a+ell*(correction % ell)))
        return len(bad)

    local = {ell: allowed_bad_lines(ell) for ell in sorted(exceptional)}
    scale = 10**25
    lo = hi = scale
    for ell in prime_sieve.primerange(7,limit+1):
        ell = int(ell)
        if ell % 60 not in (1,17,49,53):
            continue
        chi = 1 if ell % 11 in (1,3,4,5,9) else -1
        den = ell*(ell-chi)
        num = den-local.get(ell,16)
        lo,hi = lo*num//den, (hi*num+den-1)//den

    def atan_bounds(t):
        lower = sum((-1)**j*t**(2*j+1)/(2*j+1) for j in range(20))
        return lower, lower+t**41/41

    root = isqrt(11*scale**2)
    angle_lo = atan_bounds(Fraction(root,17*scale))[0]
    angle_hi = atan_bounds(Fraction(root+1,17*scale))[1]
    a,b = atan_bounds(Fraction(1,5)),atan_bounds(Fraction(1,239))
    pi_lo,pi_hi = 16*a[0]-4*b[1],16*a[1]-4*b[0]
    lower = Fraction(lo*(limit-16),scale*limit)*angle_lo/pi_hi
    upper = Fraction(hi,scale)*angle_hi/pi_lo
    # The omitted factors cost at most sum_{n>limit} 16/(n(n-1)) = 16/limit.
    print("Exceptional primes and number of allowed projective roots mod ell^2:", local)
    print(f"Euler product through {limit:,}, density among all primes in [{float(lower):.10%}, {float(upper):.10%}] (rounded).")
    return lower,upper


def conic_census(limit, check_square_factors):
    sieve = np.ones(limit+1, dtype=bool)
    sieve[:2] = False
    for ell in range(2,isqrt(limit)+1):
        if sieve[ell]:
            sieve[ell*ell::ell] = False
    prime_count = int(sieve.sum())
    hits = np.zeros_like(sieve)
    clean = 0
    for y in range(2,isqrt(limit//5)+1):
        x = np.arange(1,y,dtype=np.int64)
        values = 3*x*x+7*x*y+5*y*y
        keep = values <= limit
        x, values = x[keep], values[keep]
        keep = sieve[values]
        x, values = x[keep], values[keep]
        assert not np.any(hits[values])
        hits[values] = True
        if check_square_factors:
            for a in map(int,x):
                marks = ((a,y),(3*(a+y),4*a+5*y),(y-a,2*a+y),(a+2*y,2*a+3*y))
                clean += all(only_forced_squares(n,d) for n,d in marks)
    count = int(hits.sum())
    print(f"Family p=3X^2+7XY+5Y^2, 0<X<Y: {count} of {prime_count} primes <= {limit}.")
    print(f"Observed {count/prime_count:.8f}, limiting density {atan(sqrt(11)/17)/pi:.8f}.")
    if check_square_factors:
        print("Only the forced square factors on all four reduced opening ratios:", clean,
              f"({clean/count:.6%} of this family, {clean/prime_count:.6%} of all primes).")
    bad = sum((Fraction(16,ell*(ell-1)) for ell in primerange(7,10_001)
               if ell%60 in (1,17,49,53)), Fraction(16,10_000))
    assert bad < Fraction(785,10_000)
    print("Upper bound on the limiting excluded fraction within this family", float(bad))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--census", type=int, default=10_000_000)
    parser.add_argument("--square-factors", action="store_true",
                        help="factor each of the four reduced discriminants at primes in the conic family")
    parser.add_argument("--density", type=int, help="evaluate the clean-mark Euler product through this bound")
    args = parser.parse_args()
    if not 2 <= args.census <= 100_000_000:
        parser.error("choose a census limit from 2 to 100 million")
    check_families()
    if args.density:
        density_of_clean_marks(args.density)
    describe(conic,1,2)
    describe(cubic,794,2001)
    conic_census(args.census, args.square_factors)
