# Removing base components which dominate one factor

**Status.** New argument proposed for the Picard bound. It uses the [independent differential construction](product.md), and the generic multiplicity estimate in [multiplicity.md](multiplicity.md). The argument combines the two-sided section transfer in [diagonal.md](diagonal.md) with a comparison of three ample models. The two factor models are necessary because an adjoint system may still have base along a curve on the original factor.

## Input and output

Use the notation of [product.md](product.md) up through the construction of the smooth projective factors $U_i$ with morphisms $\rho_i:U_i\to X$ and the semiample moving parts $M_i$. Write $h_i=\rho_i^*h$ and $U=U_1\times U_2$. We have $M_i=a'_i h_i-B_i$, with $B_i\ge0$ exceptional, $a'_i$ bounded. A multiple of $M_1+M_2$ has a subsystem $\mathcal V$ in degree $m$ after the two factor fixed divisors are removed. Assume the following properties.

1. Over the isomorphism open in $X$, the diagonal order of $\mathcal V$ is $m(2+s)$ with $1/4\le s\le1/2$. After blowing up the diagonal and removing this power, the residual system is free along the exceptional plane for very general diagonal points and does not vanish identically along the full exceptional bundle over any prime surface. Away from the diagonal no base component dominates both factors.
2. For every point on one modified factor, the support of the base in the opposite factor, outside the exceptional set of that factor, has dimension at most one. The base has no divisorial component. All blowups of individual factors are over subsets of dimension at most one on $X$.
3. On the geometric generic fibre over **either** factor, off the diagonal point, the base is finite and at every such point the order of the ideal is strictly less than $m$. This is the multiplicity input.
4. $1\le h^3\le2$ and $\epsilon(h;x)>1/7$ at very general points.

For the first item one starts with the system of order $1/4$ obtained by [the diagonal estimate](diagonal.md) and [simultaneous differentiation](mixed.md). Take its tenfold products before independent differentiation. By taking the selector volume sufficiently large the lost normalized order is less than $1/4$.

We shall obtain smooth projective varieties $X_i$ dominating the $U_i$ and a smooth projective sixfold $Y$, with projective birational morphisms $f_i:X_i\to X$ and $g:Y\to X_1\times X_2$. On $Y$ we construct an ample rational class
$$
D=A_1+A_2-tF-Z.
\tag{1}
$$
Here $A_i$ are ample classes on $X_i$, $A_i\ge h_i$ in nef order, $f_{i*}A_i=d_i h$ with $1\le d_i\le C$. There are smooth representatives with $D\ge (A_1+A_2)/2$, up to decreasing the absolute factor if necessary. $F$ is the ordinary exceptional divisor over the generic diagonal, $1/4\le t\le1$, and $Z$ is effective and $g$-exceptional. All further $g$-exceptional primes have proper image in both original factors. Those with four-dimensional centre on $X_1\times X_2$ lie over products of two exceptional surfaces. The model dominates $P=\operatorname{Bl}_\Delta(X^2)$ and there is no additional exceptional prime centred at the whole $E|_S$ in $P$ for a prime surface $S\subset X$. The construction is just the ordinary diagonal blowup over a general first or second coordinate, relative to the new product of factors.

## The factor models

