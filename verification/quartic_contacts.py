"""Find quartic curves with a single rational boundary contact on the slip surface."""
from functools import lru_cache
from itertools import product
from sympy import Matrix, Poly, discriminant, expand, factor, factor_list, symbols

s,t,z=symbols("s t z")
BOUNDARY=((0,1),(0,-1),(1,0),(-1,0),(None,1),(None,-1),(1,None),(-1,None))


@lru_cache(None)
def branch(ps,pt,n):
    u=z if ps is None else ps+z
    v0=0 if pt is None else pt
    def equation(v):
        first=u*u-1 if ps is None else 1-u*u
        second=v*v-1 if pt is None else 1-v*v
        return first*second-u*v
    f=equation(t)
    slope=f.diff(t).subs({t:v0,z:0})
    v=v0
    for j in range(1,n):
        coefficient=Poly(equation(v),z).nth(j)
        v-=coefficient*z**j/slope
    return u,v


@lru_cache(None)
def contact_row(a,b,ps,pt,n):
    u,v=branch(ps,pt,n)
    columns=[]
    for i,j in product(range(a+1),range(b+1)):
        exponent_u=a-i if ps is None else i
        exponent_v=b-j if pt is None else j
        poly=Poly(u**exponent_u*v**exponent_v,z)
        columns.append([poly.nth(q) for q in range(n)])
    return list(map(list,zip(*columns)))


def quartics():
    classes=[(a,b,m,n,k) for a,b in product(range(1,4),repeat=2)
             for m,n,k in product(range(min(a,b)+1),repeat=3)
             if 2*(a+b)-m-n-2*k==4 and 2*a*b-m*m-n*n-2*k*k==2]
    classes.append((2,2,1,1,1))
    for a,b,m,n,k in classes:
        monomials=[s**i*t**j for i,j in product(range(a+1),range(b+1))]
        equations=[]
        for ps,pt,order in [(0,1,m),(1,0,n),(z,z,k)]:
            for l in range(order):
                for i in range(l+1):
                    row=[term.diff(s,i).diff(t,l-i).subs({s:ps,t:pt}) for term in monomials]
                    if ps==z:
                        reduced=[Poly(r,z).rem(Poly(z*z+z-1,z)) for r in row]
                        equations.extend([[r.nth(e) for r in reduced] for e in [0,1]])
                    else:
                        equations.append(row)
        for ps,pt in BOUNDARY:
            extra=m if (ps,pt)==(0,1) else n if (ps,pt)==(1,0) else 0
            mat=Matrix(equations+contact_row(a,b,ps,pt,4+extra))
            basis=mat.nullspace()
            yield (a,b,m,n,k),(ps,pt),[factor(sum(c*term for c,term in zip(vec,monomials))) for vec in basis]


def verify():
    boundary_form = (1-s*s)*(1-t*t)-s*t
    septic = z**7+11*z**6-204*z**5-4584*z**4-36105*z**3-145200*z**2-302120*z-260080
    assert all(septic.subs(z,i) % 19 != 0 for i in range(19))
    smooth_cases = 0
    pencils = 0
    checked_singular = 0
    for cls,point,polys in quartics():
        if cls != (2,2,1,1,1):
            a,b,m,n,k = cls
            assert (2*a-n+k) % 4 or (a+b-m-k) % 2
            assert not polys
            smooth_cases += 1
            continue
        assert len(polys) == 2 and expand(polys[1]-boundary_form) == 0
        pencils += 1
        if point[0] not in (0,None):
            continue  # Exchanging s and t gives the other four pencils.
        sign = point[1]
        member = expand(8*polys[0] + z*boundary_form)
        branch_discriminant = discriminant(discriminant(member,t),s)
        expected = 57600*(z+sign*4)**5 * sign*septic.subs(z,sign*z)
        assert expand(branch_discriminant-expected) == 0
        special = member.subs(z,-sign*4)
        if point == (0,1):
            assert all(poly.subs({s:0,t:1}) == 0 for poly in
                       (special,special.diff(s),special.diff(t)))
        else:
            assert len(factor_list(special)[1]) >= 2
        checked_singular += 1
    assert (smooth_cases,pencils,checked_singular) == (112,8,4)
    print("112 smooth-class contact tests, 8 pencils, 4 discriminants up to symmetry, all verified.")


if __name__=="__main__":
    verify()
