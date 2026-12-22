# Clifford structure of the actual dark transport

Date: 2026-11-28. This note identifies the compulsory third-vertex
kernel in the complete triangle fiber, computes its actual first
Cartan coupling, and determines the surviving coherent kernel of that
coupling. The complete compulsory kernel is not invariant, but its
instantaneous off-diagonal map is not injective. No numerical or
spectral test is used.

The actual Hamiltonian input is [the signed transport
source](dark-transport-source.md), (D.1)--(D.12), derived from the
pinned main repository. The leading vertex and its supersymmetry
kernel are [the crest calculation](rotating-well-escape-crest.md),
(C.60)--(C.72). Every fast and Cartan Clifford factor is retained.

## Canonical residual Clifford factor

Write the three oriented cyclic roots as \(a,b,c\), with lengths
also denoted by \(a,b,c>0\), and put \(F=a+b+c\). Their center
differences satisfy
\[
a n_a+b n_b+c n_c=0.
\tag{CT.1}
\]
Work in a noncollinear regular patch with fixed center plane and
stabilizer \(H=\operatorname{Spin}(7)\). Set
\[
V=\mathbf1\oplus\mathbf7,
\qquad U=V\oplus\mathbf8.
\]
Each oriented one-quantum root fiber is the irreducible graded
\(\mathrm{Cl}_8\) module \(U\), of dimension 16: \(V\) is even
and \(\mathbf8\) is odd. Its actual generators are those obtained
from the root supercharge in (D.5)--(D.10). Denote them by
\(q_{r,A}\), with
\[
\{q_{r,A},q_{s,B}\}=2\delta_{rs}\delta_{AB},
\qquad A,B=1,\ldots,8.
\tag{CT.2}
\]
The graded tensor product of three root fibers is therefore the
irreducible complex \(\mathrm{Cl}_{24}\) module, of dimension
\(16^3=4096\), in each circulation. The generator index transforms
as the spinor \(\mathbf8\) of \(H\).

Choose compatible planar spinor frames
\[
\mathbb R^{16}\cong\mathbb R^2\otimes\mathbf8,
\qquad S_r=v_r\otimes I_8,
\qquad S_rS_r^t=\frac{I+\Gamma(n_r)}2.
\]
Here \(v_r\) is a real unit vector in the positive eigenspace of
the two-dimensional real Pauli matrix associated with \(n_r\).
The normalized leading charge coefficient is
\[
\mathsf A=\left(\sqrt{\frac{2a}{F}}v_a,
\sqrt{\frac{2b}{F}}v_b,
\sqrt{\frac{2c}{F}}v_c\right),
\qquad \mathsf A\mathsf A^t=I_2.
\tag{CT.3}
\]
The second equality follows from (CT.1). Thus the full charge map is
\(\mathsf A\otimes I_8\), and its real kernel is
\(\mathbb R h\otimes\mathbf8\), where \(|h|=1\). In particular,
\[
hh^t=I_3-\mathsf A^t\mathsf A,
\qquad
\boxed{h_r^2=\frac{F-2r}{F}}.
\tag{CT.4}
\]
The three lengths obey the strict triangle inequalities, so all these
diagonal entries are positive. The signs of \(h_r\) are fixed by
the chosen half-angle frames and the null-vector equation. They
must not be replaced independently by positive square roots.

Define the residual generators
\[
R_A=\sum_r h_rq_{r,A}.
\tag{CT.5}
\]
They satisfy the normalized eight-generator Clifford relation and
anticommute with all sixteen normalized leading fast charges. Hence
the complete fast fiber factors as a graded Clifford module
\[
\mathcal F_{T,+}^{\mathrm{fast}}
\cong\mathcal S\widehat\otimes U_R,
\qquad \dim\mathcal S=256,
\qquad \chi_H(\mathcal S)=U^2.
\tag{CT.6}
\]
This is the actual charge factorization, not a dimension-based choice
of a subspace.

