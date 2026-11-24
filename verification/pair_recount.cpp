// Independent recount of reversible slip pairs at a prime.
//
// This shares no code or theory with handshake.cpp or pair_sweep.hpp. It uses
// no labels, height bounds or content formula. For every final room w it lists
// every factorization a*b = w*(p-w) from the divisors of w and p-w, forms the
// forced second slip, and tests the reversed order directly.
//
//   g++ -O2 -std=c++11 pair_recount.cpp -o pair_recount
//   echo 523597 | ./pair_recount          prints "523597 1"
//
// Reads primes on standard input and prints "prime count" per line.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <set>
#include <utility>
#include <vector>

typedef unsigned long long u64;

static std::vector<int> spf;

static void divisors(int n, std::vector<unsigned>& out) {
    out.clear();
    out.push_back(1);
    while (n > 1) {
        int q = spf[n], e = 0;
        while (n % q == 0) { n /= q; ++e; }
        size_t size = out.size();
        unsigned power = 1;
        for (int k = 0; k < e; ++k) {
            power *= q;
            for (size_t i = 0; i < size; ++i) out.push_back(out[i] * power);
        }
    }
}

static bool is_square(u64 value) {
    u64 r = (u64) std::sqrt((long double) value);
    while (r * r > value) --r;
    while ((r + 1) * (r + 1) <= value) ++r;
    return r * r == value;
}

int main() {
    std::vector<int> primes;
    int p, largest = 0;
    while (std::scanf("%d", &p) == 1) {
        primes.push_back(p);
        largest = std::max(largest, p);
    }
    spf.assign(largest + 1, 0);
    for (int i = 2; i <= largest; ++i)
        if (!spf[i])
            for (int j = i; j <= largest; j += i)
                if (!spf[j]) spf[j] = i;

    std::vector<unsigned> low, high;
    for (size_t index = 0; index < primes.size(); ++index) {
        p = primes[index];
        std::set<std::pair<u64, u64> > found;
        for (int w = 1; 2 * w < p; ++w) {
            const u64 product = (u64) w * (u64) (p - w);
            divisors(w, low);
            divisors(p - w, high);
            for (size_t i = 0; i < low.size(); ++i) {
                const u64 a1 = low[i], b1 = (unsigned) w / low[i];
                for (size_t j = 0; j < high.size(); ++j) {
                    const u64 a = a1 * high[j];
                    const u64 b = b1 * ((unsigned) (p - w) / high[j]);
                    if (a > b) continue;
                    const u64 merged = a + b;
                    if (merged >= (u64) p) continue;
                    const u64 second = merged * ((u64) p - merged);
                    if (second == product) continue;
                    // Reverse order: a group of w or p-w splits with product `second`.
                    for (int side = 0; side < 2; ++side) {
                        const u64 group = side ? (u64) (p - w) : (u64) w;
                        if (group * group < 4 * second) continue;
                        if (is_square(group * group - 4 * second)) {
                            found.insert(std::make_pair(std::min(product, second),
                                                        std::max(product, second)));
                            break;
                        }
                    }
                }
            }
        }
        std::printf("%d %u\n", p, (unsigned) found.size());
        std::fflush(stdout);
    }
    return 0;
}
