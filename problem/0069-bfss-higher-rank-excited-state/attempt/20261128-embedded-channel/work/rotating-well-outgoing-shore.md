# Rotating-well outgoing shore

Date: 2026-11-28. This note upgrades the allowed configuration shore in
[the regular escape crest](rotating-well-escape-crest.md) to an actual escaping
Hamilton trajectory of the complete scalar principal \(P_{004}\) branch.
It also gives an exact spectral test for whether an actual child packet has
nonzero open spectral weight. The latter test retains the full SU(2) spectrum;
it does not assume that the packet is an excited dimer eigenstate.

The result remains a principal-dynamics and conditional-endpoint result.
No actual matched well field has been shown to reach this shore, and no
nonzero third-order matrix coefficient or exact radiation amplitude is
proved here.

## Principal Hamiltonian

Use the orthonormal Jacobi vectors \(x,y\) and the canonical shape convention
\(df=\operatorname{tr}(\Xi\,dG)\), \(G=Q^TQ\), from
[the occupied well](occupied-rotating-well.md), (W.10), (W.26). On the complete
single-root occupation-four branch, with
\(c=\sqrt{2G_{11}}\), the principal reduced Hamiltonian is
\[
p_4(G,\Xi)=2\operatorname{tr}(G\Xi^2)
+4\sqrt{2G_{11}}+\frac{j^2}{2}\operatorname{tr}G^{-1},
\qquad j^2=\frac2{243}.
\tag{S.1}
\]
This is scalar on the entire physical finite multiplicity fiber at principal
order. Fast polarization, Cartan, and Berry matrices enter lower orders;
they are not declared absent.

The reflection \(x\mapsto-x\) sends
\((G_{12},\Xi_{12})\mapsto(-G_{12},-\Xi_{12})\) and leaves (S.1) invariant.
Consequently its fixed symplectic submanifold
\[
G_{12}=\Xi_{12}=0
\tag{S.2}
\]
is invariant under the Hamilton flow. Parametrize it by
\[
G=\operatorname{diag}(c^2/2,R^2),\qquad
\Xi_{11}=p_c/c,\qquad \Xi_{22}=p_R/(2R).
\tag{S.3}
\]
Indeed \(\operatorname{tr}(\Xi\,dG)=p_c\,dc+p_R\,dR\).
Thus (S.1), including its kinetic metric, separates exactly on (S.2):
\[
\boxed{
p_4=
\underbrace{p_c^2+4c+\frac{j^2}{c^2}}_{h_{\mathrm{int}}}
+
\underbrace{\frac{p_R^2}{2}+\frac{j^2}{2R^2}}_{h_{\mathrm{rel}}}.
}
\tag{S.4}
\]
Here \(R=|y|\) is the spectator Jacobi radius. The isosceles side ratio is
\[
\eta^2=\frac14+\frac{3R^2}{2c^2}.
\tag{S.5}
\]
This proves the separation by the actual reduced symplectic form, rather than
by reading a potential along a prescribed configuration curve.

## An explicit open ray

Take the minimizing crest scale from (C.8),
\[
c_*^3=\frac{11j^2}{16}=\frac{11}{1944}.
\tag{S.6}
\]
Choose initial data on the \(P_4\) sheet with
\[
c=c_*,\qquad p_c=0,\qquad \eta=4,\qquad
R^2=\frac{21}{2}c_*^2.
\tag{S.7}
\]
The zero-momentum potential there is
\[
U_4=\frac{116}{21}c_*,
\qquad
U_4^3
=\frac{17\,169\,856}{18\,003\,384}<1.
\tag{S.8}
\]
Hence one can, and does, choose \(p_R>0\) so that \(p_4=1\).
The two separated constants of motion are
\[
\boxed{
e_*:=h_{\mathrm{int}}
=4c_*+\frac{j^2}{c_*^2}
=\frac{60}{11}c_*,
\qquad e_*^3=\frac{1000}{1089}<1,
\qquad \delta_*:=h_{\mathrm{rel}}=1-e_*>0.
}
\tag{S.9}
\]
Hamilton's equations now give
\[
\dot R=p_R>0,\qquad
\dot p_R=\frac{j^2}{R^3}>0,\qquad
\lim_{t\to+\infty}p_R(t)=\sqrt{2\delta_*},
\qquad R(t)\longrightarrow+\infty.
\tag{S.10}
\]
For the internal motion, \(4c+j^2/c^2\) diverges at both endpoints of
\((0,\infty)\). At energy \(e_*\) its two positive turning radii are
\[
\boxed{
c_-=\frac{2+4\sqrt3}{11}\,c_*,
\qquad c_+=c_*.
}
\tag{S.11}
\]
To check the exact lower root, put \(z=c/c_*\). The turning equation is
\[
11z^3-15z^2+4=(z-1)(11z^2-4z-4)=0.
\]
The internal orbit therefore stays in
\(c_-\le c(t)\le c_*\), whereas \(R\) increases. In particular
\(\eta(t)\ge4\) for all \(t\ge0\).

