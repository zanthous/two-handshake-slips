"""Reproduce the handshake census comparisons and the local-density calculation."""
from argparse import ArgumentParser
from itertools import product
from math import exp, isqrt, log, pi, sin, cos, sqrt
from pathlib import Path
from statistics import linear_regression

import numpy as np

HERE = Path(__file__).resolve().parent


def primes_through(limit):
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[:2] = False
    for n in range(2, isqrt(limit) + 1):
        if sieve[n]:
            sieve[n*n::n] = False
    return np.flatnonzero(sieve)


def modular_coefficients(limit):
    """Coefficients of q times the four Euler products at 1, 3, 5 and 15."""
    series = np.zeros(limit + 1, dtype=np.int64)
    series[1] = 1
    for scale in (1, 3, 5, 15):
        result = series.copy()
        for j in range(1, isqrt(2*limit//(3*scale)) + 3):
            for shift in (scale*j*(3*j-1)//2, scale*j*(3*j+1)//2):
                if shift <= limit:
                    if j % 2:
                        result[shift:] -= series[:-shift]
                    else:
                        result[shift:] += series[:-shift]
        series = result
    return series


def unit_count(q, trace):
    if q in (2, 3, 5):
        return {2: 9, 3: 14, 5: 41}[q]
    chi = (0, 1, -1, -1, 1)[q % 5]
    return q*q + (4 + chi)*q + trace


def check_local():
    traces = modular_coefficients(31)
    for q in map(int, primes_through(31)):
        count = boundary = 0
        for a, b, u, v in product(range(q), repeat=4):
            s, t = a+b, u+v
            if q>5 and any((a,b,u,v)) and (a*b+t*t) % q == (u*v+s*s) % q == 0:
                boundary += 1
            if (a*b+t*t-t) % q or (u*v+s*s-s) % q:
                continue
            count += 1
            f, g = (b, a, 2*t-1, 2*t-1), (2*s-1, 2*s-1, v, u)
            if all((f[i]*g[j]-f[j]*g[i]) % q == 0 for i in range(4) for j in range(i)):
                raise ArithmeticError(f"Singular unit-total point modulo {q}")
        if count != unit_count(q, traces[q]):
            raise ArithmeticError(f"Incorrect local count at {q}")
        if q>5 and boundary != (q-1)*(q+1-traces[q]):
            raise ArithmeticError(f"Incorrect primitive zero-total count at {q}")
        print(f"q={q:2}  smooth unit-total points={count}")


def archimedean_density(order):
    """Integrate dt/|F(s,t)| analytically and ds by Gaussian quadrature."""
    nodes, weights = np.polynomial.legendre.leggauss(order)
    golden = (sqrt(5)-1)/2

    def section(s):
        a = 1-s*s
        discriminant_root = sqrt(s*s + 4*a*a)
        root = 2*a/(discriminant_root+s)

        def integral(left, right):
            ratio = (right+1/root)/(left+1/root) * (root-left)/(root-right)
            return abs(log(abs(ratio)))/discriminant_root

        edge, corner = 1/(1+s), (1-s)/s
        first = integral(0, min(edge, corner))
        if s < 0.5:
            # By symmetry this also integrates s > 1, t < 1.
            return first + 2*integral(1, corner)
        return first + integral(max(edge, corner), 1)

    total = 0.
    for left, right in ((0, 0.5), (0.5, golden), (golden, 1)):
        for x, weight in zip(nodes, weights):
            angle = (float(x)+1)*pi/4
            s = left + (right-left)*sin(angle)**2
            total += float(weight)*pi/4 * 2*(right-left)*sin(angle)*cos(angle)*section(s)
    return total


def leading_coefficient(limit=100_000, order=96):
    traces = modular_coefficients(limit)
    local_product = 1.
    for q in map(int, primes_through(limit)):
        chi = (0, 1, -1, -1, 1)[q % 5]
        local_product *= (1-1/q)**4*(1-chi/q)*unit_count(q, traces[q])/(q*q)
    real = archimedean_density(order)
    l_value = 2*log((1+sqrt(5))/2)/sqrt(5)
    return real*l_value*local_product/(36*8), real, local_product


def fit_models(data, coefficient):
    # Reproduce the pilot exactly, including its last seven-prime bin.
    p, n = data.T
    training = data[(p>1000) & (p<=45_000)]
    bins = [training[i:i+150] for i in range(0, len(training), 150)]
    power, intercept = linear_regression(
        [log(log(block[:, 0].mean())) for block in bins],
        [log(block[:, 1].mean()) for block in bins],
    )
    # Fix the fourth-order coefficient from the local densities. Match two
    # interval totals to estimate only the lower-order coefficients.
    matrix, target = [], []
    for lo, hi in ((1000, 45_000), (45_000, 1_000_000)):
        keep = (p>lo) & (p<=hi)
        lengths = np.log(p[keep])
        matrix.append([(lengths**3).sum(), (lengths**2).sum()])
        target.append((n[keep]-coefficient*lengths**4).sum())
    cubic, quadratic = np.linalg.solve(matrix, target)
    return exp(intercept), power, cubic, quadratic


def expected_tail(mean, start):
    # PNT integral in log p. At log p = 100 both fitted integrands have decayed
    # far below the displayed precision, and are decreasing super-exponentially.
    nodes, weights = np.polynomial.legendre.leggauss(32)
    left, result = log(start), 0.
    while left < 100:
        right = min(left+1, 100.)
        t = (left+right)/2 + (right-left)/2*nodes
        result += (right-left)/2*np.dot(weights, np.exp(t-mean(t))/t)
        left = right
    return result


def report(limit, order):
    coefficient, real, local = leading_coefficient(limit, order)
    data = np.loadtxt(HERE/'pair_counts_to_10000000.csv.gz', delimiter=',',
                      skiprows=1, dtype=np.int64)
    high = np.loadtxt(HERE/'pair_counts_high_samples.csv', delimiter=',',
                      skiprows=1, dtype=np.int64)
    c, k, cubic, quadratic = fit_models(data, coefficient)
    pilot = lambda t: c*t**k
    revised = lambda t: coefficient*t**4 + cubic*t**3 + quadratic*t**2
    print(f"Real integral {real:.9f}, finite product through {limit:,} {local:.9f}")
    print(f"Pilot {c:.9f} L^{k:.6f}; density model {coefficient:.9g} L^4 "
          f"+ {cubic:.9g} L^3 + {quadratic:.9g} L^2; L = log p")
    print("interval,primes,observed_mean,pilot_mean,density_model_mean,"
          "adjusted_dispersion,zeros,model_zeros,ones,model_ones")
    bounds = (1000, 45_000, 200_000, 1_000_000, 5_000_000, 10_000_000)
    intervals = list(zip(bounds, bounds[1:])) + [
        (20_000_000, 30_000_000), (45_000_000, 55_000_000),
        (90_000_000, 100_000_000), (160_000_000, 190_000_000),
    ]
    for lo, hi in intervals:
        source = data if hi <= bounds[-1] else high
        p, n = source[(source[:,0]>lo) & (source[:,0]<=hi)].T
        t = np.log(p)
        mu = revised(t)
        centered = mu*(n.sum()/mu.sum())
        dispersion = np.mean((n-centered)**2/centered)
        print(f"{lo}-{hi},{len(n)},{n.mean():.3f},{pilot(t).mean():.3f},{mu.mean():.3f},"
              f"{dispersion:.4f},{sum(n==0)},{np.exp(-mu).sum():.4g},"
              f"{sum(n==1)},{(mu*np.exp(-mu)).sum():.4g}")
    p, n = data.T
    print(f"{len(n):,} primes, {int(n.sum()):,} pairs")
    print("Largest primes with 0 through 4 pairs in the census:",
          [int(p[n==j].max()) for j in range(5)])
    for lo, hi, threshold in ((1_000_000, 5_000_000, 8),
                              (5_000_000, 10_000_000, 12),
                              (5_000_000, 10_000_000, 10)):
        band = (p > lo) & (p <= hi)
        mu = revised(np.log(p[band]))
        term = np.exp(-mu)
        expected = term.sum()
        for j in range(1, threshold + 1):
            term *= mu / j
            expected += term.sum()
        observed = np.count_nonzero(n[band] <= threshold)
        print(f"{lo:,} to {hi:,}: at most {threshold} pairs, "
              f"{observed} primes observed, {expected:.3f} predicted")
    mask = p>6971
    for name, mean in (("pilot", pilot), ("density model", revised)):
        zero = np.exp(-mean(np.log(p[mask])))
        print(f"{name}: expected zeros on (6971, 10^7] {zero.sum():.4f}, "
              f"independent-model chance of none {exp(float(np.log1p(-zero).sum())):.4f}")
        for start in (45_000, 1_000_000_000):
            print(f"{name}: PNT-integral expected zeros above {start:,} "
                  f"{expected_tail(mean,start):.4g}")


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--check-local', action='store_true')
    parser.add_argument('--product-through', type=int, default=100_000)
    parser.add_argument('--quadrature-order', type=int, default=96)
    args = parser.parse_args()
    if args.check_local:
        check_local()
    else:
        report(args.product_through, args.quadrature_order)
