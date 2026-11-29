# How often can a very unequal opening ratio help?

Research draft, November 29, 2026. The theorem uses the room parametrization and the lattice count in the accompanying notes. It awaits independent review.

An opening ratio compares one opening room with the *sum* of the two opening rooms in the other history. Write it as $r/d$ in lowest terms and put $h=\max(r,d)$. Fix $0\leq\gamma<1/2$. Count an opening only when $\min(r,d)\le h^\gamma$. Let $N_H(p)$ count these marked choices at prime population $p$, in positive reversals with distinct slips and with $h>H$. One can count choices of which history and which opening room separately. This changes absolute constants only.

**Theorem.** For any $H\ge1$ and $\epsilon>0$,

$$
 \limsup_{X\to\infty}\frac{1}{\pi(X)}\sum_{p\le X}N_H(p)
       \ll_{\gamma,\epsilon} H^{-1+\gamma+\epsilon}.
$$

In particular this entire family, which ranges over infinitely many quadratic discriminants, supplies a bounded mean number of marks per prime. For every fixed positive fraction $b$, the primes at which such a mark occurs in at least fraction $b$ of the reversible slip pairs have relative density zero (count primes with no reversal separately). Indeed the total number of distinct reversible pairs tends to infinity in relative prime density. Markov's inequality and the mean bound then give the assertion, taking an arbitrarily large fixed threshold for the total. The possibility that one such mark serves an individual prime is compatible with this theorem. [Many pairs at a typical prime, Appendix B](../handshake-slips.pdf#page=14)

## The two height ranges accessible to the lattice count

Use $X<p\le2X$. For any fixed reduced $r/d$, the number of primitive admissible slopes $x/y$ and contents $g$ with populations at most $2X$ is $O_\eta(h^\eta(1+X/h^2))$. A ratio and slope specify the rooms up to scaling, hence uniquely at prime population. The bound counts the number of marked choices up to a constant. [Lattice and triangle count, equation (2)](fixed-quadratic-fields.md#controlling-all-the-ratios-in-a-field-at-once)

For $h\le (\log X)^C$, with $C$ fixed, that note's prime sieve gives the stronger uniform estimate

$$
  O_{C,\eta}(Xh^{-2+\eta}/\log X+X^{2/3}(\log X)^{O_C(1)}).
$$

Here the quadratic field varies with $r/d$. To justify uniformity, let $\chi$ be its primitive quadratic character of conductor $q\le 4h^4$. The discriminant is nonsquare for all nontrivial positive opening ratios, as proved in the project's boundary-curve calculation. For $u=X^{1/200}$, put $s=1+1/\log u$. Siegel's bound gives $L(1,\chi)\gg_\alpha q^{-\alpha}$ for any $\alpha>0$. On $1\le\sigma\le2$, $L'(\sigma,\chi)\ll \log^2(2q)$, by splitting the series at $q$ and using partial summation and the bounded character partial sums on the tail. Choose $\alpha$ below both $\eta/16$ and $1/(8C+8)$. The change from 1 to $s$ is then $o(q^{-\alpha})$, uniformly in this height range. [Siegel's bound and the derivative estimate](https://publications.ias.edu/sites/default/files/lecYW_0.pdf)

The Euler product over split primes $\ell\le u$ with local factors $(1-1/\ell)^{-2}$ is bounded below by a constant times $\zeta(s)L(s,\chi)\prod_{\ell\mid q}(1-1/\ell)$. At inert primes the corresponding factor for the two $L$-functions is $(1-\ell^{-2s})^{-1}$, whose product is bounded. The tail beyond $u$ costs a bounded factor by the Chebyshev bound and partial summation at $s=1+1/\log u$. Dropping primes dividing $2\Delta$ costs at most $O_\eta(h^{\eta/4})$, with any prescribed positive exponent. The resulting product is $\gg_{C,\eta}h^{-\eta}\log X$, with the exponent made arbitrarily small. The positive-weight truncation in the lattice note therefore works as before. Its perimeter estimates are polynomial in $h$ and remain powers of $\log X$. The constants obtained by this argument may be ineffective.

There are $O(J^{1+\gamma})$ eligible reduced ratios in a dyadic interval $J<h\le2J$. Sum the sieved main term over $H<h\le(\log X)^C$ to obtain $O_{\gamma,\eta}((X/\log X)H^{-1+\gamma+\eta})$ for $0<\eta<1-\gamma$. The sieving errors have sum $o(X/\log X)$. For $(\log X)^C<h\le X^{2/3}$, the unsieved estimate above gives a total

$$
 O_{\gamma,\eta}\big(X^{(2/3)(1+\gamma+\eta)}+X(\log X)^{-C(1-\gamma-\eta)}\big).
$$

Take $\eta$ small using $\gamma<1/2$, then $C$ large. Both terms are $o(X/\log X)$.

## A divisor identity for large denominators

Write the rooms using the marked ratio $a/(u+v)=w/b=r/d$. There are positive integers $k,l$ with

$$
 a=rk,\quad u+v=dk,\quad b=dl,\quad w=rl,\quad p=dk+rl,
 \qquad c=(d-r)(k-l).
$$

Put $z=u-v$. From $uv=(a+b)c$ we obtain

$$
 z^2=(k-2l)^2d^2-4r(k-l)^2d+4r^2k(k-l).
$$

Completing the square in $d$ gives an ordinary difference of two integer squares:

$$
 \big((k-2l)^2d-2r(k-l)^2\big)^2-\big((k-2l)z\big)^2
       =4r^2l(k-l)(k^2-kl-l^2).
$$

The right side is nonzero: $c>0$ implies $k\ne l$, and $k/l$ cannot be the golden ratio or its conjugate. Its magnitude is polynomial in $X$. If $k\ne2l$, each signed divisor pair of the right side fixes at most one $d$ and $z$. The divisor bound therefore permits at most $O_\eta(X^\eta)$ choices for each $r,k,l$. If $k=2l$, the preceding discriminant is $4rl^2(2r-d)$, forcing $d\le2r$.

Suppose first $r<d$ and $d\asymp J>X^{2/3}$. Positivity gives $l<k\le2X/d$. The case $k=2l$ is impossible for large $X$, since $r\le d^\gamma$. Counting $r,k,l$ then gives $O_\eta(X^{2+\eta}J^{\gamma-2})$ marked choices. Summing over dyadic $J$ is $o(X/\log X)$ because $2+(2/3)(\gamma-2)<1$.

If $d<r$ and $r\asymp J>X^{2/3}$, then $k<l\le 2X/r$. The bounds $uv=(rk+dl)(r-d)(l-k)\ge rk(r-d)$ and $uv\le (dk)^2/4$ give $4r(r-d)\le d^2k$. Here $r\ge2d$ for large $X$, so $r^3\le d^2X\le r^{2\gamma}X$, which is impossible in this range. This completes the large-height estimate. Summing over dyadic population intervals proves the theorem.
