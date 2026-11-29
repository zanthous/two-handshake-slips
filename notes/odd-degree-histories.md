# Polynomial histories of every odd degree

**Theorem.** For every odd integer $e\ge3$ there are six rational polynomials of degree at most $e$, at least one of exact degree $e$, giving two normalized histories with reversed slips. All rooms are positive and the slips distinct on a nonempty real interval. For every sufficiently large integer $b$ coprime to 30, they give at least $c_e\varphi(b)$ distinct reversible slip pairs with **primitive** rooms at exactly $b^e$, for some $c_e>0$. Consequently for any fixed positive exponent having an odd divisor greater than one, all sufficiently large bases coprime to 30 have a primitive reversal at that exact power. The threshold and constant can depend on the exponent. This is a research draft.

At $19^5=2,476,099$, take $s=15/19$. The two histories are $(1,751,415,326,344,398,340)$ and $(474,615,1,743,844,257,640)$. Their six sizes have gcd one. A degree-seven example has $s=1/163$ and total $163^7$. The verifier evaluates the matrices homogeneously and checks positivity, total, both products, distinct slips and gcd with integer arithmetic. It also gives checked examples at degrees 9, 11 and 13 with $(b,m)=(241,225),(5377,4),(3797,3375)$, respectively. [Integer verifier](../verification/polynomial_histories.py)

## An integer matrix that preserves the population up to a constant

Fix the first opening ratio $s$, and write the second one as $t=V/U$. Put

$$
 F_s(V,U)=(1-s^2)(U^2-V^2)-sUV,\qquad X=8s^2-7,
$$

$$
 M=\begin{pmatrix}X+4s&8(s^2-1)\\8(s^2-1)&X-4s\end{pmatrix}.
$$

The polynomial identity $X^2-16(4s^4-7s^2+4)=-15$ gives $\det M=-15$. Direct multiplication gives $F_s(Mv)=-15F_s(v)$, and the same identity holds for the adjugate $M^\#$. Starting with $v_0=(1,1)$, put $(V,U)=M^jv_0$ or $(M^\#)^jv_0$, $j\ge1$. In either case $F_s(V,U)=-(-15)^j s$. There is no common zero of $V,U$, since the matrices have nonzero constant determinant.

Use these six raw rooms, dividing each by $F_s(V,U)$:

$$
\begin{aligned}
 &s[(1-s)U^2-V^2],\quad (U-V)((1-s)U-sV),\quad (1-s)V(U-(1+s)V),\\
 &V((1-s^2)U-V),\quad (1-s)U(U-(1+s)V),\quad s(U-V)((1-s)U-sV).
\end{aligned}
$$

Their two sums equal $F_s$, and the handshake product identities follow by expansion. Every numerator vanishes at $s=0$ because $M(0)^jv_0=(-15)^jv_0$ and $(M^\#(0))^jv_0=v_0$. Thus the normalized rooms are polynomials in $15^{-j}\mathbb Z[s]$, meaning that multiplying any coefficient by $15^j$ makes it integral.

For $M^j$, both coordinates have degree $2j$ and leading coefficient $16^j$, by the leading matrix $8\bigl(\begin{smallmatrix}1&1\\1&1\end{smallmatrix}\bigr)$. For the adjugate, its first iterate is $(1-4s,1+4s)$; at subsequent steps the opposite leading coefficients are multiplied by 16. The degrees are $2j-1$. The largest normalized room degree is $2\deg U+1$, reached by the first room with leading coefficient $(\operatorname{lc}U)^2/(-15)^j$. This gives $4j+1$ and $4j-1$ respectively. The latter at $j=1$ is the earlier [cubic family](../verification/cube_seatings.py).

## Where the histories are positive

For fixed $0<s<1$, a sufficiently small positive $t$ gives positive rooms and distinct slips from the displayed formulas. For $1/2<s<1$, the same holds for $t$ sufficiently close to 1 from below: all raw rooms then have negative sign and at $t=1$ exactly one of the two slip products vanishes.

For an odd positive power of $M$, let $s_0=\sqrt{7/8}$, where $M^2=15I$. The first coordinate of $M^jv_0$ is negative at zero and positive at $s_0$, since $M(s_0)v_0=(4s_0-1,-4s_0-1)$. At a sign-changing zero in between, $U\ne0$, giving arbitrarily small positive $t$ near that value of $s$. For $j=2k$, the ratio equals 1 at $s_0$ and crosses 1 there. Indeed $M^2=2XM+15I$, whose derivative at $s_0$ is $2X'(s_0)M(s_0)$; it takes $v_0$ to a vector with unequal coordinates. The product rule for its $k$-th power preserves this nonzero projective derivative.

For the adjugate powers, $t(0)=1$ and $t'(0)=((-15)^j-1)/2$. Direct differentiation of one projective step sends the incoming slope $\lambda$ to $-15\lambda-8$, starting at zero. The resulting slope is less than $-1$ or greater than zero. If $t=1+\lambda s+O(s^2)$ with either such slope, the six raw rooms, for $s>0$ small, all have the same sign. The first normalized opening room tends to zero while both normalized opening rooms of the other history have positive limits. The slips are distinct. This proves the real assertion for all the degrees.

## Exact primitive denominators

For $M^j$ the six normalized polynomials take integer values at $s=0$. After canceling $s$, their values are the first derivatives of the raw numerators divided by $-(-15)^j$. Each term in those derivatives has an undifferentiated factor $U(0)$ or $V(0)$, both $(-15)^j$. Thus $s\equiv0\bmod15^j$ is an integral local class at 3 and 5.

For the adjugate powers, choose $s\equiv1\bmod3^j,\ s\equiv2\bmod5^j$. At $s=1$ the matrix is $\operatorname{diag}(-3,5)$, so $t=(-3/5)^j$, and the normalized rooms specialize to $t,1-t,0,t,0,1-t$. They are 3-adic integers. At $s=2$, $X=25$ and $(M^\#)^2/5=10M^\#+3I$. For $j=2k$, both coordinates are divisible by $5^k$. For $j=2k+1$, divide both by $5^k$; their ratio modulo 5 is that of $M^\#(2)v_0=(-7,9)$, which is 2. At $s=t=2\bmod5$ all six raw numerators vanish, giving the remaining factor of 5. This proves 5-adic integrality also in odd degree of iteration. Since the polynomial coefficients have denominators dividing $15^j$, the stated residue classes suffice throughout.

Take $s=m/b$ in a fixed subinterval of positivity, with $(m,b)=1$. Impose the indicated class on $m/b\bmod15^j$, possible since $(b,30)=1$. Multiplication by $b^e$ now gives integral rooms. At each prime dividing $b$ the first scaled room reduces to its leading coefficient times $m^e$, a unit because that coefficient has prime support only at 2, 3 and 5. Since the six-room gcd divides their population $b^e$, it equals one.

Inclusion-exclusion gives $|I|\varphi(b)/15^j+O(2^{\omega(b)})$ choices of $m$ in the chosen interval $I$. This is $\gg_e\varphi(b)$ for large $b$. An unordered slip pair comes from at most 32 marked choices: there are two orders, at most two possible final rooms for a given second slip, and at most two marked first rooms for each history. Once the marked histories are fixed, $s$ is determined. This proves the multiplicity bound. For a general exponent with odd divisor $d\ge3$, apply the theorem to exponent $d$ and base $b^{e/d}$.
