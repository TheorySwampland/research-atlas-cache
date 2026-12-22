# Finite charged return carrier

Author derivation, continuation from `TheorySwampland/lin-pei-divisibility` at `adaae4f7dae63e75d0921576afbdae399a83a47b`. This report integrates the nine charged notes left by the interrupted forty-sixth batch and adds an exact finite carrier optimization. The universal proposition remains open. The new theorem concerns the actual finite charged maps of the vacuum-source construction and preserves its original two dual insertions.

## Adopted source result

The following are source results, not new conclusions of this continuation. Their qualifications remain in force.

| Source note | Result to retain | Remaining input |
| --- | --- | --- |
| [charged-current-polynomial-return.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-current-polynomial-return.md) | The current Fitting inverse removes the current mark on the invertible summand. The current cocycle cancels only between the complete first and secondary returns. | The generalized zero summand and raised source remain, at their actual costs. For every `n >= 2` the zero summand is nonempty because it contains `L_{-n}1`. |
| [charged-dyadic-energy-coefficient.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-dyadic-energy-coefficient.md) | The complete fixed-bracketing energy correction has dyadic clearing at most `Delta_N + v_pi(floor(N/4)!)`, replacing the former `N!` coefficient estimate. | This is a state coefficient bound, not the missing integral labelled-circle comparison; it still grows with `N`. |
| [charged-higman-physical-comparison.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-higman-physical-comparison.md) | The combined magnetic Higman residual/source differs from one ordinary Higman defect by an explicit physical-circle sum. | The ordinary defect and its lower-deck return remain. Neither displayed vacuum test was evaluated to a useful nonzero or divisible value. |
| [charged-inserted-low-state-crossing.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-inserted-low-state-crossing.md) | The first Ward matrices are ordinary actions of explicit physical states through weight at most four. | The crossing trades one charged inverse Gram for a seed inverse Gram and a model-comparison cost. The remaining diagonal moment is not forced to vanish. |
| [charged-multiple-slot-endpoint.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-multiple-slot-endpoint.md) | A finite occupancy recursion reduces every retained multiple-slot endpoint to one seed lift and an explicit physical higher-circle witness. The final primitive seed range is at most `12h-2n`. | The seed representative still needs to be a relation, and the original canonical normalization still needs proof. |
| [charged-second-placement-low-weight.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-second-placement-low-weight.md) | The complete second placement has zero weight-zero and weight-one part and an exact two-term weight-two formula, retaining both coevaluations. | Neither the weight-two formula nor its stress pairing proves a full second-placement circle relation. |
| [charged-support-gap-comparison.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-support-gap-comparison.md) | The primitive support gap removes exactly one low-weight coordinate from the six-row carrier and supplies a collected numerator cancellation. | It does not delete the primitive source's high-weight endpoint return or change the complete secondary row. |
| [charged-vacuum-mode-carrier.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-vacuum-mode-carrier.md) | A finite actual Borcherds compiler expresses the entire vacuum return of `F_h-X_h` using four alternating original charged fields, in sectors one and two, through weight `22h+1`. | The charged module-map return cost was not bounded universally. |
| [contracted-tail-extraction-bound.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/contracted-tail-extraction-bound.md) | The correlated tail matrix has integral simultaneous extraction cutoff `(m-1)K-t+1`, or `(m-1)K+m-t+1` with a constant source row, improving both previous bounds by `2t`. | This does not convert a single coefficient estimate into a whole-family estimate or prove actual source membership. |

All nine notes have been read. No claim that they decide Lin–Pei is adopted.

## New exact carrier theorem

Let `R` be a DVR, with uniformizer `pi` and fraction field `K`. Let `E_1,E_2` be finite-dimensional `K`-spaces, with fixed full free lattices `M_1,M_2`. Let

\[
U_i:E_1\longrightarrow E_2,\qquad
V_j:E_2\longrightarrow E_1
\]

be finite families of actual maps. In the VOA application they are the retained charged mode blocks; the `V_j` already use the original one-dual clearing `c`, and the `U_i` use the original undivided positive fields. No field is rescaled in the construction below.

Let `A_2` be a unital `R`-subalgebra of `End_R(M_2)`. It can be `R I` when no neutral maps need to be carried, or the algebra generated by a specified finite family of actual integral neutral maps in the same finite window. As an `R`-submodule of a finite free matrix module, `A_2` is finite free. Choose an `R`-basis `a_1,...,a_t` of its actual image.

Define the reachable lattice

\[
L_2=\sum_{\ell,i}a_\ell U_iM_1\subset E_2.
\tag{1}
\]

It is a finite `A_2`-stable module, but need not span all of `E_2`. For a nonzero matrix on the fixed original `M_1`, let `v_min` be its smallest entry valuation. Set

\[
d=\max_{j,\ell,i}\bigl(-v_{\min}(V_ja_\ell U_i)\bigr).
\tag{2}
\]

Zero matrices contribute `-infinity`. The main case is finite `d`; the case of all zero compositions is addressed below. Equivalently, `d` is the least signed integer satisfying

