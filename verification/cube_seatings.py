"""Construct positive reversed handshake slips on exactly b cubed guests."""

from argparse import ArgumentParser
from math import gcd


def cubic_rooms(base, parameter):
    """Evaluate the cubic curve at parameter/base, returning integral rooms."""
    b, m = base, parameter
    raw = (
        m*(m-5*b)*(m+3*b),
        -16*b*b*(m-2*b),
        -(m-7*b)*(m+b)*(m+4*b),
        -(m+b)*(m*m-m*b-32*b*b),
        (m-7*b)*(m-b)*(m+4*b),
        4*b*m*(m-2*b),
    )
    if any(size % 60 for size in raw):
        return None
    return tuple(size // 60 for size in raw)


def cube_seating(base):
    if base < 1:
        raise ValueError("The cube root must be a positive integer")
    if base <= 4:
        return None
    if base > 60:
        return cubic_rooms(base, (17*base) % 60 - 60)

    for m in range(1-base, 0):
        rooms = cubic_rooms(base, m)
        if rooms is not None:
            return rooms

    small = {
        5: (12, 78, 35, 42, 75, 8),
        6: (9, 71, 136, 85, 128, 3),
        8: (177, 231, 104, 192, 221, 99),
        9: (63, 170, 496, 248, 466, 15),
        23: (645, 3162, 8360, 3960, 8037, 170),
    }
    for divisor, rooms in small.items():
        if base % divisor == 0:
            scale = (base // divisor)**3
            return tuple(scale*size for size in rooms)
    raise ArithmeticError(f"The small cube with root {base} has no certificate")


def check(base, rooms):
    a, b, c, u, v, w = rooms
    if (min(rooms) <= 0 or a+b+c != base**3 or u+v+w != base**3 or
            a*b != (u+v)*w or u*v != (a+b)*c or a*b == u*v):
        raise ArithmeticError(f"The room certificate failed at {base} cubed")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("base", type=int)
    args = parser.parse_args()
    if args.base < 1:
        parser.error("Choose a positive cube root")
    rooms = cube_seating(args.base)
    if rooms is None:
        print(f"No positive reversal at {args.base**3}")
    else:
        check(args.base, rooms)
        print(f"{args.base**3} guests, rooms {rooms[:3]} and {rooms[3:]}, gcd {gcd(*rooms)}")
