"""Check the norm identity for a prescribed divisor and search for two semiprime rooms."""

from math import gcd
from sympy import factorint, isprime, symbols, expand


def history(n,k,s,t):
    l=n-2*k
    K=k*s+n*l*l*t
    U=s-n*l*t
    V=s+k*n*t
    J=s+(k-l)*n*t
    rooms=(n*n*l*t*(s+k*k*t), (k+l)*s*J, K*U,
           U*((k+l)*s+k*n*l*t), K*V, (k+l)*n*l*t*J)
    B=k*k+k*l+l*l
    q=s*s+B*s*t+(k*k-l*l)*n*l*t*t
    return q,rooms,(K,U,V)


def identity():
    n,k,s,t=symbols("n k s t")
    q,(a,b,c,u,v,w),_=history(n,k,s,t)
    assert all(expand(x)==0 for x in (a+b+c-n*q,u+v+w-n*q,a*b-(u+v)*w,u*v-(a+b)*c))


def prove_prime(p):
    # Lucas's primality criterion with the complete factorization of p-1.
    if p<=3:
        return p in (2,3)
    factors=factorint(p-1)
    assert __import__('math').prod(q**e for q,e in factors.items())==p-1
    assert all(prove_prime(int(q)) for q in factors)
    for a in range(2,p):
        if pow(a,p-1,p)==1 and all(gcd(pow(a,(p-1)//int(r),p)-1,p)==1 for r in factors):
            return True
    return False


def find(n):
    options=[k for k in range(max(1,39*n//100),41*n//100+1)
             if gcd(k,210*n)==1 and gcd(n-k,105)==1 and
             (n%2==0 or (n-k)%4==2) and (n-2*k)%9 and gcd(n-2*k,35)==1]
    if not options:
        raise ValueError("no prescribed parameter in the search band")
    for k in sorted(options,key=lambda k:abs(5*k-2*n)):
        l=n-2*k
        for t in (2,4,6,10,14,18,22,26,30,34,42):
            center=5*n*l*t//2
            for s in range(center|1,center+150000,2):
                q,rooms,atoms=history(n,k,s,t)
                if gcd(n,s)!=1 or not all(map(isprime,atoms)) or not isprime(q):
                    continue
                a,b,c,u,v,w=rooms
                if min(rooms)<=0 or a*b==u*v or gcd(*rooms)!=1:
                    continue
                assert all(prove_prime(x) for x in (*atoms,q))
                print(f"n={n}, k={k}, l={l}, s={s}, t={t}, q={q}")
                print("rooms:",rooms)
                print("three certified primes K,U,V:",atoms)
                return
    raise ValueError("no example in the prescribed ranges")


if __name__=="__main__":
    from argparse import ArgumentParser
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--base",type=int)
    args=parser.parse_args()
    identity()
    if args.base:
        find(args.base)
