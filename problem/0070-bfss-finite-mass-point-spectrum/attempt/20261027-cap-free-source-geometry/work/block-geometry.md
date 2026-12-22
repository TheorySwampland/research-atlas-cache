# A cap-free flag cover and a larger majority-block window

## Target and scope

The original target is existence of exact positive eigenvalues of the canonical relative BFSS operator with \(2N\varepsilon_N\) approaching a strictly positive finite limit. It remains unresolved.

This note gives a new, fully explicit geometric input to the accepted physical block-source mechanism: the entire flag quotient admits an operator-norm net with its true dimension \(q=N^2-\sum_jn_j^2\). On a Hilbert--Schmidt ball, this removes the automatic matrix-cap factor \(\sqrt N\) from the macroscopic-profile volume estimate. It improves the polynomial-radius profile tradeoff and the exact point-witness occupation alternative. No state is projected onto the resulting moving block.

The source is read-only and pinned at commit
[104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/commit/104716666422a5bb310d009b335baf713fea58a5).
All inherited physical statements below come from this source unit, not from another research unit.

## A horizontal operator-norm parameterization

Fix a profile \(\boldsymbol n=(n_1,\ldots,n_s)\), \(s\ge2\), of \(N\). Let

\[
K=\prod_jU(n_j),\qquad
q=N^2-\sum_jn_j^2,\qquad
\mathfrak m=\{H=H^*:P_j^0HP_j^0=0\text{ for every }j\}.
\]

The real dimension of \(\mathfrak m\) is \(q\).

**Lemma.** Every coset of \(U(N)/K\) has a representative \(e^{iH}\) with \(H\in\mathfrak m\) and \(\|H\|_{\rm op}\le\pi\).

**Proof.** Minimize Hilbert--Schmidt geodesic energy among paths from \(I\) to the compact coset. A minimizing endpoint exists. A shortest group path to it is \(U(s)=e^{isH}\), \(0\le s\le1\), where a principal Hermitian logarithm can be chosen with \(\|H\|_{\rm op}\le\pi\). The path is also an energy minimizer among paths ending anywhere in the coset.

For each block-diagonal Hermitian \(B\), the variation

\[
U_t(s)=e^{isH}e^{istB}
\]

has admissible endpoint. Its energy is exactly

\[
\int_0^1\|U_t(s)^*\partial_sU_t(s)\|_{\rm HS}^2\,ds
=\|H\|_{\rm HS}^2+2t\,\operatorname{Tr}(HB)+t^2\|B\|_{\rm HS}^2.
\]

Minimality for both signs of \(t\) gives \(\operatorname{Tr}(HB)=0\) for every such \(B\). Thus \(H\in\mathfrak m\). This variation avoids differentiating the distance at a cut locus. \(\square\)

A volumetric packing in the \(q\)-dimensional normed space \((\mathfrak m,\|\cdot\|_{\rm op})\) gives an \(\epsilon\)-net of its radius-\(\pi\) ball with

\[
\#\mathcal N_\epsilon\le(1+2\pi/\epsilon)^q.
\]

The exponential map is operator-norm Lipschitz on Hermitian matrices:

\[
\|e^{iH}-e^{iJ}\|_{\rm op}\le\|H-J\|_{\rm op},
\]

by the integral formula obtained by differentiating \(e^{i(1-t)H}e^{itJ}\). Hence the exponentiated net covers every flag with the same cardinality, measured by distance between these unitary representatives.

## A cap-free tube-volume theorem

Use the real Euclidean space of nine traceless Hermitian matrices,

\[
d=N^2-1,\qquad D=9d,\qquad |y|^2=\sum_i\|y_i\|_{\rm HS}^2.
\]

For a flag \(P\), let \(\mathsf E_Py=(\sum_jP_jy_iP_j)_i\), and let

\[
e_{\boldsymbol n}(y)=\min_P\|y-\mathsf E_Py\|.
\]

All relative scalar block centers are retained. Fix \(R>0\), \(0<\eta\le R\), and set \(\delta=\eta\sqrt q/N\).

If \(|y|\le R\) and \(e_{\boldsymbol n}(y)\le\delta\), choose a minimizing flag \(P=UP^0U^*\) and \(z=\mathsf E_Py=Uz_0U^*\). The orthogonal projection property gives \(|z_0|\le R\). If \(\|U-V\|_{\rm op}\le\epsilon\), then

\[
|Uz_0U^*-Vz_0V^*|\le2R\epsilon.
\]

Consequently a unitary net of mesh \(\epsilon=v\delta/(2R)\) covers the moving tube by at most

