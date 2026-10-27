# A positive Hermitian inverse-moment hierarchy

## Result and scope

The previous [charged effective counting](charged-effective-counting.md) obtained arbitrarily accurate low-energy roots of a nonlinear polynomial pencil. Those roots were not an ordinary Hamiltonian and therefore did not by themselves define a physical Gibbs approximation. This note constructs a nested hierarchy of positive, energy-independent Hermitian matrices instead. It uses a block inverse-Krylov space, retains the exact moment Gram quotient, and then reconstructs a subspace of genuine target singlets.

For each fixed energy-density window below the local gap, the ordered low eigenvalues have a geometric-in-order error, with no low-state-count factor. The true Gauss Gram on the reconstructed low subspace approaches the identity at an explicitly controlled rate. Logarithmic order in target rank gives any prescribed inverse-power accuracy. The resulting physical matrices are compressions of the original Hamiltonian, not Gibbs operators assigned to a nonlinear pencil.

This is still a same-target-rank construction. The matrix dimension may remain exponentially large or even saturate the original finite space. The actual target Gauss projector and target interaction remain inputs. No cross-rank inequality is assumed or proved merely by constructing this hierarchy.

## Pinned input

At cache snapshot `8242446f6351a2e571ecd4fc3dfcfc15ee7820e1`, the tenth-batch files remain those published in `41309854d46e81cc28431d5ef527080c491b550c`. The input is the finite-window construction in [Gauss-penalized Schur reduction](gauss-penalized-schur-reduction.md). Its inherited eighth- and ninth-batch BFSS estimates retain their existing, not independently reaudited, proof status.

Fix M=qn, n,q>=2, and the ambient bosonic Fock window L=ceil(K M^2), K>=1. Set
\[
h=M^{-2}\mathsf P_LH^{\rm amb}_{M,m}\mathsf P_L,\qquad
h_\sharp=h+\kappa(I-\Pi)
=\begin{pmatrix}A&B^*\\ B&C\end{pmatrix}_{P\oplus Q},
\tag{1}
\]
where Pi is the actual target SU(M) singlet projector, P is the specified local source-singlet product projector, and Q=I-P. The established input is
\[
h\ge0,\quad[h,\Pi]=0,\quad A\ge\kappa I,\quad
\|B\|\le b:=\Lambda+\kappa/2,
\tag{2}
\]
\[
\kappa=\frac{27}{4}e^{-6}(1-q^{-2})q^{-4/3},\qquad
\Lambda=144q^2(q^2+1)^4(2K+10)^2+8\sqrt{K+5}.
\]
The penalty is identically zero on physical states. All eigenvalues of h_sharp below kappa are exactly the physical finite-window eigenvalue densities, with multiplicity. There is no assertion that P and Pi commute.

Write a_M=||A||. The abstract finite-dimensional argument allows any finite a_M. For 0<=m<=1, the earlier full-column bound gives the explicit estimate
\[
a_M\le128\frac{(L+M^2)^2}{M^3}+\kappa
\le128(K+2)^2M+\kappa.
\tag{3}
\]
Only the near-identity reconstruction estimate uses this polynomial upper bound. The eigenvalue error below does not require a_M or a small ratio b/kappa. The finite-window positivity and spectral comparison allow m=0; continuum and Gibbs applications later require positive mass.

## Ordinary Hermitian realization

For p>=1 define the subspace of P
\[
\mathscr X_p=\operatorname{span}\{\operatorname{Ran}A^{-r}B^*:1\le r\le p\}.
\tag{4}
\]
Let V_p be any isometry onto this subspace, with deflated directions removed exactly. Define
\[
A_p=V_p^*AV_p,\qquad B_p=BV_p,\qquad
J_p=\operatorname{diag}(V_p,I_Q),
\]
\[
\boxed{h_p=J_p^*h_\sharp J_p
=\begin{pmatrix}A_p&B_p^*\\B_p&C\end{pmatrix}\ge0.}
\tag{5}
\]
All operators are independent of the spectral parameter and temperature. Also A_p>=kappa. If B=0, the high block can be omitted and h_p=C; all conclusions hold with zero error. Nestedness of the spaces in (4) makes the ordered Ritz eigenvalues nonincreasing with p whenever the indices are present.

