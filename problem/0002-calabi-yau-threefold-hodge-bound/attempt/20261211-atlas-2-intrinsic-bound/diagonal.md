# The diagonal estimate in the smooth threefold case

**Status and credit.** This is a check and specialization of [OpenAI, *Uniform indices for semi-log-canonical log Calabi–Yau pairs*, §§3–4](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Uniform-indices-for-semi-log-canonical-log-Calabi-Yau-pairs-October-5-2026/build/sections). The underlying diagonal argument, including the metric estimate, belongs to that paper. This record gives the details used here with smooth $X$, separates the exact input needed about base loci and does not invoke its general rank Theorem 5.1. See the [review record](review.md) for the scope of mathematical checks and the remaining need for external review.

Let $X$ be smooth connected projective of dimension three, $K_X\simeq\mathcal O_X$. Let $h$ be an ample rational class with $1\le l=h^3\le2$ and $\epsilon(h;x)>1/7$ very generally. Denote by $H_i$ the two pullbacks of $h$ to $Y=X^2$ and subsequent models. Use a positive smooth form representing $h$. Let $\pi:P\to Y$ be the blowup of the diagonal with exceptional divisor $E$. Call a centre dominant on both sides if both maps to $X$ are dominant.

## Producing the polarization

There is a smooth projective $M$ with a projective birational morphism $w:M\to P$, an ample rational class $D$, and fixed positive constants $a,b,t$ such that

$$
D=aH_1+bH_2-tF-Z,\qquad D\ge H_1+H_2,\qquad \int_M D^6\le C.
\tag{1}
$$

Here $F$ is the strict transform of $E$, $Z$ is effective with smooth components **each failing to dominate at least one factor**, and the inequality on forms holds for suitable representatives. Over $(x,x)$ for general $x$ the modification changes nothing. No assertion about the number of components of $Z$ is made.

For clarity, take $t=1/4$, $\tau=2+t$, $L=90$, $b_0=1000$, $a_0=30b_0$ and $A=a_0H_1+b_0H_2$. We have $b_0/7>L$ and

$$
\tau(1+b_0/a_0)<\min\{b_0,3/(1+3/L)\}.
\tag{2}
$$

All the required inequalities persist under sufficiently small rational perturbations of $a_0,b_0,t$. Write $Q_m=H^0(Y,mA)$ and $V_m=H^0(P,m(A-\tau E))\subset Q_m$ in divisible degrees. Filter by diagonal order. The conormal is $\Omega_X^1$. This bundle is semistable of slope zero for $h$ by the Ricci-flat metric and the Hermitian–Einstein criterion. Its restriction to a general complete intersection curve of sufficiently high fixed multidegree is semistable by Mehta–Ramanathan. On that curve all symmetric powers are semistable of degree zero. For any $j$, after twisting by $m(a_0+b_0)h$ the section count on the curve is at most its rank $\binom{j+2}{2}$ times one plus the twist degree, by subtracting points. Negative twists vanish there and on the higher-dimensional flag members by moving the curve. Summing restriction inequalities up a fixed flag gives the upper bound on $X$

$$
\binom{j+2}{2}\left(\frac{l(a_0+b_0)^3m^3}{6}+O(m^2+1)\right).
$$

The error inside the parentheses is independent of $j$. Indeed, at each step one sums over twists decreasing by the fixed cutting degree until the twist is negative. In the leading term this divides by the cutting degree and the new dimension, and the intersection degree of the cut contains the same cutting degree. One can use a very ample multiple of $h$ for the flag and take $m$ divisible by its denominator and degree. Consequently

$$
\limsup_m 36 m^{-6}\dim(Q_m/V_m)\le l(a_0+b_0)^3\tau^3.
\tag{3}
$$

For $Q_m$ the corresponding limit is $l^2a_0^3b_0^3$. Hence $A-\tau E$ is big.

