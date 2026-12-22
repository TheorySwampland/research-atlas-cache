# Twisted paired-mode adjunction and the complete source Gram

Research date: 2026-10-28 (Asia/Shanghai), continuation batch 8. The source
remains pinned at `adaae4f7dae63e75d0921576afbdae399a83a47b`. This note
continues [the exact prime-spaced maps](prime-spaced-observations.md) and
[contracted pair reconstruction](contracted-neutral-return.md). It proves
an actual adjunction relation between opposite endpoint maps. The whole
source can consequently be evaluated with one family of actual reachable
vectors and the original symmetric seed Gram form. No second independent
observable family, positive Hermitian form, or new coevaluation is needed.

The new arithmetic output is an exact single-Gram numerator and a
norm/cross-pairing bound which refines the preceding signed map-cost
bound. It is not a universal bound on those actual Gram values. In
particular, collecting the source against a symmetric Gram does not
automatically supply a factor two; a retained original coefficient below
shows the precise limitation of that inference.

## 1. The original seed pairing and its full opposite-coordinate rule

Keep the canonical fully coordinate-stable seed order `S`, its original
normalized symmetric bilinear form `B_V`, and the permutation-twisted seed
space. The physical sector-one grades are

\[
M_j=V_{mj},\qquad \lambda_j=h-\beta+j,
\qquad h=nm,\quad \beta=n/m,\quad\alpha=1-\beta.
\tag{1}
\]

The lattice is the fixed `S_(mj)`, and the pairing on `M_j` is literally
the restriction of `B_V`. In particular `B_V(1,1)=1`. Reflection on the
neutral tensor VOA is `r`, with the slot convention `i -> -i`. Other
reflections differ by a cyclic rotation and have the same action on `U`.

For an actual neutral state `a`, the canonical twisted field obeys

\[
\boxed{
B_V(Y^{\rm tw}(a,z)x,y)
=B_V\!\left(x,Y^{\rm tw}
 (r e^{zL_1}(-z^{-2})^{L_0}a,z^{-1})y\right).}
\tag{2}
\]

All positive-coordinate components in (2) are present. The formula
combines reflection with the opposite field coordinate; it is not a claim
that reflection alone preserves the selected functional. For example it
does not imply that `ell_0(Q)=0` for the reflection-odd weight-three source.

Here is a direct proof in the supplied permutation coordinate. For the
slot zero cover, put `w=z^(1/m)` and

\[
f_z(x)=(z+x)^{1/m}-w.
\]

The canonical operator `Delta_m(z)` is the state-coordinate operation
for this local cover, including its derivative factor. Covering and
inversion commute as local coordinates:

\[
\frac1{w+f_z(x)}-\frac1w
=f_{z^{-1}}\!\left(\frac1{z+x}-\frac1z\right).
\tag{3}
\]

Their state-coordinate covariance, equivalently the standard seed
invariant-form adjoint composed with these two identical local maps, is

\[
e^{wL_1}(-w^{-2})^{L_0}\Delta_m(z)
=\Delta_m(z^{-1})e^{zL_1}(-z^{-2})^{L_0}.
\tag{4}
\]