An explicit basis-free realization uses only C and the first 2p inverse moments
\[
\mathcal M_r=BA^{-r}B^*,\qquad 1\le r\le2p.
\tag{6}
\]
On the coefficient space Q^(p+1), introduce the possibly noninjective map
\[
\mathcal T_p(v_0,v_1,\ldots,v_p)
=\left(\sum_{r=1}^pA^{-r}B^*v_r,\ v_0\right).
\]
Its exact Gram and energy forms are
\[
\mathbb G_p=\mathcal T_p^*\mathcal T_p
=\begin{pmatrix}I&0\\0&[\mathcal M_{r+s}]_{r,s=1}^p\end{pmatrix},
\tag{7}
\]
\[
\mathbb H_p=\mathcal T_p^*h_\sharp\mathcal T_p
=\begin{pmatrix}
 C&[\mathcal M_s]_{s=1}^p\\
 [\mathcal M_r]_{r=1}^p&[\mathcal M_{r+s-1}]_{r,s=1}^p
\end{pmatrix}.
\tag{8}
\]
Both forms are positive semidefinite, and ker G_p is annihilated by H_p. On (ker G_p)^perp, the matrix G_p^(-1/2) H_p G_p^(-1/2) is unitarily equivalent to (5). Here the decorated symbols in (7)-(8) denote forms, not partition functions. Every inverse is on the surviving quotient. A small positive eigenvalue of the moment Gram must not be silently discarded, and no uniform condition number for this redundant Gram is claimed.

These identities make the eventual cross-rank input concrete: the same inverse moments determine the inner product and the energy. Comparing their unweighted matrix entries alone is not a relative form comparison on this quotient.

## Resolvent error by a positive variational argument

For 0<=x<kappa, put
\[
\Sigma(x)=B(A-xI)^{-1}B^*,\qquad
\Sigma_p(x)=B_p(A_p-xI)^{-1}B_p^*,
\]
\[
F(x)=C-xI-\Sigma(x),\qquad
F_p^{\rm R}(x)=C-xI-\Sigma_p(x),\qquad
Z=I+\mathcal M_2.
\tag{9}
\]
The superscript R distinguishes the rational Schur function of the ordinary matrix (5) from the earlier Taylor polynomial pencil.

For v in Q, let u=(A-xI)^(-1)B*v and u_p=V_p(A_p-xI)^(-1)B_p*v. Galerkin orthogonality in the positive inner product A-xI gives exactly
\[
\langle v,(\Sigma-\Sigma_p)v\rangle
=\|u-u_p\|_{A-xI}^2
=\min_{w\in\mathscr X_p}\|u-w\|_{A-xI}^2.
\tag{10}
\]
The Taylor trial vector w=sum_(r=1)^p x^(r-1) A^(-r)B*v belongs to X_p. Its error is x^p A^(-p)(A-xI)^(-1)B*v. Consequently
\[
0\le\Sigma(x)-\Sigma_p(x)
\le x^{2p}BA^{-2p}(A-xI)^{-1}B^*
\le\epsilon_p(x)(Z-I),
\tag{11}
\]
\[
\boxed{\epsilon_p(x)=\frac{x^2}{\kappa-x}
\left(\frac{x}{\kappa}\right)^{2p-2}.}
\tag{12}
\]
Every inequality in (11) is a quadratic-form inequality obtained from (10) or functional calculus of A. No noncommuting operator square has been ordered.

The resolvent error is analytic at zero. The O(x^(2p)) estimate on a real interval, followed by scalar polarization, also shows that Sigma_p and Sigma have the same Taylor coefficients through degree 2p-1. This is the usual Hermitian doubled moment-matching property, not a new general Krylov theorem.

In particular the first two moments agree exactly. Indeed the zero-parameter solution A^(-1)B*v lies in X_p, so
\[
V_pA_p^{-1}B_p^*=A^{-1}B^*,\qquad
B_pA_p^{-1}B_p^*=\mathcal M_1,\qquad
B_pA_p^{-2}B_p^*=\mathcal M_2.
\tag{13}
\]
For x>=0 below kappa, functional calculus of A_p yields
\[
\frac{d}{dx}F_p^{\rm R}(x)
=-I-B_p(A_p-xI)^{-2}B_p^*\le-Z.
\tag{14}
\]
Thus the Z-normalized rational Schur function decreases at least at unit speed on this interval. A uniform bound independent of b follows:
\[
0\le Z^{-1/2}(F_p^{\rm R}(x)-F(x))Z^{-1/2}
\le\epsilon_p(x)I.
\tag{15}
\]

