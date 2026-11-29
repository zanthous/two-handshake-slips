# How wide a square window can a prime miss?

Research draft, November 29, 2026. Fix $H\ge3$ and consider primes $p$ represented by **every** form $x^2-Dy^2$, $1\le D\le H$, with positive integral $x,y$. Let $W(p,H)$ be the least $x/\sqrt p$ among all these representations. There is a sharp constant for how far away the nearest solution can be:

$$
                          W(p,H)<\sqrt{3/2}=1.224744871\ldots
\qquad(p>3).
$$

There is an absolute $c>0$ such that, in every sufficiently large interval $(X,2X)$, some prime is represented by every one of these forms for $H=\lfloor c\log\log X\,\log\log\log X\rfloor$, and

$$
                W(p,H)>\sqrt{3/2}-O(\exp(-(\log X)^{1/4})).
\tag{1}
$$

Thus the endpoint remains sharp even when the number of required unrestricted representations grows. For every **fixed** $1<C<\sqrt{3/2}$, there are at least $X\exp(-O_C(H\log H))/\log X$ primes in that interval with $W(p,H)>C$ and all the representations. The proofs below use the classical Hecke prime ideal method; a possible real zero is accounted for explicitly. The separate arithmetic obstruction at the end uses Dirichlet GRH. These extensions of the [fixed-cap, ten-percent theorem](background.md#isolating-the-window-itself) await independent review.

## The sharp endpoint comes from $D=3$

Take a positive solution at $D=3$. Its two real embeddings are positive and their product is $p$. Write the first as $\sqrt p\,e^\theta$, so $x=\sqrt p\cosh\theta$. Multiplication by the integral unit $2+\sqrt3$ changes $\theta$ by $R=\log(2+\sqrt3)$. Some unit multiple has $|\theta|\le R/2$. Conjugation makes $y$ positive, and $y=0$ is impossible at a prime. Since $\cosh(R/2)=\sqrt{3/2}$ this gives the upper bound; equality would require $2x^2=3p$.

For any squarefree $d>1$ let $R_d$ denote the log of the least totally positive unit greater than one **in the order $\mathbb Z[\sqrt d]$**. Its integer first coefficient is at least 2. Equality forces $dy^2=3$, hence $d=3$. In every other field $R_d\ge\operatorname{arcosh}(3)$. This gap means that only the angle at 3 needs to be specified with improving precision in (1).

At the prime $p=14{,}238{,}841$, all twelve coefficients $1,\ldots,12$ work without the window. Their witnesses $(x,y)$, in increasing order of $D$, are

$$
\begin{gathered}
(7119421,7119420),\ (5247,2578),\ (4621,1540),\
(7119421,3559710),\ (7971,3140),\ (5605,1692),\\
(7904,2625),\ (5247,1289),\ (7119421,2373140),\
(6091,1512),\ (8845,2412),\ (4621,770).
\end{gathered}
$$

Testing each integer $\lfloor\sqrt p\rfloor<x\le4621$ and each $D\le12$ by integer square root finds only $(D,x,y)=(3,4621,1540),(12,4621,770)$. The actual minimum $4621/\sqrt p=1.2246123877\ldots$ is close to the sharp endpoint. The two $D=3$ coordinates satisfy $4621=3\cdot1540+1$, placing the real generator close to the halfway angle of the fundamental unit.

## Making all the integer norms exist

Let $K$ be the compositum of the real fields $K_d=\mathbb Q(\sqrt d)$ for squarefree $1<d\le H$. It is totally real and multiquadratic of degree $n=2^{\pi(H)}$. For each $d$, put $m_d=2\operatorname{lcm}\{1,\ldots,\lfloor\sqrt{H/d}\rfloor\}$, and use this definition also for $d=1$. For a degree-one prime ideal $\mathfrak P$ of $K$ require its norm to $K_d$ to lie in the identity narrow ray class modulo $m_d\mathcal O_{K_d}$, and require its rational norm $p\equiv1\bmod m_1$. These conditions are compatible: they specify the identity in the image of the simultaneous norm and residue maps.

Each resulting prime ideal downstairs has a totally positive generator $\alpha\equiv1\bmod m_d\mathcal O_{K_d}$ of norm $p$. For $D=du^2\le H$, $2u\mid m_d$, so $\alpha=x+uy\sqrt d$ with integers $x,y$, and $y\ne0$. Change the embedding or conjugate for $y>0$. For square $D=u^2$ take $x=(p+1)/2,\ y=(p-1)/(2u)$ using the rational congruence. This gives every required representation.

Write $A$ for the finite image of the simultaneous maps. Its order is bounded by $\varphi(m_1)\prod_d h^+_{d,m_d}$. By the ray class exact sequence and the elementary quadratic class-number bound, $h^+_{d,m_d}\ll H^{O(1)}m_d^2$. Chebyshev's estimate gives $\log m_d\ll1+\sqrt{H/d}$, and summing this over $d\le H$ gives $O(H)$. In particular $|A|\le e^{O(H\log H)}$. All of these finite characters, pulled back to $K$, have conductor dividing $m_1\mathcal O_K$.

## Locating the generators

For a prime ideal in the prescribed ray class in $K_d$, the angle $\log(\alpha/\sqrt p)$ is well defined modulo $R_d$. A totally positive ray unit belongs to $\mathbb Z[\sqrt d]$. Moreover **any** integral norm-$p$ generator of the same ideal differs from the chosen one by a unit of that order. Indeed their ratio is in $\mathcal O_{K_d}^*$ and in $\mathbb Z[\sqrt d][1/p]$, by multiplying by the conjugate of the denominator. The order has index one or two and $p$ is odd, so the ratio belongs to the order; its inverse also does. The conjugate ideal negates the angle. Excluding a neighborhood of zero on this circle therefore excludes every relevant integer representation, including for $du^2$.

On each normalized angle circle take a symmetric nonnegative smooth weight bounded by one, supported in $(0.46,0.54)$ modulo one and of fixed positive integral. For all $d\ne3$, this makes the distance from the zero angle at least $0.46\operatorname{arcosh}(3)>R_3/2$. For $d=3$ use a bump supported within $\delta=\exp(-(\log X)^{1/4})$ of $1/2$, of integral comparable to $\delta$. Its allowed representatives have $x/\sqrt p\ge\cosh((1/2-\delta)R_3)=\sqrt{3/2}-O(\delta)$. For fixed $C<\sqrt{3/2}$, replace $\delta$ by a sufficiently small fixed positive constant. For square $D$ the only possible $x$ is $(p+1)/2$.

Each angle frequency on the narrow principal ray ideals extends by roots in the unit circle to the ideal group prime to the modulus, giving a unitary Hecke character. Choose one extension at frequency one and take its integer powers. Its finite conductor divides $m_d\mathcal O_{K_d}$. After pulling back to $K$, the real angular directions for different $d$ are linearly independent: on the real embeddings they are distinct nontrivial characters of the elementary abelian Galois group. A product with any nonzero angular frequency is therefore of infinite order and is not a norm power. In particular the exact main coefficient of the product test on prime ideals is

$$
                 a_0= |A|^{-1}\prod_d\int_{\mathbb R/\mathbb Z} b_d,
$$

which is at least $\delta e^{-O(H\log H)}$. Only the all-zero frequency tuple contributes a finite-order character; every finite character that occurs has coefficient exactly $a_0$, by character orthogonality at the identity of $A$. [Hecke characters and prime ideals](https://arxiv.org/pdf/2209.11816#page=9)

## Uniformity and the possible exceptional zero

Put $U=(\log X)^{1/4}$. Choose $c$ small enough that $n\le U^{1/10}$, by the prime number theorem and the definition of $H$. The multiquadratic discriminant formula gives $\log |d_K|\ll nH$, since all quadratic conductors in $K$ divide $8\prod_{\ell\le H}\ell$. Truncate each angular expansion at $e^{5U}$: even the shrinking bump has coefficients $O_j(\delta(1+\delta |v|)^{-j})$. Thus the total absolute coefficient sum for the product is $O(1)^H$; the truncation error is $O(e^{-3U})$ for large $X$, increasing $j$ as necessary. The finite-character projection has absolute coefficient sum one. The log analytic conductors at heights through $e^{U^2}$ are $O(nU^2)$, including the finite term at most $n\log m_1$.

Apply the [uniform logarithmic derivative and smooth prime sum estimates](quantitative-exceptions.md#uniform-prime-sums) over this single $K$. For imprimitive products one may omit the Euler factors over $m_1$ throughout the positivity argument, at a cost $O(n\log(2m_1))$. All nonexceptional zeros together have normalized contribution $O(\exp(-c' U^{19/10}))$ per character. For a real finite character the corresponding quadratic extension $F/K$ has $\log |d_F|\le2\log |d_K|+n\log m_1$ by conductor-discriminant. Across the whole family there can be at most **one** near-one real zero in the strip, belonging to just one character (possibly the trivial one). Indeed two such characters would both occur as factors of the Dedekind zeta function of their compositum over $K$, of relative degree at most four with log discriminant $O(n(H+\log m_1))$. The real-axis positivity argument allows at most one zero counted with multiplicity in the relevant disk. This also treats a zero shared by two characters.

If the possible zero $\beta$ occurs, Stark descent in the almost normal field $F$ gives a rational quadratic character with that zero. Its conductor $q$ divides $8\prod_{\ell\le H}\ell$: all the finite ramification in $K$ and in $F/K$ lies over primes at most $H$, and a quadratic fundamental discriminant has odd part squarefree and 2-part at most eight. Thus $\log q=O(H)$. The elementary effective bound $1-\beta\gg q^{-1/2}(\log(2q))^{-2}$ suffices. It follows from the quadratic class number formula $L(1,\chi)\gg q^{-1/2}$, and $|L'(s,\chi)|\ll(\log(2q))^2$ on $1-1/\log q\le s\le1$; for the latter, truncate at $q^2$ and use the trivial period bound for the remaining character sums. [Stark descent as stated by Wong](https://www.math.nsysu.edu.tw/~pjwong/stuff/StarkGBS.pdf#page=4)

Use a nonnegative smooth weight $w$ supported inside $(1,2)$. Its real Mellin values obey $0<\widehat w(\beta)\le\widehat w(1)$. Even if $\beta$ occurs, the main and exceptional terms together, normalized by $X\widehat w(1)$, are at least $a_0(1-X^{\beta-1})\gg a_0 e^{-O(H)}$. Under Dirichlet GRH the exceptional term is absent. The truncation, other zeros, and non-degree-one prime powers are negligible against this lower bound, including when $\delta=e^{-U}$. Divide by at most $n$ ideals over each rational prime and by $O(\log X)$ for its weight. This gives (1), and the stated count for a fixed window width.

## The arithmetic obstruction gives a different scale

For the original ten-percent window, let $M(p)$ be the smallest successful coefficient. Dirichlet GRH gives

$$
              \limsup_{p\to\infty,\;p\equiv5\bmod8}
                         \frac{M(p)}{\log p\,\log\log p}
                           \ \ge\ \frac1{2\log 2}.
$$

To see this, take $p\equiv5\bmod8$ and prescribe $(p/\ell)=-1$ for each odd prime $\ell\le H$. No $D\le H$ with an odd prime divisor in its squarefree part can represent $p$ by reduction modulo that divisor. Squarefree part 2 is excluded modulo $p$, and square $D$ forces $x=(p+1)/2$. The coset has density $2^{-\pi(H)-1}$; the factor $1/4$ fixes $p\bmod8$, while the remaining $\pi(H)-1$ independent signs cost a half each. Its rational character expansion has absolute coefficient sum one, so the [Dirichlet GRH prime sum](definite-conic-obstruction.md#uniform-count-for-a-growing-family) has error $O(\sqrt X(\log X+H)^2)$. For $H=\lfloor(1/(2\log2)-\epsilon)\log X\,\log\log X\rfloor$ the main term in $(X,2X)$ dominates. Here most of the individual norm equations are already arithmetically impossible, whereas (1) supplies positive integer solutions to every equation outside the chosen window.
