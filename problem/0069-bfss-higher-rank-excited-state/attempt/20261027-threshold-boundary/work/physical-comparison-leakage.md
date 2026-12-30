# Orthogonal spectral decomposition of the unresolved physical comparison

Date: 2026-10-28. Cache batch: 004. Status: exact operator identities and a sufficient spectral-window criterion. The required BFSS spectral-window matrices are not estimated. This is not a bound on the missing physical comparison.

## Fixed setup

Use the full physical Hamiltonian \(H=H_3^{\rm phys}\), complete free Cartan Hamiltonian \(K\), and the source-pinned wave operator \(W=W_{\rm C}\) from [complete singleton radiation](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-complete-singleton-radiation.md), equations (16)–(17). The inherited premises are

\[
W^*W=1,\qquad e^{-itH}W=We^{-itK},\qquad
P=WW^*\text{ reduces }H,
\tag{1}
\]

and the range of \(W\) is absolutely continuous. This does not identify it with the full absolutely continuous subspace: binary channels, other continuous components and the entire point spectrum remain possible in \(1-P\).

Let \(T:\mathscr K\to\mathscr H_{\rm C}\) and \(U:\mathscr K\to\mathscr H_{\rm phys}\) be isometries on the same finite coefficient space. They may be the new zero-average preparation \(T_0,U_0\) in [zero-average admission](zero-average-radiation.md). Write

\[
B=\zeta(H-E-i\zeta)^{-1},\quad
G=\zeta(K-E-i\zeta)^{-1},\quad
D=U-WT,
\tag{2}
\]

where \(E>0\), \(\zeta>0\). All operators in the following identities are bounded. No derivative or domain assertion about \(D\) is needed.

## Exact positive splitting

Define the in-channel coefficient discrepancy and the complementary physical component by

\[
\Xi=W^*U-T,\qquad Y=(1-P)U.
\tag{3}
\]

Then

\[
D=W\Xi+Y,\qquad BD=WG\Xi+BY.
\tag{4}
\]

The two terms in the second identity lie in orthogonal reducing subspaces. Consequently, as positive matrices on the complete coefficient space,

\[
\boxed{(BD)^*BD=\Xi^*G^*G\Xi+Y^*B^*BY.}
\tag{5}
\]

In particular cancellation between these two terms is impossible. This is more precise than bounding the whole comparison by its source norm, or allowing arbitrary coherent cancellation between channel and non-channel pieces.

The full compact-input response instead satisfies

\[
\boxed{(BU)^*BU=(T+\Xi)^*G^*G(T+\Xi)+Y^*B^*BY.}
\tag{6}
\]

Coherent interference remains inside the first term of (6), between the nominal coefficient and its actual in-channel discrepancy. The genuinely complementary physical response is still positive and independent. Also

\[
\Xi^*\Xi+Y^*Y=D^*D\le4I,
\tag{7}
\]

because both \(U\) and \(WT\) are isometries. This coupled bound is better than separately paying \(\|\Xi\|^2\le4\) and \(\|Y\|^2\le1\).

## A concrete spectral-window criterion

For \(\Delta>0\), use the actual full spectral projectors

\[
P_{K,\Delta}=\mathbf1_{\{|K-E|\le\Delta\}},\qquad
P_{H,\Delta}=\mathbf1_{\{|H-E|\le\Delta\}},
\]

and define the finite positive matrix

\[
\mathsf N_\Delta=
\Xi^*P_{K,\Delta}\Xi+Y^*P_{H,\Delta}Y.
\tag{8}
\]

Let \(c_\Delta=\zeta^2/(\Delta^2+\zeta^2)\). The scalar Lorentzian lies between \(c_\Delta\) and one inside the window, and between zero and \(c_\Delta\) outside it. Spectral calculus in the two orthogonal spaces gives

\[
\boxed{c_\Delta\mathsf N_\Delta
\le (BD)^*BD
\le(1-c_\Delta)\mathsf N_\Delta+c_\Delta D^*D.}
\tag{9}
\]

No parent atom is deleted in either projector.

At the original target \(0<\kappa_*<1\), take

\[
\Delta=5\zeta/\sqrt{\kappa_*},\qquad
c_\Delta=\frac{\kappa_*}{25+\kappa_*}.
\tag{10}
\]

If the actual matrix could be certified to satisfy

\[
\boxed{\mathsf N_\Delta\le\kappa_* I/4,}
\tag{11}
\]

then (7) and (9) would imply

