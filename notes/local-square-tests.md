# How many local square tests can one handshake candidate pass?

Research draft, November 29, 2026. An all-prime construction and a consequence of Dirichlet GRH are given separately below. The application and its uniform character-sum argument await independent review.

A first history $(a,b,c)$ and a proposed second final room $w$ meet one slip equation if $ab=w(p-w)$, where $p=a+b+c$. The other two rooms must then be the roots of $U^2-(p-w)U+c(p-c)$. Write $D_2=(p-w)^2-4c(p-c)$. A local test at a prime $\ell$ asks if $D_2$ is a square in $\mathbb Q_\ell$. For a positive integer this means that the exponent of $\ell$ is even and the remaining unit is a quadratic residue modulo $\ell$, or is $1\bmod 8$ when $\ell=2$. This distinction matters at primes dividing $D_2$.

**Theorem.** Let $M$ tend to infinity, with $M\le p/1000$ and $p$ prime. There are $M^{1-o(1)}$ distinct integer choices $(a,b,c,w)$ for which the rooms are positive, the two slips differ, $1\le a-b\le M$, the first equation holds exactly, and $D_2>0$. Each of these *same* choices passes the test at $p$ and at every prime

$$
               \ell\le Z=\tfrac1{100}\log M\,\log\log\log M .
$$

