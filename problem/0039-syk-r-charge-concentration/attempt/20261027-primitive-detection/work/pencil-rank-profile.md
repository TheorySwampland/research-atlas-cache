# Rank profile and large source subspaces in the actual pencil

Date: 2026-10-28 (Asia/Shanghai).

Status: proved uniform progress beyond a bound on the border rank of the whole source. Generic actual common kernels must be dominated by their critical even component in a precise evaluation-rank sense. A source cylinder with arbitrary noncritical components is excluded when its critical component has bounded isotropic primitive border rank. Three large coordinate subspaces are detected by every member of a generic actual pencil, without any border-rank restriction.

The same actual base image is retained in every statement. These are fifth-batch results. The [sixth-batch ordered theorem](pencil-ordered-gram.md) supersedes the common-kernel restrictions by complete vanishing and extends the three-coordinate detection theorem to the entire noncritical source in every pencil direction. The independent critical-pair degree-one problem remains open. No finite exterior instance, parameter enumeration, numerical rank certificate, or arbitrary-matrix substitution is used.

## 1. Actual source and notation

Keep the actual setup of [the preceding source-border theorem](pencil-source-border.md):
$$
\dim W=6s+2,\quad s\ge2,\quad D=L^s,\quad
T=(\Lambda W/(D))_{4s},\quad
Z=\Lambda^{2s-1}W\oplus(\Lambda^{2s-2}W)^2\oplus\Lambda^{2s-3}W.
$$

Split the full source as
$$
P=P_0\oplus P_1,\qquad
P_0=\Lambda^{2s}W/\mathbb C D,\qquad
P_1=Y_b\oplus Y_c\oplus E,
\tag{1}
$$
where
$$
Y_b=Y_c=\Lambda^{2s-1}W,\qquad E=\Lambda^{2s-2}W.
$$
The first-layer coefficient space also splits:
$$
\mathcal A=\mathcal A_0\oplus\mathcal A_1,\qquad
\mathcal A_0=P_0,\qquad
\mathcal A_1=(\Lambda^{2s+1}W/DW)^2
\oplus\Lambda^{2s+2}W/(D\Lambda^2W).
\tag{2}
$$

Write the actual unprojected tensor as
$$
m((\xi,\eta),(a,v))=\mu(\xi,a)+\nu(\eta,v)\in T,
\tag{3}
$$
where $\mu$ is the symmetric critical-even multiplication tensor and $\nu$ is the sum of the other three actual products. The four coefficient slots remain independent.

The base is $C_\gamma:Z\to T$, with the effective base parameter space $\mathcal B$ from the preceding note. Its injective open is already proved. Two independent full first layers define, on that open,
$$
\bar T=T/C_\gamma Z,\qquad
A=\overline{m(\theta_0,-)},\quad B=\overline{m(\theta_1,-)}.
\tag{4}
$$

Use the dimensions
$$
K=\binom{6s+2}{2s},\quad k=K-1,\quad
u=\binom{6s+2}{2s-1},\quad v_0=\binom{6s+2}{2s-2},
$$
$$
b=\dim T=\frac{3s}{s+1}K,\qquad c=\dim Z.
$$
The notation $v_0$ is a scalar dimension; a source vector in $P_1$ is denoted $v$.

The previous proof gives the full-source rank floor
$$
\mathcal R_s=\frac{4^{s-1}}s\operatorname{Cat}_{s+2}
\tag{5}
$$
and the stronger floor on $P_1$,
$$
\mathcal R_s^{(1)}
=\frac{4^{s-1}}{2(s-1)}\operatorname{Cat}_{s+3}
>\mathcal R_s.
\tag{6}
$$
These inequalities concern the rank of coefficient evaluation before taking the base quotient.

## 2. Gram data for the noncritical source

