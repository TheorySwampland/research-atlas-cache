# Frozen preparation and energy selection for the full physical response

Date: 2026-10-28. Cache batch: 005. **Status:** a conditional full-physical-response theorem on a large, spectrally selected input subspace and a positive-measure set of energies. The theorem is not uniform on the preceding fixed packet space or at every energy. No higher-rank positive eigenvalue, absence theorem, or numerical BFSS resolvent certificate is established.

## Result

Retain the original source parameters

\[
\begin{gathered}
M\ge1,\quad p=1+M,\quad L=2^{4835}p,\quad b=L/64,\\
s=2^{40}+8\log(2p),\quad N=\lfloor\sqrt s/2^{18}\rfloor\ge4,\\
\zeta=2^{-19500}\sqrt M\,p^{-5},\qquad
\kappa=\kappa_*=2^{-14672}p^{-4}.
\end{gathered}
\tag{1}
\]

Return to the original complete cube preparation, before the zero-average restriction of batch 004. Its coefficient space has dimension

\[
d=2^{15}N^{18}\ge2^{51}.
\tag{2}
\]

Fix its carrier and its *entire physical preparation* once, at

\[
E_*=3M/4,\qquad
T_*:\mathbb C^d\to\mathscr H_{\rm C},\qquad
U_*:\mathbb C^d\to\mathscr H_{\rm phys}.
\tag{3}
\]

Both maps are isometries. In particular the compact correction and its exact Gram normalization in \(U_*\) are fixed at \(E_*\), not changed when the observation energy varies. Put

\[
\Gamma=\frac{\sqrt s\sqrt M}{64L},\qquad
J_M=[E_*-\Gamma/2,E_*+\Gamma/2],
\quad B_E=\zeta(H_3-E-i\zeta)^{-1},\quad
G_E=\zeta(K-E-i\zeta)^{-1}.
\tag{4}
\]

**Theorem.** Under the inherited physical preparation and source-response estimates identified below, there is a measurable set \(\mathcal G_M\subset J_M\) satisfying

\[
\boxed{|\mathcal G_M|\ge(1-5\pi/32)|J_M|>
\frac{57}{112}|J_M|>\frac12|J_M|.}
\tag{5}
\]

For every \(E\in\mathcal G_M\), a coefficient projection \(P_E\) has rank at least \(d/2\ge2^{50}\) and satisfies

\[
\boxed{
\begin{aligned}
\|(B_EU_*)P_E\|^2&\le\kappa/5,\\
\|(G_ET_*)P_E\|^2&\le\kappa/5,\\
\|B_E(U_*-W_{\rm C}T_*)P_E\|^2&\le2\kappa/5
<49\kappa/100.
\end{aligned}}
\tag{6}
\]

The last bound is an actual comparison estimate, including the physical complementary spectrum, on this selected subspace. It is not a bound on the entire original coefficient space, the entire batch-004 zero-average space, or their input complements.

The original weak and central source columns remain non-small on these inputs. After normalizing their output Grams, there are physical isometries \(V_{\rm weak}(E)\) and \(V_0(E)\) of rank at least \(2^{50}\), with ranges respectively in \(\operatorname{Ran}\mathcal C_{\rm weak}(E)\) and \(\operatorname{Ran}\mathcal C_0(E)\), such that

\[
\boxed{
\|B_EV_{\rm weak}(E)\|<\frac{83}{160}\sqrt\kappa,
\qquad
\|B_EV_0(E)\|<\frac{389}{640}\sqrt\kappa.
}
\tag{7}
\]

Both squared coefficients are strictly below \(1/2\). These are full physical normalized-resolvent estimates, not estimates solely within the Cartan radiation range.

A further corollary below holds one selected *coefficient subspace* fixed on an interval of explicit half-width \(\zeta\sqrt\kappa/64\). No actual good energy or selected basis has been numerically located.

## Inherited input and standard background

The BFSS source remains fixed at commit `104716666422a5bb310d009b335baf713fea58a5`. The exact inherited inputs are:

