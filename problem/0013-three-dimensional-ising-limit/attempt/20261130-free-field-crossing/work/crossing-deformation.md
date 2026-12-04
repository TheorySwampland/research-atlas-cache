# Product compression and the cost of changing both crossed cuts

Abstract energies use ground energy \(1/2\); the finite example explicitly uses integer energy units.

## Result

The fixed-particle-number product-block argument is correct. With the creation Gram fixed, it gives a leading-entropy approximate-rank obstruction for arbitrary \(Z\), without positivity. Partial transpose is used only as a Frobenius-norm isometry after product compression; no operator-norm isometry is assumed.

Changing both cuts instead gives a quantitative lower bound on the change of the creation Gram. A finite example below shows that simultaneous modification can reduce the crossed native rank while preserving positivity, the creation rank, and homogeneous physical energy transport.

## Product-block lemma

Let \(\mathcal K=\mathcal K_{\rm ext}\otimes\mathcal K_{\rm phys}\), and let \(\Gamma\) be transpose on the external factor in its occupation basis. Suppose
\[
P=P_{\rm ext}\otimes P_{\rm phys},\quad P_{\rm ext}^{\mathsf T}=P_{\rm ext},
\quad M=\operatorname{rank}P,\quad PGP\ge gP,\quad g>0.
\]
For arbitrary \(Z\), write \(r_P=\operatorname{rank}(PZP)\). Singular-value approximation gives
\[
\|P(G-Z)P\|_F\ge g\sqrt{M-r_P}. \tag{1}
\]
All \(M\) singular values of \(PGP|_{\operatorname{ran}P}\) are at least \(g\). Also
\[
\Gamma(PXP)=P\Gamma(X)P,\qquad
\|\Gamma(PXP)\|_F=\|PXP\|_F. \tag{2}
\]
Hence
\[
\|\Gamma(G-Z)\|_{\rm op}\le\eta
\quad\Longrightarrow\quad
\boxed{\operatorname{rank}Z\ge M(1-\eta^2/g^2).} \tag{3}
\]
The informative regime is \(\eta<g\). Neither Hermiticity nor positivity of \(Z\) is required.

The stronger exact conclusion \(\operatorname{rank}Z\ge M\) is false, even with \(P=I\): on \(\mathbb C^m\otimes\mathbb C^m\), take \(G=I\) and \(Z=I-|\Phi\rangle\langle\Phi|\) for a normalized maximally entangled vector. Then \(0\le Z\le G\), rank drops by one, but \(\|\Gamma(G-Z)\|_{\rm op}=1/m<1\). A constant rank fraction is enough for the entropy argument.

## Free-field witness

On \(U_h\otimes W_E\), set
\[
Q=\sum_i b_i a_i,\qquad R=e^Q-I,\qquad G=R^\dagger R.
\]
Choose integers \(\sigma,\tau\ge1\) and an external total particle number \(p\), and let
\[
P_{\rm ext}=\mathbf1_{\{e_{\rm ext}=h,\ N_{\rm ext}=p,\ n_{0,\rm ext}\ge\sigma\}},
\qquad
P_{\rm phys}=\mathbf1_{\{e_{\rm phys}\le E,\ n_{0,\rm phys}\ge\tau\}}. \tag{4}
\]
These projectors are occupation diagonal. No physical particle-number restriction is needed.

For \(v\in\operatorname{ran}P\), the terms \(Q^qv\) have distinct external particle numbers \(p-q\), so
\[
\|Rv\|^2=\sum_{q\ge1}\frac{\|Q^qv\|^2}{(q!)^2}\ge\|Qv\|^2. \tag{5}
\]
The different energy-shell terms \(Q_\omega v\) have distinct external energies \(h-\omega\). The unique ground mode therefore yields
\[
\|Qv\|^2\ge\|b_0a_0v\|^2
=\langle v,n_{0,\rm ext}n_{0,\rm phys}v\rangle
\ge\sigma\tau\|v\|^2. \tag{6}
\]
Thus \(PGP\ge gP\) with \(g=\sigma\tau\). Retaining every all-ground
contraction gives the stronger value
\(g=\binom{\sigma+\tau}{\sigma}-1\), proved in
[energy-shell-rank.md](energy-shell-rank.md). Every tradeoff below
applies to either valid gap; the first-contraction bound suffices
for the fixed-threshold entropy estimate.

