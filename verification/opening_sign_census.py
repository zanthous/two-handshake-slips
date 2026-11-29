"""Count functional-equation signs of the four opening twists in the complete catalogue."""
from math import gcd
from zipfile import ZipFile
import numpy as np

from golden_catalogue import CATALOGUE, read_block, unpack
from prime_candidates import room_certificate


def ramified_at_five(a,b):
    a,b=a.copy(),b.copy()
    assert not np.any((a==0)&(b==0))
    both=(a%5==0)&(b%5==0)
    while both.any():
        a[both]//=5
        b[both]//=5
        both=(a%5==0)&(b%5==0)
    return ((a%5)**2+(b%5)**2)%5==0


def main():
    total=np.zeros(5,dtype=np.int64)
    covered=np.zeros((5,2),dtype=np.int64)
    missing=0
    max_prime=0
    with ZipFile(CATALOGUE) as archive:
        for block in range(100):
            primes,counts,shapes=read_block(archive,block)
            p=np.repeat(primes,counts)
            r,d,x,y=unpack(shapes)
            positions=((r,d),((y-x)*((d-r)*y-r*x),(d-r)*y*y-d*x*x),
                       (x,y),((d-r)*(d*y-(d+r)*x),(d*d-r*r)*y-d*d*x))
            signs=sum(ramified_at_five(a,b).astype(np.int64) for a,b in positions)
            for i in {0,len(p)//2,len(p)-1}:
                aa,bb,cc,uu,vv,ww=room_certificate(int(p[i]),int(r[i]),int(d[i]),int(x[i]),int(y[i]))
                fractions=((aa,uu+vv),(bb,uu+vv),(uu,aa+bb),(vv,aa+bb))
                flags=[((a//gcd(a,b))**2+(b//gcd(a,b))**2)%5==0 for a,b in fractions]
                assert sum(flags)==signs[i]
            assert np.all((signs<4)|(p%5==0))
            total+=np.bincount(signs,minlength=5)
            for residue in range(1,5):
                active=primes[(primes%5==residue)&(counts>0)]
                hits=np.unique(p[(p%5==residue)&(signs==0)])
                covered[residue]+=(len(active),len(hits))
                missed=np.setdiff1d(active,hits,assume_unique=True)
                missing+=len(missed)
                if len(missed):
                    max_prime=max(max_prime,int(missed[-1]))
    print("Pairs by number of negative signs:",total.tolist())
    print("Successful primes and primes with four positive signs, by residue modulo 5:",covered[1:].tolist())
    print("Successful primes missing four positive signs, largest such tested prime:",missing,max_prime)


if __name__=="__main__":
    main()
