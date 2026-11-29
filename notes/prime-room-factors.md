# How few prime factors can the six rooms have?

Research draft, November 29, 2026. Here $\Omega(m)$ counts prime factors with multiplicity. The recent input is Niven Achenjang and Katharine Woo's simultaneous prime-values theorem for independent linear forms and an imaginary quadratic norm. The deductions for handshake histories await independent review. [Theorem A](https://arxiv.org/html/2611.16062v1#S1) · [Authors' use of a prescribed real sector in Lemma 9.5](https://arxiv.org/html/2611.16062v1#S9)

**Result.** Infinitely many prime populations have a reversal in which the six room sizes have, in order, exactly $4,5,4,2,4,5$ prime factors. The largest count, five, and the total, 24, are each best possible in the interior of this particular conic family as its parameters grow. There are $\gg P/(\log P)^9$ such primes through $P$. One can simultaneously require four independent opening fields whose squarefree parts each exceed an absolute constant times $p^2$.

At $p=297487$ the two histories are $(102746,148185,46556)$ and $(74057,157748,65682)$. For example $74057=103\cdot719$. This example illustrates the factor counts. The field-size conclusion below is a separate sieve argument. [Exact checks](../verification/prime_room_factors.py)

## Eight primes in one reversal

In the conic through the example at 37 let $0<X<Y$ and use eight linear forms

$$
 (A,B,C,D,E,F,G,H)=(X,Y,X+Y,Y-X,X+2Y,2X+3Y,2X+Y,4X+5Y).
$$

The rooms are $(AH,3BC,ED)$ and $(DF,GE,3AC)$. The shared population is $Q=3X^2+7XY+5Y^2$. The reversal identities follow by multiplication and the slips differ throughout this interval. Putting $U=Y,\ V=X+Y$ gives $Q=N(U+\omega V)$ with $\omega=(1+\sqrt{-11})/2$. This change of integer coordinates has determinant of absolute value one. [Room identities and opening ratios](large-opening-fields.md)

At $(X_0,Y_0)=(82,185)$, dividing the eight forms by

$$
                       (2,5,3,1,4,1,1,7)
$$

gives the eight different primes $41,37,89,103,113,719,349,179$. Take $(X,Y)\equiv(X_0,Y_0)\bmod 88200$, with $88200=2^3 3^2 5^2 7^2$. In $U,V$ coordinates the two inputs to the norm are independent affine progressions of this modulus. The eight divided linear forms have integral coefficients after substitution and retain distinct directions. At $2,3,5,7$ all divided forms and the norm are units. At any other prime $\ell$, eight lines and at most two projective roots of the norm occupy at most ten of the $\ell+1$ directions. The singular series is positive. Outside the finitely many primes where roots collide, the normalized local factor is $1-\chi_{-11}(\ell)/\ell+O(1/\ell^2)$, and the Euler product of the fixed nonprincipal character converges at one.

Apply Theorem A on a fixed closed subsector of $3/10<X/Y<9/20$ with nonempty interior. On a dyadic annulus $Q\asymp P$, the eight forms have size comparable to $\sqrt P$. Prime powers of exponent at least two among their values cost $O(P^{3/4}\log^{O(1)}P)$ in the weighted sum, by counting the values and the points on each corresponding affine line. Removing the logarithmic weights gives $\gg P/(\log P)^9$ points. A prime norm in this field of class number one has at most four generators. The claimed room counts follow from the eight constants above.

## Why five and 24 are sharp here

If each room has at most $K$ prime factors and each of the eight linear forms exceeds $7^K$, every form has a prime factor greater than seven. The same argument applies if the sum of the six counts is at most $K$. Every closed subsector inside $0<X/Y<1$ satisfies this size condition eventually. A prime norm forces $X,Y$ coprime.

For each of $2,3,5,7$ enumerate primitive projective directions modulo $\ell^a$ with unit norm, taking $a=6,4,3,3$, respectively. For each direction take the eight valuations truncated at $a$. Discard a vector whenever another is smaller in every coordinate or equal in some and smaller in the rest. The four remaining lists have sizes $8,2,4,8$. This step supplies lower bounds even if an actual valuation exceeds its truncation. Combine the $512$ choices. If the eight combined valuations are $v_i$, the room counts are bounded below by $2+v_i+v_j$, with an extra one for each of the two explicit factors 3. The smallest achievable lower bound for the maximum is five and the smallest for the total is 24. The preceding prime pattern attains both. This is an exact finite check on the displayed forms. [Enumeration and explicit witness](../verification/prime_room_factors.py)

## Keeping the opening fields large on the same prime pattern

Let $T=\sqrt P$, and let $G_i$ be the four opening discriminant quartics in $X,Y$. For primitive pairs their pairwise gcds are bounded by resultants. For reduced openings the only square factor at $2,3,5$ is possibly 4, and a prime $\ell>5$ can divide an opening discriminant only if $\ell\equiv1,17,49,53\bmod60$. At these primes each individual quartic has simple projective roots. [Quartics, uniform twist count and square-divisor estimates](large-opening-fields.md)

For any fixed cutoff $V_0$, exclude $\ell^2\mid G_i$ for all four $i$ and $5<\ell\le V_0$. Split into the finitely many allowed residue classes and apply the same convex-region theorem. Within each projective direction allowed by the eight linear and one norm prime conditions, all $\ell$ projective lifts have equal local weight. At most four lifts are excluded there. At a prime that can divide a quartic, $\ell\ge17$, so there are surviving lifts. Across all directions at most 16 lifts are forbidden and there are at least $\ell(\ell+1-10)$ eligible ones. The product of the retained fractions is bounded below by a positive constant independent of $V_0$. This uses a fixed cutoff before taking $P$ to infinity.

Here are the tail estimates at the thinner scale $T^2/(\log T)^9$. For $(\log T)^{12}<\ell\le T^{3/2}$, the at most four root lines of each quartic modulo $\ell^2$ have $O(1+T^2/\ell^2)$ primitive points apiece by the determinant bound. The sum is $o(T^2/(\log T)^9)$. For $\ell>T^{3/2}$ the squarefree part is $O(T)$. The uniform bound $T^{o(1)}$ for the number of ratios in any one such square class gives $T^{1+o(1)}$ points. Each marked ratio determines $X/Y$.

For $V_0<\ell\le(\log T)^{12}$, sieve the norm and all eight linear forms on each root line. The fixed progression of modulus 88200 can either be imposed or dropped when taking an upper bound, since the undivided and divided linear forms differ only at $2,3,5,7$. In lattice coordinates the region is a parallelogram of area $O(T^2/\ell^2)$ and perimeter $O(T(\log T)^C)$. Away from a fixed set of bad primes and $\ell$, the excluded residue fraction at $t$ is $(9+\chi_{-11}(t))/t+O(1/t^2)$. The Selberg upper sieve therefore gives

$$
          O\!\left(\frac{T^2}{\ell^2(\log T)^9}
                    +T^{4/3}(\log T)^C\right)
$$

per line, uniformly in this range. In detail, for a squarefree modulus $d$ the boundary error is $O(10^{\omega(d)}(T(\log T)^C+d))$. Use sieve weights through $T^{1/10}$ and sum the errors for the least common multiples of two weights. This costs $T^{6/5+o(1)}(\log T)^C$. The sieve denominator is $\gg(\log T)^9$ by the Mertens products in the two fixed splitting classes. One elementary lower bound expands the positive product over primes below $T^{1/1000}$. Under its product weights the mean of $\log d$ is at most $(10/1000+o(1))\log T$, so a positive fraction of its weight lies at $d\le T^{1/10}$. Omitting the extra prime $\ell$ loses a bounded factor. [Selberg weight calculation for the same lattice regions](fixed-quadratic-fields.md#controlling-all-the-ratios-in-a-field-at-once)

The combined upper tail thus costs $O(T^2/(V_0(\log T)^9))+o(T^2/(\log T)^9)$. Take $V_0$ sufficiently large. A positive fraction at this scale retains only the forced squares at 2. The reduced marks all have denominators comparable to $T$, so each squarefree part is $\gg p^2$. Their bounded pairwise gcds give independence for large $p$.
