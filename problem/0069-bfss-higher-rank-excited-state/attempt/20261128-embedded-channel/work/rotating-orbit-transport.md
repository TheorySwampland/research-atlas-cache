# Actual rotating-orbit transport matrix

Date: 2026-11-28. This note derives the constant first-transport matrix on
the equilateral rank-four rotating orbit. It includes the projected
fast spatial rotation and the rotation of the complete Cartan Clifford
module. The Yukawa coefficient is the signed actual coefficient derived
in [the transport source](dark-transport-source.md); it is not a freely
chosen matrix coupling.

## Orbit and convention

Let the orthonormal Cartan/Jacobi vectors rotate as
\[
x(t)=\rho(\cos\omega t\,e_1+\sin\omega t\,e_3),
\qquad
y(t)=\rho(\cos\omega t\,e_2+\sin\omega t\,e_4),
\qquad \rho=\frac c{\sqrt2}.
\tag{R.1}
\]
All three root lengths are \(c\). Write \(\Omega e_1=e_3\),
\(\Omega e_2=e_4\), \(\Omega e_3=-e_1\),
\(\Omega e_4=-e_2\). Its spinor generator is fixed by
\[
[T,\Gamma(v)]=\Gamma(\Omega v),
\qquad
T=-\frac12(\Gamma_1\Gamma_3+\Gamma_2\Gamma_4).
\tag{R.2}
\]
The sign in (R.2) corresponds to the displayed active vector rotation.
Changing both the vector rotation and spin convention changes signs
together, not the relative Yukawa/rotation coefficient.

The triangle relative-equilibrium equation from the actual principal
Hamiltonian gives
\[
\omega^2=\frac3c,\qquad
j=\rho^2\omega,\qquad j^2=\frac{3c^3}{4}.
\tag{R.3}
\]
At the normalized occupied well \(c=2/9\), this is
\(\omega=3\sqrt6/2\). Choosing \(c=1\) below gives the equivalent
scaled orbit with \(\omega=\sqrt3\).

## Projected fast rotation

For positive circulation let
\(S_r:\mathbb R^8\to\mathbb R^{16}\) satisfy
\(S_rS_r^t=\Pi_+(n_r)\), and define the actual odd root generators by
\[
Q_r=\sqrt{2c}\,S_r\gamma_r,
\qquad \{\gamma_{r,A},\gamma_{s,B}\}
=2\delta_{rs}\delta_{AB}.
\tag{R.4}
\]
The projected infinitesimal spatial rotation on this one-quantum root
module is the Clifford spin lift of
\[
\boxed{K_r=S_r^tTS_r.}
\tag{R.5}
\]

There are two direct ways to check that this is the actual Berry matrix.
The part of \(\Omega\) that moves \(n_r\) into a perpendicular direction
has zero compressed matrix: it moves a transverse boson toward the
discarded longitudinal direction, and its spinor lift exchanges the two
eigenspaces of \(\Gamma(n_r)\). The remaining rotation stabilizes \(n_r\).
It acts on the bosonic \(\mathbf8_v\) and fermionic \(\mathbf8\) as their
physical little-group representations. By covariance of the explicit
root charges, its action on the eight \(\gamma_r\) has coefficient
(R.5). The irreducible Clifford module fixes its spin lift up to a
scalar, and the scalar is zero: the normalized fast vacuum has zero
Berry form, and the vector and spinor rotation generators have zero
trace. Thus no untracked triality sign or vacuum phase is left.

For a real antisymmetric matrix \(K\), use the convention
\[
\widehat K=\frac14\sum_{A,B}K_{AB}\gamma_A\gamma_B,
\qquad
[\widehat K,\gamma(v)]=\gamma(Kv),
\qquad J_K=i\widehat K.
\tag{R.6}
\]
Then the unitary spatial rotation is \(e^{-itJ_K}=e^{t\widehat K}\).
The fast generator is the sum of (R.6) for the three root blocks.
The Cartan coefficient matrix is
\[
K_C=I_{\mathbb R^2_C}\otimes T.
\tag{R.7}
\]
Both Cartan colors and all sixteen spinor components are retained.

## Constant Clifford matrix

Let
\[
B=(\alpha_r\otimes S_r/\sqrt{2c})_r,
\qquad
\gamma_C=\sqrt2\,\theta_C,
\]
so the actual Yukawa term is
\(Y=-i\gamma_C^tB\gamma_f/\sqrt2\).
In the co-moving frame the complete first transport is
\[
G=Y-\omega(J_f+J_C).
\tag{R.8}
\]
With \(\gamma=(\gamma_f,\gamma_C)\), its fundamental real antisymmetric
matrix is
\[
\boxed{
G=\frac i4\gamma^tM\gamma,
\qquad
M=
\begin{pmatrix}
-\omega\,\operatorname{diag}(K_a,K_b,K_c)&\sqrt2\,B^t\\
-\sqrt2\,B&-\omega K_C
\end{pmatrix}.
}
\tag{R.9}
\]
This is a \(56\times56\) real matrix before a convenient complex
representation is chosen. The factors \(\sqrt2\), \(1/2\), and the
relative minus sign of the rotation are fixed by (D.2), (D.7), and the
co-moving derivative, respectively.

