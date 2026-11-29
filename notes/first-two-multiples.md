# Fixed curves can miss both a prime and its double

Research draft, November 29, 2026. The argument uses the conic classification and the prime-generator argument in the [earlier theorem on algebraic curves](background.md#why-finitely-many-algebraic-curves-cannot-settle-the-cutoff). It awaits independent review.

**Proposition.** Fix finitely many algebraic curves over $\mathbb Q$ on the projective handshake surface. For a positive lower proportion of primes $p$, none of the curves contains a positive reversal with distinct slips at either $p$ or $2p$. For almost every prime there is a reversal at $p$ and therefore at $2p$. The finite list thus misses both even among a positive proportion of primes where both are possible.

The extension from one multiple to two turns on a single configuration of two guests. We allow rooms to be empty when taking a limit of positive histories.

## The only extra boundary configuration

With two guests, a history having all guests in one room gives slips $0,0$. A history spreading them over two rooms gives either $1,0$ or $0,1$. Apart from a pair of vertices, a weak reversal therefore has, up to symmetry, the form

$$
                 (a,b,c)=(1,0,1),\qquad (u,v,w)=(1,1,0).
$$

No smooth rational conic on the surface containing valid histories can approach this point through valid histories. Write $s=a/(u+v),\ t=u/(a+b)$. At the point these are $1/2,1$. All four choices of opening ratio are $1/2,0,1,1$. A constant positive opening ratio along such a conic would have to be $1/2$, since the value one forces an empty room throughout. For $s=1/2$, the admissible slopes satisfy $0<t<2/3$. This excludes the point.

When all four ratios vary, the earlier conic classification places the graph of $s,t$ in one of two pencils

$$
          \alpha st+\beta(s+t-1)=0,\qquad
          \alpha(st+s-1)+\beta(t-s)=0.
$$

The member of the first pencil through $(1/2,1)$ has equation $(s-1)(t-1)=0$ and is reducible. The member of the second has $s(t+1)=1$. On it the second opening room in the first history vanishes identically, by the factor $1-s-st$ in the room formula. Thus no valid conic approaches the two-guest configuration. The earlier proof already excludes vertices. The compact real closure of each conic's valid proportions consequently has positive distance from every weak integral configuration after normalization to total one or two.

## Transferring a prime representation to a small total

Fix $j\in\{1,2\}$ and a witness at $jp$ with $p>2$. Its primitive population is $ip$ for $i=1$ or $2$, since a common factor divisible by $p$ would give a positive reversal at population at most two. Points on curves of degree at least three contribute $O(X^{2/3})$ through height $2X$ per curve by Walsh's bound. The earlier line argument rules out lines containing an interval of valid histories. It remains to handle the smooth conics. [Walsh, Theorem 1.1](https://arxiv.org/pdf/1308.0574#page=1)

For a conic write its six integral binary quadratic room forms as $Q_j(v)$, with common population form $N(v)$ and primitive parameter $v\in\mathbb Z^2$. If $N(v)=gip$ at a primitive witness, its signed content $g$ divides a fixed constant $U$ and $\|v\|^2\ll |g|ip$, as in the earlier proof. A rationally split $N$ cannot yield such a prime for large $p$, since it would divide a nonzero linear factor of size $O(\sqrt p)$.

For the other forms use their fixed quadratic fields. Choose a common modulus so that the matrices on their parameter lattices of the prime generators below are the identity modulo every $U$. Mitsui's prime element theorem supplies a positive lower proportion of split primes for which either generator over $p$ in each field acts by a matrix $S$ with $S/\sqrt p$ arbitrarily close to the identity. The same prime works on all the conics, by taking relative norms from the compositum. At a representation at $ip$, one of the two matrices gives $v=S v_0$ with $v_0$ integral, since $p\mid N(v)$. Now $N(v_0)=gi$ and $Q_j(v_0)/g$ are integers by the matrix congruence. They satisfy the reversal identities. They are uniformly close to the original rooms divided by $p$, by the height bound and $i\le2$. [Complete lattice argument](background.md#why-finitely-many-algebraic-curves-cannot-settle-the-cutoff) · [Mitsui's prime element theorem with congruence conditions](https://arxiv.org/pdf/2209.11816#page=10)

Choosing the neighborhood sufficiently small makes these integers nonnegative. They give a weak integral configuration at total $i$. By the positive distance just proved, its room proportions cannot be this close to the valid part of any of the finitely many conics. This excludes all conics at both multiples on the selected primes. Removing the density-zero contribution from the higher-degree curves proves the proposition.

## An explicit limit to this argument at the third multiple

The same neighborhood of the identity can actually produce a reversal at $3p$. In $\mathbb Q(\sqrt{265})$, suppose $p=N(a+b\sqrt{265})$ with $a,b\in\mathbb Z$, $b>0$, and $a>25b$. The two conjugates of a prime generator close to the same positive real number give such a choice of sign if the generator is one modulo $2{\cal O}_K$. For the ratio $1/3$, set $x=a-13b,\ y=a-19b$. Then $1<x/y<2$ and

$$
                 8(y^2-x^2)-3xy=-3(a^2-265b^2)=-3p .
$$

This entire open interval gives positive rooms after changing their common sign, with different slips. Thus every such prime has a $3p$ reversal from this one ratio. It comes from the boundary triple $(1,0,2),(1,2,0)$ at total three. Proving simultaneous failure at three multiples would require a different choice of primes.
