# Follow-up results on the two handshake slips

November 29, 2026. These AI-generated research notes accompany the November 24 preprint. The cutoff conjecture remains open. The programs check the stated finite computations. The general mathematical arguments await independent review. [Original preprint](../handshake-slips.pdf) · [Verification guide](../verification/README.md)

## What happens at one prime?

For a party with a prime number $p$ of guests, a reversal needs six positive whole-number room sizes. A candidate family can pass every divisibility test and still fail to supply those rooms. The notes give a bound on how far one has to search to pass the local tests. For every sufficiently large $p$, the argument using Dirichlet GRH gives a positive definite quadratic family with parameter height $O(\log p)$ on which the room equations have solutions modulo every prime power and over the positive reals. Here height is the larger of the numerator and denominator of the reduced parameter. [Proof and finite certificates](least-split-definite-conic.md) · [Dirichlet GRH input](dirichlet-grh.md)

At a specific 423-digit prime the first families pass the splitting test at height 33. Through height 500, 15,271 families split and 8,610 admit a candidate target norm at every prime. None gives six positive whole-number rooms with the two slips reversed. An explicit family with a 211-digit parameter height does. On the simplest family, by comparison, the exact fraction of all primes giving a reversal is $\arctan(\sqrt{11}/17)/\pi$, about 6.133%. [423-digit example](least-split-definite-conic.md#the-first-three-modular-successes-at-the-423-digit-prime) · [Exact density](least-split-definite-conic.md#the-exact-fraction-captured-by-the-first-conic)

## How many populations have a reversal?

The full census now reaches ten billion. At larger sizes the draft bounds the number of exceptions through $X$ by $O(X\exp(-c(\log\log X)^2))$ for some $c>0$. The argument even gives many distinct slip pairs at most populations. Such a bound still permits isolated failures beyond the census. [Census totals](../verification/coverage.csv) · [Exceptional-set argument](quantitative-exceptions.md)

For every prime $p$, some prime multiplier $q\le 97$ gives a reversal at $pq$ whose six rooms have no common divisor greater than one. Other notes study powers of a prescribed base and the number of prime factors of the room sizes. [Prime multipliers](prime-multiplier-histories.md) · [Several prescribed prime divisors](primitive-multiples.md) · [Prime exponents](prime-exponent-histories.md) · [Simultaneous exponents](simultaneous-prime-exponents.md) · [Prime factors of room sizes](prime-room-factors.md) · [Rooms at a prescribed multiple](prescribed-factor-rooms.md)

## Further proofs

| Question | Research notes |
|---|---|
| Which quadratic fields can supply actual rooms? | [Three fixed fields](fixed-quadratic-fields.md) · [Positive definite families](imaginary-conic-families.md) · [Four large fields at once](large-opening-fields.md) · [Ranks of the associated twists](opening-twist-ranks.md) |
| What can congruences force at a given prime? | [Simultaneous obstructions](definite-conic-obstruction.md) · [An identity forcing many split fields](splitting-opening-triples.md) · [Near misses in those fields](many-field-windows.md) · [Matching one slip](projected-seatings.md) · [Local tests for the other slip](local-square-tests.md) |
| How far can a fixed list of constructions go? | [Missing the first two multiples](first-two-multiples.md) · [Unbalanced opening ratios](unbalanced-ratios.md) · [Fixed curves at prime exponents](curves-at-prime-exponents.md) |
| Can a formula produce large families of reversals? | [Prime populations on a cubic](cubic-prime-seatings.md) · [Every odd degree](odd-degree-histories.md) · [Restrictions on even degrees](polynomial-boundary.md) |
| What happens in the simpler square-window problem? | [Spacing the modular square roots](square-window-root-spacing.md) · [A sharp obstruction from the interval](sharp-square-window.md) |

The earlier arguments used in these proofs and the survey of related results are available separately. [Earlier arguments](background.md) · [Related literature and tests of possible transfers](related-results-2026-11-25.md)