\[
\boxed{(BD)^*BD<\frac{41}{100}\kappa_* I
<\frac{49}{100}\kappa_* I.}
\tag{12}
\]

Thus (11) is one explicit sufficient route to the new comparison norm \(7\sqrt{\kappa_*}/10\). Under the parameters of the companion note its physical energy half-width is
\(\Delta=5\cdot2^{-12164}\sqrt M\,p^{-3}\).

The matrices in (8) are finite on the input coefficient space, but their entries involve genuine infinite-dimensional physical spectral information. No enclosure for them is supplied here. A finite spatial discretization or values at a finite energy grid do not by themselves certify (11).

## The point-spectrum obstruction is literal

Let \(\Pi_E=\mathbf1_{\{E\}}(H)\). Since the range of \(W\) is absolutely continuous, \(\Pi_EW=0\). Therefore

\[
\Pi_ED=\Pi_EU,\qquad
\boxed{(BD)^*BD\ge U^*\Pi_EU.}
\tag{13}
\]

The atom has Lorentzian multiplier exactly one, irrespective of how small \(\zeta\) is. A claimed comparison bound \(\|BD\|\le c\sqrt{\kappa_*}\) necessarily controls the actual overlap \(\|\Pi_EU\|\le c\sqrt{\kappa_*}\). The analogous contribution at another energy \(e\) carries the exact factor \(\zeta^2/((e-E)^2+\zeta^2)\).

Equation (13) does not prove a BFSS atom exists, nor does it rule one out. It identifies an actual unknown retained by the comparison, rather than concealing it inside the already controlled free radiation component.

## Why charge admission and small free radiation do not suffice by themselves

A simple abstract model shows the logical independence, even with all sixteen supercharges. It is not a BFSS counterexample and does not satisfy the BFSS geometry or full physical source estimates.

Let \(F=\mathbb C^{256}\) carry Hermitian Clifford generators \(\gamma_\alpha\), with \(\{\gamma_\alpha,\gamma_\beta\}=2\delta_{\alpha\beta}\). On \(\mathscr H_{\rm C}=L^2((0,\infty),d\lambda;F)\), take \(K\) to be multiplication by \(\lambda\), and free charges \(S_\alpha=\sqrt\lambda\,\gamma_\alpha\). Enlarge to

\[
\mathscr H=\mathscr H_{\rm C}\oplus F,\qquad
H=K\oplus EI_F,\qquad
Q_\alpha=S_\alpha\oplus\sqrt E\,\gamma_\alpha.
\tag{14}
\]

The inclusion \(Wf=(f,0)\) is an isometric intertwiner with absolutely continuous range, and is itself a wave-operator identification with constant time limit.

For \(d>0\), choose a normalized scalar function supported in \([E+d,E+2d]\) and let \(T_d:F\to\mathscr H_{\rm C}\) tensor that function with the identity. For any fixed \(0<\tau<1\), set

\[
U_d x=(\sqrt{1-\tau^2}\,T_dx,\tau x).
\tag{15}
\]

Both \(T_d\) and \(U_d\) are isometries. All sixteen charge residuals obey

\[
\|Q_\alpha U_d-U_d\sqrt E\gamma_\alpha\|
\le\sqrt{1-\tau^2}\,d/\sqrt E,
\tag{16}
\]

because \(\sqrt{E+2d}-\sqrt E\le d/\sqrt E\). At the same time

\[
\|GT_d\|\le\zeta/d,\qquad
\|B(U_d-WT_d)\|\ge\tau.
\tag{17}
\]

Take \(d\to0\) with \(\zeta/d\to0\). Charge admission errors and free radiation both tend to zero, yet the comparison retains an arbitrary fixed atom overlap. Normalized charge covariance does not change this conclusion. Only a physical dynamical estimate, not those two abstract properties, can rule out this behavior in the original model.

## Use in the next batch

For the actual zero-average packets, the nominal radiation norm is now negligible at the target scale. The remaining tasks are quantitatively the in-channel matrix \(\Xi^*G^*G\Xi\) and the complementary matrix \(Y^*B^*BY\), or a sound enclosure of (8). The unaddressed source-input complement \(B_z\mathcal C_{\rm weak}(1-U_0U_0^*)\) remains a third separate requirement.

The exact rational budget in (12), and an illustrative finite-dimensional check of the orthogonal identity (5), are included in [check-zero-average.py](../script/check-zero-average.py). Those algebra checks do not compute the physical matrices. The original all-rank positive point-spectrum question remains unresolved.