# Separated exterior energy and coherent fast-line observation

## Result

The [parity coercivity theorem](parity-coercivity.md) converts the preceding binary first-order source estimate into separate control of the actual canonical slow energy and the averaged frozen fast energy. A second consequence is a quantitative alignment condition for the sixteen frozen ground lines, stated through their phase-independent finite Gram data.

At the original mass cutoff E_N=B/(2N), use the actual root map A_{R,L} from the preceding attempt, with its shrinking transverse gate and exact slice unitary. For R=N^{17/2} ell_N, ell_N tending to infinity, and L=16 log N, every normalized physical point multiplet of energy epsilon_N<=E_N satisfies

\[
 \boxed{
 \mathfrak s[A_{R,L}\Psi]+\frac12\mathfrak k[A_{R,L}\Psi]
 \le\varepsilon_N\|A_{R,L}\Psi\|^2
     +C_B\left(N^{-1}\ell_N^{-2}+N^{-5/2}\right).
 }
 \tag{1}
\]

The slow form contains both interacting blocks and the full relative-center kinetic energy. The fast form is the average of the sixteen actual frozen fast squares. Equation (1) retains the physical energy with coefficient one on the slow side. No oscillator level was discarded to obtain it.

There is a measurable fiberwise projection P_coh, of fast rank at most one, for which on the whole physical low spectral range

\[
 \boxed{
 \|(1-P_{\rm coh})A_{R,L}P_{N,B}\|^2
 \le C_B N^{-5}\ell_N^{-1}.
 }
 \tag{2}
\]

It is constructed from the sixteen actual frozen ground lines, not from a postulated common Gaussian. The corresponding norm-capture statement is

\[
 \boxed{
 \|P_{\rm coh}A_{R,L}u\|^2
 \ge\|\eta_Ru\|^2
   -\left(2N^{-8}+C_BN^{-5}\ell_N^{-1}\right)\|u\|^2,
 \quad u\in\operatorname{Ran}P_{N,B}.
 }
 \tag{3}
\]

As before, eta_R=1 on r>=2R and vanishes on r<=R. Thus only already existing exterior norm is captured. No lower bound on that exterior norm is implied.

These conclusions improve the old sufficient R>>N^{23/2} scale for separated slow energy and subsequent line norm concentration. They do not replace the smaller R>>N^{11/2} scale for the different first-order statement, or prove a slow Hamiltonian estimate after applying P_coh.

## 1. Inherited physical map

