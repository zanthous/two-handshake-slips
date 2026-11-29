"""A polynomial identity forcing splitting at a prescribed prime in growing opening fields."""

from argparse import ArgumentParser
from fractions import Fraction
from math import gcd

from sympy import expand, isprime, primerange, symbols
from sympy.external.ntheory import jacobi


def quartic(n,d):
    return (n*d)**2 + 4*(d*d-n*n)**2


def raw_triple(a,b):
    a2,b2 = a*a,b*b
    even = (a2-b2)*(17*a2*a2-26*a2*b2+17*b2*b2)
    odd = 4*a*b*(a2+b2)**2
    s = odd-even,odd+even
    u = (b*(47*a2**3-69*a2*a2*b2+21*a2*b2*b2+17*b2**3),
         a*(17*a2**3+21*a2*a2*b2-69*a2*b2*b2+47*b2**3))
    return (a,b),s,u


def verify_identity():
    a,b = symbols("a b")
    t,s,u = raw_triple(a,b)
    assert expand(quartic(*u) - quartic(*t)*quartic(*s)) == 0


def fingerprint(value,primes):
    """Two square-class characters at each ell; independent rows certify independent fields."""
    bits = 0
    for ell in primes:
        unit = value
        parity = 0
        while unit % ell == 0:
            unit //= ell
            parity ^= 1
        bits = (bits << 2) | (parity << 1) | (jacobi(unit,ell) == -1)
    return bits


def observed(p,height):
    assert isprime(p)
    primes = list(primerange(7,1300))
    points = 0
    ratios = set()
    for b in range(1,height+1):
        for a in range(8*b//7+1,min(height,(7*b-1)//6)+1):
            if gcd(a,b) > 1:
                continue
            row = [Fraction(abs(n),abs(d)) for n,d in raw_triple(a,b)]
            row = [min(t,1/t) for t in row]
            signs = [jacobi(quartic(t.numerator,t.denominator),p) for t in row]
            if 0 in signs:
                continue
            assert signs[0]*signs[1]*signs[2] == 1
            ratios.update(t for t,sign in zip(row,signs) if sign == 1)
            points += 1
    basis = {}
    seen = set()
    for t in ratios:
        bits = fingerprint(quartic(t.numerator,t.denominator),primes)
        seen.add(bits)
        while bits:
            pivot = bits.bit_length()-1
            if pivot not in basis:
                basis[pivot] = bits
                break
            bits ^= basis[pivot]
    print("Prime, input height, nonramified triples, split ratios:",p,height,points,len(ratios))
    print("Certified lower bounds for distinct split square classes and their rank:",len(seen),len(basis))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--prime",type=int,default=100_000_007)
    parser.add_argument("--height",type=int,default=250)
    args = parser.parse_args()
    verify_identity()
    observed(args.prime,args.height)
