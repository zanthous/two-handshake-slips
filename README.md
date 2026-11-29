# The two handshake slips conjecture

A party begins with its guests in three rooms. Within each room everyone has already shaken hands with everyone else. Two of the rooms are joined, and every two guests who have not yet met shake hands. Then the third room is joined to them, and again every two guests who have not yet met shake hands. The host writes the number of handshakes at each of the two stages on a slip of paper.

With 18 guests, rooms of 5, 9 and 4 give the slips 45 and then 56, while rooms of 7, 8 and 3 give 56 and then 45, so the two slips do not reveal which was written first. We call a party size **reversible** when some pair of different numbers can arise in both orders in this way.

**Conjecture.** Every party size from 13,992 onward is reversible.

**Verified through ten billion.** There are exactly 202 exceptions among party sizes from 3 through 10,000,000,000. The largest is 13,991. Scaling a reversal gives one at every multiple of its population. Combined with a finite check of 6,510 products, this reduces the conjecture to prime populations above 6,971. The first possible new exception is therefore a prime greater than ten billion. The conjecture remains open. [Coverage data and verification](verification/README.md#repeat-the-full-coverage-check)

The November 24 preprint reports the original census through one billion. It also gives a computer-assisted proof that at least one of the first twelve multiples of every integer greater than one is reversible, and studies how often exceptions can occur. [Preprint (PDF)](handshake-slips.pdf) · [LaTeX source](handshake-slips.tex)

The November 29 research notes extend the census and examine the gap between passing divisibility tests and finding six positive whole-number rooms. At one 423-digit prime, 8,610 candidate equations pass local tests through parameter height 500. None of them gives a reversal there, although an explicit larger parameter does. The notes include the example, the proof arguments and the programs for checking them. The mathematical arguments await independent review. [Follow-up results](notes/README.md)

## Check the computations

Run these commands from the repository root with Python 3.10 or later.

```sh
python verification/check_reduction.py
python verification/check_counts.py
python verification/check_coverage.py
```

These commands check the 6,510 room certificates, the archived reversible-pair counts for all 664,579 primes through ten million, and the prime totals in each coverage interval through ten billion. The verification guide gives the commands for replaying the witness searches and checking the finite proofs. [Verification guide](verification/README.md)

## Build the paper

With a standard LaTeX installation, run pdfLaTeX twice from the repository root to resolve the internal references.

```sh
pdflatex -halt-on-error handshake-slips.tex
pdflatex -halt-on-error handshake-slips.tex
```

## Credit and license

Zanthous directed the project. AI models proposed the conjecture, developed the arguments, wrote and ran the verification software, and drafted the manuscript. The repository carries the CC0 1.0 Universal public-domain dedication. [License](LICENSE)
