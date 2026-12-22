# A uniform vertical budget with arbitrary reducible pencil fibers

Date: 2026-10-28, Asia/Shanghai. Status: new numerical allocation theorem proved; the whole-path consequence uses the source unit's MMP and smoothing formulas together with the companion terminal-topology theorem. The two involutions may generate an infinite group; the pencil need not have a section, and its fibers may be reducible.

## The geometric conclusion

Use the actual smooth projective semistable K3-path setting, with the two ordinary cap MMPs selected by one ample rational divisor on the central path. Suppose that both terminal Mori morphisms are conic fibrations, both actual boundary maps
\[
h_i:S\longrightarrow B_i,\qquad i=1,2,
\]
are finite, and their deck involutions preserve a common primitive nef class \(F\) with \(F^2=0\). Assume that **both involutions act nontrivially on the base** of the resulting genus-one pencil \(p:S\to\mathbb P^1\).

Let \(M\) and \(G\) be the full original cap/link occurrence mass and weighted normalization genus. Then
\[
\boxed{M\le272,\qquad G\le8.} \tag{RP1}
\]
Every original occurrence, its coefficient, and every repetition is included. The theorem allows every reducible and nonreduced Kodaira fiber. A nonreduced fiber here is not a multiple fiber: its component multiplicities may differ, but their greatest common divisor is one.

Write \(R_i\) for the reduced ramification divisor and \(D_i=h_i^*\Delta_i\) for the **complete divisor pullback** of the conic discriminant. The proof constructs a positive numerical functional \(\ell\) on vertical divisor classes, normalized by \(\ell(F)=1\), and proves the stronger joint budget
\[
\boxed{2\ell(A_1+A_2)+\ell(D_1+D_2)\le16.} \tag{RP2}
\]
For an effective vertical divisor \(D=\sum a_C C\), set
\[
M(D)=\sum a_C,\qquad G(D)=\sum a_C g(\widetilde C).
\]
The same argument gives
\[
\boxed{2M+M(D_1+D_2)\le544,
\qquad 2G+G(D_1+D_2)\le16.} \tag{RP3}
\]

The new step is to adjust each actual base term by a signed vertical divisor so that both adjusted classes have identical prescribed degrees on every fiber component. Their difference then pairs trivially with all vertical corrections. This restores the negative-square argument without treating individual components as whole fibers.

## Inputs and scope

The source remains commit \(8fd695b4692cba500887221f9a827c61d0c0cb93\) of TheorySwampland/calabi-yau-threefold. The actual allocations are supplied by [the polarized cap MMP, (KPM4), (KPM19)–(KPM22)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-cap-polarized-mmp.md):
\[
\begin{aligned}
A_1&=n_1+b_1-b_2\ge0,\\
A_2&=n_2+b_2-b_1\ge0,\\
A_1+A_2&=\sum_\alpha c_\alpha C_\alpha,
\qquad c_\alpha\ge1/r,
\qquad r=\operatorname{lcm}(1,\ldots,20).
\end{aligned} \tag{RP4}
\]
The \(b_i\) are nef and \(\sigma_i\)-invariant. All allocation and trace equalities below are numerical equalities unless explicitly stated otherwise. Their effective sides retain the actual divisor representatives and their coefficients. The occurrence list on the last line is the source list, not a replacement by distinct support curves.

The [common-pencil general-fiber theorem](common-pencil-cap-fiber.md), especially (PF8)–(PF11), proves under the present two nontrivial base actions that
\[
F n_1=F n_2=0,\qquad
A_1,A_2,D_1,D_2\text{ are vertical}. \tag{RP5}
\]
Its proof did not assume irreducible pencil fibers. The finite-boundary hypothesis gives smooth terminal \(W_i,B_i\), and the full trace identity is
\[
n_i+\sigma_i^*n_i=4R_i-D_i. \tag{RP6}
\]
See [the full-discriminant note](full-discriminant-allocation.md) and [source conic identity (CB6)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-conic-base-bound.md).

