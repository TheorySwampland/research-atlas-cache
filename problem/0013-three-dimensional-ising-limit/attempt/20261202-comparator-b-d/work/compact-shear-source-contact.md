# Compact native shear flux and its exact magnetic contact

A one-site conditional identity lifts the [Wick-free planar cut comparison](flat-shear-wick-free-drift.md) to arbitrary compact lattice regions. It gives explicit bounded-range flux components, a local Wick-ordered breaking term, and a source contact in the original Ising law. In the two-probe contact there is a positive, explicit coefficient of the correct translation derivative. The additional contact cumulants and the integrated breaking term have to be controlled together to obtain a continuum Ward identity.

## Local divergence, including the return faces

Work in the translation- and cubic-invariant zero-field infinite free state at the original coupling \(\beta_c\). Fix \(e_1\) as the translation direction. Define \(d_x=\sigma_{x-e_1}-\sigma_{x+e_1}\), \(s_x=\sum_{y\sim x}\sigma_y\), and \(\epsilon_x=\sigma_x-\tanh(\beta_c s_x)\). Let \({\cal C}_x\) be the four transverse neighbors \(x\pm e_2,x\pm e_3\), and \(V_x\) the signed Wick-ordered polynomial of the previous construction at this site, with internal contractions taken in the original infinite law. On \(d_x\ne0\) the two longitudinal signs cancel in \(s_x\). For four signs \(c\), the identity
\[
 \tanh(\beta_c\sum c)= A_1\sum c + A_3\sum_{|I|=3}\prod_{i\in I}c_i,\qquad
 A_1=\frac{\tanh(4\beta_c)+2\tanh(2\beta_c)}8,\quad
 A_3=\frac{\tanh(4\beta_c)-2\tanh(2\beta_c)}8
\]
follows by evaluating at sums \(2,4\) and using oddness. As before, the contractions to the longitudinal site cancel by reflection. Cubic symmetry makes the sum of the three internal pair correlations in \({\cal C}_x\setminus\{c\}\) the same for each \(c\); denote it by \(g_\perp\). Put \(b=A_1+A_3g_\perp\). Then
\[
 d_x\epsilon_x=d_x\sigma_x-b\,d_x\!\sum_{y\in{\cal C}_x}\sigma_y-A_3 V_x.
\]
For the backward divergence \(\nabla_i^- u(x)=u(x)-u(x-e_i)\), define
\[
 \begin{split}
 E(x)&=\sigma_x\sigma_{x+e_1},\qquad B_j(x)=d_x\sigma_{x+e_j},\\
 C_j(x)&=\sigma_x\sigma_{x+e_1-e_j}
                  +\sigma_{x+e_1}\sigma_{x-e_j}\qquad(j=2,3).
 \end{split}
\]
Directly,
\[
 d_x\sigma_x=-\nabla_1^-E(x),\qquad
 d_x(\sigma_{x+e_j}+\sigma_{x-e_j})
     =\nabla_j^- B_j(x)-\nabla_1^- C_j(x).
\]
In the second identity, after canceling the forward \(B_j(x)\), the two residual diagonal-bond differences exactly equal \(-\nabla_1^-C_j(x)\). Hence the genuine local lattice vector
\[
 J_1=-E+b(C_2+C_3),\qquad J_j=-bB_j\quad(j=2,3)
\]
obeys the **pointwise** identity
\[
 \sum_i\nabla_i^-J_i(x)=d_x\epsilon_x+A_3V_x .
 \tag{1}
\]
Summing against \(h(ax)\) with compact \(h\) gives a flux supported where the forward differences of \(h\) are nonzero, by exact summation by parts. An indicator gives the corresponding closed lattice flux; a smooth \(h\) keeps a buffered collar. All return-face contributions are included. The vector need not yet be a symmetric or traceless stress tensor. On a full plane the two tangential divergences in the appropriate orientation sum to zero, reproducing the flat identity with \(b\) as its two-point renormalization.

