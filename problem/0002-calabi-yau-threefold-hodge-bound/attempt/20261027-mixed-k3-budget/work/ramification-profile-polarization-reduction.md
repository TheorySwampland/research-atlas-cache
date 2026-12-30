# A common projected polarization leaves finitely many ramification-profile choices

Date: 2026-10-28, Asia/Shanghai. Status: ninth-batch symbolic reductions for actual common polarizations on the rational-ramification node-cap class. The result gives at most 55 candidate contractions for one fixed projected polarization, an isotropic-boundary condition for escaping markings, and relative intersection bounds using actual blowup coefficients. It does not turn the finite number of contact profiles into an unconditional finite set of curves. Source link inputs retain their pending independent mathematical review.

## 1. Geometric setting and conclusions

Fix one smooth canonical double cover
\[
\pi:S\longrightarrow Y
\]
of a smooth projective rational surface, with \(S\) a K3 surface and with ramification
\[
R=R_1+\cdots+R_q
\]
a disjoint union of smooth rational curves. Thus \(R_j^2=-2\), \(R=-\pi^*K_Y\), and \(1\le q\le10\). The last bound follows from
\[
\rho(Y)=10+q,\qquad
\pi^*H^2(Y,\mathbb Q)\subset\operatorname{NS}(S)_{\mathbb Q};
\]
see [the preceding restriction-rank proof, NR22–26](negative-support-restriction-rank.md).

For a smooth \((-1)\)-curve \(E\subset Y\) meeting the branch transversely at two distinct points, use the node cap \(V_E\) of [the actual polarization-ordering proof](coble-common-polarization-ordering.md). Write
\[
b_E:Y\to B_E,\qquad C_E=\pi^*E,\qquad N_{S/V_E}=2R.
\tag{RP1}
\]
Here \(C_E\) is an irreducible smooth rational curve. Its contact profile is
\[
\mathbf p(E)=(R_jC_E)_{j=1}^q\in\mathbb Z_{\ge0}^{q},
\qquad \sum_jp_j(E)=2.
\tag{RP2}
\]
There are at most \(q(q+1)/2\) possible profiles: \(2\mathbf e_j\) and \(\mathbf e_j+\mathbf e_k\).

As in the preceding batch, allow arbitrary ordinary blowups of smooth connected curves in the two cap boundaries, and arbitrary internal links in the pinned source class. Assume actual normal matching and one ample rational divisor on the resulting path. All classes are transported using the actual identifications. No smoothing assumption is needed below.

Put
\[
\mathcal W=\operatorname{span}_{\mathbb Q}\{[R_1],\ldots,[R_q]\}.
\]
If \(H_-,H_+\) are the two actual endpoint restrictions, then their orthogonal projections away from \(\mathcal W\) agree:
\[
J=H_-+\frac12\sum_j(H_-R_j)R_j
 =H_++\frac12\sum_j(H_+R_j)R_j.
\tag{RP3}
\]

**Fixed-polarization conclusion.** For one fixed \(J\), at most one curve from each profile can be the selected contraction curve of any such endpoint. Consequently
\[
\boxed{\#\{\text{eligible selected curves for this fixed }J\}
\le \frac{q(q+1)}2\le55.}
\tag{RP4}
\]
This statement permits the actual ample restrictions and the boundary blowups to vary while \(J\) is fixed. It does not fix only the K3 or only the ramification divisor.

**Escape conclusion.** Fix an ample class \(A\) on \(S\), and normalize \(AJ=1\). In any family in which the selected curve classes escape every finite set, the corresponding \(J\)'s must approach the isotropic boundary of the nef cone. In particular, for a sequence of pairwise distinct selected curves,
\[
\boxed{J^2\longrightarrow0.}
\tag{RP5}
\]
A limiting isotropic class need not be rational; no genus-one pencil is inferred solely from this limit.

**Relative-intersection conclusion.** The actual cap coefficients below give positive numbers
\[
x_\pm=a_\pm-\varepsilon_\pm>0.
\]
Let \(L\ge0\) be the total orbit degree of the path polarization on the internal links. If \(E_-\ne E_+\), put
\[
I=E_-E_+\ge0,\qquad
s=\frac12\|\mathbf p(E_+)-\mathbf p(E_-)\|_1\in\{1,2\}.
\]
Then
\[
\boxed{
I+1<
\frac{s(a_-+a_++2L)}{x_-+x_+}.
}
\tag{RP6}
\]
An exact coefficient version is proved below. If no additional cap boundary blowups are made, it improves to
\[
\boxed{
I+1<\frac{2sL}{x_-+x_+}.
}
\tag{RP7}
\]
Thus in this latter subclass \(x_-+x_+\ge4L\) excludes every distinct pair, including different profiles.

The ratio in (RP6) is invariant under rescaling the actual common polarization. No uniform bound for that ratio is proved here.

