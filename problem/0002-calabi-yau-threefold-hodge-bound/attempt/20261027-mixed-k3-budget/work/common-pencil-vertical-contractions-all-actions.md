# All pencil-base actions with vertical boundary contractions

Date: 2026-10-28, Asia/Shanghai. Status: new extension of the common-pencil coefficient and topology bounds, relative to the pinned cap-MMP, index and semistable-path inputs. Both boundary maps may be nonfinite, and each deck involution may act trivially or nontrivially on the pencil base.

## The remaining geometric hypotheses

Use the actual smooth projective semistable K3 path and its two conic Mori endpoints, selected by one actual central ample rational divisor. On the transported common smooth K3 \(S\), let
\[
h_i:S\longrightarrow B_i,\qquad
n_i=\mu_i^*(T_i|_{T_i}),\qquad
A_i=n_i+b_i-b_j\ge0,\qquad i\ne j.
\tag{AC1}
\]
The \(b_i\) are the actual nef, deck-invariant normalized base terms. The full occurrence list is
\[
A=A_1+A_2=\sum_\alpha c_\alpha C_\alpha,\qquad
c_\alpha\ge1/r,\qquad r=\operatorname{lcm}(1,\ldots,20).
\tag{AC2}
\]
All equalities of divisor classes are numerical unless stated otherwise. Repeated occurrences and their complementary allocation coefficients are retained.

Suppose both lifted deck involutions \(\sigma_i\) preserve a primitive nef class \(F\ne0\), \(F^2=0\). Its complete linear system gives a genus-one pencil. Assume **every actual \(h_i\)-exceptional curve is vertical for this pencil**. There is no restriction on the two actions on its base, on reducibility of its fibers, on the existence of a section, or on finiteness of the generated involution group.

Let \(m\in\{0,1,2\}\) be the number of involutions acting trivially on the pencil base. Define
\[
T_m=8+12256m,\qquad
L_m=T_m+12240=12248+12256m.
\tag{AC3}
\]
Then
\[
\boxed{M(A)\le34L_m,\qquad
G(A)\le(1+8mr)L_m.}
\tag{AC4}
\]
The constants can be chosen independently of the surface, the marked pencil, the involution pair, the actual polarization, and the number of intermediate links.

| Number \(m\) of trivial base actions | Finite-boundary test bound \(T_m\) | Test bound \(L_m\) allowing vertical contractions | Occurrence mass \(34L_m\) |
| --- | ---: | ---: | ---: |
| \(0\) | \(8\) | \(12248\) | \(416432\) |
| \(1\) | \(12264\) | \(24504\) | \(833136\) |
| \(2\) | \(24520\) | \(36760\) | \(1249840\) |

If both boundary maps are finite, use the smaller \(T_m\) in place of \(L_m\), as proved in the [all-actions budget](common-pencil-all-actions-budget.md). The new point here is that the exceptional correction can also be absorbed with no condition on the base actions.

## Individual trace identities

