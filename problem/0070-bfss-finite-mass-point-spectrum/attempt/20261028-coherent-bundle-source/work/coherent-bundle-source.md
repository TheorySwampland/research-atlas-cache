# One coherent fast-line coefficient with all sixteen slow charge sources

## Result

A smooth cutoff in the actual sixteen-line mismatch, followed by one fixed selected fast-line projection, gives a single coefficient map for all sixteen original charge labels. The coefficient obeys the compressed slow charge equations with the actual Berry connection and an explicit small forcing. Its full uncompressed canonical slow form is also controlled, because the normal derivative of the line has a positive, rank-explicit inverse-square energy.

This construction replaces, rather than differentiates, the discontinuous coherent top-eigenvalue projector of the predecessor. It uses the actual selected oscillator line, not a postulated common Gaussian. The difference between the sixteen lines is retained as a source term and paid by the smooth coherence gate.

Let the input be the whole physical mass window

\[
 P_{N,B}=\mathbf1_{[0,B/(2N)]}(H_N),\qquad B>0.             \tag{1}
\]

There is a contraction C_N, defined below on the unchanged binary root map, for which at

\[
 R_N=N^8\ell_N,\qquad \ell_N\longrightarrow\infty,\qquad
 L_N=16\log N,\qquad \theta_N=N^{-1},                      \tag{2}
\]

the same left map satisfies for every original alpha=1,...,16

\[
 \boxed{\| (\mathscr D_\alpha C_N-C_NQ_{N,\alpha})P_{N,B}\|
   \le C_B\left(N^{-1/2}\ell_N^{-1}+N^{-1}\right)
   =o_B(N^{-1/2}).}                                       \tag{3}
\]

Here mathscr D_alpha is the true compressed slow charge on the selected moving line. In a local normalized section it is the original interacting-block and free-center charge with the induced Berry covariant derivative. It is not the unmodified canonical child charge with the connection deleted.

The norm capture is

\[
 \boxed{\begin{split}
 \|C_Nu\|^2\ge\|\eta_{R_N}u\|^2
  -C_B\bigl(N^{-5/2}\ell_N^{-3}
             +N^{-7/2}\ell_N^{-1}+N^{-8}\bigr)\|u\|^2,\quad
 u\in\operatorname{Ran}P_{N,B}.
 \end{split}}                                             \tag{4}
\]

The scalar exterior cutoff eta_R is the original one: it is one for r>=2R and zero for r<=R. Thus (4) captures existing exterior norm only. It does not bound that exterior norm from below.

For any normalized exact original point multiplet of energy epsilon_N<=B/(2N), let w=C_N Psi. Its actual canonical slow form, before compressing the slow derivative, obeys

\[
 \boxed{\mathfrak s[w]
       \le\varepsilon_N\|w\|^2
          +C_B\bigl(N^{-1}\ell_N^{-1}+N^{-3/2}\bigr).}     \tag{5}
\]

A corresponding entire-band estimate is given below. Equation (5) concerns the projected coefficient and includes its true positive normal-derivative energy. The older unprojected separation estimate retains its own sufficient R>>N^(17/2) scale; it is not asserted improved at R>>N^8. The improvement is obtained by a paid change of coefficient.

No exact eigenstate, uniform positive-point exclusion, or nonzero exterior mass is concluded. These are new analytical derivations on the stated original interfaces, without an independent proof audit.

## 1. The unchanged physical root source