The normal classes \(n_i\) themselves are only known to lie in \(F^\perp\). They are not assumed to belong to the vertical subspace. In particular, the proof does not average them over a finite permutation action on fiber components.

## A positive functional on the whole vertical subspace

Let a fiber have its full scheme divisor
\[
T_t=\sum_{j=1}^{k_t}m_{tj}C_{tj}\sim F,
\qquad m_{tj}\in\mathbb Z_{>0},
\qquad s_t=\sum_jm_{tj}. \tag{RP7}
\]
Define on every vertical prime
\[
\ell(C_{tj})=\frac1{s_t}. \tag{RP8}
\]
In particular \(\ell(C)=1\) for an irreducible fiber, and
\[
\sum_jm_{tj}\ell(C_{tj})=1.
\]
The choice assigns equal positive weights to the prime components in a given fiber, while retaining their scheme multiplicities in the normalization. It is invariant under every automorphism preserving the pencil, including those that permute its fibers.

### Numerical well-definedness

Let \(V\subset\operatorname{NS}(S)_{\mathbb R}\) be the span of \(F\) and all components of the finitely many reducible fibers. For each such fiber, its intersection matrix
\[
I_t=(C_{tj}C_{tk})_{j,k}
\]
is negative semidefinite with kernel exactly \(\mathbb R(m_{t1},\ldots,m_{tk_t})\). These statements apply without a section: see [Huybrechts, Chapter 11, Definition 1.1 and Proposition 1.6](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf).

Suppose
\[
aF+\sum_t\sum_j a_{tj}C_{tj}\equiv0.
\]
Pairing with every component of a fixed fiber shows that its coefficient vector is a multiple of \((m_{tj})_j\). Distinct fibers have zero intersection. The putative relation therefore reduces to a scalar multiple of \(F\); that scalar vanishes since \(F\ne0\). Thus the sole relations among these generators are generated by the equalities \(\sum_jm_{tj}C_{tj}=F\). Formula (RP8) respects all of them. It consequently defines a genuine linear functional
\[
\ell:V\longrightarrow\mathbb R,\qquad \ell(F)=1. \tag{RP9}
\]
Every vertical prime belongs to \(V\), including the infinitely many irreducible fibers, whose numerical class is \(F\).

### Uniform comparison with coefficients and genus

The component lattices of the reducible fibers give an orthogonal negative definite sum in \(F^\perp/\mathbb RF\). This space has dimension \(\rho(S)-2\le18\). Hence
\[
\sum_{t\text{ reducible}}(k_t-1)\le18. \tag{RP10}
\]
The multiplicities in [Huybrechts, Chapter 11, Theorem 1.9 and its Kodaira table](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf) now give:

| Fiber type | Number of components | Sum \(s_t\) of multiplicities | Bound needed here |
| --- | ---: | ---: | ---: |
| \(I_0,I_1,II\) | \(1\) | \(1\) | \(s_t=1\) |
| \(I_n\), \(n\ge2\) | \(n\) | \(n\) | \(n\le19\) |
| \(III\) | \(2\) | \(2\) | \(s_t=2\) |
| \(IV\) | \(3\) | \(3\) | \(s_t=3\) |
| \(I_n^*\), \(n\ge0\) | \(n+5\) | \(2n+6\) | \(n\le14\), so \(s_t\le34\) |
| \(IV^*\) | \(7\) | \(12\) | \(s_t=12\) |
| \(III^*\) | \(8\) | \(18\) | \(s_t=18\) |
| \(II^*\) | \(9\) | \(30\) | \(s_t=30\) |

Therefore every vertical prime satisfies
\[
\frac1{34}\le\ell(C)\le1. \tag{RP11}
\]
The components of a reducible fiber are smooth rational curves. An irreducible fiber has arithmetic genus one, so its normalization genus is at most one. It follows, term by term, that for every effective vertical divisor or occurrence list,
\[
M(D)\le34\ell(D),\qquad G(D)\le\ell(D). \tag{RP12}
\]
These comparisons count coefficients and do not require the support to be reduced.

