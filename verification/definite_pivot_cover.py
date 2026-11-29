"""Exact interval certificate for the signed prime classes of definite conics."""

from argparse import ArgumentParser
from itertools import product
from math import gcd

import numpy as np


def norm(a, b):
    return a*a + a*b - b*b


def product_coordinates(a, b, u, v, conjugate):
    if conjugate:
        u, v = u + v, -v
    return a*u + b*v, a*v + b*u + b*v


def other_numerator(skew, a, b):
    if skew:
        k, l = 3*a-b, -b
        return k*k-k*l-l*l  # nine times the second norm
    k, l = a, -b
    return k*k-5*k*l-5*l*l


def candidates(bound):
    return [(skew, conjugate, a, b) for skew, conjugate in product((False, True), repeat=2)
            for a in range(-bound, bound+1) for b in range(bound+1) if gcd(a, b) == 1]


def required_divisors(choices, start, stop, cells):
    """Sufficient local divisor for each entire closed cell; all operations are integral."""
    i = np.arange(start, stop, dtype=np.int64)
    def bernstein(a, b, c):
        # Doubled coefficients of the quadratic on [i/N,(i+1)/N], scaled by N^2.
        left = 2*(a*i*i + b*i*cells + c*cells*cells)
        middle = left + 2*a*i + b*cells
        right = left + 2*(2*a*i + b*cells + a)
        return left, middle, right
    base = bernstein(-1, 1, 1)
    assert all(np.min(v) > 0 for v in base)
    result = np.empty((len(choices), len(i)), dtype=np.int32)
    for j, (skew, conjugate, a, b) in enumerate(choices):
        sign = -1 if norm(a,b) > 0 else 1
        def value(u,v):
            x,y = product_coordinates(a, b, u, v, conjugate)
            return sign*other_numerator(skew, x, y)
        A,C = value(0,1), value(1,0)
        B = value(1,1)-A-C
        values = bernstein(A,B,C)
        divisor = 9 if skew else 1
        required = np.zeros(len(i), dtype=np.int64)
        for v,w in zip(values,base):
            required = np.maximum(required, (v+divisor*w-1)//(divisor*w))
        required = np.where(np.minimum.reduce(values) >= 0, np.maximum(1, required), 2**30)
        result[j] = required
    return result


def local_profiles(choices, prime):
    directions = [(1, v) for v in range(prime) if norm(1,v) % prime] + [(0,1)]
    profiles = []
    for u,v in directions:
        profile = []
        for skew, conjugate, a, b in choices:
            x,y = product_coordinates(a, b, u, v, conjugate)
            if prime == 3:
                if skew:
                    d = int(y % 3 == 0)
                else:
                    d = int((x+y) % 3 != 0)
            else:
                d = prime if other_numerator(skew,x,y) % prime == 0 else 1
            profile.append(d)
        profiles.append(((u,v),np.array(profile,dtype=np.int32)))
    return profiles


def certificate(bound, cells, primes):
    # These explicit limits also give headroom in every int64 operation above.
    assert 1 <= bound <= 64 and 1 <= cells <= 262144
    assert primes[0] == 3 and len(set(primes)) == len(primes)
    assert np.prod(primes, dtype=np.int64)*3 < 2**29
    choices = candidates(bound)
    local = [local_profiles(choices,p) for p in primes]
    tested = [0 for _ in primes]
    active = [0 for _ in primes]
    failures = []
    def refine(table, depth, weights, indices, path):
        for residue, multipliers in local[depth]:
            weight = weights*multipliers
            remaining = indices[~(table[:,indices] <= weight[:,None]).any(axis=0)]
            tested[depth] += 1
            if len(remaining):
                active[depth] += 1
                if depth+1 == len(local):
                    failures.append((path+[residue],start+int(remaining[0]),len(remaining)))
                else:
                    refine(table,depth+1,weight,remaining,path+[residue])
    for start in range(0,cells,1024):
        stop = min(start+1024,cells)
        table = required_divisors(choices,start,stop,cells)
        refine(table,0,np.ones(len(choices),dtype=np.int32),np.arange(stop-start),[])
    print(f"bound={bound}, candidates={len(choices)}, cells={cells}, primes={primes}")
    print("tested and still unresolved at successive levels:",list(zip(tested,active)))
    if failures:
        print("first uncovered residue tuple, cell and number of cells in block:",failures[0])
    return not failures


def base_cases(bound, height):
    from definite_local_rank import odd_exponents
    from sympy import primerange
    fields = set()
    for k in range(1,height+1):
        for l in range(1,k):
            if gcd(k,l)!=1 or (k-l)%3==0:
                continue
            F,G=k*k-5*k*l-5*l*l,k*k-k*l-l*l
            if F<0<G:
                fields.add(odd_exponents(-F)^odd_exponents(G))
    primes = sorted(set().union(*fields))
    idx = {int(p):j for j,p in enumerate(primes)}
    basis = {}
    def reduce(row):
        while row and row.bit_length() in basis:
            row ^= basis[row.bit_length()]
        return row
    for support in fields:
        row = reduce(sum(1 << idx[p] for p in support))
        if row:
            basis[row.bit_length()] = row
    small = [p for p in primerange(3, 3*bound*bound+1) if p%5 in (0,1,4)]
    failed = [p for p in small if p not in idx or reduce(1 << idx[p])]
    print(f"base height={height}, {len(small)} signed prime classes through {3*bound*bound}, missed={failed}")
    return not failed


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--bound",type=int,default=24)
    parser.add_argument("--cells",type=int,default=16384)
    parser.add_argument("--primes",type=int,nargs="+",default=[3,5,11,19])
    parser.add_argument("--base-height",type=int,default=120)
    args = parser.parse_args()
    success = certificate(args.bound,args.cells,args.primes)
    success &= base_cases(args.bound,args.base_height)
    raise SystemExit(0 if success else 1)