\[
(1+4\pi R/(v\delta))^q
\]

fixed-flag tubes of width \((1+v)\delta\). No matrix operator-norm cap has been used.

For a fixed flag the normal dimension is \(9q\). The elementary cross-section estimate gives

\[
\frac{|\{|y|<R:\ e_P(y)\le a\}|}{|B_D(R)|}
\le
\left(\sqrt{\frac{ed}{q}}\frac aR\right)^{9q}.
\]

Choosing \(v=1/8\), using \(\sqrt d/N\le1\) and \(\delta\le R\), proves

\[
\boxed{
\frac{|\{|y|<R:\ e_{\boldsymbol n}(y)\le\eta\sqrt q/N\}|}{|B_D(R)|}
\le
\min\left\{1,\left[
C_{\rm op}\frac{N}{\sqrt q}\left(\frac\eta R\right)^8
\right]^q\right\},
}
\]

where

\[
C_{\rm op}=(1+32\pi)(9/8)^9e^{9/2}.
\]

The \(q\)-dimensional net has paid one of the nine normal dimensions per broken color direction. The remaining factor \(N/\sqrt q\) reflects the prescribed width normalization; it is bounded for macroscopic \(q\), but need not be bounded for a one-particle split.

For \(0<\theta<1\), define exactly the source invariant scalar function

\[
f_\theta(y)=\min_{q(\boldsymbol n)\ge\theta N^2}
\frac{Ne_{\boldsymbol n}(y)}{\sqrt{q(\boldsymbol n)}}.
\]

Its Lipschitz constant is at most \(\theta^{-1/2}\). There are at most \(2^{N-1}\) ordered rank compositions. Therefore, whenever

\[
B_\theta=C_{\rm op}\theta^{-1/2}(\eta/R)^8<1,
\]

the complete profile union satisfies

\[
\boxed{
\frac{|\{|y|<R:\ f_\theta(y)\le\eta\}|}{|B_D(R)|}
\le \min\{1,\,2^{N-1}B_\theta^{\theta N^2}\}.
}
\]

This is a Euclidean ball theorem. An unrestricted Gaussian statement is not inferred: the net transfer used \(|y|\le R\).

## Transfer to the actual BFSS operator

The source
[physical bridge](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-actual-heat-source-bridge.md)
uses

\[
h=d^{-1},\qquad
L_N=-h^2\Delta+2U+2\Phi\ge0,\qquad
U\ge0,\qquad
\|\Phi(y)\|\le4\sqrt2|y|.
\]

Its actual volume-to-gap inequality says that a domain \(\Omega\subset B_D(R)\) with relative volume at most \(e^{-\kappa d}\) has

\[
L_{N,\Omega}^{D}\ge
\left[\frac{81}{e^2R^2}e^{2\kappa/9}-8\sqrt2 R\right]I.
\]

It applies to all fermion components and the physical gauge subspace, also after a constant full-color restriction. This statement concerns the original kinetic and fermionic operator.

Fix \(a>0\) and \(p>27a/16\), and put

\[
R_N=2N^a,\qquad \eta_N=N^{a-p},\qquad
\kappa_N=\frac{27}{2}(1+a\log N),
\]
\[
K_N=8p\log N-\log(256C_{\rm op}),\qquad
A_N=\frac{\kappa_Nd+(N-1)\log2}{N^2}.
\]

For all sufficiently large \(N\), define \(\theta_N\in(0,1)\) as the unique solution

\[
\boxed{\quad
\theta_N\left(K_N+\frac12\log\theta_N\right)=A_N.
\quad}
\]

Existence and uniqueness follow because the left side is strictly increasing whenever it is positive, it vanishes at \(e^{-2K_N}\), and \(K_N>A_N\) for large rank. Moreover

\[
\theta_N\longrightarrow\theta_\infty=\frac{27a}{16p}.
\]

Apply the new volume theorem at width \(4\eta_N\). Its exact factor is
\(256C_{\rm op}\theta_N^{-1/2}N^{-8p}\). The defining equation gives

\[
\frac{|\{|y|<R_N:\ f_{\theta_N}(y)<4\eta_N\}|}{|B_D(R_N)|}
\le e^{-\kappa_Nd}.
\]

Thus the original local operator has the same useful physical gap as the source construction,

\[
\boxed{
L_{N,\{|y|<R_N,\ f_{\theta_N}<4\eta_N\}}^{D}
\ge R_N\left(\frac{81e}{8}-8\sqrt2\right)I
>15R_NI.
}
\]

