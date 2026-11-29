# Four large quadratic fields in the same reversal

Research draft, November 29, 2026. All claims of density below concern rational primes. The arguments await independent review.

Each of the four opening rooms of a handshake reversal gives a reduced ratio $r/d$, obtained by dividing its size by the sum of the two opening rooms in the other history. The corresponding positive squarefree integer is

$$
                  k(r,d)=\operatorname{sf}\big((rd)^2+4(d^2-r^2)^2\big).
$$

Here $\operatorname{sf}(n)$ removes the largest square dividing $n$. Write $k_1,k_2,k_3,k_4$ for the four integers of a single reversal.

**Theorem 1.** On a set of lower relative density greater than **5.65%** among all primes $p$, there is a reversal with all four $k_i\ge p^2/77760$. For all sufficiently large primes in this set, the four square classes are independent. They generate a multiquadratic field of degree 16. For each of the four discriminants the only square removed is 1 or 4.

**Theorem 2.** Fix any function $L(p)\to\infty$, however slowly. At a set of primes of relative density one there is a reversal in which, simultaneously for every nonempty $I\subseteq\{1,2,3,4\}$,

$$
                 \operatorname{sf}\Big(\prod_{i\in I}k_i\Big)
                         \ge \frac{p^{2|I|}}{L(p)} .
\tag{1}
$$

One may require any fixed number of distinct reversible slip pairs with this property. In these constructions all four opening ratios have heights comparable to $\sqrt p$ on each fixed auxiliary conic, so their individual discriminants have size comparable to $p^2$. The theorem exhibits exact reversals simultaneously using four growing opening fields at the same prime. The set of primes allowed to be exceptional can still be infinite.

## A family with an exact density and room formulas

Choose coprime integers $0<X<Y$, put $p=3X^2+7XY+5Y^2$, and take

$$
\begin{aligned}
 (a,b,c)&=\big(X(4X+5Y),\ 3Y(X+Y),\ (X+2Y)(Y-X)\big),\\
 (u,v,w)&=\big((Y-X)(2X+3Y),\ (2X+Y)(X+2Y),\ 3X(X+Y)\big).
\end{aligned}
$$

Both totals are $p$, $ab=(u+v)w$, and $uv=(a+b)c$. Every room is positive. Equality of the two slips would give $c=w$ or $c+w=p$. The first requires the irrational positive root of $2(X/Y)^2+2X/Y-1=0$, and $c+w<p$. At $X=1,Y=2$ these are the histories $(14,18,5),(8,20,9)$ at 37.

Let $\omega=(1+\sqrt{-11})/2$. The map $(X,Y)\mapsto \alpha=Y+\omega(X+Y)$ is unimodular in the integer basis $1,\omega$, and $N(\alpha)=p$. The field has class number one: Minkowski's ideal bound is $2\sqrt{11}/\pi<3$ and 2 is inert. Its only units are $\pm1$. As $X/Y$ runs from zero to one, $\arg\alpha$ increases from $\arctan(\sqrt{11}/3)$ to $\arctan(\sqrt{11}/2)$, an arc of length $\arctan(\sqrt{11}/17)$. At a split prime the four elements $\pm\alpha,\pm\bar\alpha$ have at most one argument in this arc. Hecke's angular prime ideal theorem therefore gives the set of primes obtained by these formulas the exact relative density

$$
              \delta_0=\frac{\arctan(\sqrt{11}/17)}{\pi}
                         =0.06133047\ldots .
$$