The tensor $\nu:\mathcal A_1\otimes P_1\to T$ consists of two copies of the first balanced channel of the [base theorem](symplectic-line-base.md), and one copy of its second channel. Its actual primitive support and balancing are therefore already verified. With invariant metrics it has
$$
G_{P_1}=I,\qquad G_{\mathcal A_1}\le\alpha_1 I,\qquad
G_T=\beta_1 I,
\tag{7}
$$
where
$$
\alpha_1=
\max\left(
\frac{u}{\binom{6s+2}{2s+1}-(6s+2)},
\frac{v_0}{\binom{6s+2}{2s+2}-\binom{6s+2}{2}}
\right)<\frac14.
$$
Both copied odd channels and the even channel have independent coefficient and source summands, so there are no cross Gram terms.

Consecutive-binomial ratios give
$$
\beta_1=\frac{2u+v_0}{b}
=\frac{10s+7}{6(4s+3)}
=\frac5{12}-\frac1{12(4s+3)}<\frac5{12}.
\tag{8}
$$
Set
$$
\vartheta_1=\alpha_1+\beta_1<\frac23.
\tag{9}
$$

For the critical tensor, [critical-even detection](critical-even-detection.md) gives
$$
G_{P_0}=G_{\mathcal A_0}=I,\qquad
G_T=\beta_0 I,\qquad
\beta_0=\frac kb
=\frac{s+1}{3s}\left(1-\frac1K\right).
\tag{10}
$$

For the base tensor retain
$$
G_Z=I,\quad G_{\mathcal B}\le\alpha I,\quad
G_T=\beta I,\qquad
\alpha<\frac14,\qquad
\beta=\frac cb
=\frac{(3s+2)(2s+1)}{(4s+5)(4s+3)}<\frac38.
\tag{11}
$$

A common invariant metric on $T$ can be used. The input metrics for the distinct tensors are rescaled independently as in the proved channel balancing. No assertion about balancing the actual quotient tensor is made.

## 3. A global evaluation-rank profile for common kernels

For a source $u=(a,v)\ne0$, define the unprojected images and ranks
$$
J_0(a)=\mu(\mathcal A_0,a),\quad r_0=\dim J_0(a),
$$
$$
J_1(v)=\nu(\mathcal A_1,v),\quad r_1=\dim J_1(v),
$$
$$
J=J_0+J_1,\qquad \rho=\dim J.
\tag{12}
$$
Thus $\rho\le r_0+r_1$, and $\rho\ge\mathcal R_s$. These are ranks of actual coefficient-evaluation maps, not ranks of arbitrary matrices and not ranks after the base quotient.

**Theorem.** On a nonempty open of the full actual parameter space $(\gamma,\theta_0,\theta_1)$, with $C_\gamma$ injective, every nonzero common quotient kernel satisfies
$$
\boxed{
Au=Bu=0
\quad\Longrightarrow\quad
r_1<\frac{\rho}{4},\qquad r_1<\frac{r_0}{3}.
}
\tag{13}
$$
In particular,
$$
\boxed{\ker A\cap\ker B\cap P_1=\{0\}.}
\tag{14}
$$
There is no bound on the border rank or primitive complexity of $v$ in this theorem.

### Affine fiber with the noncritical source fixed

Fix $v$ of evaluation rank $r_1$, and consider a smooth affine stratum of $a$'s for which the full evaluation rank is $\rho$. Let
$$
K_{a,v}=\ker[\mathcal A_0\oplus\mathcal A_1\to T]
$$
be the full coefficient kernel. Its projection to $\mathcal A_0$ is exactly
$$
K_0^{\mathrm{pr}}
=\{\xi:\mu(\xi,a)\in J_1(v)\}.
$$
Consequently
$$
\operatorname{codim}_{\mathcal A_0}K_0^{\mathrm{pr}}
=\dim(J_0/(J_0\cap J_1))=\rho-r_1.
\tag{15}
$$

Differentiate local sections of the full coefficient kernel while $v$ is fixed. For a critical-source tangent direction $\dot a$, this gives
$$
\mu(K_0^{\mathrm{pr}},\dot a)\subset J.
\tag{16}
$$
The coefficient and target Gram bounds in (10), applied to the vanishing tensor component on the coefficient kernel, the source tangent, and $J^\perp$, yield
$$
\dim(\text{critical-source fiber})
\le(\rho-r_1)+\beta_0\rho
=(1+\beta_0)\rho-r_1.
\tag{17}
$$