Write \(n=2h\in\mathbb N\), assuming \(n\ge\sigma\) and \(E\ge\tau/2\). Subtracting ground quanta gives
\[
\sum_{p=\sigma}^{n}\dim P_{\rm ext}=d(h-\sigma/2),
\qquad
\dim P_{\rm phys}=D(E-\tau/2).
\]
For at least one \(p\),
\[
\boxed{M\ge\frac{d(h-\sigma/2)D(E-\tau/2)}{2h-\sigma+1}.} \tag{7}
\]
For fixed \(\sigma,\tau\) and comparable large \(h,E\), the Fock asymptotics established in the attempt imply
\[
\log M=c_3(h^{2/3}+E^{2/3})+o(h^{2/3}+E^{2/3}),
\qquad c_3=3(\zeta(3)/2)^{1/3}. \tag{8}
\]
Small positive eigenvalues of the unrestricted variable-particle-number Gram do not bypass this product block: one fixed-\(p\) block already has full leading entropy and a uniform spectral floor.

## Simultaneous-cut tradeoff

Let
\[
I=A-\Gamma G,\qquad A=C^\dagger C,
\]
and suppose
\[
A'-\Gamma Z=I+H,\qquad\|H\|_{\rm op}\le\eta. \tag{9}
\]
Set \(\delta A=A'-A\), \(r=\operatorname{rank}Z\), \(s=\operatorname{rank}A'\), and \(s_0=\operatorname{rank}A\). Subtracting the identities gives
\[
\Gamma(G-Z)=H-\delta A. \tag{10}
\]
Equations (1), (2), and (10) imply
\[
g\sqrt{M-r_P}\le\eta\sqrt M+\|P\delta AP\|_F.
\]
In particular, with \(x_+=\max(x,0)\),
\[
\boxed{\|P\delta AP\|_F\ge
\left[g\sqrt{(M-r)_+}-\eta\sqrt M\right]_+.} \tag{11}
\]
Using \(r_P\) instead of \(r\) strengthens this bound.

Put \(s_\delta=\operatorname{rank}(P\delta AP)\). Since
\[
s_\delta\le\min(M,s+s_0),\qquad
\|P\delta AP\|_F\le\sqrt{s_\delta}\|\delta A\|_{\rm op},
\]
we obtain
\[
\boxed{\|\delta A\|_{\rm op}\ge
\frac{\left[g\sqrt{(M-r)_+}-\eta\sqrt M\right]_+}
{\sqrt{\min(M,s+s_0)}}.} \tag{12}
\]
The actual \(\sqrt{s_\delta}\) can replace the denominator when positive. If \(s_\delta=0\) and the numerator is positive, the proposed identity is impossible. Equivalently, if \(\|\delta A\|_{\rm op}\le K\),
\[
\boxed{r\ge M-
\frac{\left(\eta\sqrt M+K\sqrt{\min(M,s+s_0)}\right)^2}{g^2}.} \tag{13}
\]
These bounds do not assume positivity of the modified cuts.

In the free-field setting, \(s_0\le D(E+h)\). Fix the thresholds
\(\sigma,\tau\) and an error bound \(\eta<g\). If
\[
r,s\le\operatorname{poly}(h+E)D(E+h),\qquad \eta<g,
\]
define
\[
\Delta(h,E)=c_3\left(h^{2/3}+E^{2/3}-(h+E)^{2/3}\right).
\]
Then
\[
\boxed{\log\|A'-A\|_{\rm op}
\ge\tfrac12\Delta(h,E)+o(h^{2/3}+E^{2/3}).} \tag{14}
\]
The entropy gap is positive and of full entropy order when \(h,E\) are comparable. This is a norm tradeoff, not a prohibition on large deformations.

