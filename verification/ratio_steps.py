"""Exhaust small error levels at a prime and test adjacency of marked opening ratios."""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
from statistics import median
import csv

from reverse_lift import defect, exhaustive_lifts, slopes


def distance(a, b):
    """Cross-determinant of two reduced fractions; Farey neighbours give one."""
    return abs(a.numerator*b.denominator-b.numerator*a.denominator)


def marked_levels(p, levels):
    """Every marked room witness at the requested m, including large opening ratios."""
    result = {m: defaultdict(set) for m in levels}
    bound = isqrt(p-1)
    for d in range(1, bound+1):
        for r in range(1, bound+1):
            if r == d or gcd(r, d) != 1:
                continue
            if r < d:
                lo, hi = 1, (p-1)//(d+r)
            else:
                lo, hi = p//(d+r)+1, (p-1)//r
            residue = p*pow(r, -1, d) % d if d > 1 else 0
            for j in range(lo+(residue-lo) % d, hi+1, d):
                h = (p-r*j)//d
                # The shorter of the marked opening and its companion always
                # has height < sqrt(p). Use it for enumeration and return both.
                if (max(r,d),r,d) > (max(j,h),j,h):
                    continue
                c, w = (d-r)*(h-j), r*j
                if c == w or c+w == p:
                    continue
                total = d*h
                delta = total*total-4*c*(p-c)
                for m in levels:
                    value = delta+4*m*p
                    if value < 0:
                        continue
                    root = isqrt(value)
                    if root*root != value or root >= total or (total-root) % 2:
                        continue
                    u, v = (total-root)//2, (total+root)//2
                    a, b = sorted((r*h, d*j))
                    rooms = a, b, c, u, v, w
                    if defect(p, rooms) != m*p:
                        raise ArithmeticError("invalid marked candidate")
                    for frac in (Fraction(r,d), Fraction(j,h)):
                        result[m][frac].add(rooms)
    return result


