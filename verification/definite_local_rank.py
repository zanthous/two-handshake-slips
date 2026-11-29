"""Ranks of the negative conic discriminants and a reproducible prime certificate."""

from argparse import ArgumentParser
from functools import lru_cache
from hashlib import sha256
from math import gcd, prod

from sympy import factorint, isprime


@lru_cache(maxsize=None)
def odd_exponents(value):
    return frozenset(int(p) for p, e in factorint(value).items() if e % 2)


def negative_discriminants(height):
    fields = {}
    count = 0
    for l in range(1, height + 1):
        for k in range(-height, height + 1):
            if gcd(k, l) != 1:
                continue
            a = k*k - 5*k*l - 5*l*l
            b = k*k - k*l - l*l
            if a*b >= 0:
                continue
            count += 1
            primes = odd_exponents(abs(a)) ^ odd_exponents(abs(b))
            disc = -prod(primes)
            assert disc % 4 == 1
            fields[disc] = primes
    return fields, count


def span_rank(fields):
    support = sorted(set().union(*fields.values()))
    index = {p: j for j,p in enumerate(support)}
    basis = {}
    for primes in fields.values():
        row = sum(1 << index[p] for p in primes)
        while row:
            pivot = row.bit_length()-1
            if pivot not in basis:
                basis[pivot] = row
                break
            row ^= basis[pivot]
    return len(basis),support


def construct_prime(fields,support):
    """A Proth prime congruent to -1 mod every odd conductor in the list."""
    modulus = prod(support)
    n = modulus.bit_length()+14
    while True:
        two_power = 1 << n
        residue = (-2*pow(two_power,-1,modulus)) % modulus
        initial = residue if residue % 2 else residue+modulus
        for k in range(initial,two_power,2*modulus):
            p = k*two_power+1
            if not isprime(p):
                continue
            witness = 2
            while pow(witness,(p-1)//2,p) != p-1:
                witness += 1
                if witness == p:
                    raise ArithmeticError("probable prime failed the Proth certificate")
            assert k % 2 and 0 < k < two_power and p % modulus == modulus-1
            assert all(pow(disc % p,(p-1)//2,p) == p-1 for disc in fields)
            print("Proth certificate k, n, a:", k,n,witness)
            print("Prime bit length and SHA-256 of base-10 digits:",
                  p.bit_length(),sha256(str(p).encode("ascii")).hexdigest())
            return p
        n += 1


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("heights",metavar="H",type=int,nargs="+")
    parser.add_argument("--construct",action="store_true",help="construct a certified prime for the last H")
    args = parser.parse_args()
    if min(args.heights) < 2:
        parser.error("heights must be at least two")
    for h in args.heights:
        fields,count = negative_discriminants(h)
        rank,support = span_rank(fields)
        print("H, definite parameters, distinct fields, rank, support size:", h,count,len(fields),rank,len(support))
    if args.construct:
        p = construct_prime(fields,support)
        if h == 32:
            from prime_labels import fixed_ratio

            pair = min(fixed_ratio(p,1,4))
            (a,b,c),(u,v,w) = pair
            assert min(a,b,c,u,v,w) > 0
            assert a+b+c == u+v+w == p and a*b == (u+v)*w != u*v == (a+b)*c
            digest = sha256(",".join(str(room) for history in pair for room in history).encode("ascii")).hexdigest()
            print("Exact reversal at opening ratio 1/4; SHA-256 of rooms:",digest)
