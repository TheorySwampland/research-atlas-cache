# Crest observation kernel

Date: 2026-11-28. This short note records one actual transport block
relevant to the unresolved observation kernel. It does not identify a
zero radiation condition with a zero pointwise crest trace.

## Actual scalar-to-vector transport

Use the positive-circulation root and Clifford convention of
[the actual shape matrix](shape-transport-jet.md), (J.5)--(J.8).
On an isosceles configuration, let
\[
a=b,\quad F=2a+c,\quad
c=\sqrt2u,\quad a=\frac{\sqrt{u^2+3v^2}}{\sqrt2},
\qquad \omega_1=\frac j{u^2},\quad\omega_2=\frac j{v^2}.
\tag{O.1}
\]
The short-root frame is \(v_c=(1,0)^t\); the long-root frames satisfy
\[
v_a^t\sigma_3v_a=v_b^t\sigma_3v_b=-\frac{c}{2a},
\qquad v_a^t\sigma_1v_a=-v_b^t\sigma_1v_b .
\]
The actual co-moving spinor generator and the residual fast frame are
\[
T=\frac12(\omega_2\sigma_3\otimes g_4
                -\omega_1\sigma_1\otimes g_3),\qquad
R=(h\otimes I_8,0_C)^t,
\]
\[
h_c^2=\frac{2a-c}{F},\qquad
h_a^2=h_b^2=\frac cF.
\tag{O.2}
\]
In the full fundamental matrix \(M\), the fast block is
\(-\operatorname{diag}(S_r^tTS_r)\); the Yukawa blocks connect
fast and Cartan generators. The \(g_3\) terms cancel in the
residual compression, and direct substitution gives
\[
\begin{split}
R^tMR
 &=-\frac{\omega_2}{2F}
       \left(2a-c-\frac{c^2}{a}\right)g_4\\
 &=-\frac{\omega_2}{2}\left(1-\frac ca\right)g_4.
\end{split}
\tag{O.3}
\]
At the first crest \(a=3c/2\) and \(v^2=4c^2/3\), so
\[
\boxed{R^tMR=-\frac{j}{8c^2}g_4.}
\tag{O.4}
\]
This calculation retains both angular velocities and all Cartan
generators. The latter do not contribute to \(R^tMR\), because
the residual generator frame has zero Cartan component.

Let \(\omega\) be the actual positive-residual Spin(7) scalar and
let \(v_\ell\), \(\ell=1,\ldots,7\), be the orthonormal residual
vector basis used in
[the corrected vector kernel](quantum-kernel-representation.md),
(V.1)--(V.3). Thus \(g_\ell\) are the real skew
\(\mathrm{Cl}(0,7)\) matrices in the eight negative-residual
spinor coordinates. With the spin-lift convention
\[
\widehat g=\frac14\sum_{A,B}g_{AB}R_AR_B,\qquad G=i\widehat M,
\]
one has exactly
\[
\widehat g_\ell\,\omega=2v_\ell.
\tag{O.5}
\]
For example the positive-half gamma maps are
\(L_Az=(z_A,((g_\ell z)_A)_\ell)\), so the vector component of
\(\frac14\sum_{AB}(g_j)_{AB}L_AL_B^t\omega\) is
\(\frac14\operatorname{tr}(g_j^tg_\ell)=2\delta_{j\ell}\).
This pays the normalization in (O.5).

Write \(P_{\rm sc}\) and \(P_{\rm vec}\) for the actual residual
\(\mathbf1\) and \(\mathbf7\) projectors on the triangle band.
Equations (O.4)--(O.5) prove
\[
\boxed{
P_{\rm vec}\,G\,P_{\rm sc}
=-\frac{ij}{4c^2}
   |v_4\rangle\langle\omega|
       \otimes I_{\mathcal S\widehat\otimes\mathcal F_C}.
}
\tag{O.6}
\]
The other circulation has the covariantly conjugated identity.
In particular the block is injective on every admitted scalar
datum, with the full charge and Cartan multiplicity retained.

No omitted part of the first transport changes (O.6). A residual
generator paired with a collective or Cartan generator reverses
residual chirality and goes from \(\mathbf1\oplus\mathbf7\) to
\(\mathbf8\). Terms with no residual generator preserve its scalar.
The in-plane shape frame derivative has no residual--residual block:
it is the real flavor variation with \(h^t\dot h=0\).
Scalar half-density terms also preserve the residual scalar.
Thus (O.6) is the complete scalar-to-vector block, not an isolated
allowed matrix element.

## What this observes