The gain is that the old relation \(\theta_\infty=27a/(16p-1)\) has become \(27a/(16p)\).

## An uncapped fixed-scale split tube

There is also a useful consequence at every rank \(N\ge4\), without a rank limit in the constants. Put

\[
R=2,\qquad \theta=\frac34,\qquad b=\frac1{16},
\qquad
S_N=\{|y|<2,\ f_{3/4}(y)\le1/16\}.
\]

No matrix cap is imposed. Its complete profile volume obeys

\[
\frac{|S_N|}{|B_D(2)|}\le e^{-\kappa_Nd},\qquad
\kappa_N=\frac{\beta N^2-(N-1)\log2}{N^2-1},
\]
\[
\beta=\frac34\left[8\log32-
\log\left(\frac{2C_{\rm op}}{\sqrt3}\right)\right]
=13.051226280191\ldots>\frac{521}{40}.
\]

The displayed strict rational lower bound on \(\beta\) is certified by [finite rational logarithm bounds](../check/geometry_certificate.py). Together with \(\log2<7/10\), it gives

\[
(\beta-13)N^2-(N-1)\log2+13
>\frac{N^2}{40}-\frac7{10}N+13
=\frac{(N-14)^2}{40}+\frac{81}{10}>0.
\]

Thus \(\kappa_N>13\) for every \(N\ge4\). The physical gap formula yields

\[
L_{N,\{|y|<2,\ f_{3/4}<1/16\}}^D
\ge\left[\frac{81}{4e^2}e^{26/9}-16\sqrt2\right]I>25I.
\]

Combining the same volume bound with the new
[whole-spectral-space volume observation](volume-observation.md) gives the stronger direct global conclusion

\[
\boxed{
\|\mathbf1_{S_N}\mathbf1_{[0,1]}(L_N)\|^2
\le4e^{-(N^2-1)/8},\qquad N\ge4.
}
\]

This includes the complete tube up to its width and radial boundaries, with no buffer or matrix-cap hypothesis. It is a geometric exclusion of sufficiently split configurations, not a statement that the complementary configurations have low capacity. The source fixed-scale result required a native matrix cap of two and used buffered observation.

## Source preservation and polynomial tradeoff

The
[source polynomial-radius theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-polynomial-radius-source.md)
uses only this local gap, the same invariant distance and its Lipschitz bound in the subsequent observation and IMS steps. They therefore apply unchanged. Set

\[
\xi=2-p+\frac{3a}{2}>0,\qquad
\alpha_N=e\exp\left[-\frac{2\sqrt{10R_N}\eta_N\sqrt{\theta_N}}{eh}\right],
\qquad
\Delta_N=\frac{\pi^2h^2}{4\theta_N\eta_N^2}.
\]

Then \(\alpha_N\le e e^{-cN^\xi}\) and \(\Delta_N/R_N=O(N^{-2\xi})\).

Here the source-preservation statement is made on an original gauge-invariant Dirichlet domain \(D_N\subset B_D(R_N)\), retaining any existing ordinary domain restriction and constant full-color restriction. For its actual source row \(T\), \(\|T\|\le A\), \(q_{L_{N,D_N}}[Tu]\le e_N\|u\|^2\), the source scalar deletion into \(D_N\cap\{f_{\theta_N}>\eta_N\}\) has

\[
\delta_N=\left(A\alpha_N+\sqrt{\frac{e_N}{5R_N}}\right)^2,
\qquad T_{\rm g}^*T_{\rm g}\succeq T^*T-\delta_NI,
\]
\[
q[T_{\rm g}u]\le
\left[\left(1+\frac{2\Delta_N}{5R_N}\right)e_N+
2\Delta_NA^2\alpha_N^2\right]\|u\|^2,
\]
\[
\|[\mathsf Q_\alpha,\chi_{\rm g}]T\|^2
\le2\Delta_NA^2\alpha_N^2+\frac{2\Delta_Ne_N}{5R_N}.
\]

In particular \(e_N=o(h)\) retains the same scale. The accepted low-eigenvalue and true-heat transfer also retain their formulas, since their only new input is precisely this local gap.

The parameter interval is now

\[
\frac{27a}{16}<p<2+\frac{3a}{2}.
\]

It is nonempty exactly when \(0<a<32/3\). For strict majority retention one needs \(\theta_\infty<1/2\), and the admissible radius range becomes \(0<a<16/15\). The source ranges were \(a<31/3\) and \(a<31/30\), respectively. These are limits of this particular estimate, not physical maximal radii.

More generally, for a requested fraction \(\beta\in(0,1)\), put

