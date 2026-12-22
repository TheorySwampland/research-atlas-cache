# Rotating-well collinear barrier

Date: 2026-11-28. Status: a new representation bound, a complete physical collinear-collar form estimate, and its weighted-IMS consequence for the **same actual eigenfield**. The deductions require review. They give an upper bound on penetration into a specified regular collinear collar. They neither establish a nonzero radiation width nor decide the actual matching kernel.

The high-angular family is the one constructed in [the occupied rotating well](occupied-rotating-well.md):
\[
\lambda_k=(k,k,0,0),\qquad \epsilon_k=j/k,
\qquad L_k=\epsilon_k^{-2/3},\qquad k=jL_k^{3/2},
\tag{B.1}
\]
with fixed \(j>0\); the constructed well uses \(j=\sqrt6/27\) and physical energy \(E=L_k(1+O(\epsilon_k))\). This is not the fixed ordinary-type regime of the earlier collinear contact packets. In particular \(\epsilon_k\), rather than the original core scaling parameter \(h=E^{-3/4}\), is the semiclassical parameter in the slow occupied-well model.

All main-repository references below are read-only at [commit 5394bf6](https://github.com/TheorySwampland/bfss-matrix-model/tree/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states). The exact reduced BO kinetic form comes from [fixed-type shape crossing][shape]. The full physical spin bound and the accepted whole-fiber estimate \(V_F\ge-28|X|\) come from [complete angular exclusion][angular]. The latter Yukawa estimate is used with its existing research-input qualification, not claimed to have been independently proved again here.

## Finite occupation and compensated angular degree

At a regular collinear commuting configuration, let \(\mathcal F_{\le N}\) be the complete residual-neutral fast fiber with total excitation number at most \(N\), tensored with the **whole** Cartan Clifford module. Both circulation orientations and every Bose/Fermi decoration are included. Here \(N\) is fixed before \(k\to\infty\).

Under the Spin(8) stabilizer of the collinear axis, a bosonic creator has first weight at most one; a fermionic excitation has first weight at most one half. The filled fast vacuum is a Spin(8) singlet. Each of the two Cartan Clifford factors \(44\oplus84\oplus128\) has maximal first weight two. Thus every weight of the complete fiber satisfies
\[
\nu_1\le N+4.
\tag{B.2}
\]
Neutrality, physical parity, and Weyl conditions restrict the fiber and cannot increase this support. No individual polarization or Cartan state has been selected.

The exact branching rule is
\[
\operatorname{Res}^{\operatorname{Spin}(9)}_{\operatorname{Spin}(8)}
V_{(k,k,0,0)}
=\bigoplus_{t=0}^{k}V_{(k,t,0,0)}.
\tag{B.3}
\]
Let \(\mathcal H_l\) be the spherical Spin(8) type \((l,0,0,0)\). If it occurs in the compensated fast-parent module, tensor reciprocity gives
\[
\operatorname{Hom}_{\operatorname{Spin}(8)}
\bigl(\mathcal H_l,\mathcal F_{\le N}\otimes V_{(k,t,0,0)}^*\bigr)\ne0
\ \Longrightarrow\ 
V_{(k,t,0,0)}\subset\mathcal F_{\le N}\otimes\mathcal H_l.
\]
The highest weight on the right has first coordinate at most \(N+4+l\). Consequently
\[
\boxed{l\ge l_{k,N}:=(k-N-4)_+.}
\tag{B.4}
\]
This is a bound on the compensated orbital degree, not on the parent Casimir alone. With
\(T_A=S_A^{\rm fast}\otimes I-I\otimes(J_A^{\lambda_k})^t\), it gives the operator inequality on the complete Spin(7)-fixed body coefficient space
\[
\boxed{C_8(T)\ge l_{k,N}(l_{k,N}+6)I.}
\tag{B.5}
\]
Every multiplicity and every coherent superposition is retained. Neither the intermediate branch \(t\) nor the spherical degree is asserted to reduce the full shape dynamics.

## Singular kinetic form with its cross term

Use the exact Jacobi body coordinates of [the shape calculation][shape],
\[
q=Re_1,\qquad y=Ce_1+Be_2,\qquad
\chi_J=1+C^2/R^2,\qquad \rho=B/\sqrt{\chi_J}.
\]
The pair \((R,C)\) ranges over a fixed compact regular collinear set: \(R>0\) and every root length has a positive lower bound. The exact angular part of the reduced BO kinetic form includes
\[
\frac{\epsilon^2}{2}\sum_{a=3}^{9}
\left\{R^{-2}\left\|\mathscr L_{1a}F-\frac CB\mathscr L_{2a}F\right\|^2
+B^{-2}\|\mathscr L_{2a}F\|^2\right\}.
\tag{B.6}
\]
The horizontal kinetic form and the remaining \(I^{-1}\|\mathscr L_{12}F\|^2\) are nonnegative. They are not replaced by independent scalar radial propagators.

Choose a smooth equivariant finite-fiber trivialization across the collinear locus. The parent representation is in a fixed, shape-independent model. Smoothness of the fast connection and collapse of the corresponding orbit vector give, in operator norm,
\[
\mathscr L_{2a}=T_{2a}+O_N(B),\qquad
\|\mathscr L_{1a}\|\le C_N(k+1).
\tag{B.7}
\]
The errors in the first formula act only in the fixed fast fiber; they do not contain an unaccounted derivative of a high-weight parent basis. The Spin(7) stabilizer generators annihilate body coefficients, so \(\sum_a T_{2a}^2=C_8(T)\) there.

For any fixed \(0<\eta<1\), expand the first square in (B.6), bound its cross term by Cauchy--Schwarz, and then use (B.7). Uniformly on a sufficiently small collinear collar,
\[
\mathfrak t_{\lambda_k,\epsilon}[F]
\ge\frac{\epsilon^2}{2}
\int\left[
\frac{(1-\eta)l_{k,N}(l_{k,N}+6)}{\rho^2}
-C_{\eta,N}(k+1)^2\right]|F|^2\,d\mu.
\tag{B.8}
\]
For clarity, the angular identity before the estimate is
\[
\frac{\chi_J}{B^2}\|\mathscr L_2F\|^2
-\frac{2C}{R^2B}\operatorname{Re}\langle\mathscr L_1F,\mathscr L_2F\rangle
+\frac1{R^2}\|\mathscr L_1F\|^2.
\]
Its middle term costs at most a small fraction of the first and a bounded multiple of \((k+1)^2\|F\|^2\). The \(O_N(B)\) error in (B.7) costs only a bounded multiple of \(\|F\|^2\) after division by \(B^2\). This proves (B.8) without dropping the fast-parent coupling or the singular angular cross term.

Since \(\epsilon k=j\), for every \(0<\theta<1\) and all sufficiently large \(k\),
\[
\boxed{\mathfrak t_{\lambda_k,\epsilon}[F]
\ge\int\left(\frac{\theta j^2}{2\rho^2}-C_{\theta,N,j}\right)|F|^2\,d\mu.}
\tag{B.9}
\]
The finite-band fast energy is nonnegative. Thus the fixed finite-band reduced model has a genuine inverse-square barrier at its regular collinear boundary. Its normal metric satisfies \(|d\rho|^2=1+O(\rho^2)\). At any bounded energy, the associated forbidden-region length to \(\rho=0\) diverges at least like
\[
cj\int_0^{\rho_0}\frac{d\rho}{\rho}=+\infty.
\tag{B.10}
\]
This statement is about the fixed-finite-occupation reduced model. Letting \(N\) grow with \(k\) invalidates (B.4) as a positive lower bound. In particular (B.10) is **not** an infinite-barrier theorem for the full microscopic Hamiltonian. The next estimate handles that distinction directly in the full physical variables.

## Full physical collar and all fast excitations

Work before gauge reduction, with the exact normalization in the problem statement:
\[
H_3=-\Delta_X/2+U(X)+V_F(X),\qquad
U(X)=\frac12\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2.
\tag{B.11}
\]
No finite oscillator projection is used in this section.

Fix a spatial axis and write
\[
Z=X_1,\qquad Y=(X_2,\ldots,X_9),\qquad s=\|Y\|.
\]
On the simple-spectrum set of \(Z\), let \(P_Z\) be the Hilbert--Schmidt orthogonal projection onto \(\ker\operatorname{ad}Z\). Define
\[
Y_{\rm d}=P_ZY,\qquad Y_{\rm o}=(1-P_Z)Y,\qquad
t=\|Y_{\rm o}\|,
\qquad s^2=\|Y_{\rm d}\|^2+t^2.
\tag{B.12}
\]
These definitions are gauge covariant; their norms are gauge invariant. They are also invariant under the Spin(8) subgroup fixing the spatial axis. In a color frame diagonalizing \(Z\), they are literally the diagonal and off-diagonal transverse matrix coordinates. The estimates do not use that frame to change the kinetic energy.

For fixed \(a,b,\delta>0\), consider vectors supported where
\[
\min_{r\ne s}|z_r-z_s|\ge aL,\qquad
\|Z\|\le bL,\qquad \|Y_{\rm d}\|\le\delta L.
\tag{B.13}
\]
No upper bound on \(t\) is required for the following form inequality. Compact support can be imposed to justify the initial calculation and removed in its form closure.

### The full Clifford compensation

The complete fermion module has spatial spin-generator norm at most \(16\) in any coordinate rotation plane, as proved in [complete angular exclusion][angular]. Equivalently, every Spin(8) weight of that entire module has first coordinate at most \(16\). This retains all \(2^{64}\) Clifford states.

Every total Spin(8) constituent of the ordinary parent type \(\lambda_k\) has first highest-weight coordinate \(k\), by (B.3). If an orbital Spin(8) type \(V_\nu\) couples with any fermion type to one of these total constituents, weight support requires
\[
\nu_1\ge(k-16)_+.
\]
Hence the **orbital** Spin(8) Casimir satisfies
\[
C_{8,\rm orb}\ge c_k I,
\qquad c_k=(k-16)_+\bigl((k-16)_++6\bigr).
\tag{B.14}
\]
The estimate holds on the complete sum of total Spin(8) types in (B.3), not just on one magnetic vector. Multiplication by any scalar gauge- and Spin(8)-invariant function preserves this sum. Such multiplication need not preserve the full Spin(9) isotype; the preserved Spin(8) support is exactly what the argument needs.

The full-space estimate has a useful wider scope: for an arbitrary ordinary parent label \(\lambda\), interlacing gives \(\mu_1\ge\lambda_2\) in every Spin(8) branch. Therefore (B.14), and the physical form argument below, remain valid with \(k\) replaced by \(\lambda_2\). No bound on the first row or deletion of the lower rows is needed. The rectangular family in (B.1) fixes the scale relevant to the already constructed well.

For the transverse orbital generators
\[
L_{IJ}=-i\sum_{a=1}^{8}(x_I^a\partial_{x_J^a}-x_J^a\partial_{x_I^a}),
\qquad 2\le I<J\le9,
\]
the pointwise exterior-product inequality gives
\[
\sum_{2\le I<J\le9}|L_{IJ}u|^2
\le s^2\sum_{I=2}^{9}|\nabla_{X_I}u|^2.
\]
Since \(s\) commutes with the angular action, (B.14) implies the weighted quadratic-form inequality
\[
\boxed{\frac12\|\nabla_Yu\|^2
\ge\frac{c_k}{2}\|s^{-1}u\|^2.}
\tag{B.15}
\]
The inequality is first obtained away from \(s=0\), then by monotone radial cutoffs and form closure. It applies to the full Clifford-valued field in the stated total Spin(8) support. It does not estimate angular momentum by replacing the fermion operator with an expectation value.

### Quartic cost of angular compensation

The \(Z,Y\) commutators already give
\[
U\ge\frac12\sum_{I=2}^{9}\|[Z,X_I]\|_{\rm HS}^2
\ge\frac{a^2L^2}{2}t^2.
\tag{B.16}
\]
All other commutator squares are nonnegative. The accepted full-fiber Yukawa estimate gives
\[
V_F\ge-28|X|
\ge-28(b+\delta)L-28t
\ge-28(b+\delta)L-\frac{a^2L^2}{4}t^2-\frac{784}{a^2L^2}.
\tag{B.17}
\]
Combining (B.12)--(B.17), including the nonnegative \(Z\) kinetic energy, proves
\[
\boxed{
q_{H_3}[u]\ge
\int\left\{
\frac{c_k}{2(\delta^2L^2+t^2)}
+\frac{a^2L^2}{4}t^2
-28(b+\delta)L-\frac{784}{a^2L^2}
\right\}|u|^2\,dX.
}
\tag{B.18}
\]
This is an actual microscopic physical form estimate. The Gauss space, all fast excitations, complete degeneracy, and all cross-component coherence remain present. No child spectrum or outgoing resolvent is used.

For completeness, the scalar minimization in (B.18) is exact. Set
\[
A=c_k/2,\qquad B_0=a^2L^2/4,\qquad D=\delta^2L^2.
\]
Then
\[
\inf_{x\ge0}\left\{\frac A{D+x}+B_0x\right\}
=\begin{cases}
A/D,&D\ge\sqrt{A/B_0},\\
2\sqrt{AB_0}-B_0D,&D<\sqrt{A/B_0}.
\end{cases}
\tag{B.19}
\]
At \(\delta=0\), the second branch gives \(aL\sqrt{c_k/2}\), which is finite for fixed \(k,L\). This explicitly displays why high fast excitation can replace the finite-band infinite barrier by a large finite cost. The exact collinear set itself has zero ambient measure; the \(\delta=0\) formula records the limiting scalar energy budget, not an independent domain of physical states.

For fixed \(\delta>0\) and (B.1), the first branch applies for all large \(k\), since
\[
\delta^2L^2\gg \sqrt{A/B_0}\asymp L^{1/2}.
\]
Therefore
\[
\boxed{q_{H_3}[u]\ge
\left[\frac{j^2}{2\delta^2}-28(b+\delta)+o(1)\right]
L\|u\|^2.}
\tag{B.20}
\]
The \(o(1)\) is uniform on the complete allowed form space. Given any fixed energy ceiling \(e_*>0\), choose \(\delta>0\) sufficiently small and then \(k\) sufficiently large. There is a fixed \(\gamma>0\) such that
\[
\boxed{q_{H_3-E}[u]\ge\gamma L\|u\|^2,
\qquad E\le e_*L,}
\tag{B.21}
\]
on the collar (B.13). This proves energetic exclusion of the **regular collinear collar** for the high-angular family without a fast-number cutoff. It does not exclude all regions near a binary collision: the hypothesis that every longitudinal eigenvalue gap is at least \(aL\) is essential.

## Weighted IMS on the same actual eigenfield

Let \(\Psi\) be an actual physical \(\lambda_k\) eigenvector, or an actual homogeneous field of that type on the full region used below, with \(H_3\Psi=E\Psi\) and \(E\le e_*L\). Choose a bounded gauge- and Spin(8)-invariant scaled region \(\Omega_L=L\Omega_1\) inside (B.13). For example one may additionally impose \(t<b_{\rm o}L\), and choose strict versions of the inequalities in (B.13). This boundedness is used only for local form and trace regularity; it is not a fast-state projection.

For the local-field alternative, the field must inherit the total Spin(8) support in (B.3), for instance by restriction of the same ordinary-type core reconstruction. An arbitrary local solution or freely prescribed Cauchy germ is not assigned that angular support. The exact homogeneous equation is required on a neighborhood of the closure of the region where the compact tests below act.

Write \(d_L(X)=\operatorname{dist}(X,\Omega_L^c)\). Euclidean distance is invariant under these compact isometry groups, and \(|\nabla d_L|\le1\). Suppose a smaller region has \(d_L\ge d_0L\), with fixed \(d_0>0\). Choose \(0<r<d_0/4\), an invariant Lipschitz cutoff \(\chi_L\) which is zero for \(d_L\le rL/2\), one for \(d_L\ge rL\), and obeys \(|d\chi_L|\le C/(rL)\). Put
\[
\Phi_L=\alpha\sqrt L\,(d_L-2rL)_+,
\qquad 0<\alpha<\sqrt{2\gamma}.
\tag{B.22}
\]
The gradient of \(\chi_L\) lies where \(\Phi_L=0\). Both multipliers preserve the total Spin(8) support required for (B.21), as well as Gauss invariance. Local elliptic regularity puts \(e^{\Phi_L}\chi_L\Psi\) in the compactly supported physical form domain at each fixed \(L\). No global unweighted kinetic moment of \(\Psi\) is assumed.

The scalar-multiplier identity for the actual matrix Schrödinger operator gives
\[
q_{H_3-E}[e^{\Phi_L}\chi_L\Psi]
=\frac12\int e^{2\Phi_L}
\left(\chi_L^2|d\Phi_L|^2+|d\chi_L|^2\right)|\Psi|^2\,dX.
\tag{B.23}
\]
The cross term is zero by the disjoint gradient supports. Applying (B.21) and \(|d\Phi_L|^2\le\alpha^2L\) yields
\[
\left(\gamma-\frac{\alpha^2}{2}\right)L
\|e^{\Phi_L}\chi_L\Psi\|^2
\le\frac{C}{r^2L^2}
\|\mathbf1_{\{rL/2<d_L<rL\}}\Psi\|^2.
\tag{B.24}
\]
Consequently,
\[
\boxed{
\|\mathbf1_{\{d_L\ge d_0L\}}\Psi\|
\le C L^{-3/2}
e^{-\alpha(d_0-2r)L^{3/2}}
\|\mathbf1_{\{rL/2<d_L<rL\}}\Psi\|.
}
\tag{B.25}
\]
Since \(L^{3/2}=k/j\), the exponent is \(-ck\), with a fixed positive \(c\). For a normalized global eigenvector the last norm is at most one. The argument retains the actual shell term; it has not been set to zero.

On further nested compact subregions, ordinary interior elliptic estimates for the polynomial BFSS coefficients cost only fixed powers of \(L\) at each fixed derivative order. Thus (B.25), with a slightly smaller positive exponent constant, also controls every fixed local Sobolev norm and the complete value/conormal trace on a fixed scaled smooth contact cap inside the inner region. This transfers the estimate to the same candidate's actual contact data. It does not replace those data by a prepared contact column.

The trace statement concerns both rows and every Clifford component on that bounded physical cap. It is not a norm estimate on an unbounded entire binary channel cut or on its full outgoing amplitude map.

## Uniform rotation of the actual collar

The estimate is not confined to one selected collinearity axis. Let
\[
\Omega_L[d]=\{X\in\Omega_L:d_L(X)\ge dL\},\qquad
\mathcal C_L=\bigcup_{g\in\operatorname{Spin}(9)}g\Omega_L[d_0].
\]
The reference region is invariant under Spin(8) fixing the first axis, so its distinct spatial rotations are parametrized by the axis sphere. Its norm is at most \(ML\) for a constant \(M\) independent of \(k\). Take a finite sphere net whose mesh is less than a fixed constant times \(d_0/M\), with representatives \(g_1,\ldots,g_J\). The number \(J\) depends only on the chosen scaled geometry.

For any axis, a spatial rotation within this mesh moves every point of its rotated \(\Omega_L\) by less than \(d_0L/2\). Its residual rotation fixing the reference axis preserves \(\Omega_L\). Since distance to the complement is one-Lipschitz, this proves
\[
\mathcal C_L\subset\bigcup_{i=1}^{J}g_i\Omega_L[d_0/2].
\]
Apply (B.25), with fixed appropriately smaller cutoff margins, to \(U(g_i)^{-1}\Psi\). Every such vector is an eigenfield of the same ordinary type and has the same norm. Summing the finitely many mass estimates gives
\[
\boxed{\|\mathbf1_{\mathcal C_L}\Psi\|
\le C L^{-3/2}e^{-ck}\|\Psi\|,\qquad c>0.}
\tag{B.26}
\]
The boundary-shell version before bounding by \(\|\Psi\|\) is the corresponding finite sum of the actual rotated shell norms. Complete Cauchy estimates on rotated copies of a fixed interior cap are uniform by the same unitary rotation argument. Thus all regular collinear directions with these fixed scaled separation and collar margins are covered. Configurations approaching a longitudinal root collision are still outside this estimate.

For an arbitrary parent label, the same statement uses \(\lambda_2=jL^{3/2}\) and \(e^{-c\lambda_2}\), by the remark after (B.14). It gives no high-energy restriction at fixed \(\lambda=(9,9,9,0)\), where the second row does not grow on this scale.

## Consequence for the next framework

The original low-band contact calculations use fixed angular labels while the occupied-well obstruction has \(k\asymp E^{3/2}\). Equations (B.4)--(B.10) show why their regular collinear principal crossing cannot be transplanted unchanged to any fixed finite occupation reconstruction of this high-angular family. Equations (B.18)--(B.25) improve that observation to an actual full-operator restriction: the same putative eigenfield has exponentially small complete data in the specified regular collinear collar, even after all fast excitations are retained.

A polynomial lower observation estimate on these same normalized actual eigenfields, if independently proved, would combine with (B.26) to exclude such eigenfields. It has not been disproved by an example of an eigenfield here, because existence of the proposed eigenfamily is unknown. What is unavailable is an automatic replacement of this same-field estimate by the polynomial-sized signal of a freely prepared contact family.

This removes neither the lower fast bands nor the excited SU(2) dimer channels. At the equilateral well, other bands can be characteristic at the same total energy with different slow momenta. Transitions can use phase-space tunnelling, other real resonant geometries, or regions outside the regular collar. The bound above is an **upper** bound on one route; it supplies no positive lower bound for any outgoing amplitude and no proof that a beyond-all-orders amplitude is nonzero.

Accordingly, a predissociation lower-bound theorem requiring a real accessible collinear crossing in this same reduced angular regime cannot be invoked on the basis of the fixed-label contact packet. A usable replacement must address the actual transition geometry and full coherent core-to-channel map in the high-angular family. The common matching kernel, the existence of a positive eigenstate, and a uniform upper bound on SU(3) positive point spectrum remain undecided.

[shape]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/fixed-type-shape-crossing.md
[angular]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-complete-angular-exclusion.md
