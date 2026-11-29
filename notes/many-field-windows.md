# Locally admissible positive histories in growing opening fields

Research draft, November 29, 2026. The [three-ratio identity](splitting-opening-triples.md) gives $H^{2/7-o(1)}$ distinct split opening square classes at every large prime $p$, including $H^\eta$ independent ones. In this note we use the representatives constructed there, from parameters $a\equiv b\equiv1\bmod 3\cdot2^{12}$. The following properties hold **separately at each** of those square classes. The proofs await independent review.

* Let $M\to\infty,\ M\le p/1000,\ H\le M^{1/40}$. There are at least $(M/H^{10})^{1-o(1)}$ different first histories and second final rooms, with opening gap $1\le a_1-b_1\le M$. They satisfy the first slip equation exactly, have distinct slips, and admit positive real opening rooms for the second history. At every one of these candidates the remaining discriminant is a square in $\mathbb Q_p$ and in every $\mathbb Q_\ell$ for primes $\ell\le (\log M)(\log\log\log M)/200$.
* In each nontrivial split square class one can also construct positive pairs of histories with the first slip exactly matched and the second error $mp$ of both signs, with $0<|m|\ll H^{5/2}p^{1/4}$, uniformly for $H=o(p^{1/14})$. Taking $H=p^{o(1)}$ gives $p^{1/4+o(1)}$ in a growing set of independent fields. This argument does not lower the exponent $1/4$.

In the first statement, $H=M^{1/40}$ already gives $M^{1/140-o(1)}$ different opening fields. The first-history count in each is at least $M^{3/4-o(1)}$. A local solution for the remaining slip need not have integral room sizes.

## Passing the square tests on a common candidate

For a chosen normalized ratio $\rho=r/d$ take the reduced direction $B/A=(d-r)/(d+r)$. It lies in the interior of $[1/20,1/5]$ and $A,B=O(H)$. The congruences on the base parameter give $\rho\equiv1\bmod16$ as a $2$-adic unit and $\rho\equiv1\bmod3$. Indeed all three maps at $t=1$ take value 1, and the nontrivial numerator and denominator pairs there have common value 16. Congruence modulo $2^{12}$ before division ensures the indicated congruence afterward. Thus $A$ is odd, $8\mid B,\ 3\mid B$, and $3\nmid A$.

Use the [Gaussian rotation](projected-seatings.md) with $m=A^2+B^2$, gap $0<z\le M$, $z$ odd, and $Az\equiv Bp\bmod m$. The resulting integer rooms $a_1,b_1,c,w$ obey $a_1b_1=w(p-w)$, and the second discriminant $D_2=(p-w)^2-4c(p-c)$ is positive with positive real roots. Since $m<p$ in the asserted range and $z<p$, the congruence

$$
                 4m^2D_2\equiv z^2Q(A,B)\pmod p,\qquad
 Q(A,B)=(A^2-B^2)^2+64A^2B^2
$$

gives a nonzero square at $p$. Its right-hand coefficient is in the chosen opening square class.

Write $z=z_*+2mn$ for one admissible odd $z_*$. As an integer polynomial in $n$, $D_2$ has leading coefficient $Q$ and discriminant

$$
                -32Bp^2(A-B)(A^2-4AB-B^2).
$$

This follows from the [gap polynomial](local-square-tests.md) by affine substitution and division by $4m^2$. Mark as bad the primes at most five and those dividing $Q B(A-B)(A^2-4AB-B^2)$. The nonconstant part of their radical is $O(H^8)$, and the factors are nonzero throughout the direction interval.

At each odd bad prime $\ell\ne p$ there is a residue of $n\bmod\ell$ making $D_2$ a nonzero square. If $\ell\nmid A(A+B)$, use the rational endpoint $z_0=Bp/A$, where $c=0$ and $p-w=p(A+B)/(2A)$ is a unit. The parameter $n_0=(Bp-Az_*)/(2mA)$ is integral at $\ell$, including when $\ell\mid m$, by the defining congruence on $z_*$.

