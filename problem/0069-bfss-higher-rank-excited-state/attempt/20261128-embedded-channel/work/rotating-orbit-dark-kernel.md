# The dark kernel along the actual rotating orbit

Date: 2026-11-28. This note determines a complete invariant kernel of the **actual first triangle-band transport along the rank-four equilateral relative equilibrium**. It includes the Cartan Yukawa term, the projected fast rotation and the full Cartan rotation. A nonzero instantaneous defect does not eliminate this invariant kernel: its dimension is exactly \(294\cdot2^{12}\) per circulation before physical projection.

This is a transport result for the concrete high-angular occupied well. It neither supplies a matched eigenfunction nor identifies the kernel of the complete outgoing map. In particular, the equilateral orbit is inside the well, whereas the previously computed third-order escape vertex is on a different shape hypersurface. Extending the transported dark amplitude across the intervening shapes, its higher-order coupling, and the complete SU(2) outgoing matching remain separate requirements.

The signed actual generator is derived in [rotating orbit transport](rotating-orbit-transport.md). The moving-projector defect, including angular motion, is [covariant dark-band transport](dark-band-transport.md). The canonical projector is (C.72) of [the crest calculation](rotating-well-escape-crest.md). The exact certificate is [rotating_orbit_clifford.py](rotating_orbit_clifford.py); it uses symbolic algebra only.

## The physical principal orbit

Use orthonormal Cartan/Jacobi coordinates and let the two commuting spatial vectors be
\[
b_1(t)=\frac{c}{\sqrt2}(\cos\omega t\,e_1+\sin\omega t\,e_3),
\qquad
b_2(t)=\frac{c}{\sqrt2}(\cos\omega t\,e_2+\sin\omega t\,e_4).
\tag{O.1}
\]
All three side lengths are \(c\). The principal triangle Hamiltonian is the full diagonal kinetic energy plus the perimeter \(F=3c\). Its equations are satisfied exactly when
\[
\omega^2=\frac3c,
\qquad
j=\frac{\omega c^2}{2},
\qquad
E=\frac92c.
\tag{O.2}
\]
The two equal angular momenta occupy the \(13\) and \(24\) planes; this is the required rank-four orbit. For the normalized well used in the attempt, \(j^2=2/243\), \(c=2/9\), and \(E=1\). Unit side \(c=1\) below is only an exact algebraic normalization, not a change of that well.

In the co-rotating frame the complete first internal generator is constant:
\[
G=Y_T-\omega\bigl(P_TJ_{13+24}^{\rm fast}P_T+J_{13+24}^{C}\bigr).
\tag{O.3}
\]
The scalar focusing or phase transport acts by a scalar and cannot change membership in the internal kernel being determined. Both circulation blocks are retained. The calculation is made in one and transported to the other by the exact conjugation symmetry.

With all Clifford generators normalized by \(\{\chi_I,\chi_J\}=2\delta_{IJ}\), the actual first transport acts on the complete \(\mathrm{Cl}_{56}\) module through
\[
G=\frac i4\chi^tM\chi,
\qquad M^t=-M,
\tag{O.4}
\]
where the real matrix in (R.9) of the source note includes every term in (O.3). There is no choice of a single fermion polarization or scalar band.

## Exact coefficient calculation

At \(c=1\), take oriented root directions
\[
n_1=(1,0),\qquad n_2=(-1/2,\sqrt3/2),\qquad
n_3=(-1/2,-\sqrt3/2),\qquad \alpha_r=\sqrt2 n_r,
\tag{O.5}
\]
and active spinor half-angle vectors
\[
s_1=(1,0),\qquad s_2=(1/2,\sqrt3/2),\qquad
s_3=(1/2,-\sqrt3/2).
\]
Let \(g_3,g_4\) be two real antisymmetric normal Clifford generators. In the two-by-two plane factor put
\[
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
\Gamma_1=\sigma_3\otimes I,\quad
\Gamma_2=\sigma_1\otimes I,\quad
\Gamma_3=J\otimes g_3,\quad
\Gamma_4=J\otimes g_4.
\]
The spinor rotation is \(T=-(\Gamma_{13}+\Gamma_{24})/2\). With \(S_r=s_r\otimes I_8\), the actual coefficient matrix is
\[
M=\begin{pmatrix}
-\sqrt3\,\operatorname{diag}(S_r^tTS_r)&\sqrt2 B^t\\
-\sqrt2 B&-\sqrt3(I_{2,\mathrm{color}}\otimes T)
\end{pmatrix},
\qquad B=(n_r\otimes s_r)_r\otimes I_8.
\tag{O.6}
\]
The transpose here is in the real Clifford realization. A faithful complex realization of the coefficient algebra sets \(g_3=i\sigma_1\), \(g_4=i\sigma_3\) and uses adjoints. It reduces the identity check to fourteen dimensions; it does not reduce the physical spin module.

