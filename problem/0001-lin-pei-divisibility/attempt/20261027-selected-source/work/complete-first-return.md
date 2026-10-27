# Complete odd-primary first return and the six low observations

Research date: 2026-10-28 (Asia/Shanghai), continuation batch 7. The source
remains read-only at `adaae4f7dae63e75d0921576afbdae399a83a47b`. This note
completes the remaining original low observation

\[
U=\ell_0(C_3{}_1C_3)-\ell_0(C_3{}_3C_3).
\tag{1}
\]

The full nonabelian three-current component is included. The answer below
is a scalar formula using a fixed list of at most six-current bracket
forests and explicit binomial sums. No unevaluated vertex mode, coordinate
derivative, unspecified current correlator or higher-primary OPE tensor
remains in the formula. It introduces no inverse metric on `V_2` or any
higher seed grade.

The functional is the physical **permutation-twisted seed vacuum**.
It is not an ordinary graded trace on the untwisted tensor orbifold.
All pairings are the original bilinear forms; positivity or unitarity
is not assumed. The final divisibility target remains `12 | n dim V_n`.

## 1. The scalar to compute

Retain the previous original states and observations

\[
a=C_2,\qquad b=C_3,\qquad Q=2b-Ta,\qquad
A=\ell_0(a_1a),\qquad P=J^{23}_1,
\tag{2}
\]

and put

\[
S=\ell_0(Q_1Q)-\ell_0(Q_3Q).
\tag{3}
\]

The actual odd primary `Q` has weight three. The previously proved
integral change-of-variables identity is

\[
\boxed{4U=S-A-8P.}
\tag{4}
\]

On the physical lowest line, the reverse-ordered product in
`[Q_3,Q_1]` vanishes. Applying the current self-return interpolation,
or the weight-three skew identities directly, gives

\[
\boxed{S=J^{QQ}_1,\qquad
Q_3Q_1\mathbf1_{\rm tw}=S\mathbf1_{\rm tw}.}
\tag{5}
\]

Here the right side denotes the operator return on the actual twisted
lowest vector, not a product in the ordinary vacuum VOA. Formula (5)
allows a direct two-insertion vacuum calculation without constructing
a weight-four Riesz state using an unspecified higher Gram matrix.

## 2. Complete source tensors and their root-coordinate fields

Keep `m>max(2n,3)` prime, `epsilon=(-1)^(nm)`, the original scalar `c`,
and `g=V_1`. In a current lattice basis `e_a`, write

\[
\kappa(x,y)=x_1y,\qquad [x,y]=x_0y,\qquad
B_g=-\kappa,\qquad (B^{ab})=(B_g(e_a,e_b))^{-1}.
\tag{6}
\]

Set `zeta=zeta_m`. As in [Complete low returns](current-low-returns.md),
let `Z_r=(z Psi'(z))|_(z=zeta^r)` and let

\[
F_{ijk}=F_n(-;\zeta^{i-k},\zeta^{j-k})\qquad(i<j<k)
\tag{7}
\]

be the **complete actual** alternating three-current trace reconstructed
in [Three-current reconstruction](current-three-point-reconstruction.md).
For every two- or three-element slot subset `I`, define a contravariant
current tensor, excluding the common original scalar, by

\[
\boxed{
\begin{aligned}
\mathcal T_{ij}^{ab}&=Z_{j-i}B^{ab},&&i<j,\\
\mathcal T_{ijk}^{abc}&=2(F_{ijk}^{\sharp})^{abc},&&i<j<k.
\end{aligned}}
\tag{8}
\]

The sharp raises all three indices using the original `B_g`. The actual
state `Q` is `epsilon c/m^3` times the sum of the derivative difference
`(Te_a)^(i)e_b^(j)-e_a^(i)(Te_b)^(j)` with the first tensor in (8), and
the three-current state with the second tensor. Every unordered subset
occurs once. There is no additional orbit average or `1/3!`.

For a balanced seed field `J_x(z)=zY(x,z)`, put `D_z=z partial_z`.
The original permutation coordinate gives, in an insertion at `z=u^m`,

\[
Y^{\rm tw}(x^{(i)},z)=\frac{z^{-1}}mJ_x(\zeta^i u),
\tag{9}
\]

while a derivative current contributes
`m^-2 z^-2(D-m)J_x`. In the derivative **difference** of (8), the two
`-m` terms cancel exactly. Thus every complete source block contributes
`m^-3 z^-3`, with the differential tag

\[
\mathscr D_I=
\begin{cases}
D_1-D_2,&|I|=2,\\
1,&|I|=3.
\end{cases}
\tag{10}
\]

The current labels in (10) are the two ordered positions of the block.
Consequently the full twisted field has common factor
`epsilon c m^-6 z^-3`. This keeps both the original source `m^-3`
and the weight-three coordinate `m^-3`; it does not discard a lower
coordinate term before taking the required difference.