## The actual source contact and its positive two-point part

Conditional on all spins other than \(\sigma_x\), \(\epsilon_x\) has mean zero and \(\mathbb E[\epsilon_x\sigma_x\mid \sigma_{\ne x}]=\operatorname{sech}^2(\beta_c s_x)\). Set \(v_x=\operatorname{sech}^2(\beta_c \sum_{{\cal C}_x}\sigma_y)\); multiplying by \(d_x\) allows this transverse-only replacement. For \(X_R(f)=A_R^{-1}\sum_y f(ay)\sigma_y,\ A_R^2=R^3\chi_R,\ a=1/R\), let \(X_R^{\ne x}\) omit site \(x\). The exact contact in (1) with two probes is
\[
 \langle d_x\epsilon_x X_R(f)X_R(g)\rangle
 = A_R^{-1}\left[
     f(ax)\langle d_xv_x X_R^{\ne x}(g)\rangle+
     g(ax)\langle d_xv_x X_R^{\ne x}(f)\rangle\right].
 \tag{2}
\]
The term with both factors using \(\sigma_x\) vanishes because \(\sigma_x^2=1\). In particular (2) has no support in a source-free collar.

For any linear magnetic probe \(Y\), the dressed difference in (2) has the decomposition
\[
 \langle d_xv_x Y\rangle=\gamma\langle d_xY\rangle+{\cal R}_x(Y),
 \qquad \gamma=\langle v_x\rangle\ge\operatorname{sech}^2(4\beta_c)>0.
 \tag{3}
\]
Here the explicit remainder contains only fourth and sixth cumulants in which both the longitudinal difference and \(Y\) are in the connected block (with a possible transverse two-point multiplier). To see this, expand the even function \(v_x\) in the Walsh monomials of the four transverse signs: the empty term, the six pair terms, and the full product. Expand each expectation into cumulants, treating \(d_x\) as a linear slot. Any block containing \(d_x\) but not \(Y\) vanishes by \(e_1\) reflection, since all transverse sites lie on the fixed plane. The block consisting of \(d_x,Y\) leaves the full ordinary expectation of \(v_x\); all other surviving blocks have order four or six by zero-field spin flip. Thus there is no assumption of Gaussianity in the positive coefficient of the two-point contact.

Now choose \(h=1\) on the buffered support of \(f\) and \(h=0\) on the separated support of \(g\). Along an actual two-point convergent normalized subsequence with covariance \(K\), the first term of (3) in the integrated contact, tested with \(a^{-1}\sum_x h(ax)\), tends to
\[
 -2\gamma\int f\,\partial_1(K*g)=
 2\gamma\,\langle\Phi(\partial_1f)\Phi(g)\rangle .
\]
Indeed the convolution \(\chi_R^{-1}\sum_yG(x-y)g(ay)\), smoothly extended, converges together with its first derivative on compact sets by the fixed-factor susceptibility and smooth source bounds; the lattice difference of \(d_x\) gives \(-2a\,\partial_1\). This is the correct relative buffered translation contact with a single positive factor, fixed by the original law and independent of the two probes. It holds *also* in the branch \(\chi_R/R^2\to0\); this contact computation is not a Wick contraction of the collar score itself.

## Remaining compact test

The full closed flux in (1), divided by \(2\gamma a\), has the desired two-point translation Ward value **if** the scaled signed sum of the source-contact remainder \({\cal R}_x\) in (2) and the bulk response \(A_3\langle V_x X_R(f)X_R(g)\rangle\) vanishes. It is their joint signed sum that matters. The bulk term is the Wick-free quartic drift from the plane, now over the full weighted volume. The bare flux can have scalar mixing and its fluctuations have not been controlled. No assertion is made that the two remaining terms vanish separately, that the flux converges as a local tensor, or that a microscopic cumulant here is already a separated non-Gaussian witness.
