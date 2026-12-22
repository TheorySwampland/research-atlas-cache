# Rank-explicit geometry of an actual frozen fast line

## Result and scope

On an ordered binary BFSS slice, the actual selected fast ground projection has a square-summed first derivative bounded by a polynomial in rank. A second Clifford contraction removes the ambient-dimension loss in the slow charge commutator. These estimates control the true Berry connection and its normal derivative; they do not set that connection to zero.

Use the exact flat slice of the pinned original unit, with block-diagonal variable b, off-block variable z, and z_e=0. Put

\[
 s=|b|>0,\qquad g=\operatorname{gap}(b_e),\qquad
 g\ge s/(16N^{3/2}).                                      \tag{1}
\]

Let u be a fixed axis perpendicular to e and choose a real unit spinor v with gamma^u v=v (or use -u for the negative eigenspace). Let E_v(b) be the exact frozen fast charge, including its missing momentum, and let P_v(b) be its actual unique ground projection. The slow coordinates b_mu use a trace-orthonormal basis of the full block-diagonal algebra, including the relative center.

There is a universal constant C, independent of the split and rank, such that

\[
 \boxed{\sum_\mu\|\partial_\mu P_v(b)\|_{\mathrm{HS}}^2
             \le C N^{14}s^{-2}.}                         \tag{2}
\]

The Hilbert--Schmidt norm here is on the fast Hilbert space alone. Each differentiated projection has rank at most two; no trace over slow or spectator multiplicity is taken.

For every one of the original canonical slow charges D_alpha, the multiplication commutator on the actual slice satisfies the stronger bound

\[
 \boxed{\|[D_\alpha,P_v](b)\|\le C N^7/s.}                 \tag{3}
\]

In particular, (3) does not incur an extra N from summing the slow Clifford coordinate directions. If chi is a local normalized section, the quantum geometric tensor and Berry curvature obey

\[
 q_\mu=(1-P_v)\partial_\mu\chi,\qquad
 \sum_\mu\|q_\mu\|^2\le C N^{14}/s^2,
\]
\[
 a_\mu=\langle\chi,\partial_\mu\chi\rangle,\qquad
 \left(\sum_{\mu,\nu}|\partial_\mu a_\nu-
                         \partial_\nu a_\mu|^2\right)^{1/2}
       \le C N^{14}/s^2.                                  \tag{4}
\]

The connection a is imaginary-valued and changes with the section's phase. No gauge-independent bound for a itself, trivialization of its curvature, or second derivative estimate for P is claimed.

These are forward derivations from the exact oscillator interface. Their use in a common sixteen-charge source is proved in [the companion note](coherent-bundle-source.md). The original point-spectrum question remains open.

## 1. Pinned original interface

The original source is [bfss-matrix-model@104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum). Its [ordered fast-line theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/block-fast-line.md) supplies the unique even selected line, a smooth equivariant section, its bosonic-Gaussian times constant-fermion-vacuum factorization, and the exact gap below. Its [slice theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/block-line-projection.md) fixes the full density, fermion identification, and slow differential expression.

The immediate predecessor's [parity coercivity proof](https://github.com/TheorySwampland/research-atlas-cache/blob/2a2b66ce7cb546243921581aa9c440d8234724f6/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-parity-fast-slow-coercivity/work/parity-coercivity.md), Sections 2--3, derives the frozen trace-norm and ground-moment bounds used here. They are used as stated, without repeating an independent audit.

Let n be the real off-block color space and K_i=ad(b_i)|_n in the real Hermitian-bracket convention. Then

\[
 \pi_i=p_{z_i}\ (i\ne e),\qquad
 \pi_e=-K_e^{-1}\sum_{i\ne e}K_i p_{z_i},\qquad
 F_{ij}=K_i z_j-K_jz_i,
\]
\[
 E_v=\theta_f\cdot\left(\sum_i\gamma^iv\,\pi_i
                -\sum_{i<j}\gamma^{ij}v\,F_{ij}\right).    \tag{5}
\]

All color factors stay in this order. With beta=||K_u||/g, the actual selected gap is

\[
 E_v^2\ge\nu(1-P_v),\qquad
 \nu=\frac{g}{3+4\beta^2},\qquad
 \beta\le\sqrt2s/g.                                      \tag{6}
\]

Writing the oscillator square as its bosonic Weyl quadratic plus the constant fermion term W_v, the predecessor proves

