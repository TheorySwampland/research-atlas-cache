# Physical dark-kernel exclusion on actual shape trajectories

**Quantum continuation.** The subsequent [same-candidate normal calculation](quantum-dark-kernel.md) resolves the low-normal-mode gate left at the end of this note. It derives the full three-mode harmonic operator and its actual matrix source, solves the complete shifted internal equation, and proves that every fixed finite normal level acquires a nonzero first correction in the actual residual-seven component. The correction cannot hide entirely in the residual scalar. It does not substitute a quantum width into the real parameter below. The complete crest and outgoing matching kernel remain unproved.

Date: 2026-11-28. This note proves an empty **leading transport** kernel for a specified family of actual real principal trajectories close to the occupied rotating well. It acts on the compulsory dark projector derived from the actual supercharges. It is not yet an empty radiation kernel, and it does not replace the original core matching equation.

The result distinguishes two cases that cannot be decided from a generic mixing claim. The exact equilateral relative equilibrium has the nonzero invariant dark space proved in [the orbit calculation](rotating-orbit-dark-kernel.md). A sufficiently small nonzero anisotropic radial velocity, evolving by the actual Hamilton equations at the same angular momentum, eliminates every physical leading amplitude that would remain in that compulsory dark space throughout a local time interval.

The actual source is [the signed triangle transport](dark-transport-source.md), with full angular connection as in [covariant transport](dark-band-transport.md). The new dynamical input is the exact [shape jet](shape-transport-jet.md), certified by [shape_transport_jet.py](shape_transport_jet.py). The complete representation calculation is [shape-kernel representation](shape-kernel-representation.md).

## Statement and quantifier

Use the unit-side normalization of the well, so
\[
u(0)=v(0)=1/\sqrt2,\qquad j=\sqrt3/2.
\]
Let the two Jacobi vectors remain in the orthogonal spatial planes \(13\) and \(24\), with lengths \(u(t),v(t)\) and angular velocities \(j/u^2,j/v^2\). Their exact principal shape equations are
\[
\begin{aligned}
\ddot u&=\frac{j^2}{u^3}-\partial_u W(u,v),\\
\ddot v&=\frac{j^2}{v^3}-\partial_v W(u,v),\\
W(u,v)&=\sqrt2\,u+\sqrt2\sqrt{u^2+3v^2}.
\end{aligned}
\tag{S.1}
\]
Give these equations the initial radial velocities
\[
\dot u(0)=\delta,\qquad \dot v(0)=-\delta.
\tag{S.2}
\]
There is a fixed small time interval and a \(\delta_0>0\) such that all these trajectories with \(|\delta|<\delta_0\) remain in the regular isolated triangle band. Their angular momentum is unchanged; their principal energy is \(9/2+\delta^2\). Rescaling restores the original normalized side \(2/9\).

Let \(U_\delta(t)\) be the **complete first internal transport** on the full fast-plus-Cartan triangle module, with scalar focusing separated. Let \(K=\operatorname{Spin}(5)\) fix the four-dimensional position-momentum space. For either circulation write \(\mathcal F^K\) for the physical coherent amplitude space. The result is
\[
\boxed{
\bigcap_{|t|<T}
\ker\left[(1-P_{\mathcal D}(q_\delta(t)))
U_\delta(t)\big|_{\mathcal F^K}\right]
=\{0\},
\quad 0<|\delta|<\delta_0.
}
\tag{S.3}
\]
The same vector is transported at every time in this intersection. Arbitrary independent test sources at different points are not used. Restricting further to the actual Weyl or color-conjugation subspace cannot create a kernel. At \(\delta=0\), (S.3) is false by the exact orbit result.

For \(\lambda_k=(k,k,0,0)\), the coherent evaluation isomorphism in the orbit note identifies \(\mathcal F^K\) with the complete ordered physical body for \(k\ge7\). Its normalized inverse loses only a power of \(k\). This pays the ordinary-parent interpretation of the leading amplitude; it does not turn the first transport into an exact finite-\(k\) Schrödinger solution.

## The actual forty-dimensional span

The first transport is quadratic on fifty-six real Majoranas. Let \(O_\delta(t)\) be its orthogonal fundamental evolution, and let \(R_\delta(t)\) be the actual rank-eight isometry whose Clifford volume defines \(P_{\mathcal D}\). In the transported frame set
\[
Z_\delta(t)=O_\delta(t)^{-1}R_\delta(t),
\qquad \mathcal N_\delta(t)=\operatorname{Ran}Z_\delta(t).
\tag{S.4}
\]
The sixteen complete leading supercharges, including the actual slow angular and radial momenta, are parallel along the actual Hamilton flow. In a co-moving spinor frame their column space is parallel even when their displayed basis rotates. The initial residual eight-plane is orthogonal to all sixteen charges, and this remains true under transport. Therefore \(\mathcal N_\delta(t)\) lies in a **fixed forty-dimensional real complement** \(\mathcal V_\delta\) of the complete charge space. This is a consequence of the actual Ward identity, not a deletion of a fermion sector.

