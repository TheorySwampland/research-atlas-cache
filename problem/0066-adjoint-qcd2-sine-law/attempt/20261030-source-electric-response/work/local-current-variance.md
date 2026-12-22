# A local Sugawara bound for current variance

Date: 2026-10-31 (Asia/Shanghai).

Status: a local quadratic-form inequality, proved in an ordinary conformal current representation and transferred to every locally normal punctured representation. It controls a smeared current's **second moment**, rather than only its mean or the stress lower bound. Applied to the doubled fermion net, it gives a uniform collar bound for the mixed current in source extraction. It does not identify an arbitrary smooth current with a genuine compact-group endpoint generator.

## Motivation and normalization

The first batch constructs a closed auxiliary source current form but retains the physical endpoint problem. The reference [punctured-stress theorem](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/punctured-stress.md) transfers the local quantum energy inequality to that source. What a source-Casimir comparison also needs is a local upper bound for a quadratic charge moment.

Let a unitary affine current net have Sugawara stress tensor with central charge \(c\). Use circle length \(L\), Hermitian current components, and

\[
[J_n^a,J_m^b]=if^{ab}{}_dJ_{n+m}^d
+\kappa n\delta^{ab}\delta_{n,-m},
\qquad (J_n^a)^*=J_{-n}^a.
\tag{1}
\]

The dimensionless conformal generator is \(L_0\geq0\), and the cylinder stress convention is

\[
H_{\rm cyl}=T_L(1)=\frac{2\pi}{L}(L_0-c/24),
\qquad H_+=\frac{2\pi}{L}L_0.
\tag{2}
\]

For a real smooth Lie-algebra-valued smearing \(f\), put

\[
f_n^a=\frac1L\int_0^L f^a(x)e^{-2\pi inx/L}\,dx,
\qquad J(f)=\sum_{n,a}f_{-n}^aJ_n^a.
\tag{3}
\]

Every constant denoted \(C\) below may depend on this fixed finite Lie algebra, the level and normalization, but not on \(L\), the representation multiplicity, or the state. The proof first takes the ordinary vacuum representation. Its conclusion is local, so a global circle representation will not be required of the eventual source.

## The local inequality

Choose real \(h\in C_c^\infty(I)\), where \(I\) is a proper circle interval, and set \(w=h^2\). Require the support of \(f\) to be a compact subset of \(\{w>0\}\). Define

\[
A_w(f)=\int_I\frac{|f|^2}{w},
\qquad B_w(f)=\int_I w|f'|^2,
\qquad I(w)=4\int_I|h'|^2.
\tag{4}
\]

At zeros of \(w\), the expression \(w'^2/w\) is understood through the last definition, so \(I(w)=\int w'^2/w\). The operator

\[
\mathcal P_w=T_L(w)+\frac{c}{48\pi}I(w)I
\tag{5}
\]

