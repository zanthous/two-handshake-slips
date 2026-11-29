"""Check two reformulations of the reversal equations against known pair counts.

1. Divisor form.  A pair of histories at total p with final rooms c, w exists
   exactly when both quadratics
       T^2 - (p - c - 2w) T + c w      and      T^2 - (p - 2c - w) T + c w
   split over the integers.  Their roots are (a - w, b - w) and (u - c, v - c).

2. Golden form.  Write a - w = z1 z2, b - w = z3 z4, u - c = z1 z3, v - c = z2 z4.
   With G(x, y) = x^2 - 3xy + y^2 and sigma = c + w,
       G(z1, z4) G(z2, z3) = -G(p, sigma),   (z1 + z4)(z2 + z3) + 3 sigma = 2p,
       c - w = (z1 - z4)(z2 - z3),            c w = z1 z2 z3 z4.

    python golden_form_check.py 6971 9371 13999
    python golden_form_check.py --bound 1 523597
"""
from functools import lru_cache
from math import gcd, isqrt

import numpy as np


def G(x, y):
    return x*x - 3*x*y + y*y


def is_square(values):
    roots = np.rint(np.sqrt(np.maximum(values, 0).astype(np.float64))).astype(np.int64)
    return (values >= 0) & (roots*roots == values), roots


def pairs(p):
    found = []
    w = np.arange(1, p, dtype=np.int64)
    for c in range(1, p):
        s1, s2 = p - c - 2*w, p - 2*c - w
        ok1, r1 = is_square(s1*s1 - 4*c*w)
        ok2, r2 = is_square(s2*s2 - 4*c*w)
        keep = ok1 & ok2 & (w != c) & (w + c != p) & (w > c)
        for wi, x, y in zip(w[keep].tolist(), r1[keep].tolist(), r2[keep].tolist()):
            e1, e2 = (p - c - 2*wi + x)//2, (p - c - 2*wi - x)//2
            f1, f2 = (p - 2*c - wi + y)//2, (p - 2*c - wi - y)//2
            a, b, u, v = e1 + wi, e2 + wi, f1 + c, f2 + c
            if min(a, b, u, v) <= 0:
                continue
            assert a + b + c == p == u + v + wi and a*b == (u + v)*wi and u*v == (a + b)*c
            found.append((c, wi, e1, e2, f1, f2))
    return found


def golden_identity(p, c, w, e1, e2, f1, f2):
    """Recover signed z1..z4 and check the fixed-field identity before taking norms."""
    z1 = gcd(e1, f1)
    z2, z3 = e1//z1, f1//z1
    if not z2 or f2 % z2:
        return False
    z4 = f2//z2
    if z3*z4 != e2:
        return False
    sigma = c + w
    # Pairs below give coefficients in the basis 1, phi.
    def mul(x, y):
        a, b = x
        s, t = y
        return a*s+b*t, a*t+b*s+b*t
    div = gcd(e2+w, p-w)
    j, h = (e2+w)//div, (p-w)//div
    product = mul((z1-z4,-z4), (z2-z3,-z3))
    denominator = mul((0,1), (p-sigma,-sigma))
    return (mul(product,(h,-j)) == mul(denominator,(j-h,-j))
            and G(z1, z4)*G(z2, z3) == -G(p, sigma) and (z1 + z4)*(z2 + z3) + 3*sigma == 2*p
            and c - w == (z1 - z4)*(z2 - z3) and c*w == z1*z2*z3*z4)


def bounded_slopes(p, bound):
    """All reduced slopes j/h below height p with denominator-ideal norm <= bound."""
    for j0 in range(1, isqrt(5*bound)+1):
        for h0 in range(1,j0+1):
            if gcd(h0,j0)!=1:
                continue
            norm = abs(h0*h0-h0*j0-j0*j0)
            minimum = norm//5 if norm%5==0 else norm
            if minimum>bound:
                continue
            j, h = j0, h0
            while max(j,h)<p:
                if j!=h:
                    yield j,h
                j,h = h,h+j


def epsilon_class(j, h):
    """Return k, sign, signed N(omega) for the balanced factorization of epsilon."""
    if j<=0 or h<=0 or gcd(j,h)!=1:
        raise ValueError("a positive reduced opening ratio is required")
    a,b = h,-j
    ramified = (a*a+a*b-b*b)%5==0
    if ramified:
        a,b = (-a+2*b)//5,(2*a+b)//5  # divide by sqrt(5) = 2 phi - 1
    def larger(x,y):
        return y*(2*x+y)<=0
    k=0
    while larger(b,a+b):
        a,b=b,a+b
        k+=1
    while not larger(a,b):
        a,b=b-a,a
        k-=1
    sign = (-1 if k%2 else 1)*(1 if ramified else -1)
    return k,sign,a*a+a*b-b*b


