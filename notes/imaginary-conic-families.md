# Positive definite conics suffice at almost every prime

Research draft, November 29, 2026. This proof supports the simultaneous large-field theorem. It uses prime equidistribution in fixed number fields and has no effective pointwise conclusion. It awaits independent review.

Let $s=a/(p-w)$ and $t=u/(p-c)$ be the opening ratios marked by one room in each history. This note uses the family of conics indexed by $\kappa=(1-s-t)/(st)$. We prove that for each $\epsilon>0$ and integer $m\ge1$, some fixed finite list of rational $\kappa$'s serves at least $m$ times at a set of primes of lower relative density $>1-\epsilon$. A success here uses integral positive rooms, distinct slips, and a positive definite quadratic form taking the value $p$ itself.

## Rooms and forms

Write $\kappa=k/l$, with $k,l$ coprime positive, and $s=X/Y,\ t=l(Y-X)/(kX+lY)$. One choice of rooms is

$$
\begin{aligned}
 a&=X[k^2X+(2kl+l^2)Y],& b&=(k+l)Y[(k-l)X+lY],&
 c&=l(kY+lX)(Y-X),\\
 u&=l(Y-X)[kX+(k+l)Y],& v&=(kX+lY)(lX+kY),&
 w&=(k+l)X[(k-l)X+lY].
\end{aligned}
$$

Both histories have population

$$
 Q_{k,l}(X,Y)=(k^2-l^2)X^2+(k^2+kl+l^2)XY+(2kl+l^2)Y^2.
$$

The product identities follow by multiplication. Its discriminant is

$$
 D(k,l)=(k^2-5kl-5l^2)(k^2-kl-l^2).
$$

At $\kappa=2,\ s=2/5$ all rooms are positive with unequal slips, and $D(2,1)=-11$. Choose fixed small open intervals about these two real numbers. Throughout their closures the rooms stay positive with unequal slips, $Q$ is positive definite, and $-D\asymp l^4$. In a complex norm realization of $Q$, the $s$-interval occupies an angular arc of length bounded away from zero uniformly. Indeed the real linear map can be taken to be $(X,Y)\mapsto AX+(B+i\sqrt{|D|})Y/2$ for $Q=AX^2+BXY+CY^2$. After division by $l^2$ its matrix and inverse range over compact sets of invertible matrices.

The four opening ratios in this order are

$$
 s,\qquad \frac{(k+l)((k-l)s+l)}{k^2s+2kl+l^2},\qquad
 \frac{l(1-s)}{ks+l},\qquad \frac{ls+k}{ks+k+l}.
$$

At $\kappa=2$ their four discriminant quartics in $X,Y$ have nonzero pairwise resultants. Their linear determinants are also nonzero. These properties continue on shrinking the $\kappa$-interval. [Exact checks at 2](../verification/large_opening_fields.py) · [Simultaneous square classes](large-opening-fields.md)

## A supply of squarefree discriminants with little common ramification

Fix a large integer $W$. At scale $H=10^j$ take $H<l\le2H$ and $k/l$ in the chosen interval. At least $cH^2/(\log W)^4$ pairs at every sufficiently large $H$ yield **distinct** squarefree negative $D(k,l)$, all with prime factors above $W$ and satisfying

$$
                         \sum_{\ell\mid D}1/\ell\le W^{-1/2}.
\tag{1}
$$

The constant $c>0$ is independent of large $W$. Here and below the scale threshold may depend on $W$. To see the supply, impose $D\ne0\bmod\ell$ for $\ell\le W$. For each $\ell>5$ there are at most four projective roots and at most $1+4(\ell-1)$ affine zeros. There is a nonzero value at every prime, for instance $D(1,0)=1$. The Chinese remainder theorem and Mertens' theorem give a fraction $\gg1/(\log W)^4$ of lattice points in our fixed polygon as $H\to\infty$ with $W$ fixed. Common coordinate divisors greater than $W$ cost $O(H^2/W+H)$.

For primitive pairs the two quadratic factors of $D$ are coprime: any common odd prime divides $4l(k+l)$, which is incompatible with a common zero, and both factors are odd. At $\ell>5$ all roots are simple. If $\ell^2\mid D$, then $\ell^2$ divides a single quadratic factor of size $O(H^2)$, so $\ell\ll H$. As in the lattice proof, each of the at most four projective lines modulo $\ell^2$ contains $O(1+H^2/\ell^2)$ primitive pairs. Summing over $\ell>W$ costs $O(H+H^2/W)$.

Across the primitive pairs the sum of $\sum_{\ell>W,\,\ell\mid D}1/\ell$ is $O(H^2/W+H+\log H)$. For $\ell\le H$ use $O(1+H^2/\ell)$ pairs per projective line modulo $\ell$. For larger primes each $D$ has only a bounded number of factors above $H$. Thus the loss from enforcing (1) is $O(H^2/\sqrt W+o_W(H^2))$.

Finally the quartic is nonsingular and its group of rational linear automorphisms is finite. The estimate of Stewart and Xiao for representations outside these automorphism orbits discards $O(H^{2-\eta})$ pairs for some $\eta>0$. One may also use their displayed estimate (2.10) at $Z=O(H^4)$: its quartic exponent $64/136<1/2$, and the divisor bound for representations of an individual value absorbs $Z^{o(1)}$. Keep one representative per orbit. Distinct scales have disjoint absolute-value ranges, after restricting to the $\kappa$-interval close to 2. This proves the supply. Each resulting $D$ is a negative fundamental discriminant, since it is squarefree and as a quadratic-form discriminant it is $1\bmod4$. Its form $Q$ is primitive. [Stewart and Xiao, §2](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/ontherep35.pdf)