The **entire neutral fast complement** remains separated from \(P_{004}\)
along this ray. Pure-\(c\) neutral occupations have energies \(2mc\), so the
nearest different values are \(2c\) and \(6c\). Any occupation of either long
root costs at least \(2a\) or \(2b\ge8c\) in a neutral pair sector; a
circulation sector costs at least \(a+b+c\ge9c\). Thus
\[
\operatorname{dist}\!\left(
4c,\sigma(H_f|_{1-P_4})\right)\ge2c\ge2c_->0.
\tag{S.12}
\]
All decorations and Cartan multiplicity are included in \(P_4\).
No further fast crossing is forced between this shore and infinity.
This gap is a gap of fast symbols at the same slow point; it is not a gap
of the full Hamiltonian.
As \(R\to\infty\), the short-to-long root ratio tends to zero, so this
absolute fast gap does not make the regular three-center chart or its
Born--Oppenheimer remainder uniform to infinity. Actual propagation must
transfer the same field to the existing hierarchical \(2+1\) chart,
retaining the complete child spectral decomposition.

## Stability of the classical escape

The escaping ray is not an isolated artifact of the isosceles restriction.
Before fixing the angular momentum, the same principal \(P_4\) Hamiltonian
in the orthonormal Jacobi variables is
\[
\widetilde p_4
=\frac12|p_x|^2+4\sqrt2\,|x|+\frac12|p_y|^2.
\tag{S.13}
\]
It has no \(y\)-dependent potential. Hence
\[
p_y(t)=p_y(0),\qquad y(t)=y(0)+t\,p_y(0),
\tag{S.14}
\]
and the internal energy and the two angular bivectors
\(x\wedge p_x,\ y\wedge p_y\) are separately conserved.
The ray (S.7) lifts to this flow with \(x,p_x\) in one two-plane and
\(y,p_y\) in an orthogonal two-plane, each angular bivector having size \(j\).
Their sum is precisely the prescribed rank-four angular momentum.

Nearby initial data on the same angular reduction with
\(y\cdot p_y>0\) and nonzero \(p_y\) also escape in the spectator coordinate.
Internal energy bounds \(c\) from above; the nonzero internal angular
momentum bounds it away from zero. At (S.7) the long-root lengths have a
strict margin over \(2c\), and this persists on a sufficiently small open
neighborhood of those data for all forward time: \(|y|\) increases,
while the internal radius stays in a slightly enlarged fixed compact
interval. For example
\[
\min(a,b)\ge\sqrt{\frac32}|y|-\frac c2
\tag{S.15}
\]
gives this directly. Thus an open phase-space neighborhood has the same
regular escaping behavior and stays in an isolated \(P_4\) fast cluster.
This statement concerns the principal flow only. It does not select the
wavefront of an exact well state.

## Exact child spectral margin

Let \(A=H_2/L\) be the self-adjoint normalized SU(2) internal Hamiltonian in
the eventual binary decomposition, including its full physical fermion
space. Any spectator Cartan factor can be tensored with the identity.
Write \(e=E/L\) for the exact normalized parent energy and
\(\delta_e=e-e_*\). At the principal reference energy \(e=1\), this is
\(\delta_e=\delta_*\). For an actual occupied-well energy
\(e=1+O(\epsilon)\), it remains positive for sufficiently small \(\epsilon\).
The exact open-channel endpoint is \(e\), as used below, rather than its
principal approximation one. Do not replace \(A\) by the oscillator
occupation \(4c\).

