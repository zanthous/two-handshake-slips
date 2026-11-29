# How closely can square roots be spaced in the square-window problem?

Research draft, November 28–29, 2026. The argument below uses Dirichlet GRH. The compact Alpöge–Sernau development includes this statement. The application here awaits independent review. [Formal statements](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Statements.lean) · [MIT verification](https://math.mit.edu/~drew/shortgrh/)

Let $M(p)$ be the least positive $D$ for which there are integers $x,y>0$ with $x^2-Dy^2=p$ and $\sqrt p<x\le 1.1\sqrt p$. At every sufficiently large prime, the following bound holds under Dirichlet GRH, with an absolute $c>0$:

$$
                   M(p)\ \le\ \sqrt p\exp\left(-c\frac{\log p}{\log\log p}\right).
$$

The [previous construction](related-results-2026-11-25.md#a-consequence-for-the-square-window) saved a factor $\exp(c\sqrt{\log p})$. Its sign choices attempted to place each root of a congruence near a designated point. Here we choose the prime factors of $y$ separately and show that all the sign choices together leave small gaps. The savings grow faster. The exponent of $p$ in the upper bound still approaches $1/2$. The conjectured cap is $p^{1/10}$. This auxiliary problem omits the second handshake equation.

## Choosing the factors of the modulus

Write $L=\log p$, $k=\lfloor L/(200\log L)\rfloor$, and choose a power of two $16k\le B<32k$. There are at least $k$ distinct residues $a_j\equiv1\bmod4$ in $(B/2,B)$ for large $k$. For each take a prime $\ell_j\equiv a_j\bmod B$ with $(\ell_j/p)=1$. The specified classes are cosets of a subgroup of index $2\varphi(B)$ modulo $Bp$. By the least-prime-in-a-coset bound under Dirichlet GRH, $\ell_j\ll (B\log(Bp))^2$. These distinct primes are larger than $k$, and $p$ is a square modulo each $\ell_j$ by quadratic reciprocity. A nonzero root lifts to a root $r_j\bmod\ell_j^2$. Put $m=\prod_j\ell_j$ and $m_j=m/\ell_j$. [Lamzouri, Li and Soundararajan, Theorem 1.4](https://arxiv.org/pdf/1309.3595#page=3)

We will choose one further prime $q$. If $y=mq$ and $p$ is also a square modulo $q^2$, fix one root there. By the Chinese remainder theorem, the resulting values of $x/y^2$ modulo one, as $x^2\equiv p\bmod y^2$, include a common translate of

$$
              \sum_{j=1}^k\frac{\pm b_j}{\ell_j^2},\qquad
              b_j\equiv r_j(m_jq)^{-2}\pmod{\ell_j^2}.
$$

For each $j$ specify $q\equiv1+t_j\ell_j\bmod\ell_j^2$. As $t_j$ varies modulo $\ell_j$, the coefficient $b_j$ takes every lift of a fixed nonzero residue modulo $\ell_j$ once. This follows by expanding $q^{-2}\equiv1-2t_j\ell_j\bmod\ell_j^2$. The classes for different $j$ can be selected independently.

## A choice with small gaps everywhere

Temporarily choose each $t_j$ independently and uniformly, and let $\mu$ put mass $2^{-k}$ at each signed sum. Its Fourier coefficient at an integer $h$ is $\prod_j \cos(2\pi h b_j/\ell_j^2)$. If $\ell_j\nmid h$, the average of the squared cosine over the $\ell_j$ possible lifts is exactly $1/2$. Indeed the term $\cos(4\pi h b_j/\ell_j^2)$ averages to zero over a translate of the $\ell_j$-point grid. The other squared cosines are at most one. Thus

$$
        {\mathbb E}|\widehat\mu(h)|^2
        \le 2^{-k+\#\{j:\ell_j\mid h\}}.
$$

For $1\le h\le 2^k$, at most $k\log 2/\log k$ of the $\ell_j$ divide $h$, since they are distinct and greater than $k$. By Cauchy–Schwarz, for large $k$ the mean absolute Fourier coefficient in this range is at most $2^{-k/3}$. The Erdős–Turán discrepancy inequality then bounds the expected supremum of $|\mu(I)-|I||$, over intervals $I$ on the circle, by

$$
      O\left(2^{-k}+\sum_{h\le 2^k}\frac{{\mathbb E}|\widehat\mu(h)|}{h}\right)
           = O(k2^{-k/3}).
$$

There is a deterministic choice attaining this bound. An empty arc has length at most the discrepancy (or twice the discrepancy for a convention that cuts the circle at zero). For large $k$ its length is less than $2^{-k/4}$. A common translate preserves the gaps.

## Putting that choice at the required prime

The chosen lifts give a single unit class for $q$ modulo $m^2$. Add $q\equiv1\bmod4$ and $(q/p)=1$. The coset now has index $2\varphi(4m^2)$ modulo $4m^2p$, so the same theorem gives a prime $q\ll m^4\log^2(4m^2p)$. It is coprime to $mp$, and $p$ is a square modulo $q^2$. With $y=mq$, the largest gap between the chosen roots modulo $y^2$ is at most $y^2 2^{-k/4}$.

We have $\log \ell_j\le (4+o(1))\log L$, $\log m\le(4+o(1))k\log L$, and $\log(y^2)\le 10\log m+O(\log L)\le(1/5+o(1))L$. In particular $y^2\le p^{1/3}$ for large $p$. The first root $x$ above $\sqrt p$ obeys $0<x-\sqrt p\le y^2 2^{-k/4}$ and hence is at most $1.1\sqrt p$. The positive integer $D=(x-\sqrt p)(x+\sqrt p)/y^2$ is at most $2.1\sqrt p\,2^{-k/4}$, which proves the displayed bound, for example with $c=1/2000$ and sufficiently large $p$.

## What limits this construction

At the prime $p=2^{2203}-1$, twelve primes between 13 and 233 give 4,096 distinct roots for the constructed modulus. The largest gap is below 5.712 times the mean gap. The root selected at $\sqrt p$ gives $D/\sqrt p\approx0.0009628111$. At $2^{1279}-1$, nine small primes give 512 roots and $D/\sqrt p\approx0.00108908$. The example script proves the primality of these two inputs by Lucas–Lehmer, checks every chosen root by exact division, and checks the window without floating-point arithmetic. [Reproduce the examples](../verification/root_spacing_check.py)

For any $y\le p^C$ with $\gcd(p,y)=1$, the number of roots modulo $y^2$ is at most $4\cdot 2^{\omega(y)}$. Here $\omega(y)$ counts distinct primes. Their product is at least $(\omega(y)+1)!$, so $\omega(y)=O_C(\log p/\log\log p)$. At least one circular gap between roots is therefore a fraction $\exp(-O_C(\log p/\log\log p))$ of the modulus. Up to constants in the exponent, this is the best possible order for an argument that bounds the **largest gap** for a single $y$ of polynomial size. The particular target $\sqrt p$ can lie much closer to a root. A power saving can still come from using that location or varying $y$.
