# Earlier results used in the follow-up proofs

The following arguments give the room parametrizations, the obstructions for a fixed family, and two estimates used in the later notes. The notation for an opening ratio is $a/(u+v)$ for histories $(a,b,c)$ and $(u,v,w)$. The original paper gives the full introduction to the puzzle. [Preprint](../handshake-slips.pdf)

## Almost every party size works

Let $G(X)$ count the successful populations from 1 through $X$. Then $G(X)/X\to1$. This conclusion is unconditional and independent of the finite census.

**A family of room arrangements.** Take positive integers $x,y$ with $0<x/y<2/3$, excluding $x/y=1/2$. Put $Q=3y^2-2xy-3x^2$. Either row below seats exactly $Q$ guests. Within a row, the first two rooms meet first.

| | First room | Second room | Last room |
|---|---:|---:|---:|
| First arrangement | $a=y^2-2x^2$ | $b=2(y-x)^2$ | $c=x(2y-3x)$ |
| Second arrangement | $u=x(3y-4x)$ | $v=y(2y-3x)$ | $w=(y-x)^2$ |

All six entries are positive. Multiplication gives $ab=(u+v)w$ and $(a+b)c=uv$. The difference of the first row's slips is $(y-2x)^2(2y^2-2xy-x^2)>0$ on the stated range. For instance, $x=1,y=4$ gives $(14,18,5)$ and $(8,20,9)$, with 252 and 160 handshakes in opposite orders.

**How many prime populations does this family cover?** Let $S$ be the set of rational primes occurring as $Q$ on that range. We obtain

