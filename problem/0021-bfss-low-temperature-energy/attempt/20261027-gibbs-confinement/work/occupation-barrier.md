# Fermion occupation barrier

## Result

The earlier result controlled a single completely filled or empty adjoint fermion species, initially by a polynomial bound on its actual Gibbs weight. This continuation controls an entire near-empty and near-filled band and obtains exponential suppression. The mechanism is finite bandwidth in occupation number, not small dimension or an assumed factorization of the Gibbs state.

Use the original center-of-mass-removed BFSS Hamiltonian, its complete singlet space, the prescribed coupling, and the unchanged positive scalar mass. Put
\[
d=N^2-1,\qquad W=\frac N2|X|^2,\qquad
H=H_{N,m}=T+V+F+m^2W,
\qquad g=\frac{27}{16}e^{-6}.
\tag{1}
\]
Choose a complex adjoint species from unit real spinors \(u,v\) with
\(\Gamma^9u=u\) and \(\Gamma^9v=-v\). Let \(n\) be its occupation number, and define
\[
P_k^-=\mathbf1_{\{n\le k\}},\qquad
P_k^+=\mathbf1_{\{d-n\le k\}}.
\tag{2}
\]
Both are constant fermion projections preserving the exact singlet constraint. Neither commutes with the full Hamiltonian in general.

**Eigenstate theorem.** For \(0<m\le1\), set
\[
K_{N,m}=\left\lfloor\frac{g m^2N^2}{4096}\right\rfloor.
\tag{3}
\]
Every normalized physical eigenvector with \(E\le gN^2/2\) satisfies
\[
\boxed{\|P_{K_{N,m}}^-\psi_E\|^2\le4^{-K_{N,m}},\qquad
\|P_{K_{N,m}}^+\psi_E\|^2\le4^{-K_{N,m}}.}
\tag{4}
\]
The theorem is trivial when \(K_{N,m}=0\), and exponentially strong in \(N^2\) at each fixed positive mass. Its very small numerical band fraction is only a sufficient, nonoptimized constant.

Eight mutually orthogonal positive/negative spinor pairs can be chosen simultaneously. Consequently, the union of all sixteen near-empty and near-filled bands has eigenstate probability at most \(16\,4^{-K_{N,m}}\). This includes far more than the completely filled witness, but not the whole algebraic restriction kernel.

The eigenstate statement uses only the operator estimates proved below and in the preceding batch. The actual thermal consequence in the final section additionally adopts the explicitly identified source heat upper bound and dilute-block pressure lower bound.

## Provenance and ambient reference operator