\[
V_jL_2\subseteq\pi^{-d}M_1\qquad\text{for every }j.
\tag{3}
\]

### Statement

The exact optimum over all `A_2`-stable full intermediate lattices and all signed edge exponents `a,b in Z` is

\[
\boxed{
\min_{N_2,\,a,b\in\mathbb Z}\{a+b:
U_iM_1\subseteq\pi^{-a}N_2,
\ V_jN_2\subseteq\pi^{-b}M_1\}=d.
}
\tag{4}
\]

The minimum is attained with `a=0`, `b=d`. Here a negative exponent records actual divisibility, not a negative denominator-clearing cost. If the convention is instead that costs must satisfy `a,b >= 0`, the exact optimum is

\[
\boxed{\min_{N_2,\,a,b\in\mathbb Z_{\ge0}}(a+b)=\max(0,d),}
\tag{4a}
\]

with the same inclusions as (4); it is attained by the same lattice with `a=0`, `b=max(0,d)`. In particular, there exists a full `A_2`-stable lattice `N_2` with both families integral,

\[
U_iM_1\subseteq N_2,\qquad V_jN_2\subseteq M_1,
\tag{5}
\]

if and only if `d <= 0`.

This optimizes over arbitrary intermediate lattices, not only scalar homotheties of the original `M_2`. The original `M_1`, its vacuum normalization, all source fields, and their original coevaluation are fixed.

### Proof

Because `A_2` is an algebra, (1) is `A_2`-stable and is the least such module containing every `U_iM_1`. It is finite because `A_2` and `M_1` are finite.

Take any competitor `N_2,a,b` in (4). The first inclusion gives `pi^a U_iM_1 subseteq N_2`. By `A_2`-stability, `pi^a L_2 subseteq N_2`. Applying every `V_j` and the second inclusion gives

\[
V_jL_2\subseteq\pi^{-(a+b)}M_1.
\]

Thus `d <= a+b` by (3).

Conversely choose an integer `k >= 0` large enough that

\[
V_j(\pi^kM_2)\subseteq\pi^{-d}M_1
\qquad\text{for every }j.
\tag{6}
\]

There are only finitely many matrices `V_j`, so such `k` exists. The explicitly constructed full lattice

\[
\boxed{N_2=L_2+\pi^kM_2}
\tag{7}
\]

is `A_2`-stable and contains every `U_iM_1`. Equations (3) and (6) give `V_jN_2 subseteq pi^{-d}M_1`. Hence it attains `a=0,b=d`, proving (4). The equivalence (5) follows by comparison with `a=b=0` and by the attained carrier when `d <= 0`.

If every composition in (2) is zero, then `V_jL_2=0`. Construction (7) with increasing `k` attains arbitrarily negative signed return exponent. The infimum of (4) is `-infinity`, while the nonnegative clearing-cost minimum in (4a) is zero. Every alternating word containing two charged steps vanishes on `M_1`. This case causes no denominator problem.

## Actual charged application

Use the finite carrier from [charged-vacuum-mode-carrier.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-vacuum-mode-carrier.md): `h=nm`, `B=22h+1`, and the two canonical permutation-twisted module windows

\[
M_a=\mathcal M_a(B),\qquad a=1,2.
\]

Its sector-one vacuum line is fixed as `R 1`. Each `U_i` is an individual retained homogeneous mode block of an original positive top field. Each `V_j` is an individual retained homogeneous mode block of its originally cleared negative field `c v^j`. The indices here collectively include the original field label, mode, and input/output grades. There are finitely many because the original field weights are fixed and the window is finite.

Taking `A_2=R I` is already sufficient for the accepted compiler, since its complete source has alternating field order

\[
V_{j_1}U_{i_1}V_{j_2}U_{i_2}.
\tag{8}
\]

More explicitly, write the graded windows as `M_a=direct sum_lambda M_{a,lambda}`. The family `U_i` contains every retained map `P_{2,mu}(u_s)_r P_{1,lambda}` and the family `V_j` contains every retained map `P_{1,nu}(c v^t)_q P_{2,mu}`, extended by zero on the other input grade summands. The labels and indices range over the original top fields and all compatible grades in the proved window. Their number is finite because a mode index is determined by the field weight and the two grades. The original compiler preserves the full field order for both trees defining `F_h` and `X_h`; after expansion each term therefore is exactly a compatible product of four such blocks. Incompatible block products are zero. No neutral operator is inserted between these four fields, so `A_2=R I` covers every path type used in this source.

The intermediate grade blocks in this notation are the actual grades of the homogeneous word. They are not projections to the original top inserted into an OPE. All internal excursions through the proved window are retained. Because the generators `U_i` are individual homogeneous blocks and `M_1,M_2` are graded, `L_2` and the attained `N_2=L_2+pi^kM_2` are themselves graded in this application, even with `A_2=R I`.

By (2), every pair `V_jU_i` maps `M_1` into `pi^{-d}M_1`. Thus every word (8) maps it into `pi^{-2d}M_1`. Since the original compiler coefficients are integral at two and three, its entire complete source obeys