## 2. Actual normal matching and the cap restriction formulas

The [negative-support theorem](negative-support-normal-matching-budget.md) applies to the initial normal sum \(4R\). Write \(n_{\pm,j}\) for the number of additional cap blowups with center \(R_j\), and \(e_j\) for its total internal defect multiplicity. It gives the actual coefficient identities
\[
\boxed{n_{-,j}+n_{+,j}+e_j=4\qquad(1\le j\le q).}
\tag{RP8}
\]
In particular every additional cap center really is one of the \(R_j\)'s; this is not an a priori restriction on the candidate repairs.

For each endpoint the actual ample class, pushed down only as a divisor class to the original node cap, has the unique form
\[
P_i^0
\equiv a_i\beta_i^*\xi_i+(f_i\beta_i)^*D_i-\varepsilon_i Q_i.
\]
The ambient tests of PO6–9, which avoid every additional center, prove
\[
D_i\text{ ample},\qquad \varepsilon_i>0,\qquad
x_i:=a_i-\varepsilon_i>0.
\tag{RP9}
\]
They do not assume that \(P_i^0\) is ample.

Put
\[
\mathcal B_i=\pi^*b_{E_i}^*D_i.
\]
This class is nef, satisfies \(\mathcal B_iC_{E_i}=0\), and satisfies
\(\mathcal B_iC_{E'}>0\) for every other \((-1)\)-curve \(E'\).
Writing the actual added exceptional terms in the total-transform basis gives
\[
H_i
=a_iR+x_iC_{E_i}+\mathcal B_i
-\sum_j\lambda_{i,j}R_j.
\tag{RP10}
\]
Section 4 proves that \(\lambda_{i,j}\ge0\), as well as bounds for these particular coefficients.

The actual link-transport identity supplies
\[
H_+-H_-=2LR-T,\qquad T=\sum_j\theta_jR_j,
\]
\[
\boxed{
Ln_{-,j}\le\theta_j\le L(4-n_{+,j}).
}
\tag{RP11}
\]
This is NM18–19 with initial normal \(2R\). When there is no internal link, \(L=T=0\). In every case \(H_+-H_-\in\mathcal W\), proving equality of the two projections in (RP3).

All equalities of divisor classes in this note may be read numerically. The actual coefficientwise identities and inequalities are used only for the specified center and transport divisors.

## 3. The fixed projected polarization and finite choices

Because \(H_i\) is ample, the class \(J\) in (RP3) satisfies
\[
JR_j=0,\qquad
JC>0\ \text{for every other prime curve }C,
\]
\[
J^2=H_i^2+\frac12\sum_j(H_iR_j)^2>0.
\tag{RP12}
\]
Indeed intersections of distinct prime curves are nonnegative. Thus \(J\) is rational, nef and big, and its null prime curves are exactly the ramification components.

Let \(E'\ne E_i\) be any smooth \((-1)\)-curve on \(Y\) with the same profile as \(E_i\). Transversality is not required of this comparison curve. Its pullback may be reducible, but all the intersection calculations remain valid. Formula (RP10) and \(K_YE'=K_YE_i=-1\) give
\[
\begin{aligned}
J(C_{E'}-C_{E_i})
&=H_i(C_{E'}-C_{E_i})\\
&=2x_i(E_iE'+1)+\mathcal B_iC_{E'}>0.
\end{aligned}
\tag{RP13}
\]
Both the ramification projection and the added cap corrections cancel because the profiles agree.

Therefore an eligible selected curve is the **unique strict minimum of \(JC_E\) within its entire profile family**. If two curves tie for that profile's minimum, neither can be the selected curve of an endpoint with this \(J\). This proves (RP4); it is stronger than merely counting the possible profiles.

The minimization is over genuine curves and has a finite search interpretation. If a profile family is nonempty, choose one reference curve \(E^*\) in it. Every eligible curve in that family has
\[
0<JC_E\le JC_{E^*}.
\tag{RP14}
\]
For a fixed positive-square \(J\), there are only finitely many integral classes \(C\) with \(C^2=-2\) and bounded \(JC\). In fact, write
\[
C=\frac{JC}{J^2}J+C^\perp,\qquad
(C^\perp)^2=-2-\frac{(JC)^2}{J^2}.
\]
The form on \(J^\perp\) is negative definite by Hodge index, so a bounded \(JC\) gives a bounded subset of the real Néron–Severi space. Its intersection with the integral lattice is finite. Distinct \((-1)\)-curves on \(Y\) have distinct numerical classes: two distinct such curves could not have intersection \(-1\). Pullback by \(\pi\) is injective over \(\mathbb Q\).

There are finitely many nonempty profile families. Fix one reference curve in each. On the normalized nef slice
\[
\{J\text{ nef}:AJ=1\},
\]
the values on these finitely many reference curves are uniformly bounded. This slice is compact: writing \(J=A/A^2+v\), \(Av=0\), the inequalities \(J^2\ge0\) bound the negative norm of \(v\).

If also \(J^2\ge c>0\), the preceding Hodge-index estimate bounds the selected curve classes uniformly. For example, if \(m=JC_E\le M\), negative-definite Cauchy applied after orthogonal projection to \(J^\perp\) gives
\[
AC_E
\le \frac{M}{c}
+\sqrt{\left(\frac1c-A^2\right)
\left(2+\frac{M^2}{c}\right)}.
\tag{RP15}
\]
Here \(c\le1/A^2\) by \(AJ=1\) and Hodge index. Bounded \(A\)-degree and \(C_E^2=-2\) leave only finitely many lattice classes. This proves (RP5).

In particular, if the intersections \(E_-E_+\) tend to infinity in a sequence of these actual paths, every accumulation point of the normalized common projections is nef and isotropic. If the intersections are merely unbounded, this conclusion applies after passing to a subsequence along which they tend to infinity. This is a necessary degeneration of the actual polarization data. It is not a construction of such paths or a proof that an isotropic limit is an integral pencil.

## 4. The actual coefficients of repeated boundary blowups

Fix one endpoint and one ramification component \(R_j\). List its \(b=n_{i,j}\) additional blowups in chronological order. In the total-transform exceptional-divisor basis write the corresponding part of the actual ample class as
\[
-\sum_{\ell=1}^{b}d_\ell Q_\ell^{\rm tot}.
\]
Every total transform restricts to \(R_j\) on the final strict boundary. Hence
\[
\lambda_{i,j}=\sum_{\ell=1}^{b}d_\ell.
\tag{RP16}
\]
The coefficients have concrete ample tests, even though the pushed-down class need not be ample.

The exceptional fiber created at step \(\ell\) meets the strict K3 boundary in one point. If another blowup along this same \(R_j\) occurs, it affects that fiber once; its new strict transform then has zero intersection with the boundary and is disjoint from it. All subsequent centers avoid it. The actual ample degrees on these strict exceptional fibers are therefore
\[
d_\ell-d_{\ell+1}>0\quad(\ell<b),\qquad d_b>0.
\]
Thus
\[
\boxed{d_1>d_2>\cdots>d_b>0.}
\tag{RP17}
\]
Blowups along other \(R_k\)'s do not affect these general fibers: their centers lie over disjoint curves.

There is a second test over a general point of the branch image of \(R_j\), away from the node of the original cap. The original conic fiber is a line in the projective bundle, and meets the K3 at the ramification point with contact order two. Locally the boundary is \(y=z^2\), the center is \(y=z=0\), and the fiber is \(y=0\). Its strict transform meets the boundary once after the first blowup and is disjoint after the second. Its final ample degree gives
\[
\boxed{
d_1<a_i\quad(b=1),\qquad
d_1+d_2<a_i\quad(b\ge2).
}
\tag{RP18}
\]
It follows that
\[
0\le\lambda_{i,j}<a_i\,\gamma(b)\quad(b>0),\qquad
\gamma(1)=1,\quad \gamma(b)=b/2\ (b\ge2),
\]
\[
\lambda_{i,j}=0\quad(b=0).
\tag{RP19}
\]
Since \(b\le4\) by (RP8), the convenient uniform consequence is
\[
\boxed{0\le\lambda_{i,j}<2a_i.}
\tag{RP20}
\]
The sharper count-dependent inequality (RP19) can be retained when the individual repair counts are known.

There are additional tests at the original node. The exceptional plane \(Q_i\) meets the K3 in the smooth conic \(C_{E_i}\). A ramification component passing through one of its two branch points gives a sequence of infinitely near points on this conic in the transformed plane. The conic's tangent line at that point passes through the first two centers and no later one. Its strict transform gives
\[
\varepsilon_i>d_{j,1}+d_{j,2},
\tag{RP21}
\]
where an absent coefficient is zero. The chord through the two branch points similarly gives
\[
\varepsilon_i>d_{j,1}+d_{k,1}
\]
if the points lie on different components, and
\[
\varepsilon_i>2d_{j,1}
\tag{RP22}
\]
if both lie on \(R_j\). These tests can strengthen (RP19) on components actually contacted by \(E_i\). No universal lower bound for \(a_i-\varepsilon_i\) follows from the displayed inequalities.

## 5. Exact comparison of different profiles

Assume \(E_-\ne E_+\), and abbreviate \(C_\pm=C_{E_\pm}\),
\[
I=E_-E_+\ge0,\qquad
\Delta\mathbf p=\mathbf p(E_+)-\mathbf p(E_-).
\]
Because \(C_-C_+=2I\), (RP10) gives
\[
H_-(C_+-C_-)
=2x_-(I+1)+\mathcal B_-C_+
-\boldsymbol\lambda_-\cdot\Delta\mathbf p,
\]
\[
H_+(C_+-C_-)
=-2x_+(I+1)-\mathcal B_+C_-
-\boldsymbol\lambda_+\cdot\Delta\mathbf p.
\tag{RP23}
\]
The term involving \(R\) cancels because both total contact degrees are two.

Subtract these equations and use the actual transport (RP11). This gives the exact identity
\[
\boxed{
2(x_-+x_+)(I+1)+\mathcal B_-C_++\mathcal B_+C_-
=\mathbf w\cdot\Delta\mathbf p,
}
\]
\[
w_j=\lambda_{-,j}-\lambda_{+,j}+\theta_j.
\tag{RP24}
\]
Both base intersections on the left are strictly positive. In particular, equal profiles are impossible for distinct selected curves, recovering PO28 without discarding any correction.

For different profiles set \(s=\|\Delta\mathbf p\|_1/2\in\{1,2\}\). Since the positive and negative entries of \(\Delta\mathbf p\) both sum to \(s\),
\[
\boxed{
2(x_-+x_+)(I+1)
<\mathbf w\cdot\Delta\mathbf p
\le s\,\operatorname{osc}(\mathbf w),
}
\tag{RP25}
\]
where \(\operatorname{osc}(\mathbf w)=\max_jw_j-\min_jw_j\).
This is the more precise relative-intersection test.

Equations (RP11) and (RP20) imply
\[
\operatorname{osc}(\mathbf w)
<2a_-+2a_++4L.
\tag{RP26}
\]
Combining (RP25) and (RP26) proves (RP6). If no cap boundary blowups are made, \(\boldsymbol\lambda_\pm=0\) and \(0\le\theta_j\le4L\); hence \(\operatorname{osc}(\mathbf w)\le4L\), proving (RP7).

For an individual prescribed repair pattern, one can use the complete coefficientwise interval rather than the oscillation estimate:
\[
\begin{aligned}
\mathbf w\cdot\Delta\mathbf p
\le{}&
\sum_{\Delta p_j>0}
\bigl(\lambda_{-,j}-\lambda_{+,j}+L(4-n_{+,j})\bigr)\Delta p_j\\
&+
\sum_{\Delta p_j<0}
\bigl(\lambda_{-,j}-\lambda_{+,j}+Ln_{-,j}\bigr)\Delta p_j.
\end{aligned}
\tag{RP27}
\]
The sign reversal for the second sum is essential. Together with the actual fiber and plane tests, (RP27) gives a finite collection of necessary inequalities once the two profiles and the componentwise repair counts are specified.

For clarity, a uniform lower bound
\[
\eta:=\frac{x_-+x_+}{a_-+a_++2L}\ge\eta_0>0
\tag{RP28}
\]
would imply the absolute intersection bound
\[
I+1<2/\eta_0,\qquad C_-C_+=2I.
\tag{RP29}
\]
Such a lower bound is an additional hypothesis. Actual ampleness proves only \(0<\varepsilon_i<a_i\); the present argument does not keep \(x_i=a_i-\varepsilon_i\) uniformly away from zero relative to the other degrees. For multiple ramification components, \(-K_{B_i}\) need not be nef. Therefore \(a_i/2\) and \(\varepsilon_i/2\) are not automatically the actual scaling walls; the unmodified Coble wall computation cannot be imported without its nefness hypothesis.

## 6. What the reduction does and does not settle

The common projected polarization carries more information than the finite profile set alone. It selects at most one admissible curve inside each profile, gives the uniform count (RP4) for fixed \(J\), and forces selected markings escaping every finite set to move with \(J\) toward the isotropic boundary. The actual componentwise normal budget also bounds the coefficients of the added cap corrections, giving the exact comparison (RP24) and the relative bounds (RP6)–(RP7).

None of these arguments establishes a uniform finite set of selected curves while \(J\) varies over its whole nef cone. Nor do they establish (RP28), exclude every distinct-profile pair, or construct a projective matched path with growing intersections. These remain genuine alternatives; an inequality leaving a parameter ratio uncontrolled is not an actual counterexample.

The analysis is confined to the fixed canonical rational cover and its node caps, with the boundary-curve repairs and source-class internal links specified above. It does not apply the 55 count to different quotient covers with unrelated comparison families. The earlier conditional topology bound for this cap class remains valid independently of whether the different-profile ordering problem is fully closed.

The direct inherited inputs are [PO6–13 and PO24–28](coble-common-polarization-ordering.md), [NM3 and NM17–19](negative-support-normal-matching-budget.md), and the pinned [link-polarization transport, equations (20)–(22)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-link-polarization-transport.md). The new coefficient tests, fixed-\(J\) reduction, escape statement, and relative comparisons are proved above. No numerical examples or scripts are used.
