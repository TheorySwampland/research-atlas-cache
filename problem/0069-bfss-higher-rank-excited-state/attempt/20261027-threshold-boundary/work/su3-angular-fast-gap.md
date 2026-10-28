# Angular redistribution and an energy-shifted fast gap

Date: 2026-10-28. Continuation after the intrinsic block localization. The [scalar-normal kinetic split](su3-scalar-normal-kinetic-split.md) is the full-operator input. This note retains every fast oscillator grade and every allowed child color representation.

**Boundary:** the baseline obtained explicitly below is a lower comparison energy, not the exact energy of an arbitrary excited child or the sharp sector breakup threshold. The distinction matters at the end. No new bound state, global spectral exclusion or signed fast-ground interaction is established.

## Result

Fix an ordinary physical Spin(9) label \(\rho=(\rho_1,\rho_2,\rho_3,\rho_4)\). Use the scalar-normal chart and the scalar fast-ground orthogonality condition of the companion. Put

\[
\kappa=\frac{3^{4/3}}4,\qquad
 t=(\rho_3-16\sqrt2)_+,
 \quad E_\rho=\kappa t^{4/3},\qquad v_\rho=(3t)^{1/3}.
\tag{1}
\]

For every such exact ordinary-type physical vector, the original form obeys

\[
\boxed{
q_3[\Psi]\ge E_\rho\|\Psi\|^2+
\int\left(\frac34\sqrt{\frac32}R-v_\rho\right)
\langle\phi,\mathcal N_f(C)\phi\rangle\,dC
-2^{15}\int R^{-2}|\phi|^2.
}
\tag{2}
\]

The notation for fiber inner products is as in the companion. Consequently, if R>=R_0 on the support and

\[
g_0=\tfrac34\sqrt{3/2}R_0-v_\rho>0,
\]

then

\[
\boxed{
q_3[\Psi]\ge
\left(E_\rho+2g_0-\frac{2^{15}}{R_0^2}\right)\|\Psi\|^2.
}
\tag{3}
\]

An entirely explicit sufficient choice is

\[
\boxed{
R_0\ge\max\left\{2^{20},\frac8{3\sqrt{3/2}}(3t)^{1/3}\right\}.
}
\tag{4}
\]

It gives the simpler bound

\[
\boxed{q_3[\Psi]\ge
\left(E_\rho+\tfrac12\sqrt{3/2}R_0\right)\|\Psi\|^2.}
\tag{5}
\]

Thus the power of angular weight needed for this **explicit-baseline** gap is one-third, not four-thirds. The fixed chart entrance radius remains in (4). This is not yet a natural-scale gap above the *sharp* threshold or above every child eigenvalue of order \(\rho_3^{4/3}\).

## 1. Ambient child coercivity, including color-charged sectors

Let \(q_2^{amb}\) be the closure of the average of all sixteen child squared charges on \(C_c^\infty(\mathbb R^{27};F_{48})\), without a gauge-singlet restriction. The ambient calculation in the pinned SU(2) source gives

\[
q_2^{amb}[u]=\tfrac12\|\nabla_Bu\|^2+
\int U(B)|u|^2+\int\langle u,V_{F,2}(B)u\rangle\ge0.
\tag{6}
\]

This conclusion does not assert \(Q_{2,\alpha}^2=h_2^{amb}\) on a charged child: the individual-charge identity has gauge terms. It uses the full average, in which those terms cancel.

The color-averaged estimate of [batch 015](su2-color-averaged-threshold.md) extends unchanged to this ambient operator. Every step uses the spatial rotation type, the scalar quartic potential and the entire finite Clifford module; none uses child gauge invariance. Constant color rotations are unitary on the ambient space and commute with spatial rotations, so color-sphere averaging is still valid. Its compact-group core proof also applies without imposing gauge invariance.

For a child ordinary type \(\mu\), set \(L_\mu=8+\max(0,\lceil\mu_2-6\rceil)\). For any \(0<z<\sqrt3/2\),