- [Central weak admission](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-central-weak-admission.md), equations (4)–(15), constructs the complete cube and compact energy-shifted lift, including all carrier spinors, all six Weyl copies, the physical normal support and the full positive Gram. Equations (16)–(21) give its source admission from a first-order charge residual. Equation (3) supplies the central-source tail.
- [Admitted radiation response](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-admitted-radiation-response.md), equations (2)–(5), gives uniform full-physical source-response bounds on the energy band, including the coercive removed input.
- [Complete singleton radiation](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-complete-singleton-radiation.md), equations (16)–(17), gives the isometric intertwiner \(W_{\rm C}\), so \(B_EW_{\rm C}=W_{\rm C}G_E\). No completeness of its physical range is assumed.

These inherited research claims have not been independently re-proved. This batch does not use a higher-rank moment estimate, absence of parent atoms, a quantitative wave-operator convergence rate, or ground-state uniqueness. The energy integral used below is standard Poisson-kernel spectral calculus, not a new general spectral-averaging theorem; compare Matthew J. Colbrook, [Computing Spectral Measures and Spectral Types](https://doi.org/10.1007/s00220-021-04072-4), equation (1.10) and the following resolvent representation. Its needed form is proved directly here.

## One preparation is admitted throughout the observation interval

The original cube uses a carrier of length \(\sqrt{2E_*}\), all \(N^{18}\) product sine envelopes and the full \(2^{15}\)-dimensional positive carrier-charge fiber. Set

\[
U_*=(J_{\rm reg}+Z_{E_*})T_*
\bigl[T_*^*(J_{\rm reg}+Z_{E_*})^*(J_{\rm reg}+Z_{E_*})T_*\bigr]^{-1/2}.
\tag{8}
\]

The Gram is at least the identity. All factors in (8) remain frozen. The inherited estimates before their coarser final rounding give

\[
\|(Q-\sqrt{E_*})U_*\|
\le\frac{192\pi N}{L}+\frac{2^{-100}}L
<\frac{\sqrt s}{384L}.
\tag{9}
\]

Indeed \(N\le\sqrt s/2^{18}\), \(\sqrt s\ge2^{20}\), and

\[
\frac{192(22/7)}{2^{18}}+2^{-120}
=\frac{33}{14336}+2^{-120}<\frac1{384},
\qquad \frac1{384}-\frac{33}{14336}=\frac{13}{43008}.
\tag{10}
\]

Only the first-order charge domain of the zero-extended sine profiles is used. The correction in (9) is the complete inherited correction, not a retained-channel part.

For \(p\ge2\), \(\log(2p)\le p\) and \(s\le2^{40}p\). Thus

\[
\Gamma/M\le2^{-4821}/\sqrt{pM}<1/2,
\tag{11}
\]

and \(J_M\subset[M/2,M]\). For every \(E\in J_M\),

\[
\sqrt E+\sqrt{E_*}
\ge(\sqrt{1/2}+\sqrt{3/4})\sqrt M
>\frac32\sqrt M.
\]

Consequently

\[
|\sqrt E-\sqrt{E_*}|
\le\frac{\Gamma}{3\sqrt M}
=\frac{\sqrt s}{192L},\qquad
\boxed{\|(Q-\sqrt E)U_*\|\le\frac{\sqrt s}{128L}.}
\tag{12}
\]

The physical support remains compactly inside \(B_L\), and the original observation loss remains \(\|(1-A)U_*\|\le2^{-200}\). The proof of the inherited admission bound (20) depends only on this support, that observation loss and (12), not on rebuilding the preparation at the observed energy. It gives, **uniformly for \(E\in J_M\)**,

\[
\|\mathcal C_{\rm weak}(E)U_*-U_*\|<1/8,
\quad
\|\mathcal C_{\rm weak}(E)U_*a\|\ge7\|a\|/8,
\quad
\|\mathcal C_0(E)U_*a\|\ge3\|a\|/4.
\tag{13}
\]

The stronger response comparison also survives:

\[
\boxed{
\|B_E\mathcal C_{\rm weak}(E)U_*-B_EU_*\|<\kappa/256.
}
\tag{14}
\]

For precision, the identity underlying (14) is the full source identity

\[
B_E\mathcal C_{\rm weak}(E)U_*-B_EU_*=
B_E(\mathcal C_{\rm weak}(E)-\mathcal C(E))U_*
+B_E(\mathcal C(E)-A)U_*-B_E(1-A)U_*.
\tag{15}
\]

The first two operator bounds are uniform in the original energy band. The last input is supported in the same controlled coercive region, because \(U_*\) retains its original support. The source's complete coercive-response bound therefore applies at every \(E\in J_M\). Neither commutation of source factors nor multiplication of the coarse source-norm loss \(1/8\) by a resolvent contraction is used to prove (14).

The source columns in (13)–(15) may vary discontinuously with \(E\), due to their local spectral projectors. They will **not** be the columns averaged below.

## Positive operator-valued energy integral

For a self-adjoint operator \(H\), a fixed finite-dimensional isometry \(U\), and a fixed height \(\zeta>0\), the spectral theorem gives

\[
\boxed{
\int_{\mathbb R}U^*\frac{\zeta^2}{(H-E)^2+\zeta^2}U\,dE
=\pi\zeta I.
}
\tag{16}
\]

For a vector \(a\), apply the spectral measure of \(Ua\) and Tonelli's theorem to the nonnegative scalar kernel. The scalar integral is \(\pi\zeta\) at every spectral value. Polarization proves the matrix identity. This argument covers pure point, singular continuous and absolutely continuous spectrum simultaneously. There is no trace over the infinite-dimensional physical Hilbert space.

On the finite coefficient space in (3), define

\[
\mathsf A(E)=U_*^*B_E^*B_EU_*+T_*^*G_E^*G_ET_*\ge0.
\tag{17}
\]

Applying (16) to the two fixed isometries proves

\[
\int_{\mathbb R}\mathsf A(E)\,dE=2\pi\zeta I,
\qquad
\int_{J_M}\operatorname{Tr}\mathsf A(E)\,dE\le2\pi\zeta d.
\tag{18}
\]

At the actual parameters,

\[
\boxed{\frac{\zeta}{\Gamma\kappa}=\frac{2^{13}}{\sqrt s}\le\frac1{128}.}
\tag{19}
\]

This ratio, rather than any free-wave decay estimate, makes the following full physical conclusion quantitative.

Let

\[
\mathcal G_M=\{E\in J_M:\operatorname{Tr}\mathsf A(E)\le\kappa d/10\}.
\tag{20}
\]

The matrix is norm-continuous in \(E\), hence the set is measurable. Markov's inequality, (18) and (19) give

\[
|J_M\setminus\mathcal G_M|
\le20\pi\zeta/\kappa
\le(5\pi/32)\Gamma.
\tag{21}
\]

Since \(\pi<22/7\), this proves (5), with \(1-5(22/7)/32=57/112\).

For \(E\in\mathcal G_M\), take the actual finite matrix projection

\[
P_E=\mathbf1_{[0,\kappa/5]}(\mathsf A(E)).
\tag{22}
\]

Every discarded eigenvalue is greater than \(\kappa/5\), while the full trace is at most \(\kappa d/10\). Thus fewer than \(d/2\) dimensions are discarded, in particular \(\operatorname{rank}P_E\ge d/2\). On its range,

\[
P_E\mathsf A(E)P_E\le(\kappa/5)P_E.
\tag{23}
\]

The selected space consists of physical gauge-singlet inputs, but it need not be closed under the sixteen supercharges, rotations, or any particular fermionic decomposition. No reducing BFSS symmetry sector is asserted.

## Full comparison and normalized source response

The individual first two bounds of (6) follow by positivity in (17). For the comparison, retain the *joint* bound: for every \(a\in\operatorname{Ran}P_E\),

\[
\begin{aligned}
\|B_E(U_*-W_{\rm C}T_*)a\|^2
&=\|B_EU_*a-W_{\rm C}G_ET_*a\|^2\\
&\le2\bigl(\|B_EU_*a\|^2+\|G_ET_*a\|^2\bigr)\\
&\le(2\kappa/5)\|a\|^2.
\end{aligned}
\tag{24}
\]

The exact isometric intertwining is used only in the first two lines. No physical spectral projection, atom or complementary channel was removed. In particular (24) controls both positive terms of the [batch-004 comparison decomposition](physical-comparison-leakage.md) on the selected inputs. It does not make those terms small on their entire old domain.

By (14),

\[
\|B_E\mathcal C_{\rm weak}(E)U_*P_E\|
\le\sqrt{\kappa/5}+\kappa/256
<\frac{581}{1280}\sqrt\kappa,
\tag{25}
\]

using \(\sqrt{1/5}<9/20\) and \(\kappa<1\). Let

\[
F_E=\mathcal C_{\rm weak}(E)U_*|_{\operatorname{Ran}P_E},\qquad
V_{\rm weak}(E)=F_E(F_E^*F_E)^{-1/2}.
\tag{26}
\]

Equation (13) gives \(F_E^*F_E\ge49I/64\). Therefore \(V_{\rm weak}(E)\) is a physical isometry and (25) yields the first estimate in (7), because

\[
\frac87\left(\frac9{20}+\frac1{256}\right)=\frac{83}{160}.
\tag{27}
\]

This is an exact normalization on the selected source range, not a commutation of a Gram through \(P_E\).

The inherited central-source tail is \(\epsilon_{\rm en}=2^{-23628}p^{-4}\). Since

\[
\epsilon_{\rm en}/\sqrt\kappa=2^{-16292}p^{-2}<1/512,
\tag{28}
\]

the same reasoning, now using the lower bound \(3/4\) in (13), gives a normalized central-source isometry \(V_0(E)\) and

\[
\|B_EV_0(E)\|
<\frac43\left(\frac9{20}+\frac1{256}+\frac1{512}\right)\sqrt\kappa
=\frac{389}{640}\sqrt\kappa.
\tag{29}
\]

The squared constants are \(6889/25600<1/2\) and \(151321/409600<1/2\), respectively. These results reconcile large source admission with small full response on many selected directions.

## One fixed selected subspace on an actual interval

There is a buffered choice of good energy. The middle half \(J_M^{\rm mid}\) of \(J_M\) has length \(\Gamma/2\), so (5) implies

\[
|\mathcal G_M\cap J_M^{\rm mid}|>\Gamma/112>0.
\tag{30}
\]

Choose any \(E_g\) in this intersection, and fix the projection \(P_g=P_{E_g}\). Put

\[
h_M=\zeta\sqrt\kappa/64
=2^{-26842}\sqrt M\,p^{-7},\qquad
I_M=[E_g-h_M,E_g+h_M].
\tag{31}
\]

Equation (19) gives \(h_M/\Gamma\le\kappa^{3/2}/8192<1/4\), so \(I_M\subset J_M\). Resolvent identities give, without a spectral-type assumption,

\[
\|B_E-B_{E_g}\|\le|E-E_g|/\zeta,
\qquad
\|U_*-W_{\rm C}T_*\|\le2.
\tag{32}
\]

Hence throughout \(I_M\), with the *same* coefficient subspace,

\[
\boxed{
\|B_E(U_*-W_{\rm C}T_*)P_g\|
\le\left(\sqrt{2/5}+\frac1{32}\right)\sqrt\kappa
<\frac{109}{160}\sqrt\kappa<\frac7{10}\sqrt\kappa.
}
\tag{33}
\]

Here \(\sqrt{2/5}<13/20\). Applying (32) to the compact physical input and then the uniform source estimates gives normalized weak and central source response coefficients, respectively,

\[
\frac87\left(\frac9{20}+\frac1{64}+\frac1{256}\right)
=\frac{601}{1120},\qquad
\frac43\left(\frac9{20}+\frac1{64}+\frac1{256}+\frac1{512}\right)
=\frac{1207}{1920}.
\tag{34}
\]

Their squares are again below \(1/2\). The coefficient subspace \(\operatorname{Ran}P_g\) and compact preparation \(U_*P_g\) are fixed on \(I_M\). The source columns and their normalized output spaces may still vary with \(E\); no contrary assertion is made. The location \(E_g\) has not been computed.

## A nonreal-resolvent residual test for the finite selection

The projection (22) involves genuine full-operator information. It can be soundly certified at a specified energy without numerically constructing \(W_{\rm C}\), provided full residual bounds are available.

Let \(X_H:\mathbb C^d\to D(H_3)\), \(X_K:\mathbb C^d\to D(K)\) be trial resolvent columns, and retain their full residuals

\[
R_H=(H_3-E-i\zeta)X_H-U_*,\qquad
R_K=(K-E-i\zeta)X_K-T_*.
\tag{35}
\]

Write

\[
S_E=\binom{B_EU_*}{G_ET_*},\qquad
\widehat S_E=\zeta\binom{X_H}{X_K},\qquad
\left\|\binom{R_H}{R_K}\right\|\le\eta.
\]

Normalized resolvent contraction gives \(\|S_E-\widehat S_E\|\le\eta\). If \(\|\widehat S_E\|\le a_0\), then

\[
\boxed{\|\mathsf A(E)-\widehat S_E^*\widehat S_E\|
\le2a_0\eta+\eta^2.}
\tag{36}
\]

Add any certified finite Gram integration error \(\epsilon_G\) to the right side, calling the result \(\delta_G\). A computed coefficient subspace \(P\) certified to satisfy

\[
P\widehat{\mathsf A}(E)P\le(\kappa/5-\delta_G)P
\tag{37}
\]

then obeys (23) and all its response consequences. No unbounded inverse is numerically replaced by a finite matrix in this argument. In particular a residual computed only after spatial discretization is not automatically \(R_H\), and a zero-extended Dirichlet approximation with unmatched normal derivative need not belong to \(D(H_3)\). Such boundary defects must be controlled or avoided by using actual global-domain trial columns.

There is no \(1/\zeta\) amplification in the *normalized* residual-to-response bound (36), but producing the full residual enclosures and accurately represented \(U_*,T_*\) at this extremely small scale remains a major numerical task. No such BFSS computation was performed. The accompanying script checks constants and a synthetic diagonal residual example only.

## Quantifier boundary and a failed shortcut

Freezing the input is essential. For example let \(H\) be multiplication by \(\lambda\) on \(L^2((0,\infty))\), and for \(E\in[1,2]\) let \(u_E\) be the unit indicator of \([E-\epsilon,E+\epsilon]\), with \(0<\epsilon<1/2\). Then

\[
\|\zeta(H-E-i\zeta)^{-1}u_E\|^2
\ge\frac{\zeta^2}{\epsilon^2+\zeta^2}.
\tag{38}
\]

For \(\epsilon\ll\zeta\ll1\), its energy integral on \([1,2]\) is near one, not bounded by \(\pi\zeta\). Thus substituting the moving \(U_{M,E}\) directly into (16) would be invalid. Equations (9)–(15) supply the missing bridge: one actual preparation remains admitted across a sufficiently wide observation interval while the source-response error stays uniformly small.

The positive theorem deliberately pays for this bridge by selecting energies and coefficient directions. It does not control the discarded half of the prepared coefficient space, the physical source-input complement, all energies in \([M/2,M]\), or the original fixed zero-average preparation at a prescribed energy. The good directions need not form complete supersymmetry multiplets or a reducing subspace. Every unknown parent atom is included in (16); an atom can cause bad energies or be concentrated in discarded coefficient directions. A positive-measure good set therefore cannot exclude even unbounded point spectrum.

The new content is the explicit uniform-admission interval, the full-physical energy/rank selection, its normalized-source and stable-interval consequences, and the stated residual test. The fundamental spectral integral itself is standard. The original all-rank positive point-spectrum assertion and the core-tail nonzero problem remain unresolved.