Write $\mathfrak b_m$ for the base ideal of $V_m$ on $Y$. No divisorial valuation $v$ with centre dominant on both sides satisfies $v(\mathfrak b_m)\ge m A_Y(v)$ for large divisible $m$, where $A_Y(v)$ is log discrepancy. Indeed over the geometric generic point of the first factor such a valuation induces a divisor with the same order and log discrepancy, by restricting a smooth resolution and using generic smoothness. The centre meets the open of the second factor where $mb_0h$ generates jets modulo $\mathfrak m^{Lm}$, by dominance. The open is nonempty by the blowup criterion for Seshadri constants, (2), and Serre vanishing. At a closed point $y$ there on the centre, the restricted ideal $I$ has log canonical threshold at most $1/m$. Put $J=I+\mathfrak m_y^{Lm}$. The sum inequality and threshold–colength bound of de Fernex–Ein–Mustaţă ([Lemma 2.18](https://doi.org/10.4171/007-1/10), [Theorem 1.1](https://doi.org/10.1090/S1056-3911-04-00346-7)) give

$$
\operatorname{lct}_y(J)\le(1+3/L)/m,\qquad
s=\ell(\mathcal O_y/J)\ge \frac{m^3}{6}\left(\frac{3}{1+3/L}\right)^3.
$$

Choose $s$ sections from a complex basis of the second system independent modulo $J$ over the geometric generic field. Their products with a basis of the first system remain linearly independent modulo $V_m$. A relation specializes to a relation modulo $J$, so each first-factor coefficient is identically zero. This contradicts (3) by (2). The estimates do not depend on the hypothetical centre, which can vary with $m$.

We include the base-locus transfer because a discrepancy estimate alone concerns a different linear system. Choose $m$ as above with generically finite map. Fix a log resolution $p:W\to P$ of the system together with $E$, then take a general $\Delta\in\frac1m|m(A-\tau E)|$ and write $K_W+\Delta_W=p^*(K_P+\Delta)$. Use canonical representatives with $K_Y=0$, $K_P=2E$. The coefficient along a fixed or exceptional place over a centre dominant on both sides is

$$
1-A_Y(v)+v(\mathfrak b_m)/m-t\,v(E)<1.
$$

Indeed the defining inclusion of sections gives $\pi^*\pi_*\Delta=\Delta+\tau E$ even if $\Delta$ contains $E$. Thus $K_P+\Delta=\pi^*(K_Y+\pi_*\Delta)-tE$. The free part has coefficients $1/m$. Increase negative coefficients to zero and lower coefficients at least one to numbers just below one. This gives a klt boundary $B_W$ with

$$
K_W+B_W=p^*(K_P+\Delta)+G-N,
$$

where $G$ is effective $p$-exceptional, $N\ge0$ has no component dominant on both sides. The adjusted adjoint is big since $K_W$ is effective and the free part is big. The [BCHM ample model theorem, Theorem 1.2(2) and §3.6](https://doi.org/10.1090/S0894-0347-09-00649-3) supplies a klt model $V$, an ample adjoint $D_V$ and on a common smooth resolution $r:S\to W$, $q:S\to V$ an equality

$$
r^*(K_W+B_W)=q^*D_V+G_V
$$

with $G_V$ effective $q$-exceptional.

If the stable base locus of $A-tE$ has a component dominant on both sides, take a very general point on that component, mapping to $z\in Y$. It avoids the image of $N$, and neither projection of $z$ lies on a rational curve since $X$ is not uniruled. Every fibre of $q$ meeting $(\pi pr)^{-1}(z)$ maps to $z$ because such fibres are rationally chain connected by [Hacon–McKernan, Corollary 1.6](https://doi.org/10.1215/S0012-7094-07-13813-4). Thus in the graph of $V\dashrightarrow Y$ the projection to $V$ has singleton fibres wherever the fibre meets the part over $z$. Properness and normality give a local isomorphism there. Remove from $Y$ the image of the exceptional locus of this graph projection and the image of $N$. Over the resulting neighbourhood of $z$ we have two models over the same base, $P$ and the corresponding open of $V$, with equal pullback adjoints up to effective divisors exceptional for the respective sides. Both adjoints are relatively ample, the first having relative class $-tE$. Pushing down their divisible section algebras and taking relative Proj identifies the two models there. On this open the adjoints agree and $G_V=r^*G$.

Globally, pull back sections of large multiples of $D_V$, add the multiple of $G_V$, descend to $W$, add the multiple of $N$, and remove the multiple of $G$ by pushing to $P$. This gives sections of the corresponding multiples of $A-tE$, since $K_P+\Delta\sim_{\mathbf Q}A-tE$. Near $z$ the exceptional factors cancel, so global generation on $V$ contradicts the putative base point.

Finally take an ample $J=m'(H_1+H_2)-\lambda E$ on $P$ with $\lambda>0$. Apply the same result after subtracting a sufficiently small rational $\varepsilon J$ from $A-tE$, using the strict margins. Choose a divisible multiple realizing the stable base locus set-theoretically and resolve its base ideal by $w:M\to P$, also keeping the transforms of $E$ normal crossing. This is unchanged off the base locus. Write $w^*(A-tE-\varepsilon J)=M_0+G_0$ with $M_0$ semiample and $G_0$ effective. Take $T\ge0$ exceptional with $-T$ relatively ample for $w$. Then $M_0+\varepsilon w^*J-uT+H_1+H_2$ gives (1) for $u>0$ small, with $a=a_0+1$, $b=b_0+1$ and $Z=t(w^*E-F)+G_0+uT$. Volume monotonicity gives the bound $20a^3 b^3 l^2$.

## A metric estimate

For $\omega_R=D+RH_1$, $R\ge1$, and $z\in H^{3,3}(M)$ annihilated by $H_1^3$, the estimate in [OpenAI, §3](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Uniform-indices-for-semi-log-canonical-log-Calabi-Yau-pairs-October-5-2026/build/sections/hodge.tex) gives

$$
\|z\|_{\omega_R}\le R^{(3-1/22)/2}\|z\|_{\omega_1}.
\tag{4}
$$

Here the norm is the minimum $L^2$ norm of closed representatives. To check it, fix $R$ and the corresponding harmonic representative $g$. For $Q=RH_1$ choose a unitary coframe diagonalizing it with eigenvalues $b_i\in[0,1]$, at most three nonzero. The logarithmic derivative of the squared norm of the *fixed* form has density $\sum_{I,J}(\sum_i b_i-b_I-b_J)|g_{I\bar J}|^2$, where $b_I=\sum_{i\in I}b_i$. Denote its deficit from $3|g|^2$ by $e$. In rank three every term except the coefficient on the kernel in both index sets has deficit at least its squared size. For the kernel coefficient $v$ the deficit is $(3-\sum b_i)|v|^2$. In smaller rank all coefficients have deficit at least their squared size.

The top forms $U=\omega_R^3 g/6$ and $V=Q^3g/6$ are orthogonal in $L^2$ since $U$ is harmonic by the Kähler identities and $V$ exact by hypothesis. Pointwise $U$ has 20 signed diagonal terms and $V$ keeps only $v$ times the product $p$ of positive eigenvalues in rank three. There $(1-p)^2\le 3-\sum b_i$, $1-p^2\le2(3-\sum b_i)$. Thus $|U-V|^2\le20e$ and $|V|^2\ge |g|^2-2e$ in either rank case. Integration gives $22\int e\ge\|g\|^2$. The minimum norm squared is locally Lipschitz by comparison of the metrics, and at a differentiability point the derivative is bounded above by that of the fixed representative. Integration in $\log R$ proves (4).

One further bound is

$$
\|[F] H_1^3\|_{\omega_R}\le C R^{-3/2}.
\tag{5}
$$

For a general fibre $M_x$ of the first projection, $F_x$ is the exceptional plane over $x$, unaffected by the other modifications. It has normal $\mathcal O(-1)$, $D_x|_{F_x}=\mathcal O(t)$ numerically and $D_x^3\ge l$. Lefschetz decomposition of the divisor $F_x$ bounds its squared Hodge norm by a constant times $|F_x^2D_x|+(F_xD_x^2)^2/D_x^3$, uniformly bounded. Pair against a harmonic $(2,2)$-form $g$ on $M$. Fibrewise the pairing with $F_x$ is bounded by $C\|g|_{M_x}\|_{L^2(D_x)}$. Cauchy–Schwarz for the measure $h^3(x)$ gives (5), since restriction to the vertical tangent space decreases pointwise norm and $H_1^3\omega_R^3\le C R^{-3}\omega_R^6$. The measure-zero critical values do not affect this calculation.

## Rank consequence

Let $T(X)\subset H^3(X,\mathbf Q)$ be the least rational Hodge substructure containing $H^{3,0}$, with rank $r$. It is annihilated by cup product with $h$ and by restriction along **any** map to $X$ from a smooth projective variety whose image has smaller dimension. In each case the kernel is a rational Hodge substructure containing the top form. Choose a Hodge-homogeneous orthonormal basis $\alpha_i$ of $T(X)_{\mathbf C}$ for the primitive Hodge norm and dual classes $\beta_i$ with $\int\alpha_i\beta_j=\delta_{ij}$. Put

$$
v=\frac{l}{r}\sum_i\alpha_i\otimes\beta_i\quad\text{on }M.
$$

Both $H_i v$ vanish. The signed self-pairing $-\int v\overline v=l^2/r$ follows from graded commutation and the primitive polarization. Its diagonal restriction is $h^3$. It vanishes on every component of $Z$, so

$$
\omega_R v=-t[F]H_1^3,\qquad \int vD^3=-t^3l.
$$

Lefschetz decomposition gives $\|v\|_{\omega_R}\le C(r^{-1/2}+R^{-3/2})$. Indeed multiplication by $\omega_R$ has inverse of bounded norm on its nonprimitive summands by the dimension-only Lefschetz constants. For the primitive part the signed self-pairing is the squared norm, and primitive and nonprimitive parts are orthogonal for both pairings. Now

$$
z=D^3-\frac{\int H_1^3D^3}{l^2}H_2^3
$$

has bounded $\omega_1$-norm by (1), $H_1^3 z=0$ and $\int vz=-t^3l$. By (4) and cup product Cauchy–Schwarz,

$$
t^3\le C(r^{-1/2}+R^{-3/2})R^{(3-1/22)/2}.
$$

First fix $R$ so the second term is smaller than $t^3/2$, then bound $r$. This proves the required uniform rank estimate.

The lower-degree problem is different. An algebraic divisor need not restrict trivially to a surface or curve. Formula (1) alone does not imply the same annihilation by $Z$ for a Picard test class.