## Ordered physical eigenvalue comparison

Let e_j be the ordered physical finite-window eigenvalue densities below kappa, and t_j^(p) the ordered eigenvalues of h_p, all with multiplicity. Fix e_*<kappa and choose p so that
\[
e_*+\epsilon_p(e_*)<\kappa.
\tag{16}
\]
Then
\[
\boxed{e_j\le e_*\quad\Longrightarrow\quad
0\le t_j^{(p)}-e_j\le\epsilon_p(e_j).}
\tag{17}
\]
For the lower bound use compression min-max for h_sharp and (5); its ordered eigenvalues below kappa are precisely the physical ones. For the upper bound, the block congruence with A-xI identifies the physical count at x with the number of nonpositive eigenvalues of F(x). At x=e_j, (15) bounds the j-th ordered normalized Schur eigenvalue by epsilon_p(e_j). Equation (14) makes it nonpositive at x+epsilon_p(x). Condition (16) ensures that the rational function is still below its first possible pole. Applying the same block congruence to h_p proves the upper bound, including equality at a threshold. This proof has no factor involving the number of states and requires no gap between the low levels.

At zero energy the correspondence is exact already at p=1. Increasing p decreases the Ritz values. At fixed e_*, epsilon_p(e_*) is geometric in p. In contrast with the earlier polynomial pencil, (16) is necessary for this particular rational-root proof and is retained explicitly.

## Whole-subspace residual and a near-identity Gauss Gram

Fix e_1<kappa and let E_p=1_[0,e_1](h_p), T=h_p|_(E_p). Regard U=J_p E_p as an isometry from this low model space into the original ambient window. Put theta_1=e_1/kappa. The residual obeys
\[
\boxed{\|h_\sharp U-UT\|
\le r_p:=\frac{a_M b}{\kappa-e_1}\theta_1^p.}
\tag{18}
\]
This is an estimate for the entire spectral subspace, not a sum of per-eigenvector estimates.

To prove it, write the high and low rows of E_p as X_p and Y, so that X=V_p X_p is the high row of U. The high eigen-equation of h_p is the Sylvester equation
\[
A_pX_p-X_pT=-B_p^*Y.
\]
Since A_p>=kappa and 0<=T<=e_1, its norm-convergent inverse series is
\[
X_p=-\sum_{r=0}^{\infty}A_p^{-(r+1)}B_p^*YT^r.
\tag{19}
\]
For 1<=r<=p, induction using A^(-r)B* in X_p gives V_p A_p^(-r)B_p*=A^(-r)B*. Therefore
\[
X=-\sum_{r=1}^{p}A^{-r}B^*YT^{r-1}+\mathcal R_p,
\quad
\|\mathcal R_p\|\le\frac{b}{\kappa-e_1}\theta_1^p.
\tag{20}
\]
The residual has zero Q row and zero projection onto X_p. For the finite sum in (20), A times that sum plus B*Y lies in X_p. Only (I-V_pV_p*)A R_p remains in the residual, proving (18).

Because [h_sharp,Pi]=0 and h_sharp on (1-Pi) is at least kappa, the nonsinglet row W=(I-Pi)U satisfies a second separated Sylvester equation. Its inverse, written as the convergent integral of e^(-t h_sharp) times the forcing times e^(tT), has norm at most (kappa-e_1)^(-1). Hence
\[
\|(I-\Pi)U\|\le\zeta_p,
\qquad \zeta_p:=\frac{a_M b}{(\kappa-e_1)^2}\theta_1^p.
\tag{21}
\]
For the genuine Gauss Gram,
\[
\boxed{G_p^{s}=U^*\Pi U\ge(1-\zeta_p^2)I.}
\tag{22}
\]
Independently of (18), positivity gives the coarser bound G_p^s>=1-e_1/kappa, because U*h_sharp U=T. Thus the Gram is invertible on this low subspace even before p is large. Unlike the redundant moment Gram (7), this physical Gram is now uniformly controlled.