For two source blocks `I,J`, write `r=|I|`, `s=|J|`, and label the
current insertions `1,...,r+s`, with the first block first. Put the first
root shell at positions `alpha_v=zeta^(I_v)` and the second at
`t beta_v=t zeta^(J_v)`. The coefficient of `t^m` in their balanced
vacuum kernel is the return of physical height one: a seed grade `m`
contributes one unit of twisted conformal height. Formula (5) therefore
has overall factor `c^2/m^12`. The finite formula in the next sections
evaluates this coefficient explicitly; it does not ask for data on
the full seed grade `V_m`.

## 3. A fixed nonrecursive forest formula for current vacuum kernels

For `N` ordered labels, define a finite set `F_N` as follows. Partition
`{1,...,N}` into blocks of size at least two. In each block, join its
two largest labels `p<q` by a **double-pole edge** of exponent two.
Every other label `i` chooses one larger label in its block as parent;
join them by a simple-pole edge of exponent one. Orient every edge
from its smaller to its larger endpoint. There are

\[
|\mathcal F_2|=1,\quad |\mathcal F_3|=2,\quad
|\mathcal F_4|=9,\quad |\mathcal F_5|=44,\quad
|\mathcal F_6|=265.
\tag{11}
\]

Each forest `F` defines an explicit integral multilinear Lie tensor
`L_F(x_1,...,x_N)`. Along a simple edge `i->j`, merge its incoming
current into the current at `j` by the bracket `[x_i,x_j]`, in increasing
order of the eliminated labels. At each terminal double edge use
`kappa` on the two resulting currents; multiply over components.
Equivalently this is the contraction of the original structure
constants on the simple edges and the original current form at the
double edges. For example, the two three-vertex forests give
`kappa([x_1,x_2],x_3)` and `kappa(x_2,[x_1,x_3])`.

The full balanced vacuum kernel is exactly

\[
\boxed{
\left\langle\prod_{v=1}^N J_{x_v}(z_v)\right\rangle_0
=\sum_{F\in\mathcal F_N}
L_F(x_1,\ldots,x_N)
\frac{\prod_v z_v}{\prod_{e=(p,q)\in F}(z_p-z_q)^{d_e}},}
\tag{12}
\]

where `d_e=1` or `2` as above. This formula has no unknown correlator
on its right side.

For a proof, the current vacuum Ward identity removes the smallest
remaining label by either a central double pole paired with another
label, or a simple pole which brackets it into a larger label. Following
these choices produces exactly the displayed forests. In each connected
component the two labels left for the central contraction must be its
two largest labels. Conversely every displayed forest makes a unique
sequence of such Ward choices. This proves (12) including all signs
and multiplicities. At `N=3` it reduces to
`t(x,y,z) z_1 z_2 z_3/[(z_1-z_2)(z_1-z_3)(z_2-z_3)]`, agreeing with the
previous physical three-current normalization.

Only `N=4,5,6` will enter the complete return. Formula (12) uses the
affine current OPE alone. It applies to the current subalgebra of the
actual VOA without requiring freeness, semisimplicity or a positive
invariant form.

## 4. Remove the coordinate derivatives explicitly

The numerator of each forest term in (12) has degree one in every
current variable. Its Euler difference `D_i-D_j` therefore vanishes.
If both source blocks have size two, the two Euler differences have
disjoint variable supports, so neither differentiates a numerator
factor introduced by the other. This gives a short, explicit decoration
of the fixed forests with no remaining differential operator.

For an oriented edge `e=(p,q)`, put
`epsilon_(e,p)=1`, `epsilon_(e,q)=-1`. A size-two outer block has
`sigma_1=1,sigma_2=-1`; a size-two inner block has
`tau_(r+1)=1,tau_(r+2)=-1`. All other entries are zero. The allowed
decorations and weights are:

| Source block sizes | Decoration | Weight `w` |
| --- | --- | --- |
| `(3,3)` | No hit | `1` |
| One block has size two | Choose an edge `e` and its endpoint `v` in that block | `-d_e sigma_v epsilon_(e,v)` (or the same formula with `tau`) |
| `(2,2)` | Choose `(e,v)` at the outer block and `(f,w)` at the inner block | `d_e(d_f+1_(e=f)) sigma_v tau_w epsilon_(e,v) epsilon_(f,w)` |

For every hit at `(e,v)`, raise the exponent of that edge by one and
raise the numerator exponent of that vertex by one. Denote the resulting
edge exponents by `d'_e` and vertex exponents by `a_v`. An unhit vertex
has `a_v=1`. The factor `d_e(d_e+1)` when both hits use one edge is
essential; no repeated-edge derivative term is omitted.

This table is a closed list with at most two choices of edge endpoints.
It is simply the explicit expansion of (10) applied to (12).

