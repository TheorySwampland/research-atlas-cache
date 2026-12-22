# A complete-source locality certificate and a smaller actual carrier

Research date: 2026-10-28 (Asia/Shanghai), continuation batch 5. The read-only source is fixed at `adaae4f7dae63e75d0921576afbdae399a83a47b`; the preceding complete coefficient calculation is [Actual weight-two moments](actual-weight-two-moments.md). This note keeps **all** of that calculation's original endpoint, raised-state, Taylor and common singular rows. It gives an explicit integral certificate for changing the last Borcherds compiler, and then uses the actual third-sector bottom to choose a smaller compiler. The third sector is used only to prove that a reverse-ordered term vanishes; no estimate or lattice of a surviving third-sector path is introduced.

The result is a finite normal form for the entire original nested source, before a neutral-weight projection. Its coefficients are independent of the original legal compiler cutoff. This is a normal form for the specified compiler locality relations, not a claim that these generate every actual VOA relation. No universal integrality conclusion is obtained.

## 1. Fixed source and the actual annihilation threshold

Retain the notation of the preceding note:

\[
h=nm,\quad \beta=n/m,\quad \alpha=1-\beta,\quad
m>\max(2n,3),\quad
\lambda_j=h-\beta+j,\quad
\mu_2=h+1-2\beta.
\tag{1}
\]