The residual eight-plane defining the canonical compulsory dark projector is the isometry
\[
R=\begin{pmatrix}h\otimes I_8\\0\end{pmatrix},
\qquad h=\frac1{\sqrt3}(-1,1,1)^t,
\qquad P_{\mathcal D}=\frac{1-\Gamma_R}{2}.
\tag{O.7}
\]
Direct exact multiplication gives
\[
\begin{aligned}
R^tMR&=0,& R^tM^2R&=-\frac{15}{4}I_8,\\
R^tM^3R&=0,& R^tM^4R&=\frac{387}{16}I_8,\\
(4M^4+33M^2+27I)R&=0.
\end{aligned}
\tag{O.8}
\]
The complete four-block Krylov matrix has rank thirty-two over the reals. Its recurrence and all inner products are scalar in the eight Clifford indices. Therefore the active subspace has a real four-flavor description even though the original rotating coefficient contains two noncommuting normal Clifford matrices.

There are two independent checks on the actual normalization. First, the covariant calculation gives
\[
\kappa^2=\omega^2/4,\qquad 2\beta^2=\omega^2,
\qquad \|MR\|^2=\kappa^2+2\beta^2=15/4
\]
at unit side, agreeing with (O.8). Second, retain the slow angular part of the leading supercharge. Its coefficient \(\mathcal L\) satisfies
\[
\mathcal L\mathcal L^t=\frac92I_{16},\qquad
M\mathcal L^t=-\sqrt3\,\mathcal L^tT.
\tag{O.9}
\]
Thus the co-moving charge has exactly the prescribed external spinor rotation. Omitting the Cartan rotation or changing only its relative sign fails this identity. The full construction and (O.8)--(O.9) were independently recomputed from the source formula.

For arbitrary side \(c\), \(M_c=c^{-1/2}M_1\). In particular the recurrence is
\[
(4c^2M_c^4+33cM_c^2+27I)R=0.
\tag{O.10}
\]

## The actual four-flavor evolution

Orthogonalizing the four exact Krylov blocks produces real isometries \(R_0=R,R_1,R_2,R_3\). Their fundamental generator is
\[
K_4=\begin{pmatrix}
0&-a_1&0&0\\
a_1&0&-a_2&0\\
0&a_2&0&-a_3\\
0&0&a_3&0
\end{pmatrix},\qquad
a_1^2=\frac{15}{4c},\quad
a_2^2=\frac{27}{10c},\quad
a_3^2=\frac9{5c}.
\tag{O.11}
\]
All links are nonzero. The active thirty-two Majoranas evolve by \(K_4\otimes I_8\); the remaining twenty-four Majoranas form its invariant orthogonal complement. This is an exact orthogonal decomposition of the complete first transport, not an occupation cutoff.

Write \(\Gamma(v)=\prod_{A=1}^8\gamma(v)_A\) for the Clifford volume of a flavor line \(v\in\mathbb R^4\). An initial vector remains in the moving compulsory dark space for a nonempty time interval if and only if
\[
\Gamma(e^{tK_4}e_0)\psi=-\psi
\quad\text{throughout that interval}.
\tag{O.12}
\]
The sign of \(t\) is immaterial for this intersection. This is a condition on the same transported vector at every time.

Here is the exact common-kernel argument. For two unit lines \(u,v\), the product \(\Gamma(u)\Gamma(v)\) is the spin lift, on all eight copies, of twice the oriented angle in the flavor plane \(\operatorname{span}(u,v)\). For \(v\) close to \(u\), its principal logarithm is a nonzero scalar times the simultaneous flavor generator \(J_{u\wedge v}\). If both volumes act as \(-1\) on \(\psi\), this logarithm annihilates \(\psi\). The cyclic span of \(e_0\) under (O.11) is all of \(\mathbb R^4\). Consequently the generators \(J_{e_0\wedge v}\), and then their brackets, span \(\mathfrak{so}(4)\) and annihilate \(\psi\). Conversely a \(\mathrm{Spin}(4)\)-invariant vector of negative \(\Gamma(e_0)\) satisfies (O.12). Therefore
\[
\boxed{
\bigcap_t e^{itG}\operatorname{Ran}P_{\mathcal D}
=\bigl(\mathcal S_{32}^{\operatorname{Spin}(4)}\bigr)_{\Gamma_R=-1}
\otimes\mathcal S_{24}.
}
\tag{O.13}
\]
The spectator evolution preserves the entire right-hand side. No separate probabilities for different Clifford components have replaced the coherent intersection.

