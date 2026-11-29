# How far can the same three quadratic fields take the handshake problem?

Research draft, November 28–29, 2026. The proof and the numerical constants await independent review.

Every opening room ratio $s=r/d$, written in lowest terms, gives a discriminant

$$
              \Delta=(rd)^2+4(d^2-r^2)^2.
$$

The squarefree part of $\Delta$ determines a quadratic field. The ratios $1/2,2/3,3/4$ give the fields with squarefree parts $10,34,85$. For every prime $p>17$, at least one of those three fields splits at $p$, since $10\cdot34\cdot85$ is a square. Each field also supplies infinitely many other rational opening ratios. One might therefore try every ratio in these three fields at the chosen prime. [Modular covering theorem](background.md#exactly-three-ratios-cover-the-modular-test)

**Theorem.** A set of primes of lower relative density at least $1/20$ admits a handshake reversal and has the following property. In **every** reversal at one of these primes, each of the four choices of opening room ratio gives a field outside $\mathbb Q(\sqrt{10}),\mathbb Q(\sqrt{34}),\mathbb Q(\sqrt{85})$. Here relative density uses all primes as the denominator.

Earlier work rules out any fixed finite list of ratios. Here each field contains an infinite list, and all three lists are allowed simultaneously. The argument uses ordinary prime equidistribution in fixed number fields. Its conclusion concerns a positive proportion of the primes. The question of a reversal for every prime above 6,971 stays open.

In the complete census for $6971<p\le10^7$, **364,809 of 663,683 primes** (54.97%) have no reversal using any of the three fields. All 663,683 primes do have a reversal. The six initial ratios already serve 283,141 primes. Allowing all ratios from those fields adds 15,733 primes. The check examined all four openings in each of 18,692,540 pairs in this range, using integer square tests on the discriminants. At 7,219 an added ratio helps for the first time in this range. In the progressions (4) below, 67,578 of 82,834 primes miss all three fields. [Reproduce the census](../verification/fixed_field_census.py)

## Ratios belonging to one field

For a positive squarefree $k>1$, let $\mathcal R_k$ contain the reduced positive ratios with squarefree part $k$. Writing $s=r/d$, the equation is $z^2=k(4s^4-7s^2+4)$ for rational $z$. The point

$$
       (X,Y)=(4ks^2,4ksz)
       \quad\hbox{lies on}\quad
       E_k:\ Y^2=X(X^2-7kX+16k^2).
$$

Conversely, a point with $X/(4k)$ a positive rational square recovers $s$. Translation by $(0,0)$ replaces $s$ by $1/s$. For fixed $k$, the number of such ratios of height $h=\max(r,d)\le H$ is

$$
                  O_k((1+\log H)^{\operatorname{rank}(E_k)/2}).
$$

Indeed the logarithmic height of $X$ is at most $2\log H+O_k(1)$. The canonical height differs from half this height by a bounded amount. On the free abelian group of rational points it is a positive definite quadratic form, so counting points in an ellipsoid gives the estimate. The three curves have ranks $1,2,1$, respectively. In particular adding ratios of larger height continues to introduce new possibilities. [Cremona's elliptic curve data](https://github.com/JohnCremona/ecdata)

## Controlling all the ratios in a field at once

We need to justify using prime densities for an infinite list. For each fixed $k$ and every $\epsilon>0$, the upper relative prime density of hits from ratios in $\mathcal R_k$ with $h>H$ is

$$
                            O_{k,\epsilon}(H^{-2+\epsilon}).
\tag{1}
$$

Here and below a hit means that the ratio occurs among the opening choices in a positive reversal with distinct slips. We give the proof since summing the individual densities alone would leave a gap.

**A lattice for each possible content.** Fix $r,d$, put $A=d^2-r^2,\ B=rd$, and let $x/y$ be the other reduced direction in the room parametrization. Every hit at $p$ satisfies

$$
    |F(x,y)|=gp,\qquad F(x,y)=A(y^2-x^2)-Bxy,\qquad
    g\mid T=|r(d-r)(r^2+rd-d^2)|,\qquad d^2x\equiv Ay\pmod g.
$$

We always have $(d,g)=1$. The congruence is a lattice of determinant $g$. Take $c\equiv Ad^{-2}\bmod g$ with $0\le c<g$, also for $g=1$ where $c=0$. The substitution $x=cy+gz$ makes $Q(z,y)=F(cy+gz,y)/g$ an integral binary quadratic form **of the same discriminant $\Delta$**. For integrality use $d^4F(c,1)\equiv-A r(r-d)(r^2+rd-d^2)\equiv0\bmod g$. The change of variables multiplies the discriminant by $g^2$, and division by $g$ cancels this factor. [Room and content formulas](../handshake-slips.pdf#page=10)

**Size of a sector.** Take $U,V=(2Ay-(B\pm\sqrt{\Delta})x)/(2\sqrt{|A|})$. Then $|UV|=|F|$ and the absolute Jacobian of $(x,y)\mapsto(U,V)$ is $\sqrt{\Delta}$. Write $\theta=\tfrac12\log|U/V|$. Positivity selects at most two slope intervals, ignoring the finitely many equal-slip directions. Their endpoints are among $0,1,d/(d+r),(d-r)/r$, with positive denominators and height at most $2h$. At a rational endpoint $F\ne0$ since $\Delta$ is nonsquare. In the interior, $F=0$ with all raw rooms of one sign would force all rooms to vanish. In particular $Ay-d^2x=0$, a rational slope. Thus there is no pole or zero of $U/V$ in those intervals. The function $\theta$ is monotone on each. At an endpoint the absolute numerators $2Ay-(B\pm\sqrt{\Delta})x$ are at most $11h^3$ and their product has absolute value $4|AF|\ge4$. We obtain $|\theta|\le\log(11h^3)$ throughout and total angular length $L_s\le4\log(11h^3)$. The inequalities remain valid when a slope with equal slips is removed. [Explicit positivity intervals](../verification/prime_multiples.py)

For $p\le 2X$, divide the sectors into $O(\log(2h))$ bins of angular length at most one. In each bin $|UV|\le 2gX$ places all points in a rectangle of area $O(gX)$ with a vertex at zero, within one quadrant. Two successive distinct primitive directions and the origin span a triangle of area at least $g\sqrt{\Delta}/2$ because the two original integer vectors lie in the determinant-$g$ lattice. These triangles have disjoint interiors in the rectangle. After summing over $g\mid T$ and angle bins, the number of primitive pairs for all positive populations at most $2X$ on this ratio is

$$
                    O_\epsilon\!\left(h^\epsilon(1+X/h^2)\right).
\tag{2}
$$

We used $\sqrt{\Delta}\ge\sqrt{15}\,h^2/4$, obtained by minimizing $4z^2-7z+4$ for $0\le z\le1$, and the divisor bound for $T\le2h^4$. All opening ratios at $p\le2X$ have $h<2X$. For $h>(\log X)^2$, sum (2) using the elliptic-curve height count. The sum of the first terms is $O_{k,\epsilon}(X^{2\epsilon})$. In dyadic height ranges the sum of $h^{-2+\epsilon}$ for $h>J$ is $O_{k,\epsilon}(J^{-2+2\epsilon})$. Taking $J=(\log X)^2$ and small $\epsilon$ gives $o_k(X/\log X)$.

**Prime values for smaller heights.** For $h\le(\log X)^2$, the rectangle pulled back to the $(z,y)$ plane has area $V\ll X/h^2$ and perimeter $O(\sqrt X(\log X)^C)$ with an absolute $C$. This follows from the displayed linear maps, $g\le2h^4$, and the polynomial bounds on $e^{|\theta|}$. If $\ell>2$ splits in $\mathbb Q(\sqrt{k})$ and $\ell\nmid\Delta$, the equation $Q=0\bmod\ell$ consists of two distinct lines. Its density modulo $\ell$ is $\delta_\ell=(2\ell-1)/\ell^2$. For a squarefree product $t$ of these primes, counting points in residue classes modulo $t$ gives

$$
   \#\{(z,y)\text{ in the parallelogram}:t\mid Q(z,y)\}
       =V\prod_{\ell\mid t}\delta_\ell+
           O\!\left(2^{\omega(t)}(\sqrt X(\log X)^C+t)\right).
$$

Indeed there are at most $2^{\omega(t)}t$ residue classes. Each contributes its area term with error $O(1+\mathrm{perimeter}/t)$, by counting along the boundary of the scaled parallelogram.

Use Selberg's upper-bound sieve with weights supported on $d\le Z=X^{1/20}$. The main term is at most $V/G(Z)$, where $G(Z)$ is the sum over squarefree $d\le Z$ supported on the good primes of $\prod_{\ell\mid d}\delta_\ell/(1-\delta_\ell)$. The weights have absolute value at most one. The sum of the displayed errors for $[d,e]$, $d,e\le Z$, is $O(X^{2/3})$ for large $X$. A hit with $X<p\le2X$ survives this sieve. [Selberg diagonalization and the optimal weights](https://kskedlaya.org/ant/chap-selberg.html)

For completeness, $G(Z)\gg_{k,\epsilon}h^{-\epsilon}\log Z$ uniformly here. Expand the full positive product over good primes $\ell\le Z^{1/10}$, with local factor $(1-\delta_\ell)^{-1}$. If a squarefree divisor is sampled with probability proportional to its weight, the chance that $\ell$ occurs is $\delta_\ell$. The mean of $\log d$ is at most $2\sum_{\ell\le Z^{1/10}}\log\ell/\ell=(1/5+o(1))\log Z$, with the sum now over all primes. At least half the weight has $d\le Z$. The full product over split primes is $\asymp_k\log Z$ by Mertens' theorem in fixed progressions, since $1-\delta_\ell=(1-1/\ell)^2$. Removing divisors of $\Delta$ loses at most $\prod_{\ell\mid\Delta}(1-1/\ell)^{-2}\ll_\epsilon h^\epsilon$.

Summing over $g\mid T$ and bins now gives $O_{k,\epsilon}(Xh^{-2+\epsilon}/\log X)$ plus $X^{2/3}(\log X)^{O(1)}$ for a ratio in the small-height range. Sum over $H<h\le(\log X)^2$ using the height count, add the large-height estimate and sum dyadically over $X$. Relabelling $\epsilon$ proves (1).

## The density cost of an individual ratio

Write $\Delta=D_K f^2$, with $D_K$ the fundamental discriminant of $K=\mathbb Q(\sqrt{k})$, and $\chi_K$ its quadratic character. Write $h_K^+$ for the narrow class number and $P_K$ for the logarithm of the least totally positive unit larger than one in the chosen real embedding. An upper bound for the relative prime density from a single ratio is

$$
       U(s)=\frac{4\,\tau(T)L_s}
       {h_K^+ P_K\, f\prod_{\ell\mid f}(1-\chi_K(\ell)/\ell)} .
\tag{3}
$$

To see this, fix $g$. Apart from finitely many prime values, a form $Q$ that represents a prime up to sign is primitive. At a prime outside the discriminant, primitive representations by a fixed proper form class of discriminant $\Delta$ correspond to prime ideals in one narrow class of the quadratic order of conductor $f$. In the inverse ideal convention this is the inverse class. For example, writing the norm as $N(\alpha)/a$ on the ideal of a form with positive leading coefficient $a$, a representation of $p$ gives the integral prime ideal $(\alpha)/I$ of norm $p$. Forms of negative sign can be replaced by their negatives. Multiplication by positive units identifies angles modulo $P_f$, the logarithm of the least totally positive unit of the order. The angle of $\alpha$ differs from $\theta$ by a constant and possibly a sign. The degree-one prime ideals in the specified class have uniform angle on this circle. This follows from the prime element theorem in narrow ray classes of $K$, pushing forward from any common ray modulus divisible by $f$. There are asymptotically $\mathrm{Li}(X)$ degree-one prime ideals in total. Counting them bounds the count of rational primes with a witness. Allowing both signs and both embeddings gives the conservative factor four in (3). [Mitsui's theorem with congruence and angular conditions, Kai, Theorem 3.1.1](https://arxiv.org/pdf/2209.11816#page=10)

The narrow order class number and its unit period satisfy $h_f^+P_f=h_K^+P_K f\prod_{\ell\mid f}(1-\chi_K(\ell)/\ell)$. Indeed the order class number formula has the factor $[{\cal O}_K^{\times,+}:{\cal O}_f^{\times,+}]^{-1}$, which cancels the same index in the unit period. The finite local factor counts the units of ${\cal O}_K/f{\cal O}_K$ modulo the rational units $(\mathbb Z/f\mathbb Z)^\times$. This proves (3). In particular, sums of (3) over finite lists give upper density bounds without independence assumptions. Estimate (1) lets such bounds pass to an infinite list, by first taking a finite height cutoff and then letting it increase.

## Where only the field of $\sqrt{10}$ can help

Restrict to primes satisfying

$$
                (2/p)=(5/p)=1,\qquad (17/p)=-1 .
\tag{4}
$$

Their relative density is $1/8$ by the prime number theorem in progressions. The fields of $\sqrt{34}$ and $\sqrt{85}$ are inert there. For each fixed ratio in either of those fields, outside the finitely many prime divisors of its content bound and discriminant, a primitive solution $F(x,y)=\pm gp$ would give a nonzero zero of a nonsplit binary quadratic form modulo $p$. Thus those ratios supply no positive density in (4), even after allowing all of them, by (1).

The field $\mathbb Q(\sqrt{10})$ has narrow class number two and $P=\log(19+6\sqrt{10})>7/2$. For the class number, the Minkowski bound is $\sqrt{40}/2<4$. The ramified ideal over 2 and the ideals over 3 represent the same class since $2+\sqrt{10}$ has norm $-6$. That class is nonprincipal since $\pm2$ are nonsquares modulo 5. The least unit larger than one is $3+\sqrt{10}$, of norm $-1$, giving the stated positive period.

The ratio $1/2$ would require $3(y^2-x^2)-2xy=p$. Its odd values on primitive pairs are $3$ or $5\bmod8$, excluded by (4). For the reciprocal ratio $2$ the legal interval is $0<x/y<1/3$ and $3y^2+2xy-3x^2=gp$ with $g\mid10$. The element $\alpha=3y+(1+\sqrt{10})x$ is totally positive and has norm $3gp$. For $g=1$ this norm is impossible modulo 5. For $g=10$, $\alpha$ belongs to both ramified prime ideals over 2 and 5. Dividing by $\sqrt{10}$ gives an algebraic integer of norm $-3p$, again impossible modulo 5. For $g=2,5$, its ideal is a fixed ideal times one of the two primes above $p$. The fixed factors are $(3,1+\sqrt{10})$ and the unique prime ideal above $g$.

As $x/y$ traverses the legal interval, the angle of $\alpha$ covers length $L=\log((1+\sqrt{10})/3)<1/3$. Each of the two choices of $g$ covers at most the fraction $2L/P$ of (4), allowing both primes over $p$. Angular uniformity persists after specifying (4), since the norm residue selects a union of fixed ray classes, and the ordinary and narrow class groups here coincide. It follows that the two ratios $1/2,2$ miss a set in (4) of relative density at least $(1-4L/P)/8>13/168$ among all primes.

## All remaining ratios in the field of $\sqrt{10}$

On $E_{10}$ the free group has generator $P_0=(10,100)$ and the torsion is generated by $(0,0)$. These are the points $(-13,100),(-23,0)$ on Cremona's minimal model $4800\mathrm{b}1$, with $X_{\rm old}=X_{\rm min}+23$. The squareclass of $X$ is multiplicative under the elliptic-curve group law, with value $1600$ at $(0,0)$. This follows by intersecting a line with the cubic and taking the product of its three $X$-coordinates. It follows that the positive ratios are precisely the pair of reciprocal ratios for each positive odd multiple $nP_0$. [Cremona's generator table, record 4800 b 1](https://raw.githubusercontent.com/JohnCremona/ecdata/master/allgens/allgens.00000-09999)

| $n$ | One ratio | Order conductor $f$ | Two values of $\tau(T)$ |
|---:|---|---:|---|
| 1 | $1/2$ | 1 | 1, 4 |
| 3 | $83/74$ | 1,069 | 24, 24 |
| 5 | $134773/12986$ | 5,697,282,709 | 32, 128 |
| 7 | $9782806151/7752050542$ | 16,449,336,897,579,757,081 | 32, 256 |

For both $n=3$ ratios, $L_s<1$. This can be checked using rational bounds for $\sqrt{10}$ at the rational endpoints of the intervals. The product of the successive ratios of $|U/V|$, taking the larger of each quotient and its reciprocal, is $e^{2L_s}<7$ in both cases. Since $1069$ is prime, (3) bounds their combined density by $192/(7\cdot1068)$. For $n=5$, $f=17^2\cdot1433\cdot13757$, $L_s<160$ and the product over $\ell\mid f$ exceeds $9/10$. For $n=7$ the conductor factors as $40088957\cdot410320899533$ and $L_s<290$. The total bound (3) for these four ratios is less than $1/100000$. [Exact arithmetic for these bounds](../verification/fixed_field_bounds.py)

For all the remaining ratios a coarse upper bound suffices. We have $\tau(m)\le9m^{1/4}$, by maximizing $(j+1)\ell^{-j/4}$ for the six primes $\ell<16$ and multiplying their maxima, whose product is less than $8.45$. Also $\prod_{\ell\mid f}(1-\chi(\ell)/\ell)^{-1}\le4 f^{1/8}$, since $(1-1/\ell)^{-1}\le\ell^{1/8}$ for $\ell\ge7$. Substituting $f>h^2/7,\ T\le2h^4,\ L_s\le4\log(11h^3)$ into (3) gives

$$
                    U(s)\le1000\,\log(11h^3)\,h^{-3/4}.
$$

The $n=9$ ratio has height above $10^{16}$. For every odd $n\ge11$, its height is at least $\exp(0.36n^2)$. Here are explicit details of the latter bound. For $X=u/v\ge0$ in lowest terms put $H_X=\max(u,v)$. The doubling polynomials are $(u^2-1600v^2)^2$ and $4uv(u^2-70uv+1600v^2)$. Their maximum before reduction lies between $H_X^4/400$ and $1601^2H_X^4$. For the lower bound the first polynomial suffices for $u\le20v$ or $u\ge80v$. Between these bounds use $(u-35v)^2+375v^2$ in the second polynomial. The common factor divides the homogeneous resultant $R=2^{36}3^25^{14}$, by the resultant identities and $\gcd(u,v)=1$. Write $h_*(P)=\lim_j4^{-j}\log H_{X(2^jP)}$. Iterating the two bounds shows

$$
  \log H_X-\tfrac13\log(400R)\ \le\ h_*(P)\
             \le\ \log H_X+\tfrac13\log(1601^2).
$$

Direct doubling gives $H_{X(16P_0)}^3>2^{900}\,400R$, hence $h_*(P_0)>0.8$. This height equals twice the canonical height, so $h_*(nP_0)=n^2h_*(P_0)$. Since $H_X\le40h^2$, the asserted height estimate follows, also for the reciprocal which has the same height. For $n\ge11$ the bound on $U(s)$ is at most $1000(3+1.08n^2)e^{-0.27n^2}$, using monotonicity in $h$. Summing it over both reciprocal ratios and adding $n=9$ gives less than $1/100000$. For instance the successive terms for odd $n\ge11$ have ratio less than $1/1000$.

Removing all these hits from the previous lower bound leaves more than

$$
           \frac{13}{168}-\frac{192}{7\cdot1068}-\frac{2}{100000}>\frac1{20}.
$$

Finally, the earlier density-one theorem supplies reversals at all but a relative-density-zero set of primes. Intersecting with that set of successful primes proves the stated result. [Density-one theorem for prime populations](../handshake-slips.pdf#page=14)