The preceding batch, published as [a04c5fa](https://github.com/TheorySwampland/research-atlas-cache/commit/a04c5fa0f083d9b6d4fc67241b924589ee3d0a31), supplies:

- [Balanced spin compression](balanced-spin-compression.md): the empty/full compression identity, its gamma/Jacobi calculation, and the partial-color Hilbert–Schmidt contraction.
- [Bosonic compression gap](bosonic-compression-gap.md): the explicit full-scalar estimate \(H_{\rm bos}=T+V\succeq18e^{-6}(N^2-1)\).
- [Low-temperature extreme weight](low-temperature-extreme-weight.md): the inherited heat and dilute-block inputs, with their rank-first quantifiers.

A necessary distinction in the new argument is that the retained fourteen-real-fermion operator must be controlled on its **ambient** space, not only on retained singlets. A state with a few particles of the selected species can have a charged retained factor.

This extension follows from the same core calculation, rather than an extra screening assumption. The source [operator audit](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/operator-audit.md#positivity) proves the spin-traced identity
\[
\frac1{16}\sum_{\alpha=1}^{16}Q_\alpha^2=H_{N,0}
\tag{5}
\]
before imposing Gauss' law. Equivalently, the gauge term in the supersymmetry algebra vanishes under the spinor trace because \(\operatorname{tr}\Gamma^I=0\). The normalization agrees with [Lin–Zheng, arXiv:2410.14647v2, equations (3)–(5)](https://arxiv.org/html/2410.14647v2#S1.SS1); no result about planar factorization from that paper is used.

Compress (5) onto the vacuum of the selected species, allowing arbitrary retained vectors. The selected-species scalar Yukawa expectation vanishes by \(f^{aca}=0\). The imaginary vacuum covariance multiplies only \([D_{\alpha u}^a,D_{\alpha v}^a]=0\), since \([p_I^a,f_{abc}x_J^bx_K^c]=0\). The remaining deleted square equals \(H_{\rm bos}/8\): its kinetic and quartic contractions give that fraction, its four-form term vanishes by trace invariance and Jacobi, and its kinetic–potential contraction vanishes because
\[
\operatorname{tr}(P_{\rm sp}\Gamma^I)=0,\qquad
P_{\rm sp}=uu^{\mathsf T}+vv^{\mathsf T}.
\]
These cancellations are algebraic and do not use the singlet condition. Thus, on the ambient retained module,
\[
\widetilde G
=H_{\rm bos}+F_{RR}+m^2W
=\frac1{16}\sum_\alpha(Q_\alpha^{\rm ret})^2
+\frac18H_{\rm bos}+m^2W.
\tag{6}
\]
Tensor \(\widetilde G\) with the identity on the selected-species Fock factor, then restrict to the full physical singlet space; denote the resulting operator by \(G\). It commutes with \(n\) and satisfies
\[
\boxed{G\succeq gN^2+m^2W.}
\tag{7}
\]
The factor \(g\) follows from \((N^2-1)/N^2\ge3/4\). The operator \(G\) is a comparison operator only; it is not substituted for the physical thermal Hamiltonian.

Let
\[
D=F-F_{RR},\qquad H=G+D.
\tag{8}
\]
Here the symbol \(D\) denotes the deleted-species Yukawa interaction, not a dimension or a Dirichlet boundary. It changes \(n\) by at most two, so
\[
\boxed{P_k^-D=P_k^-DP_{k+2}^-,\qquad
P_k^+D=P_k^+DP_{k+2}^+.}
\tag{9}
\]
Projections with an index at least \(d\) are interpreted as the identity.

## Particle-number-sensitive CAR bound

Write the one-particle Yukawa coefficient in the established normalization
\[
F(X)=\frac12\psi^{\mathsf T}h_X\psi,
\qquad h_X^*=h_X,\quad h_X^{\mathsf T}=-h_X,
\quad\overline{h_X}=-h_X.
\tag{10}
\]
Partition the real spin directions into the two selected directions, denoted \(S\), and the fourteen retained directions \(R\). Define
\[
a_X=\|h_{SS}\|_{\rm HS},\qquad b_X=\|h_{SR}\|_{\rm HS}.
\]
The adjoint Casimir and Clifford relation give
\[
\operatorname{Tr}_{\rm color}h_X^2=2N|X|^2I_{16},\qquad
\boxed{a_X^2+b_X^2=4N|X|^2.}
\tag{11}
\]
Indeed the color trace is \(2N\sum_{I,J}\operatorname{Tr}(X_IX_J)\Gamma^I\Gamma^J\); its symmetric coefficient cancels the Clifford commutator.

**Lemma.** For either particle or hole projection,
\[
\boxed{
\|D(X)P_k^\pm\|^2
\le8(k+2)(a_X^2+b_X^2)
=32N(k+2)|X|^2=64(k+2)W(X).
}
\tag{12}
\]
This is an operator norm on the entire fermion module at the actual point \(X\). Its constant does not contain the number of retained modes.

### Mixed term

Let \(c_a=(\psi_u^a+i\psi_v^a)/\sqrt2\). The mixed term has the form \(T_++T_+^*\), where
\[
T_+=\sum_a c_a^\dagger L_a,\qquad
L_a=\sum_r\ell_{ar}\eta_r,\qquad
\ell_{ar}=\frac{(h_{SR})_{u_ar}+i(h_{SR})_{v_ar}}{\sqrt2}.
\]
Because the entries of \(h\) are purely imaginary,
\[
\sum_{a,r}|\ell_{ar}|^2=b_X^2/2.
\]
The retained CAR imply
\(\sum_a L_a^*L_a\preceq(b_X^2/2)I\). The row map \((v_a)_a\mapsto\sum_a c_a^\dagger v_a\), from occupation \(j\) to \(j+1\), has norm \(\sqrt{j+1}\), since its product with its adjoint is \(\sum_a c_a^\dagger c_a=j+1\) on the output sector. Thus
\[
\|T_+P_k^-\|\le\sqrt{(k+1)/2}\,b_X,
\qquad
\|T_+^*P_k^-\|\le\sqrt{k/2}\,b_X.
\tag{13}
\]
Distinct fixed-number inputs have distinct fixed-number outputs for each of the two maps; hence the estimates extend to the direct sum of occupations up to \(k\). The graded tensor signs do not change the norms. The mixed term is bounded by \(\sqrt{2(k+1)}b_X\).

### Selected-species term

After normal ordering, the selected block is
\[
F_{SS}=d\Gamma(M)-\frac12\operatorname{Tr}M+S_++S_+^*,
\qquad
S_+=\frac12\sum_{a,b}\Delta_{ab}c_a^\dagger c_b^\dagger,
\quad M=M^*,\quad\Delta^{\mathsf T}=-\Delta.
\tag{14}
\]
The unitary Majorana-to-Nambu change of basis gives
\(\|M\|_{\rm HS},\|\Delta\|_{\rm HS}\le a_X\). In BFSS, every same-color coefficient \(h_{u_a v_a}\) vanishes, so \(\operatorname{Tr}M=0\). It is important not to drop that scalar term for an arbitrary unrelated quadratic fermion Hamiltonian.

Diagonalizing \(M\) shows
\[
\|d\Gamma(M)P_k^-\|\le\sqrt{k}\,\|M\|_{\rm HS}.
\tag{15}
\]
For the pairing term, use unitary skew normal form to write
\(S_+=\sum_i\lambda_i a_i^\dagger b_i^\dagger\), with disjoint mode pairs and
\(\sum_i|\lambda_i|^2=\|\Delta\|_{\rm HS}^2/2\). Cauchy–Schwarz and
\(\sum_i n_{a_i}n_{b_i}\le n/2\) give
\[
\|S_+^*P_k^-\|\le\sqrt{k/2}\,\|\lambda\|_2.
\]
Also
\([S_+^*,S_+]=\sum_i|\lambda_i|^2(1-n_{a_i}-n_{b_i})\preceq\|\lambda\|_2^2I\), so
\[
\|S_+P_k^-\|\le\sqrt{k/2+1}\,\|\lambda\|_2.
\]
Consequently
\[
\|(S_++S_+^*)P_k^-\|
\le\sqrt{k+2}\,\|\Delta\|_{\rm HS},
\qquad
\|F_{SS}P_k^-\|\le2\sqrt{k+2}\,a_X.
\tag{16}
\]
Combining (13) and (16), then \((a_X+b_X)^2\le2(a_X^2+b_X^2)\), proves (12) for particles. Exchanging particles and holes is a real orthogonal change of the selected Majoranas. It preserves the two block Hilbert–Schmidt norms and the vanishing scalar expectation. The filled compression is the same \(G\), so the identical proof applies to holes. No particle-hole symmetry of \(H\) is asserted.

## Domain and resolvent recurrence

At a fixed positive mass, the common form domain is that of
\(T+V+m^2W\), with the finite fermion module and physical constraint retained. The linear Yukawa terms are infinitesimally form bounded relative to the scalar mass. Constant number projections preserve this domain. The positive core identity (6) extends to its closed form.

Integrating (12) and using (7) yields
\[
\|DP_k^\pm\varphi\|^2
\le\frac{64(k+2)}{m^2}\,q_G[P_k^\pm\varphi].
\tag{17}
\]
In particular,
\[
\|DP_k^\pm G^{-1/2}\|\le\frac{8\sqrt{k+2}}m.
\tag{18}
\]
The inverse is well defined by the strictly positive floor in (7). At each fixed rank the same estimate with \(k=d\) makes \(D\) infinitesimally \(G\)-operator bounded. Thus \(H=G+D\) is realized on \(D(G)\), and the eigenvalue equation may equivalently be used in its weak form. The adjoint of (18) is the bounded extension of \(G^{-1/2}P_k^\pm D\).

For \(H\psi_E=E\psi_E\), \(E\le gN^2/2\), project the equation and use (9):
\[
P_k^\pm\psi_E
=-(G-E)^{-1}G^{1/2}
\bigl[G^{-1/2}P_k^\pm D\bigr]P_{k+2}^\pm\psi_E.
\tag{19}
\]
Because \(G\ge gN^2\),
\[
\|(G-E)^{-1}G^{1/2}\|
\le\sup_{x\ge gN^2}\frac{\sqrt{x}}{x-E}
\le\frac2{\sqrt g N}.
\]
The resulting finite-rank recurrence is
\[
\boxed{
\|P_k^\pm\psi_E\|^2
\le\frac{256(k+2)}{g m^2N^2}\,
\|P_{k+2}^\pm\psi_E\|^2.
}
\tag{20}
\]
It retains the actual coupling and does not assume that the selected occupation is conserved.

Iterating \(r\) times gives the more flexible estimate
\[
\boxed{
\|P_k^\pm\psi_E\|^2
\le\left(\frac{256}{g m^2N^2}\right)^r
\prod_{j=0}^{r-1}(k+2j+2),
\qquad k+2r\le d.
}
\tag{21}
\]
For (4), put \(k=r=K_{N,m}\). Each factor in the recurrence is at most
\[
\frac{256\cdot3K_{N,m}}{g m^2N^2}\le\frac3{16}<\frac14.
\]
Moreover \(3K_{N,m}\le d\) for \(N\ge2\), \(m\le1\). The final projection has norm at most one, proving (4).

The proof is an estimate for individual eigenvectors, uniform over choices within degenerate eigenspaces. The resulting thermal trace estimates follow by summing in an eigenbasis. No operator-norm assertion about arbitrary coherent superpositions of distinct energies is needed.

## Actual Gibbs consequence

Adopt exactly the two source research-record inputs already used in [low-temperature extreme weight](low-temperature-extreme-weight.md):
\[
\log Z_{N,m}(\gamma)
\le C_1N^2+9(N-1)\log(1/m),\quad\gamma\ge1,\quad0<m\le1,
\tag{22}
\]
\[
\liminf_{m\downarrow0}\liminf_{N\to\infty}
N^{-2}\log Z_{N,m}(\beta)
\ge b_\beta:=\frac{16}{531441}\beta^{-6}>0,\quad\beta\ge2/9.
\tag{23}
\]
These come respectively from the pinned source [extensive global heat](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/extensive-global-heat.md) and [dilute block](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/dilute-block.md). This continuation does not independently recertify their complete upstream proofs.

Set
\[
\beta_*=\max\{2,4(C_1+1)/g\}.
\tag{24}
\]
For any fixed compact interval \(I=[b,B]\) with \(b\ge\beta_*\), (23) at \(B\) supplies \(m_0(B)\le1\). For every fixed \(0<m<m_0(B)\), sufficiently large \(N\) satisfy
\[
p_{N,m}(B)\ge b_B/4,\qquad
9(N-1)N^{-2}\log(1/m)\le1/2.
\]
Since \(H\ge0\), pressure is decreasing in inverse temperature; thus the lower bound holds throughout \(I\). Applying (22) to the spectral Chernoff bound gives, uniformly on \(I\),
\[
\Pr_\rho\{H>gN^2/2\}
\le e^{-\beta gN^2/4}\frac{Z_{N,m}(\beta/2)}{Z_{N,m}(\beta)}
\le e^{-N^2/2}.
\tag{25}
\]
Summing (4) over the low-energy part proves
\[
\boxed{
\operatorname{Tr}(P_{K_{N,m}}^\pm\rho_{N,\beta,m})
\le4^{-K_{N,m}}+e^{-N^2/2}.
}
\tag{26}
\]
For eight simultaneous balanced pairs, let
\[
Q_{N,m}=\prod_{j=1}^8\mathbf1_{\{K_{N,m}<n_j<d-K_{N,m}\}},
\qquad P_{N,m}=1-Q_{N,m},
\]
\[
\varepsilon_{N,m}=16\bigl(4^{-K_{N,m}}+e^{-N^2/2}\bigr).
\tag{27}
\]
All factors commute. The union bound gives
\[
\boxed{\operatorname{Tr}(P_{N,m}\rho_{N,\beta,m})\le\varepsilon_{N,m}.}
\tag{28}
\]
The corresponding spectral-energy-weighted measurement satisfies, for sufficiently large \(N\),
\[
\boxed{
\frac1{N^2}\operatorname{Tr}(P_{N,m}H\rho_{N,\beta,m})
\le\frac g2\varepsilon_{N,m}.}
\tag{29}
\]
For the high-energy part, use that \(E e^{-\beta E/2}\) decreases once \(E\ge2/\beta\), then repeat (25). This is not the energy of a postselected state; \(P_{N,m}\) and \(H\) need not commute.

At fixed mass, writing
\[
\alpha_m=\frac{g\log4}{4096}m^2,
\]
one has \(\varepsilon_{N,m}\le80e^{-\alpha_mN^2}\). The rank threshold depends on the fixed mass and the temperature interval. No diagonal mass schedule is inferred from (23).

## Adjacent-rank restriction

For color restriction from rank \(N\) to rank \(N-1\), a single complex species has target dimension
\(d_{N-1}=N^2-2N\). Every source state with
\[
n_j>d_{N-1}\quad\Longleftrightarrow\quad d-n_j\le2N-2
\tag{30}
\]
is killed by the exterior-power restriction, irrespective of its other factors. At every fixed positive mass, \(K_{N,m}\ge2N-2\) eventually. Thus (28) controls **all single-species overcapacity sectors**, not just top exterior degree. It also controls their union and any total-degree overcapacity that forces one of these conditions.

This does not remove kernel vectors produced by invariant tensor relations at lower occupation or by bosonic trace identities. The bulk projector is not the projection onto the surviving space of the algebraic restriction map. The unresolved cross-rank Hamiltonian comparison is not supplied by (28).

## Validation boundary

[The script](../script/check_occupation_barrier.py) checks the CAR bound and exact bandwidth on finite Fock spaces, the constant product in (21), a positive graded Jacobi analogue of (20), and the noncommuting compression identities used in the companion note. The [recorded run](../output/occupation-barrier-verification.json) passed 2156 checks. These are normalizations and toy-model checks, not interacting BFSS data, formal proof certification, or evidence for the target low-temperature coefficient.