## Exact invariant dimension

The spin module of the active thirty-two Majoranas restricts to the flavor \(\mathrm{Spin}(4)\) as
\[
\bigl((\mathbf2,\mathbf1)\oplus(\mathbf1,\mathbf2)\bigr)^{\otimes8}.
\]
Its singlet multiplicity is
\[
\binom84^2-2\binom83^2+\binom82\binom84=588.
\tag{O.14}
\]
Equivalently it is \(\sum_{j=0}^4\binom8{2j}C_jC_{4-j}\), with \(C_j\) the Catalan number. Reflecting one Clifford index in every flavor commutes with connected flavor rotations and reverses \(\Gamma_R\). The two residual chiralities therefore have dimension \(294\) each.

One can also identify the modules without invoking an unproved duality theorem. For each of the four complex Clifford-index pairs, fill either all four flavor modes or none. These states are flavor singlets. The two suitable highest vectors have auxiliary \(\mathrm{Spin}(8)\) weights \((2,2,2,\pm2)\); each generates a module of dimension
\[
\binom{11}{7}-\binom97=294.
\]
They exhaust (O.14). A flavor half-turn identifies every flavor chirality on the invariant space, so the product of all four is positive: both invariant modules have even **active** fermion parity.

The final complete count is consequently
\[
\boxed{
\dim\mathcal K_{\rm orbit}
=294\cdot2^{12}=1\,204\,224
\quad\text{per circulation}.
}
\tag{O.15}
\]
The initial compulsory dark domain has dimension \(2^{27}\) per circulation after including the full Cartan module. Equation (O.15) determines its maximal subspace that stays dark throughout this actual leading orbit. It is substantially smaller, but it is not zero.

## Periodic zero-transport states and physical admission

The invariant space is not removed by the actual orbit's periodicity or the ordinary parent projection. These gates require the physical \(K=\operatorname{Spin}(5)\) fixing \(e_1,e_2,e_3,e_4\). The Krylov frame uses the angular Clifford matrices and is only \(K\)-equivariant. Its auxiliary \(294\) must **not** be assigned a physical \(\operatorname{Spin}(7)\) label before this restriction.

The exact fourteen-dimensional characteristic polynomial is
\[
\chi_{14}(z)=
\frac{z^2(z^2+3)(4z^2+3)(4z^4+33z^2+27)^2}{64}.
\tag{O.16}
\]
After removing the active factor and restoring the complete real module, the spectator twenty-four Majoranas have frequencies
\[
0\ (8\text{ real dimensions}),\qquad
\pm i\omega\ (4\text{ complex dimensions each}),\qquad
\pm i\omega/2\ (4\text{ complex dimensions each}).
\tag{O.17}
\]
There is an actual-supercharge identification of this split. Equations (O.7), (O.9) imply \(\mathcal LR=0\) and \(\mathcal LM^jR=0\) for every \(j\). Thus the complete leading charge space lies in the spectator. Its external spinor rotation gives precisely the zero-eight and frequency-\(\omega\) part; the last eight generators have frequency \(\omega/2\).

Each nonzero positive-frequency space is the complex four-dimensional spinor of \(K\): the real spectator is three copies of its quaternionic eight-dimensional spinor, and the skew commutant is \(\mathfrak{sp}(3)\). Quantization of each frequency group gives \(\Lambda^j\mathbf4\), with
\[
\Lambda^j\mathbf4=\mathbf1,\mathbf4,
\mathbf1\oplus\mathbf5,\mathbf4,\mathbf1
\quad(j=0,\ldots,4).
\]
The spectator transport energy is
\[
G_{\rm sp}=\omega(N_1-2)+\frac\omega2(N_2-2).
\tag{O.18}
\]
Its zero values occur exactly at \((N_1,N_2)=(1,4),(2,2),(3,0)\). The zero-frequency Clifford module is
\[
W_5=(3\mathbf1\oplus\mathbf5)_{\bar0}
\oplus(2\mathbf4)_{\bar1}.
\]
Consequently the complete zero-transport spectator has graded character
\[
\boxed{
\ker G_{\rm sp}
\simeq W_5\otimes
\left[((\mathbf1\oplus\mathbf5)^{\otimes2})_{\bar0}
\oplus(2\mathbf4)_{\bar1}\right],
\qquad \dim=704.
}
\tag{O.19}
\]
Its even and odd dimensions are \(352\) each. The active singlets have even parity, so retaining all \(704\) as physical even data would be incorrect.