## 5. The exact binomial scalar for a decorated forest

For one decoration, put `eta_v=alpha_v` for outer vertices and
`eta_v=beta_v` for inner vertices. Split the edges into outer internal,
inner internal, and crossing sets `E_o,E_i,E_x`. Every crossing edge is
oriented from an outer vertex `p` to an inner vertex `q`. Set

\[
b=\sum_{v>r}a_v-\sum_{e\in E_i}d'_e,\qquad
\rho_e=\eta_q/\eta_p\quad(e=(p,q)\in E_x),
\tag{13}
\]

and define the following **explicit scalar**, with an empty sum equal
to zero when its constraint has no solution:

\[
\boxed{
\begin{aligned}
\mathscr B_m(a,d';I,J)
={}&
\frac{\prod_v\eta_v^{a_v}}
 {\displaystyle
  \prod_{e=(p,q)\in E_o\cup E_i}(\eta_p-\eta_q)^{d'_e}
  \prod_{e=(p,q)\in E_x}\eta_p^{d'_e}}\\
&\times
\sum_{\substack{k_e\ge0\ (e\in E_x)\\
                 \sum_{e\in E_x}k_e=m-b}}
\prod_{e\in E_x}
\binom{k_e+d'_e-1}{d'_e-1}\rho_e^{k_e}.
\end{aligned}}
\tag{14}
\]

For no crossing edges the empty product is one, and the summation is
one precisely when `m-b=0`. Thus (14) covers that case without a
limiting convention.

To verify (14), substitute `z_v=eta_v` on the outer shell and
`z_v=t eta_v` on the inner shell. The monomial becomes `t^b` times
the displayed prefactor and
`prod_(e in E_x)(1-rho_e t)^(-d'_e)`. The ordinary binomial identity
gives exactly the finite sum in (14). In particular the formula leaves
no coefficient extraction to perform symbolically.

All entries of (14) are tame-integral. Internal differences are between
distinct `m`-th roots and hence are units at the arithmetic primes two
and three. The other denominators are powers of roots, and every
binomial coefficient is integral. This observation is also why no
extra `12`, `24` or `480` from a general weight-four coordinate
expansion survives in the complete primary kernel.

For a forest `F`, write

\[
\mathscr K_m(F;I,J)
=\sum_{\text{decorations in Section 4}}
w\,\mathscr B_m(a,d';I,J).
\tag{15}
\]

Equations (11), (14) and the explicit decoration table constitute a
fixed scalar formula for `Kcal_m`; none of its inputs is a vertex mode.

## 6. The complete actual S and U

For source subsets `I,J` of sizes `r,s`, define the invariant scalar
contraction

\[
\mathscr I_F(I,J)
=\sum_{a_1,\ldots,a_r,b_1,\ldots,b_s}
\mathcal T_I^{a_1\cdots a_r}
\mathcal T_J^{b_1\cdots b_s}
L_F(e_{a_1},\ldots,e_{a_r},e_{b_1},\ldots,e_{b_s}).
\tag{16}
\]

The sum uses the actual tensors (8), so it retains both nonabelian
three-current sources in the `(3,3)` channel. It is invariant under
changes of the supplied current basis. Its factors are the original
bracket, current form, inverse current form and complete `F_n`.

The remaining primary first return is now

\[
\boxed{
S=\frac{c^2}{m^{12}}
\sum_{r,s\in\{2,3\}}
\sum_{\substack{I\subset\mathbb Z/m\mathbb Z, |I|=r\\
                J\subset\mathbb Z/m\mathbb Z, |J|=s}}
\sum_{F\in\mathcal F_{r+s}}
\mathscr I_F(I,J)\,\mathscr K_m(F;I,J).}
\tag{17}
\]

Each subset is written in increasing order for (8) and (16). The two
source subsets may meet in any number of slots. Crossing edges with
equal root phases cause no difficulty in (14): their ratio is one and
their binomial coefficient is still the displayed integer.

Combining (17) with the already explicit `A,P` gives the original last
observation:

\[
\boxed{
4U=\frac{c^2}{m^{12}}
\sum_{r,s,I,J,F}\mathscr I_F(I,J)\mathscr K_m(F;I,J)
-A-8P.}
\tag{18}
\]

The source sign disappears only because it occurs twice. Both tensors
in (16) exclude `c`, and (17)–(18) retain exactly the original `c^2`.
There is no replacement conductor or second independent source
normalization.

The proof of (17) is the composition of the exact root field (9)–(10),
the current Ward identity (12), the complete derivative decoration,
the binomial evaluation (14), and the actual height-one identification
(5). It computes the full scalar at arbitrary allowed `m,n`; it is not
an existence assertion that a finite current-mode algorithm could
eventually compute it.

## 7. Original exterior-metric costs and the remaining residue

Let `delta_cur` clear the original inverse current Gram matrix and
`delta_wedge3` clear its `3 by 3` minors. The complete covariant form
`F_ijk` is integral by the preceding reconstruction. Raising an
alternating three-form uses these minors: for each ordered output
triple, its coefficient is a sum of integral form coefficients times
`3 by 3` minors of the inverse matrix. Hence

\[
\pi^{\delta_{\rm cur}}Z_{j-i}B^{ab}\in R,
\qquad
\pi^{\delta_{\wedge3}}(F_{ijk}^{\sharp})^{abc}\in R.
\tag{19}
\]

No division by `3!` is used in (19). The factor two in the three-current
source is retained separately. The Ward tensors in (16) are integral,
and every scalar (15) is tame-integral. Separating the four source
channels in (17) therefore gives the following sufficient bound at
their **original** metric costs:

\[
\boxed{
S\in c^2\left(
\pi^{-2\delta_{\rm cur}}R
+2\pi^{-(\delta_{\rm cur}+\delta_{\wedge3})}R
+4\pi^{-2\delta_{\wedge3}}R\right).}
\tag{20}
\]

Writing `e_2=v_pi(2)` and

\[
\gamma=\max\{0,\delta_{\rm cur},\delta_{\wedge3}-e_2\},
\tag{21}
\]

one convenient consequence is

\[
\boxed{\pi^{2\gamma}S\in c^2R.}
\tag{22}
\]

This bound is obtained before any cancellation among the Lie tensors.
It is not asserted optimal, and (17) can yield stronger actual
valuations. It does preserve the exterior improvement over charging
three arbitrary inverse-Gram factors for each alternating source.
It also keeps the dyadic factor two already present in each complete
three-current source. The original `c` is independent of both metric
costs.

Let `R_U` denote the explicit right side of (18). Then

\[
\boxed{U\in R\quad\Longleftrightarrow\quad R_U\in4R.}
\tag{23}
\]

At the ternary prime four is a unit. At the dyadic prime the exact
factor four remains a required residue; the scalar formula does not
discard it. In particular an integral value of `S` alone does not
prove the original `U` integral.

## 8. Independent complete nonabelian check

The [checker](../script/check-complete-first-return.py) evaluates (17)
from the nonrecursive forest tensors and explicit binomial convolutions.
It then computes the original tensor-current product `Q_1Q` directly
using the affine commutator and PBW rewriting from the previous batch.
The independent [physical weight-four functional](physical-weight-four-functional.md)
evaluates the resulting state in its actual root coordinate, retaining
every coordinate term.
The old weight-two evaluator independently supplies `ell_0(Q_3Q)`.
Thus the second calculation does not use the forest formula to obtain
the mode product or the weight-four vacuum value.

Only one complete fixture is needed for this normalization check:
`(m,n,k,c)=(5,1,6,2)` with the nonabelian affine `sl_2` current data.
Its current metric is nonunit at both arithmetic primes, and its
complete `Q` has 120 nonzero PBW terms. The product `Q_1Q` has 1055
terms in all five possible occupied-slot weight distributions:

| Slot weights | PBW terms |
| --- | ---: |
| `(1,1,1,1)` | 95 |
| `(2,1,1)` | 570 |
| `(2,2)` | 180 |
| `(3,1)` | 180 |
| `(4)` | 30 |

Every coefficient is an exact rational in the cyclotomic quotient;
no floating arithmetic is used. The independent values are

\[
\begin{aligned}
\ell_0(Q_1Q)&=\frac{182334944}{3955078125},\\
\ell_0(Q_3Q)&=\frac{2383904}{52734375},\\
S&=\frac{3542144}{3955078125},\\
U&=\frac{34512750869}{15820312500}.
\end{aligned}
\tag{24}
\]

The forest evaluation gives exactly the same `S`; the complete `A,P`
formulas then give the displayed original `U`. The
[record](../output/complete-first-return-check.json) retains the four
source-channel sums, all five physical weight-four contributions and
the original exterior-metric costs. These are coefficient-algebra
normalization fixtures, not asserted holomorphic VOA realizations or
counterexamples to the divisibility statement.

## 9. What is now complete

Together with [Current fusion return](current-fusion-return.md),
[Odd-primary top return](odd-primary-top-return.md), and
[Complete low returns](current-low-returns.md), this evaluates all six
original low observations `(A,B,P,U,V,W)` for the complete actual
`C_2,C_3`. Their integer-valued interpolation therefore gives explicit
scalar formulas for every positive-height two-insertion return in
those two source weights.

This closes the previously stated weight-four calculation gap. It
does not establish that the actual metric costs are always absorbed by
the original conductor, that all six residual memberships hold, or that
the higher source weights and remaining native source rows have the
required divisibility. Those arithmetic and higher-source questions
remain part of the global target.