is nonnegative. This is the compact-support cylinder version of the chiral QEI; the normalization agrees with [Fewster–Hollands, Theorem 4.1 and equation (4.4)](https://arxiv.org/html/math-ph/0412028v2#S4.SS1). The primary source was retrieved for this batch; the required coordinate calculation is reproduced below.

The new conclusion is the form inequality

\[
\boxed{
J(f)^2\ \leq\ C A_w(f)\,\mathcal P_w
+C\sqrt{A_w(f)B_w(f)}\,I.
}
\tag{6}
\]

In particular \(D(\mathcal P_w^{1/2})\subset D(J(f))\). An ordinary circle zero-mode Casimir bound has been replaced by a genuinely local statement involving stress only inside \(I\). The source need not possess a global ordinary-spin CAR Hamiltonian or a global representation of this larger current net.

## Global current estimate

The Sugawara identity gives

\[
\sum_a\|J_0^a\psi\|^2+
2\sum_{n>0,a}\|J_n^a\psi\|^2
\leq C\langle\psi,L_0\psi\rangle.
\tag{7}
\]

First fix one Hermitian color direction \(a\) and write its current smearing as its zero, annihilation and creation parts. Cauchy–Schwarz bounds the annihilation part by

\[
\left\|\sum_{n>0}f_{-n}^aJ_n^a\psi\right\|^2
\leq\left(\sum_{n>0}|f_n^a|^2\right)
\left(\sum_{n>0}\|J_n^a\psi\|^2\right).
\tag{8}
\]

For a fixed color direction, the commutator of this annihilation part with its adjoint is exactly the central scalar \(\kappa\sum_{n>0}n|f_n^a|^2\); the structure-constant contribution vanishes. Hence the creator norm has the same bound plus that scalar. The zero mode is covered by (7). Sum over colors using the finite-dimensional norm inequality, rather than incorrectly discarding the non-Abelian cross commutators of a multi-color smearing. Parseval and Cauchy–Schwarz give

\[
\sum_n|f_n|^2=\frac1L\int|f|^2,
\qquad
\sum_{n>0}n|f_n|^2
\leq\frac1{2\pi}
\left(\int|f|^2\int|f'|^2\right)^{1/2}.
\tag{9}
\]

Thus

\[
J(f)^2\leq C\left(\int|f|^2\right)H_+
+C\left(\int|f|^2\int|f'|^2\right)^{1/2}I.
\tag{10}
\]

This is initially a form inequality on the finite-energy core. No operator norm of a current mode is claimed.

## Localizing the energy by a change of coordinate

Temporarily replace \(w\) by \(w_\epsilon=w+\epsilon>0\). Set

\[
\gamma_\epsilon'(x)=\frac{a_\epsilon}{w_\epsilon(x)},
\qquad
a_\epsilon=\frac{L}{\int_0^Lw_\epsilon^{-1}},
\tag{11}
\]

so that \(\gamma_\epsilon\) is a circle diffeomorphism. A current has conformal weight one, so its transformed smearing is

\[
F_\epsilon(y)=f(\gamma_\epsilon^{-1}(y)).
\]

The relevant norms transform exactly as

\[
\int|F_\epsilon|^2dy=a_\epsilon A_{w_\epsilon}(f),
\qquad
\int|F_\epsilon'|^2dy=a_\epsilon^{-1}B_{w_\epsilon}(f).
\tag{12}
\]

Their product is independent of the possibly small \(a_\epsilon\). The cylinder stress transformation gives

\[
U_{\gamma_\epsilon}T_L(w_\epsilon)U_{\gamma_\epsilon}^*
=a_\epsilon H_{\rm cyl}
-\frac{c}{48\pi}\int\frac{w'^2}{w+\epsilon}\,I.
\tag{13}
\]

Indeed, \(\gamma''/\gamma'=-w'/w_\epsilon\), and the integral of \(w_\epsilon\{\gamma_\epsilon,x\}\) is one half of the displayed derivative integral. Equations (2) and (13) imply

\[
a_\epsilon U_{\gamma_\epsilon}^*H_+U_{\gamma_\epsilon}
=T_L(w_\epsilon)
+\frac{c}{48\pi}\int\frac{w'^2}{w+\epsilon}\,I
+\frac{\pi c}{12L}a_\epsilon I.
\tag{14}
\]

Apply (10) to \(F_\epsilon\), conjugate back, and use (12)–(14). Because \(w\) vanishes on an open arc, \(a_\epsilon\to0\). Since \(f\) is supported strictly where \(w>0\), both profile norms in (12) have finite limits. Also

\[
\int\frac{w'^2}{w+\epsilon}\longrightarrow I(w).
\]

On the common smooth finite-energy core, \(T(w+\epsilon)\to T(w)\). Taking the limit proves (6), including the absence of a residual cylinder-energy scalar. Closing the positive form on the right gives its stated domain consequence. The stress lower bound (5) follows from the same calculation with \(H_+\geq0\).

The proof does not require the limiting singular diffeomorphism to exist as a unitary. Only ordinary positive-weight transformations are used, followed by a local form limit.

## Transfer to a punctured source

Both \(J(f)\) and \(T(w)\) are affiliated with the even local algebra of \(I\). Their bounded resolvents belong to that algebra. A normal representation preserves the positive resolvent inequalities equivalent to (6), and normality identifies the represented spectral limits. Therefore (5)–(6) hold in every locally normal representation of that local algebra.

In particular, one may take the doubled local fermion algebra in a source interval avoiding the puncture. It is locally the ordinary \(2d\)-Majorana net. The mixed bilinears between the two copies are components of its \(\mathfrak{so}(2d)_1\) current, and its Sugawara stress is precisely the sum of the two copy stresses. Normality of the source on the proper interval, tensored with the ordinary auxiliary vacuum, is enough to transfer (6). No whole-circle \(\mathrm{Spin}(2d)_1\) source extension has been assumed.

For a fixed antisymmetric matrix in the copy/color indices, write the mixed collar generator as

\[
M(f)=i\int f(x)\,\psi_{\rm s}^{a}(x)A_{ab}\psi_{\rm v}^{b}(x)\,dx,
\tag{15}
\]

with the conventional normalization absorbed into \(A\). This is a smeared current, defined as its affiliated self-adjoint generator, rather than a bare coincident product. Equation (6) bounds \(M(f)^2\) with the doubled stress on its right-hand side. Lie-algebra-valued bounded coefficient profiles are handled by the same finite color sum as in (8)–(10).

## Fixed-width variance on the actual source family

Take profiles of the form

\[
f_\ell(x)=F((x-x_0)/\ell),\qquad
w_\ell(x)=W((x-x_0)/\ell),
\tag{16}
\]

with fixed smooth shapes and \(\operatorname{supp}F\Subset\{W>0\}\Subset I\), and assume the circle is larger than this support. Then

\[
A_{w_\ell}(f_\ell)=O(\ell),\quad
B_{w_\ell}(f_\ell)=O(\ell^{-1}),\quad
I(w_\ell)=O(\ell^{-1}).
\tag{17}
\]

For the cup output of a translation-averaged input with the reference free-energy density bound, current/stress intertwining gives

\[
\omega_{\rm s}(T_{\rm s}(w_\ell))
\leq Cg^2\ell+CL^{-2}\ell.
\tag{18}
\]

The auxiliary vacuum contributes its known cylinder term and no positive extensive energy. Thus (6) yields the uniform estimate

\[
\boxed{
\omega_{{\rm s}\otimes{\rm v}}(M(f_\ell)^2)
\leq C\,[1+(g\ell)^2+(\ell/L)^2].
}
\tag{19}
\]

For \(\ell\asymp g^{-1}\) and \(gL\) large, this is \(O(1)\), with all source descendants and exterior correlations retained. It also applies to several fixed collar components by a finite sum. Translation averaging is used to obtain (18) from a total input energy bound; a nonaveraged state with energy concentrated at the chosen collar would need its actual local moment instead.

This gives a second route to the mixed-current estimate in [endpoint-transport.md](endpoint-transport.md). That note uses short-circle extraction to transfer the same local second moment. The present argument supplies a state-independent local form inequality and can be reused for other localized current generators.

## What this does not identify

A smeared Lie-algebra current \(J(f)\) is not automatically the generator of an independent compact endpoint SU(4) action. Such an action must be constructed first; only then can its pullback be estimated by (6). Likewise a bounded derivative moment in a gauge frame does not by itself make the energy cost local: an uncancelled rotor coefficient can still multiply it by \(g^2L\). The two-anchor Gauss cancellations and the inherited scalar convention must be retained.

The gain is a uniform local **upper** bound for the current square that enters that comparison. It supplies neither the positive mass-pair lower bound nor the full canonical source/gauge reclosure on its own.