The negative active \(294\), restricted to the **actual** \(K\), is
\[
\mathbf{294}\big|_K
=V_{(2,0)}\oplus3V_{(2,1)}\oplus5V_{(2,2)},
\qquad 294=14+3\cdot35+5\cdot35.
\tag{O.20}
\]
This follows by restricting its auxiliary chiral \(\operatorname{Spin}(8)\) module along the physical Clifford-index \(\operatorname{Spin}(5)\), or by the equivalent \(\operatorname{Spin}(7)\to\operatorname{Spin}(6)\to\operatorname{Spin}(5)\) branching. It does not assert equivariance of the full Krylov decomposition under that intermediate \(\operatorname{Spin}(7)\).

The even part of (O.19) is
\[
(3\mathbf1\oplus\mathbf5)(\mathbf1\oplus\mathbf5)^2
\oplus4(\mathbf4\otimes\mathbf4).
\tag{O.21}
\]
It contains \(V_{(2,0)}=\operatorname{Sym}_0^2\mathbf5\), for example from the two vector factors and a zero-mode scalar. Pair it with the \(14\) in (O.20). This constructs a nonzero even \(K\)-singlet that lies in (O.13) and obeys \(G\psi=0\). The scalar count alone is not the admission argument; the common \(K\)-type and its contraction provide it.

### Actual coherent parent evaluation

The remaining passage from a \(K\)-singlet to the actual \(\lambda_k=(k,k,0,0)\) body can be paid exactly at this phase point. Let \(H=\operatorname{Spin}(7)\) fix the initial position plane \(A=\operatorname{span}(e_1,e_2)\), put \(f_1=e_3,f_2=e_4\), and take the highest coherent vector
\[
v_k=[(e_1+if_1)\wedge(e_2+if_2)]^k\in V_{(k,k,0,0)}.
\tag{O.22}
\]
The two vectors are orthogonal and isotropic, so their tensor power is already in the indicated Cartan component. The restriction is
\[
V_{(k,k,0,0)}\big|_H
=\bigoplus_{0\le b\le a\le k}(a-b+1)V_{(a,b,0)}.
\tag{O.23}
\]
The coherent vector is \(H\)-cyclic, including all the multiplicities in (O.23). To verify this, choose isotropic \(z,w\) in the normal seven-space and consider its \(H\)-highest vectors
\[
T_j=\operatorname{CartanProj}\left[
(e_1\wedge e_2)^{k-a}
(e_1\wedge z)^{a-b-j}
(e_2\wedge z)^j
(z\wedge w)^b\right],
\quad j=0,\ldots,a-b.
\tag{O.24}
\]
Set \(z=f_1+ig_1\), \(w=f_2+ig_2\), with orthonormal \(g_1,g_2\) in the fixed five-space. Rotate \(f_1,f_2\) through an angle \(t\) using \(H\). Pairing (O.24) with the rotated (O.22) gives, up to nonzero constants and harmless fixed phases,
\[
(\sin t)^{a-b-j}(\cos t)^j.
\tag{O.25}
\]
The Cartan projection does not change this pairing because (O.22) already belongs to its range. The \(a-b+1\) functions in (O.25) are linearly independent, proving full multiplicity rank. The listed branches exhaust (O.23), so the orbit of \(v_k\) spans the whole parent representation.

For the complete one-circulation internal module \(\mathcal F\), actual coherent evaluation is
\[
\mathcal E_k:\operatorname{Hom}_H(V_{(k,k,0,0)},\mathcal F)
\longrightarrow\mathcal F^K,
\qquad A\longmapsto A(v_k).
\tag{O.26}
\]
Cyclicity makes it injective. The \(K\)-singlet multiplicity of \(V_{(a,b,0)}\) is \(a-b+1\), and no other \(H\)-types have a \(K\)-singlet. The complete triangle module restricts to \(H\) as \(W^{\otimes7}\), whose first highest weight is at most seven. Thus for every \(k\ge7\), (O.23) makes domain and target dimensions equal, and
\[
\boxed{\mathcal E_k\text{ is an isomorphism for }k\ge7.}
\tag{O.27}
\]
In particular the zero-transport even singlet just constructed has an actual ordered ordinary-parent body lift. This is a fixed-parent evaluation theorem, not an appeal to generic dimension surplus. The enhanced equilateral permutation stabilizer is imposed separately below.

