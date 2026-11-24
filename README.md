# The two handshake slips conjecture

At a party in three rooms, two rooms join and then the third joins them. Everyone has already shaken hands within their own room. After each merger the host writes down how many new handshakes occurred. With 18 guests the two slips can read 45 and 56 in either order. Rooms of 5, 9 and 4 give 45 then 56. Rooms of 7, 8 and 3 give 56 then 45.

**Conjecture.** For every guest count from 13,992 onward, some pair of different slip values can occur in either order. A census of populations from 3 through one billion found 202 exceptions, the last at 13,991. The conjecture for all larger populations is open.

The preprint gives the reduction to prime populations, a computer-assisted proof that one of the first twelve multiples of each integer greater than one admits a reversal, and analytic arguments about the frequency of exceptions. The proofs await independent mathematical review. [Read the preprint (PDF)](handshake-slips.pdf) · [LaTeX source](handshake-slips.tex)

## Check the computations

Run these commands from the repository root with Python 3.10 or later.

```sh
python verification/check_reduction.py
python verification/check_counts.py
```

The first command checks the six room sizes in each of the 6,510 certificates used in the reduction to primes. The second checks the archived counts for all 664,579 primes through ten million. The verification guide also explains how to regenerate those counts, repeat the coverage check through one billion, and check the finite part of the twelve-multiples proof. [Verification guide](verification/README.md)

## Build the paper

With a standard LaTeX installation, run pdfLaTeX twice from the repository root to resolve the internal references.

```sh
pdflatex -halt-on-error handshake-slips.tex
pdflatex -halt-on-error handshake-slips.tex
```

## Credit and license

Zanthous directed the project. AI models proposed the conjecture, developed the arguments, wrote and ran the verification software, and drafted the manuscript. The repository carries the CC0 1.0 Universal public-domain dedication. [License](LICENSE)