The two outer intermediate grades of the complete nested source are
\(\mu_2+q\) and \(\mu_2+q'\), with the same complete finite bounds

\[
0\le q\le7h-1,\qquad 0\le q'\le11h-1.
\tag{2}
\]

Its original neutral weight-\(a\) label is
\((u_i)_{s_a}v^j\), where

\[
h\le a\le2h-1,\qquad s_a=2h-a-1,\qquad
\gamma_a=\binom{h-1}{a-h}.
\tag{3}
\]

Write \(H_a(q,q')\) for exactly formula (17) of the preceding note, including its endpoint term and its full raised-input/common-singular sum. Nothing in \(H_a\) depends on the last compiler cutoff.

The source's [exact physical deck bottoms](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-fractional-circle-return.md#exact-bottom-of-each-physical-deck) give, on the vacuum deck,

\[
\mu_3=h-3\beta+\varepsilon_3,\qquad
\varepsilon_3=
\begin{cases}
2,&m=2n+1\text{ and }V_1=0,\\
1,&\text{otherwise}.
\end{cases}
\tag{4}
\]

Indeed the charge-three seed residue is \(m-2n\ge1\). It occurs in that grade, except when this residue is one and \(V_1=0\), in which case its first nonzero occurrence is \(m+1\). This is the only exceptional case in (4).

For the positive field in the last compiler put

\[
p=h+C+\beta.
\]

The rightmost positive mode \((u_i)_{p+i}\) in the reverse ordering, acting on the actual input grade \(\mu_2+q'\), has output weight

\[
h+q'-C-3\beta-i.
\tag{5}
\]

Consequently it is zero for every \(i\ge0\) as soon as

\[
\boxed{C\ge C_0(q'):=q'+1-\varepsilon_3.}
\tag{6}
\]

At equality its output is exactly \(\mu_3-1-i\), strictly below the actual bottom. The preceding universal input-cutoff choice \(C=12h\) is sufficient but unnecessary. Formula (6) is proved from the actual sector grading and does not presume charged-field integrality. Its exceptional value \(C_0(0)=-1\) is allowed: the first-mode parameter is still on the correct grid, and the proof uses (5), not a nonnegative artificial cutoff.

## 2. One exact locality row for each compiler increment

For two actual fields \(a,b\), introduce the forward word

\[
\mathcal F_p(s,\nu)
=\sum_{i\ge0}(-1)^i\binom{s}{i}
a_{p+s-i}b_{\nu-p+i}.
\tag{7}
\]

On any specified input grades where the reverse ordering is zero, the original finite inverse compiler for \((a_s b)_\nu\), with output-state weight \(d=\operatorname{wt}a+\operatorname{wt}b-s-1\), is

\[
\mathcal I_p(s,\nu)
=\sum_{k=0}^{d}\binom{-p}{k}
\mathcal F_p(s+k,\nu-k).
\tag{8}
\]

Pascal's identity, applied to the literal forward words, gives

\[
\mathcal F_{p+1}(s,\nu)
=\mathcal F_p(s,\nu)
+\mathcal F_p(s+1,\nu-1).
\tag{9}
\]

Combining the two finite sums in (8), rather than canceling a nonunit, therefore yields

\[
\boxed{
\mathcal I_{p+1}(s,\nu)-\mathcal I_p(s,\nu)
=\binom{-p-1}{d}
\mathcal F_p(s+d+1,\nu-d-1).}
\tag{10}
\]

The last row is zero by the original Borcherds identity: all its state products begin at mode \(s+d+1=\operatorname{wt}a+\operatorname{wt}b\), hence have negative weight, while its reverse ordering is zero on the specified inputs. This is an explicit source relation, not just equality of two observed answers.

For the original label (3), its state-mode index between the two sector-two grades is \(\nu=a+q'-q-1\). Thus (10) becomes the single zero row

\[
\sum_{i=0}^{2h}(-1)^i\binom{2h}{i}
(u_\iota)_{p+2h-i}(\widehat v^{\,\jmath})_{q'-q-2-p+i}=0,
\tag{11}
\]

with coefficient \(\binom{-p-1}{a}\), for each fixed pair of original top labels \(\iota,\jmath\). Here and below \(\widehat v^j=cv^j\) retains one original clearing scalar. The original outer \(\widehat v^{\,\iota}\) supplies the other. No new top coevaluation is used.

For clarity, define the fully contracted actual four-field observation at middle sector-one offset \(j\) by

\[
\mathcal P_j(q,q')
=\langle\mathbf1^*,
T_{h-1+q}^{0j}
T_{h-1+q'-j}^{j0}\mathbf1\rangle,
\tag{12}
\]

using precisely the actual paired blocks of [Contracted neutral return](contracted-neutral-return.md). Each block contains one original \(c\). Sandwiching (11) between the unchanged outer modes and contracting both original top labels gives

\[
\boxed{
\sum_{i=0}^{2h}(-1)^i\binom{2h}{i}
\mathcal P_{C+2+q+2h-i}(q,q')=0,
\qquad C\ge C_0(q').}
\tag{13}
\]

The positions of the two outer fields, their intermediate grades and both original dual factors are unchanged. A mark inserted inside the middle charged pair would need its own commutator correction and is not included in (13).

## 3. A complete finite telescoping certificate

Let the indeterminate \(z\) record the middle grade. The original last-compiler polynomial for the weight-\(a\) label is

\[
\begin{aligned}
K_a^{(C)}(z;q)
&=z^{C+2+q}\sum_{t=0}^{2h-1}k_{a,t}^{(C)}z^t\\
&=z^{C+2+q}(z-1)^{s_a}
\sum_{k=0}^{a}\binom{-h-C-\beta}{k}(z-1)^k.
\end{aligned}
\tag{14}
\]

These are ordinary finite polynomials on every actual range in (6), since the smallest middle offset is positive. In particular (10) is the polynomial identity

\[
\boxed{
K_a^{(C+1)}-K_a^{(C)}
=\binom{-h-C-\beta-1}{a}
z^{C+2+q}(z-1)^{2h}.}
\tag{15}
\]

For fixed outer offsets retain the whole original coefficient polynomial

\[
X_{q,q'}^{(C)}(z)
=\sum_{a=h}^{2h-1}\gamma_aH_a(q,q')K_a^{(C)}(z;q).
\tag{16}
\]

For any two legal cutoffs \(C_1<C_2\), its complete difference is

\[
\boxed{
X_{q,q'}^{(C_2)}-X_{q,q'}^{(C_1)}
=(z-1)^{2h}
\sum_{C=C_1}^{C_2-1}\Omega_C(q,q')z^{C+2+q},}
\tag{17}
\]

\[
\Omega_C(q,q')
=\sum_{a=h}^{2h-1}\gamma_aH_a(q,q')
\binom{-h-C-\beta-1}{a}.
\tag{18}
\]

Every coefficient lies in \(\mathbb Z[1/m]\). Pairing the right side with (12) is exactly a finite sum of the literal zero rows (13). This proves complete cutoff invariance before applying a neutral collision section. It explains how all higher companions compensate the previously computed non-invariance of the isolated weight-two block.

On the original endpoint range \(q=q'<h-\kappa\), the singular part of \(H_a\) is zero and Vandermonde gives the closed coefficient

\[
\Omega_C(q,q)
=W_h(q+1-\beta)\binom{-C-\beta-2}{2h-1}.
\tag{19}
\]

The full singular-range coefficient remains the explicit sum (18); it is not deleted or replaced by (19).

## 4. Integral normal form on the first admissible middle window

Set

\[
J_0=q+q'+3-\varepsilon_3,
\qquad p_0=h+q'+1-\varepsilon_3+\beta.
\tag{20}
\]

Then (13) says \(\Delta^{2h}\mathcal P_j=0\) for every \(j\ge J_0\). Define the actual consecutive finite differences

\[
\mathcal D_r(q,q')
=\sum_{t=0}^{r}(-1)^{r-t}\binom rt
\mathcal P_{J_0+t}(q,q'),
\qquad0\le r<2h.
\tag{21}
\]

The transformation between the first \(2h\) consecutive values and (21) is triangular over \(\mathbb Z\) with diagonal one. The recurrence therefore gives the division-free reconstruction

\[
\boxed{
\mathcal P_{J_0+s}(q,q')
=\sum_{r=0}^{2h-1}\binom sr\mathcal D_r(q,q'),
\qquad s\ge0.}
\tag{22}
\]

In particular the actual \(R\)-span of all these high-middle observations equals the span of the \(2h\) consecutive observations in (21), even when the observations themselves have negative valuations. No saturation of their source lattice occurs.

There is a direct commutator interpretation of these differences. Retain the actual singular inserted rows

\[
\mathcal N_k(q,q')=
\sum_{\iota,\jmath}
(\widehat v^{\,\iota})_{\alpha+h-1+q}
\bigl((u_\iota)_k\widehat v^{\,\jmath}\bigr)_{2h-k-2+q'-q}
(u_\jmath)_{h+\beta-q'-2}\big|_{\rm vac},
\quad0\le k<2h.
\tag{22a}
\]

The same actual bottom test kills the reverse ordering in the middle commutator for every \(j\ge J_0\). Thus

\[
\mathcal P_{J_0+s}
=\sum_{k=0}^{2h-1}\binom{p_0+s}{k}\mathcal N_k,
\qquad
\mathcal D_r
=\sum_{k=r}^{2h-1}\binom{p_0}{k-r}\mathcal N_k.
\tag{22b}
\]

The inverse triangular relation uses \(\binom{-p_0}{r-k}\). In particular the highest difference is exactly a vacuum insertion:

\[
\boxed{
\mathcal D_{2h-1}(q,q')
=(-1)^h c\,\mathbf1_{q=q'}\,
T^{00}_{h-1+q}.}
\tag{22c}
\]

Indeed the original primary duality gives
\((u_\iota)_{2h-1}\widehat v^{\,\jmath}
=(-1)^h c\,\delta_{\iota\jmath}\mathbf1\).
Its actual mode in (22a) is \(-1+q'-q\), which is nonzero only for \(q=q'\). The surviving paired block already contains the other original \(c\). Formula (22c) therefore retains exactly the original two-dual normalization, without introducing a new coevaluation. Off the diagonal the polynomial degree drops by one.

The associated formal compiler quotient is equally explicit:

\[
K_a^{(C)}(z;q)
\equiv (z-1)^{s_a}z^{q+2-h-\beta}
\pmod{(z-1)^{2h}}.
\tag{23}
\]

The fractional power is expanded at \(z=1\), so (23) is a finite tame Taylor polynomial modulo the indicated power, not a new infinite state source. Express it on the actual base interval (20). The complete nested term at the original two-dual normalization is

\[
\boxed{
c^2\ell_0(X_h)
=\sum_{q,q'}\sum_{r=0}^{2h-1}
B_r(q,q')\mathcal D_r(q,q'),}
\tag{24}
\]

\[
\boxed{
B_r(q,q')=
\sum_{a=h}^{2h-1}\gamma_aH_a(q,q')
\binom{-p_0}{r-s_a},}
\tag{25}
\]

where a negative binomial lower index means zero. Equations (24)–(25) keep all neutral weights implicitly in the actual observations; they do not project to \(C_2\), \(C_3\), or their six positive-height observations.

The primitive factor stays unchanged. If

\[
\mathcal S_0
=\sum_{k=1}^{h-\kappa}W_h(k-\beta)\,ct_k
+\ell_0(cZ_0),
\tag{26}
\]

with the full literal \(Z_0\) of the original complete-source formula, then the entire selected source is

\[
\boxed{
c^2\ell_0(F_h-X_h)
=\mathcal S_0^2
-\sum_{q,q'}\sum_{r=0}^{2h-1}
B_r(q,q')\mathcal D_r(q,q').}
\tag{27}
\]

The zero-middle contribution \(\mathcal S_0^2\) is retained separately. Every middle offset in (21) is positive: \(J_0\ge3-\varepsilon_3\ge1\). Thus no zero-mode product has been replaced by a positive-height commutator.

Keeping the last row (22c) explicitly yields the sharper complete formula

\[
\boxed{
\begin{aligned}
c^2\ell_0(F_h-X_h)
={}&\mathcal S_0^2
-\sum_{q,q'}\sum_{r=0}^{2h-2}B_r(q,q')\mathcal D_r(q,q')\\
&-(-1)^h c\sum_q B_{2h-1}(q,q)T^{00}_{h-1+q}.
\end{aligned}}
\tag{27a}
\]

The diagonal correction is part of the full source. It is not dropped because its originating middle product is a vacuum state.

There is no automatic replacement of that diagonal sum by a multiple of \(\mathcal S_0\). A full-coefficient check at \(h=m=5\), \(\beta=1/5\), \(\kappa=1\) keeps all 33 nonzero diagonal offsets, including all 29 singular-range offsets. In the fixed diagonal collision coordinates of the pair theorem, the coefficients of \((C_0,C_2)\) are

\[
\mathcal S_0:\ (1,2)\pmod3,
\qquad
\sum_qB_{2h-1}(q,q)T_{h-1+q}^{00}:\ (0,2)\pmod3.
\tag{27b}
\]

Their determinant is a ternary unit; with the diagonal vector as the first row, the recorded residue is one. Thus the two full coefficient functionals are not proportional in this specified polynomial carrier. This does not assert independent VOA realizations of the collision coordinates or rule out additional relations after actual evaluation; it prevents deleting the diagonal correction by an unsupported coefficient-level identification.

## 5. A smaller module window and neutral cutoff

After the exact top-row extraction (22c), the largest middle offset required by (27a) is

\[
J_0+2h-2\le20h-\varepsilon_3-1.
\tag{28}
\]

Its physical weight is at most \(21h-\varepsilon_3-1-\beta\). Both sector-two bounds are still the original bounds below \(8h\) and \(12h\). The unchanged primitive factor, its literal singular term, and the diagonal paired correction require smaller grades. Consequently the complete source has a finite alternating charged carrier with the improved integer cutoff

\[
\boxed{B_{\mathrm{new}}=21h-\varepsilon_3-1.}
\tag{29}
\]

Only sectors one and two survive in this carrier. Sector three entered the proof solely through the zero-map test (5).

One endpoint of each paired block in (12) is the physical vacuum. The complete pair reconstruction therefore needs neutral states only through

\[
\boxed{D_{\mathrm{new}}=23h-\varepsilon_3-\kappa-2.}
\tag{30}
\]

This follows from \(D_{0j}=D_{j0}=3h+j-\kappa-1\) and (28). The primitive factor and the explicit diagonal correction use the smaller diagonal cutoff \(3h-\kappa-1\), uniformly in the original sector-two mode offset. Relative to the earlier general bounds, both cutoffs drop by \(h+\varepsilon_3+2\).

Write \(\delta=v_\pi(c)\ge0\) and \(\gamma=\gamma_{D_{\mathrm{new}}}\) for the signed finite neutral Gram/trace exponent of the preceding pair theorem. The remaining two-pair observations and \(\mathcal S_0^2\) lie in \(\pi^{-2\gamma}R\). The explicitly retained diagonal row is instead one paired block times the additional original scalar \(c\); its bound is \(\pi^{\delta-\gamma}R\). Consequently the exact sufficient estimate at the sharper cutoff is

\[
\boxed{
c^2\ell_0(F_h-X_h)
\in\pi^{\min(-2\gamma,\,\delta-\gamma)}R.}
\tag{31}
\]

Thus \(\gamma\le0\) remains sufficient for integrality at the original normalization. When \(\gamma\ge-\delta\), (31) is the former signed bound \(\pi^{-2\gamma}R\). When \(\gamma<-\delta\), one may not attribute a second copy of its additional divisibility to the explicit vacuum scalar. Keeping the unextracted top difference in (27) instead uses the one-grade-larger bounds
\(B=21h-\varepsilon_3\), \(D=23h-\varepsilon_3-\kappa-1\) and retains the pure two-pair estimate \(\pi^{-2\gamma_D}R\).

The actual edge-conductor estimate likewise needs only the smaller carrier (29), together with the explicit original vacuum contraction. If \(r=d_++d_-\) is its signed return cost, the corresponding bound is \(\pi^{\min(-2r,\delta-r)}R\); the sufficient premise \(r\le0\) is unchanged. These estimates do not assert that the new finite Gram/trace maximum or the actual charged return cost is universally nonpositive. Direct valuation of the whole coupled expression (27a) can be sharper still.

No new factorial or inverse current metric appears in (15)–(31). All complete source coefficients are combined before valuation. This closes the compiler-invariance and finite-carrier interface; it leaves the arithmetic of the original observations, and the separate physical-square, positive, secondary and exterior comparison, unresolved.

## 6. Exact retained check

The companion [checker](../script/check-complete-compiler.py) checks the one-step coefficient certificate by comparing two independently expanded original mode-word polynomials with the single top-locality polynomial. Its [record](../output/complete-compiler-check.json) includes four actual parameter/bottom configurations, including the exceptional missing-weight-one case. It checks that (6) puts the first reverse mode exactly one grade below the correct sector-three bottom.

For the full coefficient fixture \(h=m=5\), \(\beta=1/5\), \(\kappa=1\), it constructs every nonzero original \(H_a(q,q')\), retaining the entire common singular kernel and every raised component. For each outer-offset pair it performs ordinary monic polynomial division of the full cutoff difference by \((z-1)^{2h}\); it compares the quotient with the explicit telescoping sum (17)–(18), and separately expands (25) in the original middle-grade basis. The triangular commutator reconstruction (22b) recovers all original singular insertion coefficients, including their exact zero higher rows. The explicit highest-difference row is then retained separately and the reduced grade bounds, tame denominators, and complete diagonal comparison (27b) are checked. This is an exact coefficient calculation, not a synthetic VOA realization or divisibility-family scan.

