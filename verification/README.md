# Verification for *The two handshake slips conjecture*

Run the commands below from the directory containing this file. The census requires a C++11 compiler. Use Python 3.10 or later for the scripts. The interval certificate and the table check use its standard library. The error-level command uses SymPy (tested with 1.14.0) to check that the input is prime. The optional model and short-construction checks also use NumPy.

## Check the statements with short computations

~~~sh
g++ -O3 -std=c++11 handshake.cpp -o handshake
g++ -O3 -std=c++11 pair_recount.cpp -o pair_recount
./handshake 13991 --prime-reduction
python check_reduction.py --recount ./pair_recount
python prime_multiples.py
python ratio_steps.py 500113 --max-error 2 --independent
python check_counts.py
~~~

On Windows use PowerShell and run the binaries as `.\handshake.exe` and `.\pair_recount.exe`. The compiler command can specify `-o handshake.exe` and `-o pair_recount.exe` explicitly.

- The reduction tests every population from 3 through 13,991. Its interval counts sum to 202 exceptions. It then tests all 6,510 distinct products required by the minimal-counterexample proof. The largest is 97,531,261. The CSV files give the 202 small exceptions and one pair of room triples for each product. `check_reduction.py` verifies every archived witness directly. With `--recount` it also checks all 202 listed failures using the independent divisor program. On Windows pass `--recount .\pair_recount.exe`.
- The exact interval certificate enumerates the rational endpoints for the three quadratic forms in Appendix A. There are 4, 8 and 10 reduced basis cases. The bounds on the multiplier are 6, 9 and 12. The same program enumerates the triples at the first eleven multiples of seven and exhibits a reversal at 84.
- At 500,113 both error algorithms return 3, 0, 28, 0 and 7 ordered records at levels −2 through +2. The 28 at zero give 14 unordered reversible pairs.
- The gzipped CSV has the columns `prime,pairs`, one row per prime from 2 through ten million. `check_counts.py` sieves that interval independently, checks every row's prime and the aggregate counts, and reports 18,695,965 pairs, a last zero at 6,971 and a last single at 523,597.

For a separate enumeration of reversible pairs at a particular prime, run `pair_recount`, enter one prime per line, then end standard input. The program factors every possible last slip and counts distinct pairs. At 37, 6,971, 13,999, 500,113 and 523,597 it gives 2, 0, 9, 14 and 1 pairs, respectively. `handshake --prime-pairs 500113` prints the fourteen pairs of room triples for the isolation example.

## Repeat the full coverage check

Run the prime reduction above and the following six disjoint intervals. A composite first failure would have to be one of the products already checked. Each sweep verifies positive witnesses in the original equations. It uses direct factorization for primes left over after the faster room-formula and ratio tests. In each command the interval endpoints are inclusive and the final argument sets the initial ratio search height.

~~~sh
./handshake --prime-sweep 13992 2000000 24
./handshake --prime-sweep 2000001 10000000 24
./handshake --prime-sweep 10000001 50000000 32
./handshake --prime-sweep 50000001 100000000 32
./handshake --prime-sweep 100000001 200000000 32
./handshake --prime-sweep 200000001 1000000000 32
~~~

| Interval | Primes checked | Exceptions |
|:---|---:|---:|
| 13,992–2,000,000 | 147,283 | 0 |
| 2,000,001–10,000,000 | 515,646 | 0 |
| 10,000,001–50,000,000 | 2,336,555 | 0 |
| 50,000,001–100,000,000 | 2,760,321 | 0 |
| 100,000,001–200,000,000 | 5,317,482 | 0 |
| 200,000,001–1,000,000,000 | 39,768,597 | 0 |

`coverage.csv` gives the inclusive endpoints and the number of primes certified at each of the three stages. In each row the three stage counts and the exceptions sum to the number of primes checked.

## Regenerate the multiplicity table

The following commands regenerate the counts and compare every row to the archive. The generated CSV has no header.

~~~sh
./handshake --all-prime-counts 10000000 > counts.csv
python check_counts.py --compare counts.csv
~~~

For a short comparison, change the generator limit to `45000` and run `python check_counts.py --compare counts.csv --through 45000`. The sequences should agree at every one of the 4,675 primes through that bound. Running `check_counts.py` without `--compare` checks the archived table and its totals.