With the orientation for which the positive residual half is
\(V\), put
\[
\Gamma_R=R_1R_2\cdots R_8,
\qquad
\boxed{P_{\mathcal D}=\frac{I-\Gamma_R}{2}}.
\tag{CT.7}
\]
Changing \(h\) to \(-h\) leaves \(\Gamma_R\) unchanged.
In compatible oriented charge coordinates,
\(\Gamma_R=\Pi_{\mathrm{fast}}\Gamma_{\mathcal S}\).
Indeed the orthogonal change of the three root multiplicities acts
eight times, so its full determinant is \((\det O_3)^8=1\).
The negative residual half is exactly \(\mathbf8\), and (CT.7)
is the same projector as the residual-Casimir formula (C.72).
The reverse circulation gives the corresponding conjugate projector.

## Exact coefficient of the actual Cartan coupling

The signed source calculation gives, for positive circulation,
\[
Y_T=-i\sum_r\frac{(\alpha_r\cdot\theta_C)^tS_rq_r}{\sqrt{2r}},
\qquad
\{\theta_{C,I},\theta_{C,J}\}=\delta_{IJ},
\tag{CT.8}
\]
where
\(\alpha_a+\alpha_b+\alpha_c=0\),
\(|\alpha_r|^2=2\), and
\(\alpha_r\cdot\alpha_s=-1\) for distinct roots.
The eight-dimensional residual coefficient map is
\[
B_R=b\otimes I_8,
\qquad
b=\sum_r\frac{h_r\alpha_r\otimes v_r}{\sqrt{2r}}
\in\mathbb R^2_C\otimes\mathbb R^2.
\tag{CT.9}
\]
Its norm can be evaluated without fixing any half-angle signs.
For \(r\ne s\), (CT.4) gives
\[
h_rh_s=-\frac{2\sqrt{rs}}F\,v_r\cdot v_s,
\qquad
(v_r\cdot v_s)^2=\frac{1+n_r\cdot n_s}{2}.
\]
Therefore
\[
\begin{aligned}
|b|^2
&=\sum_r\frac{h_r^2}{r}
  +\frac2F\sum_{r<s}(v_r\cdot v_s)^2\\
&=\sum_r\frac1r-\frac3F
  +\frac1F\sum_{r<s}n_r\cdot n_s\\
&=\boxed{\frac{a^2+b^2+c^2}{2abc}}\equiv\beta^2>0.
\end{aligned}
\tag{CT.10}
\]
For the last equality use
\(n_a\cdot n_b=(c^2-a^2-b^2)/(2ab)\) and its cyclic
versions. Thus \(B_R^tB_R=\beta^2I_8\): the actual residual
coefficient has rank eight at every such triangle. At the isosceles
crest \(a=b=3c/2\),
\[
\beta^2=\frac{11}{9c},
\qquad
(h_a^2,h_b^2,h_c^2)=\left(\frac14,\frac14,\frac12\right).
\tag{CT.11}
\]

Normalize the active Cartan generators by
\[
\eta_A=\frac{\sqrt2}{\beta}(b\cdot\theta_C)_A.
\]
Then \(\{\eta_A,\eta_B\}=2\delta_{AB}\), and all \(\eta_A\)
anticommute with the fast generators. The part of the actual
Hamiltonian that reverses residual chirality is precisely
\[
\boxed{
Y_R=-\frac{i\beta}{\sqrt2}\sum_A\eta_AR_A
=\frac{i\beta}{\sqrt2}\sum_AR_A\eta_A.
}
\tag{CT.12}
\]
The remaining component of (CT.8) uses leading-charge directions and
commutes with \(\Gamma_R\). Thus
\((1-P_{\mathcal D})Y_TP_{\mathcal D}=Y_RP_{\mathcal D}\).
The reverse circulation has the same kernel and rank after its
actual conjugation. No Cartan generator has been replaced by an
expectation value.