\[
q_2^{amb}[u]\ge
\left(\tfrac12-\tfrac23z^2\right)\|\nabla_Bu\|^2+
(L_\mu z-8\sqrt3)\int |B||u|^2.
\tag{7}
\]

The slice-fermion weight bound is 6 and its complete rotation Casimir is at most 78. These follow from \(F_{48}=F_{16}^{\widehat\otimes3}\) and \(F_{16}=44\oplus84\oplus128\). The decomposition is recorded in the primary paper [Hoppe--Lundholm--Trzetrzelewski, arXiv:0809.5270v2, Introduction](https://arxiv.org/html/0809.5270v2#S1). Only this finite representation fact is used, not a ground-state claim.

Choose \(z=\sqrt{3/8}\), and put \(a_0=16\sqrt2-2\). When \(\mu_2>a_0\), \(L_\mu\ge\mu_2+2\) gives

\[
q_2^{amb}[u]\ge\tfrac14\|\nabla_Bu\|^2+
\sqrt{3/8}(\mu_2-a_0)\int|B||u|^2.
\]

The independent angular bound is

\[
\|\nabla_Bu\|^2\ge
(\sqrt{C_2(\mu)}-\sqrt{78})_+^2\int|B|^{-2}|u|^2
\ge2(\mu_2-a_0)^2\int|B|^{-2}|u|^2.
\]

Here \(C_2(\mu)\ge2\mu_2^2\) and \(a_0>\sqrt{39}\). No radial Hardy term is required for this simpler envelope. Minimizing the resulting inverse-square plus linear scalar function of |B| proves

\[
\boxed{h_2^{amb}|_\mu\ge\kappa(\mu_2-a_0)_+^{4/3}.}
\tag{8}
\]

Below a_0, (8) is precisely the nonnegativity (6). This smooth envelope deliberately sacrifices the stronger finite-weight bound of batch 015 to obtain an explicit uniform slope. No old bound is replaced or weakened in its own scope.

A fast excitation can transform in a nontrivial residual SU(2) color representation. The child must then carry the compensating representation to make the *combined* state gauge invariant. Formula (8) covers all such possibilities. Using only the singlet child spectrum in this step would omit allowed states and is not valid.

## 2. The cost of carrying angular momentum in fast excitations

At a center direction n, let \(K=\operatorname{Spin}(8)\) be its stabilizer. Each fast bosonic creation operator is a K vector, with orthogonal weights bounded by one in absolute value. Each fast fermionic particle or hole creation operator is a chiral K spinor, with coordinates of absolute value one-half. The scalar-center fast ground line is a K singlet, as shown in the pinned `lem:fast-line`.

Therefore every weight in total fast grade \(j\) has coordinates bounded in absolute value by j. Restriction to neutral or residual gauge-equivariant states only removes representations. The center Clifford factor contributes at most two to each coordinate. No uniform-in-grade truncation is used.

Suppose a parent ordinary type rho has a component with child ordinary type mu and fast grade j. Restrict the finite rotation orbit of a smooth field to C=Rn. There must be a common K type nu in the parent restriction and in the child restriction tensored with the center and fast fibers. Orthogonal interlacing gives

\[
\nu_2\ge\rho_3,\qquad \xi_2\le\mu_2
\]

for a participating child K type xi. Tensoring xi with a module all of whose weight coordinates are bounded by j+2 gives

\[
\nu_2\le\xi_2+j+2.
\]

One direct justification is the Weyl numerator: a constituent obeys \(\nu+\rho_{D_4}=w(\xi+\rho_{D_4}+\beta)\) for a contributing spectator weight beta. Sorting absolute coordinates changes the second largest by no more than \(\|\beta\|_\infty\); the equal second-coordinate Weyl shifts cancel. Possible numerator cancellations can remove a constituent but cannot create one outside this bound. This also covers half-integral labels.

Consequently the exact necessary condition is

\[
\boxed{\mu_2\ge\rho_3-2-j.}
\tag{9}
\]

This is a fiber restriction statement for an entire parent ordinary isotypic space, not an assertion that a scalar center cutoff preserves superspin. Child color need not be trivial. Parent, child-type and fast-grade projections commute in the flat bundle representation, so (9) can be used simultaneously in the quadratic form.

Combining (8) and (9), on fast grade j one has

\[
h_2^{amb}\ge\kappa(t-j)_+^{4/3},\qquad t=(\rho_3-16\sqrt2)_+.
\tag{10}
\]

The convex function \(f(x)=\kappa x_+^{4/3}\) has derivative \(f'(t)=(3t)^{1/3}\). Its supporting line gives, for **every** j>=0,

\[
f(t-j)\ge f(t)-v_\rho j.
\]

Thus, with all grades summed,

\[
\boxed{\langle h_2^{amb}\rangle\ge
E_\rho\|\phi\|^2-v_\rho\langle\mathcal N_f\rangle.}
\tag{11}
\]

Each unit of fast occupation can lower this child comparison by at most an explicit O(rho_3^(1/3)) amount, whereas it costs O(R) in the transverse oscillator. This is the angular redistribution mechanism behind (2), not a putative positive inverse inferred from the absolute fast gap alone.

## 3. Full physical consequence and domain

Insert (11) in the companion's complete physical estimate (5). This proves (2). On the neutral fast-ground complement, j is a positive even integer, hence at least two. R>=R_0 gives (3). Under (4), \(g_0\ge3sR_0/8\); also \(2^{15}/R_0^2\le sR_0/4\) already holds at the geometric entrance radius. This proves (5).

All assertions are first proved on smooth physical fields supported in the scalar-normal tube and satisfying its zero-vacuum-moment condition. The child/fast form inequalities extend on zero-extended fields; a fast spectral decomposition need not preserve the support to justify (11). No integration by parts is performed on a field after throwing away its out-of-tube spectral tail.

The closed constrained Dirichlet form has the same lower bound. This is not a reducing sector of the whole H_3. An inverse for that constrained local operator may be inferred below its displayed lower bound, but gluing it to the global physical complement still requires the projection and boundary-current estimates.

## 4. What can and cannot be subtracted

The stronger companion inequality is relative to the **operator** \(h_2^{amb}\), not only to E_rho. For any scalar e,

\[
q_3[\Psi]-e\|\Psi\|^2\ge
\langle\phi,(h_2^{amb}-e)\phi\rangle+
\tfrac34\langle\omega\mathcal N_f\rangle-2^{15}\langle R^{-2}\rangle.
\tag{12}
\]

For a family with an independently proved child energy lower budget \(\langle h_2^{amb}\rangle\ge(e-\Delta)\|\phi\|^2\), the right side gives a gap at least \(3sR_0/2-\Delta-2^{15}/R_0^2\). The loss is the actual downward child-energy budget Delta, not e. No such budget is silently assumed for arbitrary physical states.

For an unrestricted fast-excited vector, the evaluated scalar conclusion is only

\[
q_3-e\ge
\left[2g_0-(e-E_\rho)-2^{15}/R_0^2\right]\|\Psi\|^2.
\tag{13}
\]

If e-E_rho is of order rho_3^(4/3), (13) by itself still needs a much larger R. In particular (4) cannot be advertised as a natural-scale Feshbach gap at the sharp breakup threshold. The earlier sharp classical/quantum threshold results do not supply a uniform finite-grade bound for the *charged* child transitions needed to remove that difference.

## Research consequence

The absolute-energy tube estimate has been advanced to an actual local **energy-preserving child/fast form comparison**, with no multiplicative loss of child kinetic energy, an exact density, a spectral fast-complement condition and all charged child representations included. This closes one specific source of an erroneous O(e) subtraction.

The surviving task is dynamic rather than another generic detector: control the downward child spectral transitions for the selected physical energy window, or prove a sharp charged-child threshold envelope with a uniform grade slope, then combine it with the ground-channel source and the true chart boundary currents. The signed effective interaction on the ground channel remains undetermined. Regions outside the scalar-normal tube are not covered here, and no original all-rank point-spectrum conclusion follows.

No numerical example, spectrum sampling, independent audit, machine verification or subagent execution is part of this continuation. The external primary representation source was checked; all new inequalities and chart formulas are derived in these two notes.
