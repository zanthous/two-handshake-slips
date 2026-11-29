# An elliptic curve whose exceptional twists occur in every reversal

For any positive reversal on a population coprime to 5, at least one of its four opening ratios gives a quadratic twist of $X_1(15)$ whose $L$-function has a zero of order **at least two** at its center. For a density-one set of prime populations, there are exact reversals for which **all four** twists have this property and their square classes are independent. The second assertion uses the earlier density-one argument. Neither assertion assumes a Riemann hypothesis or the Birch–Swinnerton-Dyer conjecture. These are research drafts.

The locations of these twists in the twist family are relevant to recent work. The October Goldfeld manuscript gives density zero for twists of analytic rank at least two among all signed squarefree parameters. Every successful seating at a prime above 5 must visit that exceptional set. The theorem about the typical twist gives no way to select the required member at a specified prime. In a separate November preprint, Naccarato bounds the analytic rank of some exceptional twists above as well as below. His upper bound assumes RH for elliptic-curve twist $L$-functions, beyond the Dirichlet GRH in the compact Lean proof. [Goldfeld manuscript](https://github.com/openai/math/tree/main/preprints/Goldfelds-analytic-density-conjecture-and-the-2-converse-for-elliptic-curves-October-7-2026) · [Naccarato, Theorem 1](https://arxiv.org/html/2611.21447v1#S1)

## The sign and the rational point

For $t=r/d>0$ in lowest terms let $D=\operatorname{sf}(\Delta(r,d))$, where $\Delta=(rd)^2+4(d^2-r^2)^2$. Write $4t^4-7t^2+4=Dz^2$. There is a rational point

$$
       (4Dt^2,\,4D^2tz)\quad\text{on}\quad
       E_D:\quad Y^2=X(X^2-7DX+16D^2).
$$

The curve $E_1$ has minimal equation $y^2+xy+y=x^3+x^2$, by putting $X=4(x+1),\,Y=8y+4(x+1)$. Its conductor is 15 and discriminant is $-15$. This is $X_1(15)$, Cremona label 15a8. Its rational group is cyclic of order four. In the displayed $X,Y$ coordinates the four points are the origin, $(0,0)$, and $(4,\pm4)$. Thus a positive rational $t\ne1$ cannot have $D=1$. In a history $a=u+v$ would force $b=w$ and $c=0$, excluding $t=1$ for each opening choice. [LMFDB curve and modular interpretation](https://www.lmfdb.org/EllipticCurve/Q/15a8/) · [Opening-ratio map](fixed-quadratic-fields.md)

For primitive $r,d$, $\Delta\equiv(r^2+d^2)^2\equiv1\bmod3$, so $(D/3)=1$. Modulo 5 we have $\Delta\equiv4(r^2+d^2)^2$. If $r^2+d^2\equiv0\bmod5$ then $5\nmid rd$ and $\Delta=4(r^2+d^2)^2-15r^2d^2$ has 5-adic valuation exactly one. Thus $5\mid D$ precisely when $t$ is a 5-adic unit reducing to $2$ or $-2$. If $5\nmid D$, then $(D/5)=1$ as well.

In fact the sign of the functional equation is

$$
                  w(E_D)=(-1)^{\mathbf1_{5\mid D}} .
$$

The base curve has root number $+1$, with nonsplit multiplicative reduction at 3 and split multiplicative reduction at 5. When $5\nmid D$, the fundamental discriminant of the twist is prime to 15 and the coprime twist formula multiplies the sign by $(D/3)(D/5)=1$. Powers of 4 in a fundamental discriminant have no effect on these symbols. For $D=5D'$, start with $E_5$, of conductor 75. Its root number is $+1$: the unramified twist at 3 changes nonsplit to split, the additive potentially multiplicative local root number at 5 is $(-1/5)=1$, and the sign at infinity is $-1$. Twisting by $D'$ multiplies by $(D'/3)=-1$, since $(D/3)=1$ and $(5/3)=-1$. [Local root-number formulas and quadratic twists, section 4](https://arxiv.org/html/2610.31925v2#S4)

If $5\nmid D$, there is an odd prime $\ell\ge17$ dividing $D$. Indeed $D=2$ is excluded modulo 3, and the odd prime factors away from 5 are $1,17,49,53\bmod60$, by the four projective roots $(\pm\sqrt{15}\pm\sqrt{-1})/4$. Over $\mathbb Q(\sqrt D)$ the point maps to the base curve and quadratic conjugation acts on it by negation. At $\ell$ this extension is ramified while $E_1$ has good reduction, so inertia fixes all prime-to-$\ell$ torsion of $E_1$. Any rational prime-to-$\ell$ torsion point on the twist must therefore have order dividing two. Mazur's theorem rules out rational $\ell$-torsion since $\ell\ge17$. Our point has $Y\ne0$, so it has infinite order. By the analytic rank-zero theorem of Gross–Zagier and Kolyvagin, $L(E_D,1)$ cannot be nonzero. Its sign $+1$ makes the order of vanishing even. This proves the analytic rank lower bound, while the argument gives an unconditional **algebraic** rank lower bound of one. [Rank-zero theorem stated as Theorem 4.10](https://arxiv.org/html/2610.31925v2#S4)

## Why at least one of the four openings qualifies

Write $S=a+b,\ T=u+v$. Suppose all four reduced ratios $a/T,b/T,u/S,v/S$ have 5 in their opening class. Each reduces to $2$ or $-2$ over $\mathbb F_5$. The two sums $S/T,T/S$ are integral at 5, hence both are units. The only nonzero sums of two elements of $\{2,-2\}$ are $4,-4$, each obtained with the two summands equal. After dividing the opening rooms and their sums by their common power of 5, we have $a=b=S/2,\ u=v=T/2,\ S/T=\pm1$ modulo 5. The same scaling keeps $c=uv/S$ and $w=ab/T$ integral at 5. Thus $S+c=S+T^2/(4S)\equiv0\bmod5$. In particular 5 divides the original integer population. This proves the first assertion by contraposition.

At 227 guests the histories $(40,135,52)$ and $(70,130,27)$ give slips 5,400 and 9,100 in opposite orders. Their opening ratios $1/5,27/40,2/5,26/35$ have squarefree classes $2329,1050241,466,508426$, respectively. All four associated $L$-functions have a central zero of order at least two.

In the complete catalogue through ten million, the counts of slip pairs with zero, one, two, three, and four negative signs are respectively **3,471,207; 5,216,863; 5,668,900; 4,338,995; 0**. Among 664,524 successful primes, 655,749 have a pair with all four signs positive. The largest successful prime in the range with no such pair is 9,997,133. The calculation uses only division by powers of five and checks fraction reconstruction independently at three entries of each of the hundred catalogue blocks. [Reproduce the counts](../verification/opening_sign_census.py)

There is also a pointwise statement before requiring an exact reversal. For **every** sufficiently large prime $p$, the [three-ratio construction](splitting-opening-triples.md) supplies $H^{2/7-o(1)}$ distinct opening twists of analytic rank at least two on which the Frobenius trace at $p$ equals that of $X_1(15)$, with at least $H^\eta$ independent square classes. Here $H\le p$ tends to infinity. In that proof add $a\equiv b\equiv1\bmod5$ to the fixed congruences. At the base point $a=b=1$ all three ratios are 5-adic units congruent to 1 and none of their discriminants vanish modulo 5. The extra fixed congruence preserves the counts and lower-bound sieve. Each selected class is a nonzero square at $p$, so the local quadratic twist there is trivial. The positive histories passing simultaneous local tests still exist by the cited construction. Producing an exact reversal at that same $p$ is the outstanding step.

## Four independent twists at almost every prime

Use the forms $Q_{k,l}(X,Y)$, the six room formulas, and the angular intervals in the [definite-conic argument](imaginary-conic-families.md). Keep $k,l$ odd, $l\equiv1,\ k\equiv-1\bmod5$. The squarefree-discriminant supply in that argument still works: these are fixed positive-density local conditions, its discriminant $D_0=(k^2-5kl-5l^2)(k^2-kl-l^2)$ is a unit at 2 and 5, and all the other local restrictions are unchanged. In what follows $D_0<0$ denotes this fundamental discriminant, distinct from the positive twist parameters.

Require $X\equiv0\bmod5$. For $Y$ a unit the four reduced opening ratios reduce projectively to $0,0,1,\infty$, none to $\pm2$. The four numerator-denominator pairs before reduction are

$$
 (X,Y),\quad ((k+l)((k-l)X+lY),\,k^2X+(2kl+l^2)Y),\quad
 (l(Y-X),\,kX+lY),\quad(lX+kY,\,kX+(k+l)Y).
$$

No pair vanishes in both components modulo 5 on the chosen class. The value $Q\equiv-l^2Y^2\bmod5$ is a nonzero square there.

For primes that are squares modulo 5 take the form $Q(5Z,Y)$. For primes that are nonsquares use the lattice $5\mid X,\ X\equiv Y\bmod2$, and take $Q(X,Y)/2$. On this lattice all six rooms are even by their formulas since $k,l$ are odd. Divide all six by two. The lattice has determinant ten, hence the new form has discriminant $25D_0$, exactly as in the first case. Both forms are primitive. At primes away from 2 and 5 this follows from the fundamental discriminant, at 2 from its oddness, and at 5 by the nonzero $Y^2$ coefficient on the corresponding lattice modulo 5. A represented prime above 5 forces $5\nmid Y$, and in the divided case has $(p/5)=-1$. These fixed linear changes and scalar factors preserve uniform lower bounds for the angular lengths in the complex norm coordinates.

For clarity, the second-moment proof needs one adjustment because the two forms use the order of conductor 5 in the field of discriminant $D_0$. Its class number is at most $6h(D_0)$. The ring class field contains $\mathbb Q(\sqrt5)$: the character $\mathfrak a\mapsto(N\mathfrak a/5)$ is trivial on principal ideals generated by elements congruent to a rational unit modulo 5, and corresponds over the quadratic field to adjoining $\sqrt5$. For two different discriminants the ring class fields are generalized dihedral over $\mathbb Q$. The common quotient argument in the earlier proof makes their intersection elementary abelian, of degree at most $2^{1+\omega(\gcd(|D_i|,|D_j|))}$ since ramification is confined to 5 and the common odd discriminant primes. Condition on the prescribed value of $(p/5)$. This removes the shared factor two from the bound on the ratio of the joint mean to the product of the means. In detail the single means and joint mean each double on passing to the appropriate half of the primes. When the discriminants are coprime the intersection is exactly $\mathbb Q(\sqrt5)$, and the conditional joint mean is the product. The angular norm characters remain independent as before. The variance and divergent sum of means therefore give arbitrarily many successful conics on a density-one set within each half.

Finally the four quartic opening forms are as in the [large-field estimates](large-opening-fields.md). The restriction to finite-index lattices and the fixed division of all rooms by two preserve their ratios and the existing square-divisor tail bound. On each fixed conic the original parameter height is still comparable with $\sqrt p$. One can thus preserve all four independent quadratic square classes, and even the simultaneous lower bounds on their 15 squarefree products stated there. This establishes the second assertion. The proof still permits infinitely many exceptional population primes.