## Coherent half-block kernel

The sixteen generators \(R_A,\eta_A\) have a 256-dimensional
irreducible Clifford module. Introduce
\[
c_A=\frac{R_A+i\eta_A}{2},
\qquad N=\sum_Ac_A^\dagger c_A.
\]
They obey the ordinary fermionic CAR, and
\[
\sum_AiR_A\eta_A=2N-8.
\tag{CT.13}
\]
The full kernel of (CT.12) is therefore
\(\Lambda^4\mathbb C^8\), of dimension 70. Residual chirality
acts as particle-hole conjugation, up to its fixed unitary phase:
it maps the occupation basis indexed by \(S\subset\{1,\ldots,8\}\)
to that indexed by \(S^c\). No four-element subset equals its
complement. Consequently its trace on \(\Lambda^4\mathbb C^8\)
is zero, and each chirality has a 35-dimensional zero space.

It follows that the actual map from the 128-dimensional dark half
to the 128-dimensional bright half has
\[
\boxed{
\dim\ker(Y_R|_{\Gamma_R=-1})=35,
\qquad
\operatorname{rank}(Y_R|_{\Gamma_R=-1})=93.
}
\tag{CT.14}
\]
In particular, rank eight of the linear coefficient \(B_R\) does not
imply injectivity of the many-fermion operator (CT.12).

The kernel also has a precise physical stabilizer representation.
Put \(\Gamma_\eta=\eta_1\cdots\eta_8\). Direct reordering gives
\[
\Gamma_R\Gamma_\eta=(-1)^N.
\tag{CT.15}
\]
At \(N=4\), the negative residual half has negative active-Cartan
chirality. Both halves are \(\mathbf8\) under \(H\), and
\[
\mathbf8\otimes\mathbf8
=\mathbf1\oplus\mathbf7\oplus\mathbf{21}\oplus\mathbf{35},
\qquad
V\otimes V
=2\mathbf1\oplus2\mathbf7\oplus\mathbf{21}\oplus\mathbf{27}.
\]
Equivariance forces the source \(\mathbf{35}\) into the kernel;
(CT.14) shows that it is the entire kernel. In orthogonal highest
weight notation this is \((1,1,1)\). The opposite half's kernel is
\(\mathbf1\oplus\mathbf7\oplus\mathbf{27}\). The odd-total-parity
64-dimensional block has zero kernel.

The remaining Clifford generators form five full \(U\) factors:
two from the leading fast-charge module and three from the Cartan
module perpendicular to the active direction. Thus the full
instantaneous kernel per circulation has character
\[
\boxed{\mathbf{35}\,U^5}.
\tag{CT.16}
\]
This retains the entire original Cartan module. On the unreduced
fiber its dimension is \(35\cdot16^5\); the number is a
consequence of the exact representation, not a spectral test.

The surviving subspace is not removed by ordinary physical parity
or by either compensated conjugation sign. For a constructive
admission, select \(\mathbf{35}\subset\mathbf8\otimes\mathbf8\)
in two spectator factors, use the \(H\)-singlet in each of the
other three, and contract with the kernel \(\mathbf{35}\).
This gives an even \(H\)-singlet. The parent
\(V_{(k,k,0,0)}\) contains its standard \(H\)-singlet, and
conjugation exchanges the two circulation copies. Their symmetric
and antisymmetric combinations give both signs on a generic unequal
regular patch. Disjoint Weyl saturation imposes the physical Weyl
condition there. This argument does not impose an extra stabilizer
condition at the exact isosceles configuration.

## Geometric transport alone also has a common kernel