The noncritical rank-$r_1$ source stratum has dimension at most $\vartheta_1r_1$, by applying the same rank-stratum argument to (7). Hence the full source stratum with profile $(\rho,r_1)$ has dimension at most
$$
\boxed{
(1+\beta_0)\rho-(1-\vartheta_1)r_1.
}
\tag{18}
$$

These are affine fiber dimensions. Conicality is only used later when projectivizing the complete source incidence.

### Apply the shared-base incidence

The exact shared-base argument of the preceding note gives, for a source rank stratum of dimension $d$, a bad-triple codimension at least
$$
2(1-\beta)\rho-d+1.
$$
Combining with (18) gives the profile bound
$$
\boxed{
(1-2\beta-\beta_0)\rho+(1-\vartheta_1)r_1+1.
}
\tag{19}
$$

The uniform scalar estimates are
$$
\beta_0+2\beta<\frac{13}{12},\qquad
\vartheta_1<\frac23.
\tag{20}
$$
For the first inequality, the exact difference is
$$
\frac{13}{12}-(\beta_0+2\beta)
=
\frac{56s^2-41s-60}
{12s(4s+5)(4s+3)}
+\frac{s+1}{3sK}>0.
\tag{21}
$$
With $z=s-2\ge0$, the numerator in the first term is
$$
56z^2+183z+82>0.
$$
Equation (9) proves the second inequality.

Thus (19) is strictly greater than
$$
-\frac{\rho}{12}+\frac{r_1}{3}+1.
\tag{22}
$$
Whenever $4r_1\ge\rho$, the bad locus has codimension strictly greater than one. There are finitely many rank profiles, so a nonempty coefficient open avoids all of them simultaneously. Intersecting with the actual base-injection open proves the first assertion in (13). The second follows from
$$
4r_1<\rho\le r_0+r_1,
$$
and (14) follows by setting $r_0=0$.

This result confines every possible common kernel to a specific rank-imbalanced region. It does not assert that the remaining critical-dominated region is empty.

## 4. A critical-source cylinder with arbitrary noncritical components

Let $X\subset P_0$ be any closed cone. Its source cylinder is
$$
\widetilde X=X\oplus P_1\subset P.
\tag{23}
$$
No restriction is imposed on the noncritical component.

**Theorem.** Put
$$
\delta_s=2(1-\beta)-\vartheta_1>\frac7{12},\qquad
\varepsilon_s=\delta_s+\alpha_1
=2(1-\beta)-\beta_1>\frac56.
\tag{24}
$$
The closure of the actual bad-triple locus with a nonzero common quotient kernel in $\widetilde X$ has codimension at least
$$
\boxed{
\varepsilon_s\mathcal R_s-\dim X+1
>\frac56\mathcal R_s-\dim X+1.
}
\tag{25}
$$

### Proof by the opposite affine fiber

Fix $a\in P_0$, of evaluation rank $r_0$, and vary $v$ in a smooth full-rank-$\rho$ source fiber. The projection of the full coefficient kernel to $\mathcal A_1$ is
$$
K_1^{\mathrm{pr}}
=\{\eta:\nu(\eta,v)\in J_0(a)\},
\qquad
\operatorname{codim}K_1^{\mathrm{pr}}=\rho-r_0.
$$
Differentiating full kernel sections while $a$ is fixed gives
$$
\nu(K_1^{\mathrm{pr}},T_vY)\subset J.
$$
Apply (7):
$$
\boxed{
\dim Y\le
\alpha_1(\rho-r_0)+\beta_1\rho
=\vartheta_1\rho-\alpha_1r_0.
}
\tag{26}
$$