At the first crest the complete third-order vertex intertwines the
actual fast supercharges and has the residual form
\[
m_1\oplus(m_7\otimes I_{\mathbf7})\oplus0_{\mathbf8},
\qquad m_7\ {\rm invertible},
\tag{O.7}
\]
as proved in [the crest calculation](rotating-well-escape-crest.md),
(C.67)--(C.72). Therefore a zero **local vertex** output forces the
triangle residual-vector trace to vanish, independently of the
unknown scalar matrix \(m_1\). The same conclusion cannot be
substituted for a theorem that zero exact outgoing amplitudes imply
a zero local vertex output.

Equation (O.6) shows that a nonzero pure residual scalar cannot
remain a vector-free solution of the actual first transport near
this point. It does **not** exclude the combined unobserved
\(\mathbf1\oplus\mathbf8\) space: a coherent spinor component can
feed the same vector output, and its coupling must be retained.
Nor does a zero vector Dirichlet trace on the crest supply its
normal derivative. A boundary observation theorem would have to
derive the required Cauchy or outgoing relation from the same
matched field before continuing such a trace back to the well.

## Exact finite Fock reduction for the actual endpoint

The actual isosceles commutant in
[the forbidden transport](forbidden-transport.md), (G.1)--(G.10),
reduces the remaining endpoint problem further without replacing it
by a scalar-flavor rotation. Its constant complex structure
\(\mathcal J\) commutes with the full actual transport matrix and
satisfies
\[
\mathcal J F_i=F_i g_4\quad(i=0,1,2,3),\qquad
\mathcal J W_0=W_0g_4.
\tag{O.8}
\]
The four \(F_i\) are the actual well Lanczos frames; \(W_0\) is the
old non-charge spectator frame. The first identity follows because
the Lanczos frames are scalar polynomials in \(M_0\) applied to
\(R_0\), and both \(M_0\) and \(R_0\) intertwine the same complex
structure. The second is the compatible old spectator identity
in the cited calculation. Thus all five real eight-generator
flavors have one common Fock polarization.

Let \(K=\operatorname{Spin}(5)\simeq\operatorname{Sp}(2)\) be the
physical stabilizer at the rotating phase point and let
\(W=\mathbb C^4\) be its fundamental spinor. The fixed
forty-generator Clifford module is
\[
\mathcal F_{40}
\simeq\Lambda(\mathbb C^5_{\rm flavor}\otimes W).
\tag{O.9}
\]
There are four complex fermions per real eight-generator flavor.
If \(N_i\) is their number operator, its oriented Clifford volume
is exactly
\[
\Gamma_i=(-1)^{N_i}.
\tag{O.10}
\]
The remaining sixteen leading-charge generators have their full
module \(\mathcal S_Q\), of dimension \(256\); they have not been
removed from the physical state.

The source \(\mathcal I_{294}\) consists of the four-flavor
\(\operatorname{SO}(4)\) invariants with negative residual volume.
Flavor rotations conjugate the four volumes into one another,
so all four \(\Gamma_i\) have eigenvalue \(-1\) on this source.
An orthogonal reflection of one flavor is represented in the
Fock model by \((-1)^{N_i}\). Hence
\[
\boxed{
\mathcal I_{294}
=\Lambda(\mathbb C^4_{\rm flavor}\otimes W)^{
                 \operatorname O(4),\,\det}.
}
\tag{O.11}
\]
The superscript means the determinant isotypic space, not the
ordinary \(\operatorname O(4)\)-invariant space.

For completeness this character can be exhausted exactly, without
a large multiplicity computation. The exterior Cauchy identity is
\[
\Lambda(\mathbb C^4\otimes W)
=\bigoplus_{\lambda\subset4\times4}
 S_\lambda(\mathbb C^4)\otimes S_{\lambda^t}(W).
\]
The determinant character of \(\operatorname O(4)\) occurs with
multiplicity one precisely when the four row lengths of
\(\lambda\) are odd. One can see this by removing a column of
height four and applying the orthogonal metric-contraction
criterion: the remaining row lengths must be even. Since the
rectangle has width four, the only possibilities are
\[
\lambda=(3^p,1^{\,4-p}),\quad
\lambda^t=(4,p,p),\qquad 0\le p\le4.
\]
Consequently
\[
\boxed{
\mathcal I_{294}
\simeq\bigoplus_{p=0}^4 S_{(4,p,p)}(W),
\qquad N_{\rm active}=4+2p.
}
\tag{O.12}
\]
The Weyl dimensions are, respectively,
\[
35,\quad70,\quad84,\quad70,\quad35,
\qquad 35+70+84+70+35=294.
\tag{O.13}
\]
All five summands are even in total active fermion parity. This
exhaustion also identifies which fermion-number components must
remain coherent in the endpoint equation.

