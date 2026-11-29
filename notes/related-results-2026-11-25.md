# Related results for the two handshake slips conjecture

Research note, November 25, 2026.

To prove the cutoff at 13,992, it is enough to find a reversal at each prime above 6,971. Divide the six room sizes by the chosen prime $p$. The problem becomes finding a rational point on a particular surface with **denominator exactly $p$** in the region where the rooms are positive and the slips differ. Each normalized room size lies strictly between zero and one, so its reduced denominator is $p$. The surface is a smooth intersection of two quadrics. A theorem that counts its rational points up to a height bound can leave individual prime denominators empty. [Prime reduction](../handshake-slips.pdf#page=4) · [Equations and geometry of the surface](background.md#testing-the-integral-brauermanin-obstruction)

## Results closest to the handshake problem

- **A prescribed denominator in a prescribed region.** Claire Burrin and Matthias Gröbner prove that every fixed cap on the unit sphere contains a primitive rational point of every sufficiently large odd denominator. Their Theorem 1.4 even allows the cap radius to shrink as $n^{-1/4+\epsilon}$. This is the quantifier the handshake problem needs. A transfer would require a construction carrying such points to positive histories while preserving the denominator. [Burrin and Gröbner, Theorem 1.4](https://arxiv.org/pdf/2502.17678#page=2)
- **A parametrization on the right class of surfaces.** Yuri Tschinkel and Zhijia Zhang prove that a universal torsor over a smooth quartic del Pezzo surface is rational over the ground field whenever the torsor has a rational point. A torsor introduces auxiliary coordinates above the surface. For our purpose the test for a useful parametrization is whether one can prescribe the population after clearing all the coordinate denominators. Rationality alone leaves that arithmetic question open. [Tschinkel and Zhang](https://arxiv.org/abs/2608.20029)
- **How many primes miss every family.** Sushaan Kandukoori, Shrikrishna Ramesh and Pranava Kumar give a Lean development bounding the exceptional primes for the Erdős–Straus equation by $C\pi(N)\exp[-c(\log N)^{3/4}]$. Dmytro Trybushnyi's November preprint bounds the exceptional set for general numerators using truncated inclusion–exclusion and estimates for overlaps between families. On the handshake surface the corresponding input would be an overlap estimate for positive reversals from several room ratios at once. Even the Erdős–Straus bound allows exceptional primes. [Lean repository and theorem statements](https://github.com/sushaan-k/erdos-straus-lean) · [Trybushnyi](https://arxiv.org/abs/2611.14167)
- **Two factorizations of the same number.** Tsz Ho Chan studies short intervals containing an integer with two different factorizations whose factors are close to its square root. The handshake equations also demand two factorizations of $cw$. Once the final rooms $c,w$ and population $p$ have been chosen, the two factor sums must be exactly $p-c-2w$ and $p-2c-w$. A result that controls both sums would be substantially closer. [Chan, Finding Almost Squares II](https://arxiv.org/abs/math/0503438)

Two other leads illustrate what to check in new announcements. Danny Plymesser's November 20 Hexagon manuscript gives upper bounds for the frequency of powerful values of a quadratic polynomial, with a coefficient-uniform version. A powerful integer has every prime factor occurring at least twice. The companion problem below asks for existence and permits a small squarefree factor. The Hexagon entry specifies the three literature inputs to its Lean proof. A separate Erdős–Straus paper advertising a pointwise comparison has been withdrawn by its author. [Plymesser and the proof details](https://hexagonmath.org/2611.00699v1) · [Versioned Lean release](https://github.com/dannyply/math-frontier/tree/v1.1.1) · [Withdrawal notice](https://arxiv.org/abs/2609.09204)

## A consequence for the square window

For a prime $p$, let $M(p)$ be the least positive integer $D$ for which $x^2-Dy^2=p$ with integers $y>0$ and $\sqrt p<x\le1.1\sqrt p$. The companion conjecture asks for $M(p)\le p^{1/10}$ at every sufficiently large prime. Taking $y=1$ and the next integer above $\sqrt p$ gives $M(p)<2\sqrt p+1$. The following proof draft gives a saving at every sufficiently large prime. Its independent mathematical review and priority are open. [Original problem and bounds](../handshake-slips.pdf#page=8)

**Proposition.** Assume the generalized Riemann hypothesis for Dirichlet $L$-functions. For absolute constants $c,C>0$ and every sufficiently large prime $p$,

$$
M(p)\le C\sqrt p\,\exp(-c\sqrt{\log p}).
$$

The factor saved grows faster than any fixed power of $\log p$. The resulting upper bound still exceeds $p^{1/2-\delta}$ eventually for every fixed $\delta>0$. The analytic input is the small-prime-in-a-coset theorem of Lamzouri, Li and Soundararajan. The application to the real window below is a separate deduction. Alpöge's November 20 release includes the Dirichlet GRH statement used here, and Michael Rubinstein reports an independent kernel check. [Lamzouri, Li and Soundararajan, Theorem 1.4](https://arxiv.org/pdf/1309.3595#page=3) · [Alpöge's announcement](https://alpo.ge/remark.pdf) · [Rubinstein's verification](https://mrubinst.github.io/grh-lean-verification/)

The idea is to choose $y$ so that some of the roots of $x^2\equiv p\pmod{y^2}$ are nearly equally spaced. The next root after $\sqrt p$ then gives a small positive value of $(x^2-p)/y^2$. The Chinese remainder theorem supplies a separate choice of sign at each prime factor of $y$. One more prime factor lets us arrange the contributions of those signs. Related work of Kowalski and Soundararajan shows how combining local residue sets can spread roots out for most moduli. Here the modulus is constructed for the given $p$. [Kowalski and Soundararajan](https://arxiv.org/abs/2003.12965)

**1. Choose the first primes.** Write $L=\log p$, $k=\lfloor\sqrt L/20\rfloor$ and $H=2^k$. Take a power of two $B$ between $8kH$ and $16kH$. Select $k$ distinct integers $a_j\equiv1\pmod4$ in $(B/2,B)$. Each pair of conditions $u\equiv a_j\pmod B$ and $(u/p)=1$ specifies a coset of index $2\varphi(B)$ in the unit group modulo $Bp$. Here $(u/p)$ is the Legendre symbol. Theorem 1.4 gives a prime $\ell_j\ll (BL)^2$ in each coset. The primes are distinct and exceed $4kH$. By quadratic reciprocity, $p$ is a square modulo each $\ell_j$, and each nonzero root lifts modulo $\ell_j^2$. Fix one lift $r_j$ for each $j$. Write $m=\prod_j\ell_j$ and $m_j=m/\ell_j$.

**2. Place the roots.** Seek one more prime $q$. Its contribution to the Chinese remainder formula changes the coefficient of the sign at $\ell_j$ to $b_j/\ell_j^2$, where

$$
b_j\equiv r_j(m_jq)^{-2}\pmod{\ell_j^2}.
$$

As $q=1+t\ell_j$ ranges over its $\ell_j$ lifts modulo $\ell_j^2$, $q^{-2}\equiv1-2t\ell_j\pmod{\ell_j^2}$. Thus $b_j$ runs through every lift of one nonzero residue modulo $\ell_j$. On the unit circle these choices are $1/\ell_j$ apart. Choose the class of $q$ so that $b_j/\ell_j^2$ is within $1/(2\ell_j)$ of $2^{-j-1}$. Make these choices simultaneously by the Chinese remainder theorem, adding $q\equiv1\pmod4$. This specifies a unit class modulo $4m^2$. Imposing $(q/p)=1$ specifies a coset of index $2\varphi(4m^2)$ modulo $4m^2p$. Theorem 1.4 gives a prime $q\ll m^4(\log(pm))^2$ there. It is coprime to $mp$ and $p$ is a square modulo $q^2$.

**3. Bound the largest gap.** Put $y=mq$ and fix either root modulo $q^2$. The Chinese remainder formula for the normalized roots $x/y^2\bmod1$ gives a common translate of the sums $\sum_{j=1}^k\pm b_j/\ell_j^2$. With the idealized coefficients $2^{-j-1}$ the sums are $H$ equally spaced points, since the two signs in position $j$ differ by $2^{-j}$. Every point moves by at most $\sum_j1/(2\ell_j)<1/(8H)$. The largest circular gap is therefore less than $2/H$. Some integer root satisfies

$$
0<x-\sqrt p\le 2y^2/H.
$$

**4. Check the size and the window.** The prime bounds give $\log m\le(2\log 2+o(1))k^2$ and $\log y^2\le(20\log 2+o(1))k^2$. Indeed $\log B=k\log 2+O(\log k)$, and $y\ll m^5(\log(pm))^2$. Our choice of $k$ gives $y^2\le p^{1/10}$ for large $p$. The root in step 3 lies below $1.1\sqrt p$, so $D=(x^2-p)/y^2$ is a positive integer with

$$
D\le \frac{2}{H}(x+\sqrt p)\le\frac{4.2\sqrt p}{H}.
$$

The stated estimate follows, for example with $c=1/100$. A square factor in $D$ can be absorbed into $y$. In the handshake problem there is a second exact equation in the same room sizes. Choosing $D$ after finding $x$ and $y$ supplies no identity for that second equation.

**An exact check.** At $p=2^{607}-1$, take $(\ell_1,\ell_2,\ell_3)=(97,157,173)$ and $q=293961343700501$. Fix the smaller nonnegative root modulo $q^2$ and enumerate the eight sign choices modulo $y^2$. The largest gap divided by the mean gap is exactly $31040/29929$. Taking the first root above $\sqrt p$ gives $D/\sqrt p\approx0.057118$. These choices give a finite check of the spacing and of the direction of the window.

## Testing the sieve on two handshake families

The Erdős–Straus sieve uses residue classes in which every member has a solution. For a handshake family there is also a real condition. We can calculate exactly how often it passes, even after specifying arbitrarily many fixed congruences. We can also calculate the overlap for two families. These deductions and the geometric argument below are proof drafts awaiting independent review. [Definition of the events in the Lean development](https://raw.githubusercontent.com/sushaan-k/erdos-straus-lean/main/ErdosStraus/Family/Definition.lean) · [Trybushnyi, Lemma 2.1](https://arxiv.org/pdf/2611.14167#page=4)

Use the following two events at primes $p>17$. In both, $x,y$ are positive integers, and equal slips are excluded. The first event covers the entire opening ratio $1/2$. The second uses one branch of the opening ratio $2/3$.

| Event | Equation | Positive slope interval |
|---|---|---|
| $A$ | $3y^2-2xy-3x^2=p$ | $0<x/y<2/3$ |
| $B$ | $5y^2-6xy-5x^2=p$ | $0<x/y<1/2$ |

Each hit gives a reversal at $p$ by direct substitution in the room formulas. Write $(d/p)$ for the quadratic character of $d$ modulo $p$. A prime is eligible for $A$ when $(2/p)=(5/p)=-1$, and for $B$ when $(2/p)=(17/p)=-1$. Outside its eligible set each event is impossible. Within any fixed reduced arithmetic progression wholly in its eligible set, the limiting hit rates are respectively

$$
h_A=\frac{\log((7+2\sqrt{10})/3)}{\log(19+6\sqrt{10})}=0.40996431\ldots,
\qquad
h_B=\frac{\log((7+\sqrt{34})/\sqrt{15})}{\log(35+6\sqrt{34})}=0.28195697\ldots .
$$

In every fixed reduced progression eligible for both, the joint rate is exactly $h_Ah_B$ and the rate for **at least one** is $h_A+h_B-h_Ah_B=0.57632899\ldots$. One example is $p\equiv3\pmod{680}$. The earlier calculation for $A$ gave its density $h_A/4$ among all primes. The refinement here is that the same angular fraction survives in every eligible progression, and that the two real conditions have product measure even after fixing the progression. [Original calculation for the half ratio](background.md#almost-every-party-size-works) · [Room formulas](../handshake-slips.pdf#page=10)

**The first angle.** In $\mathbb Q(\sqrt{10})$, the element $\alpha=3y+(\sqrt{10}-1)x$ belongs to $I=(3,\sqrt{10}-1)$ and has norm $3p$. The field has class number two and a unit of norm $-1$, so the narrow and ordinary class groups agree. The ideal $I$ is nonprincipal since neither $3$ nor $-3$ is a square modulo $5$. Representability requires $p$ to split and $3p$ to be a square modulo $5$. Conversely, a split prime with $(5/p)=-1$ has nonprincipal prime ideals above it by the same reduction modulo $5$. Both therefore give totally positive generators of $I\mathfrak p$. Splitting together with $(5/p)=-1$ gives precisely the four classes $3,13,27,37\bmod40$. [Field data](https://www.lmfdb.org/NumberField/2.2.40.1)

For a totally positive generator set $\theta=\tfrac12\log(\alpha_+/\alpha_-)$, where the signs name its two embeddings. Changing the generator by a totally positive unit changes $\theta$ by a multiple of $P_A=\log(19+6\sqrt{10})$. The slope interval is the arc $(0,L_A)$ with $L_A=\log((7+2\sqrt{10})/3)$. The conjugate prime gives the reflected angle $L_A-\theta$ modulo $P_A$, since its generator can be taken as $(7+2\sqrt{10})\bar\alpha/3$ and $(7+2\sqrt{10})=I^2$ as ideals. The two primes above $p$ therefore pass or fail together. The fraction of the circle occupied by the arc is $h_A$.

**The second angle.** In $\mathbb Q(\sqrt{34})$ use $\beta=5y+(\sqrt{34}-3)x$ and $J=(5,\sqrt{34}-3)$. Its norm is $N(\beta)=5p$. The ordinary class number is two, and the fundamental unit $35+6\sqrt{34}$ is totally positive, so there is no unit of norm $-1$. The ideal $J$ is nonprincipal since $\pm5$ are nonsquares modulo $17$. Its square is generated by $\sqrt{34}-3$, of norm $-25$. Thus $J$ has order four in the narrow class group, which has order four. A split prime with $(17/p)=-1$ has nonprincipal ordinary class. Of its two prime ideals, exactly one makes $J\mathfrak p$ narrowly principal, since their narrow classes are $[J]$ and $[J]^{-1}$. Conversely $N(\beta)=5p$ forces $(17/p)=-1$. Splitting then gives $(2/p)=-1$. For the eligible orientation the angular period is $P_B=\log(35+6\sqrt{34})$. As $x/y$ increases from $0$ to $1/2$, the angle increases from zero to $L_B=\log((7+\sqrt{34})/\sqrt{15})$. This gives $h_B=L_B/P_B$. Excluding the finitely many equal-slip rays leaves both angular measures unchanged. [Field data](https://www.lmfdb.org/NumberField/2.2.136.1)

**Why the overlap factors.** Prime ideal equidistribution gives a uniform angular coordinate in each fixed narrow ray class. A condition on the rational prime modulo a fixed integer selects a union of such classes. For simultaneous eligibility use $K=\mathbb Q(\sqrt{10},\sqrt{34})$, where $p$ splits completely. The four prime ideals above it correspond to the four pairs of orientations in the quadratic subfields. Keep the two with the eligible second orientation. In each allowed ray class the two angular coordinates are independent and uniform. Indeed, on the four real logarithms the relative norms give the contrasts $(1,1,-1,-1)$ and $(1,-1,1,-1)$, up to a factor $1/2$. They have rank two, so the induced homomorphism of log tori is onto and takes Haar measure to product Haar measure. Fixing an ideal class translates the angles. Each rational prime is counted twice, with identical hit indicators, by the reflection for $A$. This proves the rate in the progression and in every fixed refinement. For $A$ alone it also shows that no reduced progression of primes can be certified by this ratio. Refine the progression modulo $40$ and its success rate in each resulting class is either zero or $h_A$. [Mitsui's prime ideal theorem with congruence conditions, Kai, Theorem 3.1.1](https://arxiv.org/pdf/2209.11816#page=10)

**Finite check.** Sieve the primes through $10^7$ and enumerate the two displayed forms. In the first interval $p>y^2/3$ and in the second $p>3y^2/4$, giving exact stopping bounds. An independent loop over the integer room sums agreed through $5{,}000$.

| Primes $17<p\le10^7$ | Eligible primes | $A$ | $B$ | Both | At least one |
|---|---:|---:|---:|---:|---:|
| All jointly eligible classes | 83,018 | 34,040 | 23,383 | 9,560 | 47,863 |
| $p\equiv3\bmod680$ | 2,588 | 1,050 | 723 | 283 | 1,490 |

The observed union in the first row is 57.6538%. A prime missed by these two events can have many other reversals. With more independently varying quadratic fields the corresponding proof would have to estimate prime ideals and angles in growing composita. The present equidistribution theorem is being used with the field and modulus fixed.

## Testing the sphere transfer

Let $Q$ be the projective closure of the unit sphere and $S$ the projective handshake surface. The boundary of the affine sphere is a smooth conic $C$. The section $E$ of $S$ at population zero is a smooth curve of genus one. Two different obstructions appear when trying to transfer the prescribed-denominator sphere theorem. [Equations of $S$ and its boundary](background.md#which-algebraic-changes-can-move-a-seating) · [Burrin and Gröbner, Theorem 1.4 and its proof](https://arxiv.org/pdf/2502.17678#page=2)

**An everywhere regular map.** There is no dominant regular map $Q\setminus C\to S\setminus E$, even over the complex numbers. Resolve the putative rational map $Q\dashrightarrow S$ by point blowups on the boundary. The resulting projective surface maps onto $S$. Some curve above the boundary must map onto $E$, since the affine source maps into $S\setminus E$ and finitely many points cannot cover $E$. Every irreducible curve in the boundary is rational, being the strict transform of the conic or an exceptional curve of a point blowup. A rational curve cannot map onto a smooth genus-one curve in characteristic zero, by Riemann–Hurwitz. The same proof with a line at infinity applies to the affine plane. In higher-dimensional affine space, restrict a putative dominant map to a two-plane on which its differential has rank two at one point. Thus a torsor parametrization by affine coordinates must retain a domain restriction if it is to dominate the affine room surface. [Resolution of maps of surfaces](https://stacks.math.columbia.edu/tag/0C5H) · [Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B)

**A rational map on a real cap.** Fix a dominant rational map $f:Q\dashrightarrow S$ over $\mathbb Q$ and a fixed cap of positive area. Count all sphere points in that cap with exact prime denominator $X<p\le2X$. Only a proportion at most $X^{-1+o(1)}$ can give a positive reversal at the same $p$ through $f$. Indeed the sphere theorem gives $p^{1+o(1)}$ points in the cap at each such $p$, hence $X^{2+o(1)}$ in total. The handshake surface has $O(X(\log X)^4)$ primitive positive ordered reversals up to population $2X$, by Browning and Sofos and the surface's Picard rank five. Each target has boundedly many preimages away from finitely many target points, since the resolved map between surfaces is generically finite. A fixed target can be a positive reversal at just one prime denominator. This proves the proportion bound. A construction that selects an arithmetically special point for each prime remains possible. [Sphere counts](https://arxiv.org/pdf/2502.17678#page=2) · [Browning and Sofos, Theorem 1.1](https://arxiv.org/pdf/1609.09057#page=2) · [Application to the handshake surface](background.md#prescribing-the-boundary-points-with-one-extra-prime-factor)

One can also project the handshake equations directly onto a single quadric. Put $s=a-b$ and $t=u-v$. The first equation becomes $(p-c)^2+(2w-p)^2-s^2=p^2$. A lift requires the additional exact square $t^2=(p-w)^2-4c(p-c)$, with the correct parity and room signs. Controlling the number of points in an open real region on the first quadric leaves this square condition to be proved.