If $X_{r_0}$ is a critical-source rank stratum, the complete source profile over it therefore has dimension at most
$$
\dim X_{r_0}+\vartheta_1\rho-\alpha_1r_0.
$$
The exact shared-base incidence yields the more precise bad-triple bound
$$
\boxed{
\delta_s\rho+\alpha_1r_0-\dim X_{r_0}+1.
}
\tag{27}
$$
On the branch $a\ne0$, the critical evaluation rank satisfies $r_0\ge\mathcal R_s$ by the uniform critical floor. Since $\rho\ge r_0$ and $\delta_s>0$, equation (27) is at least
$$
(\delta_s+\alpha_1)r_0-\dim X_{r_0}+1
\ge\varepsilon_s\mathcal R_s-\dim X+1.
$$

On the remaining branch $a=0$, the stronger noncritical floor (6) gives
$$
\operatorname{codim}(\text{bad triples on }P_1)
\ge\delta_s\mathcal R_s^{(1)}+1
>\frac7{12}\mathcal R_s^{(1)}+1.
\tag{28}
$$
This is also larger than the bound needed in (25). Indeed,
$$
\frac{\mathcal R_s^{(1)}}{\mathcal R_s}
=\frac{s(2s+5)}{(s-1)(s+4)}>\frac32,
$$
because the cross-multiplied difference is $s^2+s+12>0$. Consequently
$$
\delta_s\mathcal R_s^{(1)}-\varepsilon_s\mathcal R_s
=\delta_s(\mathcal R_s^{(1)}-\mathcal R_s)-\alpha_1\mathcal R_s
>\left(\frac7{24}-\frac14\right)\mathcal R_s
=\frac{\mathcal R_s}{24}>0.
$$
Thus the zero-critical branch satisfies (25) as well. Taking the finite union of the rank strata proves the cylinder theorem. Equation (28) also records a quantitative full-subspace form of (14).

### A critical border-rank consequence

Let $\Sigma_h^0\subset P_0$ be the closure of sums of $h$ critical atoms
$$
L^{s-i}\eta,\qquad 1\le i\le s,
$$
where $\eta$ is an isotropic decomposable $2i$-form. Their affine cones have dimension at most
$$
g_s=6s^2+5s+1,
\qquad \dim\Sigma_h^0\le h g_s.
$$
Define
$$
J_s=\left\lfloor\frac{5\mathcal R_s}{6g_s}\right\rfloor.
\tag{29}
$$
Then a generic actual triple satisfies
$$
\boxed{
\ker A\cap\ker B\cap(\Sigma_{J_s}^0\oplus P_1)=\{0\}.
}
\tag{30}
$$
The bad-locus codimension is strictly greater than one.

This is different from bounding the border rank of the full source: the $P_1$ component may have arbitrarily large isotropic primitive border rank. The threshold $J_s$ is nonzero for every $s\ge3$. Indeed, the preceding note proves that $\mathcal R_s/g_s$ increases by a factor greater than $8/3$ at each step; at $s=2$, $5\mathcal R_s/(6g_s)=2/3$, whose next value is already greater than one. For $s=2$, $J_s=0$ and (30) reduces to (14).

This cylinder result and the previous whole-source border-rank result are complementary. Neither asserted source class contains all of the other.

## 5. Every pencil member detects three large coordinate subspaces

Consider the three fixed subspaces of $P_1=Y_b\oplus Y_c\oplus E$:
$$
S_{bc}=Y_b\oplus Y_c,\qquad
S_{bd}=Y_b\oplus E,\qquad
S_{cd}=Y_c\oplus E.
\tag{31}
$$
Their vectors may have arbitrary primitive and border rank.

**Theorem.** On a nonempty open of actual $(\gamma,\theta_0,\theta_1)$, with the same base $C_\gamma$, one has
$$
\boxed{
\ker(\lambda A+\mu B)\cap S=\{0\}
\quad\text{for every }[\lambda:\mu]\in\mathbb P^1
}
\tag{32}
$$
simultaneously for all three spaces $S$ in (31).

### Direct actual joint injection

For one first layer, consider the actual map
$$
Z\oplus S\longrightarrow T,\qquad
(z,w)\longmapsto C_\gamma z+m(\theta,w).
\tag{33}
$$
Each summand is one of the already balanced base channel types, with independent coefficient slots. The combined source Gram is the identity; the coefficient Gram is bounded by $\alpha I$, with $\alpha<1/4$ from (11); and the target Gram is
$$
\frac{c+\dim S}{b}I.
$$