## Equalizing the component degrees

The following lemma is useful beyond the particular finite-cover trace (RP6).

**Vertical trace lemma.** Suppose \(\sigma_i\) are involutions preserving the pencil, \(b_i\) are invariant classes with
\[
b_1F=b_2F=u>0,
\]
and
\[
A_1=n_1+b_1-b_2\in V,\qquad
A_2=n_2+b_2-b_1\in V,
\qquad
n_i+\sigma_i^*n_i=K_i\in V. \tag{RP13}
\]
No effectivity of \(K_i\), and no verticality of \(n_i\), is assumed. There are \(\sigma_i\)-invariant signed vertical real divisors \(r_i\) such that, for \(q_i=b_i+r_i\),
\[
q_i C=u\ell(C)\quad\text{for every vertical prime }C. \tag{RP14}
\]
Writing \(e=q_1-q_2\), one has
\[
\boxed{2\ell(A_1+A_2)
=\ell(K_1+K_2)+\frac{2e^2}{u}
\le\ell(K_1+K_2).} \tag{RP15}
\]

**Construction of the corrections.** On a reducible fiber, solve
\[
I_t x_{it}
=\left(\frac{u}{s_t}-b_iC_{tj}\right)_{j=1}^{k_t}. \tag{RP16}
\]
The right side is orthogonal to the kernel vector:
\[
\sum_jm_{tj}\left(\frac{u}{s_t}-b_iC_{tj}\right)
=u-b_iF=0.
\]
Since \(I_t\) is symmetric and its kernel is precisely that vector, a solution exists. Sum the corresponding signed component divisors over all reducible fibers. They have zero intersection with every other fiber and with \(F\). On an irreducible fiber the desired equality already holds.

This constructs some vertical correction \(r_i^0\). Replace it by
\[
r_i=\tfrac12(r_i^0+\sigma_i^*r_i^0).
\]
The involution preserves the finite set of reducible fibers and the multiplicity sums \(s_t\); it also fixes \(b_i\). Thus both summands satisfy the same component-degree requirements. This averaging preserves (RP14) and makes \(r_i\), and hence \(q_i\), invariant. Only averaging over the individual involution is used.

The auxiliary \(q_i\) need not be nef. They are used through their prescribed positive degrees on vertical curves and their own involution invariance; neither ampleness nor membership in a common invariant nef cone is needed.

**Energy identity.** Put \(d=b_1-b_2\). From (RP14), \(e\) is orthogonal to \(V\). Since
\[
e-d=r_1-r_2\in V,
\]
one obtains
\[
e d=e^2. \tag{RP17}
\]
Also \(eF=0\). The intersection form on \(F^\perp\) is negative semidefinite, so \(e^2\le0\). Pairing each trace in (RP13) with its invariant \(q_i\) gives
\[
2q_i n_i=q_iK_i=u\ell(K_i).
\]
Now
\[
\begin{aligned}
u\ell(A_1+A_2)
&=q_1A_1+q_2A_2\\
&=q_1n_1+q_2n_2+(q_1-q_2)d\\
&=\frac u2\ell(K_1+K_2)+e^2.
\end{aligned} \tag{RP18}
\]
Division by the strictly positive \(u\) proves (RP15). This calculation retains the whole-fiber direction as well as the root-component directions.

## Applying the trace lemma to the actual caps

By (RP4)–(RP5),
\[
b_1F=b_2F=u.
\]
The fact that \(u>0\) is supplied by the actual central polarization. The source polarized MMP writes
\[
H_i=t_i n_i+B_i^{\mathrm{pol}}-E_i^{\mathrm{pol}},
\qquad b_i=B_i^{\mathrm{pol}}/\Theta,
\qquad \Theta>0,
\]
where \(H_i\) is ample and \(E_i^{\mathrm{pol}}\) is effective. Thus, using \(Fn_i=0\),
\[
\Theta u=B_i^{\mathrm{pol}}F=H_iF+E_i^{\mathrm{pol}}F>0. \tag{RP19}
\]
The superscript distinguishes these polarization terms from the base surfaces \(B_i\) and the conic discriminants. Mere nefness of arbitrary \(b_i\) would not justify the division in (RP18).

