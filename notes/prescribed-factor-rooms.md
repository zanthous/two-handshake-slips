# Two semiprime rooms when a divisor of the population is prescribed

Research draft, November 29, 2026. This application of Achenjang and Woo's November prime-values theorem awaits independent review. A semiprime has exactly two prime factors counted with multiplicity.

**Theorem.** For each sufficiently large integer $n$ there are infinitely many primes $q$ for which $nq$ admits a primitive positive reversal with **two semiprime room sizes**. At even $n$ there are three. When $n$ is prime, all six rooms can simultaneously have at most 18 prime factors each. For each fixed $n$ in the theorem there are $\gg_n Y/(\log Y)^9$ such primes $q\le Y$.

For example $n=6971$, the last exceptional prime, works with $q=33558299488465459$. In this reversal two rooms are $474029476147\cdot84905479$ and $474029476147\cdot258985291$. The script certifies the three displayed prime factors and the prime multiplier by Lucas's criterion. [All six rooms and symbolic identities](../verification/prescribed_factor_rooms.py)

## A definite form with prescribed boundary total

Put $l=n-2k$ and take $k/l$ in a fixed small open interval about 2. In the positive definite room formulas substitute $X=nlt,\ Y=s$, then divide each room by $l$. Write

$$
 K=ks+nl^2t,\quad U=s-nlt,\quad V=s+knt,\quad
 J=s+(k-l)nt,\quad E=(k+l)s+knlt.
$$

The six rooms and the multiplier are

$$
\begin{aligned}
 (a,b,c)&=(n^2lt(s+k^2t),\ (k+l)sJ,\ KU),\\
 (u,v,w)&=(UE,\ KV,\ (k+l)nltJ),\\
 q&=s^2+Bs t+ACt^2,\qquad
 A=k^2-l^2,\quad B=k^2+kl+l^2,\quad C=nl .
\end{aligned}
$$

They satisfy both reversal identities with total $nq$. Indeed $Q_{k,l}(Ct,s)=Cq$, and $q=N(s+t\omega)$ for the imaginary quadratic integer $\omega=(B+\sqrt{B^2-4AC})/2$. At $s=1,t=0$ the total is $n$ with one empty room in each history. Positivity with unequal slips holds on a sector about $nlt/s=2/5$ on shrinking the $k/l$ interval. For $t\ne0$, the identity $4q=(2s+Bt)^2+|B^2-4AC|t^2$ gives $q\gg n^4$ in this construction. It explains the cost of prescribing a divisor in this norm parametrization. [Original conic](imaginary-conic-families.md)

## Choosing $k$ at each $n$

In a fixed interval $k\asymp n$ giving the stated range of $k/l$, impose fixed small-prime progressions. Require $k$ coprime to 210. At 5 and 7 avoid $k=0,n,n/2$. At 3 choose $k=-n\bmod3$ if $3\nmid n$, and lift modulo 9 so $9\nmid l$. If $3\mid n$, take any unit $k\bmod3$. Thus $3\nmid k+l$. At 2, for odd $n$ choose $k=n-2\bmod4$, giving $2\parallel k+l$. For $4\mid n$ choose any odd $k$, giving $2\parallel l$. For $n=2\bmod4$ require $k=n/2+2\bmod4$, giving $4\parallel l$. These choices specify a progression of bounded modulus.

One can arrange that every remaining prime factor of $l$ or $k+l$ exceeds $n^{1/5}$. Sieve the two linear forms $n-2k,n-k$ along that progression. For each prime $\ell>7$ there are two disallowed residues, coincident if $\ell\mid n$. In the latter case also forbid an arbitrary second distinct residue. This gives the same dimension-two sieve density $2/\ell$ for every $n$. The residue-count error at squarefree $d$ is $O(2^{\omega(d)})$ uniformly. The lower-bound sieve at level $n^{19/20}$ permits $z=n^{1/5}$, since $19/4>4.2665$, the known upper bound on the dimension-two sieving limit. The accumulated remainder is $O(n^{19/20}\log n)$; there remain $\gg n/(\log n)^2$ choices. Primes $\ell>z$ dividing both $k$ and $n$ cost $O(n^{4/5}+1)$, as $n$ has at most five prime divisors greater than $z$. Hence $\gcd(k,n)=\gcd(k,l)=1$ can also be imposed. Since $l,k+l<n$, each has at most four prime factors above $z$ counted with multiplicity. [Dimension-two lower sieve, definition and Table 1](https://ford126.web.illinois.edu/sieve2023.pdf#page=37)

## Eight simultaneous prime values

The eight linear factors $t,s+k^2t,s,J,K,U,E,V$ are primitive. For $K,E$ this uses $\gcd(k,n)=\gcd(k,l)=\gcd(k+l,n)=1$. Their real directions are distinct at $k/l=2$ and remain so in a fixed neighborhood, as is also seen in the original $X,Y$ coordinates. At $2,3,5,7$ prescribe $s=1\bmod 88200$ and $t=420\bmod 88200$ for odd $n$, or $t=210\bmod 88200$ for even $n$. Divide the factor $t$ by 420 or 210 respectively, and divide $E$ by 2 for odd $n$. All eight divided forms and $q$ are units at these four primes. For example $K\equiv k\bmod\ell$ at all four, and $E$ has valuation exactly one at 2 for odd $n$.

At every $\ell>7$, the primitive linear forms exclude at most eight directions and the monic quadratic excludes at most two. This leaves a projective direction. The singular series is positive by the fixed-field quadratic Euler product as in the proof for the conic through 37. Achenjang and Woo's Theorem A in the positive sector gives eight prime values and prime $q$, with the asserted lower bound after removal of higher prime powers. For fixed $n$ each $q$ has boundedly many norm representations since the imaginary quadratic field has finitely many units. [Theorem A](https://arxiv.org/html/2611.16062v1#S1) · [Sector and prime-power argument](prime-room-factors.md)

Here $K,U,V$ are primes and $E$ is prime at even $n$, twice a prime at odd $n$. Thus $c,v$ are semiprime, and at even $n$ so is $u$. A common prime divisor of the rooms would divide $nq$. At $\ell\mid n$, for $q\nmid n$ and $q$ large, the norm modulo $\ell$ forces $s$ a unit and $b\equiv(k+l)s^2$ is a unit. At $q$, the first two room polynomials have no common projective zero for all sufficiently large $q$: their nonconstant linear factors have distinct directions over $\mathbb Q$. A prime norm forces $\gcd(s,t)=1$. These facts prove primitivity.

For prime $n$ large, $\Omega(l)\le5,\ \Omega(k+l)\le5,\ \Omega(t)=6$. The other displayed variable factors have count one, except $\Omega(E)=2$. Reading the room formulas gives respective upper bounds $14,7,2,3,2,18$. The two semiprime rooms grow without bound with $q$.