For $S_{bc}$, exact binomial ratios give
$$
\frac{c+2u}{b}
=
\frac{17}{24}
-\frac{88s+47}{24(4s+5)(4s+3)}
<\frac{17}{24}.
\tag{34}
$$
Thus the scalar Gram sum for (33) is strictly less than $23/24<1$.

For either $S_{bd}$ or $S_{cd}$,
$$
\frac{u+v_0}{b}
=\frac{2s+1}{2(4s+3)}
=\frac14-\frac1{4(4s+3)}<\frac14.
\tag{35}
$$
The scalar Gram sum for (33) is therefore less than
$$
\frac14+\frac38+\frac14=\frac78<1.
$$

The actual rank-stratum incidence lemma now proves injection of (33) for generic $(\gamma,\theta)$. It also gives codimension strictly greater than one for its bad coefficient locus: on any nonzero source rank stratum of rank $r\ge1$, the codimension bound is $(1-\Theta)r+1>1$, where $\Theta<1$ is the displayed Gram sum. The condition $r\ge1$ follows already from source Gram equal to the identity.

This direct argument proves injection of $C_\gamma$ and detection on $S$ modulo its same image simultaneously. It does not prescribe a free target quotient.

### Allow every coefficient direction

For fixed $[\lambda:\mu]$, the map from the actual triple to the joint coefficient pair $(\gamma,\lambda\theta_0+\mu\theta_1)$, restricted to the active slots of $S$, is surjective. Its inverse image of the bad locus has codimension greater than one. Allowing the direction in $\mathbb P^1$ costs one parameter dimension, leaving a proper closed bad locus after taking incidence projection and closure.

There are only three specified subspaces. The intersection of their good opens and the inherited coefficient opens remains nonempty. This proves (32) for the original actual layer space.

## 6. Consequence for polynomial kernel sources

For each $S$ in (31), (32) excludes polynomial kernel vectors of every degree with all coefficients in $S$. Such a polynomial vector would evaluate to zero at every projective parameter because the corresponding pencil map is injective on $S$, hence would be identically zero.

For a degree-one kernel with independent source pair $u_0,u_1$, its source plane
$$
H=\langle u_0,u_1\rangle
$$
therefore satisfies
$$
\boxed{H\cap S_{bc}=H\cap S_{bd}=H\cap S_{cd}=\{0\}.}
\tag{36}
$$
Every nonzero vector of $H$ is an evaluated source at some projective pencil parameter.

In particular, if $H\subset P_1$, all three coordinate projections
$$
H\longrightarrow Y_b,\qquad H\longrightarrow Y_c,\qquad H\longrightarrow E
\tag{37}
$$
must be injective. A vector in the kernel of one projection would lie in the sum of the other two slots, contradicting (36). Thus any remaining degree-one kernel supported in $P_1$ must be independent, and must vary with rank two in each of its three source components. Proportional kernels in $P_1$ have already been excluded by (14).

For a general proportional kernel, the common source obeys the global rank imbalance (13), the cylinder exclusion (30), and the previous border-rank bounds. These conditions restrict the remaining possibilities; they do not prove that every remaining independent plane or critical-dominated common source is absent.

## Validation and boundary

All scalar inequalities in this note are identities or positive-coefficient estimates in an indeterminate $s$. The proof uses the established actual channel balancing and the preceding shared-base incidence theorem, with the affine-fiber arguments (15)--(18) and (26) preserving exact projected coefficient kernels. It does not rely on a rank check at any finite physical instance.

The main new scope is unrestricted noncritical complexity: (13) is a global rank-profile restriction, (30) allows arbitrary $P_1$ components, and (32) detects entire large linear subspaces throughout the actual pencil. The high-critical-rank and the remaining independent-pair conditions stay open. No complete RC range or full four-coefficient levelness theorem is claimed.
