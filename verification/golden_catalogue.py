"""Read the complete golden classification at a prime, or rebuild its compact archive."""
from argparse import ArgumentParser
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import struct
from tempfile import NamedTemporaryFile
import zipfile

import numpy as np

from golden_form_check import epsilon_class
from prime_candidates import room_certificate

HERE = Path(__file__).resolve().parent
CATALOGUE = HERE / "golden_pairs_to_10000000.zip"
BLOCK = 100_000


def _write_catalogue(raw, target):
    """Pack the two short rational directions per seating, grouped by prime for lookup."""
    original = np.loadtxt(HERE/"pair_counts_to_10000000.csv.gz", delimiter=",",
                          dtype=np.uint32, skiprows=1)
    records = np.memmap(raw, dtype=np.uint8, mode="r").reshape(-1,9)
    populations = records[:,2].astype(np.uint32)
    for i in (1,0):
        populations = (populations<<8) + records[:,i]
    if len(records)!=int(original[:,1].sum()):
        raise ValueError("the shape count differs from the archived census")
    order = np.argsort(populations,kind="stable")
    ordered_p = populations[order]
    values,counts = np.unique(ordered_p,return_counts=True)
    active = original[original[:,1]>0]
    if not np.array_equal(values,active[:,0]) or not np.array_equal(counts,active[:,1]):
        raise ValueError("the shape counts disagree at some prime")
    if counts.max()>255:
        raise ValueError("this format stores one byte per prime count")
    manifest = dict(limit=10_000_000, primes=len(original), pairs=len(records), block=BLOCK,
                    version=1, record="two 24-bit little-endian integers, numerator + 4096*denominator")
    def member(archive,name,content):
        info = zipfile.ZipInfo(name, date_time=(1980,1,1,0,0,0))
        archive.writestr(info,content,compress_type=zipfile.ZIP_DEFLATED,compresslevel=6)
    with zipfile.ZipFile(target,"w") as archive:
        member(archive,"format.json",json.dumps(manifest).encode())
        for lower in range(0,manifest["limit"],BLOCK):
            a,b = np.searchsorted(ordered_p,[lower,lower+BLOCK])
            i,j = np.searchsorted(original[:,0],[lower,lower+BLOCK])
            primes = original[i:j]
            shapes = records[order[a:b],3:]
            # Six separate byte columns compress well. Each member is independently readable.
            content = (struct.pack("<I",len(primes))+primes[:,0].astype("<u4").tobytes()
                       +primes[:,1].astype("u1").tobytes()+shapes.tobytes(order="F"))
            member(archive,f"{lower//BLOCK:03d}.bin",content)


def build(raw,target):
    with NamedTemporaryFile(dir=target.parent,prefix=".golden-",delete=False) as handle:
        pending=Path(handle.name)
    try:
        _write_catalogue(raw,pending)
        pending.replace(target)
    finally:
        pending.unlink(missing_ok=True)


def read_block(archive,number):
    data = archive.read(f"{number:03d}.bin")
    size, = struct.unpack_from("<I",data)
    primes = np.frombuffer(data,"<u4",size,offset=4)
    counts = np.frombuffer(data,"u1",size,offset=4+4*size)
    shapes = np.frombuffer(data,"u1",offset=4+5*size).reshape(6,-1).T
    return primes,counts,shapes


def unpack(shapes):
    """Return r,d,x,y as arrays of machine integers."""
    result = []
    for i in (0,3):
        word = (shapes[:,i+2].astype(np.int64)<<16)+(shapes[:,i+1].astype(np.int64)<<8)+shapes[:,i]
        result.extend((word%4096,word//4096))
    return result


def entries(prime, catalogue=CATALOGUE):
    with zipfile.ZipFile(catalogue) as archive:
        metadata = json.loads(archive.read("format.json"))
        if not 2<=prime<=metadata["limit"]:
            raise ValueError("prime outside the catalogue")
        block=prime//metadata["block"]
        if f"{block:03d}.bin" not in archive.namelist():
            raise ValueError("the requested population is composite")
        ps,counts,shapes = read_block(archive,block)
        i = int(np.searchsorted(ps,prime))
        if i==len(ps) or ps[i]!=prime:
            raise ValueError("the requested population is composite")
        start = int(counts[:i].sum())
        for row in zip(*unpack(shapes[start:start+int(counts[i])])):
            rooms = room_certificate(prime,*map(int,row))
            if not rooms:
                raise ArithmeticError("invalid shape in catalogue")
            a,b,c,u,v,w = rooms
            if w<c:
                a,b,c,u,v,w = u,v,w,a,b,c
            choices = []
            for opener,den in [(j,prime-w) for j in sorted((a,b))]+[(j,prime-c) for j in sorted((u,v))]:
                g=gcd(opener,den)
                j,h=opener//g,den//g
                choices.append((Fraction(j,h),*epsilon_class(j,h)))
            yield ((min(a,b),max(a,b),c),(min(u,v),max(u,v),w)),choices


if __name__=="__main__":
    cli=ArgumentParser(description=__doc__)
    cli.add_argument("prime",type=int,nargs="?")
    cli.add_argument("--build",type=Path,metavar="SHAPES",help="pack the binary --golden-shapes output")
    cli.add_argument("--catalogue",type=Path,default=CATALOGUE)
    args=cli.parse_args()
    if args.build is not None:
        build(args.build,args.catalogue)
    elif args.prime is not None:
        found=list(entries(args.prime,args.catalogue))
        print(f"{args.prime}: {len(found)} reversible slip pairs")
        for rooms,choices in found:
            print(rooms,[(str(s),k,sign,norm) for s,k,sign,norm in choices])
    else:
        cli.error("provide a prime or --build SHAPES")