The immediate predecessor is [parity-fast-slow-coercivity at 2a2b66ce7cb546243921581aa9c440d8234724f6](https://github.com/TheorySwampland/research-atlas-cache/tree/2a2b66ce7cb546243921581aa9c440d8234724f6/problem/0070-bfss-finite-mass-point-spectrum). Its [coherent observation note](https://github.com/TheorySwampland/research-atlas-cache/blob/2a2b66ce7cb546243921581aa9c440d8234724f6/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-parity-fast-slow-coercivity/work/coherent-fast-observation.md) is used before any moving projection is differentiated.

Write A=A_{R,L} for precisely the source map in the earlier [shrinking-tube binary theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/386a3fb62ed8ad79b9be146f568d22519fbe0d0f/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-shrinking-tube-charge-source/work/binary-charge-source.md). It contains the smooth spectral-cut frame, the logarithmically widened shrinking fast gate, the exact physical slice unitary, all continuous cut labels, both interacting children, and the free relative center.

Its output v=Au satisfies

\[
 \|A\|\le1,\qquad
 \|Au\|^2\ge\|\eta_Ru\|^2-2e^{-L/2}\|u\|^2,             \tag{6}
\]
\[
 (E_\alpha+D_\alpha)Au=AQ_{N,\alpha}u+e_\alpha u,
 \qquad \max_\alpha\|e_\alpha P_{N,B}\|\le d,              \tag{7}
\]
\[
 d=C_B\left(N^5/R+N^{23/4}/R^{5/2}+N^2e^{-L/4}\right).    \tag{8}
\]

This is a strong first-order equation on the already specified fast and slow component domains. On every nonzero root row, the slow radius and gap obey

\[
 s=|b|\ge R/4,\qquad g\ge s/(16N^{3/2}).                  \tag{9}
\]

These are b-support properties. A fast fiber projection preserves them, but need not preserve the original shrinking support in z.

Use the all-charge forms

\[
 \mathfrak k[v]=\frac1{16}\sum_\alpha\|E_\alpha v\|^2,
 \qquad \mathfrak s[v]=\frac1{16}\sum_\alpha\|D_\alpha v\|^2.
\]

For R>=c N^(7/2), the predecessor's parity coercivity and (7) give on the entire input band

\[
 \mathfrak s[Au]+\tfrac12\mathfrak k[Au]
                         \le\mathfrak E\|u\|^2,
\]
\[
 \mathfrak E=\left(\sqrt{B/(2N)}+d\right)^2+C N^{16}/R^2. \tag{10}
\]

At R=N^8 ell this bound can be much larger than N^(-1). We use that fact explicitly, rather than assigning mass-scale fast energy to the unprojected coefficient.

Choose on each root axis one fixed perpendicular spin axis and the sixteen admissible spinors described in the companion. Their constant orthogonal change of spinor basis is allowed to depend on the root axis label, but never on b. Let their fast ground projections be P_beta(b), choose P=P_1 once on that row, and set

\[
 \mathcal B=\frac1{16}\sum_\beta P_\beta,\qquad
 \Delta=1-\operatorname{Tr}_{\rm fast}\mathcal B^2.          \tag{11}
\]

The original averaged fast form is invariant under this spinor basis change. The preceding gaps and trace-one Gram observation imply

\[
 \boxed{\int s\bigl(\|(1-P)v(b)\|^2+
                         \Delta(b)\|v(b)\|^2\bigr)\,db
                    \le C N^{9/2}\mathfrak k[v].}          \tag{12}
\]

The same inequality includes the actual root-label sum and continuous integrals. No number-of-labels factor appears. All fast traces in (11)--(12) exclude slow multiplicity.

## 2. A smooth common-line operation

Let f be the fixed smooth profile in the companion, equal to one below one and zero above two. For 0<theta<=1/4 define

\[
 g_\theta=f(\Delta/\theta),\qquad
 C_{R,L,\theta}=g_\theta P A,
 \qquad w=C_{R,L,\theta}u.                                \tag{13}
\]

The projector P is the actual selected Gaussian fast line, globally interpreted as its line subbundle. The scalar g_theta is smooth at Delta=0. Both depend only on b, and they commute with one another. This is the same left map for all original charge labels.

The new [geometry theorem](fast-line-geometry.md) proves on (9)

\[
 \|[D_\alpha,P](b)\|\le C N^7/s,\qquad
 \|[D_\alpha,g_\theta](b)\|\le C N^7/(s\sqrt\theta).        \tag{14}
\]

These derivatives preserve the original slow charge domains by the bounded product rule on the supported chart. In particular w belongs to all sixteen slow charge domains. No fast-charge domain for w is inferred by this step.

Define the compressed slow operator on line fields by

\[
 \mathscr D_\alpha w=P D_\alpha w,\qquad Pw=w,             \tag{15}
\]

on the closure of smooth compact line sections in its graph, or equivalently through the actual product-domain calculation on the image of (13). In a local even normalized section chi of P, write w=chi a. Then

\[
 \mathscr D_\alpha w
 =\chi\left[-i\sum_\mu c_{\alpha,\mu}
                  (\partial_\mu+a_\mu^{\rm Berry})
                   +M^s_\alpha(b)\right]a,
\quad a_\mu^{\rm Berry}=\langle\chi,\partial_\mu\chi\rangle.
                                                                    \tag{16}
\]

The slow internal potential and the relative center have not been changed. Only their genuine induced connection is present. Local phase changes give the usual unitary change of the coefficient and (16); (13) and (15) themselves require no global choice of phase.

The input and output still retain every original physical symmetry sector. The root frame and choice of line are not a projection onto a chosen Spin(9) representation. The even fast parity also leaves the original slow Clifford grading in its stated order.

## 3. Norm capture of this changed coefficient

At each background,

\[
 \|v\|^2-\|g_\theta Pv\|^2
  =\|(1-P)v\|^2+(1-g_\theta^2)\|Pv\|^2
  \le\|(1-P)v\|^2+\theta^{-1}\Delta\|v\|^2.              \tag{17}
\]

Use (12), s>=R/4, and theta<=1. Equations (6) and (10) give

\[
 \boxed{\|C_{R,L,\theta}u\|^2
    \ge\|\eta_Ru\|^2-
       \left[2e^{-L/2}+C\frac{N^{9/2}}{R\theta}
                                      \mathfrak E\right]\|u\|^2.}  \tag{18}
\]

Thus the additional coherence gate pays a known loss; it is not simply imposed on a candidate with unknown resulting norm. This is an operator statement on the complete input spectral band, including continuous packets.

It is also clear from (17) why the cutoff need not equal the predecessor's sharp top projection. Concentration near a common kernel allows one specified actual line to capture the same vector after paying the bad-background probability.

## 4. The exact projected source and its four terms

For brevity put v=Au and omit the row label. Since P commutes with the slow Clifford principal symbol and its potential, the exact product rule on the original core is

\[
 \begin{split}
 \mathscr D_\alpha(g_\theta Pv)-g_\theta P A Q_{N,\alpha}u
 ={}&g_\theta P e_\alpha u
       -g_\theta P E_\alpha v\\
   &+g_\theta P[D_\alpha,P](1-P)v
       +[D_\alpha,g_\theta]Pv .
 \end{split}                                               \tag{19}
\]

All four terms remain in the theorem. In particular the fast term is not deleted by pretending that P is a common kernel. The sign of the third term follows from
P D(1-P)=-P[D,P]; it is the normal-to-tangential derivative coupling.

### Original source

The first term in (19) is at most d||u|| by contraction. No derivative of e_alpha u is taken.

### Disagreement of the selected kernels

For each admissible spinor beta, P_beta E_beta=0 on its original oscillator domain. Moreover

\[
 1-\operatorname{Tr}(P P_\beta)\le256\Delta,
\qquad \|P(1-P_\beta)\|^2=1-\operatorname{Tr}(P P_\beta).  \tag{20}
\]

The first inequality follows from the actual sum of 256 nonnegative pairwise overlap deficits defining Delta. On the support of g_theta, Delta<=2theta. Therefore

\[
 \|g_\theta P E_\beta v\|^2
       =\|g_\theta P(1-P_\beta)E_\beta v\|^2
                         \le512\theta\|E_\beta v\|^2.     \tag{21}
\]

Average over the sixteen admissible spinors before taking a source norm. Their orthogonal basis change back to the original labels preserves this averaged norm, row by row. Thus the rms fast-source term in (19) is at most

\[
 C\sqrt\theta\,\mathfrak k[v]^{1/2}.                      \tag{22}
\]

The maximum over original labels costs only the fixed factor four. No b-dependent spinor rotation or derivative of a changing spinor basis occurs.

### Motion of the selected line

The phase-independent bound (14) and the complementary moment (12) give

\[
 \begin{split}
 \|g_\theta P[D_\alpha,P](1-P)v\|^2
  &\le C N^{14}\int s^{-2}\|(1-P)v\|^2\,db\\
  &\le C\frac{N^{37/2}}{R^3}\mathfrak k[v].
 \end{split}                                               \tag{23}
\]

The extra R^(-3) comes from the already proved positive s-weight in (12). It is not a position moment of the entire coefficient. Without using that moment, the weaker product estimate still follows, but is unnecessary.

More precisely, before using the exterior lower bound,

\[
 \|s^{3/2}P[D_\alpha,P](1-P)v\|
                       \le C N^{37/4}\mathfrak k[v]^{1/2}.\tag{24}
\]

This isolates a genuinely better weighted normal source. It does not improve the radial weight of every other term in (19).

### Derivative of the coherence gate

Since g_theta is scalar, its Clifford symbol has no slow-coordinate-count loss. Equation (14) gives

\[
 \|[D_\alpha,g_\theta]Pv\|
                  \le C\frac{N^7}{R\sqrt\theta}\|v\|.   \tag{25}
\]

Combining (19)--(25), k[v]<=2 mathfrak E ||u||^2, and ||v||<=||u||, proves the uniform source estimate

\[
 \boxed{\begin{split}
 \max_\alpha\| (\mathscr D_\alpha C_{R,L,\theta}
                -C_{R,L,\theta}Q_{N,\alpha})P_{N,B}\|
 \le C\left[d+
    \left(\sqrt\theta+\frac{N^{37/4}}{R^{3/2}}\right)
                  \sqrt{\mathfrak E}
       +\frac{N^7}{R\sqrt\theta}\right]=:\varepsilon_{\rm eff}.
 \end{split}}                                               \tag{26}
\]

The constant in front is universal, apart from the fixed B/profile budget already present in d and mathfrak E. It contains no threshold or child-primitive calibration.

The four terms in (19) are now in L2 on the displayed input band. Core approximation and the bounded commutator products extend the equality as a strong first-order identity. It is not an equation for a formal distributional remainder that has silently been differentiated.

## 5. Radius N^8 times an arbitrarily divergent factor

Use (2), with ell_N>=1 eventually and N large enough that theta_N<=1/4. The inherited source is

\[
 d\le C_B\left(N^{-3}\ell_N^{-1}
                +N^{-57/4}\ell_N^{-5/2}+N^{-2}\right).     \tag{27}
\]

Indeed 23/4-(5/2)8=-57/4. Its energy budget has the bound

\[
 \mathfrak E\le C_B(N^{-1}+\ell_N^{-2}),\qquad
 \sqrt{\mathfrak E}\le C_B(N^{-1/2}+\ell_N^{-1}).           \tag{28}
\]

This retains the potentially dominant ell_N^(-2) fast/slow separation remainder. We do not assume it is O(N^(-1)).

The two leading new terms in (26) are

\[
 \sqrt{\theta_N}\sqrt{\mathfrak E}
       \le C_B(N^{-1}+N^{-1/2}\ell_N^{-1}),
 \qquad
 \frac{N^7}{R_N\sqrt{\theta_N}}
                      =N^{-1/2}\ell_N^{-1}.               \tag{29}
\]

The projected normal derivative is smaller:

\[
 \frac{N^{37/4}}{R_N^{3/2}}\sqrt{\mathfrak E}
 \le C_B\left(N^{-13/4}\ell_N^{-3/2}
                   +N^{-11/4}\ell_N^{-5/2}\right).        \tag{30}
\]

Substitution proves (3). In a fixed positive mass interval A/(2N)<=q_N^2<=B/(2N), division by q_N gives a relative source bound

\[
 O_{A,B}(\ell_N^{-1}+N^{-1/2})\longrightarrow0.             \tag{31}
\]

For norm capture, the new loss in (18) is at most

\[
 C_B\frac{N^{11/2}}{R_N}(N^{-1}+\ell_N^{-2})
 =C_B\left(N^{-7/2}\ell_N^{-1}
               +N^{-5/2}\ell_N^{-3}\right).               \tag{32}
\]

Together with 2e^(-L_N/2)=2N^(-8), this proves (4).

The scale improvement has a specific mechanism. The original coercivity permits fast energy of order ell_N^(-2) at this radius. The gate Delta<=2/N converts its contribution to a projected charge source of order N^(-1/2)ell_N^(-1). Its own derivative has the same order because |nabla Delta|^2 carries a factor Delta. Thus the larger unprojected fast energy need not be assumed small at the mass scale before projection.

This is a symbolic asymptotic calibration valid for arbitrary ell_N tending to infinity, not a numerical example or a rank scan.

## 6. The Berry term and the full projected slow energy

Define the effective quadratic form on line fields by

\[
 \mathfrak s_{\rm eff}[w]
                     =\frac1{16}\sum_\alpha\|\mathscr D_\alpha w\|^2.
\]

The companion's exact tangential/normal decomposition gives

\[
 \mathfrak s[w]=\mathfrak s_{\rm eff}[w]
                  +\frac1{16}\sum_\alpha\|(1-P)D_\alpha w\|^2,
\]
\[
 0\le\mathfrak s[w]-\mathfrak s_{\rm eff}[w]
              \le C N^{14}\|s^{-1}w\|^2
              \le C N^{14}R^{-2}\|w\|^2.                 \tag{33}
\]

No derivative of g_theta occurs in the normal component, because the scalar derivative maps the line into itself. The actual geometric normal energy in (33) has rank power N^14, not N^16, by the second Clifford covariance contraction of the companion.

On the entire input spectral band, contraction of C and (26) imply

\[
 \boxed{\mathfrak s[C_{R,L,\theta}u]
   \le\left[(\sqrt{B/(2N)}+\varepsilon_{\rm eff})^2
                     +C N^{14}/R^2\right]\|u\|^2.}       \tag{34}
\]

For a normalized exact original point multiplet, let Q_N,alpha Psi=q Psi Gamma_alpha and M_w=||C Psi||^2. The same left map acts columnwise, so all right Clifford matrices are unchanged. The strong source gives the sharper output-mass estimate

\[
 \boxed{\mathfrak s[C\Psi]
  \le q^2M_w+2q\sqrt{M_w}\,\varepsilon_{\rm eff}
           +\varepsilon_{\rm eff}^2+C N^{14}R^{-2}M_w.}    \tag{35}
\]

At (2), the last term is C N^(-2)ell_N^(-2) M_w. Equations (3) and (35) prove (5). For arbitrary packets, (34) gives

\[
 \mathfrak s[C_Nu]
 \le\left[\frac B{2N}
          +C_B(N^{-1}\ell_N^{-1}+N^{-3/2})\right]\|u\|^2.
                                                                    \tag{36}
\]

Thus both an actual all-charge projected source and the full slow form of the changed coefficient are now controlled at R>>N^8. The estimate is not obtained by treating the Berry connection as zero or by differentiating the source a second time.

## 7. Domain, label, and normalization boundary

All operations in (13) occur after the original physical source map. The new gate is multiplication in the true slow background and P is fiberwise in the fast Hilbert space. Neither is moved through the original root scalar frame, slice unitary, an interacting child Hamiltonian, or a sharp energy projection.

On compact slow-chart support, the actual selected line and its first derivatives are smooth oscillator vectors. The projected output can be approximated in the original slow graph by compact fast cutoffs. The estimates (14), (23), and (25) then extend through the common supported form closure and the original direct integral. This justifies the product identities without assigning an unweighted kinetic or position moment to the physical input. No label derivative is introduced.

A frozen projection is nonlocal in z. The shrinking z-tube generally does not survive. The slow b-support (9) does survive, which is exactly the support used in the new bounds.

The strong effective source does not assert that w belongs to every original fast-charge domain. The argument estimates P E_beta v on the *unprojected* input v, where that domain is already proved. A small overlap deficit alone would not control E_beta P v; that different assertion is not used.

The effective charges (16) have the actual Berry connection. Their anticommutators are not identified with those of the unmodified canonical product. We prove the indicated graph and quadratic-form statements, not a new self-adjoint Hamiltonian realization or a spectral-type theorem for an effective model.

If an exact point sequence has m_N=||C_N Psi_N|| bounded below by a positive constant, division by m_N yields normalized common-line coefficients with relative source tending to zero. Without that lower bound the precise normalized source is epsilon_eff/m_N. Formula (4) does not supply the missing lower bound on exterior norm. It must not be omitted by normalizing an arbitrarily small tail.

## Remaining problem

The prior moving-projection obstruction is substantially narrowed: the same changed coefficient now has all sixteen compressed slow charge equations, actual Berry geometry, and the canonical slow-form bound, with explicit polynomial rank costs and no selected interacting ground state. This is not merely a frozen observation.

The original problem still requires an exact positive point sequence or exclusion of every positive shrinking mass window. The present construction supplies neither a quantitative amount of exterior mass nor control of the interacting core that can retain that mass. Nor does a small forced source alone produce a spectral atom. Those remain the decisive unresolved steps.