There is a separate useful check on a possible geometric shortcut.
For planar shape changes, natural normal bosonic frames and spinor
half-angle frames have zero compressed Berry connection, as in
[the pinned planar transport calculation][planar]. Rootwise, the
in-plane normal vector differentiates into the removed longitudinal
direction, and the spinor half-angle derivative maps the active
eigenspace into its orthogonal complement. Frequency and vacuum
derivatives change occupation by two. All have zero fixed-occupation
compression. In this local frame the root generators \(q_{r,A}\)
are constant, while
\(h\in S^2\) changes with shape. The normalized lengths fill an
open part of \(S^2\), by (CT.4).

At a chosen point rotate \(h\) to the third flavor direction.
The two independent off-diagonal variations of residual chirality
are generated, up to nonzero scalar factors, by
\[
F_1=\sum_Aq_{1,A}q_{3,A},
\qquad F_2=\sum_Aq_{2,A}q_{3,A}.
\tag{CT.17}
\]
Their commutator supplies the \(1,2\) flavor rotation. Hence the
common kernel is exactly the invariant subspace for the flavor
\(\operatorname{Spin}(3)\) acting on
\(\mathbb R^3\otimes\mathbb R^8\).

Under its torus the full 4096-dimensional Clifford spinor has
character
\[
16(x+x^{-1})^8.
\]
There are eight rotation planes and eight fixed Majorana directions.
The multiplicity of the trivial Spin(3) representation is the
weight-zero coefficient minus the weight-two coefficient, namely
\[
16\left[\binom84-\binom83\right]=224.
\tag{CT.18}
\]
On this invariant subspace the lift of a flavor π rotation gives
\(\Gamma_1\Gamma_2=I\), so residual chirality
\(\Gamma_3\) equals total fast parity. The supercharacter under
Spin(3) is identically zero because of the eight fixed Majorana
directions. Therefore the 224 invariants divide equally:
\[
\boxed{\dim(\ker F_1\cap\ker F_2\cap\mathcal D)=112}.
\tag{CT.19}
\]

The negative half is the auxiliary Spin(8) representation with
highest weight \((3/2,3/2,3/2,-3/2)\), with the final sign fixed
by the convention in (CT.7). This identification can be proved
without a branching table. Choose the same four isotropic
annihilators in each of the three flavor factors. Their common
vacuum is killed by every flavor rotation and has the stated
Spin(8) highest weight. Its irreducible module has dimension
\(\dim\operatorname{Sym}^3\mathbb C^8-8=112\), exhausting
(CT.19). Under the physical \(H\), the negative half is the
irreducible traceless symmetric cube of its spinor \(\mathbf8\),
of highest weight \((3/2,3/2,3/2)\).

This geometric kernel is physically nonempty as well. Three odd
Cartan \(\mathbf8\) factors contain the same 112, while the fourth
Cartan factor has an even singlet. Pairing the fast and Cartan
112 gives an even \(H\)-singlet. Circulation exchange again admits
both compensated signs on a generic patch. Thus even all planar
shape directions, with actual fast geometric transport alone,
cannot justify an empty physical dark space.

## Coherent admission at the rank-four phase point

The actual rotating orbit in
[the orbit transport calculation](rotating-orbit-transport.md) has
initial configuration plane
\(A=\operatorname{span}(e_1,e_2)\) and orthogonal velocity plane
\(B=\operatorname{span}(f_1,f_2)\), with \(f_1=e_3,f_2=e_4\).
Its pointwise stabilizer is
\[
H=\operatorname{Spin}(7)\quad\hbox{at the configuration},\qquad
K=\operatorname{Spin}(5)\quad\hbox{at the phase point}.
\]
The actual rotating Clifford embedding preserves \(K\). Assigning
its active or spectator subspace an unproved \(H\) action would be
incorrect. The following evaluation theorem instead uses the
actual complete \(H\)-module \(F\) of the triangle fiber before
restricting to the rotating subspace.

Let \(V_k=V_{(k,k,0,0)}\), and take its coherent highest vector
\[
v_k=\bigl[(e_1+if_1)\wedge(e_2+if_2)\bigr]^k.
\tag{CT.20}
\]
The two vectors inside the exterior product are mutually orthogonal
and isotropic for the complex bilinear form. Therefore their
decomposable \(k\)-th Cartan product already belongs to \(V_k\).
The vector \(v_k\) is \(K\)-fixed.