\[
 \|W_v\|\le C(N^{3/2}s+Ns^2/g)=:\mathcal W,
\]
\[
 \|\pi\chi\|^2+g^2\|z\chi\|^2
       \le C(3+4\beta^2)\mathcal W.                       \tag{7}
\]

Here pi includes the eliminated momentum pi_e. On (1), these imply

\[
 \nu\ge c sN^{-9/2},\quad
 \mathcal W\le C N^{5/2}s,\quad
 \|\pi\chi\|^2+g^2\|z\chi\|^2\le C N^{11/2}s.             \tag{8}
\]

All these statements retain arbitrary noncommuting block matrices. There is no bound on their diameter relative to g beyond the displayed cone estimate.

## 2. A Clifford covariance contraction

We use the same elementary observation twice, on different tensor factors. Suppose c_a are Hermitian Clifford generators satisfying {c_a,c_b}=delta_ab, and Omega is any normalized vector, with arbitrary auxiliary multiplicity. Its matrix

\[
 G_{ab}=\langle c_a\Omega,c_b\Omega\rangle
\]

is positive. The CAR give G+G^T=I. Since G^T is also positive,

\[
 0\le G\le I.                                             \tag{9}
\]

For arbitrary vectors z_a in a different Hilbert space, the positive Gram matrix of the z_a and (9) consequently give

\[
 \boxed{\left\|\sum_a z_a\otimes c_a\Omega\right\|^2
                         \le\sum_a\|z_a\|^2.}             \tag{10}
\]

This follows by writing the squared norm as the trace of the two Gram matrices, with the transpose required by the inner-product convention. Both matrices are positive and the Clifford one is bounded by I. It is not a Cauchy--Schwarz estimate that first sums ||c_a||^2, and therefore has no factor counting the generators.

For an operator linear in fast Clifford variables, applied to a product phi(z) tensor Omega_f, (10) bounds its norm by the squared bosonic coefficient column. It does not assert such a bound on an arbitrary entangled fast state. The exact selected ground state has the required product structure, which is why the observation applies below.

## 3. Differentiate the actual frozen charge on its ground vector

Within the flat binary chart the decomposition into slow and fast color spaces is fixed. All b derivatives in this section are in that representation. No derivative of a moving ambient eigenbasis is inserted into (5).

Let q_a be an orthonormal basis of the block-diagonal algebra. Differentiating the missing momentum in its exact order yields, for every i including e,

\[
 \partial_{b_i^a}\pi_e
          =-K_e^{-1}\operatorname{ad}(q_a)\pi_i.            \tag{11}
\]

For i=e this uses the derivative of K_e^{-1} and then the identity defining pi_e. The other momenta have no b derivative. The color Casimir, restricted from the full algebra, gives for every off-block vector xi

\[
 \sum_{a\in\mathfrak k_0}\|\operatorname{ad}(q_a)\xi\|^2
                          \le2N\|\xi\|^2.                 \tag{12}
\]

This also holds for Hilbert-valued xi by tensoring the finite-dimensional inequality. Equations (11)--(12) show

\[
 \sum_{i,a}\|(\partial_{b_i^a}\pi_e)\phi\|^2
                             \le2Ng^{-2}\|\pi\phi\|^2.    \tag{13}
\]

For the potential coefficient, differentiate each F_ij. Its derivatives are brackets of q_a with z_j or z_i. Applying (12) and then Cauchy--Schwarz only over the fixed spatial and spinor indices gives

\[
 \sum_\mu\left\|\partial_\mu
        \left(\sum_{i<j}\gamma^{ij}v F_{ij}\right)\phi
             \right\|^2\le C N\|z\phi\|^2.               \tag{14}
\]

The norm in (14) is the joint real-spin/color coefficient norm tensored with the bosonic Hilbert space. The 36 spatial pairs change only the universal constant, not its rank power.

Now use chi=phi tensor Omega_f and the Clifford contraction (10). Separating the kinetic and potential derivative columns by a two-term square bound, (13)--(14) imply

\[
 \boxed{\sum_\mu\|(\partial_\mu E_v)\chi\|^2
      \le C N\left(g^{-2}\|\pi\chi\|^2+\|z\chi\|^2\right).} \tag{15}
\]

No fermion-dimension or slow-coordinate-count factor is present. Substitution of (7) gives

\[
 \sum_\mu\|(\partial_\mu E_v)\chi\|^2
                 \le C N g^{-2}(3+4\beta^2)\mathcal W.    \tag{16}
\]