For negative circulation, replace \(S_r\) by an isometry onto
\(\Pi_-(n_r)\), put
\(K_r=S_r^tTS_r\), and replace \(B\) by
\(-(\alpha_r\otimes S_r/\sqrt{2c})_r\).
There is no first-order mixing of the two circulation sectors.
The full physical conjugation convention relates their complete
matrices; neither sector has been deleted.

## Exact fourteen-dimensional complex form

At \(c=1\), take
\[
\begin{gathered}
n_1=(1,0),\quad
n_2=(-1/2,\sqrt3/2),\quad
n_3=(-1/2,-\sqrt3/2),\qquad \alpha_r=\sqrt2\,n_r,\\
v_1=(1,0)^t,\quad
v_2=(1/2,\sqrt3/2)^t,\quad
v_3=(1/2,-\sqrt3/2)^t.
\end{gathered}
\tag{R.10}
\]
These choices are compatible with the orthonormal SU(3) Cartan basis:
the spatial center map at this orbit is \(c/\sqrt2\) times the identity.

Put
\[
J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\quad
\sigma_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\quad \sigma_3=\operatorname{diag}(1,-1),
\quad g_3=i\sigma_1,\quad g_4=i\sigma_3.
\]
For this complex representation of the two relevant transverse
Clifford generators,
\[
\Gamma_1=\sigma_3\otimes I_2,\quad
\Gamma_2=\sigma_1\otimes I_2,\quad
\Gamma_3=J_2\otimes g_3,\quad
\Gamma_4=J_2\otimes g_4,
\]
and hence
\[
T=\frac12(\sigma_3\otimes g_4-\sigma_1\otimes g_3),
\qquad S_r=v_r\otimes I_2,
\]
\[
K_1=\frac12g_4,\quad
K_2=-\frac14g_4-\frac{\sqrt3}{4}g_3,\quad
K_3=-\frac14g_4+\frac{\sqrt3}{4}g_3.
\tag{R.11}
\]
With Cartan row order color \(\otimes\) plane-spinor, the exact real
coefficient matrix of \(B=b\otimes I_2\) is
\[
b=
\begin{pmatrix}
1&-1/4&-1/4\\
0&-\sqrt3/4&\sqrt3/4\\
0&\sqrt3/4&-\sqrt3/4\\
0&3/4&3/4
\end{pmatrix}.
\tag{R.12}
\]
Thus the exact \(14\times14\) complex matrix is (R.9), with
\(\omega=\sqrt3\), the three \(2\times2\) blocks (R.11), and the
\(8\times8\) Cartan block \(I_2\otimes T\).
Complexifying the original real spinor representation repeats this
matrix on the multiplicity of the transverse two-generator Clifford
module. The reduction does not discard a Cartan polarization.

The residual fast direction is
\[
h=\frac1{\sqrt3}(-1,1,1)^t,\qquad
\sum_r v_rh_r=0.
\]
The fundamental reflection induced by residual chirality is therefore
\[
s_{14}=\operatorname{diag}(I_3-2hh^t,I_4)\otimes I_2.
\tag{R.13}
\]
Root-frame sign changes conjugate \(M_{14}\) and \(s_{14}\) together.
They cannot change a resulting invariant-subspace calculation.

## Independent supercharge check

The relative signs in (R.9) can be tested against all leading
supercharges, rather than only against a selected matrix entry.
Let the exact slow covector of the orbit be
\(\xi_a=\omega\Omega b_a\), and put
\[
L=(A,C),\qquad
A_r=\sqrt{2c}\,S_r,\qquad
C_a=\frac{\Gamma(\xi_a)}{\sqrt2}.
\]
Then \(Q_0=L\gamma\), including the free Cartan charge. Direct algebra
gives the identity
\[
\boxed{ML^t=-\omega L^tT.}
\tag{R.14}
\]
Transposes here refer to the original real generator space; use Hermitian
adjoints in the fourteen-dimensional complex realization.
For the fast block use
\[
S_r^t\Gamma(\Omega n_r)
=-2S_r^tT\Pi_-(n_r).
\]
For the Cartan block use
\[
BA^t=\frac12\sum_r\alpha_r\otimes\Gamma(n_r),
\qquad
\nabla F+\omega\Omega\xi=0.
\]
The last equality is exactly the relative-equilibrium equation, not an
additional parameter choice. This verifies the spatial-spin and Yukawa
signs simultaneously. In particular the leading-charge subspace rotates
with the required external spinor generator.

The matrix (R.9) is an actual first-transport matrix on this specified
orbit. A calculation of its invariant dark subspace is therefore more
informative than an arbitrary frozen choice of couplings. It remains
only first transport on one orbit: it does not identify an exact global
eigenfield, settle transport off that orbit, or eliminate higher
canonical vertices and other physical scattering routes.