## The prime averages

Let $Y_i(p)$ count representations of $p$ by the selected form $i$ in our open angular interval. For each fixed $i$, it is at most four, apart from finitely many primes, by the ideal correspondence for a primitive form of fundamental negative discriminant. The units are $\pm1$. The prime ideal theorem for a fixed ideal class and angular interval gives

$$
 \mu_i=\mathbb E Y_i \asymp h(D_i)^{-1}
                    \gg (H^2\log(2H))^{-1}.
$$

Here $\mathbb E$ means the limiting average over rational primes, and the constants are uniform in the *main term* because the angular length is bounded below and above. The class number formula and $L(1,\chi_{D_i})\ll\log |D_i|$ give the inequality. Only finite lists enter an actual prime average. [Imaginary quadratic angular prime ideal theorem](https://pure.royalholloway.ac.uk/files/6351197/S0002_9947_03_03104_0.pdf)

For two distinct selected fields the joint average satisfies

$$
  \mathbb E(Y_iY_j)\le2^{\omega(\gcd(|D_i|,|D_j|))}\,\mu_i\mu_j,
                \qquad
  \mathbb E(Y_iY_j)=\mu_i\mu_j\quad\text{if }(D_i,D_j)=1 .
\tag{2}
$$

Here are details of the possible dependence. The Hilbert class fields of the two quadratic fields are generalized dihedral over $\mathbb Q$. Their intersection is elementary multiquadratic. Indeed, if a common quotient is nonabelian, the image of the abelian rotation subgroup has index two and its fixed quadratic field survives in the intersection. All elements outside that subgroup are involutions. Two different such rotation subgroups $A,B$ are impossible: an element of $A\setminus B$ commutes with $A\cap B$ and acts there by inversion, while every element of $A\setminus B$ is itself an involution. This forces exponent two on all of $A$, and an abelian common quotient. If the subgroups agree, their fixed quadratic fields agree, excluded here. Every abelian quotient of a generalized dihedral group is elementary of exponent two. The intersection ramifies only at common divisors of the odd discriminants, so its degree is at most $2^{\omega(\gcd)}$ by quadratic discriminant theory.

For the angular part pass to the biquadratic compositum. Each compatible pair of degree-one prime ideals over $p$ corresponds to a degree-one prime of that compositum. The finite class restrictions have the fiber-product distribution from Artin reciprocity or Chebotarev in the compositum of the two Hilbert class fields. Conditioning on one common field can increase the product mean by at most its degree. Conditional on any permissible finite class, the two angular coordinates are jointly uniform: on the two complex arguments of a generator of the biquadratic field the relative norm maps take sum and difference, up to signs. These maps have full rank on the product of circles. Equivalently, every nonconstant angular Fourier character remains nontrivial at infinity, so its fixed-field Hecke prime average vanishes. These assertions also hold for angular intervals by continuous upper and lower approximation. This proves (2). [Class-character norm interactions](https://web.stanford.edu/~joaoccv/primes.pdf) · [The real-quadratic version](background.md#the-exact-dependence-of-two-ratios)

## Summing the covariances

At scale $H$ take $a_i=1/(H^2\log H)$, $b_i=a_i/\mu_i=O(1)$. Let $Z(p)=\sum_i b_iY_i(p)$, $M=\sum_i a_i=\mathbb E Z$, using a finite set of consecutive large scales. For fixed $W$, $M\to\infty$ as scales are added because $\sum_j1/\log(10^j)$ diverges.

For one fixed $i$ and a scale $S\ge H$, expand $2^{\omega(\gcd)}-1$ as the sum over its nontrivial squarefree divisors $d$. The number of selected pairs at this scale divisible by $d$ in their discriminant is $O(4^{\omega(d)}(1+S^2/d))$. The projective roots combine by CRT to at most $4^{\omega(d)}$ determinant-$d$ lattices. In fact their denominators are units since $D(1,0)=1$. Hence

$$
 \sum_{j\text{ at }S}(2^{\omega(\gcd)}-1)
 \ll 5^{\omega(D_i)}
       + S^2\left(\prod_{\ell\mid D_i}(1+4/\ell)-1\right)
 \ll S^2/\sqrt W .
$$

For the last bound use (1), and $5^{\omega(D_i)}=H^{o(1)}$ for scales sufficiently large relative to $W$. Since the number of selected ratios at scale $S$ is $\gg S^2/(\log W)^4$, the off-diagonal excess in the weighted second moment, by ordering the two scales, is $O(M^2(\log W)^4/\sqrt W)$. The diagonal is $O(M)$ since $Y_i\le4$ and $b_i=O(1)$. Thus

$$
             \mathbb E (Z-M)^2
              \ll M+M^2(\log W)^4/\sqrt W .
$$

Each represented conic contributes at most a fixed constant to $Z$. Given $m,\epsilon$, choose $W$ large, then sufficiently many fixed scales that Chebyshev's inequality puts fewer than $\epsilon$ of the primes below the threshold corresponding to $m$ hits. All conics are now fixed when the prime bound tends to infinity. This proves the claim.