This is the new differentiated oscillator estimate. It is a ground-column estimate, not a claim that partial_mu E_v is a bounded operator.

## 4. The reduced charge inverse gives the projection derivative

The selected oscillator is smoothly gapped on every compact subset of the ordered background domain. The actual normalized Gaussian section can be differentiated there in its oscillator graph. Equivalently, (5) has smooth finite-dimensional coefficients and a locally uniformly invertible phase symbol, so its quadratic square has a locally uniform harmonic-oscillator form domain and a simple isolated zero eigenvalue. The Gaussian formula or its local spectral projection supplies the same smooth line.

Differentiate E_v chi=0. With q_mu=(1-P_v)partial_mu chi, one has the strong fiber identity

\[
 E_v q_\mu=-(\partial_\mu E_v)\chi.                        \tag{17}
\]

The right side is orthogonal to the kernel, as also follows by differentiating the zero eigenvalue. The reduced inverse of this particular frozen charge has norm at most nu^{-1/2}; it is not the threshold inverse of an interacting child Hamiltonian. Thus

\[
 \sum_\mu\|q_\mu\|^2
    \le\nu^{-1}\sum_\mu\|(\partial_\mu E_v)\chi\|^2
    \le C\frac{N(3+4\beta^2)^2\mathcal W}{g^3}.             \tag{18}
\]

For a rank-one normalized line,

\[
 \partial_\mu P_v=|q_\mu\rangle\langle\chi|
                    +|\chi\rangle\langle q_\mu|,
 \qquad \|\partial_\mu P_v\|_{\rm HS}^2=2\|q_\mu\|^2.    \tag{19}
\]

The phase derivative drops out. On (1), the rank powers in the last expression of (18) are N times N^6 times N^(5/2) times N^(9/2), with the radius factor s/s^3. This proves (2) and (4)'s quantum metric bound. All derivatives summed in (18) already include every slow coordinate.

## 5. A second contraction removes the slow Clifford count

Use the original slow expression in the exact slice,

\[
 D_\alpha=-i\sum_\mu c_{\alpha,\mu}\partial_\mu+M^s_\alpha(b).
                                                                    \tag{20}
\]

In the graded tensor convention its slow Clifford factors carry fast parity. The selected line and all q_mu are even in the fast fermions, so that parity acts as +1 on their range. On the slow factor, for each fixed alpha,

\[
 \{c_{\alpha,\mu},c_{\alpha,\nu}\}=\delta_{\mu\nu}I.       \tag{21}
\]

Indeed gamma^i v_alpha are orthonormal for different i, and the color basis is trace-orthonormal. The potential M^s acts only on the slow factor, with its original grading, and commutes with P_v. It therefore creates no commutator term.

Let J_chi a=chi tensor a be the local line insertion and define

\[
 \mathcal D_\alpha=J_\chi^*D_\alpha J_\chi,
 \qquad K_\alpha=(1-P_v)D_\alpha J_\chi
                  =-i\sum_\mu q_\mu\otimes c_{\alpha,\mu}.\tag{22}
\]

Apply (10) again, now with the slow Clifford generators and the fast vectors q_mu. This proves

\[
 \boxed{K_\alpha^*K_\alpha
                 \le\left(\sum_\mu\|q_\mu\|^2\right)I
                 \le C N^{14}s^{-2}I.}                   \tag{23}
\]

This step is valid for every slow state, including states entangled with inert multiplicity. No factor equal to the number of slow coordinates is necessary.

On the actual core, the product and adjoint identities give

\[
 [D_\alpha,P_v]=K_\alpha J_\chi^*-J_\chi K_\alpha^*.       \tag{24}
\]

The two terms are the opposite off-diagonal blocks relative to P_v. Since J_chi^*K_alpha=0, their combined norm equals ||K_alpha||. Equations (23)--(24) prove (3). A phase change in chi changes the local formula for J and the connection but not the operator in (24).

## 6. Genuine Berry geometry and its positive normal energy

In the local section,

\[
 \mathcal D_\alpha
   =-i\sum_\mu c_{\alpha,\mu}(\partial_\mu+a_\mu)
                        +M^s_\alpha(b),
 \qquad a_\mu=\langle\chi,\partial_\mu\chi\rangle.          \tag{25}
\]

The curvature is exactly