def bounded_pairs(p, bound):
    """Exhaust all seating pairs with any epsilon denominator norm at most bound."""
    from prime_labels import fixed_ratio
    result = set()
    for j,h in bounded_slopes(p,bound):
        result.update(fixed_ratio(p,j,h))
    return result


@lru_cache(maxsize=4096)
def certified_prime(n):
    """Prove primes above the deterministic 64-bit range by Lucas's criterion."""
    from sympy import factorint, isprime
    if n<2**64:
        return bool(isprime(n))
    if not isprime(n):
        return False
    if ((n+1)&n)==0:
        exponent=n.bit_length()
        if not certified_prime(exponent):
            return False
        residue=4
        for _ in range(exponent-2):
            residue=(residue*residue-2)%n
        return residue==0
    factors=factorint(n-1)
    product=1
    for q,e in factors.items():
        q,e=int(q),int(e)
        if not certified_prime(q):
            raise ArithmeticError("uncertified factor of n-1")
        product*=q**e
        for a in range(2,n):
            if pow(a,n-1,n)!=1:
                return False
            if gcd(pow(a,(n-1)//q,n)-1,n)==1:
                break
        else:
            return False
    if product!=n-1:
        raise ArithmeticError("incomplete factorization of n-1")
    return True


def double_bounded(limit, bound):
    """All primes up to limit with two bounded opening choices in a single reversal."""
    from itertools import combinations
    from prime_candidates import room_certificate
    from prime_labels import canonical
    slopes = list(bounded_slopes(limit+1,bound))
    results = set()
    for (r,d),(x,y) in combinations(slopes,2):
        # The choices lie in the same history. Primitivity fixes its scale at a prime.
        p, w, c = d*y+r*x, r*x, (d-r)*(y-x)
        if p<=limit and c>0 and c!=w and c+w!=p:
            square = (d*y)**2-4*(p-c)*c
            if square>=0:
                root = isqrt(square)
                if root*root==square and (d*y-root)%2==0 and certified_prime(p):
                    u = (d*y-root)//2
                    if u>0:
                        results.add((p,canonical((r*y,d*x,c,u,d*y-u,w))))
        # The choices lie in opposite histories. The two rays fix the primitive total.
        total = (d*d-r*r)*(y*y-x*x)-r*d*x*y
        content = gcd(r,y-x)*gcd(d-r,x)*gcd(r*r+r*d-d*d,d*x-r*y)
        p = abs(total)//content
        if not 2<=p<=limit or max(r,d,x,y)>=p:
            continue
        rooms = room_certificate(p,r,d,x,y)
        if rooms and certified_prime(p):
            results.add((p,canonical(rooms)))
    return results


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("primes", type=int, nargs="+")
    parser.add_argument("--bound", type=int, help="search only epsilon denominators up to this norm")
    parser.add_argument("--double-through", action="store_true",
                        help="use each argument as a limit and require two bounded choices")
    args = parser.parse_args()
    if args.bound is not None and args.bound<1:
        parser.error("--bound must be positive")
    for p in args.primes:
        if args.double_through:
            result = double_bounded(p,args.bound or 1)
            print(f"through {p}: {len(result)} pairs at {len({prime for prime,rooms in result})} primes")
            for prime,rooms in sorted(result):
                print(prime,*rooms[0],*rooms[1])
            continue
        if args.bound is not None:
            if not certified_prime(p):
                parser.error(f"{p} must be prime for the bounded-denominator search")
            result = bounded_pairs(p,args.bound)
            print(f"p={p}, denominator norm <= {args.bound}: {len(result)} pairs")
            for row in sorted(result):
                print(*row[0], *row[1])
            continue
        found = pairs(p)
        checked = 0
        for c,w,e1,e2,f1,f2 in found:
            for last,other,xx,yy in ((c,w,(e1,e2),(f1,f2)),(w,c,(f1,f2),(e1,e2))):
                for x in (xx,xx[::-1]):
                    for y in (yy,yy[::-1]):
                        if not golden_identity(p,last,other,*x,*y):
                            raise ArithmeticError(f"Golden identity failed at {p}, final rooms {last}, {other}")
                        checked += 1
        print(f"p={p}: {len(found)} unordered pairs from the divisor form, {checked} orderings verified")