These operations use nonnegative Virasoro modes, so no omitted central
commutator scalar appears. At slot `i`, the cover point is `zeta_m^i w`;
inversion sends it to `zeta_m^(-i) w^(-1)`. Thus (4) gives (2) for every
one-slot field. Reconstruction from these fields, with the entire
locality-cleared products retained, gives (2) on all tensor states and
then on `U`. This uses exactly the canonical action and coordinate
premise of [the original permutation top construction](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/permutation-top-lattice.md#canonical-top).
It does not presume an integral or self-dual magnetic twisted lattice.

Write `dagger` for adjunction between the finite seed weight spaces for
this bilinear form. For homogeneous `a` of weight `d`, taking the mode
from `M_j` to `M_l` in (2) gives

\[
\boxed{
\left(P_l a_{d+j-l-1}P_j\right)^\dagger
=(-1)^d\sum_{b=0}^{d}
P_j(rL_1^{[b]}a)_{d+l-j-b-1}P_l.}
\tag{5}
\]

No complex conjugation is used. The scalar `c` below is unchanged by this
bilinear transpose.

## 2. The complete Casimir adjunction is an integer convolution

Retain the original one-dual Casimir states and their actual mode maps

\[
C_d=\sum_i(cv^i)_{2h-d-1}u_i,\qquad
R_d^{lj}=P_l(C_d)_{d+j-l-1}P_j,
\qquad C_0=(-1)^hc\dim(V_n)\mathbf1.
\tag{6}
\]

Both charged top inputs are primary. Their Virasoro commutator therefore
gives, for `d>=1`,

\[
L_1^{[b]}C_d=\binom{d-1}{b}C_{d-b}\quad(0\le b<d),
\qquad L_1^{[b]}C_d=0\quad(b\ge d).
\tag{7}
\]

Use the already proved complete reflection identity
`r C(t)=exp(tT) C(-t)`. Translation on the specified output mode gives

\[
P_j(T^{[t]}C_e)_{e+t+l-j-1}P_l
=(-1)^t\binom{e+t+l-j-1}{t}R_e^{jl}.
\]

Substituting these two exact identities into (5) yields

\[
\boxed{
(R_d^{lj})^\dagger
=\sum_{e=0}^{d}\binom{l-j}{d-e}R_e^{jl}.}
\tag{8}
\]

For completeness, the coefficient of `R_e` in that substitution is

\[
\sum_{b=0}^{d-1}(-1)^b\binom{d-1}{b}
\binom{d-b+l-j-1}{d-b-e}
=\binom{l-j}{d-e}.
\tag{9}
\]

It is the coefficient of `x^(d-e)` in
`(1+x)^(d+l-j-1)(1-x/(1+x))^(d-1)=(1+x)^(l-j)`.
Generalized binomials are integral even when `l-j` is negative. The vacuum
map in (6) is zero unless `l=j`, so (8) also covers all vacuum boundary
terms. The `d=0` assertion is immediate. All descendant and regular
Casimir terms are retained.

In particular, each `R_d^(jj)` is self-adjoint for the original seed
form. This statement concerns the specified twisted mode action; it is
different from a reflection commutation relation for ordinary physical
grade operators.

## 3. Opposite paired maps have exactly the same finite polynomial

The unchanged paired blocks are

\[
T_k^{lj}=P_l\sum_i(cv^i)_{\alpha+k}
(u_i)_{2h+j-l-2-\alpha-k}P_j,
\]

with their exact polynomial reconstruction

\[
F_{lj}(t)=\sum_kT_k^{lj}t^{-\alpha-k-1}
=t^{-\alpha-L_j}(t-1)^{-2h}P_{lj}(t),
\qquad L_j=2h+j-\kappa-1.
\tag{10}
\]

Collision expansion is `F_lj(1+w)=sum_d R_d^lj w^(d-2h)`.
Consequently (8) proves the rational operator identity and its mode
coefficient form

\[
\boxed{
F_{lj}(t)^\dagger=t^{l-j}F_{jl}(t),\qquad
(T_k^{lj})^\dagger=T_{k+l-j}^{jl}.}
\tag{11}
\]

Since `L_l-L_j=l-j`, all prefactors in (10) match and

\[
\boxed{P_{lj}(t)^\dagger=P_{jl}(t).}
\tag{12}
\]

This proof works entirely through the original neutral action. In
particular it does not identify two charged twisted modules by an
unverified scalar or omit the singular correction from a reflected
circle. The full positive-coordinate terms in (5) are what make (8)
and then (12) hold.

Now use `p=2` with `h` odd, or `p=3` with `h=1 mod 3`, and retain endpoint
offsets `j,l` divisible by `p`. The preceding exact section was obtained
by multiplying `P_lj(t)` by `S_p(t)^(2h)`, where
`S_p(t)=1+t+...+t^(p-1)`, and retaining the coefficient residue
`p-kappa`. Both endpoints use the same residue and the same degree bound.
Thus its actual finite maps satisfy

\[
\boxed{(\mathsf Q_s^{lj})^\dagger=\mathsf Q_s^{jl}.}
\tag{13}
\]

There is no index reversal or reciprocal polynomial in (12)–(13), and no
factor `1/p`. This is compatible with the mode shift in (11): the shift
is already in the different integer prefactors of the two section
series.

## 4. The complete source is a single actual seed Gram contraction

For the original four-field observation set

\[
x_j(q)=T_{h-1+q-j}^{j0}\mathbf1.
\]

Equation (11) and the fixed vacuum normalization give

\[
\boxed{
\mathcal P_j(q,q')
=B_V(x_j(q),x_j(q'))
=\mathcal P_j(q',q).}
\tag{14}
\]

Thus the two outer source indices pair the same actual vector family.
Their symmetry is an actual adjunction theorem, not ordinary trace
cyclicity and not a freely assigned symmetry of an observation matrix.

For the prime-spaced source put

\[
x_{j,s}=\mathsf Q_s^{j0}\mathbf1,\qquad
0\le s\le M_j,\qquad
M_j+1=\frac{(2p+1)h+j-1}{p}.
\tag{15}
\]

Define the following explicit integer coefficient, equal to zero when
its lower parameter is negative:

\[
b_{j,q,s}=\binom{2h+v_{j,q,s}-1}{v_{j,q,s}},
\qquad
v_{j,q,s}=s-2h+\frac{q-j-h+p+1}{p}.
\tag{16}
\]

For the retained `q,j`, the fraction in (16) is an integer. Both the
outgoing and incoming formulas in the preceding section use exactly this
same coefficient. Hence

\[
x_j(q)=\sum_s b_{j,q,s}x_{j,s}.
\tag{17}
\]

Write `w_j(q,q')` for the coefficient of `z^j` in the original sparse
word polynomial, including its exceptional legal top-locality
augmentation when required. Let `A_q` be the full primitive coefficients
from that same source. Define

\[
\begin{aligned}
\mathsf C_{st}^{(0)}
&=\left(\sum_{p\mid q}A_qb_{0,q,s}\right)
  \left(\sum_{p\mid q'}A_{q'}b_{0,q',t}\right),\\
\mathsf C_{st}^{(j)}
&=-\sum_{q,q'}w_j(q,q')b_{j,q,s}b_{j,q',t}\quad(j>0).
\end{aligned}
\tag{18}
\]

All entries lie in `A_m subset R`. The sparse word polynomial has only
positive middle grades, so the primitive is the entire `j=0` row. The
complete sparse source is exactly

\[
\boxed{
\mathcal S_p^{\rm sp}
=\sum_{\substack{0\le j\le J_p\\p\mid j}}
\sum_{s,t}\mathsf C_{st}^{(j)}B_V(x_{j,s},x_{j,t}).}
\tag{19}
\]

Each vector in (15) contains one original `c`; (19) retains exactly
`c^2`. No inverse Gram has been inserted into the source. The full
exceptional middle-grade window remains the one already proved, and the
explicit remainder and highest `c T^(00)` correction are unchanged.

### A numerator with one original seed inverse Gram

Choose a basis `e_a` of the original `S_(mj)`, with Gram matrix `G_j`.
Define the **actual covariant** rows

\[
\Xi_{j,s a}=B_V(x_{j,s},e_a)
=\mathbf1^*\mathsf Q_s^{0j}e_a.
\tag{20}
\]

The same family supplies both sides by (13). Its observed Gram is

\[
\boxed{\mathsf H_j=\Xi_jG_j^{-1}\Xi_j^{\mathsf T},
\qquad
\mathcal S_p^{\rm sp}=\sum_j\sum_{s,t}
\mathsf C_{st}^{(j)}(\mathsf H_j)_{st}.}
\tag{21}
\]

There is one inverse seed Gram in (21), not two separate inverses for an
outgoing and an unrelated observable family. It merely evaluates the
existing pairing (19); it is not a new VOA coevaluation. No claim that
the covariant rows (20) are integral at the original `c` is made.

For an exact finite certificate, choose `a_j>=0` clearing all entries of
`Xi_j` and let `d_j` be the largest Smith exponent of the integral
`G_j`. Then `A_j=pi^(a_j) Xi_j` and `Gtilde_j=pi^(d_j)G_j^(-1)` are
integral. Put `D=max_j(2a_j+d_j)` and

\[
\boxed{
N_p=\sum_j\pi^{D-2a_j-d_j}
\sum_{s,t}\mathsf C_{st}^{(j)}
(A_j\widetilde G_jA_j^{\mathsf T})_{st}\in R,
\qquad \mathcal S_p^{\rm sp}=\pi^{-D}N_p.}
\tag{22}
\]

Thus the original sparse scalar belongs to `pi^v R` if and only if
`N_p` belongs to `pi^(D+v) R`. Sum all endpoint and matrix contributions
before valuation in (22). Empty seed grades contribute zero. The
exponents used here are computational clearings for the unchanged scalar;
they do not replace the prescribed original `c`.

## 5. Norm ideals, cross terms, and a refined full-source bound

Let `X_j=sum_s R x_(j,s)` be the actual generated seed lattice, allowing
fractional entries. Choose any `R`-basis `r_(j,a)` of it and write
`x_(j,s)=sum_a Lambda_(as) r_(j,a)` with `Lambda_(as) in R`. Replace the source
matrix by `Z_j=Lambda_j C_j Lambda_j^T`. This keeps every source cancellation and
does not saturate `X_j` inside the ambient seed space.

Define its fractional bilinear and norm ideals

\[
\mathfrak b_j=(B_V(x,y):x,y\in X_j),\qquad
\mathfrak n_j=(B_V(x,x):x\in X_j),
\]

and their valuations `b_j` and `n_j`. If the pairing is zero on `X_j`,
both valuations are `+infinity` and this source row is zero. Otherwise

\[
2\mathfrak b_j\subseteq\mathfrak n_j\subseteq\mathfrak b_j,
\qquad b_j\le n_j\le b_j+v_\pi(2).
\tag{23}
\]

These ideals are computed directly from the one actual Gram: in any
chosen basis, `b_j` is the minimum valuation of its entries, while

\[
n_j=\min\left\{
\min_a v_\pi B_V(r_{j,a},r_{j,a}),\quad
v_\pi(2)+\min_{a<b}v_\pi B_V(r_{j,a},r_{j,b})\right\}.
\tag{24}
\]

Indeed expansion of the norm gives one inclusion, and
`B(x+y,x+y)-B(x,x)-B(y,y)=2B(x,y)` gives the other and the displayed
generating set. These statements remain valid in ramified rings; no
unramified interpretation of the factor two is implicit.

Set

\[
z_j^{\rm diag}=\min_a v_\pi(Z_{j,aa}),\qquad
z_j^{\rm cross}=\min_{a<b}v_\pi(Z_{j,ab}+Z_{j,ba}),
\]

where empty or zero contributions have valuation `+infinity`. The
literal, undivided source collection is

\[
\sum_a Z_{j,aa}B_V(r_{j,a},r_{j,a})
+\sum_{a<b}(Z_{j,ab}+Z_{j,ba})B_V(r_{j,a},r_{j,b}).
\tag{25}
\]

Consequently the new actual Gram bound is

\[
\boxed{
v_\pi(\mathcal S_p^{\rm sp})\ge\mu_p,
\qquad
\mu_p=\min_j\min\{n_j+z_j^{\rm diag},\ b_j+z_j^{\rm cross}\}.}
\tag{26}
\]

It is at least as strong as the earlier uniform paired-map estimate.
Indeed if the outgoing and incoming signed costs are `d_(p,j0)` and
`d_(p,0j)`, respectively, (13) implies
`b_j>=-d_(p,j0)-d_(p,0j)`. All entries of `Z_j` are integral, and
`n_j>=b_j`. Thus `mu_p>=-r_p(J_p)` with the preceding notation.
It can improve that bound through the restricted actual Gram, its norm
ideal, and the complete collected source coefficients.

Inserting it in the unchanged exact decomposition
`S=S_p^sp+p R_p` gives

\[
\boxed{
v_\pi\!\left(c^2\ell_0(F_h-X_h)\right)\ge
\min\left\{
\mu_p,\quad v_\pi(p)-2\Gamma(D_{\rm rat}),\quad
v_\pi(p)+\delta-\Gamma(D_0)\right\}.}
\tag{27}
\]

Here `D_rat=23h-3-epsilon_3-kappa`, `D_0=3h-kappa-1`, and `J_p` is the
full sparse-word cutoff, including the exceptional ternary added grade.
The last term still uses one original paired map and the other original
scalar `c`. The new adjunction creates no extra top or neutral coevaluation
and does not alter any of these remainder costs.

At two, a possible norm gain is useful only when the collected cross
coefficient has the corresponding divisibility. In particular symmetric
`Z_j` supplies cross coefficient `2Z_(ab)`, but actual symmetry of the
**Gram** in (19) does not imply symmetry of the prescribed source matrix
or divisibility of `Z_(ab)+Z_(ba)`.

## 6. A retained original coefficient rules out an automatic factor two

Only the already used complete coefficient configuration
`(n,m,kappa,p)=(1,5,1,2)` is needed to check this particular tempting
inference. At middle offset `j=16`, the complete original word coefficient
has

\[
w_{16}(4,8)=0,\qquad w_{16}(8,4)\equiv1\pmod2.
\tag{28}
\]

The second residue comes from the complete original `a=5` row; all four
other `a=6,7,8,9` contributions are even. The checker retains its exact
rational value from the original endpoint-plus-raised-state compiler.
No singular tail is removed.

For the section coordinates `s=15,t=17`, formula (16) shows that only
the two ordered pairs in (28) can contribute an odd coefficient to the
collected cross term. The original word support `J_0=q+q'+2<=16` forces
`q+q'<=14`; the two section nonnegative-index and parity conditions then
leave only `(8,4)` and `(4,8)`.
Thus the original sparse-source matrix in this exact presentation obeys

\[
\boxed{
\mathsf C_{15,17}^{(16)}+
\mathsf C_{17,15}^{(16)}\equiv1\pmod2.}
\tag{29}
\]

The primitive square occurs at `j=0` and does not change this coefficient.
The top diagonal correction is still present in the original word
presentation and in the retained full remainder; it has not been
discarded to obtain (29). This is a coefficient-level limitation of
claiming an automatic factor two from Gram symmetry. It does not assert
that the corresponding actual Gram entry is odd, that the section
vectors are independent, or that further actual VOA relations cannot
cancel the complete source. It is not a VOA counterexample or a family
divisibility scan.

## 7. Verification and remaining arithmetic

The [checker](../script/check-twisted-pair-gram.py) and its
[record](../output/twisted-pair-gram-check.json) verify the formal cover
inversion as a polynomial identity in the cover exponent, the full
integer adjunction convolution, the endpoint mode shift, and the exact
section adjunction on complete monomial polynomial carriers. They also
recompute (28)–(29) from the original complete compiler, retaining every
contribution to that coefficient. None of these checks assigns arbitrary
values to actual VOA observations.

The principal new facts are (8), (11)–(14), and the explicit full-source
Gram (18)–(22). They remove the independent observable-family calculation
and expose the actual quadratic arithmetic, with no integral
self-duality assumption. The actual covariant rows, restricted Gram
norms, and complete numerator still require further estimates. The
ordinary physical-square traces and the exterior/secondary combination
are separate retained parts of the original problem. Universal
Lin–Pei divisibility remains open.
