# A binary cubic that gives prime reversals with six growing parameters

Research draft, November 29, 2026. The argument combines an explicit family of rooms with a published prime-values theorem. Its application here awaits independent review.

There are infinitely many prime populations with a reversal whose **six rational conic parameters** all have height at least a constant times $p^{1/3}$. These six consist of the four marked opening ratios and the other two conic pencils. The bound concerns the same reversal throughout. Other reversals at that prime may use smaller parameters. In the positive definite families considered separately, one of the two extra conic parameters is held fixed. [Large opening fields at typical primes](large-opening-fields.md)

## The integer family

Set $s=X/Y$ and $t=1-2X/Y$. Substitution in the room formulas gives a common factor $X$; after division the rooms are

$$
\begin{aligned}
 a&=XY(3Y-4X), & b&=2Y(Y^2-2XY+2X^2), & c&=(Y-X)(Y-2X)(Y+2X),\\
 u&=(Y-2X)Y(2Y-X), & v&=(Y-X)Y(Y+2X), & w&=2X(Y^2-2XY+2X^2).
\end{aligned}
$$

The population is the fixed primitive binary cubic

$$
            F(X,Y)=4X^3-4X^2Y-2XY^2+3Y^3.
$$

The two product equalities hold identically. Near $X/Y=2/5$ all rooms are positive and the slips differ. At $X=2,Y=5$ the population is 227 and the histories are $(70,130,27)$ and $(40,135,52)$. The identity $9F=4(2Y-X)^3-5(Y-2X)^3$ gives a diagonal cubic description of the same populations.

The cubic is irreducible over $\mathbb Q$ by the rational root test, and $F(1,0)=4,\ F(0,1)=3$ rule out a fixed prime divisor. Apply the unimodular substitution $(X,Y)=(m+n,2m+3n)$. The new form takes the positive value 227 at $(1,1)$. Heath-Brown and Moroz's Theorem 2.1 counts distinct primes represented with $m,n\in(B,B(1+(\log B)^{-c})]$ for a fixed $c>0$. It gives $\gg B^2/(\log B)^{1+2c}$ primes. Here $X/Y\to2/5$, $p\asymp B^3$, and a prime value forces $\gcd(X,Y)=1$. In particular the number of primes up to $P$ obtained in this way is at least $P^{2/3}/(\log P)^{O(1)}$ for large $P$. [Heath-Brown and Moroz, Theorem 2.1](https://ora.ox.ac.uk/objects/uuid%3Ae1fc87e1-42f5-4827-9b1e-acbc13c8bc99/files/m55653d0698350e03b318cdbb5ef1eccc)

The four marked ratios are $s,\ 2(1-2s+2s^2)/(3-4s),\ 1-2s,\ (1-s)(1+2s)/(2-s)$. The other two conic parameters can be taken as $(1-s-t)/(st)=1/(1-2s)$ and $(s-t)/(st+s-1)=(3s-1)/(-2s^2+2s-1)$. These rational functions have degrees $1,2,1,2,1,2$, respectively. In each reduced homogeneous pair the polynomial resultant is nonzero. On primitive $(X,Y)$ their evaluations have bounded gcd and sizes comparable to $B$ or $B^2$. This proves the six-parameter height assertion.

## The four quadratic fields

Fix $\epsilon>0$. All but a proportion tending to zero of the prime values in the Heath-Brown–Moroz boxes have every opening squarefree part $k_i>p^{2/3-\epsilon}$. Indeed a given marked ratio has at most two preimages $X/Y$; its height is $O(B^2)$. The uniform twist estimate counts only $B^{2-3\epsilon+o(1)}$ possible ratios with $k_i\ll B^{2-3\epsilon}$, fewer than the prime count. The four discriminant polynomials have degrees $4,8,4,8$, are squarefree, and have no common projective zeros in pairs. Their pairwise gcds on primitive inputs are bounded by fixed resultants. Consequently their four square classes are independent for sufficiently large $p$ in this subset. [Uniform twist estimate](large-opening-fields.md#a-uniform-bound-for-ratios-in-one-square-class) · [Symbolic polynomial checks](../verification/large_opening_fields.py)

At $X=794,Y=2001$ the population is the prime $14{,}633{,}919{,}407$. Its histories are $(4491520638,8353314570,1789084199)$ and $(2651132904,8668177923,3314608580)$. The *smallest* squarefree part among the fifteen nonempty products of opening discriminants is $12{,}012{,}007{,}402{,}834$, already larger than the population. The script verifies primality, the rooms and all fifteen square classes by exact integer arithmetic.

There is also a plane form behind this slice. In the general room formulas take $s=Y/X,\ t=1-Y/Z$ and cancel the common factor $Y$. The raw population becomes the ternary cubic $(X^2-Y^2)(2Z-Y)-XZ(Z-Y)$. At $Z=X/2$ four times that cubic is $F(Y,X)$. The arbitrary-prime problem includes a variable common divisor of the raw rooms; the prime-values theorem used for this slice does not prescribe a particular prime.