Use \(K_i=4R_i-D_i\) in (RP15). A fixed curve of \(\sigma_i\) lies in a fiber over a fixed point of the nontrivial base involution. There are exactly two such base points. Each \(R_i\) is reduced, so in any one fiber
\[
\ell(R_i\vert_{T_t})
=\frac{\#\{\text{fixed prime components in }T_t\}}{s_t}
\le\frac{k_t}{s_t}\le1.
\]
Consequently
\[
\ell(R_i)\le2. \tag{RP20}
\]
All discriminant terms remain effective and vertical. The exact strengthened identity is therefore
\[
\begin{aligned}
2\ell(A_1+A_2)+\ell(D_1+D_2)
&=4\ell(R_1+R_2)+\frac{2e^2}{u}\\
&\le16.
\end{aligned} \tag{RP21}
\]
This proves (RP2). Applying (RP12) proves (RP1) and (RP3).

If every pencil fiber is irreducible, \(\ell\) is just coefficient mass, no correction is needed, and (RP21) recovers the sharper \(M\le8\) from [the previous irreducible-pencil theorem](irreducible-pencil-vertical-budget.md). The new constant \(272\) is the cost of allowing arbitrary individual components; the weighted genus bound remains eight.

## Whole-path consequence

The [companion common-pencil topology theorem](common-pencil-reducible-topology.md) proves, under exactly the finite-boundary and two nontrivial base-action hypotheses used here, that
\[
b_2(W_i)=\rho(W_i)\le21,
\qquad b_3(W_i)=0. \tag{RP22}
\]
It permits all reducible fibers and does not need the present coefficient estimate. The combination closes the whole common-pencil subclass in the source path framework.

Every divisorial cap MMP step consumes at least \(1/r\) of the original mass, so both cap programs together have at most \(272r\) such steps. Define, with the source point-contraction constants,
\[
Q_{272}=\max_{0\le d\le272r}D'_d+2+19\cdot119. \tag{RP23}
\]
The [source MMP and path formulas (FT23)–(FT41)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-path-fano-terminal-bound.md) then give, for example,
\[
\boxed{
h^{1,1}(X_t)\le313+272r,
\qquad
h^{2,1}(X_t)\le29+136rQ_{272}.
} \tag{RP24}
\]
Indeed the cap second-Betti sum is at most \(42+272r\), the link contribution is at most \(272\), and the path formula subtracts at least one. For \(h^{2,1}\), the terminal third-Betti contributions vanish, the combined cap/link genus contributes at most eight, point contractions contribute at most \(136rQ_{272}\), and the remaining K3 restriction contribution is at most 21.

The constants are qualitative and deliberately coarse. No explicit value of the source \(D'_d\) and no independent reproof of its threefold MMP topology theorem is claimed. The new coefficient and genus bounds are independent of these imported topology assertions.

## Remaining boundary of the result

The irreducibility condition from the preceding batch has been removed completely. The generated group may be infinite, and the pencil need not have a section. The proof uses signed vertical corrections of the actual base terms, so it does not require the normal classes to be vertical or a common invariant ample class to exist.

Finite boundary maps and both nontrivial base actions remain hypotheses of the geometric theorem. The abstract trace lemma (RP15) also accepts signed vertical correction terms in \(K_i\), but obtaining those terms and the relevant topology for nonfinite maps is a separate geometric step. The mixed-action and two trivial-action cases can have horizontal occurrences and are not covered by (RP5).

Finally, this is a uniform result for degenerations already satisfying the stated source K3-path hypotheses. It does not supply such a degeneration for an arbitrary strict projective Calabi–Yau threefold, and it does not assert extension of the boundary pencil to the smoothing.
