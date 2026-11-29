"""Rational lower bounds for the prime-multiplier densities of five opening ratios."""
from fractions import Fraction as Q
from math import isqrt
from sympy import kronecker_symbol


def log_series(x):
    t=(x-1)/(x+1)
    n=16
    lower=2*sum(t**(2*i+1)/(2*i+1) for i in range(n))
    upper=lower+2*t**(2*n+1)/((2*n+1)*(1-t*t))
    return lower,upper


def log_bounds(x):
    assert x>=1
    power=0
    while x>=2:
        x/=2
        power+=1
    a,b=log_series(x)
    c,d=log_series(Q(2))
    return a+power*c,b+power*d


def arc_factors(a,b,root,low,high):
    lo,hi=root
    def numerator(s):
        return (2*a*high+b+s)*(s-b-2*a*low)
    def denominator(s):
        return (2*a*low+b+s)*(s-b-2*a*high)
    assert denominator(lo)>0 and lo-b-2*a*high>0
    return numerator(lo)/denominator(hi),numerator(hi)/denominator(lo)


def density(r,d,intervals):
    a,b=d*d-r*r,r*d
    disc=4*a*a+b*b
    scale=10**9
    floor=isqrt(disc*scale*scale)
    root=Q(floor,scale),Q(floor+1,scale)
    # The angular span is smaller than the period, which is greater than log(disc).
    _,span_upper=arc_factors(a,b,root,intervals[0][0],intervals[-1][1])
    assert span_upper<disc
    product=Q(1)
    for low,high in intervals:
        lower,_=arc_factors(a,b,root,low,high)
        product*=lower
    length,_=log_bounds(product)
    period=[int(kronecker_symbol(disc,n)) for n in range(1,disc+1)]
    partial=maximum=0
    for v in period:
        partial+=v
        maximum=max(maximum,abs(partial))
    assert partial==0
    cutoff=40*disc
    rounded=sum(-((-scale*period[(n-1)%disc])//n) for n in range(1,cutoff+1))
    l_upper=Q(rounded,scale)+Q(maximum,cutoff)
    return length/(4*root[1]*l_upper)


if __name__=="__main__":
    for r,d,arcs,target in [
        (1,2,[(Q(-1,3),Q(2,3))],Q(1248,10000)),
        (2,3,[(Q(-2,5),Q(1,2))],Q(468,10000)),
        (3,4,[(Q(-7,4),Q(-1)),(Q(-3,7),Q(1,3))],Q(352,10000)),
        (1,3,[(Q(-1,4),Q(3,4))],Q(220,10000)),
        (1,4,[(Q(-1),Q(-1,3)),(Q(-1,5),Q(4,5))],Q(284,10000)),
    ]:
        value=density(r,d,arcs)
        assert value>target
        print(f"{r}/{d}: lower density {float(value):.7f}, above {float(target):.4f}")