All maps commute with the fixed physical \(K\). Its real eight-dimensional spinor is quaternionic, and
\[
\mathcal V_\delta\simeq5\times\mathbb R^8_K.
\]
An irreducible rank-eight \(K\)-invariant subspace is consequently a quaternionic multiplicity line. Thus (S.4) gives a curve in \(\mathbb H\mathrm P^4\). The commuting orthogonal group on this multiplicity space is \(\operatorname{Sp}(5)\).

The exact dynamical jet proves that this curve uses the whole complement when \(\delta\ne0\) is sufficiently small. At \(\delta=0\), the four blocks \(Z_0,Z_0',Z_0'',Z_0'''\) span the orbit's thirty-two-dimensional active space \(\mathcal C_0\), and
\[
4Z_0^{(4)}+33Z_0''+27Z_0=0
\]
at the initial time. Differentiate its left side with respect to the **actual initial velocity parameter**:
\[
F_1=
\left.\partial_\delta\left(
4Z_\delta^{(4)}(0)+33Z_\delta''(0)+27Z_\delta(0)
\right)\right|_{\delta=0}.
\tag{S.5}
\]
The exact certificate, including the derivative of the angular velocities, the actual Yukawa coefficient, and the shape equation, gives
\[
\boxed{
F_1^t(1-P_{\mathcal C_0})F_1
=\frac{210681}{8}I_8.
}
\tag{S.6}
\]
This is a derivative identity, not a numerical evaluation at a chosen nonzero \(\delta\). Analytic dependence implies that adjoining the fourth derivative raises the rank to at least forty for every sufficiently small nonzero real \(\delta\). Parallel supercharges bound it by forty, so
\[
\boxed{
\operatorname{span}_{t}\mathcal N_\delta(t)=\mathcal V_\delta,
\qquad 0<|\delta|<\delta_0.
}
\tag{S.7}
\]
The common physical spinor kernel does not follow merely from this rank. The next two steps supply that implication.

## Reflections and the actual curve

For a quaternionic line \(\ell\subset\mathbb H^5\), let
\[
s_\ell=I-2P_\ell\in\operatorname{Sp}(5).
\]
On the forty real Clifford generators its spin lift is, up to the fixed orientation convention, the volume \(\Gamma_\ell\) of the corresponding eight-plane. The actual compulsory dark projector has the negative volume sign.

Suppose a transported amplitude were dark at every time. In the transported frame the same vector \(\psi\) would obey
\[
\Gamma_{\ell(t)}\psi=-\psi,
\qquad \ell(t)=\mathcal N_\delta(t).
\tag{S.8}
\]
Products \(\Gamma_{\ell(t)}\Gamma_{\ell(0)}\) then fix \(\psi\). For sufficiently small \(t\) they are the continuous spin lifts near the identity of \(s_{\ell(t)}s_{\ell(0)}\). Their logarithms therefore annihilate \(\psi\).

To identify what these logarithms generate, put \(s_0=s_{\ell(0)}\) and \(\vartheta=\operatorname{Ad}s_0\). The local logarithm
\[
X(t)=\log(s_{\ell(t)}s_0)
\]
satisfies \(\vartheta X(t)=-X(t)\). Take the **closed connected** subgroup of \(\operatorname{Sp}(5)\) generated by the one-parameter groups of these logarithms. It still fixes \(\psi\), and its Lie algebra is invariant under \(\vartheta\). Its odd part is a Lie triple system in the tangent space of \(\mathbb H\mathrm P^4\) at \(\ell(0)\); its associated compact symmetric orbit is totally geodesic. Taking the closure here avoids assuming that an arbitrary analytic subgroup of a compact group is itself closed. Moreover
\[
e^{X(t)/2}s_0e^{-X(t)/2}=s_{\ell(t)},
\]
so the orbit contains the **actual** curve germ. These steps connect the common spinor kernel to the geometric closure; they do not presume that an arbitrary collection of full-rank matrices generates a large group.

