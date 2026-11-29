"""Cover the six small opening ratios with primitive histories at prime multiples."""
from argparse import ArgumentParser
from functools import lru_cache
from itertools import product
from math import gcd,isqrt

from prime_multiples import (Q,RATIOS,complement,direct_witness,division_lines,population,preimages,reduced_forms,
                             slope_intervals)


def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


@lru_cache(None)
def split_lines(a,b,c,p):
    roots=[]
    for direction in [(1,z) for z in range(p)]+[(0,1)]:
        i,j=direction
        if (a*i*i+b*i*j+c*j*j)%p==0:
            roots.append(frozenset((i*k%p,j*k%p) for k in range(p)))
    assert len(roots)==2
    return [tuple(roots),tuple(reversed(roots))]


@lru_cache(None)
def four_lines(A,B,a,b,c):
    cases=set()
    residues=list(product(range(4),repeat=2))
    for (ux,uy),(vx,vy) in product(residues,repeat=2):
        det=ux*vy-uy*vx
        if det%2==0:
            continue
        aa,cc=population(A,B,ux,uy),population(A,B,vx,vy)
        bb=population(A,B,ux+vx,uy+vy)-aa-cc
        if (aa-det*a)%4 or (bb-det*b)%4 or (cc-det*c)%4:
            continue
        def line(sign):
            return frozenset((i,j) for i,j in residues
                             if (i*(ux-sign*uy)+j*(vx-sign*vy))%4==0)
        cases.add((line(1),line(-1)))
    assert cases
    return cases


def intervals(r,a,b,c,cap,height,plus,minus,special,four):
    d=r+1
    A,B=d*d-r*r,r*d
    bases=[(r,d),(d,r)]
    targets=[tuple(slope_intervals(*pair)) for pair in bases]
    def admissible(q,content):
        m,remainder=divmod(q,content)
        return not remainder and m<=cap and prime(m)
    for j in range(height+1):
        for i in range(-height,height+1):
            if gcd(i,j)!=1 or (j==0 and i<0):
                continue
            multiple=abs(a*i*i+b*i*j+c*j*j)
            if multiple>cap*(76 if r==3 else 33 if r==2 else 10):
                continue
            k=2*a*i+b*j
            x=(k+B*j,-2*A*j)
            y=(-2*A*j,k-B*j)
            ny=(-y[0],-y[1])
            direct=gcd(multiple,2 if r==2 else 5 if r==3 else 1)
            residue=(i%3,j%3)
            plus_factor=3 if r==3 and residue in plus else 1
            minus_factor=3 if r==3 and residue in minus else 1
            if admissible(multiple,direct*plus_factor):
                yield from preimages(x,y,targets[0])
            if admissible(multiple,direct*minus_factor):
                yield from preimages(ny,x,targets[0])
            if r==1:
                inverse=gcd(multiple,10)
            elif r==2:
                local=(i%11,j%11)
                if admissible(multiple,(3 if residue in plus else 1)*(11 if local in special[0] else 1)):
                    yield from preimages(y,x,targets[1])
                if admissible(multiple,(3 if residue in minus else 1)*(11 if local in special[1] else 1)):
                    yield from preimages(x,ny,targets[1])
                continue
            else:
                local=(i%19,j%19)
                even=(i%4,j%4)
                two0=4 if even in four[0] else gcd(2,multiple)
                two1=4 if even in four[1] else gcd(2,multiple)
                if admissible(multiple,two0*(19 if local in special[0] else 1)):
                    yield from preimages(y,x,targets[1])
                if admissible(multiple,two1*(19 if local in special[1] else 1)):
                    yield from preimages(x,ny,targets[1])
                continue
            if admissible(multiple,inverse):
                yield from preimages(y,x,targets[1])
                yield from preimages(x,ny,targets[1])


def gaps(r,cap,height):
    d=r+1
    A,B=d*d-r*r,r*d
    count=0
    failures=[]
    for a,b,c in reduced_forms(4*A*A+B*B):
        vertex=Q(-7*B,2*(7*A+6*a))
        cases=division_lines(A,B,a,b,c) if r in (2,3) else [((),())]
        extra=split_lines(a,b,c,11 if r==2 else 19) if r>1 else [((),())]
        fours=four_lines(A,B,a,b,c) if r==3 else [((),())]
        for (plus,minus),special,four in product(cases,extra,fours):
            for left,right in complement(intervals(r,a,b,c,cap,height,plus,minus,special,four)):
                peak=max(left,min(vertex,right))
                if 7*population(A,B,peak,1)<6*a*(1+peak*peak):
                    continue
                if left!=right:
                    failures.append(((a,b,c),left,right))
                    continue
                count+=1
                value,remainder=divmod(population(A,B,left.numerator,left.denominator),a)
                if not remainder and prime(value) and value>cap:
                    failures.append(((a,b,c),left,value))
    return count,failures


def verify():
    for r,cap in ((1,31),(2,47),(3,97)):
        count,failures=gaps(r,cap,28)
        assert not failures
        print(f"Opening {r}/{r+1} and reciprocal, prime cap {cap}, isolated endpoints {count}.")
    primes=[p for p in range(2,98) if prime(p)]
    for p in primes:
        for q in primes:
            found=False
            for r,d in RATIOS:
                rooms=direct_witness(p*q,r,d)
                if rooms is not None and gcd(*rooms)==1:
                    a,b,c,u,v,w=rooms
                    assert min(rooms)>0 and a+b+c==u+v+w==p*q
                    assert a*b==w*(u+v) and u*v==c*(a+b) and a*b!=u*v
                    found=True
                    break
            if found:
                break
        assert found
    print(f"All {len(primes)} small prime bases through 97 have direct primitive certificates.")


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("cap",type=int,nargs="?")
    parser.add_argument("--height",type=int,default=32)
    args=parser.parse_args()
    if args.cap is None:
        verify()
    else:
        for r in (1,2,3):
            count,failures=gaps(r,args.cap,args.height)
            print(f"{r}/{r+1}, cap {args.cap}, isolated {count}, failures {len(failures)}, {failures[:1]}")