Take $c=10$ and put
$$
L_i=K_{U_i}+M_i+c h_i,
$$
using the effective divisor of the pulled-back volume form. A general divided free representative of $M_i+c h_i$ makes a klt pair. The adjoint is big. By [BCHM, Theorem 1.2 and §3.6](https://arxiv.org/abs/math/0610203) we have an ample model $V_i$ and on a smooth common resolution $r_i:X_i\to U_i$, $\phi_i:X_i\to V_i$,
$$
r_i^*L_i=\phi_i^*P_i+G_i,\qquad P_i\text{ ample rational},\qquad
0\le G_i\le r_i^*K_{U_i}.
\tag{2}
$$
The equality uses compatible rational representatives. In fact $G_i$ is the fixed part per unit degree for large divisible multiples and is exceptional over $V_i$. A general member of the pulled-back free system plus the canonical divisor gives the upper bound. Thus $G_i$ is exceptional over $X$, and $f_{i*}\phi_i^*P_i=(a'_i+c)h$. All modifications to the smooth source can be taken to be isomorphisms away from codimension at least two on $X$.

The ample class $P_i$ has Seshadri constant at least $c/7$ at a very general point corresponding to $x\in X$. Indeed on $X_i$ it is the sum of $ch_i$, a semiample class and an effective divisor missing that point by (2). Every curve through the point on $V_i$ has strict transform there with the same multiplicity. Take the point inside the common isomorphism open.

In particular on the blowup of $U_i$ at this general point $x$, the ample model of the pullback of $L_i$ minus $sE_x$ is exactly the blowup of $V_i$ at the corresponding point with polarization $P_i-sE_x$. Here and below a pullback in this expression is implicit. The latter class is ample by the strict Seshadri inequality. Blowing up the common resolution at the same point leaves $G_i$ untouched and exceptional, proving the claim by the section algebra. For fixed $s$ the same ampleness holds over a geometric generic point by openness of ampleness in the family of point blowups over the common isomorphism open.

## A model over each generic coordinate

First fix a smooth log resolution $p:W\to U$ of the base ideals and the original diagonal ideal, starting with the ordinary diagonal blowup on the good open. Take $\Gamma$ on $U$ to be the sum of a general member of $\mathcal V$ divided by $m$ and divided general free members representing $c(h_1+h_2)$. Multiples may be increased before this choice, taking products of systems and preserving their normalized orders. Then $K_U+\Gamma\sim_{\mathbf Q} L_1+L_2$.

At the generic point of either factor the following description holds on the other factor after blowing up the diagonal point. The boundary is the strict transform of $\Gamma$ and the adjoint is the pullback of the corresponding adjoint minus $s$ times the point exceptional. The boundary is klt on that entire geometric generic fibre. Near the exceptional plane this follows by freeness and Bertini. At every other base point it follows from item 3 and $\operatorname{lct}_p(I)\ge1/\operatorname{ord}_p(I)$ in a smooth local ring. Indeed one can test an element of minimum order and use the hypersurface bound by multiplicity. General divided members on a log resolution have free coefficients less than one. The remaining free summands can be chosen with small coefficients and transverse on the same resolution. All these checks are made for both coordinate choices, with general members chosen simultaneously after fixing the resolution, so the free parts meet the boundary transversely. This use of generic Bertini is valid with complex coefficients since the complex points of a parameter projective space are Zariski dense after extending the ground field.

Let $F_0$ be the total transform of the exceptional divisor on $P$, equivalently the divisor of the pulled-back original diagonal ideal. It is $p$-exceptional. Indeed the inverse image of the original diagonal in $U$ has dimension three over the common good open, and the part over the bad locus lies in the product of two closed sets of dimension at most two. There is no divisor in this inverse image. Put
$$
J=p^*(K_U+\Gamma)-sF_0 .
$$
Write $K_W+B=J$. On the generic fibre over either coordinate this is the log pullback of the klt pair just described, since the discrepancy of blowing up a point of a smooth threefold is two. In particular the strict diagonal exceptional has coefficient zero. Replacing negative coefficients by zero and coefficients at least one by smaller rational coefficients below one gives a klt pair $(W,B')$ with
$$
K_W+B'=J+G-N,\qquad G,N\ge0 .
\tag{3}
$$
Negative coefficients can occur only on $p$-exceptional divisors, so $G$ is $p$-exceptional. On either generic fibre $G$ is exceptional over the ordinary point blowup there. All components of $N$ have proper image in each original factor. The coefficient assertion follows from the geometric generic check, since every divisor dominating a factor restricts to a divisor after generic base change and relative canonical divisors restrict to canonical divisors. The adjoint in (3) is big since $K_W$ is effective and the general free summands of $\Gamma$ include a big class, unaltered because they are chosen on the resolution.

Use BCHM once more to take the ample model $V$ of this big klt adjoint, with ample divisor $P_V$. On a common resolution $\lambda:T\to W$, $\psi:T\to V$,
$$
\lambda^*(K_W+B')=\psi^*P_V+G_V,\qquad G_V\ge0
$$
with $G_V$ exceptional over $V$. The rational maps from $V$ to the two original copies of $X$ are morphisms over a dense open of each of those copies, separately. To see this, fix a very general $x$ on one copy. Every fibre of $\psi$ whose image in that copy meets $x$ maps to $x$, by rational chain connectedness of the fibres ([Hacon–McKernan, Corollary 1.6](https://doi.org/10.1215/S0012-7094-07-13813-4)) and the absence of a rational curve through $x$. The projection of the graph to $V$ is an isomorphism near each such fibre by properness and normality. The image in $X$ of its non-isomorphism locus is closed and avoids $x$. Over the resulting open the entire inverse image in $T$ is the inverse image of the corresponding open of $V$. This open of $V$ is projective over the base open, as is seen on the graph in $V\times X$. Its geometric generic fibre is normal by localization and separability and geometrically integral since the function field over the base is that of the other factor. On these fibres we have birational morphisms. A horizontal exceptional centre still has codimension at least two by the dimension formula, so all surviving $V$-exceptional terms remain exceptional.

On the geometric generic fibre over the first copy, (3) has $N=0$ and its right hand side is the pullback of $L_2-sE_x$ from the point blowup of $U_2$, plus an effective exceptional term. By (2), taking Proj identifies the polarized geometric generic fibre of $V$ with the point blowup of $V_2$ above. The same argument works over the second copy. Crucially, this does not require any uniform bound on an ample twist that globally generates a relative direct image. The global free systems of the ample model $V$ already generate at every point of these fibres.

## Section transfer and the two systems on the product

In large divisible degree $k$, pull sections of $kP_V$ back to $T$, add the fixed $kG_V$ and descend to $W$. Add $kN$ and remove $kG$ by pushing to $U$. This gives a space in $H^0(U,k(L_1+L_2))$ with order at least $ks$ along the generic diagonal, as the strict diagonal exceptional is absent from $G,N$. Pull to $X_1\times X_2$ and remove $k(G_1+G_2)$. This operation is valid for every section because the fixed parts come from the two complete factor systems and products span the sections of the exterior product. Denote the resulting linear system by $\mathcal V^+$, with rational class $P_1^++P_2^+$, where $P_i^+=\phi_i^*P_i$.

On either geometric generic coordinate fibre, after blowing up the diagonal point and removing its $ks$ power, $\mathcal V^+$ is free everywhere. Indeed on the common resolution above that generic fibre the two expressions of the adjoint have the same ample model. For example, work over the geometric generic point of the first factor, choosing $k$ so $kP_V$ and $k(P_2-sE_x)$ are generated. Dominate the generic fibre $T_\eta$ and the point blowups of $U_2,X_2,V_2$ by one further smooth resolution. Using pullbacks on it, in each sufficiently divisible degree $k$ the fixed part is
$$
 k(G_V)_\eta=k G_\eta+k G_2.
$$
On the left this follows from the ample divisor on $V_\eta$ and the effective exceptional divisor over that model. On the right, first remove $G_\eta$ using the birational morphism to the point blowup of $U_2$. Then the section algebra is the complete one of $L_2-sE_x$, and (2) with the same point blowup identifies its fixed part with $G_2$. Normality at every intermediate model justifies removing the effective exceptional terms. Thus the two descriptions of the **complete** system give the stated equality of fixed parts, and the multiplications and removals used on the **subsystem** cancel them. The transported subsystem is therefore the pullback of the restriction of the globally generated system on $V$, which has no base point there. This uses generation, not surjectivity onto all fibrewise sections.

The original system $\mathcal V$ is on the product of the $U_i$, with the fixed divisors already removed. Work on $X_1\times X_2$. Write $M_i$ also for the pullback. In a common divisible degree use the following two subsystems of the class
$$
L_0=M_1+M_2+P_1^++P_2^+.
$$

* Take $\mathcal V^+$ times the free multiples of $M_1+M_2$.
* Take products of $\mathcal V$ in the rational proportion $s/(2+s)$, and fill the rest with free multiples of $M_1+M_2$ and all of $P_1^++P_2^+$. Thus at degree $k$ the number of degree-$m$ factors from $\mathcal V$ is $ks/(m(2+s))$.

Both systems have order at least $ks$ along the generic diagonal. Take their linear span. Its base after division by this diagonal order is contained in the intersection of the two individual bases. The first excludes every further component dominating either original factor, by the generic fibre statement. The second retains the initial-symbol condition over every prime surface in the diagonal, and the dimension bound off the diagonal. Specifically, for any fixed point of the second factor, a surface of base points away from the first exceptional set would descend to a surface forbidden by item 2. The same holds on interchanging sides. A four-dimensional centre off the diagonal with proper images on both sides of the modified product must be the product of two surfaces. Neither can have a surface image on the corresponding original $X$ by item 2. A four-dimensional centre lying over the bad part of the original diagonal is also a product of two exceptional surfaces, since individual factor fibres have dimension at most one over the generic point of a curve.

## Final modification

First principalize the original diagonal ideal pulled back to the product of the two smooth models, with the ordered normal crossing boundary of the factor modifications. Use [Włodarczyk, Definition 2.1.3 and Proposition 3.0.8](https://arxiv.org/pdf/math/0401401v1#page=16) with mark one. Over the common isomorphism open this is the ordinary diagonal blowup. Indeed the local model in étale coordinates is a linear subspace with empty boundary. Translation invariance forces the first nonempty centre to be the whole subspace. The controlled transform is then the unit ideal. Invertibility of the pulled-back ideal gives a morphism to $P$.

On this first model subtract $ks$ times **only the prime over the generic diagonal**. The generic order suffices to divide by this Cartier factor. No divisibility by the full pulled-back diagonal ideal to order $ks$ at bad points is being used. Now principalize the residual base ideal with the existing boundary. All its centres lie above the residual base, which misses every fibre over a dense open of each coordinate by properness and the geometric generic generation. Each modification above the bad diagonal is over a subset of dimension at most one of $X$. Above a prime surface $S$ in the diagonal the ordinary blowup is unchanged at the generic point of $E|_S$ by the initial-symbol property. This proves the centre assertions in (1). We have
$$
M_0=g^* L_0-s F-Z_0
$$
semiample with $Z_0$ effective and $g$-exceptional, supported over the indicated centres. It includes the extra terms from the subsequent pullback of the subtracted divisor. It can meet $F$ but has no $F$ component.

Choose $J_i=h_i-\epsilon_i T_i$ ample on $X_i$, with $T_i$ effective exceptional for $f_i$ and $\epsilon_i>0$ small. This is possible by taking the common resolutions by blowups. Put $A_i=2(M_i+P_i^++J_i+h_i)$, and choose a positive rational $u$ so small that $g^*(J_1+J_2)-uT$ is ample for an effective $g$-exceptional divisor $T$ with $-T$ relatively ample, and $s+u\operatorname{ord}_F(T)\le1$. Define
$$
D=M_0+g^*(L_0+2h_1+2h_2+J_1+J_2)
       +g^*(J_1+J_2)-uT .
$$
This is (1) with $t=s+u\operatorname{ord}_F T$, $Z=Z_0+u(T-\operatorname{ord}_F(T)F)$ and $D\ge g^*(A_1+A_2)/2$ in smooth representatives chosen by sums. The pushforward claim follows from (2), with $d_i=4a'_i+2c+4$ before the final cohomological normalization. No blowup count or lower bound on a denominator enters these estimates.
