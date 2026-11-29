"""Test all possible room contents on a fixed positive definite handshake conic."""

from functools import lru_cache
from itertools import product
from math import gcd, isqrt, prod

from sympy import factorint


def coefficients(k,l):
    return k*k-l*l,k*k+k*l+l*l,2*k*l+l*l


def rooms(k,l,x,y):
    return (x*(k*k*x+(2*k*l+l*l)*y),
            (k+l)*y*((k-l)*x+l*y),
            l*(k*y+l*x)*(y-x),
            l*(y-x)*(k*x+(k+l)*y),
            (k*x+l*y)*(l*x+k*y),
            (k+l)*x*((k-l)*x+l*y))


def contents(k,l):
    # The homogeneous resultant of the first two room forms bounds their gcd on primitive inputs.
    resultant=abs(k*k*l*l*(k+l)**2*(k*k-k*l-l*l))
    options=[]
    for prime,exponent in factorint(resultant).items():
        prime=int(prime)
        # A common zero is a zero of X*(k^2 X+l(2k+l)Y).
        second=((-l*(2*k+l)*pow(k*k,-1,prime)%prime,1)
                if k%prime else (1,0))
        directions={(0,1),second}
        modulus=prime
        powers=[1]
        for e in range(1,exponent+1):
            keep=[(x,y) for x,y in directions if all(r%modulus==0 for r in rooms(k,l,x,y))]
            if not keep:
                break
            powers.append(modulus)
            if e<exponent:
                directions=[(x+j*modulus,y) if y==1 else (x,y+j*modulus)
                            for x,y in keep for j in range(prime)]
                modulus*=prime
        options.append(powers)
    return sorted(prod(row) for row in product(*options))


