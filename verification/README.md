# Verification for *The two handshake slips conjecture*

Run the commands below from the directory containing this file. The three archive checks use Python 3.10 or later and its standard library. The census uses C++11. Replaying the final two large intervals requires GCC with OpenMP and 64-bit arithmetic, with 128-bit integer products for the interval through ten billion. The follow-up calculations that use SymPy and NumPy can be run after installing them with `python -m pip install sympy numpy`. Run the Python certificate programs with assertions enabled, as in the commands below.

## Check the statements with short computations

~~~sh
g++ -O3 -std=c++11 handshake.cpp -o handshake
g++ -O3 -std=c++11 pair_recount.cpp -o pair_recount
./handshake 13991 --prime-reduction
python check_reduction.py --recount ./pair_recount
python prime_multiples.py
python ratio_steps.py 500113 --max-error 2 --independent
python check_counts.py
python check_coverage.py
~~~

On Windows use PowerShell and run the binaries as `.\handshake.exe` and `.\pair_recount.exe`. The compiler command can specify `-o handshake.exe` and `-o pair_recount.exe` explicitly.

To check the archived files byte for byte on a system with GNU coreutils, run `sha256sum -c SHA256SUMS.txt` in this directory.

- The reduction tests every population from 3 through 13,991. Its interval counts sum to 202 exceptions. It then tests all 6,510 distinct products required by the minimal-counterexample proof. The largest is 97,531,261. The CSV files give the 202 small exceptions and one pair of room triples for each product. `check_reduction.py` verifies every archived witness directly. With `--recount` it also checks all 202 listed failures using the independent divisor program. On Windows pass `--recount .\pair_recount.exe`.
- The exact interval certificate enumerates the rational endpoints for the three quadratic forms in Appendix A. There are 4, 8 and 10 reduced basis cases. The bounds on the multiplier are 6, 9 and 12. The same program enumerates the triples at the first eleven multiples of seven and exhibits a reversal at 84.
- At 500,113 both error algorithms return 3, 0, 28, 0 and 7 ordered records at levels −2 through +2. The 28 at zero give 14 unordered reversible pairs.
- The gzipped CSV has the columns `prime,pairs`, one row per prime from 2 through ten million. `check_counts.py` sieves that interval independently, checks every row's prime and the aggregate counts, and reports 18,695,965 pairs, a last zero at 6,971 and a last single at 523,597.
- `check_coverage.py` counts primes independently at each interval endpoint. It checks continuity of the nine intervals, the three stage totals in every row and the reported zero exceptions. Altogether the intervals contain 455,050,861 primes. The archived figures for the large sweeps are aggregate counts. Replaying a sweep reconstructs and checks the two room triples before counting a prime.

For a separate enumeration of reversible pairs at a particular prime, run `pair_recount`, enter one prime per line, then end standard input. The program factors every possible last slip and counts distinct pairs. At 37, 6,971, 13,999, 500,113 and 523,597 it gives 2, 0, 9, 14 and 1 pairs, respectively. `handshake --prime-pairs 500113` prints the fourteen pairs of room triples for the isolation example.

## Repeat the full coverage check

Run the prime reduction above and the following nine disjoint intervals to repeat the completed census. A composite first failure would have to be one of the products already checked. Each sweep verifies positive witnesses in the original equations. The serial program uses direct factorization for primes left over after the room-formula and ratio tests. The parallel program searches successively larger ratios and prints any prime still unresolved. The two recorded parallel runs ended with zero unresolved primes. Endpoints are inclusive.

~~~sh
./handshake --prime-sweep 13992 2000000 24
./handshake --prime-sweep 2000001 10000000 24
./handshake --prime-sweep 10000001 50000000 32
./handshake --prime-sweep 50000001 100000000 32
./handshake --prime-sweep 100000001 200000000 32
./handshake --prime-sweep 200000001 1000000000 32
./handshake --prime-sweep 1000000001 2000000000 24
~~~

Compile the parallel version for the final two intervals. The last arguments set the initial ratio height and the number of threads. Fewer threads give the same certified populations. A short test run from 9,999,998,001 through 10,000,000,000 certifies all 80 primes in that interval.

~~~sh
g++ -O3 -std=c++11 -fopenmp -ftrapv handshake.cpp -o handshake-parallel
./handshake-parallel --parallel-prime-sweep 2000000001 3000000000 24 12
./handshake-parallel --parallel-prime-sweep 3000000001 10000000000 24 20
~~~