On balanced shells, the binomial product gap gives a stronger
consequence. If \(h=E=L\), \(\|H_L\|_{\rm op}\) stays bounded and
\(\operatorname{rank}Z_L\le\operatorname{poly}(L)D(2L)\), then
\[
\|\delta A_L\|_{\rm op}
\ge\|\Gamma(G_{L,L}-Z_L)\|_{\rm op}-\|H_L\|_{\rm op}.
\]
The exponential-error theorem in
[energy-shell-rank.md](energy-shell-rank.md) therefore gives
\[
\boxed{\liminf_{L\to\infty}\frac1L\log\|A'_L-A_L\|_{\rm op}
\ge4\left(1-\frac1{\sqrt2}\right)\log2.}               \tag{14a}
\]
This conclusion does not require a rank bound on \(A'_L\), nor
positivity of the proposed matrices. The more general rank-dependent
Frobenius tradeoff above remains useful away from balanced shells.

The norm in (14) is the norm of the creation Gram measured against the central identity in the orthonormal Fock metric. It is not a lower bound of the same size on a physical output weight. If \(A'=C^\dagger WC\), then
\[
\delta A=C^\dagger(W-I)C,\qquad
\|\delta A\|_{\rm op}\le\|C\|_{\rm op}^2\|W-I\|_{\rm op}.
\]
The original creation norm can amplify a bounded or small change of \(W\).
Neither (14) nor (14a) implies that \(W-I\) itself must be large.

## Universal trace consistency

Let \(d=\dim\mathcal K\). Trace preservation of \(\Gamma\), together with \(|\operatorname{Tr}X|\le\operatorname{rank}(X)\|X\|_{\rm op}\), gives
\[
\boxed{s\|A'\|_{\rm op}+r\|Z\|_{\rm op}\ge(1-\eta)d.} \tag{15}
\]
This holds for arbitrary complex matrices. If \(A',Z\ge0\), then
\[
\boxed{s\|A'\|_{\rm op}\ge(1-\eta)d+\operatorname{Tr}Z
\ge(1-\eta)d.} \tag{16}
\]
For a fixed \(\eta<1\), two ranks bounded by \(\operatorname{poly}(h+E)D(E+h)\) force at least one native Gram norm to have logarithm at least \(\Delta(h,E)+o(h^{2/3}+E^{2/3})\). In the positive case the creation Gram itself incurs that cost. This is a bound on the modified Gram, not just its difference from an already large original Gram.

## Common positive subtraction and a homogeneous rigidity lemma

Starting from \(I=A-\Gamma G\), every Hermitian subtraction \(D\) formally gives
\[
I=(A-D)-\Gamma(G-\Gamma D). \tag{17}
\]
To retain positive native Grams, require
\[
0\le D\le A,\qquad G-\Gamma D\ge0.
\]
If also \(\Gamma D\ge0\), both native Grams decrease in the positive-semidefinite order. The finite example below has this stronger property. Requiring positivity of the two resulting Grams is already rigid for the complete homogeneous bosonic family.

**Homogeneous rigidity lemma.** Let \(m\ge2\), \(p,k\ge1\), and work on
\[
\mathcal K=\operatorname{Sym}^p\mathbb C^m\otimes
\operatorname{Sym}^k\mathbb C^m.
\]
For the usual creation Gram
\[
A=\binom{p+k}{p}P_{\rm sym},\qquad G=\Gamma A-I\ge0,
\]
where \(P_{\rm sym}\) projects onto the embedded
\(\operatorname{Sym}^{p+k}\mathbb C^m\), the conditions
\[
0\le D\le A,\qquad G-\Gamma D\ge0
\]
force \(D=0\). The additional assumption \(\Gamma D\ge0\) is unnecessary.

To prove this, choose orthogonal unit vectors \(x,y\in\mathbb C^m\), and put
\[
v=\bar x^{\otimes p}\otimes y^{\otimes k},
\qquad
w=x^{\otimes p}\otimes y^{\otimes k}.
\]
The contraction \(\Delta=\sum_i\partial_{x_i}\partial_{y_i}\) annihilates \(v\), because its scalar contraction is \(\langle x,y\rangle=0\). The complete homogeneous Gram has \(\ker G=\ker\Delta\); equivalently, every proper-contraction term in its positive sum vanishes on \(v\). Therefore
\[
0\le\langle v,(G-\Gamma D)v\rangle
=-\langle w,Dw\rangle\le0.
\]
The middle identity is the product-vector matrix-element identity for partial transpose. Positivity of \(D\) now implies \(Dw=0\).

Since \(D\le A\), its support lies in \(\operatorname{ran}P_{\rm sym}\), so it also annihilates \(P_{\rm sym}w\). Fix \(x=e_1,y=e_2\). This symmetrized vector is nonzero, and all its \(U(m)\) translates arise from orthogonal pairs and are annihilated by \(D\). The span of its orbit is a nonzero invariant subspace of the irreducible representation \(\operatorname{Sym}^{p+k}\mathbb C^m\); hence it is the entire support space. Thus \(D=0\).

The finite energy-shell example does not use the full external homogeneous family \(\operatorname{Sym}^p\mathbb C^m\). It uses an energy antichain containing different degrees, whose fixed-degree portions are themselves restricted by mode energies. The coherent-product orbit used in the lemma is not contained in that external space. Consequently the rigidity lemma does not prohibit the common positive subtraction constructed below. The distinction is the complete homogeneous family, rather than fixed particle number alone.

For \(m=2,p=k=1\), three exact orthogonal pairs already exhibit the spanning step:
\[
(x,y)=(e_1,e_2),\quad
\left(\frac{e_1+e_2}{\sqrt2},\frac{e_1-e_2}{\sqrt2}\right),\quad
\left(\frac{e_1+i e_2}{\sqrt2},\frac{e_1-i e_2}{\sqrt2}\right).
\]
Their symmetrized products are nonzero multiples of
\[
e_1e_2,\qquad e_1^2-e_2^2,\qquad e_1^2+e_2^2,
\]
and span the three-dimensional symmetric square. The verifier checks these three fixtures exactly, including the kernel and partial-transpose product identities.

## Finite positive escape with energy transport

Use integer mode energies \(1,3,\ldots,3\), with one ground mode and \(m\) excited modes, and set external energy and physical cutoff both to four. The ordinary three-dimensional scalar at this cutoff has \(m=3\).

The external basis is
\[
\alpha_0=(4,0,\ldots,0),\qquad \alpha_i=(1,e_i),\quad1\le i\le m.
\]
The physical basis consists of pure ground occupations \(k=0,\ldots,4\), excited single particles, and ground-plus-excited occupations \(u_i=(1,e_i)\). Therefore
\[
d=(m+1)(2m+5),\qquad M=m(m+4)
\]
for the fixed-\(p=2\), ground-occupied product witness.

Define
\[
K=\operatorname{span}\{e_{\alpha_i}\otimes|u_j\rangle:1\le i,j\le m\},
\qquad
L_k=\operatorname{span}\{e_{\alpha_i}\otimes|k\rangle:1\le i\le m\}.
\]
On \(K\cong\mathbb C^m\otimes\mathbb C^m\), let \(F\) be the swap and \(\Omega=\sum_i e_i\otimes e_i\), unnormalized. Set
\[
\delta A|_K=-(I+F),\qquad
\delta A|_{L_1}=-I,\qquad
\delta A|_{L_2}=-2I, \tag{18}
\]
with zero on the orthogonal complement, and put
\[
A'=A+\delta A,\qquad Z=G+\Gamma\delta A. \tag{19}
\]
The crossed identity remains exact. This is the common positive subtraction above with \(D=-\delta A\). On \(K\),
\[
\Gamma\delta A=-(I+|\Omega\rangle\langle\Omega|),
\]
and the negative diagonal terms on \(L_1,L_2\) are unchanged by partial transpose.

### Explicit creation factor

There is a positive, energy-preserving diagonal physical output operator \(T\) with \(A'=C^\dagger T^2C\). Its only nontrivial output multipliers are

| Output occupation | Multiplier \(T\) |
|---|---:|
| Two ground quanta and two excited quanta | \(1/\sqrt2\) |
| Two ground quanta and one excited quantum | \(1/\sqrt2\) |
| Three ground quanta and one excited quantum | \(1/\sqrt3\) |

The first row allows repeated excited modes. All other multipliers are one. Consequently \(0\le A'\le A\), and \(C'=TC\) still maps every physical input shell \(H_e\) into the physical output shell \(H_{4+e}\). Every creation rank by input energy stays unchanged, since \(T\) is strictly positive on the output space. For \(W=T^2\), its spectrum lies in \([1/3,1]\) and \(\|W-I\|_{\rm op}=2/3\).

This is a state-dependent filter of the physical output. These are not the original normalized CCR monomials. The example does not contradict the fixed-creation obstruction for that unmodified family.

### Native positivity and rank

Originally \(G|_K=I+2|\Omega\rangle\langle\Omega|\). The \(m^2-1\) directions in \(K\cap\Omega^\perp\) are invariant unit-eigenvalue directions and are removed by (19). The only coupling of \(K\) to its complement is between \(\Omega/\sqrt m\) and \(e_{\alpha_0}\otimes|4\rangle\). Its block changes from
\[
\begin{pmatrix}1+2m&5\sqrt m\\5\sqrt m&69\end{pmatrix}
\quad\text{to}\quad
\begin{pmatrix}m&5\sqrt m\\5\sqrt m&69\end{pmatrix}. \tag{20}
\]
The new determinant is \(44m>0\), so the block stays positive definite. The invariant blocks \(L_1,L_2\) are removed completely; all other blocks are unchanged. Hence
\[
0\le Z\le G,\quad
\operatorname{rank}G=m^2+5m+5,\quad
\boxed{\operatorname{rank}Z=3m+6.} \tag{21}
\]
The remaining quantities are
\[
\begin{aligned}
\operatorname{rank}A&=\operatorname{rank}A'=(m+1)(m+5),\\
\operatorname{rank}(PZP)&=2m+1,\\
\operatorname{rank}\delta A&=m(m+5)/2,\\
\|\delta A\|_{\rm op}&=2,\\
\|\delta A\|_F^2&=2m^2+7m.
\end{aligned} \tag{22}
\]

For clarity, the original native ranks by integer physical input energy \(e=0,1,2,3,4\) are
\[
0,\quad m+1,\quad m+1,\quad m+2,\quad (m+1)^2.
\]
The modifications remove \(m\) directions at each of energies one and two, and \(m^2-1\) directions at energy four. The creation ranks by energy are
\[
m+1,\quad m+1,\quad m+1,\quad 1+m+\frac{m(m+1)}2,\quad
1+m+\frac{m(m+1)}2,
\]
and none changes.

For the actual three-dimensional case \(m=3\):

| Integer physical input energy | Original and modified creation rank | Full three-dimensional output-shell dimension | Modified native rank |
|---:|---:|---:|---:|
| 0 | 4 | 4 | 0 |
| 1 | 4 | 9 | 1 |
| 2 | 4 | 15 | 1 |
| 3 | 10 | 22 | 5 |
| 4 | 10 | 37 | 8 |

Thus \(d=44\), \(M=21\), the creation rank stays 32, and the native rank decreases from 29 to 15, below \(M\), with zero central error. Also \(\operatorname{rank}(PZP)=7\), \(\operatorname{rank}\delta A=12\), and \(\|\delta A\|_F^2=39\). The escape bounds are respected.

Because \(0\le Z\le R^\dagger R\), a contraction on the original residual-output space can also realize the modified second cut. If \(R^+\) is the Moore--Penrose inverse, set
\[
S=\left((R^+)^\dagger ZR^+\right)^{1/2}.
\]
Then \(0\le S\le I\) and \(R^\dagger S^\dagger SR=Z\). It can preserve the output grading \(e_{\rm phys,out}-e_{\rm ext,out}\), since \(R\) intertwines that grading with \(e_{\rm phys,in}-4\) and \(Z\) preserves physical input energy. It need not preserve every residual external energy separately. This is a positive-Gram factorization, not a new oscillator Wick formula.

Varying \(m\) gives a formal family with a reduction from quadratic to linear native rank. It is not the fixed-three-dimensional high-energy limit. Its creation rank remains a constant fraction of the central dimension, so it does not satisfy the two cheap-rank hypotheses of (14).

### Tensor powers

For an exact positive identity \(I=A'-\Gamma Z\) on dimension \(d\), taking first cut \((A')^{\otimes q}\) uniquely forces
\[
Z_q=(I+Z)^{\otimes q}-I.
\]
If \(r=\operatorname{rank}Z>0\), positivity implies
\[
\boxed{\operatorname{rank}Z_q=d^q-(d-r)^q.} \tag{23}
\]
For the \(m=3\) fixture this is \(44^q-29^q\), with full leading exponent \(q\log44\), even though the creation rank is \(32^q\). Direct tensor powers do not amplify the finite native rank advantage into a leading-entropy saving.

## Verification and remaining target

The [verifier](../script/verify_crossing_deformation.py) constructs normalized occupation-basis matrices directly. It checks the exact crossed identity, product compression, the fixed-particle-number sum of squares, positivity and domination of both modified Grams, every rank, the explicit physical output filter, energy-block transport, and deformation norms. Its final run passed all assertions, including 411 exact principal-minor checks and the three exact orthogonal-pair fixtures for homogeneous rigidity. The record is [crossing-deformation-verification.json](../output/crossing-deformation-verification.json).

The finite example demonstrates genuine freedom in the optimization
\[
A_W=C^\dagger WC,\qquad G_W=\Gamma(A_W)-I\ge0
\]
with energy-diagonal physical output weights \(W\). The subsequent
[alternating-input theorem](antisymmetric-crossing.md) rules out the
shifted physical rank target for this entire reweighting class.
The [shifted-shell bound](shifted-rank.md) and
[exact high-energy construction](marker-deletion.md) quantify the
surviving rank fraction and the attainable absolute savings.