Here $M^{1-o(1)}$ is a lower bound, uniform in the population. Real opening rooms exist and are positive. The proof uses three opening ratios. The finite-ratio obstruction implies that on a positive proportion of the primes none of the candidates from these three ratios gives a reversal. Thus passing every test through $Z$ can give a genuine nonsquare, even in this positive real region. [Finite-ratio obstruction](background.md#why-a-finite-list-of-room-ratios-cannot-cover-the-primes)

**A sufficient test range.** For any fixed $\eta>0$, at sufficiently large $p$, a positive $D_2$ from such a first history that passes every prime through $(3.046+\eta)(\log p)^2$ must be an integer square. Indeed if $D_2=dv^2$ with $d>1$ squarefree, the primitive quadratic character belonging to $\mathbb Q(\sqrt d)$ has conductor $q\le4d\le4p^2$. Its least value outside $\{0,1\}$ occurs at a prime and is $-1$. At this prime $D_2$ is a nonsquare locally, including when that prime divides $v$. For the prime 2 the nonresidue assertion means that the odd squarefree part is $5\bmod8$ when the conductor is odd. Corollary 7(i) of the Fourier-optimization paper bounds the least such integer by $(0.7615+o(1))(\log q)^2$ under Dirichlet GRH. The finitely many small conductors can be absorbed in the threshold. This yields the stated factor $4\cdot0.7615$. The previously checked compact proof supplies the Dirichlet GRH used here. [Corollary 7(i)](https://arxiv.org/html/2404.08380v2#S1.SS4) · [Compact proof and independent checks](dirichlet-grh.md)

The gap between the two ranges records the remaining existence question. The sufficient range applies to an arbitrary positive first history. The theorem constructs candidates only for the smaller range. At $p=1{,}000{,}000{,}007$ a specific candidate passes at $p$ and every prime through 61, then fails at 67. [Rooms, discriminant and exact computation](projected-seatings.md#exact-examples)

## Reduce to a quadratic polynomial on one progression

Use the [rotation formulas](projected-seatings.md). Pick $(A,B)=(157,9),(5,1)$ or $(7,1)$ with $Q(A,B)$ a nonzero square modulo $p$. The product of the three square classes is trivial. With $m=A^2+B^2$, write

$$
 U=(A^2-B^2)p+2ABz,\qquad V=(A^2-B^2)z-2ABp,\qquad
 f_p(z)=(mp-V)^2-16U(mp-U).
$$

For the admissible odd gaps $Az\equiv Bp\bmod m$ we have $f_p(z)=4m^2D_2$. For $1\le z\le M$ the inequalities and the test at $p$ follow from the rotation formulas. As a polynomial in $z$, its leading coefficient is $Q(A,B)>0$. Its discriminant is

$$
  -128 Bp^2(A-B)m^2(A^2-4AB-B^2)\ne0.
$$

Exclude a fixed finite set of primes consisting of the divisors of the constant parts of $2mQ(A,B)$ and of this discriminant, and all primes at most five. At these primes choose one progression of gaps of fixed modulus $K$, depending on the direction, and residue depending on $p$, which makes the gaps integral and odd, enforces $Az\equiv Bp\bmod m$, and makes $D_2$ locally square at each excluded prime. To justify this last step, at any $\ell\nmid A$ start with $z_0=pB/A$. This has $c=0$ and $D_2=(p-w)^2\ne0$. At any $\ell\mid A$ use $z_1=-p(A-B)/(A+B)$, which is integral there, has $w=0$, and has $D_2=[p(3B-A)/(A+B)]^2\ne0$. All three pairs have odd coordinates, so $z_0$ is also odd at 2. The rational constants have fixed valuations for $p$ larger than their prime factors. Being a nonzero local square is open, hence closeness modulo a fixed power of each bad prime suffices. At divisors of $m$, $A$ is a unit and the first choice also gives the required rotation congruence. The Chinese remainder theorem combines the conditions. Take $K$ supported on these excluded primes.

Along the progression let $F(n)=f_p(z_*+Kn)$. Its leading coefficient and discriminant are nonzero modulo every remaining prime $\ell\le Z$ for large $M$, since $p>Z$. The interval for $n$ has length $M/K+O(1)$. At the remaining primes impose the stronger requirement $(F(n)/\ell)=1$. The argument that follows depends on $p$ only via the indicated separability.

## A uniform quadratic-polynomial estimate at smooth moduli

The proof uses the arithmetic van der Corput method. Pomerance and Shparlinski obtained the corresponding scale for pseudosquares among ordinary integers by applying a Graham–Ringrose estimate. Here the integers being tested are values of a quadratic polynomial with a population-dependent linear coefficient and constant term. We give the details to keep the uniformity visible. [Pomerance and Shparlinski](https://arxiv.org/abs/0712.1081)

Put $P=\prod_{\ell\le Z,\ \ell\ {\rm good}}\ell$. Let $d\mid P,\ d>M^{1/4}$. For any quadratic $G$ separable and genuinely quadratic at each prime dividing $d$, and any interval $I$ with $M^{9/10}\le |I|\le M+1$, we claim the uniform estimate

$$
 \left|\sum_{n\in I}(G(n)/d)\right|
 \ll |I|\,\exp\left(-c\,\frac{\log M}{(\log\log M)^{1/4}}\right).
 \tag{1}
$$

Here $(\cdot/d)$ is the Jacobi symbol. Group prime factors greedily, stopping each group as soon as its product reaches $M^{1/8}$. Call the first group $q_0$, then $q_1,\ldots,q_r$, allowing one small last group. Each group is at most $M^{1/8}Z\le M^{1/7}$. Also

$$
 q_0\ge M^{1/8},\qquad r\le1+8\log d/\log M
       \le 1+16Z/\log M
$$

by the elementary prime number theorem for the primorial. The groups are pairwise coprime. Write $J=\lfloor M^{1/3}\rfloor$.

Use one differencing step with shifts $q_i h$, $1\le h\le J$, for each $1\le i\le r$. More explicitly, for a product $u(n)v(n)$ on a subinterval $I'\subset I$, where $|u|,|v|\le1$ and $u$ is $q_i$-periodic, translate the interval indicator together with $v$. Summing the $J$ translates gives $J$ times the original sum after multiplication by $u(n)$. Cauchy–Schwarz over an interval of length at most $2|I|$, followed by expansion of the square, yields

$$
 \left|\frac{1}{|I|}\sum_{n\in I'}u(n)v(n)\right|^2
 \le \frac{4}{J}+\frac4J\sum_{h=1}^{J}
 \left|\frac{1}{|I|}\sum_{n\in I'\cap(I'-q_ih)}v(n+q_ih)\overline{v(n)}\right|.
$$

At each stage peel off all the factors belonging to modulus $q_i$. Iteration and Jensen's inequality bound the original normalized sum by an absolute constant times

$$
 \left(r/J+\mathbb E_{h_1,\ldots,h_r}
    |\text{final interval sum}|/|I|\right)^{1/2^r}.
$$

For example, one may raise the one-step inequality to successive powers of two and use convexity on the average over shifts. The constants accumulated before taking the root are bounded by $8^{2^{r+1}}$. The final product, over the $2^r$ subset shifts of $q_1h_1,\ldots,q_rh_r$, is periodic modulo $q_0$. Completing by whole periods costs at most $q_0/|I|$ in the normalized sum.

At a prime $\ell\mid q_0$ the product of the shifted quadratics is a nonsquare polynomial over the algebraic closure whenever none of the shifts $q_i h_i$ is zero modulo $\ell$. To check this even when individual roots meet, record the multiplicities of the two roots modulo two. On each additive orbit $x+\mathbb F_\ell$, shifting and multiplying the polynomial acts on this parity vector by $1+\tau_t$, where $\tau_t$ is translation by $t$. For nonzero $t$, the kernel consists exactly of constant vectors. Since $\ell$ is odd, the even-sum subspace complements the constants, is preserved, and $1+\tau_t$ is invertible on it. At least one initial orbit has a nonconstant vector, since the separable quadratic has two roots and $\ell>2$. Its nonzero even-sum component survives every step. The complete normalized character sum is therefore bounded by $2^{r+1}/\sqrt{\ell}$ at a good shift, by the Weil bound for a quadratic character of a nonsquare polynomial. At all other shifts use one.

The Chinese remainder theorem bounds the absolute normalized complete sum by

$$
  (2^{r+1})^{\omega(q_0)}q_0^{-1/2}
             \gcd(q_0,h_1\cdots h_r)^{1/2}.
$$

For a shift uniform in $1,\ldots,J$, the mass of each residue modulo $q_0$ is at most $(1+q_0/J)/q_0$. Averaging the last gcd factor is therefore bounded by

$$
 (1+q_0/J)^r\prod_{\ell\mid q_0}
       \big(1+(\sqrt\ell-1)[1-(1-1/\ell)^r]\big)
 \le (1+q_0/J)^r\exp\left(r\sum_{\ell\le Z}\ell^{-1/2}\right).
$$

This is $\exp(o(\log M))$, even using $\sum_{j\le Z}j^{-1/2}\le2\sqrt Z$. Also $(2^{r+1})^{\omega(q_0)}=\exp(o(\log M))$, since $\omega(q_0)=O(\log M/\log\log M)$ and $r=O(\log\log\log M)$. The final average including completion and $r/J$ is $O(M^{-1/24})$. Finally $2^r\ll(\log\log M)^{(16/100)\log2}$, whose exponent is less than $1/4$. This proves (1).

## Impose all the local conditions at once

For good $\ell$, twice the indicator that $F(n)$ is a nonzero square modulo $\ell$ equals $1+(F(n)/\ell)-\mathbf1_{\ell\mid F(n)}$. Expand the product over all good primes as a sum over disjoint $d,e\mid P$ of terms $(-1)^{\omega(e)}(F(n)/d)\mathbf1_{e\mid F(n)}$. There are at most $3^{\pi(Z)}$ terms.

Let $\rho(e)\le2^{\omega(e)}$ count roots of $F\bmod e$. If $e>M^{1/16}$, both the term summed over the interval and its expected complete-residue mean times the interval length are bounded by $O(\rho(e)(M/e+1))$. Otherwise split at the $\rho(e)$ roots into progressions modulo $e$. If $d\le M^{1/4}$, summing whole periods in each progression has error $O(\rho(e)d)$ against the complete-residue mean. For $d>M^{1/4}$, the progression intervals have length $\asymp M/(Ke)\ge M^{9/10}$ for large $M$. Substitution $n=n_0+et$ preserves separability at every prime in $d$. Apply (1) to each progression. The normalized complete mean of the character factor has absolute value $1/d$, since the complete sum for each good quadratic equals the negative of the character of its leading coefficient.

Thus the expanded product can be replaced by its complete-residue mean with total error $o(M/(\log Z)^{10})$, before dividing by the power of two. Indeed $6^{\pi(Z)}=\exp(O(\log M\,\log\log\log M/\log\log M))$, which absorbs the term and root multiplicities and is dominated by the saving in (1). The mean before division is the product of factors $1-\rho(\ell)/\ell-(a_\ell/\ell)/\ell$, where $(a_\ell/\ell)$ is the quadratic character of the leading coefficient. Each factor is at least $1-3/\ell$ and $\ell\ge7$. Mertens' theorem bounds the product below by a constant times $(\log Z)^{-3}$. Dividing by $2^{\#\{\ell\le Z\text{ good}\}}$ proves the claimed lower bound. All local and real conditions refer to the same integer gap $z$.