For a finite \(H\)-module \(F\), define
\[
E_k:\operatorname{Hom}_H(V_k,F)\longrightarrow F^K,\qquad
E_k(T)=T(v_k).
\tag{CT.21}
\]
If every integral \(H\)-type \((a,b,0)\) of \(F\) has \(a\le k\),
then
\[
\boxed{E_k\ \hbox{is an isomorphism}.}
\tag{CT.22}
\]
For the complete single-circulation triangle fiber \(F=U^7\), the
condition holds for \(k\ge7\). The same assertion holds for both
circulations together.

Here is an explicit proof, including multiplicities. The exact
successive interlacing rules give
\[
V_k|_H=
\bigoplus_{0\le b\le a\le k}
V_{(a,b,0)}\otimes\mathbb C^{a-b+1}.
\tag{CT.23}
\]
Choose orthogonal isotropic highest vectors
\(z=f_1+ig_1\), \(w=f_2+ig_2\) in the seven-dimensional
\(H\)-space, where \(g_1,g_2\) are orthonormal in the remaining
five-space. If \(\mathcal P_k\) is the equivariant orthogonal
Cartan projection onto \(V_k\), the vectors
\[
T_j=\mathcal P_k\!\left[
(e_1\wedge e_2)^{k-a}
(e_1\wedge z)^{a-b-j}
(e_2\wedge z)^j
(z\wedge w)^b
\right],
\quad j=0,\ldots,a-b,
\tag{CT.24}
\]
are \(H\)-highest vectors of weight \((a,b,0)\).

Rotate \((f_1,f_2)\) by \(t\) inside \(B\), fixing \(A\) and its
five-dimensional orthogonal complement. Pairing \(T_j\) with the
rotated \(v_k\) is unchanged if \(\mathcal P_k\) is removed,
because the latter vector belongs to \(V_k\). The four exterior
pairings are, up to their fixed nonzero phases,
\[
1,\qquad \sin t,\qquad\cos t,\qquad1.
\]
The last equality is the determinant of the two-dimensional
rotation. Consequently these matrix coefficients are nonzero
constants times
\[
(\sin t)^{a-b-j}(\cos t)^j,\quad j=0,\ldots,a-b.
\tag{CT.25}
\]
They are linearly independent: a homogeneous binary polynomial
vanishing on the unit circle vanishes identically. Thus the
vectors (CT.24) form the entire highest-weight multiplicity
space in (CT.23), and the projection of \(v_k\) into each
isotypic summand has full multiplicity Schmidt rank. Equivalently,
\(v_k\) is cyclic under \(H\).

If \(E_k(T)=0\), equivariance and cyclicity imply \(T=0\).
For surjectivity, another exact interlacing calculation gives
\[
\dim V_{(a,b,c)}^K=
\begin{cases}
a-b+1,&c=0\hbox{ and }a,b\hbox{ integral},\\
0,&\hbox{otherwise}.
\end{cases}
\]
Therefore domain and target of (CT.21) have equal dimension
under its stated bound. This proves (CT.22).

The evaluation also has a uniform semiclassical scale. Normalize
\(v_k\) to unit length and use the Hilbert--Schmidt norm on
\(\operatorname{Hom}_H(V_k,F)\). Averaging its orthogonal
intertwiner projection gives the exact identity
\[
E_kE_k^*=
\int_H f(h)^k\,\rho_F(h)\,dh\bigg|_{F^K},
\qquad
f(h)=\frac{\det(I_2+T(h))}{4},
\quad T(h)_{ij}=f_i\cdot h f_j.
\tag{CT.26}
\]
Here \(dh\) is normalized Haar measure. The real compression
\(T(h)\) has operator norm at most one, so
\(0\le f(h)\le1\). Equality \(f(h)=1\) holds precisely when
\(h\) fixes both \(f_i\), namely on \(K\).