For any nonzero \(v\in\operatorname{Dom}A\), put
\[
r(v)=\frac{\|(A-e_*)v\|}{\|v\|}.
\tag{S.16}
\]
The spectral theorem gives the exact inequality
\[
\boxed{
\|\mathbf1_{[e,\infty)}(A)v\|
\le\frac{r(v)}{\delta_e}\|v\|.
}
\tag{S.17}
\]
More usefully, away from the endpoint threshold,
\[
\boxed{
\|\mathbf1_{(-\infty,\,e-\delta_e/2]}(A)v\|^2
\ge
\left[1-\frac{4r(v)^2}{\delta_e^2}\right]\|v\|^2.
}
\tag{S.18}
\]
The proof is simply
\(\int|\lambda-e_*|^2\,d\|E_A(\lambda)v\|^2
=\|(A-e_*)v\|^2\):
on the complement of the projector in (S.18),
\(|\lambda-e_*|\ge\delta_e/2\).

Accordingly, if an **actual normalized child packet obtained from the same
matched well field** can be shown to satisfy \(r(v)<\delta_e/2\), it has
strictly nonzero spectral weight in the uniformly open part of the exact
child spectrum. If \(r(v)\le\delta_e/4\), that open part has squared norm
at least \(3\|v\|^2/4\). Equations (S.17)--(S.18) do not prove that the
matched field supplies such a nonzero packet.

Open internal spectral weight is not itself an outgoing amplitude.
For this test to certify radiation, \(v\) must already be the actual
outgoing Cauchy or Poisson coefficient of that same field, with compatible
outgoing normalization and all coherent contributions retained. A local
fiber field in \(\operatorname{Dom}A\) need not have that interpretation:
its open component can be a standing-wave combination, and its full
Cauchy data can also contain decaying components. The spectral inequality
does not perform the required outgoing/incoming decomposition.

The corresponding complete spectral split is
\[
\|\mathbf1_{(-\infty,b]}(A)v\|^2
=\sum_{\mu\in\sigma_{\mathrm{pp}}(A),\,\mu\le b}
\|E_A(\{\mu\})v\|^2
+
\|E_A((-\infty,b])P_{\mathrm c}(A)v\|^2,
\quad b=e-\delta_e/2.
\tag{S.19}
\]
Degenerate eigenspaces are not resolved into diagonal expectations.
The continuous part must remain; its asymptotic interpretation involves
breakup rather than a bound excited dimer. Interference among routes into
the same spectral fiber is already inside \(v\) before any norm is taken.
This test requires no limiting resolvent or unproved boundary value.

For a tunnelling field, an absolute \(O(\epsilon^\infty)\) error cannot pay
(S.16). The error must be small **relative to that actual exponentially
small packet**. Formal construction of a prepared packet on (S.10) would
not supply this input.

## Coherent-transfer warning from a newer theorem

[Louatron, arXiv:2306.02350v2](https://arxiv.org/html/2306.02350v2#S2),
Theorem 2.4, equations (2.9)--(2.10), treats a one-dimensional \(2\times2\)
system with trapped and nontrapping real characteristics. Under its
finite-contact and coupling hypotheses, with contact order \(m\) and
coupling vanishing order \(\kappa<m\), its leading width is proportional to
\(D(E)h^{1+2(\kappa+1)/(m+1)}\), where
\[
D(E)=\frac{2|\omega|^2}{\mathcal A'(E_0)}
\left|\sin\!\left(
\frac{\operatorname{sgn}(v_m)(\kappa+1)\pi}{2(m+1)}
+\frac{\mathcal S(E)}{2h}\right)\right|^2.
\]
Even when the local transfer coefficient \(\omega\) is nonzero, the
coherent factor can vanish at quantized energies. This concerns a leading
width coefficient, not a proof of an exact embedded eigenvalue.
Consequently local nonvanishing cannot replace the coherent outgoing
calculation. That theorem does not directly cover the present forbidden
crest or its complete degenerate physical fiber.

## What this removes and what remains

There is now an explicit regular outgoing phase-space tube after the
proposed \(P_4\) transition. Its spectator energy has the fixed positive
margin (S.9); its internal fast cluster stays isolated. A future exact
tunnelling calculation can use this tube as a definite target and use
(S.18) to test the complete child spectrum without first proving that an
excited SU(2) point eigenstate exists.

The remaining task is still to show that the same matched well field has a
nonzero outgoing component in this tube, or in another complete physical
channel. This requires the physical third and subsequent matrix
coefficients, the actual transported input, and control of coherent
cancellation at the relevant exponential scale. The principal ray and
the spectral margin do not decide the common matching kernel.