\[
 \partial_\mu a_\nu-\partial_\nu a_\mu
           =\langle q_\mu,q_\nu\rangle
                         -\langle q_\nu,q_\mu\rangle.     \tag{26}
\]

The Hilbert--Schmidt norm over its coordinate indices is at most twice sum_mu ||q_mu||^2, which proves (4). This gives a rank-explicit bound on curvature, not permission to remove the connection by a gauge choice.

For a line field w=J_chi a in the slow form domain, orthogonality of tangential and normal parts gives

\[
 \boxed{\frac1{16}\sum_\alpha\|D_\alpha w\|^2
  =\frac1{16}\sum_\alpha\|\mathcal D_\alpha a\|^2
             +\langle a,\mathcal V_{\rm geom}a\rangle,}
\]
\[
 \mathcal V_{\rm geom}=\frac1{16}\sum_\alpha K_\alpha^*K_\alpha,
 \qquad 0\le\mathcal V_{\rm geom}\le C N^{14}s^{-2}I.       \tag{27}
\]

The extra term is a positive matrix-valued normal-derivative energy. It is not asserted to be scalar. The same identity can be written without a section using P_v D_alpha P_v and its normal component.

For fields supported where s>=R/4, (3) is bounded by C N^7/R. The scalar b support and ordering are preserved by P_v. Start with smooth compact b-chart fields; their projected fast components are Schwartz in z uniformly on compact b sets. Fast radial exhaustion places them in the original slow graph closure. Approximation then extends the product identity and domain preservation to the actual slow-domain inputs supported in the cone. Only first derivatives of P are needed. No second-order effective Hamiltonian or self-adjoint realization of the bundle differential expression is introduced by this argument.

## 7. Gradient of the actual sixteen-line mismatch

Choose the sixteen admissible spinors as in the predecessor: eight eigenvectors of a fixed gamma^u with eigenvalue +1 and eight with eigenvalue -1, using -u for the latter. Denote the actual rank-one even ground projections by P_beta. Let

\[
 \mathcal B=\frac1{16}\sum_\beta P_\beta,\qquad
 \Delta=1-\operatorname{Tr}_{\rm fast}\mathcal B^2.         \tag{28}
\]

This is the same phase-independent mismatch as the preceding observation, not a newly selected scalar potential. It is smooth on the ordered domain. In the real Hilbert space of Hermitian Hilbert--Schmidt operators,

\[
 \Delta=\frac1{16}\sum_\beta\|P_\beta-\mathcal B\|_{\rm HS}^2,
\]
\[
 \partial_\mu\Delta
  =\frac2{16}\sum_\beta
       \operatorname{Tr}((P_\beta-\mathcal B)\partial_\mu P_\beta).
\]

Cauchy--Schwarz, first in the label and then in the coordinate, gives

\[
 \boxed{|\nabla\Delta|^2
       \le4\Delta\left(\frac1{16}\sum_{\beta,\mu}
                                 \|\partial_\mu P_\beta\|_{\rm HS}^2\right)
       \le C N^{14}s^{-2}\Delta.}                         \tag{29}
\]

In particular the derivative vanishes at an exactly coherent background; no singular square-root differentiation is imposed there.

Fix a smooth scalar profile f with 0<=f<=1, f=1 on [0,1], and f=0 on [2,infinity). For 0<theta<=1/4 set g_theta(b)=f(Delta(b)/theta). Its transition has theta<=Delta<=2theta. Equation (29) and the exact scalar slow Clifford symbol give

\[
 \boxed{|\nabla g_\theta|\le C\frac{N^7}{s\sqrt\theta},
       \qquad \|[D_\alpha,g_\theta](b)\|
                        \le C\frac{N^7}{s\sqrt\theta}.}  \tag{30}
\]

This is the derivative payment for a genuine smooth coherence gate. The factor is theta^(-1/2), not the theta^(-1) from a derivative estimate that discards the variance structure. These formulas do not differentiate the discontinuous projection 1_(3/4,1](B) of the preceding attempt.

## Boundary

The proofs use the selected frozen oscillator's actual ground product, its gap, and finite-rank Casimir contractions. They do not use a zero mode of an interacting child or an unknown large-rank threshold constant. They apply to derivatives in the exact flat slice, not to an arbitrary moving-frame replacement.

The Berry curvature is controlled but need not vanish. The slow projected charges need not square to the unmodified canonical child Hamiltonian, nor have a proved common self-adjoint realization after compression. The companion derives the precise first-order source and form consequences, with those distinctions retained.
