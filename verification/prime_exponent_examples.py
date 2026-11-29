"""Check prime-exponent reversals at bases two and seven using integer arithmetic."""
from math import gcd


def check(rooms, population):
    a,b,c,u,v,w = rooms
    assert min(rooms)>0 and gcd(*rooms)==1
    assert a+b+c == u+v+w == population
    assert a*b == w*(u+v) and u*v == c*(a+b) and a*b != u*v


def base_two(exponent):
    assert exponent % 4 == 3
    x,y = 1,0
    for _ in range((exponent-3)//4):
        x,y = -5*x-7*y, 8*x+8*y
    rooms = (x*(9*x+7*y),4*y*(2*x+y),(3*y+x)*(y-x),
             (y-x)*(3*x+4*y),(3*x+y)*(x+3*y),4*x*(2*x+y))
    check(rooms,2**exponent)
    return x,y,rooms


def multiply(a,b):
    x,y = a
    u,v = b
    return (x*u+1234*y*v, x*v+y*u)


def power(value, exponent):
    result = (1,0)
    while exponent:
        if exponent % 2:
            result = multiply(result,value)
        value = multiply(value,value)
        exponent //= 2
    return result


def base_seven(exponent, inverse_unit_power):
    generator = (61861,1761)
    inverse_unit = (586327869067265,-16691023073856)
    assert multiply(generator,(generator[0],-generator[1]))==(7,0)
    assert multiply(inverse_unit,(inverse_unit[0],-inverse_unit[1]))==(1,0)
    a,c = multiply(power(generator,exponent-1),power(inverse_unit,inverse_unit_power))
    x,y = (a-3*c)*6+35*c*7, 35*c*6+(a+3*c)*7
    f = 35*(y*y-x*x)-6*x*y
    h = 35*y-36*x
    k = 5*y*y-6*x*x
    raw = (k,y*h-k,f-y*h,x*h,6*k-x*h,f-6*k)
    assert all(size % 29 == 0 for size in raw)
    rooms = tuple(size//29 for size in raw)
    check(rooms,7**exponent)
    return x,y,rooms


if __name__ == "__main__":
    for exponent in (47,131,163):
        x,y,rooms = base_two(exponent)
        print(f"2^{exponent} verified with X={x}, Y={y}" if exponent==47
              else f"2^{exponent} verified")
    for exponent,unit_power in ((17,5),(59,18),(101,31),(401,124)):
        x,y,rooms = base_seven(exponent,unit_power)
        print(f"7^{exponent} verified with x={x}, y={y}" if exponent==17
              else f"7^{exponent} verified")
