# The first positive definite conic that splits at a prescribed prime

Research draft, November 29, 2026. The interval certificate has two independent implementations. The mathematical argument awaits independent review.

For a prime $p>5$, let $h(p)$ be the least positive-parameter height $\max(k,l)$ of a positive definite handshake conic whose discriminant is a nonzero square modulo $p$. Let $b(p)$ be the least odd prime $s$ such that

$$
    s=5\ \text{or}\ s\equiv\pm1\bmod5,\qquad
                         \left(\frac{-p}{s}\right)=-1 .
$$

**Theorem.** For all sufficiently large primes $p$,

$$
                   \sqrt{b(p)/11}\ \le h(p)\le 240\sqrt{b(p)}.
$$

In particular the verified Dirichlet GRH gives $h(p)=O(\log p)$ **at every prime**. The same upper height bound holds if we also insist that the population form be primitive. On this single conic the exact room equations at $p$ then have primitive integral solutions at every finite place and positive real solutions. One can realize a positive rational reversal at $p$ with a single prime denominator chosen from a set of positive prime density. The previously constructed primes can still have $h(p)\gg\sqrt{\log p\,\log\log p}$. At the 423-digit example the exact answers are $b(p)=409$ and $h(p)=33$. Three positive parameters at that height are $33/7,33/8,33/20$. An integer point of the correct norm in the positive real sector is still required for an integral reversal at $p$. [Earlier lower bound and prime certificate](definite-conic-obstruction.md) · [Least prime in a coset, Theorem 1.4](https://arxiv.org/pdf/1309.3595#page=3)

## What the discriminants generate

Write

$$
 F(k,l)=k^2-5kl-5l^2,\qquad G(k,l)=k^2-kl-l^2,\qquad D=FG.
$$

These are the discriminants $D$ of the population forms $Q_{k,l}$ in the second conic pencil. If $D<0$, then $F<0<G$. The interval $k/l\in((1+\sqrt5)/2,(5+3\sqrt5)/2)$ has $Q$ positive definite, and the room formulas are positive throughout $0<X/Y<1$; the two slips differ on an open subinterval. The other negative-discriminant interval maps to this interval by $(k,l)\mapsto(-k,k+l)$, which preserves both $F$ and $G$ and at most doubles the height. Coordinate sign and common divisors can be removed without changing the square class of $D$. [Population forms and room formulas](imaginary-conic-families.md)

Let $s^*=(-1)^{(s-1)/2}s$ for odd primes $s$. In the rational square-class group, denote by $\mathcal D(H)$ the span of the negative discriminants at positive rational parameters of height at most $H$. The following inclusions have absolute constants:

$$
 \left\langle s^*:s=5\text{ or }s\equiv\pm1\bmod5,\ 240\sqrt{s}\le H\right\rangle
 \ \subseteq\ \mathcal D(H)\
 \subseteq\
 \left\langle s^*:s=5\text{ or }s\equiv\pm1\bmod5,\ s\le11H^2\right\rangle .
\tag{1}
$$

For the second inclusion put $\phi=(1+\sqrt5)/2$. Both $F=N(k-(1+3\phi)l)$ and $G=N(k-\phi l)$ are norms from $\mathbb Q(\sqrt5)$. Primes inert in this field have even valuation. After reducing $(k,l)$, $D$ is odd and $1\bmod4$, since it is the discriminant of an integral quadratic form with odd middle coefficient. Its signed squarefree part is consequently the product of the $s^*$ at the odd valuations. Each norm factor has absolute value at most $11H^2$.

## Descent for the first inclusion

For $s\le1728$ the finite base check enumerates the negative discriminants with positive parameter height at most 120 and $k\ne l\bmod3$, and checks their span by binary elimination. All 131 required signed prime classes occur in the span.

For $s>1728$ splitting in the golden-ratio field, choose a totally positive generator $\alpha=u+v\phi$ of norm $s$. The field has class number one by Minkowski's bound $\sqrt5/2<2$, and its units include $-1$ and $\phi$ of norm $-1$. Multiply by a power of the totally positive unit $\phi^2$ so that $1\le\alpha_1/\sqrt{s}\le\phi^2$ in the first real embedding. Equivalently $u>0,\ 0\le v/u\le1$. Thus $u,v\le\sqrt{s}$.

Choose $\gamma=a+b\phi$ primitive with $|a|,|b|\le24$; conjugation of $\alpha$ is also allowed. Write $\gamma\alpha$, or $\gamma\bar\alpha$, as $A+B\phi$. Use either of two substitutions.

| Substitution | $(k,l)$ | Known norm |
|---|---|---|
| First | $(A,-B)$ | $G=N(\gamma)s$ |
| Second, when $3\mid B$ | $(A-B/3,-B/3)$ | $F=N(\gamma)s$ |

Call the other norm $J$. A finite interval calculation proves that some choice always satisfies $D<0$ and

$$
             d\mid J,\qquad 0<|J|\le d\,s,
\tag{2}
$$

where all prime factors of $d$ are in $\{3,5,11,19\}$. Also $0<|N(\gamma)|\le3\cdot24^2=1728$. In these substitutions $|A|\le72\sqrt{s}, |B|\le96\sqrt{s}$, giving height at most $120\sqrt{s}$ before passage to positive parameters.

The integer $J/d$ cannot equal $\pm s$. The pair $(k,l)$ is nonzero modulo $s$ since $\gamma$ is invertible there and $\alpha$ is primitive there. A common projective zero of $F,G\bmod s$ would have $4l(k+l)=0$ by subtraction, and neither $l=0$ nor $k=-l$ is a projective zero of $G$. Hence $s$ occurs exactly once in $D$ and all its other prime factors are less than $s$. Those with odd valuation are either 5 or split in $\mathbb Q(\sqrt5)$. Express the square class of $D$ as their signed product and $s^*$. Induction on $s$ now proves (1), because the height allowed for each smaller prime is at most $240\sqrt{s}$.

## Exact interval certificate

There are 2,884 choices of multiplier, conjugation and substitution when sign duplicates are removed by taking $b\ge0$. Enumerate the projective residues of $(u,v)$ at $3,5,11,19$ that have nonzero norm. A second substitution is admissible when $B=0\bmod3$. Then $A$ is a unit modulo 3, because 3 is inert, $\gamma$ is primitive, and $N(\alpha)=s\ne3$. In the first substitution require $A+B\ne0\bmod3$. In both cases $k-l$ is a unit modulo 3, and this remains true after reducing the pair or taking $(-k,k+l)$. For primitive $k,l$ the only possible common prime factor of the three coefficients of $Q$ is 3 with $k=l\bmod3$: a common factor must divide both $k^2-l^2$ and $l(2k+l)$, making it 3. All selected forms are therefore primitive. At each of $5,11,19$, include the prime in $d$ whenever the other norm vanishes there. For the second substitution one can test its integral numerator $9G$.

Put $t=v/u$. The required inequalities, after multiplying the second substitution by nine to clear denominators, are nonnegativity of two rational quadratic polynomials on an interval. They say that $-\operatorname{sign}(N\gamma)J/u^2$ lies between 0 and $d(1+t-t^2)$. Checking a closed lower endpoint of zero is sufficient because neither norm can vanish on a nonzero rational pair.

The Python check covers $[0,1]$ by 16,384 closed intervals. On each it verifies the three exact Bernstein coefficients of each quadratic. The product of the four local weights gives $d$. The independent C++ implementation covers 8,192 closed intervals, compares endpoint values and checks the exact value at any interior minimum by the sign of $4ac-b^2$. It separately computes the norm polynomials from their values at $0,1,-1$. The C++ run checked 32,768 residue branches modulo 3, 12,415 more at 5, 29,530 at 11 and 1,674 at 19. All passed with signed-overflow trapping. [Python certificate and base check](../verification/definite_pivot_cover.py) · [Independent C++ interval proof](../verification/verify_definite_pivots.cpp)

## Recovering the first split height

Quadratic reciprocity gives $(s^*/p)=(p/s)$. This character agrees with the real sign of $s^*$ precisely when $(-p/s)=1$. If there is a negative $D$ at height $H$ with $(D/p)=+1$, the two characters disagree on a generator of its signed factorization, proving $b(p)\le11H^2$. Conversely, if $b=b(p)$, the first inclusion of (1) writes $b^*$ as a product of negative discriminant classes of height at most $240\sqrt b$. Provided $11(240)^2b<p$, none ramify at $p$. If all of them had character value $-1$, the character would agree with the real sign on their product, contrary to the definition of $b$.

For $p>5$ the independent quadratic characters of $5$ and $-p$ define an index-four subgroup modulo $20p$. The coset with respective signs $+1,-1$ gives eligible auxiliary primes. Theorem 1.4 of Lamzouri, Li and Soundararajan gives $b(p)\ll(\log p)^2$ under Dirichlet GRH, which also ensures the displayed ramification condition for large $p$. Only Dirichlet $L$-functions enter. [Least prime in a prescribed coset](https://arxiv.org/pdf/1309.3595#page=3) · [Verified formal statements](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Statements.lean)

## A proof of the comparison using classical estimates alone

For every $\epsilon>0$ the classical Burgess bound gives

$$
       b(p)\ll_\epsilon p^{1/(2\sqrt e)+\epsilon},\qquad
       h(p)\ll_\epsilon p^{1/(4\sqrt e)+\epsilon}.
$$

In particular even the constants in the two-sided comparison of $h$ with $\sqrt b$ do not require GRH for their proof. Let $\chi$ be the primitive quadratic character of $-p$, and let $\chi_5$ be the character of 5. The number $A(T)$ of ideals of odd norm at most $T$ in $\mathbb Q(\sqrt5)$ is $cT+O(\sqrt T)$ for a positive constant $c$. This follows by the Dirichlet hyperbola method applied to $1*\chi_5$ on odd numbers, using bounded partial sums of the fixed periodic function $\chi_5$ restricted to odd integers.

Fix a small $\delta>0$, and put $X=p^{1/2+\delta}<p$. The sum of $\chi(N\mathfrak a)$ over these ideals through $X$ is $o(X)$: the convolution is now that of $\chi$ and $\chi\chi_5$ on odd integers. In both halves of the hyperbola sum the long interval has length at least $\sqrt X$. The two nonprincipal characters have cube-free conductors dividing $20p$, so Burgess gives a fixed power saving there and in the subtracted central square. Removing even terms preserves the saving. [Burgess's original bound](https://doi.org/10.1112/plms/s3-13.1.524)

Take $1<v<\sqrt e$ and $Y=X^{1/v}$. If $b(p)>Y$, an ideal making a negative contribution must contain a degree-one prime ideal of norm $s>Y$, since a degree-two norm is a square. The number of such ideals is at most $\sum_{\mathfrak s}A(X/N\mathfrak s)$ over degree-one primes with $Y<N\mathfrak s\le X$. The main term is $cX(\log v+o(1))$ by Mertens' theorem in the two splitting classes modulo 5, counting both prime ideals. The total error is $O(\sqrt X\sum_{s\le X,\ s\ {\rm prime}}1/\sqrt s)=O(X/\log X)$. Thus the character sum is at least $cX(1-2\log v+o(1))$, contradicting cancellation. Sending $v$ up to $\sqrt e$ and $\delta$ down to zero proves the estimate and the ramification condition.

## A small multiple on a positive definite conic

Every local success of positive height $H$ at $p\gg H^2$ gives a positive exact reversal of a multiple $mp$ on that same conic, where $1\le m\ll H^4$. Under Dirichlet GRH this yields $m\ll(\log p)^4$ using a positive definite conic of height $O(\log p)$. The six fixed indefinite openings give a smaller general multiplier bound in the separate theorem on multiples. [Prime multipliers](prime-multiplier-histories.md)

Indeed a modular root supplies a determinant-$p$ lattice on which $p\mid Q_{k,l}(X,Y)$. Every nonzero vector has length $\gg\sqrt p/H$, since the positive integer $Q$ is at least $p$ there and $Q\ll H^2(X^2+Y^2)$. A Gauss-reduced basis has both lengths $O(H\sqrt p)$ by its determinant and angle bound. Its covering radius has the same bound. Within a fixed annular sector $1/4<X/Y<1/2$ of radius $C H\sqrt p$ one can fit several disjoint disks of that covering radius with disjoint intervals of slopes, by choosing an absolute $C$. Find one lattice point in each. The room factors are positive for every eligible positive $\kappa$; the nonzero polynomial expressing equal slips has degree at most four in $X/Y$ and cannot vanish in all five distinct directions. At any other resulting point $Q/p\ll H^4$.

## All finite places and a single prime denominator

Use a primitive conic furnished by the stronger descent, with $H\le240\sqrt{b(p)}$. At each prime $v\ne p$, the primitive population form $Q$ takes a unit value on a primitive pair: test $(1,0),(0,1),(1,1)$ modulo $v$. Multiplying the rooms at that pair by $p/Q$ gives total $p$ in $\mathbb Z_v$ and at least one unit room. At $p$, lift either simple projective root so that $v_p(Q)=1$. The first two room forms have nonzero resultant modulo $p$ since all of its prime factors are at most $11H^2<p$. Thus at least one room is a unit and the same normalization works. The conditions are open, so finitely many equal-slip or zero-room directions can be avoided. The real sector and any finite list of these local conditions can be met by the same rational parameter by weak approximation on the projective line.

There is a positive quantitative supply with a single prime denominator. Choose a basis $S$ of one root lattice at $p$. The integral form $\widetilde Q(z)=Q(Sz)/p$ has the same negative discriminant as $Q$. It is primitive at every $v\ne p$ because $\det S=\pm p$; at $p$ use the lift with $v_p(Q)=1$. The angular prime ideal theorem for a fixed class of an imaginary quadratic order gives represented primes $q$ in the desired arc with lower prime density $\gg \mathrm{length}(\mathrm{arc})/h(D)$, where $h(D)$ is the class number of the order of discriminant $D$. This follows equally by imposing the order's finite ray conditions in the maximal order and summing the classes projecting to the given ring class; each class has uniform angle. Prime ideals of degree two have density zero. Unit multiplicity and the two orientations cost at most an absolute factor. Here $p$ and its conic are fixed before taking the prime density. [Class groups and angular distribution of forms](https://pure.royalholloway.ac.uk/files/6351197/S0002_9947_03_03104_0.pdf) · [Angular prime element theorem with ray conditions](https://arxiv.org/pdf/2209.11816#page=10)

In the coordinates $2A X+(B+i\sqrt{|D|})Y$ of $Q=AX^2+BXY+CY^2$, the absolute angular derivative in $s=X/Y$ is $\sqrt{|D|}/(2Q(s,1))$. On $1/4<s<1/2$ the denominator is $O(H^2)$. Pulling back by $S$ preserves this angular length in the corresponding norm realization of $\widetilde Q$. Removing equal-slip directions costs zero angular measure. The quadratic-order class number formula gives $h(D)\ll\sqrt{|D|}\log(2|D|)$, with the imprimitive quadratic character when necessary. Consequently a proportion at least

$$
                  \frac{c}{H^2\log(2H)}
       \ \gg\ \frac{1}{b(p)\log(2b(p))}
$$

of all prime multipliers $q$, in lower relative density, give positive primitive integer reversals at $pq$ on this one conic. Indeed $pq$ is squarefree after discarding $q=p$, so $X,Y$ are coprime; both $p$ and every sufficiently large $q$ avoid the resultant of the first two rooms. Dividing by $q$ gives a positive rational reversal at $p$ with least common denominator exactly $q$. Dirichlet GRH gives a density lower bound $c'/((\log p)^2\log\log p)$. Achieving denominator one is the remaining integral requirement.

## The first three modular successes at the 423-digit prime

For $33/7,33/8,33/20$ the two determinant-$p$ lines give respective minimum values of $Q/p$ equal to $(124,221),(130,229),(110,170)$. Allowing common divisors of the raw rooms still gives **no** history of size $p$ on any of these three conics.

To check every possible content $g$, its prime powers divide the homogeneous resultant of the first two room polynomials, whose absolute value is $k^2l^2(k+l)^2|k^2-kl-l^2|$. On primitive pairs, further restrict the possible valuations by lifting common projective zeros of all six rooms. The three lists of candidate divisors have 32, 16 and 24 elements. Gauss-reduce each modular root lattice in its positive definite form, divide the form by $p$, and test representation of every candidate $g$. For a reduced form $Ai^2+Bij+Cj^2$, completion of the square bounds $|j|^2\le4Ag/(4AC-B^2)$ and determines at most two values of $i$ for each $j$. None of the three conics even yields a primitive parameter pair of the required norm. At this prime the fixed indefinite opening $1/4$ supplies a verified reversal. [Complete contents and lattice check](../verification/definite_prime_probe.py) · [Independent certificate at $1/4$](definite-conic-obstruction.md#numerical-certificate)

The third case is more specific. The form $689X^2+2149XY+1720Y^2$ represents $p$ primitively over **every** $\mathbb Z_\ell$ and has positive real room directions of norm $p$, yet it does not represent $p$ over $\mathbb Z$. Its discriminant is $-122119=-29\cdot4211$. At each of the two ramified odd primes, $689$ is a unit and $p/689$ is a quadratic-residue unit, so set $Y=0$ locally. Away from $2,29,4211,p$, an unramified binary norm represents every unit. At 2 one can set $X=1$ and solve for $Y$ by Hensel's lemma starting with $Y=0\bmod2$, since the derivative is odd. At $p$ the form is split and unimodular. At the real place scale any positive direction to the desired norm. The exact reduced minima 110 and 170 prove global nonrepresentation. An exhaustive check through positive height 180 found **1,649** conics split at $p$, and none gave a positive prime-population reversal.

Increasing the height limit to **500** gives **15,271** split conics. On **8,610** of them there is a candidate content $g$ at which $Q(X,Y)=gp$ has a primitive solution at every prime. None of the 15,271 gives an exact positive reversal. Here a candidate content divides the resultant and passes the room divisibility tests. The local norm test concerns the same $g$ at every prime. The final integer check requires the actual room gcd to equal $g$.

An independent run **bypassing the local norm filter** tested every candidate content on all 1,649 split conics through height 180. Exactly 972 conics allow some primitive target norm everywhere locally, including 342 for the unscaled target $p$. Only 57 have a primitive integral representation of a candidate norm $gp$. Only 20 have a representation with actual room gcd $g$. None gives six positive rooms with unequal slips. In particular both the change from local to global representation and the positivity and content requirements discard candidates at this single prime. To reproduce it, pass the options `--min-height 1 --height 180 --all-contents` to the conic verifier.

The verified history at opening $1/4$ also gives an explicit successful **positive definite** parameter for this same prime. For each way to mark one opening room per history take $s=a/(p-w),t=u/(p-c)$, permuting the two opening rooms in each history. One choice gives $\kappa=(1-s-t)/(st)=2.9102318367\ldots$, inside the definite interval. Its reduced height has 211 decimal digits and 701 bits. Substitution in the room forms and division by their gcd recover exactly the original six rooms. The least successful positive definite height at this prime is therefore at least 501 and at most this explicit height. The SHA-256 of the upper height in decimal is `227c993d81c6d5e0eb78542421cb1bfd6e6cd76f81e22b71830756938697c20a`. The verifier's `--known-reversal` option prints the full fraction and checks the six integers.

There are also arbitrarily large gaps in the other direction of comparison. For each fixed $H\ge2$, a positive lower proportion of primes have $h(p)=2$ and have no exact reversal on any positive definite conic through height $H$, even though all those conics split there. This follows from the earlier finite-curve proof: its near-identity primes split completely in all the fixed quadratic fields, and all finite-curve histories at population $p$ miss the positive sector. Intersect with the density-one set of primes having a reversal elsewhere. For the height-two conic, class number one supplies an integral norm representation at these primes as well. [Simultaneous near-identity construction](first-two-multiples.md)

## The exact fraction captured by the first conic

The conic $\kappa=2$ supplies a positive exact reversal at a set of primes of density

$$
                  \frac{1}{\pi}\arctan\!\frac{\sqrt{11}}{17}
                          = 0.0613304689\ldots .
$$

Half of all primes split in its quadratic field. Every split prime has an integral norm representation, and the positive room interval accepts about **12.266%** of those primes. An independent enumeration through ten million gives 40,751 successful primes among 332,119 split primes and 664,579 primes in total. [Room census and verification](../verification/height_two_density.py)

The population form is $Q=3X^2+7XY+5Y^2$, and for primitive coordinates the only possible contents are 1 and 3. Indeed the first two rooms have resultant 36. Modulo 2 their common zeros cannot also annihilate all the other rooms. At 3, all six vanish exactly when $X=Y\bmod3$. There the second room $3Y(X+Y)$ has valuation one. Simultaneous negation allows $Y>0$. Positivity of the second and sixth rooms forces $X>0$, and the third then forces $X<Y$. Conversely all six are positive in this interval. Equal slips would require $2X^2+2XY-Y^2=0$ or $X^2+5XY+3Y^2=0$, and neither has a rational root there.

The transformation $T(X,Y)=(Y-X,2X+Y)$ preserves $0<X<Y$, satisfies $T^2=3I$, and multiplies $Q$ by 3. At content 3 its two coordinates are divisible by 3, so $T(X,Y)/3$ has norm $p$ if $Q(X,Y)=3p$. Conversely a primitive vector of prime norm $p>3$ has content one, and $T$ gives a primitive vector of content three and norm $3p$. Thus the two contents give precisely the same prime populations.

Put $\omega=(1+\sqrt{-11})/2$. The map $z=Y+(X+Y)\omega$ identifies $Q$ with the norm on the full ring of integers, since $1,\omega$ are an integral basis and the coordinate change is unimodular. Its class number is one by the reduced positive forms of discriminant $-11$, and its units are $\pm1$. In angles modulo $\pi$, the permitted arc lies strictly in the first quadrant and has endpoints $\arg(1+\omega),\arg(1+2\omega)$. The cross and dot products of these vectors are $\sqrt{11}/2$ and $17/2$, giving the stated angular width. The conjugate arc is disjoint. The prime ideal theorem in sectors now gives conditional proportion twice this width divided by $\pi$ among split primes. Multiplying by the splitting density $1/2$ proves the formula. [Prime ideals in sectors](https://arxiv.org/pdf/2209.11816#page=10)

## How often the positive interval is missed at powers

Fix $b>1$ with $k$ distinct prime factors, all split in $\mathbb Q(\sqrt{-11})$. Let $E(b)$ be the density of positive integer exponents $a$ for which this first conic has **no primitive positive reversal** of population $b^a$. The same density holds among prime exponents. With absolute constants $c,C>0$,

$$
                  \frac{c^k}{k!}\ \le E(b)\le\ \frac{C^k}{k!}.
$$

Thus $\log E(b)=-k\log k+O(k)$. For a single split prime other than 3 the success density is exactly $2\arctan(\sqrt{11}/17)/\pi$. For two distinct split primes neither of which is 3, the miss density is the square of the one-prime miss density. For example, the two choices of relative sign give independent uniform angles on the two-dimensional torus.

**From prime powers to angles.** Write $b=\prod p_j^{d_j}$, choose one generator $\pi_j$ of norm $p_j$, and put $\alpha_j=d_j\arg(\pi_j)/\pi$ modulo one. A primitive element of norm $b^a$ must put all the copies over each $p_j$ on one side of its conjugate pair. Conversely these products give all primitive parameter vectors of that norm. If 3 divides $b$, require the one orientation at 3 giving room content one. The transformation $T$ above identifies every content-three reversal with one of content one, also for composite populations. A reversal therefore exists precisely when an allowed signed sum of the coordinates $a\alpha_j$ meets the fixed arc $I$ above, with angles divided by $\pi$.

No nonzero integral combination of the $\alpha_j$ is rational. Such a combination would make a nonzero power of the corresponding product of $\pi_j/\bar\pi_j$ equal to one, impossible by ideal factorization at each $p_j$. Weyl's criterion gives joint equidistribution on the torus for integer exponents and, by Vinogradov's theorem on irrational multiples of primes, for prime exponents. The event has boundary of measure zero because it is determined by finitely many arcs. Its Haar measure is therefore the required density. [Vaughan on irrational multiples of primes](https://doi.org/10.1112/S0025579300009025)

An exact check for bases $23,\ 23\cdot37,\ 23\cdot37\cdot47,\ 23\cdot37\cdot47\cdot53$ gives respectively 738, 1,384, 2,419 and 3,860 successes in the first 6,000 exponents, and 98, 174, 338 and 509 among the 783 prime exponents. The verifier multiplies elements in the integral basis and tests the room interval using only integer inequalities. [Use the power-sample option](../verification/height_two_density.py)

**A gap forces the coordinates close to a rational grid.** Let $x_1,\ldots,x_s$ be the freely signed coordinates, so $s=k$ or $k-1$. The following bounds are uniform in any fixed translation from the remaining coordinate. Write $t=|I|>0$. An empty interval of this length gives interval discrepancy at least $t$ for the uniform measure on the signed sums. The Erdős–Turán inequality with sufficiently large $H=H(t)$ supplies $1\le h\le H$ with Fourier coefficient of magnitude at least $\eta(t)>0$. Its magnitude is $\prod_i|\cos(2\pi h x_i)|$. Consequently $\sum_i\|2h x_i\|^2\le C_t$ by the Gaussian upper bound for cosine, where double bars denote distance to an integer.

In fact $\sum_i\|2h x_i\|\le C'_t$. Write $2h x_i=r_i+\delta_i$, with integral $r_i$ and $|\delta_i|\le1/2$. The square-sum bound leaves only $O_t(1)$ indices with $|\delta_i|\ge t/2$. For each other coordinate choose its initial sign so that flipping gives, modulo one, the increment $(r'_i+|\delta_i|)/h$ for an integer $r'_i$. In each residue class of $r'_i\bmod h$, make disjoint blocks of $h$ indices. Flipping one entire block increases the signed sum, modulo one, by the sum of its $|\delta_i|/h$, which is smaller than $t/2$. Starting at the chosen signs and flipping the blocks in sequence gives an increasing real lift. If the total increase reached one, some intermediate signed sum would enter the empty arc. Thus the sum of the absolute residuals in the blocks is less than $h$. There are at most $h(h-1)$ unused small residuals, proving the claim.

For each fixed $h$, the coordinates $2h x_i$ stay independent uniform under Haar measure. An $\ell^1$ ball of radius $C'_t$ in a unit cube has measure at most $(2C'_t)^s/s!$, by the volume of the simplex in each orthant. Sum over $h\le H$. Replacing $s=k-1$ by $k$ costs at most a change in the exponential constant. For the reverse bound, take all $k$ coordinates in the $\ell^1$ ball about zero of a fixed radius $a<\min(1/2,\operatorname{dist}(0,I))$. Every signed sum misses $I$, and this ball has measure exactly $(2a)^k/k!$. This proves the two bounds. They concern one fixed conic at specified powers. Other conics can succeed at these same exponents.

## Populations divisible by prescribed prime powers

Let $R$ be squarefree and $n\ge2$ have all its prime factors in $R$. A single positive definite conic can be chosen in advance for **all** such $n$. For each $n$, a lower proportion

$$
                 \gg \frac{1}{R^2\log(2R)}
$$

of prime multipliers $q$ give primitive positive reversals at $nq$ on that conic. The bound is independent of the exponents. There is also a primitive reversal on this conic at some $mn$ with $m\ll R^4(\log(2R))^4$. If $R=p$ is a sufficiently large prime, the preceding descent improves the conic height to $O(\log p)$, the density to $\gg1/((\log p)^2\log\log p)$, and the bound for $m$ to $O((\log p)^4)$, simultaneously for all exponents $n=p^e$. The prime multipliers and the individual reversals may depend on $n$.

**Local choice.** Put $l=3R,\ k=2l+1$. The form is positive definite and primitive. At every $\ell\mid R$ one has $Q(X,Y)\equiv k^2X(X+Y)$, with two distinct projective roots even at 2. Choose $X=-Y$, where the first room $k^2X^2\bmod\ell$ is a unit on primitive vectors. For the smaller conic at $R=p$, either split line is good because $p$ avoids the room resultant.

**The prime multiplier.** Lift each chosen line to $\ell^e\parallel n$. Their inverse images intersect in an index-$n$ lattice with basis $S$. In coordinates over $\mathbb Z_\ell$, the two simple roots give $Q$ as a unit times $uv$, where $u,v$ are independent linear coordinates. The lattice condition is $\ell^e\mid u$. It follows that $\widetilde Q(z)=Q(Sz)/n$ is integral and primitive at $\ell$, and that at a unit value of $\widetilde Q$ the original vector reduces to a nonzero point on the chosen line. Away from $n$, the matrix $S$ is invertible locally. Thus $\widetilde Q$ is a primitive positive definite form of the original discriminant. Apply the same angular prime ideal argument as above. Any represented prime $q\nmid R$ outside the fixed resultant gives primitive rooms, since every common room prime would divide $nq$. The angle and class number bounds are the same for all $n$, and $H\ll R$. For fixed $R$ even the asymptotic lower bound can be taken beyond one common threshold: there are finitely many reduced forms of the given discriminant, and every rotated interval of a given positive length contains one member of a fixed finite subdivision into smaller arcs.

**A bounded multiplier.** Let $J(R)$ be the least length such that every interval of that many consecutive integers contains an integer coprime to $R$. In any reduced lattice basis the condition that $Sz$ be nonzero on the chosen line at $\ell\mid n$ excludes one linear congruence in the two coefficients $i,j$. First choose $j$ for the primes whose congruences are independent of $i$, then choose $i$ for the remaining primes. In each step the excluded residues give one translated coprimality condition by the Chinese remainder theorem. Hence any square of $J(R)$ consecutive integers per coordinate has an admissible pair. Each reduced basis vector has length $O(H\sqrt n)$ by the determinant and the lower bound $\sqrt n/H$ on the length of a nonzero lattice vector. One can therefore place such a square of coefficients in each of five disjoint angular subsectors of $1/4<X/Y<1/2$ at radius $O(J(R)H\sqrt n)$. To see this, round the coefficients of a point on the central ray, then vary each rounded coefficient by at most $J(R)$. At most four directions give equal slips. The chosen point gives positive rooms, and their gcd is prime to $n$ by construction. Divide out that gcd. The resulting primitive multiplier is at most $Q(Sz)/n\ll H^4J(R)^2$. For $R=p$, $J(p)=2$. In general Iwaniec's bound $J(R)\ll(\omega(R)\log(2\omega(R)))^2\ll(\log(2R))^2$ gives the stated estimate. [Iwaniec, *On the problem of Jacobsthal*](https://doi.org/10.1515/dema-1978-0121)

When $R$ has a balanced factorization the parameter height can be smaller. Write $R=de$, placing 2 in $e$ when $R$ is even, and put $M=\max(d,e)$. Take $l=ev$ with $v$ a power of 2 and $l\asymp C M J(2R)$, with $C$ a sufficiently large absolute constant. Choose $k+l=dt$ in $(2.99l,3.01l)$. If $3\nmid e$ impose $t=3z$, otherwise take $t=z$. Choose $z$ coprime to $2e$, possible by the interval length. Then $\gcd(k,l)=1$ and $k-l\not\equiv0\bmod3$, so $Q$ is primitive. At the primes dividing $e$ use the preceding line. At primes dividing $d$ one has $Q\equiv l^2Y(X-Y)$, and the line $Y=0$ has a unit first room. The same conclusions therefore hold with height $H\ll\min(R,MJ(2R))$, density $\gg1/(H^2\log(2H))$, and $m\ll H^4 J(R)^2$.
