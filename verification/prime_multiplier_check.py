"""Verify the strengthened splitting menus and construct prime-multiplier examples."""
from argparse import ArgumentParser
from math import gcd,prod
from pathlib import Path
import json

from sympy import factorint,isprime,sqrt_mod
from multiprime_menu import locally_square,quartic,quotient_search,support

HERE = Path(__file__).resolve().parent


def certificate():
    original = json.loads((HERE/"primitive-menu-certificates.json").read_text())
    extra = json.loads((HERE/"prime-multiplier-local.json").read_text())
    general = original["three"]
    bad = {2} | {int(p) for r,d in general for p in factorint(quartic(r,d))}
    pool = {tuple(row) for rows in [general,*original["local"].values()] for row in rows}
    fields = {rd:support(quartic(*rd)) for rd in pool}
    assert all(0<r<d and gcd(r,d)==1 and fields[r,d] for r,d in pool)
    assert not quotient_search([fields[tuple(rd)] for rd in general],3)[0]
    for p in sorted(bad):
        if str(p) in extra:
            entries=extra[str(p)]
            assert all(0<r<d and gcd(r,d)==1 and quartic(r,d)%p for r,d in entries)
            rows={support(quartic(r,d)) for r,d in entries}
            assert all(row and locally_square(row,p) for row in rows)
        else:
            rows={row for (r,d),row in fields.items()
                  if quartic(r,d)%p and locally_square(row,p)}
        assert not quotient_search(sorted(rows,key=lambda row:(len(row),sorted(row))),2)[0]
    print(f"One three-prime certificate and {len(bad)} local two-prime certificates verified.")


def raw_rooms(r,d,x,y):
    a=d*d-r*r
    f=a*(y*y-x*x)-r*d*x*y
    h=a*y-d*d*x
    k=(d-r)*y*y-d*x*x
    return (r*k,y*h-r*k,f-y*h,x*h,d*k-x*h,f-d*k)


def parameter_lattice(r,d,factors):
    a,b=d*d-r*r,r*d
    residue,modulus=0,1
    for p,e in factors:
        assert isprime(p) and e>0 and gcd(modulus,p)==1
        if p==2:
            roots=[y for y in (0,1) if (a*(y*y-1)-b*y)%2==0]
        elif a%p==0:
            roots=[0]
        else:
            scale=pow(2*a,-1,p)
            roots=[((b+root)*scale)%p for root in sqrt_mod(b*b+4*a*a,p,all_roots=True)]
        root=next(y for y in roots if (2*a*y-b)%p and any(v%p for v in raw_rooms(r,d,1,y)))
        power=1
        while power<e:
            power=min(2*power,e)
            q=p**power
            root=(root-(a*(root*root-1)-b*root)*pow(2*a*root-b,-1,q))%q
        q=p**e
        residue+=modulus*((root-residue)*pow(modulus,-1,q)%q)
        modulus*=q
    u,v=(0,modulus),(1,residue)
    dot=lambda x,y:x[0]*y[0]+x[1]*y[1]
    while True:
        if dot(u,u)>dot(v,v):
            u,v=v,u
        norm=dot(u,u)
        shift=(2*dot(u,v)+norm)//(2*norm)
        if not shift:
            return u,v
        v=(v[0]-shift*u[0],v[1]-shift*u[1])


def find_example(r,d,factors,radius):
    n=prod(p**e for p,e in factors)
    u,v=parameter_lattice(r,d,factors)
    best=None
    for i in range(-radius,radius+1):
        for j in range(radius+1):
            if gcd(i,j)!=1:
                continue
            x,y=i*u[0]+j*v[0],i*u[1]+j*v[1]
            raw=raw_rooms(r,d,x,y)
            total=sum(raw[:3])
            if min(raw)<=0 or total%n or raw[0]*raw[1]==raw[3]*raw[4]:
                continue
            q=total//n
            if (best is None or q<best[0]) and isprime(q) and gcd(*raw)==1:
                assert sum(raw[3:])==total
                assert raw[0]*raw[1]==raw[5]*(raw[3]+raw[4])
                assert raw[3]*raw[4]==raw[2]*(raw[0]+raw[1])
                best=q,x,y,raw
    return best


if __name__ == "__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--certificate",action="store_true")
    args=parser.parse_args()
    if args.certificate:
        certificate()
    else:
        for r,d,factors in [(66,83,[(1000000207,1),(1000000000039,1)]),
                            (1,1803,[(2,20),(17,9),(53,2)])]:
            result=find_example(r,d,factors,100)
            print(f"opening {r}/{d}, factorization {factors}, certificate {result}")