\[
j=\lfloor1/\beta\rfloor,\qquad
\Theta(\beta)=1-j\beta^2-(1-j\beta)^2.
\]

The accepted exact profile optimization gives a compression of rank greater than \(\beta N\) if

\[
\frac{27a}{16p}<\Theta(\beta),\qquad
0<a<\frac{32\Theta(\beta)}{27-24\Theta(\beta)}.
\]

The source numerator \(31\) is replaced by \(32\).

## An explicit radius-\(N\) consequence

Choose

\[
a=1,\qquad p=\frac{55}{16}.
\]

Then

\[
\eta_N=N^{-39/16},\qquad
\theta_N\to\frac{27}{55},\qquad
\xi=\frac1{16},\qquad
\Delta_N=O(N^{7/8}),\qquad
\frac{\Delta_N}{R_N}=O(N^{-1/8}).
\]

Every retained configuration has, by the unchanged source adaptive hierarchy, an actual compressed block \(P\) with

\[
\operatorname{rank}P>b_{\theta_N}N,\qquad
b_\theta=\frac{1+\sqrt{1-2\theta}}2,
\qquad b_{\theta_N}\to\frac{1+1/\sqrt{55}}2,
\]

and with \(Y_i=\sqrt N\,y_i\),

\[
\inf_{\substack{A=PAP\ne0\\ A=A^*,\ \operatorname{Tr}A=0}}
\frac{\sum_i\|[A,PY_iP]\|_{\rm HS}^2}{\|A\|_{\rm HS}^2}
>\frac{b_{\theta_N}^2}{16}N^{-51/4}.
\]

The full inertia has more than \(b_{\theta_N}^2N^2-1\) eigenvalues at least that large. The infimum includes all traceless directions, including commutant directions.

The direct global observation, with no bounded-domain premise on its input, is

\[
\boxed{
\left\|\mathbf1_{\{|y|\le N,\ f_{\theta_N}\le2\eta_N\}}
\mathbf1_{[0,10N]}(L_N)\right\|
\le e e^{-cN^{1/16}}.
}
\]

Combining this with the already proved shrinking inner barrier yields the following necessary condition on every original exact mass-window witness. Let

\[
r_*=\left(\frac{81}{16\sqrt2}\right)^{1/3},
\qquad \delta_N^{\rm in}=\frac{\log(eN)}{\sqrt d}.
\]

Except for probability at most

\[
e^2e^{-2c_*\log^2(eN)}+e^2e^{-2cN^{1/16}},
\]

the native eigenvector lies either in

\[
\{r_*-\delta_N^{\rm in}<|y|\le N,\ f_{\theta_N}>2\eta_N\}
\]

or in \(\{|y|>N\}\). The former set has the explicit strict-majority compression above. This improves the source radius-\(N\) fraction from \((1+1/\sqrt{109})/2\) to \((1+1/\sqrt{55})/2\), and its geometric observation exponent from \(N^{1/32}\) to \(N^{1/16}\). It does not control the division of probability between the annulus and the exterior.

## Optional current transfer

The accepted
[polynomial-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-polynomial-radius-current.md)
uses the same geometric gap and then pays the actual cutoff derivative through

\[
\nu=p+\frac76+\frac a2,\qquad \gamma=2p-\nu,
\]
\[
\frac{|\text{current}|+|\text{Ward flux}|}{q}
\le C\left[N^{3/2}m^{\nu-1}e^{-cm^\xi}
+N^{\nu+3/2}r_N^2\right].
\]

For the new radius-\(n\) parameters,

\[
\nu=\frac{245}{48},\qquad
\gamma=\frac{85}{48},\qquad
\nu+\frac32=\frac{317}{48},\qquad
\xi=\frac1{16}.
\]

Retaining the source's already enlarged forest floor \(r_N=O(N^{-33/8})\) gives relative source debit \(O(N^{-79/48})\). The sufficient child threshold becomes
\(m=\lceil(\log N)^{17}\rceil\), in place of \(\lceil(\log N)^{33}\rceil\). This transfers the same actual weighted current; it does not suppress the surviving majority block or the farther exterior. No new residual is discarded.

## What remains

The new complete flag cover, cap-free volume bound and finite-rank calibration have direct proofs above. The physical observation, source, heat, adaptive compression and current interfaces are inherited at their stated scope from the pinned source and are not re-audited here.

Neither the new block geometry nor the exact occupation alternative constructs an eigenvector or excludes the entire massive window. The surviving interacting block, smaller children and exterior still need an independent dynamical estimate.

