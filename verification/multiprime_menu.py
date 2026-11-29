"""Check small sets of opening ratios that work at several prescribed primes."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import combinations
from functools import lru_cache
import json
from math import gcd, prod
from pathlib import Path

from sympy import factorint
from sympy.external.ntheory import jacobi

from opening_triples import quartic


FANO = {34:(2,3), 265:(1,3), 1090:(66,83), 9010:(13,14),
        9265:(1,7), 11554:(11,14), 98209:(19,24)}


def support(n):
    return frozenset(int(p) for p,e in factorint(n).items() if e % 2)


def check_plane():
    vectors = {support(d) for d in FANO}
    assert len(vectors) == 7 and all(vectors)
    assert all(a^b in vectors for a,b in combinations(vectors,2))
    assert all(support(quartic(r,d)) == support(k) for k,(r,d) in FANO.items())


def menu(height):
    fields = {}
    for d in range(2,height+1):
        for r in range(1,d):
            if gcd(r,d) == 1:
                fields.setdefault(support(quartic(r,d)),(r,d))
    return fields


def locally_square(s,p):
    """True exactly when the positive squarefree class s is a square in Q_p."""
    n = prod(s)
    return p not in s and (n%8 == 1 if p == 2 else jacobi(n,p) == 1)


def core(vectors,number_of_labels):
    """A variable in fewer constraints than available labels can be assigned last."""
    constraints = set(vectors)
    while constraints:
        counts = Counter(p for s in constraints for p in s)
        removable = {p for p,c in counts.items() if c < number_of_labels}
        if not removable:
            break
        constraints = {s for s in constraints if not s & removable}
    return sorted(constraints,key=lambda s:(len(s),sorted(s)))


def color_search(vectors,k,limit=5_000_000):
    """Complete exact backtracking modulo changes of basis in the space of labels."""
    rows = core(vectors,1 << k)
    if frozenset() in rows:
        return False,1
    remaining = sorted(set().union(*rows)) if rows else []
    memberships = {p:[] for p in remaining}
    for i,s in enumerate(rows):
        for p in s:
            memberships[p].append(i)
    unassigned = [set(s) for s in rows]
    sums = [0]*len(rows)
    nodes = 0

    def visit(todo,rank):
        nonlocal nodes
        nodes += 1
        if nodes > limit:
            raise TimeoutError
        if not todo:
            return True
        # Fix a basis as labels appear: only the next unused basis vector is needed.
        palette = (1 << rank) + (rank < k)
        def options(p):
            unavailable = {sums[i] for i in memberships[p] if len(unassigned[i])==1}
            return [x for x in range(palette) if x not in unavailable]
        choices = [(options(p),p) for p in todo]
        values,p = min(choices,key=lambda row:(len(row[0]),-len(memberships[row[1]]),row[1]))
        smaller = [q for q in todo if q!=p]
        for i in memberships[p]:
            unassigned[i].remove(p)
        for x in values:
            for i in memberships[p]:
                sums[i] ^= x
            if visit(smaller,rank+(x == 1 << rank)):
                return True
            for i in memberships[p]:
                sums[i] ^= x
        for i in memberships[p]:
            unassigned[i].add(p)
        return False

    return visit(remaining,0),nodes


def quotient_search(vectors,k,limit=1_000_000):
    """Try all linear label maps, branching on the most constrained remaining coset."""
    rows = list(vectors)
    if frozenset() in rows:
        return False,1
    primes = sorted(set().union(*rows)) if rows else []
    place = {p:1<<i for i,p in enumerate(primes)}
    vector = lambda s: sum(place[p] for p in s)
    # Each vector starts with just label zero forbidden.
    masks = {vector(s):1 for s in rows}
    labels = 1<<k
    nodes = 0

    @lru_cache(maxsize=100000)
    def translate(mask,x):
        answer = 0
        while mask:
            bit = mask & -mask
            answer |= 1 << ((bit.bit_length()-1)^x)
            mask -= bit
        return answer

    def impose(state,v,x):
        pivot = 1<<(v.bit_length()-1)
        out = {}
        for w,mask in state.items():
            if w & pivot:
                w ^= v
                mask = translate(mask,x)
            out[w] = out.get(w,0) | mask
        return out

    rank = 0
    if k>=3 and all(support(d) in rows for d in FANO):
        frame = [vector(support(d)) for d in (34,265,1090)]
        fixed = []
        for i,v in enumerate(frame):
            x = 1<<i
            for u,y in fixed:
                if v & (1<<(u.bit_length()-1)):
                    v ^= u
                    x ^= y
            masks = impose(masks,v,x)
            fixed.append((v,x))
        rank = 3

    def visit(state,rank):
        nonlocal nodes
        nodes += 1
        if nodes>limit:
            raise TimeoutError
        if state.pop(0,0)&1:
            return False
        if not state:
            return True
        largest = max(mask.bit_count() for mask in state.values())
        if largest==labels:
            return False
        candidates = [v for v,mask in state.items() if mask.bit_count()==largest]
        # Pairing two occupied cosets concentrates their constraints after projection.
        if len(candidates)>24:
            candidates = sorted(candidates,key=lambda v:(v.bit_count(),v))[:24]
        v = max(candidates,key=lambda u:sum((w^u) in state for w in state))
        for x in range((1<<rank)+(rank<k)):
            if not (state[v]>>x)&1 and visit(impose(state,v,x),rank+(x==1<<rank)):
                return True
        return False

    return visit(masks,rank),nodes


def cliques(fields):
    """All additive lines can be found by pairing the two vectors with largest common pivot."""
    neighbors = defaultdict(set)
    buckets = defaultdict(list)
    for s in fields:
        if s:
            buckets[max(s)].append(s)
    for bucket in buckets.values():
        for a,b in combinations(bucket,2):
            c = a^b
            if c in fields:
                neighbors[a].update((b,c))
                neighbors[b].update((a,c))
                neighbors[c].update((a,b))
    best = []

    def grow(part,available):
        nonlocal best
        if len(part) > len(best):
            best = list(part)
        while len(part)+len(available) > len(best):
            v = available.pop()
            grow([*part,v],available & neighbors[v])

    # Each clique is searched from its first vertex in this fixed total order.
    order = sorted(neighbors,key=lambda s:(len(neighbors[s]),sorted(s)))
    later = set(order)
    for v in order:
        later.remove(v)
        grow([v],later & neighbors[v])
    return sorted((prod(s),fields[s]) for s in best)


def write_sat(fields,k,path):
    vectors = core(fields,2**k)
    primes = sorted(set().union(*vectors)) if vectors else []
    indices = {p:i for i,p in enumerate(primes)}
    total = len(primes)*k
    clauses = []
    outputs = {}
    for s in vectors:
        row = []
        if not s:
            clauses.append([])
            continue
        for bit in range(k):
            inputs = [1+k*indices[p]+bit for p in sorted(s)]
            a = inputs[0]
            for b in inputs[1:]:
                total += 1
                c = total
                clauses.extend(([-a,-b,-c],[a,b,-c],[a,-b,c],[-a,b,c]))
                a = c
            row.append(a)
        clauses.append(row)
        outputs[s] = row

    # A full projective line (or plane) has independent images if every image is nonzero.
    frame = []
    if k >= 3 and all(support(d) in outputs for d in FANO):
        frame = [support(d) for d in (34,265,1090)]
    elif k >= 2:
        for a in vectors:
            b = next((b for b in vectors if a!=b and a^b in outputs),None)
            if b is not None:
                frame = [a,b]
                break
    if not frame and vectors and vectors[0]:
        frame = [vectors[0]]
    for j,s in enumerate(frame):
        for i,v in enumerate(outputs[s]):
            clauses.append([v if i==j else -v])
    with Path(path).open("w",encoding="ascii",newline="\n") as f:
        f.write(f"p cnf {total} {len(clauses)}\n")
        for clause in clauses:
            f.write(" ".join(map(str,clause))+" 0\n")
    print("Support primes, retained fields, variables, clauses:",len(primes),len(vectors),total,len(clauses))


def check_three_primes():
    path = Path(__file__).with_name("primitive-menu-certificates.json")
    certificate = json.loads(path.read_text(encoding="utf-8"))
    def fields(ratios):
        assert all(0<r<d and gcd(r,d)==1 for r,d in ratios)
        s = {support(quartic(r,d)) for r,d in ratios}
        assert len(s)==len(ratios) and frozenset() not in s
        return s
    general = fields(certificate["three"])
    bad_primes = set().union(*general)|{2}
    assert bad_primes==set(map(int,certificate["local"]))
    for p,s,k in [(0,general,3)]+[(int(p),fields(rs),2) for p,rs in certificate["local"].items()]:
        assert not p or all(locally_square(a,p) for a in s)
        possible,nodes = quotient_search(s,k)
        assert not possible
        print(p or "unramified","fields",len(s),"search nodes",nodes)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--height",type=int,default=83)
    parser.add_argument("--bits",type=int,default=2)
    parser.add_argument("--cnf",type=Path)
    parser.add_argument("--clique",action="store_true")
    parser.add_argument("--color",action="store_true",help="use exact backtracking with changes of basis")
    parser.add_argument("--certificate",action="store_true",help="verify the general and all ramified-prime certificates")
    parser.add_argument("--prime-bound",type=int,help="retain only fields supported on primes at most this bound")
    parser.add_argument("--local",type=int,nargs="*",default=[],help="require the square class to be a square in each Q_p")
    args = parser.parse_args()
    check_plane()
    if args.certificate:
        check_three_primes()
        raise SystemExit(0)
    fields = menu(args.height)
    fields = {s:t for s,t in fields.items()
              if (not args.prime_bound or all(p<=args.prime_bound for p in s))
              and all(locally_square(s,p) for p in args.local)}
    print("Ratio height and distinct fields:",args.height,len(fields))
    if args.cnf:
        write_sat(fields,args.bits,args.cnf)
    if args.clique:
        print("Maximum clique of nonzero classes (zero is an additional vertex):",cliques(fields))
    if args.color:
        print("Avoiding coloring exists, search nodes:",color_search(fields,args.bits))