This evaluation is also nondegenerate at the semiclassical scale. Normalize \(v_k\) and use the Hilbert--Schmidt norm on the intertwiner space. If \(T(h)_{ij}=f_i\cdot h f_j\), then exactly
\[
\mathcal E_k\mathcal E_k^*
=\int_H f(h)^k\rho_{\mathcal F}(h)\,dh,
\qquad f(h)=\frac{\det(I_2+T(h))}{4}\in[0,1].
\tag{O.28}
\]
The maximum set is exactly \(K\). The quotient \(H/K\) has dimension eleven. In its normal coordinates \((t,Z)\),
\(\log f=-(t^2+\|Z\|^2)/4+O(|(t,Z)|^3)\). Compact Laplace asymptotics consequently give
\[
\mathcal E_k\mathcal E_k^*
=Ck^{-11/2}(I+O(k^{-1})),\qquad C>0.
\tag{O.29}
\]
The right inverse loses \(O(k^{11/4})\), not an exponential. The induced angular \(L^2\) convention differs from the Hilbert--Schmidt convention by the usual \(\dim V_k\) normalization, also polynomial. The complete proof is in [the coherent-admission appendix](dark-clifford-transport.md#coherent-admission-at-the-rank-four-phase-point).

The orbit rotation acts on (O.22) by \(e^{-2ik\omega t}\). Removing this known parent angular phase leaves the constant co-moving amplitude with \(G\psi=0\). At \(2\pi/\omega\), the two simultaneous \(2\pi\) rotations have positive Spin(9) lift, and the parent phase is one; hence this amplitude is periodic. At half period both position and momentum change sign. The compensated conjugation is the actual four-plane half-turn together with color conjugation. Coherent evaluation intertwines the body action with this compensated action.

The equilateral phase point also has a combined color-permutation and spatial \(S_3\) stabilizer. The parent coherent vector transforms by \(\det(M)^k\) under its two-plane orthogonal matrix \(M\), so this extra condition cannot be omitted. A nonzero invariant witness can be given without guessing a vacuum phase. In the active \(294\), the physical \(14\) used in (O.20) is an auxiliary \(\operatorname{Sp}(1)\)-singlet. In the two nonzero-frequency factors, take \(N_1=N_2=2\) and the vector \(5\) in each; their symmetric traceless product supplies the spectator \(14\). The zero-frequency eight-generator module has an even physical-scalar triplet. The actual charge identity identifies it with \(\ker M=\mathcal L^t\ker T\). A three-cycle acts there through the opposite Spin(4) spinor, so its scalar triplet has all three relative cubic-root characters. Any common lift phase merely permutes these three characters, since the actual combined three-cycle cubes to the identity. There is therefore a nonzero actual three-cycle-invariant singlet.

An odd Weyl element exchanges the two circulation blocks. The invariant pair consequently supplies both the trivial and sign characters of \(S_3\), and the character required by \((-1)^k\) survives. Compensated color conjugation commutes with this projection. At least one of its two physical signs, denoted \(\chi_*\), is nonzero. Both signs have not been proved nonzero after the enhanced stabilizer, and are not claimed here. For a fixed parity subsequence of \(k\), this supplies a genuine physical orbit amplitude in at least one fixed sign. The detailed phase and stabilizer proof is in the same admission appendix.

These facts pay periodic internal transport, ordinary-parent admission at the coherent phase point, even parity, the actual enhanced Weyl stabilizer, and at least one physical \(C\) sign. They do not pay transverse harmonic quantization, its scalar energy correction, a finite-\(k\) eigenfunction, or reconstruction to the distant escape crest.

## What has and has not been decided

The full compulsory projector is not invariant under the first transport, as the covariant defect already proved. Equation (O.15) now proves that a nonzero subspace **is** invariant along the actual rotating well orbit. Thus neither a pointwise positive coefficient nor repeated mixing around this orbit pays an empty-kernel claim. The subsequent [actual shape-kernel theorem](shape-transport-kernel.md) treats the distinct case of nonzero anisotropic radial motion and proves an empty physical leading kernel there.

The orbital result concerns the compulsory kernel of the leading crest vertex, extended by its canonical supercharge definition to the well. It does not assert that the complete third-order vertex is zero at the well, where it is not a resonant transition, or that the same field reaches an escape crest in this transported subspace. Actual transverse shape propagation, higher effective vertices, conjugate paths, global physical reconstruction, and the exact SU(2) spectral-channel amplitudes must still act on the same candidate. No eigenstate, empty interval of point spectrum, or uniform positive point-spectrum bound follows from (O.15).