The maximum is nondegenerate transverse to \(K\).
Writing the tangent to \(H/K\) as
\[
X=\begin{pmatrix}tJ&-Z^t\\ Z&0\end{pmatrix},
\qquad Z\in\mathbb R^{5\times2},
\]
direct expansion gives
\[
\log f(e^X)=-\frac{t^2+\operatorname{tr}(Z^tZ)}4
 +O(|X|^3).
\tag{CT.27}
\]
The homogeneous space \(H/K\) has dimension eleven. The compact
Laplace expansion, applied to the fixed finite matrix
\(\rho_F(h)|_{F^K}\), consequently yields
\[
\boxed{
E_kE_k^*=C\,k^{-11/2}
\bigl(I_{F^K}+O(k^{-1})\bigr),\qquad C>0.
}
\tag{CT.28}
\]
The constant depends only on the Haar and tangent normalization;
it is common to the whole fixed fiber. Thus after multiplying
evaluation by \(k^{11/4}\), it is uniformly invertible for large
\(k\). A prescribed nonzero \(K\)-singlet is not admitted only
through an exponentially small or vanishing coherent coefficient.

This also resolves the conjugation convention at this phase
point. Let \(g_A\) be a spatial \(\pi\) rotation in \(A\), and
\(g_B\) the corresponding rotation in \(B\). Both send \(v_k\)
to its complex conjugate, while \(g_B\in H\). The ordinary body
action of color conjugation, expressed using \(g_A\) to return
the configuration to its original plane, therefore satisfies
\[
E_k(\mathcal C_{\rm body}T)
=C_F\,U_F(g_Ag_B)\,E_k(T).
\tag{CT.29}
\]
The maps \(U_F\) here are the actual spatial maps between the
corresponding fast fibers; their composition with \(C_F\)
returns to the original fiber. Equation (CT.29) follows directly
by replacing \(T(g_A^{-1}v_k)\) by \(U_F(g_B)T(v_k)\).
On the integer parent representation there is no ambiguity from
the central spin lift. The phase-point compensation is the
rotation by \(\pi\) in both planes, not a rotation in \(A\)
alone. Its spin lift squares to \(+1\).

Along the actual rank-four orbit \(g(t)\),
\[
g(t)v_k=e^{-2ik\omega t}v_k.
\tag{CT.30}
\]
An associated fixed-\(V_k\) angular field with initial coherent
value \(v\) consequently has co-moving value
\(e^{2ik\omega t}v\). After this explicit parent angular phase
is factored out, the coefficient is constant. The phase is
single-valued over \(2\pi/\omega\), and the full spatial spin
lift is also \(+1\), since the orbit rotates two orthogonal
planes by \(2\pi\).

Equations (CT.22), (CT.28), and (CT.29) pay the actual fixed-type
coherent projection and the \(C\) action at the ordered phase
point. The finite stabilizer at the exact equilateral orbit
requires the additional argument below. These evaluation results
do not impose a transverse normal-mode quantization condition,
fix a scalar energy correction, or solve the off-orbit and
core-to-channel matching problem.

## Equilateral finite stabilizer

Use the exact actual-orbit decomposition proved in
[the rotating dark-kernel calculation](rotating-orbit-dark-kernel.md):
the residual Krylov space is four real flavors of the physical
eight-dimensional \(K\)-spinor, the maximal negative-chirality
invariant space is the auxiliary \(\mathbf{294}\), and the
remaining 24 Clifford generators have frequencies
\[
0\quad(8\text{ real dimensions}),\qquad
\omega,\ \omega/2
\quad(8\text{ real dimensions each}).
\tag{CT.31}
\]
This paragraph uses that exact actual-matrix result; it does
not infer the decomposition from a freely chosen invariant
coupling.