| Interval | Primes checked | Exceptions |
|:---|---:|---:|
| 13,992–2,000,000 | 147,283 | 0 |
| 2,000,001–10,000,000 | 515,646 | 0 |
| 10,000,001–50,000,000 | 2,336,555 | 0 |
| 50,000,001–100,000,000 | 2,760,321 | 0 |
| 100,000,001–200,000,000 | 5,317,482 | 0 |
| 200,000,001–1,000,000,000 | 39,768,597 | 0 |
| 1,000,000,001–2,000,000,000 | 47,374,753 | 0 |
| 2,000,000,001–3,000,000,000 | 46,227,250 | 0 |
| 3,000,000,001–10,000,000,000 | 310,602,974 | 0 |

[Coverage data](coverage.csv) gives the number of primes certified by each method. For the last two intervals the individual-ratio totals combine heights 25–96 and 97–384. The splits were 288,355 + 65 and 1,937,457 + 415, respectively. Thus every population from 13,992 through ten billion is reversible. Every composite between ten and twenty billion also follows: each of its proper factors is at most ten billion, and the reduction already checked all relevant products of two exceptional factors.

## Regenerate the multiplicity table

The following commands regenerate the counts and compare every row to the archive. The generated CSV has no header.

~~~sh
./handshake --all-prime-counts 10000000 > counts.csv
python check_counts.py --compare counts.csv
~~~

For a short comparison, change the generator limit to `45000` and run `python check_counts.py --compare counts.csv --through 45000`. The sequences should agree at every one of the 4,675 primes through that bound. Running `check_counts.py` without `--compare` checks the archived table and its totals.

## Check the follow-up results

The simplest positive definite family supplies a reversal at 40,751 of the 664,579 primes through ten million. This short enumeration uses only the Python standard library and checks the original handshake products for each successful pair of histories.

~~~sh
python height_two_density.py 10000000
~~~

The descent giving the logarithmic height bound has two independent interval verifiers. The Python program also checks the 131 starting prime classes through 1,728. The C++ verifier checks 2,884 choices on 8,192 closed intervals. [Mathematical argument](../notes/least-split-definite-conic.md#exact-interval-certificate)

~~~sh
python definite_pivot_cover.py
g++ -O2 -std=c++11 -ftrapv verify_definite_pivots.cpp -o verify-definite-pivots
./verify-definite-pivots
~~~

For the 423-digit example, the first command below tests every possible content through height 33. The second reconstructs the explicit positive reversal on the conic with a 211-digit parameter height and checks all six rooms. To reproduce the two larger **parameter** searches at this same fixed prime, use `--min-height 1 --height 180 --all-contents` or `--min-height 1 --height 500`. Through height 180 the unrestricted check gives 1,649 split conics, 972 everywhere-local targets, 57 with an integral representation at a candidate content, 20 with the correct content, and zero positive reversals. The height-500 check gives 15,271 split conics, 8,610 everywhere-local targets and zero reversals. [Full example](../notes/least-split-definite-conic.md#the-first-three-modular-successes-at-the-423-digit-prime)

~~~sh
python definite_prime_probe.py --min-height 1 --height 33 --all-contents
python definite_prime_probe.py --known-reversal
~~~

For the prime-multiplier result the interval checks give caps of 31, 47 and 97 on the three respective opening families. The second command verifies the lists for populations divisible by up to three different primes, and the third computes lower bounds for the prime densities. [Prime-multiplier proof](../notes/prime-multiplier-histories.md)

~~~sh
python prime_multiplier_intervals.py
python prime_multiplier_check.py --certificate
python prime_multiplier_density.py
~~~

## Regenerate the opening-ratio catalogue

Two follow-up scripts use the opening ratios of all 18,695,965 reversible slip pairs through ten million. The portable archive is about 90 MB and can be generated from the included source and multiplicity table. The following commands are for a POSIX shell. On Windows PowerShell, run the binary-output command as `cmd /c ".\handshake.exe --golden-shapes 10000000 > shapes.bin"` to preserve the bytes.

~~~sh
./handshake --golden-shapes 10000000 > shapes.bin
python golden_catalogue.py --build shapes.bin
python golden_catalogue.py 37
python fixed_field_census.py
python opening_sign_census.py
~~~

The packer checks the number of records at every prime against the shipped CSV. At 37 it should print two reversible slip pairs. The reference ZIP has SHA-256 `835f9e58019d43ab3ffac86e0b06478828b4ca2f6bbd29f58f05c837b1f822d8`. Compressed bytes may depend on the zlib version. [Fixed-field counts](../notes/fixed-quadratic-fields.md) · [Twist-sign counts](../notes/opening-twist-ranks.md)