The source is [the preceding binary-charge-source theorem at 386a3fb62ed8ad79b9be146f568d22519fbe0d0f](https://github.com/TheorySwampland/research-atlas-cache/blob/386a3fb62ed8ad79b9be146f568d22519fbe0d0f/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-shrinking-tube-charge-source/work/binary-charge-source.md). We retain exactly its smooth spectral-cut frame, shrinking scalar gate, physical slice density, fermion implementation, and direct-integral labels.

Write A=A_{R,L}. The source provides the contraction and capture estimates

\[
 \|A\|\le1,\qquad
 \|Au\|^2\ge\|\eta_Ru\|^2-2e^{-L/2}\|u\|^2,
 \tag{4}
\]

and, for every original charge label,

\[
 \|((E_\alpha+D_\alpha)A-AQ_{N,\alpha})P_{N,B}\|
 \le d_{N,R,L},
\]
\[
 d_{N,R,L}=C_B\left(
       N^5/R+N^{23/4}/R^{5/2}+N^2e^{-L/4}\right).
 \tag{5}
\]

This is a first-order identity on the actual mapped component domains. The separate original Hamiltonian gate residual remains the one proved in the predecessor; it is not obtained by squaring (5).

On a nonzero root row, the axis choice gives ||X_e||>=r/4. In the exact slice X=b+z, z_e=0, hence

\[
 s=|b|\ge\|b_e\|=\|X_e\|\ge r/4\ge R/4.
 \tag{6}
\]

The gap bound g>=r/(16N^{3/2}) therefore implies the hypothesis g>=s/(16N^{3/2}) of the companion. Both facts are statements about the support in the slow variable b. They remain true as b-support statements when a frozen operator acts nonlocally in z. No claim that such an operation preserves the shrinking z-tube is made.

The actual coefficient Av is in the common fast/slow charge-form closure by the preceding component-domain argument. That argument used the older moving-block comparison only to establish finiteness and core approximation. No small slow energy is assumed here.

## 2. Apply coercivity before any moving projection

For R>=C N^{7/2}, integrate the companion estimate and use (6):

\[
 \mathfrak s[Au]+\frac12\mathfrak k[Au]
 \le\mathfrak q_{\rm lin}[Au]+CN^{16}R^{-2}\|Au\|^2.
 \tag{7}
\]

For an arbitrary spectral vector, the all-charge direct-sum triangle inequality in (5) gives

\[
 \mathfrak q_{\rm lin}[Au]^{1/2}
 \le\left(\frac1{16}\sum_\alpha\|AQ_{N,\alpha}u\|^2\right)^{1/2}
       +d_{N,R,L}\|u\|
 \le(\sqrt{E_N}+d_{N,R,L})\|u\|.
\]

Thus on the entire spectral band,

\[
 \boxed{
 \mathfrak s[Au]+\frac12\mathfrak k[Au]
 \le\left[(\sqrt{E_N}+d_{N,R,L})^2
                 +CN^{16}R^{-2}\right]\|u\|^2.
 }
 \tag{8}
\]

The sharper output-mass version is valid for an actual point multiplet. If Q_{N,alpha}Psi=q Psi Gamma_alpha, q^2=epsilon, and ||Psi||=1 in the normalized column convention, then AQ_{N,alpha}Psi=q(A Psi)Gamma_alpha. Writing M=||A Psi||^2 gives

\[
 \boxed{
 \mathfrak s[A\Psi]+\frac12\mathfrak k[A\Psi]
 \le\varepsilon M+2\sqrt\varepsilon\sqrt M\,d_{N,R,L}
              +d_{N,R,L}^2+CN^{16}R^{-2}M.
 }
 \tag{9}
\]

For a general packet, replacing E_N||u||^2 in (8) by E_N||Au||^2 would require an additional argument and is not done.

At the chosen scale,

\[
 R=N^{17/2}\ell_N,\quad L=16\log N,
\]
\[
 d_{N,R,L}\le C_B\left(
 N^{-7/2}\ell_N^{-1}+N^{-31/2}\ell_N^{-5/2}+N^{-2}\right),
 \qquad N^{16}/R^2=N^{-1}\ell_N^{-2}.
 \tag{10}
\]

Eventually ell_N>=1, so (9) proves (1). The entire-band version is

\[
 \mathfrak s[Au]+\frac12\mathfrak k[Au]
 \le\left[E_N+C_B(N^{-1}\ell_N^{-2}+N^{-5/2})\right]\|u\|^2.
 \tag{11}
\]

This is energy separation for the retained fast/slow sum. Its proof is a quadratic-form calculation plus the original first-order source, not a differentiated-source Hamiltonian identity.

## 3. Observation of one actual selected fast line

Let P_*(b) be any fixed admissible selected ground line used in the companion proof. Its gap nu(b)>=c s N^{-9/2} gives

\[
 \int s\|(1-P_*)v(b)\|^2\,db\le C N^{9/2}\mathfrak k[v].
 \tag{12}
\]

This proves a positive half-radius weighted norm for the fast complement without a radius moment for the whole coefficient. On the support (6),

\[
 \boxed{
 \|(1-P_*)Au\|^2
 \le C\frac{N^{9/2}}R
       \left[(\sqrt{E_N}+d_{N,R,L})^2+CN^{16}R^{-2}\right]\|u\|^2.
 }
 \tag{13}
\]

At (10) the right side is C_B N^{-5}ell_N^{-1}||u||^2. This is already a genuine line concentration statement, as opposed to a small norm of E+D alone. It does not show that the selected line is annihilated by the other fifteen fast charges. The next construction records their compatibility quantitatively.

## 4. Sixteen admissible lines in the same fast fiber

Fix one axis u perpendicular to the slice axis e. Choose a real orthonormal spinor basis consisting of eight +1 and eight -1 eigenvectors of gamma^u. For the negative eigenvectors use the axis -u in the selected-line theorem. All sixteen are admissible; they have the same beta=||K_u||/g and the common lower gap

\[
 \nu(b)=\frac{g}{3+4\|K_u\|^2/g^2}\ge c s N^{-9/2}.
 \tag{14}
\]

Denote their actual rank-one frozen ground projections by P_beta(b), beta=1,...,16. Changing the orthonormal spinor basis leaves the averaged fast form unchanged, since E_v is linear in v. Consequently

\[
 \boxed{
 K_b:=\frac1{16}\sum_\alpha E_\alpha(b)^2
 \ge\nu(b)(I-\mathcal B(b)),\qquad
 \mathcal B(b)=\frac1{16}\sum_{\beta=1}^{16}P_\beta(b).
 }
 \tag{15}
\]

The operator B is positive, has rank at most sixteen, and has trace one on the fast Hilbert space alone. Slow and label factors are spectators and are not included in this trace.

Define two nonnegative mismatch functions

\[
 d(b)=1-\|\mathcal B(b)\|,\qquad
 \Delta(b)=1-\operatorname{Tr}_{\rm fast}\mathcal B(b)^2.
 \tag{16}
\]

For any normalized sections chi_beta of the respective lines,

\[
 \boxed{
 \Delta(b)=\frac1{256}\sum_{\beta,\gamma=1}^{16}
    \left(1-|\langle\chi_\beta(b),\chi_\gamma(b)\rangle|^2\right),
 \qquad d(b)\le\Delta(b)\le2d(b).
 }
 \tag{17}
\]

The formula is independent of the phases of the sections. The inequalities follow from trace(B^2)<=||B|| trace(B)=1-d and trace(B^2)>=(1-d)^2. In particular

\[
 K_b\ge\nu(b)d(b)I\ge\tfrac12\nu(b)\Delta(b)I.
 \tag{18}
\]

This is a nonnegative frozen-background barrier, defined by actual oscillator overlaps. It is not an assumed Born--Oppenheimer effective potential. It is a direct operator inequality for the unprojected fast form.

The condition d=0 is equivalent to coincidence of all sixteen selected lines. In that event their common line is killed by every original fast charge, because the selected spinors form a basis. Conversely any common zero vector must lie in each of the unique selected lines. No assertion translating small d into a quantitative smallness of the internal commutators is made here.

The nonzero spectrum of B can be read from the 16-by-16 Gram matrix with entries (1/16)<chi_beta,chi_gamma>. This is an exact finite-rank identity: if F e_beta=chi_beta/4, then B=FF* and the Gram matrix is F*F. No matrix example or numerical Gram calculation is used.

## 5. A coherent line without differentiating it

Define the bounded measurable fast projection

\[
 \mathcal P(b)=\mathbf1_{(3/4,1]}(\mathcal B(b)).
 \tag{19}
\]

If d<1/4, the largest eigenvalue 1-d exceeds 3/4, and every other eigenvalue is at most d<1/4. Thus P has rank one there. If d>=1/4, P=0. On the open good set it is the smooth isolated top spectral projection; the theorem does not differentiate it across its selection boundary.

Spectral calculus gives the exact inequalities

\[
 I-\mathcal P\le4(I-\mathcal B),\qquad
 \Delta I\le2(I-\mathcal B),
\]
\[
 I-\mathcal B\ge d\mathcal P+\tfrac14(I-\mathcal P).
 \tag{20}
\]

From (14)--(15),

\[
 \boxed{
 \int s\left[\|(1-\mathcal P)v(b)\|^2
                +\Delta(b)\|v(b)\|^2\right]db
 \le C N^{9/2}\mathfrak k[v].
 }
 \tag{21}
\]

The same statement holds after summing the actual root labels. The constant is unaffected by their number. Combining (8), (6), and (21) gives

\[
 \begin{split}
 &\|(1-\mathcal P)Au\|^2
       +\int\Delta(b)\|(Au)(b)\|^2db\\
 &\qquad\le C\frac{N^{9/2}}R
       \left[(\sqrt{E_N}+d_{N,R,L})^2+CN^{16}R^{-2}\right]\|u\|^2.
 \end{split}
 \tag{22}
\]

At (10), this is C_B N^{-5}ell_N^{-1}||u||^2 and proves (2). Orthogonality of P and (4) prove (3).

For any measurable tolerance theta in (0,1), the same result also yields the background observation

\[
 \|\mathbf1_{\{\Delta\ge\theta\}}Au\|^2
 \le C_B\theta^{-1}N^{-5}\ell_N^{-1}\|u\|^2.
 \tag{23}
\]

Thus an actual low-energy exterior coefficient cannot retain appreciable norm on backgrounds whose sixteen frozen lines disagree by a fixed amount. Equation (23) does not introduce a differentiated cutoff depending on Delta.

The projection P may have a top vector that is a linear combination of the sixteen distinct Gaussian ground vectors. It is not asserted to be Gaussian, to be a common exact fast zero mode, or to commute with the slow Hamiltonian. The construction depends on the fixed admissible spinor basis for each chart, while the fast energy controlling it is the invariant sixteen-charge average. Color covariance and the original fast parity are retained by the projection construction.

## 6. A combined positive fast-band barrier

Substitute the last inequality in (20) into the retained positive fast term of the companion coercivity theorem. On s>=c_0N^{7/2},

\[
 \boxed{
 \begin{split}
 \mathfrak q_{\rm lin}[v]\ge{}&\mathfrak s[v]
 +\int\nu(b)\left[
       \tfrac12d(b)\|\mathcal P v(b)\|^2
       +\tfrac18\|(1-\mathcal P)v(b)\|^2\right]db\\
 &-CN^{16}\|s^{-1}v\|^2.
 \end{split}}
 \tag{24}
\]

On the retained line, d may be replaced by Delta/2. The first positive term measures mismatch of the frozen charge kernels, and the second penalizes the complement of the coherent rank-one band. Both arise before applying P to any differential equation. No Berry derivative or spectral-projection commutator has been omitted from a projected equation; no such equation has been asserted.

## Remaining problem

The new estimate controls the cancellation of the exact retained fast/slow sum and gives a common-line compatibility observation at a better sufficient radius. It does not supply exterior norm for an eigenstate. Even a nonzero coherent exterior component still needs a controlled moving-line slow equation, including its derivatives, connection, and source.

The spectral projection P is used here only as an observable. In particular the bounds for s[Au] do not transfer to s[P Au] without controlling [D,P]. The original shrinking spatial tube need not be preserved after P, either. Further canonical extraction and physical synthesis must retain their actual operator order.

The original finite strictly positive accumulation of exact point eigenvalues under 2N scaling therefore remains unresolved. This batch records the new coercivity and finite-Gram mechanism, rather than treating norm concentration as an exact eigenstate or an effective Hamiltonian theorem.