At this point a classical classification is an explicitly cited mathematical input. Wolf, *Elliptic spaces in Grassmann manifolds*, Illinois J. Math. 7 (1963), Theorem 1, p.451, classifies the connected totally geodesic submanifolds of quaternionic projective space up to its connected isometry group. Lemma 1, p.449, places the spherical cases inside a quaternionic projective line. The paper also states the Lie-triple criterion on p.448. The [primary paper](https://math.berkeley.edu/~jawolf/publications.pdf/paper_015.pdf) has been checked directly.

By (S.7), a containing orbit cannot lie in a smaller quaternionic linear space. Wolf's spherical cases and all lower-dimensional standard projective subspaces are excluded. The remaining possibilities are
\[
\mathbb R\mathrm P^4,\qquad
\mathbb C\mathrm P^4,\qquad
\mathbb H\mathrm P^4.
\tag{S.9}
\]
After a quaternionic orthonormal change of basis anchored at \(\ell(0)\), their transvection groups contain the real \(\operatorname{SO}(5)\) acting on five multiplicity coordinates. The change of basis lies in the commutant \(\operatorname{Sp}(5)\), so it commutes with the physical \(K\) and preserves the oriented residual chirality.

Consequently a vector satisfying (S.8) must be invariant under this anchored flavor \(\operatorname{Spin}(5)\) and have negative chirality in its first eight-generator flavor. This remains true when the actual curve is not contained in a real five-flavor subspace. In fact the horizontal Gram jet in the shape note rules out that real-only description for the chosen perturbation; the complex or quaternionic alternatives in (S.9) still contain the required real subgroup.

## The physical representation obstruction

It remains to impose physical \(K\)-invariance on the resulting complete Clifford space. No full-Cartan factor is omitted. The forty-generator active spin module and the sixteen actual charge generators give
\[
\mathcal F\simeq\mathcal S_{40}\widehat\otimes\mathcal S_{16,Q}.
\tag{S.10}
\]

The flavor \(\operatorname{Spin}(5)\)-invariants in \(\mathcal S_{40}\) have total dimension \(1344\). An exact eight-term Weyl calculation gives
\[
16\,[4900-3920-560+448-3136+3136-784]=1344.
\tag{S.11}
\]
Their two residual chiralities have dimension \(672\) each. Explicit common Fock highest vectors generate the auxiliary \(\operatorname{Spin}(8)\) weights \((5/2,5/2,5/2,\pm5/2)\), each of dimension \(\binom{12}7-\binom{10}7=672\). They exhaust (S.11), so this is a complete invariant classification rather than a list of examples.

The **negative** residual part, restricted to the actual physical \(K\), is
\[
\mathcal D_{672}\big|_K
=2V_{(5/2,1/2)}\oplus4V_{(5/2,3/2)}
\oplus6V_{(5/2,5/2)}.
\tag{S.12}
\]
Every constituent has first highest weight \(5/2\). The full leading charge module is
\[
\mathcal S_{16,Q}\big|_K=W_5^{\otimes2},
\qquad
W_5=(3\mathbf1\oplus\mathbf5)_{\bar0}
\oplus(2\mathbf4)_{\bar1}.
\tag{S.13}
\]
Its first highest weight is at most two. It therefore contains none of the dual constituents required to contract (S.12) to a physical singlet:
\[
\boxed{
\operatorname{Hom}_K\left(
\mathbf1,\mathcal D_{672}\otimes\mathcal S_{16,Q}
\right)=0.
}
\tag{S.14}
\]
This contradiction proves (S.3). It uses both the actual shape jet and the complete physical representation after retaining the charge module. Neither a bare coefficient rank nor a sum of independent radiation probabilities would establish it.

## A finite-dimensional transport estimate

For a fixed sufficiently small \(T>0\), define on the fixed \(\mathcal F^K\)
\[
\mathcal G_\delta=
\int_{-T}^{T}
U_\delta(t)^*(1-P_{\mathcal D}(q_\delta(t)))
U_\delta(t)\,dt.
\tag{S.15}
\]
This is explicitly a **transport** Gram matrix; it is not the outgoing radiation matrix. Equation (S.3) says \(\mathcal G_\delta>0\) for every sufficiently small nonzero real \(\delta\). The actual coefficient functions and flow are analytic in \(\delta\) on this compact local interval. Hence the finite-dimensional determinant is analytic, is not identically zero, and has a finite even order of vanishing at zero. Boundedness of the other eigenvalues gives constants \(C>0\) and a finite integer \(m\), independent of sufficiently small \(\delta\), such that
\[
\boxed{
\langle a,\mathcal G_\delta a\rangle
\ge C|\delta|^{2m}\|a\|^2,
\qquad a\in\mathcal F^K.
}
\tag{S.16}
\]
No explicit useful value of \(m\) is claimed. This deduction explains that the real leading-transport degeneracy is of finite analytic order once the actual transverse family is included. It does not provide an exponentially accurate passage coefficient through the forbidden region.

## Consequence for the original route

The precise change in the route is now justified. Repeated transport on the exact rotating orbit cannot remove the compulsory kernel; the actual anisotropic shape motion can. There is no nonzero physical leading amplitude parallel along the trajectories (S.1)--(S.2) that stays in the compulsory dark subspace throughout a local interval. A proof attempting to continue that subspace as an invariant physical band across this family fails.

The original spectral conclusion is still open. These real trajectories have energy above the minimum by \(\delta^2\). A low normal-mode candidate concentrated near the exact orbit, its transverse quantum equation, the forbidden-region continuation, and the complete crest kernel have not been replaced by (S.3). The unresolved scalar multiplicity of the third-order crest vertex must still be treated, as must higher vertices, excited SU(2) dimers, degenerate subspaces and coherent sums of all outgoing routes. The actual objective remains \(\ker A_E\cap\ker T_E\) for the same matched core data and, ultimately, a decision about an upper bound on SU(3) positive point spectrum.