The \(K=\operatorname{Spin}(5)\) action on each real
eight-dimensional generator factor is quaternionic. Its
commutant is \(\operatorname{Sp}(1)\). For four such active
flavors the negative invariant \(\mathbf{294}\), restricted
to \(K\times\operatorname{Sp}(1)\), is
\[
\mathbf{14}\boxtimes\mathbf1
\ \oplus\ 
\mathbf{35}_{(2,1)}\boxtimes\mathbf3
\ \oplus\
\mathbf{35}_{(2,2)}\boxtimes\mathbf5.
\tag{CT.32}
\]
In particular its \(\mathbf{14}=V_{(2,0)}\) is a
commutant singlet. This branching follows directly from the
harmonic symmetric fourth power of the spinor
\(\mathbf4\boxtimes\mathbf2\). Indeed Cauchy decomposition
of \(\operatorname{Sym}^4(\mathbf4\otimes\mathbf2)\) gives
Schur types \((4),(3,1),(2,2)\); under \(\operatorname{Sp}(2)\)
their dimensions decompose as \(35\), \(35+10\), and
\(14+5+1\). Removing the quadratic trace subtracts
\((10\boxtimes3)\oplus((5+1)\boxtimes1)\), leaving (CT.32).

Each nonzero-frequency spectator factor has four complex
creation operators in the actual \(K\)-spinor \(\mathbf4\).
This is forced by the quaternionic commutant, not by its
frequency count alone. Its Fock degrees have representations
\[
\Lambda^j\mathbf4
=\mathbf1,\ \mathbf4,\ \mathbf1+\mathbf5,\ \mathbf4,\ \mathbf1.
\]
The zero-generator condition is
\[
\omega(N_1-2)+\frac{\omega}{2}(N_2-2)=0,
\]
so the possible degrees are \((1,4),(2,2),(3,0)\).
For the witness below use only \((N_1,N_2)=(2,2)\), and
choose
\(\mathbf{14}\subset\mathbf5\otimes\mathbf5\) in that
even sector. Contract it with the active \(\mathbf{14}\)
in (CT.32).

The eight zero-frequency generators leave a Clifford module
whose even \(K\)-singlets form a commutant triplet:
\[
U_0|_{K\times\operatorname{Sp}(1)}
 =
(\mathbf5\boxtimes\mathbf1
 \mathbf1\boxtimes\mathbf3)_{\rm even}
\ \oplus\
(\mathbf4\boxtimes\mathbf2)_{\rm odd}.
\tag{CT.33}
\]
The contraction just described therefore gives a
three-dimensional, even \(K\)-singlet subspace inside the
actual zero-generator dark space, in each circulation.

Now retain the finite stabilizer. A color Weyl permutation
acts orthogonally on the two Cartan/Jacobi coordinates.
Compensate it by the inverse of that same \(O(2)\) matrix
on both the position plane \(A\) and the velocity plane
\(B\), and by the identity on the remaining five-space.
The compensated transformation fixes the complete phase
point and commutes with its actual generator. On (CT.20)
it acts by
\[
v_k\longmapsto\det(M)^k v_k.
\tag{CT.34}
\]
Consequently a three-cycle requires the trivial character,
and a transposition requires the sign \((-1)^k\).

It is necessary to check the actual three-cycle phase on
the witness, including any Clifford-vacuum scalar. That
phase can be paid without assigning it by convention.
Let \(L\) be the complete leading-supercharge coefficient
from (R.14) of the actual transport note. It has full
rank, and
\[
ML^t=-\omega L^tT.
\]
The spatial spinor generator \(T\) has an eight-dimensional
kernel, and (CT.31) gives \(\dim\ker M=8\). Hence, equivariantly
under the compensated phase-point stabilizer,
\[
\ker M=L^t\ker T.
\tag{CT.35}
\]
Gauge invariance of the actual supercharge fixes this
equivariance; an arbitrary basis identification is unnecessary.