The transported residual frame has blocks
\[
Z_j=a_jI_8+b_jg_4,\qquad
z_j^\pm=a_j\pm ib_j,\qquad
\sum_{j=0}^4z_j^+z_j^-=1.
\tag{O.14}
\]
These are the two actual paired five-vectors of the cited transport,
not a single line chosen for convenience. Equation (O.14) uses the
original bilinearly orthogonal flavor frame
\((F_0,F_1,F_2,F_3,W_0)\), so its coordinates are in general
complex. The real seven-dimensional cooperative basis of
(G.5)--(G.10) in that note is a different fixed basis. Its paired
real coordinates must be returned to this flavor frame by the
specified fixed change of basis before (O.11)--(O.15) are used.
One must not simultaneously keep the original orthogonal flavor
action and declare those changed coordinates real.
Choose annihilation
labels so that the four residual CAR pairs are
\[
b_A=\sum_{j=0}^4z_j^-\,a_{jA},\qquad
b_A^+=\sum_{j=0}^4z_j^+\,a_{jA}^+,\qquad
\{b_A,b_B^+\}=\delta_{AB},\quad A,B=1,\ldots,4.
\tag{O.15}
\]
At a complex forbidden endpoint \(+\) denotes the algebraic dual
creation operator; it must not be changed to a Hermitian adjoint.
The two vectors need not be equal, proportional, or complex
conjugate. Complete them by the bilinear dual complement to obtain
the residual four-mode Fock factor and its remaining Clifford
factor.

In this residual polarization the actual positive scalar
\(\omega\) lies in the span of the vacuum and the top state. Its
two \(g_4\)-spin frequencies are \(\pm2\), as also seen in (O.5).
Fix the phase of the polarized volume, equivalently the constant
creation-frame convention, together with the vacuum phase once so that
\[
\omega=\frac{|0\rangle+|1234\rangle}{\sqrt2}.
\tag{O.16}
\]
This is one constant basis convention for the same actual
\(\omega\); changing only the vacuum's overall phase would not
fix the relative phase of its two components. The convention
remains fixed when using (O.14)--(O.15). An endpoint-dependent
source-index rotation would mix this scalar with the observed
vector and is not silently permitted.
The positive residual half has dimension eight: its
occupation-two part is \(\Lambda^2W\), of dimension six, while
occupations zero and four each have dimension one. Therefore the
actual endpoint condition \(P_7\psi=0\) is exactly
\[
\boxed{
\psi_{N_b=2}=0,\qquad
\psi_{N_b=0}=\psi_{N_b=4},
}
\tag{O.17}
\]
using the fixed vacuum/top identification in (O.16).
Both coefficients in the second equation are vectors in the
**same complete complementary fiber**. Residual occupations one
and three remain unrestricted by this observation.

The domain on which (O.17) has to be solved is
\[
\boxed{
\left[
\left(\bigoplus_{p=0}^4S_{(4,p,p)}W\right)
 \widehat\otimes\Lambda W
 \widehat\otimes\mathcal S_Q
\right]^K .
}
\tag{O.18}
\]
The middle factor is the entire fifth flavor, not a selected
external fermion. The use of the full \(K\)-invariant fiber is
compatible with the actual large-\(k\) coherent evaluation gate in
[the physical Clifford transport](dark-clifford-transport.md),
(CT.20)--(CT.30); it is not just an abstract little-group type
count. Ordinary total parity is imposed on this full
tensor product. Both circulation copies and their actual
color-conjugation and Weyl conditions must then be retained.
For a specified leading internal energy \(g\), the domain must
also be intersected with \(\ker(G_0-g)\) on the full tensor
product. Separate eigenvalue choices in its factors would lose
the possible coherent degeneracy.

Equations (O.12), (O.15), and (O.17) are an exact finite
representation-theoretic reformulation of the remaining internal
endpoint kernel. They do not evaluate it. In particular, a
nonzero external coordinate in each of \(z^+\) and \(z^-\) has
not been proved sufficient for injectivity. The actual paired
evolution, the fixed scalar line, and the full physical
multiplicity are still required. For an excited normal layer,
its entire homogeneous normal polynomial must accompany this
internal problem; evaluation on one isosceles ray can annihilate
some such polynomials and cannot test that whole layer.