\[
\boxed{
c^2\ell_0(F_h-X_h)\in\pi^{-2d}R.
}
\tag{9}
\]

In (9), `d` retains its signed valuation meaning. If `d<0`, the conclusion is the stronger divisibility statement `c^2 ell_0(F_h-X_h) in pi^{2|d|}R`. If only a nonnegative denominator bound is desired, write `d_clr=max(0,d)` and infer the weaker but conventional statement `c^2 ell_0(F_h-X_h) in pi^{-2d_clr}R`. No negative quantity is being called a clearing cost.

This is the same two-dual clearing `c^2` as in the source; it is applied once to each negative top field. No additional inverse Gram, charge-two state field, or fractional scalar appears. It is the complete `F_h-X_h` vacuum source that is compiled, including the terms later called the common singular kernel.

If supplied neutral maps are needed as additional finite operations, replace `R I` by their actual integral matrix algebra and use (2). The same proof permits arbitrary elements of that algebra between an outgoing and returning charged field. The carrier (7) then preserves those neutral maps too.

The sufficient original-normalization premise is now `d <= 0`. More generally, (9) supplies `p^s` whenever

\[
-2d\ge s\,v_\pi(p).
\tag{10}
\]

This statement is only about the complete returned primitive state at its prescribed clearing. It does not cancel `c^2`, identify that primitive state with the physical square, or remove the full comparison's first/secondary/exterior rows. In particular it is not a proof of Lin–Pei even if (10) is verified for this source.

## Improvement over separated edge cost

Let `d_+` and `d_-` be the best entrywise bounds in the original intermediate lattice, as in the interrupted source. Since `A_2` acts integrally on that lattice,

\[
d\le d_++d_-.
\tag{11}
\]

The inequality may be strict because (2) combines the actual returning matrices before valuation. The source theorem only optimized the separated costs under scalar rescaling of `M_2`; that leaves their sum unchanged. Equation (4) identifies the exact optimal sum over all intermediate lattice changes and gives the minimizing lattice explicitly.

For strictness of this finite linear-algebra distinction, take `M_1=M_2=R^2`, `A_2=R I`, and

\[
U=\begin{pmatrix}1&\pi^{-q}\\0&1\end{pmatrix},\qquad
V=\begin{pmatrix}1&-\pi^{-q}\\0&1\end{pmatrix},\qquad q>0.
\]

Then `d_+=d_-=q`, while `VU=I` gives `d=0`. The lattice `N_2=UM_1` makes both maps integral. This example is only a finite carrier example; it is not asserted to be realized by the particular VOA charged maps.

The exact matrices (2) are unchanged by a basis change or homothety of the intermediate lattice. Their source and target are the fixed original `M_1`. Consequently a bad choice of intermediate norm can no longer be mistaken for an intrinsic returned denominator. Conversely, if `d>0`, (4) proves that no `A_2`-stable intermediate lattice with the same original sector-one lattice makes both charged families integral. Actual cancellations in the complete source beyond the separately retained pair maps may still improve (9); the theorem does not rule them out.

## Finite certificate and limit

For `A_2=R I`, (2) is an explicit finite table of two-step actual module matrices in the already proved window. All entries are derived from actual charged maps. There is no assumption about arbitrary higher grades or an eventual residual bottom bound.

For a finite supplied neutral generating list, start with `R I` and close its matrix span under those generators. Every span lies in the finite free `End_R(M_2)`, so the ascending chain terminates. A stage closed under the generators is a certificate of the whole generated algebra. An `R`-basis of that image then makes (2) a finite table. No uniform word-length or valuation bound independent of the actual matrices is claimed.

If the phrase "all neutral maps" means an unspecified infinite collection of state labels, its image is still finite as an `R`-module, but this existence argument alone is not an effective completeness certificate for a finite list. The explicit source application avoids that issue by using `A_2=R I`.

The remaining mathematical input is a useful bound on the actual returned matrices `V_jU_i` (or on their complete correlated source), at the original top clearing. The theorem does not manufacture that bound. It does establish an exact finite criterion for the carrier premise, makes its optimal intermediate realization constructive, and removes the unnecessary dependence on separately optimized one-way norms.

## Relation to a selected-source certificate

The other continuation route's polynomial certificate `C(t)u(t)=g(t) pi^a h(t)`, with `g(0)` a unit, can be applied to an actually supplied finite augmented source presentation. The charged compiler provides a finite candidate output carrier and fixed finite mode window for this vacuum return. It does not by itself supply a polynomial all-order relation matrix for the complete charged first/secondary tuple. Such a matrix must retain all original source rows and must be derived before the localization criterion is used. Neither (7) nor (9) licenses replacing that augmented matrix by its selected trace.

## Source

All inherited notes referenced above are in the pinned source directory:

<https://github.com/TheorySwampland/lin-pei-divisibility/tree/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work>.

The new theorem is the finite DVR argument (1)–(7) and its application (9), derived here. Its author check consists of the lower-bound comparison, the explicit full-lattice construction, the original two-dual count, and the strict finite matrix example. No repeated family divisibility test or unchanged proof audit was used.