def divisor_check(p, levels):
    """Independent enumeration starting from every possible common slip w*(p-w)."""
    spf = list(range(p))
    for q in range(2,isqrt(p-1)+1):
        if spf[q] == q:
            for k in range(q*q,p,q):
                if spf[k] == k:
                    spf[k] = q
    found = {m:set() for m in levels}
    for low in range(1,(p+1)//2):
        high = p-low
        n = low*high
        divisors = [1]
        # low and high are coprime at a prime population. Factoring the two
        # factors through an SPF table avoids factoring large slip products.
        for factor in (low,high):
            while factor > 1:
                q = spf[factor]
                block, power = divisors.copy(), 1
                while factor % q == 0:
                    factor //= q
                    power *= q
                    divisors.extend(t*power for t in block)
        top = isqrt(n)
        for a in divisors:
            if not low < a <= top:
                continue
            b = n//a
            c = p-a-b
            if c == low or c == high:
                continue
            for w in (low,high):
                total = p-w
                delta = total*total-4*c*(p-c)
                for m in levels:
                    E = delta+4*m*p
                    if E < 0:
                        continue
                    z = isqrt(E)
                    if z*z == E and z < total and (total-z) % 2 == 0:
                        rooms = a,b,c,(total-z)//2,(total+z)//2,w
                        if defect(p,rooms) != m*p:
                            raise ArithmeticError("invalid divisor certificate")
                        found[m].add(rooms)
    return found


def closest(mark, others):
    if not others:
        return None
    gap, frac = min((distance(mark, other), other) for other in others)
    return gap, frac


def crossing_path(sets, free_zero_marks=False):
    """Minimum bottleneck from any -1 to any +1 through the zero levels."""
    negative, zeros, positive = (sets[m] for m in (-1,0,1))
    if not negative or not zeros or not positive:
        return None
    # Node weights keep track of the least maximum determinant used so far.
    labels = {}
    for z in zeros:
        gap, start = closest(z, negative)
        labels[z] = (gap, [(-1,start),(0,z)])
    visited = set()
    while len(visited) < len(zeros):
        z = min((node for node in zeros if node not in visited), key=lambda node: labels[node][0])
        cost, path = labels[z]
        visited.add(z)
        for zz in zeros:
            if zz in visited:
                continue
            # A zero seating can freely exchange its histories and either pair
            # of opening rooms if such re-marking is admitted as a move.
            shared = free_zero_marks and bool(sets[0][z] & sets[0][zz])
            jump = 0 if shared else distance(z,zz)
            if max(cost,jump) < labels[zz][0]:
                labels[zz] = max(cost,jump), path+[(0,zz)]
    routes = []
    for z in zeros:
        cost, path = labels[z]
        gap, end = closest(z, positive)
        routes.append((max(cost,gap), path+[(1,end)]))
    return min(routes)


def zero_marks_with_reordering(sets):
    combined = {}
    for z, records in sets[0].items():
        # Identify the same exact seating even when its two histories exchange places.
        combined[z] = {tuple(sorted((room[:3], room[3:]))) for room in records}
    return {-1: sets[-1], 0: combined, 1: sets[1]}


def bounded_profile(p, height):
    rows = {}
    for d in range(2,height+1):
        for r in range(1,d):
            if gcd(r,d) != 1:
                continue
            best = {}
            for slope in slopes(p,r,d):
                exhaustive_lifts(p,r,d,slope,best)
            rows[Fraction(r,d)] = sorted({q for q, rooms in best.values()})
    return rows


def nearest(qs):
    v = min(map(abs,qs))
    return [q for q in qs if abs(q) == v]


def order_jumps(rows, ordered):
    values = [nearest(rows[z]) for z in ordered]
    return [min(abs(s-t) for s in a for t in b) for a,b in zip(values,values[1:])]


def save_profile(p, rows, path):
    with path.open("w",encoding="utf-8",newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(("prime","numerator","denominator","closest_negative_m","has_zero","closest_positive_m"))
        for z,values in sorted(rows.items()):
            minus = max((v for v in values if v<0),default="")
            plus = min((v for v in values if v>0),default="")
            writer.writerow((p,z.numerator,z.denominator,minus,int(0 in values),plus))


def profile_report(rows):
    active = [z for z in rows if rows[z]]
    print("ratios / active",len(rows),len(active))
    for name, ordered in (("fraction", sorted(active)),
                          ("denominator then numerator", sorted(active,key=lambda z:(z.denominator,z.numerator)))):
        bests = [nearest(rows[z]) for z in ordered]
        jumps = order_jumps(rows,ordered)
        if jumps:
            print(name, "unit-size edges / edges",sum(v<=1 for v in jumps),len(jumps),
                  "median",median(jumps),"max",max(jumps))
        for i,z in enumerate(ordered):
            if 0 in bests[i]:
                print("  closest to zero in this order",
                      [(str(t),nearest(rows[t])) for t in ordered[max(0,i-1):i+2]])
    for mark in map(Fraction,("1/2","2/3","3/4","2/9","15/68","17/77")):
        if mark in rows:
            print("  ",mark,rows[mark])


if __name__ == "__main__":
    from sympy import isprime
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("prime", type=int)
    cli.add_argument("--profile-height", type=int)
    cli.add_argument("--profile-csv", type=Path, help="save all nearest signed errors at --profile-height")
    cli.add_argument("--independent", action="store_true", help="verify all requested levels by factoring every common slip")
    cli.add_argument("--max-error", type=int, default=1, help="include all integer m from -K to K")
    args = cli.parse_args()
    p = args.prime
    if p < 5 or not isprime(p):
        cli.error("choose a prime of at least 5")
    if args.max_error < 1:
        cli.error("--max-error must be at least one to test unit steps")
    if args.profile_csv and args.profile_height is None:
        cli.error("--profile-csv needs --profile-height")
    if args.profile_height is not None:
        if not 2 <= args.profile_height < p:
            cli.error("choose a height between 2 and p-1")
        rows = bounded_profile(p,args.profile_height)
        profile_report(rows)
        if args.profile_csv:
            save_profile(p,rows,args.profile_csv)
    levels = range(-args.max_error,args.max_error+1)
    marks = marked_levels(p,levels)
    independent = divisor_check(p,levels) if args.independent else None
    for m, found in marks.items():
        records = {record for witnesses in found.values() for record in witnesses}
        if independent is not None and records != independent[m]:
            raise ArithmeticError("the divisor and opening-ratio enumerations disagree")
        print("m",m,"marked ratios",len(found),"ordered history pairs",len(records))
    if independent is not None:
        print("Independent common-slip divisor enumeration agreed on all records.")
    if marks[-1] and marks[1]:
        for z in sorted(marks[0]):
            print("at",z,"closest -1 and +1 marks",closest(z,marks[-1]),closest(z,marks[1]))
    print("minimum bottleneck",crossing_path(marks))
    print("with free re-marking of an exact seating",crossing_path(zero_marks_with_reordering(marks),True))