The count is 40,751 of 664,579 primes through ten million, and 353,301 of 5,761,455 through one hundred million. [Exact census and polynomial checks](../verification/large_opening_fields.py) · [Harman, Kumchev and Lewis, prime ideals in imaginary quadratic sectors](https://doi.org/10.1090/S0002-9947-03-03104-0)

Putting $s=X/Y$, the four opening ratios are

$$
             s,\qquad \frac{3(s+1)}{4s+5},\qquad
             \frac{1-s}{2s+1},\qquad \frac{s+2}{2s+3}.
\tag{2}
$$

They are invertible fractional linear functions, of determinants $1,3,-3,-1$ up to sign. Evaluating the discriminant at their *unreduced* coordinate pairs gives four homogeneous quartics $G_i(X,Y)$. Each is separable and positive definite. Their pairwise resultants are nonzero, as can be checked by the Euclidean algorithm in the supplied script. Their values on a primitive pair therefore have pairwise gcds bounded by an absolute constant, using the homogeneous resultant identities for $X^m$ and $Y^m$. Reducing the ratios divides $G_i$ by a fourth power, which preserves its square class.

## A uniform bound for ratios in one square class

We use the following estimate both here and in the square-divisor sieve. For $1\le k\le T^A$ squarefree, the number of reduced positive ratios of height at most $T$ with $k(r,d)=k$ is $T^{o_A(1)}$, uniformly in $k$. More precisely it is at most $\exp(O_A(\log T/\log\log T))$ for large $T$.

Such ratios give points on $E_k:y^2=x(x^2-7kx+16k^2)$ with $x=4k(r/d)^2$. Over $\mathbb Q(\sqrt k)$ this is the fixed curve $E_1$, with first coordinate $u=x/k$. The canonical height is $\frac12 h(u)+O(1)$, with the absolute additive constant for that fixed curve. The points being counted thus have canonical height $O(\log T)$. For any nontorsion point of $E_k(\mathbb Q)$, write $u=a/b$ in lowest terms. Its second coordinate on $E_1$ is a rational multiple of $\sqrt k$. Therefore each prime dividing $k$ divides the nonzero integer $ab(a^2-7ab+16b^2)$. It follows that every nontorsion point has canonical height at least $\frac18\log k-O(1)$. For bounded $k$ the positive minimum on the free lattice deals with the finitely many small cases.

Two-isogeny descent using $(0,0)$ bounds the rank of $E_k(\mathbb Q)$ by $2\omega(k)+O(1)$. The possible square classes on the curve and its dual are supported on the sign and the prime divisors of $16k^2$ and $-15k^2$, respectively. The torsion order is uniformly bounded, also by Northcott on the fixed curve for degree at most two. Packing disjoint balls of half the minimum length in the Mordell–Weil lattice bounds the count by a constant times

$$
    \left(1+C\sqrt{\log T/\log(2k)}\right)^{2\omega(k)+O(1)}.
$$

For $\log(2k)\le\sqrt{\log T}$ the logarithm of this bound is $O(\sqrt{\log T}\log\log T)$. For larger $k$ use $\omega(k)\ll\log(2k)/\log\log(3k)$, and $t\log(1+C\sqrt{\log T/t})=O_A(\log T)$ for $t\le(A+1)\log T$. This proves the uniform estimate. [Ratio-to-curve map](fixed-quadratic-fields.md#ratios-belonging-to-one-field) · [Silverman, descent via two-isogeny, Chapter X.4](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

## Square factors along a prime-representing conic

Here $Q(X,Y)$ can be any **fixed** primitive positive definite binary quadratic form of negative fundamental discriminant, restricted to a fixed open angular interval. Let $p=Q(X,Y)$ be prime with $T^2<p\le2T^2$. All $(X,Y)$ are primitive and have height comparable to $T$. Let $G$ be the discriminant quartic of a fixed invertible fractional linear function of $X/Y$, evaluated at its integral linear forms. The following two estimates use all such prime representations as a subset of the plane lattice.

1. For any sufficiently large $V$, the upper limiting number, divided by $T^2/\log T$, of pairs with $\ell^2\mid G(X,Y)$ for some prime $\ell>V$ is $O_Q(1/V)$, with a constant also depending on $G$.
2. The square root of the largest square dividing $G(X,Y)$ is bounded in probability in the same normalization. In particular if $L_1(p)\to\infty$, all but $o(T^2/\log T)$ pairs have $\operatorname{sf}(G)\ge p^2/L_1(p)$.

For the first estimate discard the fixed primes dividing the quartic discriminant. For each remaining $\ell$, the primitive projective zeros of $G\bmod\ell^2$ lie on at most four lines modulo $\ell^2$ by Hensel lifting. On each line a triangle between the origin and two successive primitive directions has area at least $\ell^2/2$. There are $O(1+T^2/\ell^2)$ such pairs per line. The contribution from $(\log T)^3<\ell\le T^{3/2}$ is $o(T^2/\log T)$. If $\ell>T^{3/2}$, then $\operatorname{sf}(G)\ll T$. The ratio determines the reduced $X/Y$ uniquely and has height $O(T)$. The preceding elliptic bound summed over $k\ll T$ counts only $T^{1+o(1)}$ pairs.

For $V<\ell\le(\log T)^3$ impose the prime condition by Selberg's upper-bound sieve on each line $X=cY+\ell^2 Z$ (interchange $X,Y$ in the other chart). The box in $(Z,Y)$ is a parallelogram of area $O(T^2/\ell^2)$ and perimeter $O(T(\log T)^C)$. At every odd prime $q$ splitting in the fixed field of $Q$ and coprime to $\ell\,\operatorname{disc}(Q)$, $q\mid Q$ has density $(2q-1)/q^2$. Counting residue classes on the parallelogram and using weights up to $T^{1/10}$, as in the linked calculation, gives $O_Q(T^2/(\ell^2\log T)+T^{4/3}(\log T)^C)$ per line. Removing one extra prime from the sifting product loses a bounded factor uniformly. Summing proves estimate 1. [Selberg weights and lattice errors](fixed-quadratic-fields.md#controlling-all-the-ratios-in-a-field-at-once)

For each fixed prime $\ell$, even one of bad reduction, the proportion of projective residue classes at level $\ell^n$ on which $G$ vanishes tends to zero with $n$. In either primitive chart this follows because a nonzero polynomial has only finitely many roots in $\mathbb Q_\ell$ and hence its zero set has Haar measure zero. The same sieve applied to each line at that fixed level bounds its upper prime density by $O_{Q,\ell}(1/\ell^n)$, with the leading constant independent of $n$: only $\ell$ is removed from the fixed sifting primes, and the perimeter errors vanish on taking $T\to\infty$ first. Thus the valuations at any fixed finite set of primes are bounded in probability. Together with estimate 1 this proves estimate 2, since $G\asymp T^4$ on the sector.

## An explicit lower density for Theorem 1

For any primitive opening ratio, 3 does not divide its discriminant and 25 does not divide it (test the 25 residues in either primitive chart). At 2, two odd coordinates give an odd discriminant. For mixed parity its 2-adic valuation is 2 or 3 by division by four and reduction modulo eight. Hence the only square that must be removed at these three primes is possibly 4.

For $\ell>5$ the four projective roots of the basic quartic exist only for $\ell\equiv1,17,49,53\bmod60$, since its roots are $(\pm\sqrt{15}\pm\sqrt{-1})/4$. All are simple. The four changes (2) are invertible at these primes. For any fixed such $\ell$, prime elements $\alpha=Y+\omega(X+Y)$ in the specified angular arc are equidistributed in the invertible residue classes modulo $\ell^2$, up to the units. The conditions here are projective, hence unit-invariant. Among projective lines modulo $\ell$ the norm excludes $1+\chi_{-11}(\ell)$ lines. Each of the other $\ell-\chi_{-11}(\ell)$ lines has $\ell$ lifts modulo $\ell^2$ of equal weight. At most 16 lifted lines let $\ell^2$ divide any $G_i$. Thus the excluded fraction at $\ell$ is at most $16/(\ell(\ell-1))$. The ramified prime 11 has no quartic roots. Estimate 1 permits passing from all finite sets of primes to the infinite union.

Summing the upper bounds over the four classes through 10,000 and adding $16/10000$ for the tail gives less than $0.078457$. Hence the lower relative density among all primes is at least $\delta_0(1-0.078457)>0.0565$. Each reduced denominator in (2) is at least $Y/3\ge\sqrt p/(3\sqrt{15})$. The elementary inequality $\Delta(r,d)\ge15d^4/16$ now gives $\operatorname{sf}(\Delta)\ge p^2/77760$. The bounded pairwise gcds imply that for sufficiently large $p$ each $k_i$ has a prime divisor in none of the other three. This proves Theorem 1. In a separate exact factorization of all four reduced discriminants through ten million, 37,981 of the 40,751 primes in the family had only the forced square factors, or 5.71505% of all primes in the range. [Exact finite bound and census option](../verification/large_opening_fields.py)

### Exact density of the four simultaneous squarefree conditions

There is an Euler product for the subset counted in the preceding paragraph. Write $S$ for the primes in classes $1,17,49,53\bmod60$ and $\chi(\ell)=(-11/\ell)$. Its density among all rational primes is

$$
 \frac{\arctan(\sqrt{11}/17)}{\pi}
 \prod_{\ell\in S}\left(1-\frac{b_\ell}{\ell(\ell-\chi(\ell))}\right),
 \qquad b_{53}=12,\quad b_\ell=16\quad(\ell\ne53).
$$

For finitely many primes, the Chinese remainder theorem and prime ideal equidistribution in sectors and invertible ray classes give the product of the local probabilities. Estimate 1 above controls the omitted square factors in the limit. Outside primes dividing one of the pairwise homogeneous resultants of $Q,G_1,\ldots,G_4$, each of the four quartics has four simple and distinct projective roots, none on the norm zero locus. The resultant primes in $S$ are $17,53,61,197,661$. For each of these lift every root modulo $\ell$ by Hensel, discard lines where $Q=0\bmod\ell$, and count the union in $\mathbb P^1(\mathbb Z/\ell^2)$. The five counts are $16,12,16,16,16$. This includes the chart at infinity. All four quartic transformations are invertible at every $\ell\in S$, so these computations also apply to the reduced marks.

Through ten million, the partial product and the elementary upper tail $16\sum_{n>10^7}1/(n(n-1))$ place the exact density between **5.71749% and 5.71750%**. Thus the observed 5.71505% through ten million can be compared with a limiting density calculated from the room formulas alone. The script uses integer rounding bounds at every factor and alternating series for the angle. [Reproduce with the density option](../verification/large_opening_fields.py)

## Why the large fields occur at almost every prime

The [proof using the other rational conic pencil](imaginary-conic-families.md) shows that for every $\epsilon>0$ and integer $m$, there is a **finite** list of positive definite conics such that a set of primes of lower relative density $>1-\epsilon$ occurs on at least $m$ of them, with positive rooms and distinct slips. The four mark functions on each conic are invertible fractional linear functions and the pairwise resultants of their discriminant quartics are nonzero.

Fix that list first. Within it the square-factor estimates show that deleting primes for which some represented point has a mark with $\operatorname{sf}(\Delta)<p^2/L(p)^{1/8}$ costs relative density zero. On each remaining conic all pairwise gcds are bounded by its resultants. For a product of $j$ squarefree numbers its squarefree part is at least their product divided by the square of the product of all their pairwise gcds. For the finite list the denominator is bounded, so (1) holds for sufficiently large $p$. Each unordered slip pair yields at most four pairs of histories (two possibilities in each order), and at most a bounded number of marked conic parameters across their choices of openings. Thus choosing $m$ large gives any prescribed number of distinct slip pairs. Letting $\epsilon$ tend to zero proves Theorem 2.
