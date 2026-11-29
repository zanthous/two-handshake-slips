# What can be forced when the first two rooms are nearly equal?

Research draft, November 29, 2026. The arguments below apply at each sufficiently large prime. They await independent review.

Take a prime population $p$ and positive integer rooms $a,b,c$ with sum $p$. Choose the last room $w$ of the other history. We ask first for the exact equality $ab=w(p-w)$. For the second history to exist its two opening rooms must sum to $p-w$ and multiply to $c(p-c)$. The integer

$$
                         D_2=(p-w)^2-4c(p-c)
$$

must therefore be a square. If it is positive, the two roots are already positive real numbers. They are integers whenever $D_2$ is a square, since its parity modulo four fixes the parity of its square root. In what follows the two slips have different values.

**First equation.** For every large prime $p$ and every sufficiently large $M\le p/1000$, there are at least $c_0M\log M$ distinct integer quadruples $(a,b,c,w)$ with $1\le a-b\le M$ that meet the first equation and have $D_2>0$. Here $c_0>0$ is absolute. All four rooms and the two proposed real opening rooms stay a fixed positive fraction of $p$ away from zero.

**Second equation modulo the population.** At least $c_1 M$ such quadruples also have $D_2$ a nonzero square modulo $p$, with an absolute $c_1>0$. For $p^{2/3+\epsilon}\le M\le p/1000$, the number with this property is $\gg_\epsilon M\log p$.

The first equality is a special case of the surface in Stephan Baier's recent spectral counting theorem. His Theorem 3 gives an asymptotic for a smoothed count with $D=p^2$ in a range starting at $M=p^{71/96+\epsilon}$. We use a subset of elementary rotations to obtain a lower bound in a fixed angular sector down to arbitrarily slowly growing $M$. [Baier, Theorem 3](https://arxiv.org/html/2610.15706v3#S1.SS4)

## A choice of rotation gives both room sizes and an opening ratio

Put $z=a-b,\ X_1=p-c,\ X_2=2w-p$. The first equation becomes $X_1^2+X_2^2=p^2+z^2$. Take coprime positive integers $A,B$ with $1/20\le B/A\le1/5$, put $m=A^2+B^2$, and choose an odd $z$ satisfying

$$
  1\le z\le M,\qquad Az\equiv Bp\pmod m.
$$

The Gaussian integer $A+iB$ divides $p+iz$, since both coordinates of $(p+iz)(A-iB)$ are divisible by $m$. Rotate by $(A-iB)/(A+iB)$ to get

$$
 X_1=\frac{(A^2-B^2)p+2ABz}{m},\qquad
 X_2=\frac{(A^2-B^2)z-2ABp}{m}.
$$

These integers are odd, since their squares sum to $2\bmod4$. Recover $a,b=(X_1\pm z)/2,\ c=p-X_1,\ w=(p+X_2)/2$. Throughout the stated sector and $0<z/p\le1/1000$, the formulas give $0.004p<c<0.078p$ and $0.307p<w<0.452p$. Consequently $D_2>(0.548^2-4\cdot0.078\cdot0.922)p^2>0.01p^2$, and $w(p-w)>0.20p^2>c(p-c)$. The positive sum and product of the two real roots give a positive lower bound for both roots as a fraction of $p$. The marked opening ratio is $b/(p-w)=(A-B)/(A+B)$.

Each coprime direction with $m\le M/4$ yields $\gg M/m$ choices of $z$. Indeed, $(A,m)=1$. If $m$ is even the congruence makes $z$ odd, and if $m$ is odd we take alternate terms. Distinct choices give distinct quadruples. The quadruple fixes $z$ and the rotation of the nonzero number $p+iz$, hence fixes the reduced positive $B/A$. Each dyadic scale $A\asymp J$ contains $\gg J^2$ primitive directions in the sector, by elementary Möbius inversion in a fixed box. Each scale up to a constant times $\sqrt M$ therefore contributes $\gg M$ quadruples.

## Which rotations pass the test at $p$?

Reduction of the discriminant gives

$$
      4m^2D_2\equiv z^2 Q(A,B)\pmod p,\qquad
      Q(A,B)=(A^2-B^2)^2+64A^2B^2=A^4+62A^2B^2+B^4.
$$

This is exactly the opening-ratio discriminant $\Delta(A-B,A+B)$. Consider the three directions

| $A,B$ | Opening ratio | Squarefree part of $Q$ |
|---|---|---|
| $157,9$ | $74/83$ | $10$ |
| $5,1$ | $2/3$ | $34$ |
| $7,1$ | $3/4$ | $85$ |

The first comes from the third multiple of a point on the elliptic curve for field 10. All three lie strictly inside the real region $D_2>0$ at $z=0$. The product $10\cdot34\cdot85=170^2$ ensures a nonzero square in at least one row at every sufficiently large $p$. Taking the admissible $z$'s in this row proves the linear lower bound. Hensel lifting also gives square roots in $\mathbb Z_p$. [The field-10 multiples](fixed-quadratic-fields.md)

For the logarithmic factor, take disjoint square boxes of side $cJ$ inside the sector, one for each dyadic $J$ between $p^{1/3+\epsilon/8}$ and $p^{1/3+\epsilon/4}$, where $0<\epsilon<1/3$ and $c>0$ is fixed and small. In these boxes $m\le M/4$ for large $p$. Pierce and Xu's Corollaries 1.2–1.3 give $o_\epsilon(J^2)$ for the quadratic character sum of $Q$, uniformly over the boxes. Their admissibility condition holds at every sufficiently large prime: $Q$ has four distinct projective roots over the algebraic closure (the derivative test excludes $2,3,5$). Its squarefree part stays a polynomial depending on both variables under every invertible linear change. A homogeneous binary quartic depending on just one variable would have only one projective root. [Pierce and Xu, *Burgess bounds for short character sums evaluated at forms*](https://msp.org/ant/2020/14-7/ant-v14-n7-p08-s.pdf)

Zeros of $Q\bmod p$ occupy $O(J)$ lattice points of one box. Thus half the points, up to $o(J^2)$, yield a positive character. Elementary Möbius inversion gives primitive proportion $6/\pi^2>1/2$ in each box. A fixed positive fraction consequently satisfies both requirements. Each scale contributes $\gg M$ acceptable quadruples and there are $\gg_\epsilon\log p$ scales. Rena Chu's stronger $p^{1/4+\epsilon}$ box estimate assumes degree equal to the number of variables and independent linear factors. Here the degree is four in two variables. [Chu, Theorem 1.1](https://arxiv.org/html/2501.12325v1#S1.SS1)

## Exact examples

The enumeration below uses every primitive direction in the displayed sector with $4m\le M$. At each row it checks the room identities, the integer square test, and the discriminant formula. The samples describe only this sector and gap range.

| $p$ | $M$ | First equation and real region | Also a nonzero square modulo $p$ | Integer square |
|---:|---:|---:|---:|---:|
| 100,000,007 | 100,000 | 27,016 | 10,867 | 0 |
| 1,000,000,007 | 1,000,000 | 338,973 | 160,630 | 0 |

At the second prime one candidate passes the local square test at every prime through 61 and is rejected at 67. Its first history is $(475274765,474915378,49809864)$, the other final room is $344164485$, and $D_2=240804864729130276$. The program checks local squarehood after removing even powers of each test prime, including the odd-part test modulo eight at 2. [Exact verifier](../verification/projected_seatings.py) · [Simultaneously passing many tests](local-square-tests.md)