$$
\lim_{X\to\infty}\frac{\#\{p\le X:p\in S\}}{\#\{p\le X:p\text{ prime}\}}
=\frac{\log((7+2\sqrt{10})/3)}{8\log(3+\sqrt{10})}
=0.1024910784\ldots .
$$

The input from analytic number theory is Mitsui's prime number theorem for elements of a fixed ideal, in Kai's Theorem 3.1.1. We apply it in the real quadratic field $K=\mathbb Q(\sqrt{10})$. Its ring of integers is $\mathbb Z[\sqrt{10}]$, its class number is 2, and its fundamental unit is $3+\sqrt{10}$, of norm $-1$. Write $R=\log(3+\sqrt{10})$ for the regulator. [Kai, Theorem 3.1.1 and Appendix A.5](https://arxiv.org/pdf/2209.11816#page=10) · [Field data](https://www.lmfdb.org/NumberField/2.2.40.1)

The ideal $I=(3,\sqrt{10}-1)$ has norm 3. Indeed it is the kernel of reduction modulo 3 with $\sqrt{10}\mapsto1$. Its elements are precisely $\alpha=3y+(\sqrt{10}-1)x$, and $N(\alpha)=3Q$. Denote the two real embeddings by $\alpha_+,\alpha_-$. In the positive quadrant use coordinates $r=\alpha_+\alpha_-$ and $\theta=\tfrac12\log(\alpha_+/\alpha_-)$. The area element is $dr\,d\theta$. Since the ratio of the embeddings increases strictly with $x/y$, the permitted slopes describe the sector

$$
0<\theta<L,\qquad L=\log((7+2\sqrt{10})/3),
$$

with one interior ray excluded. The region with $Q\le X$ therefore has area $3XL$.

Kai's theorem with trivial modulus counts the elements $\alpha$ for which $(\alpha)I^{-1}$ is a prime ideal, weighted by $\log N((\alpha)I^{-1})$. Its main term per unit of area is $2/(3\cdot 2^2\cdot 2R)=1/(12R)$. The theorem for convex sets applies to this sector by sandwiching its bounded shape at $X=1$ between finite unions of rectangles, then dilating by $\sqrt X$. The excluded ray has zero area. Thus the weighted count is $LX/(4R)+o(X)$.

Each prime ideal contributes at most one element in the sector. Two generators would differ by a totally positive unit, which changes $\theta$ by a multiple of $2R>L$. Prime ideals with norm the square of a rational prime contribute $O(\sqrt X\log X)$. For the remaining prime norms there are at most two ideals above each rational prime. There are also two parameter pairs for every represented prime apart from possible ramified cases: the involution

$$
(x,y)\longmapsto(2y-3x,\ 3y-4x)
$$

preserves $Q$, carries the slope interval to itself, and fixes no permitted pair. Consequently $\sum_{p\le X,\ p\in S}\log p\sim LX/(8R)$. Partial summation and the ordinary prime number theorem give the stated relative density. As a numerical check, enumerating this family through one million gives 8,068 of the 78,498 primes. The enumeration is finite since $Q>y^2/3$ throughout the sector.

**From primes to all populations.** The positive relative density implies $\sum_{p\in S}1/p=\infty$ by partial summation. For any finite subset $P\subset S$, a failing population must avoid divisibility by every $p\in P$, since a witness at $p$ scales to one at any multiple. By the Chinese remainder theorem, the integers avoiding those divisors have density exactly $\prod_{p\in P}(1-1/p)$. The divergent reciprocal sum makes these products arbitrarily small. This proves $G(X)/X\to1$.

**Limit of the argument.** The identity $3Q=(3y-x)^2-10x^2$ forces a represented prime greater than 5 to be 2 or 3 modulo 5. Other room arrangements can cover the missing residues. Establishing a witness for every prescribed prime above 6,971 remains open here.

## Successful primes in every arithmetic progression

**Theorem.** Fix integers $m\ge1$ and $b$ with $\gcd(b,m)=1$. For all sufficiently large $X$, at least $c_{m,b}X/\log X$ distinct primes $p\le X$ with $p\equiv b\pmod m$ admit two different slips in either order, for some $c_{m,b}>0$. For example, 6,971 fails, yet infinitely many prime populations ending in those exact four digits work. The first such later prime is 156,971, with rooms $(82826,49098,25047)$ and $(38571,85668,32732)$.

**Building the rooms.** Choose $r=6m,\ d=r+1$. Put $A=d^2-r^2,\ B=rd$ and

$$
F=A(y^2-x^2)-Bxy,\qquad H=Ay-d^2x,\qquad K=(d-r)y^2-dx^2.
$$

Use the two arrangements

$$
(rK,\ yH-rK,\ F-yH),\qquad (xH,\ dK-xH,\ F-dK).
$$

Both sum to $F$. The second room in the first arrangement is $d(y-x)((d-r)y-rx)$, and the last room in the second is $r(y-x)((d-r)y-rx)$. This gives the first reversal identity. The other two relevant entries are $F-yH=(d-r)x(dy-(d+r)x)$ and $dK-xH=(d-r)y(dy-(d+r)x)$, which give the other identity. For $y>0$ and $x/y$ sufficiently small and positive, all six rooms are positive. At $x=0$ one first count is positive and the other vanishes, so the counts stay distinct in a sufficiently small interval of positive slopes.

**Prescribing the residue.** We have $F\equiv y^2-x^2\pmod m$. Take an odd representative $e\equiv b\pmod m$. Choosing $y=(e+1)/2,\ x=(e-1)/2$ gives $y^2-x^2=e$. This selects a congruence class for $x,y$. The prime number theorem for elements of an ideal will let us impose that class and the positive slope interval simultaneously.

Here are the details of that application. The discriminant $\Delta=B^2+4A^2=(B+8)^2-60$ lies strictly between $(B+7)^2$ and $(B+8)^2$, since $B\ge42$. In the real quadratic field $L=\mathbb Q(\sqrt\Delta)$ let $\omega=(-B+\sqrt\Delta)/2$, an algebraic integer. Then

$$
N(Ay+\omega x)=A\,F(x,y).
$$

Write $R=\mathbb Z[\omega]$, let $\mathcal O$ be the full ring of integers, and put $f=[\mathcal O:R]$. The ideal $I_0=A\mathbb Z+\omega\mathbb Z$ of $R$ has index $A$, by reduction modulo $A$ with $\omega\mapsto0$. Since $\gcd(A,B)=1$ and $f^2$ divides $\Delta$, we have $\gcd(A,f)=1$. Thus $R/AR$ maps isomorphically to $\mathcal O/A\mathcal O$. The extended ideal $I=I_0\mathcal O$ has norm $A$, and $fI\subset I_0$ because $f\mathcal O\subset R$.

Choose a pair $x_0,y_0$ in the congruence class selected above. At every prime $q\mid f$ with $q\nmid m$, also impose $x_0\equiv0,\ y_0\equiv1\pmod q$ by the Chinese remainder theorem. This gives $\gcd(F(x_0,y_0),mf)=1$, since $F(0,1)=A$. Consequently $\alpha_0=Ay_0+\omega x_0$ generates $I$ locally at every prime above $mf$, as the ideal $(\alpha_0)I^{-1}$ has absolute norm $\lvert F(x_0,y_0)\rvert$.

Apply Kai's Theorem 3.1.1 to $I$, in the invertible residue class $\alpha_0\bmod mfI$. Use a small open rectangle in the two real embeddings, contained in the positive slope sector just constructed, with $0<N(\alpha)/A<1$ throughout and with closure away from the coordinate axes. Dilate it by $\sqrt X$. For this fixed modulus the theorem counts prime elements with a positive main term proportional to the area, hence gives $\gg_{m,b} X/\log X$ elements for which $(\alpha)I^{-1}$ is prime. Each lies in $I_0$ with its two coordinates congruent to $x_0,y_0$ modulo $m$, since $mfI\subset mI_0$. The bounded embedding ratios allow only a bounded number of generators per ideal, by discreteness of the units. Prime ideals of residue degree two contribute $O(\sqrt X)$ elements. Each remaining rational prime has at most two ideals above it and equals $F(x,y)$ for the positive room construction. This proves the theorem. [Kai, Theorem 3.1.1](https://arxiv.org/pdf/2209.11816#page=10)

## Why a finite list of room ratios cannot cover the primes

**Theorem.** Pick any finite list of positive fractions. There is a positive lower proportion of all primes $p$ for which no positive handshake witness can have $a/(u+v)$ in the list. Here either history may go first and either of its two opening rooms may be called $a$. Thus any construction that succeeds for every large prime must allow arbitrarily large reduced numerators or denominators in this ratio. The primes missed by the list can still have arrangements using other ratios.

**The equation forced by one ratio.** Write $a/(u+v)=r/d$ in lowest terms. The value $r=d$ forces $c=0$. Otherwise, $ab=(u+v)w$ gives positive integers $k,l$ with

$$
a=rk,\quad u+v=dk,\quad b=dl,\quad w=rl,\quad
n=dk+rl,\quad c=(d-r)(k-l).
$$

Write $z=u-v,\ A=d^2-r^2,\ \Delta=r^2d^2+4A^2,\ J=2A(2d-r)$. Using $z^2=d^2k^2-4(n-c)c$ and eliminating $l$ gives

$$
(\Delta k-Jn)^2-\Delta r^2z^2=D n^2,\qquad
D=4r^3(d-r)(d^2-dr-r^2).
$$

Here $D\ne0$ since the roots of $t^2-t-1$ are irrational. At $n=p$, put $Z=\Delta k-Jp+rz\sqrt\Delta$. Both conjugate expressions have size $O_{r,d}(p)$. If $\Delta$ is a square, these are ordinary integers of product $Dp^2$. For all sufficiently large $p$ neither can absorb $p^2$, so both must be divisible by $p$. Their sum forces $p\mid k$, impossible for $0<k<p$. Such a ratio can be discarded.

**Choosing primes for all the other ratios at once.** Form the totally real multiquadratic field $E$ generated by the remaining square roots. Choose a positive integer $M$ divisible by every $2r\Delta$. For any fixed $\delta>0$, a positive lower proportion of rational primes are norms of prime elements $\pi\equiv1\pmod{M\mathcal O_E}$ whose real embeddings all lie between $T$ and $(1+\delta)T$ for some $T$. Indeed, apply Kai's theorem to that box, with $T=X^{1/[E:\mathbb Q]}/(1+\delta)$. The box has volume proportional to $X$. Each ideal has a bounded number of generators in it, since quotients of two such generators are units in a fixed compact box. Prime ideals of higher residue degree contribute $O_E(\sqrt X)$ elements, and at most $[E:\mathbb Q]$ prime ideals lie over each rational prime. Discard the finitely many ramified primes and divisors of the constants $D$. [Kai, Theorem 3.1.1](https://arxiv.org/pdf/2209.11816#page=10)

Fix one such $p=N(\pi)$ and one ratio, with $L=\mathbb Q(\sqrt\Delta)$. The integer $\eta=N_{E/L}(\pi)$ has norm $p$, is $1\bmod M\mathcal O_L$, and its two real embeddings have ratio between $(1+\delta)^{-[E:L]}$ and $(1+\delta)^{[E:L]}$. In particular $p\equiv1\pmod M$. The two distinct prime ideals above $p$ in $L$ are generated by $\eta,\bar\eta$. The norm equation $N(Z)=Dp^2$ shows that one of $\gamma=\eta^2,p,\bar\eta^2$ divides $Z$ in $\mathcal O_L$, according to the two valuations at $p$. Each possible $\gamma$ is $1\bmod M\mathcal O_L$, with both embeddings of $\gamma/p$ uniformly close to 1 as $\delta$ decreases.

Let $Z_0=Z/\gamma$, $X_0=\operatorname{Tr}_{L/\mathbb Q}(Z_0)/2$. As $Z_0\equiv Z\pmod{M\mathcal O_L}$, the difference $X_0-(\Delta k-Jp)$ is an integer multiple of $M/2$. It follows that $k_0=(X_0+J)/\Delta$ is an integer congruent to $k\bmod r$. Hence $l_0=(1-dk_0)/r$ is an integer as well.

The two embeddings of $Z/p$ are bounded solely in terms of $r,d$. Since $Z_0=(Z/p)(p/\gamma)$, the half trace $X_0$ is arbitrarily close to $\Delta k/p-J$ if $\delta$ was chosen small enough. Thus $k_0$ and $l_0$ are uniformly close to $k/p$ and $l/p$, respectively. For $d>r$ we have $k>l$ and

$$
\frac{1}{d+r}<\frac{k}{p}<\frac1d\le\frac12.
$$

This interval stays a positive distance from every integer. For $r>d$ the identical conclusion holds for $l/p$, between $1/(d+r)$ and $1/r$. Choosing $\delta$ small enough for the whole finite list gives a contradiction for every listed ratio. If the list had only square discriminants, the elementary argument above already excludes it for all sufficiently large primes.

Combined with the prime-density theorem, this also gives actual successful primes of arbitrarily high minimum ratio height. For any fixed height bound, a positive lower proportion of primes have witnesses and every one of their witnesses requires a ratio above that bound.

## Why finitely many algebraic curves cannot settle the cutoff

**Theorem.** Fix any finite list of algebraic curves over the rationals in the projective surface of handshake arrangements, with coordinates $[a:b:u:v:n]$. A positive lower proportion of all primes have no positive, distinct-slip witness on any curve in the list. In particular, every finite collection of rational one-parameter formulas for room proportions misses a positive lower proportion of primes. This permits arbitrary degrees and rational parameter values. Combined with the prime-density theorem, a positive lower proportion of primes admit witnesses and require going outside the entire list for every witness.

**Degrees other than two.** At a prime population $p$, a witness is primitive since the room sizes are strictly between zero and $p$. Its projective height is exactly $p$. By Walsh's theorem, an irreducible curve of degree $e\ge3$ contributes $O_e(X^{2/e})=o(\pi(X))$ points of height at most $X$ in this fixed projective space. A line containing a valid point would have a real interval of valid points by the strict inequalities. The linear-form argument below shows every room proportion is constant along such an interval, ruling out the line. Constant formulas give at most finitely many prime populations. A conic without a rational point contributes nothing. A geometrically reducible component can be treated component by component, with only finitely many rational points where distinct Galois conjugates intersect. [Walsh, *Bounded rational points on curves*, Theorem 1.1](https://arxiv.org/pdf/1308.0574#page=1)

**The boundary of a conic.** Normalize both histories to have total one. Call a configuration a vertex if each history places all the guests in a single room. We first show that, on any smooth rational conic containing valid arrangements, the closure of the valid real arrangements contains no vertex.

If some opening-room ratio is constant, write it as $r/d$ as in the preceding proof. When $d>r$, the normalized $k$ lies in the closed interval $[1/(d+r),1/d]$ even after taking the closure. At a vertex $rk=a$ and $dk=u+v$ are integers. Coprimality would make $k$ an integer, impossible in this interval. When $r>d$ use $l\in[1/(d+r),1/r]$ and the integral rooms $dl=b,\ rl=w$.

Suppose all four ratios $a/(u+v),b/(u+v),u/(a+b),v/(a+b)$ vary on the conic. Parametrize it by integral binary quadratics with no common projective zero. Factor the identity $ab=(u+v)w$ as $a=RK,\ u+v=DK,\ b=DL,\ w=RL$, taking $R,D$ coprime. If $R,D$ have degree zero the first ratio is constant, and if they have degree two the second is constant. Thus they are linear and $s=a/(u+v)$ is a fractional linear coordinate on the conic. In the same way $t=u/(a+b)$ is a fractional linear coordinate. Consequently the graph of $t$ as a function of $s$ has bidegree $(1,1)$.

In these coordinates let $N=st-(1-s^2)(1-t^2)$, $P=s^2+t-1$, $Q=t^2+s-1$. The projective room formulas, with common total $N$, are $(sQ,P-sQ,N-P)$ and $(tP,Q-tP,N-Q)$. After homogenization in each variable they have bidegree $(2,2)$. Their common zeros are exactly $(0,1),(1,0)$ and the two points $(z,z)$ with $z^2+z-1=0$. Indeed $P=Q=0$ is necessary at finite points and implies $N=0$. At one infinite coordinate the homogenized $P$ or $Q$ is nonzero, and at two infinite coordinates $N$ is nonzero. The gradients of $P,Q$ are independent at all four zeros.

Restriction to the graph gives degree four before cancellation and degree two afterwards, since $s$ parametrizes the conic with degree one. Each common zero on the graph cancels once by the gradient calculation. The graph therefore passes through exactly two base points. As it is rationally defined, these are either the first two points or the conjugate pair. Its equation belongs respectively to the pencils

$$
\alpha st+\beta(s+t-1)=0,\qquad
\alpha(st+s-1)+\beta(t-s)=0 .
$$

At a candidate vertex we can exchange histories and swap the two opening rooms within either history. If both occupied rooms open first, call them $a,u$. Then $(s,t)=(1,1)$. The member of the first pencil through this point is reducible, and the second gives $s=t$, which makes the two slips equal. If only one occupied room opens first, call the occupied rooms $c,u$. Then $(s,t)=(0,\infty)$. The first pencil again gives a reducible member. The second gives $st+s-1=0$, along which $P-sQ=(t-1)(1-s-st)=0$, leaving an empty room. Finally, if both occupied rooms join last, the opening sums $A=a+b,\ B=u+v$ tend to zero. For $0<A,B\le1/2$, the identities imply $A^2/4\ge B(1-B)\ge B/2$ and $B^2/4\ge A/2$, an impossibility. This proves the boundary assertion.

**Primes that miss all the conics.** For each remaining conic let $v=(x,y)$ be a primitive integral parameter, let $Q_j(v)$ be its six integral quadratic room forms and let $N(v)$ be their common population form. These forms span the three-dimensional space of binary quadratics over the rationals, since a smooth conic spans a projective plane. Choose a positive integer $U$ such that $Ux^2,Uxy,Uy^2$ are integral linear combinations of them. At a prime witness write $N(v)=gp$ with signed content $g$, so $Q_j(v)/g$ are its rooms. Then $|g|\mid U$ and $\|v\|^2\ll |g|p$. If $N$ factors into rational linear forms, including a repeated factor, a sufficiently large represented prime must divide a nonzero linear factor of size $O(\sqrt p)$. This is impossible.

For each remaining irreducible $N$, identify $\mathbb Q^2$ with its quadratic splitting field $K$ so that $N$ is a fixed rational multiple of the field norm and $\mathbb Z^2$ becomes a full lattice $\Lambda\subset\mathcal O_K$. This follows by factoring the quadratic over $K$ into conjugate linear forms and clearing denominators. Take the compositum $E$ of these fields. Choose a common modulus $m$ with $m\mathcal O_K\subset U\Lambda$ for every conic. Discard the finitely many primes dividing $m$, the lattice indices, the field discriminants, or the numerators and denominators of the norm multipliers.

For arbitrarily small fixed $\delta>0$, a positive lower proportion of primes have a prime generator $\pi$ in $E$ of norm $p$, congruent to one modulo $m$, with every embedding within $\delta T$ of the same positive real number $T$. Apply Mitsui's prime-element theorem to a dilate of a fixed small box about $1$ in the real and complex embeddings. As in the fixed-ratio proof the multiplicity per ideal is bounded, and higher residue degrees contribute $O_E(\sqrt X)$. This also handles imaginary quadratic fields in the compositum. Each selected unramified $p$ splits completely in $E$ since the extension is Galois. [Kai, Theorem 3.1.1](https://arxiv.org/pdf/2209.11816#page=10)

In each $K$, let $\eta=N_{E/K}\pi$. Multiplication by either $\eta$ or its conjugate on $\Lambda$ has an integral matrix $S$ congruent to the identity modulo $U$ and of determinant $p$. Both matrices $S/\sqrt p$ are arbitrarily close to the identity as $\delta$ decreases, since both embeddings of the multiplier divided by $\sqrt p$ are close to one. When $p\mid N(v)$, the vector $v$ lies in the image of one of the two matrices. Indeed, modulo $p$ the lattice identifies with $\mathcal O_K/p\simeq\mathbb F_p^2$, the two images are the two axes and the norm vanishes on their union. Each integral image has index $p$ and contains $p\Lambda$, so membership lifts.

Write $v=S v_0$ with $v_0$ integral. Then $N(v_0)=g$ and $v_0\equiv v\bmod U$. Consequently each $Q_j(v_0)/g$ is integral. Each history sums to one, and its room sizes are uniformly as close as desired to the rooms $Q_j(v)/(gp)$ of the original normalized witness. Indeed $v_0$ differs from $v/\sqrt p$ by $O(\delta\|v\|/\sqrt p)$, and $\|v\|^2\ll |g|p$. For sufficiently small $\delta$, all those integers must be zero or one. This puts a vertex arbitrarily close to the conic's valid real arrangements. Their compact closure has strictly positive distance from the finite set of vertices by the boundary assertion. Choose $\delta$ below this distance after accounting for the constants of all the finitely many conics. This rules out every one simultaneously. Removing the density-zero contribution from higher-degree curves proves the theorem.

## Exactly three ratios cover the modular test

For a fixed reduced positive ratio $r/d\ne1$, write $A=d^2-r^2$ and $D=(rd)^2+4A^2$. Apart from primes dividing $2AD$, the slope congruence $Ah^2+rdh-A=0\bmod p$ has a solution precisely when $D$ is a square modulo $p$. **Three fixed ratios suffice for every prime $p>17$, and no two fixed ratios suffice for all sufficiently large primes.**

The ratios $1/2,\ 2/3,\ 3/4$ give $D=40,\ 136,\ 340$. Their product is $1360^2$. The three quadratic signs modulo $p>17$ therefore multiply to $+1$, so at least one discriminant is a nonzero square.

For minimality, the smooth projective curve $y^2=4s^4-7s^2+4$ has exactly eight rational points. The quartic already supplies eight at $s=0,1,-1,\infty$, two at each. Hence every admissible $r/d$ gives a nonsquare $D$ over the rationals. Two such discriminants define either the same nontrivial quadratic character or two independent characters. In the first case half the primes make both nonsquares. In the second case one quarter do, by equidistribution of primes in the reduced residue classes of a common modulus. Removing the finitely many primes dividing the fixed coefficients preserves the conclusion. The rank and torsion are recorded in LMFDB and the calculation below checks them separately. [LMFDB, Mordell–Weil group](https://www.lmfdb.org/EllipticCurve/Q/15/a/6)

The gap is visible even with the exact Frobenius trace $a_p=p+1-\#E(\mathbb F_p)$. The primes 6,971 and 9,371 both have $a_p=76$, and only $3/4$ passes among these three ratios at either prime. Counting points uses $a_p=-\sum_{x\bmod p}(\frac{x(x-1)(x+15)}p)$. The slope roots for $3/4$ at 6,971 are 983 and 1,007. An exhaustive search finds no arrangement there. At 9,371, rooms $(4655,4658,58)$ and $(134,4031,5206)$ give the same slips in opposite orders. These modular data do not distinguish the outcomes. [Independent verifier](../verification/pair-check.cjs)

**A short rank calculation.** For $Y^2=X^3+aX^2+bX$, descent by the 2-isogeny with kernel generated by $(0,0)$ gives $2^{\mathrm{rank}}=|\operatorname{im}\alpha|\,|\operatorname{im}\alpha'|/4$. Possible classes on either side are signed squarefree divisors $b_1$ of its $b$. Membership requires $n^2=b_1u^4+au^2v^2+(b/b_1)v^4$ for coprime integers $u,v$. [Dujella, *Elliptic Curves*, section 15.5](https://web.math.pmf.unizg.hr/~duje/pdf/section15-5.pdf)

On $E$, $a=14,\ b=-15$. The points $(0,0),(5,20)$ give classes $-15,5$, hence a subgroup of four. The class $-1$ is excluded since $-u^4+14u^2v^2+15v^4$ has residue $7,12$ or $15\bmod16$ for primitive $u,v$. This excludes the other coset among the eight possible classes. On the isogenous curve, $a'=-28,\ b'=256$ and nonzero $X$ is positive, leaving $1,2$. For the class 2 put $Q=2u^4-28u^2v^2+128v^4$. For odd $u$, $Q=2\bmod4$. If $u$ is divisible by exactly one or two powers of 2, $Q/16$ or $Q/64$, respectively, is $3\bmod8$. If $8\mid u$, $Q$ has 2-adic valuation seven. Thus the second image has size one and the rank is zero. Direct enumeration gives eight points over $\mathbb F_7$ and sixteen over $\mathbb F_{11}$. Good reduction injects the prime-to-residue-characteristic torsion at each of these primes, bounding the rational torsion order by eight. The exhibited subgroup attains it.

## Exact powers of every integer base

**Every cube from $5^3$ onward works.** More precisely, $b^3$ admits at least $b/120-O(1)$ distinct reversible pairs of slips, pointwise for every integer $b$. At every prime $b=p\ge5$ there is a primitive seating. For $p>60$ all the pairs counted by the displayed lower bound have primitive seatings. [Construct a seating at any cube](../verification/cube_seatings.py)

Here is the formula. Use a rational parameter $-1<z<0$ and the following six **room proportions**, with common denominator 60:

$$
\begin{aligned}
60a&=z(z-5)(z+3),&
60b_1&=-16(z-2),&
60c&=-(z-7)(z+1)(z+4),\\
60u&=-(z+1)(z^2-z-32),&
60v&=(z-7)(z-1)(z+4),&
60w&=4z(z-2).
\end{aligned}
$$

They come from setting the two opening ratios to $s=-z/4,\ t=(1-4s)/(1+4s)$. In the general formula the population factor simplifies to

$$
 (1-s^2)(1-t^2)-st=\frac{15s}{(1+4s)^2}.
$$

After cancellation the room proportions are cubics in $z$. Independently, direct multiplication gives $a+b_1+c=u+v+w=1,\ ab_1=(u+v)w,\ uv=(a+b_1)c$. All six rooms are strictly positive for $-1<z<0$. The slip difference times 3600 factors as

$$
 (z+7)(z^2-5z-4)(z^3-6z^2-23z+32).
$$

The quadratic has no rational root, and the cubic is positive on $[-1,0]$.

Take $z=m/b$ with $-b<m<0$ and $m\equiv17b\bmod60$. Multiplying the proportions by $b^3$ gives integers. Indeed, after homogenizing each numerator to degree three its value modulo 60 agrees with $b^3$ times the value at $z=17$, where the proportions are the integers $(68,-4,-63),(-72,56,17)$. For $b>60$ one can take $m=(17b\bmod60)-60$. When $b=p>60$ is prime, $60b^3a\equiv m^3\ne0\bmod p$. The gcd of all rooms divides $p^3$, so it is one.

There are $b/60+O(1)$ choices of $m$ in the interval. The first slip determines $w$, since $0<w=z(z-2)/15<1/5$ and $w(1-w)$ is strictly increasing there. In turn $w$ determines $z$ on $(-1,0)$. An unordered slip pair therefore occurs for at most two of these choices. This proves the count.

For $5\le b\le60$ the [verifier](../verification/cube_seatings.py) tries every integer $-b<m<0$ for which all six scaled proportions are integral. The bases it misses are $5,6,8,9,10,15,16,18,20,23,25,30$. Each is a multiple of $5,6,8,9$ or 23, and explicit primitive certificates at those five cubes are included in the verifier. Scaling gives every remaining case. The cubes $1,8,27,64$ all fail, as a direct listing of room triples verifies. Thus 125 is the first successful cube and all subsequent cubes work. At any base $b\ge5$, scaling also gives every $b^k$ with $k\ge3$. For bases $2,3,4$ the first successful powers are respectively $2^8=256,\ 3^5=243,\ 4^4=256$, again by listing the earlier room triples. Consequently **eight is the smallest exponent $K$ for which every $b^k$, $b\ge2,\ k\ge K$, works**.

**Why cubics occur.** Degree three is minimal for a nonconstant polynomial formula in one rational parameter giving room proportions of total one that are positive with unequal slips somewhere. A degree-one image is excluded by the linear-form argument. A nonconstant formula of degree at most two whose image is not a line would parametrize a smooth conic, with its homogeneous population form a repeated linear factor: after homogenization it is the square of the parameter denominator, with no common base factor. On a conic with fixed positive opening ratio $r/d\ne1$, the population quadratic has nonzero discriminant $(rd)^2+4(d^2-r^2)^2$. The [classification of the remaining conics](#why-finitely-many-algebraic-curves-cannot-settle-the-cutoff) reduces them, up to room swaps, to the pencil with parameter $k/l=(1-s-t)/(st)$. The discriminant of its [population quadratic](#why-moving-along-conics-can-preserve-the-obstruction) equals $(k^2-5kl-5l^2)(k^2-kl-l^2)$, which never vanishes for coprime rational integer parameters. Reparametrizing a conic does not change whether this discriminant vanishes.

## Primitive seatings at infinitely many powers

**Theorem.** Fix any integer $b\ge2$. The exponents $k$ for which exactly $b^k$ guests admit a primitive, distinct-slip seating have bounded gaps. More explicitly, there is a number $L_b$ such that every block of $L_b$ consecutive positive exponents contains such a $k$. Thus every sufficiently high power of $b$ admits a seating, by scaling from its first successful power. For example, seven guests fail, while $7^3=343$ works with rooms $(156,180,7)$ and $(12,196,135)$. They give 28,080 and 2,352 in either order.

**Choose the opening ratio from the base.** Put $r=b+1,\ d=1,\ A=1-r^2$ and $D=r^2+4A^2$. The integer $D$ lies strictly between $(2|A|)^2$ and $(2|A|+1)^2$. In the real quadratic field $K=\mathbb Q(\sqrt D)$, set $\omega=(-r+\sqrt D)/2$ and $\mathcal O=\mathbb Z[\omega]$. The lattice $I=A\mathbb Z+\omega\mathbb Z$ is stable under $\mathcal O$, because $\omega^2=-r\omega+A^2$. For $\alpha=Ay+\omega x$ we have

$$
N(\alpha)=A F(x,y),\qquad F(x,y)=A(y^2-x^2)-rxy .
$$

The starting vector $x=y=1$ gives $\alpha_0=A+\omega$ and $F=-r$. For each prime $\ell\mid b$, the polynomial of $\omega$ reduces to $T(T+1)$ modulo $\ell$, with distinct roots even at 2. Since $\ell\nmid D$, the order is maximal at $\ell$, and there are two primes above $\ell$. Select the one $P_\ell$ at which $\omega=0\bmod P_\ell$, and put $\mathfrak b=\prod_{\ell^e\parallel b}P_\ell^e$. It has norm $b$ and is coprime to its conjugate.

**Preserve integrality as the power grows.** Put $M=rD$, coprime to $b$. There is $h>0$ for which $\mathfrak b^h=(\pi)$, where $\pi$ is positive in both real embeddings and is $1\bmod M\mathcal O_K$. Indeed some power is principal by finiteness of the ideal class group. Its generator is invertible modulo $M$, so raising it to a further even power gives the congruence and both signs. There is also a totally positive unit $\epsilon$ of infinite order that is $1\bmod M\mathcal O_K$, by applying the same powering argument to a real quadratic unit of infinite order. Their norms are $b^h$ and 1 respectively. [Sutherland, class group finiteness and the real quadratic unit theorem](https://math.mit.edu/classes/18.785/2017fa/LectureNotes15.pdf)

The index $[\mathcal O_K:\mathcal O]$ divides $D$, the discriminant of $\mathcal O$, so $M\mathcal O_K\subset r\mathcal O$. Hence each

$$
\alpha=\alpha_0\pi^j\epsilon^l,\qquad j\ge1,\quad l\in\mathbb Z ,
$$

belongs to $I$ with integer coordinates $x,y$ congruent to 1 modulo $r$. The six raw rooms are divisible by $r$, as is seen at $x=y=1$ or in $H=Ay-x,\ K=(1-r)y^2-x^2$. Their common total is $F=-r b^{hj}$.

For any $\ell\mid b$, multiplication by $\omega$ on the parameter coordinates $(x,y)$ has matrix

$$
\begin{pmatrix}-r&A\\ A&0\end{pmatrix}\equiv
\begin{pmatrix}-1&0\\0&0\end{pmatrix}\pmod\ell .
$$

Thus the first coordinate transforms by the value of the multiplier at the prime with $\omega=-1\bmod\ell$. Both $\pi$ and $\epsilon$ are units at that prime since $\mathfrak b$ uses only its conjugate. Starting at $x=1$ therefore keeps $x\ne0\bmod\ell$. In particular the raw room $u=xH\equiv-x^2\bmod\ell$ is a unit there. After division by $-r$, the common total is $b^{hj}$ and every prime divisor of that total is excluded from the gcd of the six rooms. This proves primitivity whenever the directions give a valid seating.

**Reach positive rooms with distinct slips.** For $y=1$ and $t=x/y>0$ sufficiently close to zero, all six raw rooms have negative sign. This follows from the factored room formulas, since $r>1$ and $0<t<1/(r+1)$. At $t=0$ one slip vanishes and the other is nonzero. Thus some fixed open interval of small positive slopes also gives distinct slips. Both embeddings of $A+\omega t$ are negative there, as are both embeddings of $\alpha_0$ by its positive norm and negative trace.

On this component of the projective directions use $s(\alpha)=\log|\alpha/\bar\alpha|$. It is a one-to-one real coordinate, since in the two real embeddings it is the logarithm of their positive ratio. The desired interval of slopes gives an open interval in $s$. Modulo the nonzero period $|s(\epsilon)|$, the directions of $\alpha_0\pi^j\epsilon^l$ follow rotation by $s(\pi)$. This rotation is irrational. Otherwise $(\pi/\bar\pi)^v=(\epsilon/\bar\epsilon)^u$ for integers $u,v,\ v\ne0$. Its fractional ideal would be both $(\mathfrak b/\bar{\mathfrak b})^{hv}$ and the unit ideal, impossible.

The positive orbit of an irrational rotation is dense. Its return times to any nonempty open interval have bounded gaps. Indeed the backwards translates of the interval under nonnegative iterates cover the circle, and compactness gives a finite subcover. On each return choose $l$ to lift into the actual interval of slopes. The resulting rooms after division by $-r$ are positive, have distinct slips and are primitive at the exact power $b^{hj}$. Since $h$ is fixed, bounded gaps among the successful $j$ give bounded gaps among the successful exponents $k$. The bound can depend on $b$. At the original population $b$, this construction already overshoots in its first room, since $a=(b+1)(u+v)>b$.

For a concrete certificate in this construction take $b=5,\ r=6,\ x=6{,}225{,}246{,}049,\ y=62{,}952{,}003{,}265$. Then $F=-6\cdot5^{32}$, $x\equiv y\equiv1\bmod6$, and $5\nmid x$. Substitution gives a primitive seating on $5^{32}=23{,}283{,}064{,}365{,}386{,}962{,}890{,}625$. [Room-form verifier](../verification/prime_candidates.py)

As a consequence, only finitely many failing populations can have all their prime factors in a prescribed finite set $S$. For each $p\in S$ choose a successful power $p^{e_p}$. Any failing population supported on $S$ must divide $\prod_{p\in S}p^{e_p-1}$, since every multiple of a successful population works.

## An exact prime total with signed rooms

**An elementary construction at every total.** For every integer $n\ge2$ there is a primitive signed solution with exactly one negative opening room in each history. One of its rooms contains one person. Write $c=2n^2+n-1$ and take

$$
 (-2n^2,1,c),\qquad (2n^2-1,-c,2n).
$$

Both totals are $n$. The slips are $-2n^2$ and $-(2n^2-1)c$, which differ for $n\ge2$. To find the formula, set the second final room to $2n$. Its opening sum is then $-n$, so the first history needs opening product $-2n^2$. Choosing the second opening pair to be $c-n,-c$ automatically gives the other product $c(n-c)$. Taking the first opening rooms to be $-2n^2,1$ finishes the construction. At a prime $p$ these quadratic-sized rooms include entries divisible by $p$. The linear bound below also avoids zero room residues for $p>19$.

**Theorem.** For every prime $p>19$, the two reversal equations at total $p$ have a primitive integer solution with all six rooms nonzero and two distinct nonzero slips. Each room has absolute size below $200p$. The opening ratio $a/(u+v)$ is one of $1/2,2,2/3,3/2,3/4,4/3$. Negative room sizes are allowed in this theorem. [Construct a signed solution](../verification/prime_labels.py)

Use the [reduced lattice basis](../handshake-slips.pdf#page=11) for one of the three square discriminants modulo $p$. With $U,V$ as there, let $q(i,j)=F(iU+jV)/p=ai^2+bij+cj^2$. The following table gives every possibility needed. Try $W=U$ in the first group of each row and $W=U+V$ or $W=-U+V$ in the second. The reduced triples are obtained by $-a<b\le a,\ 1\le a\le\sqrt{D/3},\ c=(b^2-D)/(4a)$ and $\gcd(a,b,c)=1$.

| $D$ | Leading coefficients using $U$, with $\lvert q\rvert=a$ | Remaining $(a,\lvert b\rvert,c)$ | Attainable $\lvert q\rvert$ in the remaining cases |
|---:|:---|:---|:---|
| 40 | 1, 2 | $(3,2,-3)$ | 2 |
| 136 | 1, 2, 3 | $(5,4,-6),(6,4,-5)$ | 3 |
| 340 | 1, 3, 4, 5 | $(7,2,-12),(9,4,-9)$ | 3, 4 respectively |

The vector $W$ is primitive in $\mathbb Z^2$. A common prime divisor different from $p$ would divide both basis coefficients since the determinant of the basis is $p$. Both coordinates cannot be divisible by $p$, since $F(W)=\pm |q|p$ with $|q|<p$. We may rotate by $J(x,y)=(-y,x)$ and may simultaneously swap the coordinates and the room ratio, as before.

For $|q|=1$ the rooms already have total $\pm p$. For $D=40,\ |q|=2$, use ratio $2$. The two coordinates are odd by $2\mid F$, so the content is divisible by 2. For $D=136,\ |q|=2$ the same parity argument works at $2/3$. For $D=136,\ |q|=3$ use $3/2$, and for $D=340,\ |q|=3$ use $3/4$. In both cases $3\mid F$ forces $x\equiv\pm y\bmod3$, and rotation gives the required $x\equiv y\bmod3$. For $D=340,\ |q|=4$, use $4/3$. Both coordinates are odd, so rotation can give $x\equiv y\bmod4$. Finally for $D=340,\ |q|=5$, the sole root of the slope polynomial modulo 5 is $x/y=2$, which gives $4x\equiv3y\bmod5$ at ratio $3/4$. In each case the [room content formula](../handshake-slips.pdf#page=10) gives the stated division. A common prime divisor after division would have to be $p$. The six possible content bounds are $1,10,2,33,15,76$, all coprime to $p>19$.

For the bound, $\|U\|^2\le2p/\sqrt3$. When $W=\pm U+V$, the displayed triples give $\sqrt D/(2a)<4/3$. The basis formula $V=(bU+2JSU)/(2a)$ gives $\|W\|\le(17/6)\|U\|$, hence $\|W\|^2<10p$. Every raw room has magnitude at most $39\|W\|^2$ from $|A|\le7,\ d\le4,\ |r|\le4$ in the formulas for $F,H,K$. The division in these latter cases is by at least two. When $W=U$, the length bound alone suffices.

There are finitely many primitive rational directions at which a zero room or equal slips could occur. For a given $r,d$, the factored room and slip formulas give $x/y=0,\infty,1,(d-r)/r,d/(d+r),A/d^2,r/d,(d-r)/d$, and the rational roots of $t^2=(d-r)/d$. The third equal-slip factor has no rational roots for these six ratios, as checked in the interval proof. On primitive vectors in this list every prime divisor of $|F|$ belongs to $\{2,3,5,7,11,19\}$. Thus none can be our vector. Nonzero opening rooms in both histories also give two nonzero slips. For example, at the failing prime 6,971 a signed solution is $(-83028,156900,-66901)$ and $(-144828,34124,117675)$.

## Classifying positive solutions at a single prime

Let $p$ be prime. For positive histories write $s=a/(u+v)$, $t=u/(a+b)$, and let $\lambda=c/w\bmod p$ be the ratio of the two final rooms. All these denominators are invertible modulo $p$. The exact identity $a=s(p-w),\ b=w/s$ implies

$$
c=(1-s)p+(s-1/s)w,\qquad
w=(1-t)p+(t-1/t)c.
$$

Thus $s-1/s=\lambda,\ t-1/t=\lambda^{-1}\bmod p$. The other opening room in each history gives the other quadratic root, $-1/s$ or $-1/t$. A label $\lambda=\pm1$ would give $c=w$ or $c+w=p$, hence equal slips. Exchanging the histories inverts the label.

In each history at least one of its two opening ratios has reduced numerator and denominator strictly below $\sqrt p$. Indeed write $a=rk,\ u+v=dk,\ b=dl,\ w=rl$, with $p=dk+rl$ and $c=(d-r)(k-l)>0$. The product of the heights of $r/d$ and $l/k$ is at most $dk$ if $d>r$, or $rl$ if $r>d$, so it is strictly below $p$. The same argument applies in the other history. Interchanging opening rooms allows the small ratio in each history to be used simultaneously.

Each residue modulo $p$ has at most one reduced positive fraction of height strictly below $\sqrt p$. The cross-difference of two such representations would be a multiple of $p$ of absolute value strictly less than $p$. Consequently, for each unordered label $\{\lambda,\lambda^{-1}\}$, there are at most four candidate pairs $(s,t)$, and each specifies at most one rational pair of histories with those labeled openings. The [exact enumerator](../verification/prime_labels.py) builds the small fractions once, pairs the two quadratic roots with the roots at the inverse label, then tests integrality and positivity. It reproduced every unordered pair of histories in an independent enumeration of all room triples at every prime through 599. At 14,753 it finds six unordered pairs of histories.

There is also a short exact test for a **specified** opening ratio $r/d$. Put $A=d^2-r^2,\ B=rd$. If $p\mid A$, the last-room label would vanish, which excludes positive rooms. Otherwise the second ratio $t$ solves $At^2+Bt-A=0\bmod p$. In each root lattice $x=ty\bmod p$ take a Euclidean reduced basis $U,V$ with $\|U\|\le\|V\|$ and $\lvert U\cdot V\rvert\le\|U\|^2/2$. Up to overall sign, the only vectors one needs to try are

$$
U,\qquad V+iU,\quad -2\le i\le2 .
$$

Indeed, a positive reduced fraction of height below $\sqrt p$ gives $W=iU+jV$ with $\|W\|^2<2p$. Using $\|U\|^2\le2p/\sqrt3$ and $\lvert\det(U,V)\rvert=p$ gives $\lvert j\rvert\le\|U\|\|W\|/p<2$. If $j=0$, primitivity forces $W=\pm U$. Otherwise $\|U\|^2>p/2$, and the perpendicular and parallel components of $V$ give $\|V\|^2\le p^2/\|U\|^2+\|U\|^2/4<(2+1/(2\sqrt3))p$. Hence $\lvert i\rvert\le\|V\|\|W\|/p<3$. Keep same-sign coordinates below the height bound, and test the resulting positive fraction in the exact room formulas. Any seating with ratio $r/d$ has such a small ratio in the opposite history. Rotating the vectors by 90 degrees exchanges the two roots. Negating the slope also handles the reciprocal opening ratio $d/r$. Thus one modular square root and one reduced basis suffice to test the two opening ratios together.

The Python test agreed with direct enumeration of $k,l$ in all 43,656 individual comparisons for primes through 3,500 and coprime $1\le r,d\le12$ with $r\ne d,\ r,d<p$. The C++ version independently agreed in all 21,828 paired comparisons. At $522,408,851$ it recovers minimum height 53, with $r/d=38/53$.

## Why moving along conics can preserve the obstruction

One way to try to correct negative rooms is to move to another primitive solution at the **same** $p$ with the same value of one conic parameter, then change which parameter is held fixed. This can visit arbitrarily many different conics. The six rational pencils here are the four choices of an opening-room ratio and the two pencils through pairs of base points given [above](#why-finitely-many-algebraic-curves-cannot-settle-the-cutoff). The following obstruction applies even to an unbounded number of moves.

Start with a primitive signed solution whose reductions give nonzero final rooms with $\lambda^2\ne1\bmod p$, $p>5$. **Its unordered label $\{\lambda,\lambda^{-1}\}$ is preserved by all six moves** through primitive solutions with nonzero slips and rooms. For an opening-ratio move, the displayed exact identities reduce to the fixed value $s-1/s$. When $s\bmod p$ is a nonzero unit, $a=s(p-w)$ and $b=w/s$ also show that $w=0\bmod p$ would force every room to vanish modulo $p$, contrary to primitivity. The same holds after exchanging histories or opening rooms.

For the first additional pencil, fix $\kappa=(1-s-t)/(st)=k/l$ in lowest terms. On the boundary modulo $p$, write $P=st,\ S=s+t$. We have $S^2=P^2+P+1$ and $S=1-\kappa P$, hence $(\kappa^2-1)P=2\kappa+1$. The source has finite nonzero $s,t$ and $s\ne t$ because $\lambda^2\ne1$. Thus $\kappa$ is finite modulo $p$ and $\kappa^2\ne1$. The total on this rational conic before cancellation, with primitive parameters $X,Y$ for $s=X/Y$, is

$$
(k^2-l^2)X^2+(k^2+kl+l^2)XY+(2kl+l^2)Y^2.
$$

This follows by substituting $t=l(Y-X)/(kX+lY)$ into the room formulas and cancelling the common polynomial factors. The resulting room forms are integral binary quadratics. For example, the first two and the last rooms in the first history are $X[k^2X+(2kl+l^2)Y]$, $(k+l)Y[(k-l)X+lY]$ and $l(kY+lX)(Y-X)$. At a primitive solution of total $p$ the displayed quadratic is an integral multiple of $p$, since the raw rooms are integral. Its two distinct roots modulo $p$ are precisely the original $s,t$, by the equations for $S,P$. Every other primitive solution on this fibre therefore has those same two slope residues up to exchange. Their corresponding last rooms are nonzero modulo $p$ by the exact room identities. Finally the second pencil gives the first after swapping the opening rooms in one history and applying a fractional linear change of parameter. Explicitly, replacing $t=u/(a+b)$ by $v/(a+b)$ in $(s-t)/(st+s-1)$ on the first pencil gives $\kappa/(\kappa+1)$, as follows by substitution. This proves preservation.

There is a stronger rigidity on returning to positive rooms. Suppose $r/d>0$ is fixed and reduced, and $p>(r+d)\max(r,d)$. Assume its residue gives a nonzero label different from $\pm1$. A positive solution with the unordered label of $r/d$ must itself have opening ratio $r/d$, after reordering. Indeed, exchange histories and openings so that $a/(p-w)\equiv r/d\bmod p$. Then

$$
i=(da+rw)/p,\qquad j=(rb-dw)/p
$$

are integers with $0<i<d+r,\ -d<j<r$. Substituting in $ab=w(p-w)$ gives

$$
ij p+(di-rj-rd)w=0.
$$

Since $0<w<p$, $p\mid di-rj-rd$. The strict bounds on $i,j$ put this last integer between $-r(r+d)$ and $d(r+d)$, so it vanishes. Now $j=0,\ i=r$, and $a/(p-w)=r/d$ exactly. For example, no path of these primitive conic moves from any of the six signed starting ratios can reach any of the six positive solutions at 14,753. Each starting ratio fails there by an exhaustive independent search. A move through an imprimitive signed solution need not preserve the label.

There is a short exact test for each parameter $k/l$ of these additional conics. At a positive seating, swapping both opening rooms sends $\kappa$ to $-\kappa/(\kappa+1)$, by the rational room formulas. Interchanging the histories preserves $\kappa$. If both original opening ratios have height at least $\sqrt p$, both swapped ratios have smaller height by the [product bound](#classifying-positive-solutions-at-a-single-prime). Thus, after possibly exchanging histories, at least one of these two parameters admits a first ratio $s$ of height below $\sqrt p$. For each parameter take both roots of the population quadratic in $s$ modulo $p$, recover the unique small positive fraction at each root if it exists, and form $t=l(1-s)/(ks+l)$ over the rationals. Test the resulting two ratios by the integer room equations. The derivation above excludes vanishing leading coefficient or denominator modulo $p$ for a valid positive pair at $p>5$. Conversely, each pair obtained with the transformed parameter can be swapped back to the stated parameter. The [implementation](../verification/prime_labels.py) agreed with complete room enumerations in 18,765 parameter/prime comparisons at 158 primes.

## Which algebraic changes can move a seating?

**Theorem.** On the affine surface of the two reversal equations at a fixed nonzero total, every polynomial change of coordinates with a polynomial inverse simply exchanges the histories or swaps their two opening rooms, in any combination. These give all eight possibilities, even over the complex numbers. In particular an invertible polynomial change valid on the whole surface preserves the signs of the room sizes up to permutation.

To see this, rescale the total to one, then introduce homogeneous coordinates $[c:w:x:y:n]$, with $x=a-b$ and $y=u-v$. The projective closure $S$ is the intersection of

$$
 Q_1=(n-c)^2-4w(n-w)-x^2=0,\qquad
 Q_2=(n-w)^2-4c(n-c)-y^2=0 .
$$

Let $E$ be its section $n=0$. For the pencil $\alpha Q_1+\beta Q_2$, the determinants of the symmetric matrices on the whole space and on this hyperplane are respectively

$$
-4\alpha\beta(\alpha+\beta)(\alpha^2+3\alpha\beta+\beta^2),\qquad
\alpha\beta(\alpha+4\beta)(4\alpha+\beta).
$$

Both have distinct projective roots. Diagonalizing the pencil relative to a nonsingular member gives smooth complete intersections $S$ and $E$. Adjunction makes $S$ a del Pezzo surface with hyperplane class $-K_S$ and $E$ a genus-one curve. An automorphism of $S\setminus E$ extends to an automorphism of $S$ preserving $E$. Indeed, resolve the map and its inverse by a common smooth surface. The strict transform of $E$ has genus one, so neither birational morphism can contract it. Every other boundary component is exceptional for both projections, since the projections agree through the given isomorphism on the affine complements. The second projection is constant on the connected exceptional fibers of the first and descends to $S$. The same reasoning gives the inverse. [Factorization of birational maps of smooth surfaces](https://stacks.math.columbia.edu/tag/0C5Q)

Preserving the anticanonical class makes the extension projectively linear in these coordinates. It acts on the pencil of quadrics through $S$, preserving both displayed root sets because it also preserves the hyperplane spanned by $E$. Their intersection is $\{0,\infty\}$ in $t=\alpha/\beta$. Thus the action is $t\mapsto h t$ or $h/t$, and preserving $\{-4,-1/4\}$ forces $h=1$. Exchanging the histories realizes $t\mapsto1/t$. After composing with it if necessary, the map acts trivially on the pencil.

The vertices of its five singular quadrics form a simultaneous diagonal basis. In this basis a projective linear map acting trivially on the pencil changes only signs, up to an overall scalar. Indeed it fixes all five vertex lines and preserves a nonsingular diagonal member up to a scalar. Only two vertices lie in $n=0$, the $x$- and $y$-axis points. At each of the other three singular parameters the restricted determinant is nonzero, so its vertex lies outside the hyperplane. The three signs there must agree to preserve the linear form $n$ up to a scalar. The other two signs independently change $x=a-b$ and $y=u-v$. These are exactly the two room swaps. [Skorobogatov, *Del Pezzo surfaces of degree 4*, §2.1](https://www.ma.imperial.ac.uk/~anskor/DP4.PDF)

**Allowing the total to change.** The full projective symmetry group of $S$ over $\mathbb Q$ has sixteen elements. In addition to the eight room permutations, just one more generator is needed. Writing $C=c+w$, it sends the histories to

$$
 (a-C,b-C,-w),\qquad (u-C,v-C,-c),
 \qquad n'=n-3C .
$$

Substitution in $Q_1,Q_2$ verifies this involution. To check completeness, a rational action on the pencil permutes its three rational singular parameters $0,-1,\infty$ and the two roots of $t^2+3t+1$. Of the six fractional linear transformations permuting that triple, just $t$ and $1/t$ preserve the quadratic pair. In the diagonal basis the rational sign changes must give the same sign to the two conjugate vertex lines. The three rational vertices preclude a Galois action that reverses all five signs at once. Thus at most eight projective sign changes are defined over $\mathbb Q$, and adjoining the history exchange gives at most sixteen. The displayed involution moves $n=0$, so the bound is attained.

This also tests a possible way of using the [twelve-multiples theorem](../handshake-slips.pdf#page=5). No projective symmetry can turn a primitive solution on a higher multiple of a prime $p>3$ into an unequal-slip positive seating on exactly $p$. The extra involution and all eight permutations preserve the integer room lattice and its gcd. If $p\mid n$ and $n'=\pm p$, then $p\mid C$. At a positive endpoint with total $p$, its final rooms would sum to a multiple of $p$, hence precisely $p$. Their final slip counts would then agree. The same argument applies after any of the room permutations.

**Allowing rational inverses.** There is also a restriction on birational changes defined over $\mathbb Q$ that carry the boundary curve $E$ onto itself. On $E$, every such change acts on $\lambda=s-1/s$ in one of the four ways

$$
 \lambda\longmapsto\lambda,\qquad\lambda^{-1},\qquad-\lambda,\qquad-\lambda^{-1}.
$$

Indeed, in the two slope coordinates the boundary has equation $st=(1-s^2)(1-t^2)$. Its eight automorphisms from the room swaps and the exchange of histories act by $s\mapsto-1/s$, $t\mapsto-1/t$, and $(s,t)\mapsto(t,s)$. The extra simultaneous negation $(s,t)\mapsto(-s,-t)$ preserves the equation and sends $\lambda$ to $-\lambda$. It commutes with the eight and is outside that group. These sixteen exhaust the rational automorphisms of the smooth boundary. With a rational origin, each is a translation by a rational point followed by an automorphism fixing the origin. The [rank and torsion calculation](#exactly-three-ratios-cover-the-modular-test) gives eight rational points, and $j=241^3/225$ gives just the two origin-preserving automorphisms. A birational map preserving $E$ induces an automorphism of its smooth projective model, which proves the assertion.

Consequently, starting from any finite set of fixed rational opening ratios, even arbitrarily many of these rational changes interspersed with conic moves cannot reach a positive seating at a positive proportion of primes, provided each change specializes to its boundary action at the point where it is used. Indeed the possible labels remain the original labels up to sign and inversion. The opposite sign of $s-1/s$ is the label of the positive ratio $1/s$. The [rigidity for positive seatings](#why-moving-along-conics-can-preserve-the-obstruction) forces any positive endpoint at a sufficiently large prime to use one of the original ratios or its reciprocal. The [finite-ratio obstruction](#why-a-finite-list-of-room-ratios-cannot-cover-the-primes) applies. At 121,918,879, for instance, every positive seating needs ratio height at least 111, whereas the signed constructions start at height at most four. A transformation with a base point at the reduction of the chosen seating can fall outside this argument.

## Prescribing the boundary points with one extra prime factor

**Theorem.** Choose any finite set of distinct primes $p>5$, with product $P$. At each prime choose an unordered label $\{\lambda,\lambda^{-1}\}$, with $\lambda\ne0,\pm1$, for which both opening-ratio quadratics have roots modulo $p$. There are $\gg X/\log X$ primes $q\le X$ such that a **single primitive positive seating at $Pq$** realizes every one of the chosen labels at its specified prime. The implied constant can depend on all the choices. Even a label ruled out at the exact population $p$ by the preceding height argument can be prescribed here.

Choose roots $s_p,t_p$ of $s-1/s=\lambda,\ t-1/t=\lambda^{-1}$. Exchange the two locally if necessary so that $t_p$ is a simple root. Both quadratics could have a double root only if $16=1\bmod p$. By the Chinese remainder theorem take a positive multiple $r$ of six with $r=s_p/(1-s_p)\bmod p$ at every specified prime, and put $d=r+1$. The denominators are units because all chosen labels are nonzero. Then $r/d=s_p\bmod p$. Set $A=d^2-r^2,\ B=rd,\ \Delta=B^2+4A^2$. Every selected $p$ is prime to $A\Delta$, since $s_p\ne\pm1$ and the two roots of $At^2+Bt-A=0\bmod p$ are distinct.

Use the [real quadratic field construction](#successful-primes-in-every-arithmetic-progression), with $\omega=(-B+\sqrt\Delta)/2$, $I_0=A\mathbb Z+\omega\mathbb Z$, its extended ideal $I$ of norm $A$, and the order index $f$. We have $fI\subset I_0$ and $\gcd(f,AP)=1$. Each selected prime splits. Take its degree-one prime ideal $\mathfrak p$ with $\omega=-A/t_p\bmod\mathfrak p$, and put $J=I\prod_{p\mid P}\mathfrak p$, of norm $AP$.

Apply the prime ideal theorem for elements of $J$, in the class $PA\bmod fJ$. This class is admissible since $PA\in J$ and is a unit at every prime above $f$. Every element in the class lies in $I_0$, so write it as $\alpha=Ay+\omega x$. Choose a bounded open sector where $x/y$ is small and positive, $y>0$, the rooms are positive, and their two slips differ. Scale the sector as in the cited argument. The theorem gives $\gg X/\log X$ distinct degree-one prime norms $q\le X$ with $(\alpha)J^{-1}$ prime and positive $N(\alpha)=APq$. Discard the finitely many $q\mid P$. The raw total is then $F(x,y)=Pq$. Its squarefreeness forces $\gcd(x,y)=1$. At each $p\mid P$, membership in $\mathfrak p$ gives $x=t_p y\bmod p$, and coprimality makes $y$ a unit there. [Kai, Theorem 3.1.1](https://arxiv.org/pdf/2209.11816#page=10)

No selected $p$ divides all six rooms. Otherwise the two raw room forms $H,K$ would both vanish there, giving $1-s_p^2-t_p=1-s_p-t_p^2=0$. Subtraction gives $s_p=t_p$ or $s_p+t_p=1$. The first would force $\lambda^2=1$ and the second would force $s_p=0$ or $1$. This also ensures that the final rooms are units there, by the two slope identities. A common factor at $q$ is excluded for all sufficiently large $q$ by the [fixed bound on the gcd](../handshake-slips.pdf#page=10). Thus the seating is primitive and realizes all the required labels.

For example, at total 13 the label $5\bmod13$ is excluded because $5^2=-1\bmod13$. At $13\cdot41=533$, the histories $(206,242,85)$ and $(140,272,121)$ have exactly this label, $85/121=5\bmod13$. The prime ideal theorem supplies the additional prime $q$. Resolving the cutoff requires controlling the exact population with that factor absent.

**How large a multiplier can a chosen label require?** Fix $\delta>0$. Among all pairs consisting of a prime $X<p\le2X$ and an admissible unordered label there, the fraction realized at any of the totals $p,2p,\ldots,\lfloor M\rfloor p$ is $O((\log X)^{-\delta})$ for

$$
                         M=X/(\log X)^{5+\delta}.
$$

Here an admissible label means one that satisfies the modular conditions in the theorem. Its final rooms must be units modulo $p$. Thus, although the six ratios in the [twelve-multiples theorem](../handshake-slips.pdf#page=5) supply *some* admissible label on one of the first twelve multiples of every prime above 19, almost every prescribed label requires a much larger multiplier. For these ratios $\lambda$ is one of $\pm3/2,\pm5/6,\pm7/12$, up to inversion, so it is nonzero and different from $\pm1\bmod p$ for $p>19$. A second consequence of the same counting argument is that the mean number of distinct reversible slip pairs at a prime $X<p\le2X$ is $O((\log X)^5)$.

To prove these bounds, count primitive positive room vectors up to total $B$. Each ordered vector gives a rational point of projective height at most $B$ on the quartic del Pezzo surface $S$ above. Conversely its projective point determines the primitive vector. The surface contains rational conics of fixed opening ratio. Its rational Picard rank is five. Indeed its slope model is the blowup of $\mathbb P^1\times\mathbb P^1$ at two rational points and a conjugate pair. The independent gradients at the four [base points](#why-finitely-many-algebraic-curves-cannot-settle-the-cutoff) resolve the room map, and the birational morphism to smooth $S$ is an isomorphism since both surfaces have canonical self-intersection four. The two rulings and the three Galois orbits of exceptional curves give the rank. No rational line carries a positive distinct-slip seating, and a line defined only over an extension can supply a rational point only at its intersection with a distinct conjugate. Applying the upper bound of Browning and Sofos off the lines gives $O(B(\log B)^4)$ primitive positive ordered vectors. [Browning and Sofos, *Counting rational points on quartic del Pezzo surfaces with a rational conic*, Theorem 1.1](https://arxiv.org/pdf/1609.09057#page=2)

For each $p$, Hasse's bound gives $p+O(\sqrt p)$ points on the smooth boundary curve. Removing zero, infinite and equal-slip labels removes only a bounded number of points. Each unordered label accounts for at most eight boundary points, so there are $\gg X^2/\log X$ admissible prime/label pairs over the interval. Any label realized at a multiple $mp\le 2MX$ is realized by a primitive seating in the same range. In fact a common divisor must be prime to $p$ because the final rooms are units, and dividing it out still leaves a multiple of $p$ with the same label. Such a primitive total can have at most two prime divisors from $(X,2X]$ for large $X$, and its room vector specifies one unordered label at each. The number of realized pairs is therefore $O(MX(\log X)^4)$. Division proves the claim. For the mean number of slip pairs, apply the same projective upper bound at $B=2X$ and divide by the number of primes in the interval.

## Testing the integral Brauer–Manin obstruction

**Proposition.** For every integer $n\ge2$, the full affine surface of room equations at total $n$ admits a Brauer–Manin orthogonal adelic point with positive, distinct-slip real rooms and primitive integral rooms at every finite prime. In particular this test succeeds at 6,971, where the positive integer problem fails. The Brauer group used here is that of the affine surface defined by the two equations, including configurations with a zero room.

The real surface $S(\mathbb R)\setminus E(\mathbb R)$ is path connected. Here are details in the slope coordinates. The [room parametrization](#why-finitely-many-algebraic-curves-cannot-settle-the-cutoff) gives a morphism to $S$ after blowing up its four simple base points on $\mathbb P^1\times\mathbb P^1$. Indeed the two independent linear terms at each base point remove the indeterminacy in one blowup. The morphism is proper and birational. The section $n=0$ pulls back to the strict transform of $st=(1-s^2)(1-t^2)$, since this curve is smooth at all four base points and each base factor cancels just once.

For every real $s$, including infinity, the boundary equation has two distinct roots on the $t$-circle. Its homogeneous discriminant is $(rd)^2+4(d^2-r^2)^2>0$. The complement in the real torus projects onto the $s$-circle with two open arcs in every fiber, locally a product. It has at most two components. If it has two, the arcs on either side of any boundary point belong to different components, as each arc component of a fiber can be transported along any base path. Blowing up the real base point $(0,1)$ joins the two sides. In local coordinates with boundary $v=0$, the blowup chart $(u,v)=(h v,v)$ contains the path $h=0$ crossing from $v<0$ to $v>0$ through the exceptional curve, away from the strict transform. Each remaining real blowup on the boundary likewise attaches an exceptional line minus a point to the closure of this connected complement. The blown-up complement is path connected and maps onto the real affine surface. For the surjectivity on real points one can also use factorization of this birational morphism between smooth real surfaces into point blowups. Smooth real centers have nonempty real exceptional fibers. [Surface factorization](https://stacks.math.columbia.edu/tag/0C5Q)

At every finite place use the same [primitive signed integer solution](#an-exact-prime-total-with-signed-rooms) at $n$. For a prime $p>19$ the construction of linear size there also makes all rooms nonzero modulo $p$. Indeed $s$ is a nonzero unit, $\lambda=s-1/s\ne0\bmod p$, and divisibility of $w$ by $p$ would force divisibility of every room by the two slope identities and primitivity. At the real place use the two positive histories on 18 guests scaled by $n/18$. On the real surface each Brauer class has constant evaluation on a connected component. Replacing the signed real point by the positive one therefore leaves the pairing with every class unchanged. The original diagonal rational point is orthogonal by global reciprocity. Jahnel and Schindler study these obstructions for other affine surfaces cut out by two quadrics. [Poonen, *Rational Points on Varieties*, §8.2](https://math.mit.edu/~poonen/papers/Qpoints.pdf) · [Jahnel and Schindler, *On integral points on degree four del Pezzo surfaces*](https://arxiv.org/abs/1602.03118)

## The exact dependence of two ratios

Write $A_0=d^2-r^2,\ B_0=rd,\ D=B_0^2+4A_0^2,\ F=A_0(y^2-x^2)-B_0xy$, with $r,d$ coprime. The identities

$$
\begin{aligned}
D&=[2(r^2+d^2)]^2-15r^2d^2,\\
D&=(3d^2-2r^2)^2-5d^2 A_0,\\
4A_0F&=(2A_0y-B_0x)^2-Dx^2
\end{aligned}
$$

give both the set of possible odd ramified primes and their required character signs. For $\ell>5$ dividing $D$, the numbers $A_0,B_0,d$ are units. Both $-1$ and $15$ are squares modulo $\ell$. Conversely the four ratios $r/d=(\pm\sqrt{-1}\pm\sqrt{15})/4$ are exactly the four roots when these two numbers are squares. Thus the root count is four in the classes $1,17,49,53\bmod60$ and zero in the other reduced classes. Three never divides $D$.

If $F=\pm gp$ with $\ell\nmid gp$, the last two identities give $(gp/\ell)=(5/\ell)=(\ell/5)$, where the parentheses denote Legendre symbols. Both choices of sign give the same character since $(-1/\ell)=1$. The [content formula](../handshake-slips.pdf#page=10) shows that $\ell>5$ dividing $D$ cannot divide the content $g$. In particular, if $r^2+rd-d^2=0\bmod\ell$, then $A_0=B_0\bmod\ell$ and $D=5B_0^2\bmod\ell$. At an exact positive prime seating $p>5$, $p\mid D$ would make the two opening slopes of the opposite history coincide modulo $p$. Their rooms would then coincide as integers, contrary to [distinctness](../handshake-slips.pdf#page=18).

For the odd squarefree discriminants in the prime-density argument, its [inequality (1)](../handshake-slips.pdf#page=16) is an **equality** for content one. If $G=\gcd(D_i,D_j)$, the common narrow Hilbert class field intersection is precisely $\mathbb Q(\sqrt\ell:\ell\mid G)$. The upper bound on the degree is proved in (1). For the reverse inclusion, each $\ell\mid D_i$ is $1\bmod4$, including 5. The biquadratic discriminant formula gives relative discriminant one for $K_i(\sqrt\ell)/K_i$ since $D_i=\ell(D_i/\ell)$ is a product of coprime fundamental discriminants. If $D_i=\ell$, the inclusion is immediate. The same holds for $j$. The prescribed ideal classes $I_i^{-1}, I_j^{-1}$ agree on the intersection. At $\sqrt\ell$ their signs are the characters of their norms $A_{0,i},A_{0,j}$ modulo $\ell$, and both equal $(5/\ell)$ for $\ell>5$. For $\ell=5$, $r^2=-d^2\bmod5$ gives the common sign $(2/5)=-1$. The angular measures multiply as in (1), so the joint mean is $\mu_i\mu_j 2^{\omega(G)}$. With contents prime to both discriminants each sign additionally acquires the character of its content. Incompatible signs give joint mean zero. [Global reciprocity](https://www.jmilne.org/math/CourseNotes/CFTc.pdf)

For example, the ratios $9/29$ and $11/43$ have discriminants $17\cdot181\cdot773$ and $5\cdot17\cdot257\cdot557$. At content one they both require $p$ to be a quadratic nonsquare modulo 17. Their joint mean equals twice the product of their individual means.

## Isolating the window itself

Here the window is $\sqrt p<x\le 1.1\sqrt p$ for $x^2-Dy^2=p$.

**Fixed-cap theorem.** Fix any integer $H\ge2$. A positive proportion of primes have a positive integral solution of $x^2-Dy^2=p$ for **every nonsquare $D\le H$**, and still have **no** solution anywhere in the specified window for any $D\le H$.

For a squarefree $s>1$ let $K_s=\mathbb Q(\sqrt s)$. Write $\ell_s$ for the logarithm of its least totally positive unit greater than one. A totally positive generator $\alpha$ of norm $p$ has angle $t=\log(\alpha/\sqrt p)$ modulo $\ell_s$. Its rational coefficient is $\sqrt p\cosh t$. Conjugation negates the angle. Thus a real place in the window requires

$$
 0<\operatorname{dist}(t,\ell_s\mathbb Z)\le\theta,\qquad
 \theta=\operatorname{arcosh}(11/10).
$$

The least totally positive unit has integral trace at least 3, so $\ell_s\ge\operatorname{arcosh}(3/2)>2\theta$. There is an open complementary interval for every field.

To arrange all the integral representations, put $M=\operatorname{lcm}(1,\ldots,H)$. Take a finite Galois extension $L/\mathbb Q$ containing the narrow ray class fields of all the $K_s$, $s\le H$, of modulus $2M$ and both real places. A rational prime splitting completely in $L$ has a totally positive generator $\alpha\equiv1\bmod 2M\mathcal O_{K_s}$ at either prime above it in each field. Such an element is $x+b\sqrt s$ with integers $x,b$ and $M\mid b$, including when the maximal order has half-integral coefficients. After conjugating to make $b>0$, this gives a positive solution for each $D=s k^2\le H$. [Milne, class fields of ray class groups](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=14)

Conditional on this complete splitting, the ordinary angles for the distinct squarefree $s$ are jointly uniform on their circles, in the sense of averaging over the degree-one prime ideals of $L$. To see this, extend each character $e^{2\pi i n_s t/\ell_s}$ of totally positive principal ideals to the ideal group of $K_s$, using that the narrow class group is finite and roots exist on the unit circle. Pull back by the ideal norms $N_{L/K_s}$. A product with any $n_s\ne0$ cannot be a norm power. Positive rational integers first force the norm-power exponent to vanish. On the principal ideal of $a=n+\sqrt s$ for large $n$, its norm to the chosen $K_s$ is $a^{[L:K_s]}$; its norm to every other $K_{s'}$ is a totally positive rational integer. The resulting angle at $s$ tends to zero through nonzero values and the character cannot be identically one. The fixed-field Hecke prime ideal theorem and the Fourier criterion for equidistribution now give the joint assertion. Higher-degree prime ideals contribute density zero. Rational split primes have $[L:\mathbb Q]$ primes above them and the window test is invariant under the possible sign changes. [Kai, Hecke prime ideal theorem, §2.3](https://arxiv.org/pdf/2209.11816#page=9)

It follows that the primes splitting completely in $L$ and missing **all** these windows have density

$$
 \frac1{[L:\mathbb Q]}\prod_{\substack{1<s\le H\\s\ {\rm squarefree}}}
                 \left(1-\frac{2\theta}{\ell_s}\right)>0.
$$

Avoidance in the maximal order excludes every integral solution for all square multiples of the same $s$. Square $D$ have already been excluded at large $p$. This proves the fixed-cap theorem.
