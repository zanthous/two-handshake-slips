# A smaller exceptional set for exact reversals

Research draft, November 29, 2026. Let $R(n)$ be the number of distinct reversible pairs of slips at population $n$. For each exact reversal consider the four opening square classes $[\Delta(r,d)]$. Let $b(n)$ be the dimension of the span over $\mathbb F_2$ of all the classes obtained at $n$. There are absolute constants $c,\gamma>0$ such that, for every fixed $\epsilon>0$, all but

$$
                O_\epsilon\bigl(X\exp(-c(\log\log X)^2)\bigr)
                    \quad\text{integers }n\le X
$$

satisfy both $R(n)\ge(\log n)^{1/16-\epsilon}$ and $b(n)\ge(\log n)^\gamma$, apart from immaterial bounded $n$. On primes in $(X,2X]$ the exceptional count has the additional factor $1/\log X$. This strengthens the previous bound $O_A(X/(\log X)^A)$ for every fixed $A$. It still permits an infinite sequence of exceptional primes.

The argument extends the [disjoint-color argument](../handshake-slips.pdf#page=22) to a growing number of colors. The needed prime sums use a strip next to the line $\Re s=1$; no Riemann hypothesis appears in the final bound. This is an extension of the project's draft results and awaits independent review.

## Counting with a growing number of colors

Set $U=(\log X)^{1/4}$, $k=\lfloor(\log U)/16\rfloor$, and $m=\lfloor U^{1/4}\rfloor$. Retain the fixed sieve constants $B,R=5B$ of the earlier selection. At each geometrically spaced scale $e^{U/2}\le H\le e^U$ it supplies $\gg H^2/U$ distinct positive squarefree fundamental discriminants $D_i$ of opening ratios. Each has at most $R$ prime factors, all greater than $z_{\min}=\exp(U/(2B))$. For every ratio there are $m$ admissible contents and $L(1,\chi_{D_i})\ll\log U$. The selection can exclude one prescribed ramified prime, independently of its size. None of these constants depend on $k$.

Color the ramified primes independently with $k$ colors. A given discriminant is monochromatic of a specified color with probability at least $k^{-R}$. At a scale with $N\gg H^2/U$ choices, the variance of the retained count is $O_R(N(1+H^2/z_{\min}))$ as in the earlier proof. The probability of retaining less than half the guaranteed mean for a scale and color is $O_R(k^{2R}U/z_{\min})$. A union bound over $O(kU)$ choices gives one coloring with $\gg k^{-R}H^2/U$ ratios at each scale in each color.

Use the earlier weights $a_i=m/(H^2\log U)$, $b_i=a_i/\mu_i\ll1$, $Z_c=\sum b_iY_i$, and $M_c=\sum a_i\gg k^{-R}m/\log U$. Here $Y_i$ counts actual representations using positive smooth angular weights and satisfies $0\le Y_i\le8$. In particular $M_c>1$ for large $X$. Use the same polynomial $P_c$ majorizing $(1-Z_c/M_c)^2$, replacing $Y_i^2$ by $8Y_i$ on its diagonal. Its class-and-angle main term satisfies, with an absolute implied constant once $R$ is fixed,

$$
  0\le\mathcal L(P_c)
    \ll_R k^R\left(\frac{\log U}{U^{1/4}}+\frac{U}{z_{\min}}\right).
\tag{1}
$$

Indeed the diagonal contribution is $O(M_c)$ before division by $M_c^2$. At scale $S$ a previous $D_i$ shares a prime with $O_R(1+S^2/z_{\min})$ others. The number retained is $\gg k^{-R}S^2/U$. The joint mean for such a pair is at most $2^R$ times the independent one; for coprime pairs it is exactly the independent value. These give (1).

The main terms of products factor across colors, exactly as in the fixed-$k$ argument. The distinct color blocks use disjoint finite ramification and have linearly disjoint Galois class-field composita. The angular norm maps have independent real character directions for the distinct quadratic fields. A monomial involves at most two distinct fields per color, so the base field of its Hecke characters is a multiquadratic field $K$ of degree $n\le n_*=4^k\le U^{1/10}$. The remaining issue is uniformity in this growing degree.

## Uniform prime sums

The conductor-discriminant formula for a multiquadratic field gives $\log |d_K|\ll n kU$. Truncate each smooth angular expansion past frequency divided by regulator $\exp(100kU)$. The absolute sum of omitted coefficients per class-and-angle indicator is $O(e^{-100kU})$, using two or more derivatives of the same fixed bump. The total absolute coefficient sum of the indicator, with its class projection, is $O(1)$. Pulling at most $2k$ characters up by ideal norms and multiplying gives a finite-unramified unitary Hecke character $\psi$ on $K$. It is trivial on the positive scalar reals and its real archimedean parameters satisfy $\max_j|t_j|\ll k\exp(100kU)$. The same bounds up to an absolute factor apply to its square.

We record the degree dependence directly. For $|\tau|\le e^{U^2}$ put $\mathcal B=C n_*(U^2+kU+\log(2k))$ with a sufficiently large absolute $C$. The log discriminant plus $\sum_{j\le n}\log(3+|t_j+\tau|)$ for $\psi$, and the corresponding expression for $\psi^2$ at $2\tau$, are $O(\mathcal B)$. The Hadamard logarithmic derivative of the completed Hecke $L$-function gives, for $1<\sigma\le2$,

$$
 -\Re \frac{L'}{L}(\sigma+i\tau,\psi)
 \le {\bf1}_{\psi=1}\Re\frac1{\sigma+i\tau-1}
     +O(\mathcal B)-\sum_\rho\Re\frac1{\sigma+i\tau-\rho}.
\tag{2}
$$

The implied constant is absolute. The gamma factors are $n$ copies of $\Gamma_{\mathbb R}$ with imaginary shifts and parity 0 or 1. Each logarithmic derivative costs $O(\log(3+|t_j+\tau|))$ by Stirling's formula. The conductor term and the pole factor at zero obey the same bound. At $\sigma=2$, the Euler product costs $O(n)$, so (2) also bounds the number of zeros with $|\Im\rho-\tau|\le1$ by $O(\log |d_K|+\sum_j\log(4+|t_j|+|\tau|))$ at arbitrary height. [Michel, analytic properties and zero-free regions, Lecture 1](https://www.epfl.ch/labs/tan/wp-content/uploads/2018/10/Parkcitylectures.pdf) · [Iwaniec and Kowalski, Chapter 5](https://doi.org/10.1090/coll/053)

For clarity, (2) gives the required strip with absolute constants. If $\psi^2\ne1$, combine (2) for $\zeta_K,\psi,\psi^2$ at heights $0,\tau,2\tau$ with coefficients $3,4,1$. The Euler product gives a nonnegative left-hand side since $3+4\cos t+\cos 2t\ge0$. A zero $\beta+i\tau$ therefore gives $0\le 3/(\sigma-1)-4/(\sigma-\beta)+O(\mathcal B)$. Taking $\sigma=1+a/\mathcal B$ with small absolute $a$ excludes $\beta>1-a/(10\mathcal B)$. A possible norm-power pole is absent since the characters are trivial on positive scalars.

For $\psi^2=1$ and $|\tau|\ge b/\mathcal B$, use a small fixed $b>0$ and then $a$ sufficiently small relative to $b$. Extra real parts of pole terms at $\tau,2\tau$ are $O(a\mathcal B/b^2)$ and the same contradiction holds. At $|\tau|<b/\mathcal B$, a zero is a zero of $\zeta_F$ with $F=K$ for the trivial character, and with $F/K$ its quadratic class field otherwise. This extension is unramified at finite places and $\log |d_F|\le2\log |d_K|$. The real-axis version of (2) for $\zeta_F$ and positivity of $-\zeta'_F/\zeta_F(\sigma)$ allow at most one zero, counted with multiplicity, in $|1-\rho|<2b/\mathcal B$ when $b$ is sufficiently small. Indeed at $\sigma=1+a_0/\mathcal B$, first take $a_0>0$ small and then $b\ll a_0$; two zeros there would contribute more than $3\mathcal B/(2a_0)$ against a single pole of size $\mathcal B/a_0$. The zero must consequently be real.

The field $F$ is almost normal over $\mathbb Q$ because $K$ is Galois and $F/K$ is normal. Stark's descent in $1-1/(16\log|d_F|)\le\beta<1$ puts such a zero in a rational quadratic subfield. The case $F=\mathbb Q$ has no real zero in this range. All the possible quadratic conductors are bounded by $Q_*=\exp(C' n_* kU)$ with one absolute $C'$, fixed before the ratios are chosen. Landau–Page permits at most one primitive real Dirichlet character of conductor at most $Q_*$ with a zero above $1-c_0/\log Q_*$. Since $\mathcal B\gg n_*U^2$, the strip under discussion lies inside that region for large $X$. If this exceptional rational field exists, remove one prime of its discriminant from every selected $D_i$. All the fields $F$ above are then unramified there, and cannot contain it. Dirichlet GRH provides an alternative to the removal. This proves a uniform zero-free width $\gg1/\mathcal B$ at every required height. [Wong, statement of Stark's almost-normal descent on p. 291](https://www.math.nsysu.edu.tw/~pjwong/stuff/StarkGBS.pdf#page=4)

For the fixed smooth prime weight $w(p/X)\log p$, the explicit formula now has normalized error $O(\exp(-c_1 U^{19/10}))$ per character, after reducing $c_1>0$ if necessary. Indeed $(\log X)/\mathcal B\gg U^{19/10}$; the zero counts just obtained grow only logarithmically in the height, and $\widehat w$ has arbitrary fixed polynomial decay. The zeros above $e^{U^2}$ cost $O(\exp(-2U^2))$ by using four or more powers of decay. Prime powers and ideals of residue degree above one cost $O(n X^{-1/2}(\log X)^2)$ after normalization. Possible ramified rational primes are below the support.

There are at most $\exp((4+o(1))kU)$ choices of ratios and contents across all monomials in $\prod_cP_c$. For each choice the sum of the absolute retained Fourier and class coefficients is $O(1)^{2k}$, and the pointwise truncation error, allowing for $n$ degree-one ideals above a prime, is at most $\exp(-90kU)$ for large $X$. The $b_i$ are bounded and $M_c>1$. Since $kU=o(U^{19/10})$, the total errors are smaller than $\exp(-c_2(\log U)^2)$ for any fixed $c_2>0$ once $X$ is large. This verifies the product main term on the actual finite prime interval.

## Exact reversals at primes and at composite populations

For each color $Z_c\ll R(p)$, by the bounded multiplicity of a slip label. Also, if the span of the successful *selected* square classes has rank $s\le b(p)$, a basis of selected classes uses at most $Rs$ ramified primes in total. Each selected $D_i$ is squarefree, distinct and has at most $R$ factors. At most $O_R((1+s)^R)$ of the selected $D_i$ can therefore be successful, and $Z_c\ll_R(1+s)^R$. If either claimed lower bound on $R(p),b(p)$ fails (take, for example, $\gamma=1/(40R)$), then $Z_c\le M_c/2$ for all colors at large $X$. On such a prime $\prod_cP_c\ge4^{-k}$. Everywhere on the support the product is nonnegative.

By (1) and the uniform factorization, the fraction of bad primes in $(X,2X]$ is at most

$$
  \left(\frac{C_R k^R\log U}{U^{1/4}}\right)^k
   + O(\exp(-c_2(\log U)^2))
  \ll \exp(-c_3(\log\log X)^2).
$$

Here $4^k$ is absorbed into the constants and the truncation term. The prime count follows by the lower bound on the fixed weight in $[X,2X]$.

For the passage to all populations, choose $Y=X^{1/(\log\log X)^2}$. The $Y$-smooth integers up to $X$ number at most $X\exp(-(\log\log X)^2+O(\log\log X))$. Rankin's bound with $\sigma=1-1/\log Y$ gives this at once: $X^\sigma=X\exp(-(\log\log X)^2)$ and the Euler product over $p\le Y$ is $\exp(O(\log\log Y))$ since $p^{1-\sigma}\le e$. For the other integers use a prime factor $p>Y$. Scaling preserves both each distinct pair of slips and its opening ratios, so $R(n)\ge R(p)$, $b(n)\ge b(p)$. Use $\epsilon/2$ and a slightly larger exponent than the one finally claimed for $b(p)$ in the prime statement (the proof works for every $\gamma<1/(16R)$). The lower bounds at $p>Y$ then imply the claimed bounds at $n\le X$. The number of multiples of bad primes $p>Y$ is at most $X\sum_{p>Y,\,{\rm bad}}1/p$. Partial summation of the prime estimate bounds this by $X\exp(-c_4(\log\log Y)^2)$, with $\log\log Y\sim\log\log X$. This finishes the proof.