Define the actual singlet isometry and its ordinary physical Hamiltonian by
\[
\mathcal V_p=\Pi U(G_p^s)^{-1/2},\qquad
\mathfrak h_p=\mathcal V_p^*h\mathcal V_p\ge0.
\tag{23}
\]
All source states retain exactly their entropy under V_p. For zeta_p<=1/2,
\[
\|\mathcal V_p-U\|\le2\zeta_p,\qquad
\mathfrak h_p\le T+\frac{e_1\zeta_p^2}{1-\zeta_p^2}I.
\tag{24}
\]
Indeed G_p^s=I-W*W, and expansion of G^(-1/2) on both sides of T gives the second bound without a commutation assumption. The positive nonsinglet energy was discarded only in this upper-bound step.

There is a sharper ordered statement without the error in (24). Let A_s=U*Pi h Pi U. The omitted sector contains its penalty, so
\[
A_s\le T-\kappa(I-G_p^s).
\tag{25}
\]
On the span of the first j eigenvectors of T, with t_j^(p)<=e_1,
A_s-t_j^(p)G_p^s <= T-t_j^(p)I-(kappa-t_j^(p))(I-G_p^s) is nonpositive. Generalized min-max and physical compression min-max therefore give, for every index in E_p,
\[
\boxed{e_j\le\mu_j^{(p)}\le t_j^{(p)},}
\tag{26}
\]
where mu_j^(p) are the ordered eigenvalues of mathfrak h_p. The lower bound refers to the full physical finite-window sequence. In particular (17) also bounds the physical reconstruction's spectral error whenever the matched model level belongs to E_p. This is not an assertion that the range of V_p is invariant under h.

## Logarithmic order at fixed rank multiplier and cutoff

For a concrete symbolic buffer take
\[
e_*=\kappa/2,\qquad e_1=3\kappa/4.
\]
For p>=2, condition (16) holds and e_*+epsilon_p(e_*)<=5kappa/8<e_1. At fixed q,K and 0<=m<=1, (3) gives zeta_p<=C_(q,K) M(3/4)^p. For any prescribed r>0 choose
\[
p(M)=2+\left\lceil\frac{(r+2)\log M}{2|\log(3/4)|}\right\rceil.
\tag{27}
\]
Then
\[
\epsilon_{p(M)}(e_*)\le C M^{-r},\qquad
I-G_{p(M)}^s\le C M^{-r}I,\qquad
\|\mathcal V_{p(M)}-U\|\le C M^{-r/2}.
\tag{28}
\]
The direct energy upper error in (24) is also O(M^(-r)). Constants are independent of n and m for this fixed finite K. The continuum cutoff later depends on positive m, so this does not provide mass-uniform continuum control.

## Provenance and boundary

Projection onto inverse-Krylov spaces, Hermitian doubled moment matching, and the variational interpretation of the resolvent are established tools. Primary background read for this batch is R. W. Freund, [Padé-Type Model Reduction of Second-Order and Higher-Order Linear Dynamical Systems](https://arxiv.org/abs/math/0410195), especially Sections 6-7. The Schur spectral background remains G. Dusson, I. M. Sigal and B. Stamm, [The Feshbach-Schur map and perturbation theory](https://arxiv.org/abs/2105.02058), Theorem 1.2. Their general methods are not claimed as new. Equations (4)-(28), including all required error and projection arguments, are derived here rather than invoking a perturbative theorem with unchecked hypotheses.

The new application is the positive Hermitian hierarchy for the actual Gauss-penalized BFSS blocks, its dimension-free low-level error, and its quantitative near-identity physical reconstruction. The target-dependent inverse moments and Gauss projector have not been evaluated or compared between ranks. The hierarchy may fill P already at low order; no dimension reduction or polynomial-time algorithm is asserted.

No numerical example, parameter scan, previous-script rerun, independent subagent review, or formal verification was performed. The proofs are new research deductions and remain subject to independent review. Thermal use and a precise, still conditional cross-rank moment certificate are given in [Hermitian thermal transport](hermitian-thermal-transport.md).
