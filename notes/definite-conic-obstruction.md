# How many independent ways can a prime rule out the definite conics?

Research draft, November 29, 2026. Write $H=\max(|k|,l)$ for the height of a reduced conic parameter $\kappa=k/l$ with $l>0$. The definite members of the [second conic pencil](imaginary-conic-families.md) are precisely those with

$$
 D(k,l)=(k^2-5kl-5l^2)(k^2-kl-l^2)<0 .
$$

Let $r(H)$ be the rank over $\mathbb F_2$ of the rational square classes of all these negative numbers of height at most $H$.

1. The primes at which **every** such conic fails its necessary splitting test have exact density $2^{-r(H)}$, with $r(H)\asymp H^2/\log H$. Even allowing arbitrary common divisors of the six raw rooms cannot produce a reversal on these conics at such a prime.
2. Using Dirichlet GRH, there are arbitrarily large primes $p$ at which this failure holds simultaneously through height $c\sqrt{\log p\,\log\log p}$, for an absolute $c>0$. On dyadic intervals one can also count these primes uniformly while the predicted count exceeds the square-root error below.
3. A certified 1,405-bit prime rules out all 225 definite parameters of height at most 32. Their 107 distinct fields impose 78 independent signs. Their simultaneous failure has density exactly $2^{-78}$.

These statements concern one mechanism for producing reversals. The positive definite construction reaches almost every prime when arbitrarily large conics are allowed. An individual prime can also have a reversal from a different family. The proofs here await independent review.

## Why every sign can fail at once

The population of the raw rooms at a rational point $X/Y$ on the conic is $Q=A X^2+BXY+CY^2$ with discriminant $D(k,l)$. Take $X,Y$ coprime. A reversal of population $p$ gives $p\mid Q$, including when the raw rooms share a common factor. For $p>11H^2$ the factors of $D$ are nonzero modulo $p$. A nonsingular binary quadratic form with a projective zero modulo $p$ must have square discriminant there.

For primitive $k,l$, the coefficient $B=k^2+kl+l^2$ is odd. Thus $D\equiv1\bmod4$, and its signed squarefree part is an odd fundamental discriminant. All its prime factors are at most $11H^2$. In fact, the two factors of $D$ are norms from $\mathbb Q(\sqrt5)$, of $k-(1+3\varphi)l$ and $k-\varphi l$, respectively. A prime inert in that field has even valuation in either norm. Consequently the only primes in the squarefree conductors are 5 and the primes splitting in $\mathbb Q(\sqrt5)$.

Let $M$ be the product of the primes in those conductors. The quadratic characters on $(\mathbb Z/M\mathbb Z)^*$ have rank $r(H)$, since primitive quadratic characters correspond injectively to signed fundamental square classes. Each negative discriminant defines an odd character. In particular the class $-1\bmod M$ sets *all* signs to $-1$ consistently. The complete set of classes doing so is one coset of a subgroup of index $2^{r(H)}$. Dirichlet's prime number theorem in arithmetic progressions gives the density.

## Matching upper and lower bounds on the rank

The upper bound follows from the support on primes at most $11H^2$, together with the sign. For the lower bound, take $1.99<k/l<2.01$ and $0.30H<l<0.40H$. The first norm factor in $D$ is negative with absolute value comparable to $H^2$. The other factor is positive, smaller in absolute value, and nonzero.

