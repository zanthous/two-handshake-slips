# One prime exponent for several bases

**Theorem.** Given any finite set of bases $b\ge2$ and any positive integer $M$, a positive lower proportion of primes $q$ satisfy $q\equiv1\bmod M$ and admit positive primitive reversals at **every** $b^q$ in the set. As a consequence one can choose increasing prime exponents $q_j$ for which all the bases $2,\ldots,j$ work at once. The density and the sequence can depend on the chosen bases. These statements concern primitive room sizes and are research drafts.

The one-sided interval in the [individual-base argument](prime-exponent-histories.md) cannot simply be imposed on several rotations at once. The rotations might satisfy rational relations. Two reciprocal opening ratios give opposite sides of the same starting direction. At base two the [odd-degree polynomial curves](odd-degree-histories.md) supply a separate, density-one result.

## Both signs of a small rotation at any base $b\ge3$

For $d=b-1$ use first $r/d=1/d$, then use its reciprocal $d/1$. In the first construction $A=d^2-1,\ B=d,\ T=\bigl(\begin{smallmatrix}-B&A\\A&0\end{smallmatrix}\bigr)$. For the reciprocal the matrix is $T'=JTJ$, with $J=\operatorname{diag}(1,-1)$. Thus the quadratic order, the class of the chosen ideal over $b$, the totally positive generator $\pi$ and the period of its rotation can all be taken identical, acting by conjugate matrices. At each prime dividing $b$ both choices use the ideal where the matrix acts by zero on the second coordinate.

For any coprime positive $r,D$ with $r+D=b$, the empty-room histories $(r,D,0),(D,0,r)$ have slopes $s=r/D,\ t=D/b$. Use the integral parameter $(D,b)$. Its raw total is $gb$ with $g=r(D^2-Dr-r^2)$. For the two choices here $g$ is coprime to $b$. The determinant-line argument in the individual-base proof gives integral rooms at $b^{1+hj}$, and the first raw room modulo any prime dividing $b$ is $-rD x^2$, a unit. The same proof therefore gives primitive rooms for both choices.

In each case decreasing $t$ slightly from $D/b$ makes the two empty rooms positive. The relevant raw numerators are $(D-r)x(Dy-bx)$ and $(D-r)y(Dy-bx)$, up to positive fixed factors. Their common sign then agrees with that of $g$ for $r=1,D=d$ and for $r=d,D=1$. The four other rooms were already positive, and the two original slip counts were distinct. In the coordinate system of the first matrix, the second starting direction has slope $-1/b$ after applying $J$, and decreasing its original $t$ now means **increasing** the common slope. The first starting slope is $d/b$ and requires a decrease. Both lie in $F>0$ for the first matrix since conjugation by $J$ reverses the sign of the reciprocal population form.

The angular coordinate is strictly monotone with the same derivative sign throughout this component. On the two indicated neighborhoods this also follows directly from its derivative, a fixed signed multiple of $1/F(t,1)$. Thus every sufficiently small nonzero rotation modulo the unit period gives a positive primitive reversal using one of the two openings. The amount of rotation is $j\theta_b\bmod1$ at exponent $1+h_bj$, where $\theta_b$ is irrational.

For a finite list of bases at least three, let $L$ be a common multiple of $M$ and their $h_b$. Let $v$ have components $(L/h_b)\theta_b$ in a product of circles. The closure of the integral multiples of $v$ is a compact subgroup with finitely many connected components. Choose $t$ killing this finite component group. For primes $q\equiv1\bmod Lt$, $((q-1)/L)v$ equidistributes in the identity component. To verify this with the character criterion, a character nontrivial on the component has irrational value on $v$ in additive coordinates. Vinogradov's theorem, with the fixed progression indicator expanded in additive characters, makes its average zero. All characters trivial on the component take value one on these multiples. A neighborhood of zero consequently receives positive relative density. No coordinate is exactly zero when $q>1$, by the individual irrationality. Taking the neighborhood small enough proves simultaneous success for these bases. [Prime-exponent rotation](prime-exponent-histories.md#rotation-at-prime-exponents)

## Primitive denominators at 2, 3 and 5

Let $e=4j+1$ or $4j-1$ be one of the odd degrees from the polynomial construction. The common denominators of its coefficients divide $15^j$. Among its degree-$e$ coefficients the smallest 2-adic valuation is $2(e-1)$. Indeed the first coefficient has absolute value $16^{2j}/15^j$ in the forward case or $16^{2j-1}/15^j$ in the adjugate case. At degree $e$ all nonzero leading coefficients have this same absolute value, by substituting the leading terms of $U,V$ into the six room expressions; their two leading coefficients agree up to sign. At 3 and 5 the smallest valuation is $-j$, and at all other primes it is zero.

Take a reduced parameter $m/B$ in a fixed interval of positivity. For each $l\mid B$ let $k_l=v_l(B)$. If these exponents are sufficiently large for the fixed $e$, higher powers of $l$ from all lower-degree terms ensure that the primitive population has $l$-adic exponent

$$
 e k_l-\mu_l,\qquad
 \mu_2=2(e-1),\quad \mu_3=\mu_5=-j,\quad \mu_l=0\quad(l>5).
$$

At the primes 3 and 5 missing from $B$ one imposes the original integral residue classes. Inclusion-exclusion supplies a coprime $m$ in the real interval with these congruences for all large $B$ supported on the prescribed fixed primes. No other prime appears in the population. The primitive population is exactly the common denominator of the six normalized room proportions, since the rooms sum to one.

In particular for $B=2^k$ the population is $2^{e(k-2)+2}$. For each fixed odd prime $e$, every sufficiently large exponent $q\equiv2\bmod e$ therefore works at base two. Among prime $q$, excluding this residue at every prime $3\le e\le Y$ leaves asymptotic fraction $\prod_{3\le e\le Y}(1-1/(e-1))$, with the product over primes. This tends to zero. Hence **almost every prime exponent works at base two**. Intersecting this density-one set with the positive-density simultaneous set above includes base two in the theorem.

The same argument gives density one among prime exponents at every fixed power of $2,3,5$ or $15$. For $b=3^a,5^a,15^a$, at each odd prime $e\nmid a$ take the nonzero class $aq\equiv j\bmod e$. For $b=2^a$ take $aq\equiv2\bmod e$. Further examples are the powers of $768=2^8\cdot3,\ 1280=2^8\cdot5,\ 3840=2^8\cdot15$. Using the primes $e=4j-1$, the conditions $8aq\equiv2,\ aq\equiv j\bmod e$ agree. Their reciprocal sum diverges by the prime number theorem in progressions. For any fixed base coprime to 30, the same reasoning gives density one among **all integer exponents** using the classes $q\equiv0\bmod e$.

At $2^{17}$, degree three and $m/B=11/128$ give rooms $(10659,81920,38493)$ and $(45213,78819,7040)$. At $3^{13}$ one can use $2/81$, at $5^{13}$ use $1/625$, and at $768^7$ use $13/9437184$. The integer verifier accepts each parameter with its explicit numerator. [Exact evaluations](../verification/polynomial_histories.py)
