"""Evaluate the odd-degree polynomial histories using only integer arithmetic."""
from argparse import ArgumentParser
from math import gcd


def primitive_history(degree, base, numerator):
    if degree < 3 or degree % 2 == 0:
        raise ValueError("Choose an odd degree of at least three")
    if base < 1 or gcd(base,numerator) != 1:
        raise ValueError("The opening fraction must be in lowest terms")
    b, m = base, numerator
    j = (degree + 1) // 4
    inverse = degree % 4 == 3
    diagonal = 8*m*m - 7*b*b
    correction = (-4 if inverse else 4) * m*b
    off_diagonal = (-8 if inverse else 8) * (m*m - b*b)
    v, u = 1, 1
    for _ in range(j):
        v, u = ((diagonal + correction)*v + off_diagonal*u,
                off_diagonal*v + (diagonal - correction)*u)
        content = gcd(v, u)
        v, u = v // content, u // content
    first_factor = (b-m)*u - m*v
    second_factor = b*u - (b+m)*v
    raw = (m*((b-m)*u*u - b*v*v),
           b*(u-v)*first_factor,
           (b-m)*v*second_factor,
           v*((b*b - m*m)*u - b*b*v),
           (b-m)*u*second_factor,
           m*(u-v)*first_factor)
    population = (b*b-m*m)*(u*u-v*v) - m*b*u*v
    if not population:
        return None
    content = gcd(*raw) * (1 if population>0 else -1)
    a1, a2, a3, b1, b2, b3 = result = tuple(size//content for size in raw)
    population //= content
    if min(result) <= 0 or a1*a2 == b1*b2:
        return None
    assert a1+a2+a3 == b1+b2+b3 == population
    assert a1*a2 == (b1+b2)*b3 and b1*b2 == (a1+a2)*a3
    assert gcd(*result) == 1
    return population,result


def rooms(degree, base, numerator):
    history = primitive_history(degree,base,numerator)
    if history and history[0] == base**degree:
        return history[1]
    return None


def examples(degree, base, count=1):
    if base <= 1 or gcd(base, 30) != 1:
        raise ValueError("Choose a base greater than one and coprime to 30")
    j = (degree + 1) // 4
    modulus = 15**j
    residue = 0
    if degree % 4 == 3:
        residue = 1 + 3**j * pow(3**j, -1, 5**j)
    for numerator in range((residue*base) % modulus, base, modulus):
        if gcd(numerator, base) != 1:
            continue
        result = rooms(degree, base, numerator)
        if result:
            yield numerator, result
            count -= 1
            if not count:
                return


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("degree", type=int)
    parser.add_argument("base", type=int)
    parser.add_argument("--count", type=int, default=1)
    parser.add_argument("--numerator", type=int, help="Evaluate this reduced fraction and print the primitive total")
    args = parser.parse_args()
    if args.numerator is not None:
        history = primitive_history(args.degree,args.base,args.numerator)
        if history:
            population,result = history
            print(f"Primitive population {population}, rooms {result[:3]} and {result[3:]}")
        else:
            print("This opening gives no positive distinct-slip history on the selected curve.")
    else:
        for numerator, result in examples(args.degree, args.base, args.count):
            print(f"s={numerator}/{args.base}, population {args.base}^{args.degree}")
            print(f"rooms {result[:3]} and {result[3:]}, gcd {gcd(*result)}")