The source remains
[8fd695b4692cba500887221f9a827c61d0c0cb93](https://github.com/TheorySwampland/calabi-yau-threefold/tree/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds).
The individual construction in
[orbit-root-discriminant-budget.md, (O6)–(O18)](orbit-root-discriminant-budget.md)
factors each actual boundary map as
\[
S\xrightarrow{\pi_i}\overline B_i=S/\langle\sigma_i\rangle
\xrightarrow{g_i}B_i.
\tag{AC5}
\]
Here \(\overline B_i\) is a smooth rational surface, \(\pi_i\) finite of degree two, and \(g_i\) projective birational onto a klt Q-factorial surface.

Write \(R_i\) for the reduced ramification divisor of \(\pi_i\), \(E_i\) for the reduced \(h_i\)-exceptional configuration, and \(U_i=h_i^*\Delta_i\) for the effective **total** discriminant pullback. There is a signed exceptional divisor \(D_i\) with
\[
n_i+\sigma_i^*n_i=4R_i-U_i+D_i,\qquad
\operatorname{Supp}D_i\subset E_i,\qquad
D_i\le1360E_i.
\tag{AC6}
\]
The support assertion uses the kernel of pushforward under the birational \(g_i\), not the larger kernel of the degree-two map. The coefficient bound uses the actual source normal inequalities \(n_iC\ge0\) on exceptional roots and the inverse ADE Cartan row bound \(170\). Neither step assumes a finite generated group. These inputs and their exact scope are also recalled in
[vertical-exceptional-pencil.md](vertical-exceptional-pencil.md).

The hypothesis on \(E_i\) makes \(D_i\) vertical. If the base action is trivial, \(F R_i=4\): the induced nonsymplectic involution of the general genus-one fiber has quotient \(\mathbb P^1\) and four fixed points. If the base action is nontrivial, every fixed curve lies over a fixed base point, so \(F R_i=0\). Intersecting (AC6) with \(F\) and summing gives the exact horizontal budget
\[
\boxed{F A+\frac12F(U_1+U_2)=8m.}
\tag{AC7}
\]
In particular \(FA\le8m\) and \(F(U_1+U_2)\le16m\). No individual normal is assumed vertical; when \(m>0\), horizontal occurrences are explicitly permitted.

## Corrected isotropic centers and the actual base terms

Use the numerical vertical functional of the preceding notes:
for a scheme fiber \(\sum_j m_jC_j\), put
\[
\ell(C_j)=\frac1{\sum_jm_j},\qquad\ell(F)=1.
\tag{AC8}
\]
Its numerical well-definedness and \(1/34\le\ell(C)\le1\) follow from the fiber intersection kernels and the rank bound \(\rho(S)-2\le18\), without a section.

The actual source formula is \(b_i=\Theta^{-1}h_i^*L_i\), where \(L_i\) is the nef class on the actual Mori base in [the polarized cap MMP, (KPM11)–(KPM12)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-cap-polarized-mmp.md). Thus \(b_i\) remains nef and deck-invariant when \(h_i\) is nonfinite.

The [all-actions budget](common-pencil-all-actions-budget.md) constructs, for each actual \(b_i\), a rational invariant class \(q_i\) with
\[
q_i^2=0,\quad q_iF=1,\quad q_iC=\ell(C)
\quad(C\text{ vertical}).
\tag{AC9}
\]
Writing \(u_i=b_iF\ge0\), it arranges
\[
b_i=u_iq_i+t_iF+v_i,\qquad
v_i\text{ vertical},\quad \ell(v_i)=0.
\tag{AC10}
\]
When \(u_i>0\), start with \(b_i/u_i\), correct its vertical component degrees using the semidefinite fiber matrices, average only under \(\sigma_i\), and subtract half the resulting square times \(F\). When \(u_i=0\), nefness and Hodge index give \(b_i\in\mathbb R_{\ge0}F\); start instead with any normalized invariant ample class. Thus no unsupported strict positivity of \(b_iF\) is needed in the mixed or trivial branches.

Put
\[
P_i=q_i+2F,\qquad s=q_1q_2.
\tag{AC11}
\]
Then \(P_i^2=4\) and \(P_iF=1\). For a horizontal prime \(C\) with \(a=FC\ge1\), the hyperbolic-plane decomposition gives
\[
q_iC\ge-\frac1a,\qquad P_iC\ge2a-\frac1a\ge1.
\tag{AC12}
\]
For a vertical prime \(P_iC=\ell(C)\ge1/34\). The actual rational polarization and the rational correction systems make \(P_i\) a rational class; these positive prime degrees and its positive square give ampleness by Nakai–Moishezon. Only nefness and bigness will be needed below. Also \(s\ge0\), since \((q_1-q_2)F=0\) and \((q_1-q_2)^2=-2s\).

The decomposition (AC10) and the identical vertical degree profiles give the exact cross term
\[
(P_1-P_2)(b_1-b_2)=-s(u_1+u_2).
\tag{AC13}
\]
In particular these corrected tests do not replace the actual allocations by ones from an unrelated polarization.

The same budget note proves the uniform ramification estimates
\[
P_iR_i\le
\begin{cases}
6130,&\sigma_i\text{ acts trivially on the base},\\
2,&\sigma_i\text{ acts nontrivially on the base}.
\end{cases}
\tag{AC14}
\]
These statements concern \(\pi_i:S\to\overline B_i\) and apply unchanged here. On the trivial-action side, invariant degree-zero classes restrict to two-torsion in the generic fiber's Picard group and hence are numerically vertical. Thus \(R_i-4q_i\) is vertical. The bounded root-component norm and \(R_i^2=2K_{\overline B_i}^2\le16\) give (AC14). On the nontrivial side, \(R_i\) is a reduced union in at most two fibers. Finiteness of the later \(g_i\) is not used.

## Absorbing all vertical exceptional coefficients

Every \(E_i\) is negative definite and lies in \(F^\perp\). Its span injects into \(F^\perp/\mathbb RF\), so it has at most eighteen components. Each is a component of a reducible fiber and has \(\ell(C)\le1/2\). Consequently
\[
P_iE_i=\ell(E_i)\le9.
\tag{AC15}
\]
Pair (AC6) with the invariant \(P_i\), use (AC13), and sum the actual allocations:
\[
\sum_i P_iA_i+\frac12\sum_iP_iU_i+s(u_1+u_2)
=2\sum_iP_iR_i+\frac12\sum_iP_iD_i.
\tag{AC16}
\]
All terms on the left are nonnegative. Since \(1360E_i-D_i\) is effective, ampleness of \(P_i\) and (AC14)–(AC15) imply
\[
\boxed{
\sum_i P_iA_i+\frac12\sum_iP_iU_i+s(u_1+u_2)
\le T_m+680(9+9)=L_m.}
\tag{AC17}
\]
Negative coefficients of \(D_i\) need no lower bound.

For an original occurrence \(c_\alpha C_\alpha\), let its complementary allocation weights be \(\lambda_\alpha,1-\lambda_\alpha\), and put
\[
z_\alpha=\lambda_\alpha P_1C_\alpha+
(1-\lambda_\alpha)P_2C_\alpha.
\]
Then \(z_\alpha\ge1/34\) and \(\sum_\alpha c_\alpha z_\alpha\le L_m\). This proves \(M\le34L_m\).

If \(C_\alpha\) is horizontal, (AC7) and the **original** coefficient floor give \(a_\alpha=FC_\alpha\le8mr\). For each \(i\),
\[
C_\alpha^2\le2a_\alpha P_iC_\alpha-4a_\alpha^2.
\]
Average with the complementary weights and use adjunction:
\[
g(\widetilde C_\alpha)\le
1+a_\alpha z_\alpha-2a_\alpha^2
\le(1+8mr)z_\alpha.
\tag{AC18}
\]
Here \(z_\alpha\ge1\) for a horizontal prime. For a vertical prime, its genus is zero unless it is an irreducible elliptic fiber; in the latter case \(z_\alpha=1\). Summation proves the genus bound in (AC4). The allocated coefficients \(\lambda_\alpha c_\alpha\) may be arbitrarily small and have not been assigned a false uniform lower bound.

## Descent and topology through the birational quotient

The invariant composite of the K3 pencil with the quotient of its base descends to \(\overline B_i\). Since all \(g_i\)-exceptional curves are vertical, it is constant on every connected exceptional fiber and descends further to \(B_i\). The reduced integral graph image gives a finite birational morphism to the normal \(B_i\), hence an isomorphism; this proves descent at singular base points as well. If the base quotient has degree \(a_i\in\{1,2\}\), a general downstairs fiber \(G_i\) satisfies
\[
h_i^*G_i\sim a_iF.
\tag{AC19}
\]
No assertion of descent to the original smoothing is made.

Let \(\overline\Delta_i\) be the reduced strict transform of \(\Delta_i\) in \(\overline B_i\), and
\[
Z_i=(\pi_i^{-1}\overline\Delta_i)_{\rm red}.
\]
It shares no component with \(E_i\). At every prime in \(Z_i\), the total pullback \(U_i\) has coefficient at least one; fractional coefficients on exceptional curves cause no problem. Hence
\[
\sum_iP_iZ_i\le2L_m,\qquad
\sum_iFZ_i\le16m.
\tag{AC20}
\]
Apply the birational curve interface in
[common-pencil-all-actions-topology.md](common-pencil-all-actions-topology.md).
With
\[
J_m=(68+32m)L_m,
\tag{AC21}
\]
it yields
\[
\begin{aligned}
\sum_i|e(\Delta_i)|&\le136L_m+3J_m+144m+36,\\
\sum_i\#\operatorname{Sing}\Delta_i&\le J_m+38.
\end{aligned}
\tag{AC22}
\]
The proof bounds normalization genus and defect on the smooth K3 and its smooth finite quotient, then counts contacts with the exceptional roots before contraction. It does not assert a bound on the algebraic normalization defect at singular points of \(B_i\).

The bases have \(\rho(B_i)\le20\), \(e(B_i)=2+\rho(B_i)\le22\), and at most nineteen singular points. The source boundary/index lemma gives at most nineteen singularities on each \(W_i\) and \(rK_{W_i}\) Cartier. Remove
\(\operatorname{Sing}B_i\cup f_i(\operatorname{Sing}W_i)\), at most thirty-eight points per endpoint. The source conic Euler formula applies on the remaining smooth open set, and each omitted fiber has Euler characteristic at most \(2r+1\).

Using (AC22), this gives the joint bound
\[
\sum_i|e(W_i)|
\le136L_m+4J_m+144m+466+152r.
\tag{AC23}
\]
Since \(\rho(W_i)=\rho(B_i)+1\le21\), the source terminal Betti identities imply
\[
\boxed{
\frac{b_3(W_1)+b_3(W_2)}2
\le C_m:=68L_m+2J_m+72m+277+76r.}
\tag{AC24}
\]
Equivalently \(C_m=(204+64m)L_m+72m+277+76r\). For \(m=0\), the sharper previous bound \(b_3(W_i)\le355+76r\) remains available from [the vertical-only theorem](vertical-exceptional-pencil.md). When both boundary maps are finite and \(m=0\), the exact value is still zero.

The terminal singularity and omitted-fiber arguments used here are precisely the pinned [conic-base source (CB19) and its topology section](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-conic-base-bound.md), and retain its independent-review boundary.

## Whole-path consequence and the enlarged orbit case

Set
\[
M_m=34L_m,\quad G_m=(1+8mr)L_m,\quad
Q_m=\max_{0\le d\le rM_m}D'_d+2+19\cdot119.
\tag{AC25}
\]
Both cap programs together have at most \(rM_m\) divisorial steps. The source [terminal-MMP and semistable formulas (FT23)–(FT41)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-path-fano-terminal-bound.md) give, for example,
\[
\boxed{\begin{aligned}
h^{1,1}(X_t)&\le41+(r+1)M_m,\\
h^{2,1}(X_t)&\le C_m+G_m+21+\frac{rM_m}{2}Q_m.
\end{aligned}}
\tag{AC26}
\]
No numerical value or independent reproof of the source point-contraction constants \(D'_d\) is claimed.

The negative-semidefinite orbit corollary of
[vertical-exceptional-pencil.md](vertical-exceptional-pencil.md)
now loses its base-action restriction. If the full exceptional-root orbit is a finite set with singular negative-semidefinite intersection matrix, a positive kernel vector in a connected singular block gives an effective nef square-zero class. Hodge index makes its primitive ray invariant under the whole group, and all exceptional roots are vertical. Whether zero, one or both induced base actions are trivial, the present theorem applies.

Thus common pencils with vertical exceptional loci are controlled for **all three base-action patterns**. Horizontal occurrence terms no longer leave a gap in that class. The remaining hypotheses are material: no argument here controls a boundary-exceptional curve horizontal for the common pencil, an orbit configuration with a positive direction without another reduction, or a conic pair with no applicable common pencil. Nor does this construct such a degeneration for an arbitrary target Calabi–Yau threefold. The original unconditional Hodge-bound problem remains open.