If $\ell\mid A$, then $m$ is a unit and $D_2\equiv((p+z)/2)^2+8p^2\bmod\ell$. A nonzero square occurs for some $z$ since $v^2-h^2=8p^2$ has $\ell-1$ solutions and at most two with $v=0$. If $\ell\mid A+B$, again $m$ is a unit and $D_2\equiv4z(p+z)\bmod\ell$. This quadratic has two distinct roots and square leading coefficient, hence $(\ell-3)/2$ nonzero square values counted with multiplicity. The congruence at 3 excludes both special cases there. At 2 choose $z\equiv-p\bmod4$ by the parity of $n$. The rotation gives $c\equiv0\bmod8$ and $w$ even, so $D_2\equiv1\bmod8$.

Fix one $n$-residue modulo the product of the bad primes using the Chinese remainder theorem. In the resulting progression the admissible-gap interval has length $N\gg M/H^{10}$. The factors $H^8$ and $H^2$ come from the bad radical and the gap spacing $2m$. The remaining quadratic is separable with nonzero leading coefficient at all good primes up to $(\log N)(\log\log\log N)/100$. The [uniform smooth-modulus quadratic estimate and sieve](local-square-tests.md#impose-all-the-local-conditions-at-once) apply with $N$ as the length parameter. They give $N^{1-o(1)}$ choices satisfying all the good-prime conditions as well. Since $H\le M^{1/40}$, $N\gg M^{3/4}$ and the range contains the asserted one for large $M$.

## Errors on both sides of the exact equality

Use the integer coordinates of the [near-miss construction](../handshake-slips.pdf#page=30). For a fixed split opening ratio $r/d$, let $j\equiv p/r\bmod d,\ u\equiv\lambda j\bmod p$, with $\lambda=(-dr+\sqrt{\Delta})/(2d)\bmod p$. Put $dh+rj=p$ and form the first rooms $rh,dj,(d-r)(h-j)$ and second rooms $u,dh-u,rj$. The error $R=c(p-c)-u(dh-u)$ is divisible by $p$.

In coordinates $(J,u)=(dj,u)$ the affine lattice has covolume $d^2p$. For its nonzero difference vectors

$$
       d^2u^2+d^2rju-(d^2-r^2)^2j^2
$$

is a nonzero multiple of $p$, since $\Delta$ is nonsquare over $\mathbb Q$. Its absolute value is $O(d^2(J^2+u^2))$. The shortest vector has length $\gg\sqrt p/d$, hence a Gauss-reduced basis has both lengths $O(d^3\sqrt p)$. This provides a uniform bound for the covering radius.

Normalize $J,u$ by dividing by $p$, writing $v=J/p$ and $w'=u/p$. On the exact real arc,

$$
 c/p=(1-\rho)(1-(1+\rho)v)=c',\qquad
 w'=\tfrac12(1-\rho v-\sqrt{(1-\rho v)^2-4c'(1-c')}).
$$

Use a small fixed closed interval $0<e_1\le c'\le e_2$ near zero. All rooms stay bounded away from zero after normalization and the two slips differ uniformly. The discriminant in $v$ of the quadratic under the radical is $16\rho(\rho-1)(\rho^2+\rho-1)$, bounded away from zero in the chosen compact interval. The normalized arc therefore has curvature bounded above and below in magnitude and its interior tangent directions span an interval of uniformly positive length.

Round a vector of length $C d^3\sqrt p$ pointing in the middle tangent direction to the difference lattice. For sufficiently large fixed $C$ its direction stays strictly inside that interval. Take the primitive lattice vector $v_0$ on that ray. In coordinates horizontal along $v_0$, choose a translated lattice row at height in $[h,2h]$ on the convex side of the tangent, with $h=d^2p/|v_0|$. Both $h$ and $|v_0|$ are $O(d^3\sqrt p)$, and $h\gg\sqrt p/d$. The curvature of the unnormalized arc is comparable to $1/p$. Its intersection with this row occurs at horizontal distance comparable to $\sqrt{ph}$ from the tangent point, with slope $O(\sqrt{h/p})$. The assumption $d=o(p^{1/14})$ ensures $h=o(p)$ and $|v_0|=o(\sqrt{ph})$. Thus the row points just on either side of this intersection remain inside the positive sector, with vertical errors

$$
              O(|v_0|\sqrt{h/p})=O(d\sqrt{|v_0|})
                        =O(d^{5/2}p^{1/4}).
$$

If the intersection is itself a lattice point use the two neighboring points. The gradient of the quadratic $R$ in $(J,u)$ is $O(p)$ on the arc neighbourhood and its normal derivative stays nonzero. The signs are opposite. Dividing the resulting errors by $p$ proves the second assertion.