def square_root(value,p):
    # Cipolla's algorithm; the two-field operations are explicit.
    value%=p
    a=0
    while pow((a*a-value)%p,(p-1)//2,p)!=p-1:
        a+=1
    d=(a*a-value)%p
    r,s=1,0
    for bit in bin((p+1)//2)[2:]:
        r,s=(r*r+d*s*s)%p,(2*r*s)%p
        if bit=='1':
            r,s=(r*a+s*d)%p,(r+s*a)%p
    assert s==0 and r*r%p==value
    return r


def root_lattice(a,b,c,p,root):
    # Maintain the two column vectors and the form after dividing its values by p.
    x,y=(p,0),(root,1)
    A=a*p
    B=2*a*root+b
    C=(a*root*root+b*root+c)//p
    while True:
        m=(B+A)//(2*A)
        B,C=B-2*m*A,C-m*B+m*m*A
        y=(y[0]-m*x[0],y[1]-m*x[1])
        if A<=C:
            break
        x,y=y,x
        A,C=C,A
    assert abs(B)<=A<=C and B*B-4*A*C==b*b-4*a*c
    assert abs(x[0]*y[1]-x[1]*y[0])==p
    return A,B,C,x,y


def representations(A,B,C,g):
    # Complete the square: (2 A i+B j)^2=4 A g-(4AC-B^2)j^2.
    # Simultaneous negation leaves the rooms unchanged.
    delta=4*A*C-B*B
    for j in range(isqrt(4*A*g//delta)+1):
        square=4*A*g-delta*j*j
        root=isqrt(square)
        if root*root!=square:
            continue
        for t in {root,-root}:
            if (t-B*j)%(2*A)==0:
                yield (t-B*j)//(2*A),j


@lru_cache(maxsize=65536)
def factor_small(n):
    return {int(q):int(e) for q,e in factorint(n).items()}


def local_representation(a,b,c,g,p):
    """Primitive local representation of gp by a positive definite integral form."""
    content=gcd(a,b,c)
    if g%content:
        return False
    a,b,c,g=a//content,b//content,c//content,g//content
    disc=b*b-4*a*c
    assert disc%4==1 and p>2 and disc%p
    if not g%2 and disc%8!=1:
        return False
    det_primes=factor_small(-disc)
    val=factor_small(g)
    for ell in det_primes.keys()|val.keys():
        if ell==2:
            continue
        d=det_primes.get(ell,0)
        e=val.get(ell,0)
        if d==0:
            if pow(disc%ell,(ell-1)//2,ell)!=1:
                return False
            continue
        A=next(x for x in (a,c,a+b+c) if x%ell)
        C=(-disc//(ell**d))*pow(4*A,-1,ell)%ell
        w=(g//(ell**e))*(p%ell)%ell
        def square(x):
            return pow(x%ell,(ell-1)//2,ell)==1
        if e<d:
            if e%2 or not square(A*w):
                return False
        elif e>d:
            if d%2 or not square(-A*C):
                return False
        elif d%2:
            if not square(C*w):
                return False
        elif ell==3:
            if all((A*x*x+C-w)%3 for x in range(3)):
                return False
    return True


def test_conic(k,l,p,all_contents=False):
    a,b,c=coefficients(k,l)
    disc=b*b-4*a*c
    assert disc<0 and a>0 and a%p
    if pow(disc%p,(p-1)//2,p)!=1:
        return
    possible=contents(k,l)
    allowed=[g for g in possible if local_representation(a,b,c,g,p)]
    if not allowed and not all_contents:
        return ([],len(possible),possible[-1],0,[],[],False)
    h=square_root(disc,p)
    minima=[]
    witnesses=set()
    candidates=0
    exact_content=False
    for z in (h,-h):
        t=(-b+z)*pow(2*a,-1,p)%p
        A,B,C,x,y=root_lattice(a,b,c,p,t)
        minima.append(A)
        for g in (possible if all_contents else allowed):
            for i,j in representations(A,B,C,g):
                X,Y=(i*x[0]+j*y[0],i*x[1]+j*y[1])
                if gcd(X,Y)!=1:
                    continue
                assert g in allowed, "local norm filter rejected a primitive integer representation"
                raw=rooms(k,l,X,Y)
                assert sum(raw[:3])==sum(raw[3:])==p*g
                candidates+=1
                if gcd(*raw)!=g:
                    continue
                exact_content=True
                if min(raw)<=0:
                    continue
                r=tuple(s//g for s in raw)
                a1,b1,c1,u,v,w=r
                assert a1*b1==(u+v)*w and u*v==(a1+b1)*c1
                if a1*b1!=u*v:
                    witnesses.add(r)
    return (minima,len(possible),possible[-1],candidates,sorted(witnesses),allowed,exact_content)


@lru_cache(None)
def example_prime():
    k=int("2881262692306389236462114082680581955218453727989230121923016833441099537349844731227798480377072000854801300560824952712168189060328781406333908513965995485405322630010463153407666239230057912562768975625618159")
    p=k*(1<<705)+1
    assert k%2 and 0<k<1<<705 and pow(3,(p-1)//2,p)==p-1
    return p


def positive_conic_from_known_reversal():
    """Recover a definite conic directly from the independently known six rooms."""
    from fractions import Fraction
    from hashlib import sha256
    from prime_labels import fixed_ratio

    p = example_prime()
    (a,b,c),(u,v,w) = min(fixed_ratio(p,1,4))
    assert a+b+c == u+v+w == p
    assert a*b == (u+v)*w != u*v == (a+b)*c
    found = []
    for first in (a,b):
        for second in (u,v):
            s, t = Fraction(first,p-w), Fraction(second,p-c)
            kappa = (1-s-t)/(s*t)
            k, l = kappa.numerator, kappa.denominator
            A,B,C = coefficients(k,l)
            if k <= 0 or B*B >= 4*A*C:
                continue
            raw = rooms(k,l,s.numerator,s.denominator)
            g = gcd(*raw)
            normalized = tuple(z//g for z in raw)
            assert normalized == (first, a+b-first, c, second, u+v-second, w)
            height = max(k,l)
            print("positive definite k/l =", k, "/", l)
            print("height bits and decimal digits",height.bit_length(),len(str(height)))
            print("height SHA-256",sha256(str(height).encode()).hexdigest())
            found.append(height)
    assert found


if __name__=="__main__":
    from argparse import ArgumentParser
    from hashlib import sha256
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--prime",type=int,help="prime larger than all leading coefficients")
    parser.add_argument("--min-height",type=int,default=33)
    parser.add_argument("--height",type=int,default=33)
    parser.add_argument("--details",action="store_true")
    parser.add_argument("--all-contents",action="store_true",help="independently bypass the local filter")
    parser.add_argument("--known-reversal",action="store_true",help="recover a definite conic at the 423-digit example")
    args=parser.parse_args()
    if args.known_reversal:
        positive_conic_from_known_reversal()
        raise SystemExit
    p=args.prime or example_prime()
    split=locally=hits=0
    local_content_one=integral=correct_content=0
    for k in range(args.min_height,args.height+1):
        for l in range(1,k):
            a,b,c=coefficients(k,l)
            if gcd(k,l)!=1 or b*b>=4*a*c:
                continue
            output=test_conic(k,l,p,args.all_contents)
            if output is None:
                continue
            split+=1
            minima,count,maximum,candidates,witnesses,allowed,exact_content=output
            locally+=bool(allowed)
            local_content_one+=1 in allowed
            integral+=bool(candidates)
            correct_content+=exact_content
            hits+=bool(witnesses)
            if args.details or witnesses:
                print(k,l,"minima",minima,"possible contents",count,maximum,
                      "locally represented contents",allowed,"primitive candidates",candidates,
                      "witnesses",len(witnesses),flush=True)
            for w in witnesses:
                print("SHA256 six rooms:",sha256(",".join(map(str,w)).encode()).hexdigest(),flush=True)
    print("split conics, everywhere locally represented, positive prime-population reversal:",split,locally,hits)
    print("locally represented with content one, integrally represented at a possible content,"
          " integrally represented with actual content:",local_content_one,integral,correct_content)