Write $\alpha=k-(1+3\varphi)l$. Impose $\alpha\equiv1\bmod 3\mathcal O_{\mathbb Q(\sqrt5)}$ on prime elements in the real two-dimensional region just described. In the integral basis $1,\varphi$ this condition ensures that $l$ and $k$ recovered from $\alpha$ are integers. The region is a dilate of a fixed convex quadrilateral of nonzero area, bounded away from both real axes in the embedding coordinates. Mitsui's prime element theorem for this fixed field, modulus and region gives $\gg H^2/\log H$ prime elements. Those with rational prime ideal norm a square contribute $O(H)$, because their underlying rational prime is $O(H)$ and only boundedly many units can occur in this fixed range of embedding ratios. At the remaining elements $|N\alpha|=\ell$ is rational prime, and $k,l$ are automatically coprime. A given $\ell$ supplies at most two ideals and $O(1)$ units in the same region. Hence there are $\gg H^2/\log H$ distinct such primes $\ell$. [Kai, Mitsui's theorem, Theorem 1.2.1](https://arxiv.org/pdf/2209.11816#page=2)

For each such $\ell$, choose one parameter. Its discriminant is $-\ell(k^2-kl-l^2)$, and the positive factor is strictly smaller than $\ell$. The largest prime in this square class is therefore $\ell$, with exponent one. The chosen classes with distinct largest primes are linearly independent by taking the largest pivot in any proposed relation. This proves the matching lower bound.

## Uniform count for a growing family

For $X>11H^2$, write $N(X,H)$ for the number of primes in $(X,2X]$ missing all these splitting tests. Under Dirichlet GRH the ordinary prime number theorem for each character modulo $M$, with its uniform square-root error, gives

$$
 N(X,H)=2^{-r(H)}\bigl(\operatorname{Li}(2X)-\operatorname{Li}(X)\bigr)
       +O\!\left(\sqrt X\,(\log X+H^2)^2\right).
$$

Indeed the indicator of a character coset is its Fourier expansion over the $2^{r(H)}$ characters in the span. The sum of absolute coefficients is one. Every primitive conductor in this expansion divides $M$, with $\log M\ll H^2$ by Chebyshev's bound. Passing from primitive to induced characters costs only primes dividing $M$, all below the interval. Partial summation from the usual GRH estimate for $\psi(t,\chi)$ gives the displayed, slightly relaxed error. This application uses GRH for ordinary Dirichlet characters only. [Lamzouri, Li and Soundararajan, prime sums and residue cosets](https://arxiv.org/pdf/1309.3595) · [Formal Dirichlet GRH statements](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Statements.lean)

Put $H=\lfloor c\sqrt{\log X\,\log\log X}\rfloor$ with $c$ sufficiently small. The rank upper bound gives $2^{r(H)}<X^{1/4}$ for all sufficiently large $X$, so the main term dominates. With a sufficiently large constant in the same choice of $H$, the lower bound on the rank instead gives $N(X,H)\ll\sqrt X(\log X+H^2)^2$. The estimates locate a scale at which missed splitting tests can be both genuinely rare and provably realized.

## Numerical certificate

The verification script builds the squarefree supports from the two quadratic factors, eliminates their parity vectors over $\mathbb F_2$, and can construct a prime $p=k_0 2^n+1$ with $p\equiv-1\bmod M$. For $H=32$ it finds $n=705$, $0<k_0<2^{705}$ odd, and $3^{(p-1)/2}\equiv-1\bmod p$. Proth's theorem proves primality. Equivalently, every prime divisor of $p$ must be $1\bmod 2^{705}$, hence exceeds $\sqrt p$. The script checks the Legendre symbol separately for all 107 distinct fields. The SHA-256 of the decimal digits is $\mathtt{f38c4e262a17628cc86203a1e1bbc30f6ab1ea7b9b38a2cd6788fad34c49f9d6}$. [Reproduce with height 32 and the construct option](../verification/definite_local_rank.py)

At this very prime the fixed opening ratio $1/4$ produces a positive exact reversal. Its opening discriminant is $916=4\cdot229$. The script reconstructs and checks the six integer rooms directly. Their SHA-256 as comma-separated decimal numbers, after ordering the two opening rooms and then the histories, is $\mathtt{d2ea720736586983e779f2b88cef54c8bb038fe783fa2d675781dad233693619}$. The prime has 423 decimal digits.

| Height | Definite parameters | Distinct fields | Rank |
|---:|---:|---:|---:|
| 8 | 16 | 6 | 6 |
| 16 | 55 | 26 | 23 |
| 32 | 225 | 107 | 78 |
| 100 | 2,080 | 1,012 | 519 |
| 200 | 8,365 | 4,076 | 1,806 |
| 400 | 33,264 | 16,298 | 6,306 |
