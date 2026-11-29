// Enumerate all opening square classes supported on primes <= bound, including
// ratios where the remaining cofactor is a nontrivial square. Output: class r d.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <utility>
#include <vector>

using u64 = std::uint64_t;

static int gcd(int a, int b) {
    while (b) {
        const int remainder = a%b;
        a = b; b = remainder;
    }
    return a;
}

static u64 quartic(u64 r, u64 d) {
    const u64 a = d*d-r*r;
    return (r*d)*(r*d) + 4*a*a;
}

static bool square(u64 n) {
    u64 a = static_cast<u64>(std::sqrt(static_cast<long double>(n)));
    while (a*a > n) --a;
    while ((a+1)*(a+1) <= n) ++a;
    return a*a == n;
}

static void strip(int p, u64 &n, u64 &s) {
    bool odd = false;
    while (n % p == 0) {
        n /= p;
        odd = !odd;
    }
    if (odd) s *= p;
}

int main(int argc, char **argv) {
    if (argc != 3) return 2;
    const int height = std::atoi(argv[1]), bound = std::atoi(argv[2]);
    if (height < 2 || height > 40000 || bound < 2 || bound > 100000) return 2;
    std::vector<bool> prime(bound+1,true);
    std::vector<std::pair<int,std::vector<int>>> roots;
    for (int p=2; p<=bound; ++p) {
        if (!prime[p]) continue;
        if (p <= bound/p)
            for (int j=p*p; j<=bound; j+=p) prime[j] = false;
        if (p==2) continue;
        std::vector<int> row;
        for (int t=1; t<p; ++t) {
            const u64 z = static_cast<u64>(t)*t%p;
            const u64 a = (1+p-z)%p;
            if ((z+4*a*a)%p == 0) row.push_back(t);
        }
        if (!row.empty()) roots.emplace_back(p,std::move(row));
    }
    for (int d=2; d<=height; ++d) {
        std::vector<u64> cofactor(d),sf(d,1);
        for (int r=1; r<d; ++r) {
            if (gcd(r,d)!=1) continue;
            cofactor[r] = quartic(r,d);
            strip(2,cofactor[r],sf[r]);
        }
        for (const auto &row : roots) {
            const int p = row.first;
            if (d%p==0) continue;
            for (int t : row.second) {
                const int first = static_cast<u64>(t)*d%p;
                for (int r=first; r<d; r+=p)
                    if (cofactor[r]) strip(p,cofactor[r],sf[r]);
            }
        }
        for (int r=1; r<d; ++r)
            if (cofactor[r] && square(cofactor[r]))
                std::cout << sf[r] << ' ' << r << ' ' << d << '\n';
    }
}
