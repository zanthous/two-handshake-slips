# Every large prime splits in many independent opening fields

Research draft, November 29, 2026. Let $\Delta(r,d)=(rd)^2+4(d^2-r^2)^2$, and let $H$ bound the numerator and denominator of a reduced positive opening ratio. For every large prime $p$, uniformly as $H\to\infty$ with $H\le p$, there are at least

$$
                     H^{2/7-o(1)}
$$

**distinct quadratic square classes** of opening discriminants that are nonzero squares modulo $p$. The fields they define include at least $H^\eta$ linearly independent quadratic fields, for some absolute $\eta>0$. All these ratios can be restricted to a fixed compact subinterval of $2/3<r/d<19/21$. Neither claim uses a Riemann hypothesis or a short character-sum estimate in $p$.

These opening ratios have geometric consequences at the same population. At each of them a positive first history can match one slip exactly while the other discriminant is positive and passes simultaneous local square tests. One also obtains signed errors on both sides of zero near the previous quarter-power bound, now in polynomially many independent fields. [Window and error estimates](many-field-windows.md) The point at which a local square becomes an actual integer square remains open. The arguments here await independent review.

## An identity with three varying ratios

For coprime $a,b>0$ put

$$
\begin{aligned}
 E&=(a^2-b^2)(17a^4-26a^2b^2+17b^4),&
 O&=4ab(a^2+b^2)^2,\\
 S_1&=O-E,&S_2&=O+E,\\
 U_1&=b(47a^6-69a^4b^2+21a^2b^4+17b^6),&
 U_2&=a(17a^6+21a^4b^2-69a^2b^4+47b^6).
\end{aligned}
$$

There is an exact homogeneous polynomial identity of degree 28:

$$
        \Delta(U_1,U_2)=\Delta(a,b)\,\Delta(S_1,S_2).
\tag{1}
$$

It can be checked by multiplication. Here is how to find the ratios. Put $t=a/b,\ y=t-1/t,\ x=s-1/s,\ z=u-1/u$. Then $\Delta(s,1)/s^2=1+4x^2$. The identity for the norm of the Gaussian product $(1+2ix)(1+2iy)$ suggests $z=(x+y)/(1-4xy)$. We need $z^2+4$ to be a rational square in order to recover $u$. On substituting $x=s-1/s$, the condition is the quartic

$$
 v^2=(1+64y^2)(s^2-1)^2-30ys(s^2-1)+(y^2+4)s^2 .
$$

The points $s=1,-1$ both admit $v=t+1/t$. Intersect the quartic with the quadratic polynomial $v=q(s)$ agreeing at both these points and tangent at $s=1$. The fourth root is $s=(O-E)/(O+E)$. Substituting the resulting square root for $z^2+4$ gives $u=U_1/U_2$. As a basic instance of the Gaussian addition rule, $s=1/2,\ t=2/3,\ u=4/3$ produce the earlier square classes $10,34,85$. The polynomial family (1) lets all three vary together. [Independent symbolic expansion and finite checks](../verification/opening_triples.py)

Normalize a positive ratio above one to its reciprocal, which preserves its square class. At $t=8/7$ the three normalized ratios are $7/8,\ 2426561/3293951,\ 25894183/28783352$. All lie strictly in the claimed interval. Fix a sufficiently small real interval around $8/7$; on it the three functions are nonconstant and stay in one compact subinterval of the prescribed range. Dividing a numerator and a denominator by their gcd changes $\Delta$ by a fourth power.

## Counting distinct fields at one prime

Take $\gg T^2$ primitive pairs in the interval with $a,b\asymp T$, chosen small enough that all three reduced heights are at most $H$ when $T\asymp H^{1/7}$. This count also holds after imposing $a\equiv b\equiv1\bmod 3\cdot2^{12}$, by elementary lattice counting and Möbius inversion. We use this congruence for the local history construction.

Discard parameters where $p$ divides the right side of (1). For all sufficiently large $p$, that degree-28 form has at most 28 projective zeros modulo $p$. Each line contains $O(1+T^2/p)$ primitive directions in the box, by the triangle area lower bound $p/2$ between consecutive directions. Since $H\le p$, the total discarded here is $O(1)$. Of the remaining three Legendre signs the third is the product of the first two, so at least one is positive. A given reduced ratio arises from only $O(1)$ base parameters, by the degrees of the three rational maps and inversion. The [uniform elliptic height bound](large-opening-fields.md#a-uniform-bound-for-ratios-in-one-square-class) gives at most $H^{o(1)}$ reduced ratios per square class, uniformly for their squarefree parts up to $O(H^4)$. This proves the first claim. Any contribution from the trivial class can be discarded.

## Many of the fields are independent

We give details because a large number of distinct fields by itself only proves a logarithmic lower bound on the rank of their span. Write $G=\Delta(a,b)\Delta(S_1,S_2)$. At $a=b=1$, $G$ is a power of two. At all sufficiently large odd primes $\ell$, its zero locus in $\mathbb P^1(\mathbb F_\ell)$ has at most 28 points. Impose $a\equiv b\equiv1$ modulo a fixed modulus containing $3\cdot2^{12}$ and all the finitely many small odd primes at which the crude local sieve proportion can approach one. This avoids those odd divisors of $G$.

Use the fundamental lemma of the lower-bound sieve on the remaining primes up to $T^\delta$, with an absolute sufficiently small $\delta>0$. The zero proportion is at most $28/\ell+O(\ell^{-2})$, and the sifting product is bounded below by a constant times $(\log T)^{-28}$. For a squarefree modulus $q$ the number of zero pairs is at most $29^{\omega(q)}q$. Counting representatives in the fixed polygon has error $O(29^{\omega(q)}(T+q))$. Summed to level $T^{1/3}$ this is $T^{4/3+o(1)}$. The usual dimension-28 upper bound for products on any subinterval of primes holds by Mertens' theorem and the same root bound. Choose $1/(3\delta)$ sufficiently large for the lower-bound fundamental lemma. Among the resulting $\gg T^2/(\log T)^{28}$ pairs, a shared coordinate prime must exceed $T^\delta$ and costs $O(T^{2-\delta})$ in the whole box. Discard these and the $O(1)$ ramified choices at $p$. [Iwaniec, fundamental lemma of the sieve](https://www.impan.pl/shop/publication/transaction/download/product/102606?download.pdf=)

Except for $T^{o(1)}$ parameters, none of the three square classes is supported entirely on the fixed exceptional primes, by the same elliptic height bound and finite degrees. Select one split class per remaining parameter. Each contains a prime $\ell>T^\delta$ with odd valuation. Each such prime can occur at only $O(1+T^2/\ell)=O(T^{2-\delta})$ parameters, using the projective zeros of $G$ and the area bound. Thus the union of the supports of the selected square classes contains $\gg T^\delta/(\log T)^{28}$ primes. Each selected class individually contains only $O_\delta(1)$ primes, since its representatives divide or equal $G\ll T^{28}$ up to squares, and its nonfixed prime divisors exceed $T^\delta$. A basis chosen from the selected classes must include every prime in their joint support in at least one basis element. Its rank is consequently $\gg T^\delta/(\log T)^{28}$, which gives the asserted positive power of $H$.

For a finite illustration, at $p=100000007$, using $8/7<t<7/6$ and base height 400 gives 868 nonramified triples and 1,288 different split ratios. Their images under local square-class characters already distinguish 1,288 square classes and certify rank at least 253. These base heights differ from the height bound on the three output ratios. [Reproduce the experiment](../verification/opening_triples.py)