On the spatial four-plane, write
the complex coordinates as \((x_1+ix_3,x_2+ix_4)\).
The orbit is the central \(U(1)\) rotation, while a Weyl
three-cycle is the real determinant-one \(2\times2\)
rotation by \(2\pi/3\) inside \(SU(2)\). In the two
chiral spinors of \(\operatorname{Spin}(4)\), the
central orbit generator acts on one chirality and its
kernel is the other. The latter carries the fundamental
of this \(SU(2)\). Thus the actual three-cycle on the
zero-frequency generators in (CT.35) has eigenvalues
\(\zeta,\zeta^{-1}\) on its quaternionic multiplicity,
where \(\zeta=e^{2\pi i/3}\).
The triplet in (CT.33) therefore has relative characters
\[
1,\quad\zeta,\quad\zeta^2.
\tag{CT.36}
\]

For completeness the remaining factors cannot invalidate
this assertion by a scalar phase. The compensated
three-cycle preserves the residual plane and commutes
with \(M\), so it acts by the same commutant
\(\operatorname{Sp}(1)\) transformation in all four
active Krylov frames. Their active \(\mathbf{14}\)
has only a scalar action by (CT.32). Each distinct
nonzero-frequency complex spectator space is an
irreducible \(K\)-spinor, so its three-cycle action
is scalar; the chosen \((2,2)\) sector has only a
scalar action as well. The actual operator on the
three-dimensional witness is consequently
\(\alpha\operatorname{diag}(1,\zeta,\zeta^2)\).

The cube of the actual compensated three-cycle is the
identity on this even physical fiber: the color
three-cycle cubes to the identity, and the compensating
spatial transformation then rotates both planes by
\(2\pi\), whose spin lift is \(+1\). Therefore
\(\alpha^3=1\). The three actual characters are
still exactly all three characters of \(C_3\),
whatever the vacuum scalar is. The witness has a
nonzero three-cycle-invariant vector.

A compensated odd Weyl element exchanges the two
circulation sectors. Pair the invariant vector in
one with its image in the other. These orthogonal
vectors form the induced two-dimensional module
\[
\operatorname{Ind}_{C_3}^{S_3}\mathbf1
=\mathbf1\oplus\operatorname{sgn}.
\tag{CT.37}
\]
Both summands are nonzero, so the character required by
(CT.34) survives for either parity of \(k\).
The projection remains inside the actual zero-generator
dark subspace and retains even total fermion parity.

Compensated color conjugation commutes with this Weyl
projection and with the actual generator. Accordingly
the resulting nonzero physical witness has a nonzero
component in at least one \(C\) sector. This argument
does not assign its \(C\) sign or assert both signs
for each fixed \(k\). The finite-dimensional fast
operators do not depend on \(k\); fixing its parity
therefore gives a fixed nonempty \(C\) sector along
an unbounded sequence of parent types. This is a
physical admission and periodic first-transport
statement on the actual orbit, not an embedded
eigenstate or a global matching theorem.

## Scope of the result

Equation (CT.12) proves that the compulsory leading-vertex kernel
is not preserved as a whole by the actual first internal
Hamiltonian. Equation (CT.14) also proves that this failure of
invariance is not a pointwise injectivity theorem: coherent
nonzero dark data remain, with the exact character (CT.16).

The base derivative is combined with this Hamiltonian in
[the covariant band calculation](dark-band-transport.md).
The [actual rotating orbit](rotating-orbit-dark-kernel.md)
retains a nonzero physical parallel dark subspace; the subsequent
[actual shape-trajectory theorem](shape-transport-kernel.md)
proves an empty physical leading kernel for sufficiently small
nonzero anisotropic radial velocity. Neither local transport
result is an exact core field satisfying the global matching
equations. The required common outgoing kernel for that same
matched field remains the target.

[planar]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/planar-double-pair-transport.md
