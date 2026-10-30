# Handoff: all depths of the b=2 five-shadow stratum are closed

Date: 2026-10-29. Read [RESULT.md](../output/RESULT.md) first.
The actual eta second compound, the first-wall kernel equality and
the original all-odd-q, all-N generic RC statement remain open.

## 1. New strongest theorem; do not restart the old G_L system

For every odd \(q=2h+1\ge5\), there is a nonempty open of actual
ternary alternating nets such that

\[
a\in X_\Omega,\qquad
\dim S_2\mathcal S(a)\le5
\quad\Longrightarrow\quad
\operatorname{pr}_{b=2}a=0,
\tag{1.1}
\]

where

\[
X_\Omega=\ker\!\left[
\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{q-1}Z
\to\Lambda^2U^*\otimes\Lambda^{q+3}Z
\right]
\tag{1.2}
\]

is the full actual raw kernel and
\(\mathcal S(a)=\operatorname{im}[(\Lambda^2U)^*\to\Lambda^{q-1}Z]\).
The projection in (1.1) includes every \(b=2\) depth
\(0\le s\le h-1\), the complete symplectic factors, arbitrary
coefficient rank, and arbitrary other-label components of the source.

The proof is [all-depth-five-shadow.md](all-depth-five-shadow.md).
It includes both the previously unresolved coefficient-rank-three
\(G_L\) and all higher-depth five-shadow planes. The previous
\(q\ge11\) rank-two theorem remains valid but is no longer the
strongest result for this stratum.

At the earlier rank-two response \(c(K)=7\), the exact body target
has dimension five. Consequently the entire \(b=2\) projection
now vanishes there, at all depths. No response-rank hypothesis
is present in (1.1).

## 2. The actual fixed net and complete three-space proof

For \(U=\operatorname{Sym}^{2h}\mathbb C^2\), use the invariant
symmetric form to identify the skew-adjoint operators

\[
E=u\partial_v,\quad F=v\partial_u,\quad
H=u\partial_u-v\partial_v
\]

with actual alternating maps \(U\to U^*\). The fixed net is

\[
\boxed{\Omega_*=xF-yH-zE.}
\tag{2.1}
\]

It is invariant for the diagonal body and auxiliary
\(\operatorname{SL}_2\). It is one actual matrix; all compound
coefficients are the literal coefficients of \(\Lambda^2\Omega_*\).

At depth one put

\[
\alpha=xe^2,\quad\beta=2ye^2+3xef,\quad
\delta=\tfrac13ze^2+2yef+xf^2,\qquad
G_x=\langle\alpha,\beta,\delta\rangle.
\tag{2.2}
\]

For \(A\alpha+B\beta+C\delta\), all five equations are retained
in [depth-one-representation.md](depth-one-representation.md).
The auxiliary decomposition has highest vectors

\[
v_J=(u_1v_2-v_1u_2)^{2h-J}(u_1u_2)^J,
\qquad J=1,3,\ldots,2h-1,
\tag{2.3}
\]

each once, with no even spin. In a Borel-highest kernel vector,
the cases \(C\ne0\), \(C=0,B\ne0\), and \(B=C=0\) yield the
nonzero obstructions

\[
\tfrac23[J(J+1)-6h(h+1)],\qquad
6h(h+2),\qquad4h(h-1),
\tag{2.4}
\]

with the indicated nonzero polynomial factors in the second case.
Thus the full \(A\otimes G_x\) restriction is injective for
\(h\ge2\). Equivariance supplies all \(G_L\) for the same
net. The projective-bundle bad incidence gives a simultaneous
generic open.

The separate [binary degeneration](binary-degeneration.md) is
an independent fixed-\(G_x\) proof. It retains all first-order
repairs and closes the initial kernel at order two. Its fixed
direction is not on its own a simultaneous-for-all-directions
argument. The independent [review](three-space-review.md)
recalculates the spin proof in another monomial basis and audits
the degeneration.

## 3. Uniform full-body facts at higher depth

Write \(M^{(s)}\) for the full \(b=2\) module, with critical
source \(M^{(s)}_s=S_s\otimes\operatorname{Sym}^2H\).
Its target has the entire relation image from

\[
(x+2ty+t^2z)^{s+1}(e+tf)^2=\sum t^jR_j.
\tag{3.1}
\]

The first syzygy is at degree \(s+4\). The new
[higher-depth body proof](higher-depth-shadow.md) establishes:

- For every \(s\ge1\), \(\Delta=xz-y^2\) induces an isomorphism
  \(M^{(s)}_s\to M^{(s)}_{s+2}\).
- For every \(s\ge2\), the only Borel-fixed individual lines
  with quadratic shadow at most five are \(\alpha_s,\theta_s,\zeta_s\),
  with exact annihilators \(xS_1,\mathbb Cx^2,\mathbb Cx^2\).
- The unique Borel-fixed five-shadow plane is
  \[
  \Pi_s=\langle x^se^2,\ 2s x^{s-1}ye^2+3x^sef\rangle.
  \tag{3.2}
  \]
- If \(T_s=S_2\Pi_s\), then its full quadratic inverse image
  in \(M^{(s)}_s\) is exactly \(\Pi_s\). Consequently no
  coefficient space of dimension at least three has shadow
  at most five at any \(s\ge2\).
- In the sum of all positive \(b=2\) depths with complete
  symplectic factors, a coefficient space of dimension at least
  three and shadow at most five is exactly \(v\otimes G_L\)
  in depth one.

The highest lines are

\[
\begin{aligned}
\alpha_s&=x^se^2,\\
\theta_s&=x^{s-1}(ye^2-xef),\\
\zeta_s&=x^{s-1}(ze^2-2yef+xf^2)
+2(s+1)(s+3)\Delta x^{s-2}e^2.
\end{aligned}
\tag{3.3}
\]

The unique-fixed-plane proof includes the exceptional \(s=2\)
weight-zero calculation. It does not claim that the full
higher-depth plane locus consists only of the \(\Pi_s\) orbit,
nor that it is smooth or reduced. Those geometric claims are
unnecessary for the actual result.

## 4. The reusable projective-tensor argument

On the canonical plane, the same net (2.1) has the complete
two-coefficient system

\[
\begin{aligned}
HH P+(s+3)FH Q&=0,\\
HE P+\bigl((s+3)FE-\tfrac32HH\bigr)Q&=0,\\
EE P&=0,\\
HE Q&=0,\\
EE Q&=0.
\end{aligned}
\tag{4.1}
\]

The highest-vector equation is \(RQ=0,\ RP=-(2s+3)Q\).
For \(Q\ne0\), \(EEQ=0\) forces \(J=2h-1\), and the first
equation gives \(6h(h+s+1)(t_1+t_2)(t_2-t_1)\ne0\).
For \(Q=0\), the obstruction is \(4h(h-1)P\ne0\).
This proves \(\Pi_s\) injection uniformly for all \(s\ge1\).

For \(\theta_s,\zeta_s\), the exact annihilator
\(\mathbb Cx^2\) forces the necessary conditions
\(EE P=HH P=0\). The restricted raw kernel is Borel-stable,
so only a highest auxiliary \(P\) must be excluded. The same
calculation does this. Do not claim that \(EE,HH\) have zero
joint kernel on arbitrary auxiliary tensors.

For a full tensor define

\[
\Phi_a:S_2\otimes(\Lambda^2U)^*\to M^{(s)}_{s+2},
\qquad \Phi_a(Q\otimes\lambda)=Q(\lambda\otimes1)a.
\tag{4.2}
\]

Then \(\operatorname{rank}\Phi_a=\dim S_2\mathcal S(a)\).
The projective locus

\[
K_{\Omega_*}^{(s)}a=0,\qquad \operatorname{rank}\Phi_a\le5
\tag{4.3}
\]

is closed and Borel-stable, including all coefficient-rank drops.
Any nonempty such locus contains a Borel-fixed tensor line,
whose whole coefficient space is Borel-stable.

The line, plane and three-space classifications in §3 reduce it
to the already excluded \(\alpha_s,\theta_s,\zeta_s,\Pi_s,G_x\).
This proves the locus empty. Varying the actual matrix and using
proper projection proves generic openness. The same witness
works at every positive depth, so all finitely many physical
depths hold simultaneously.

The compound commutes with the complete symplectic factors.
Projecting to each depth and applying every linear functional
to its symplectic factor proves the full positive-depth
projection statement. Quadratic shadow cannot increase under
these projections.

## 5. Accurate inherited ranges and eta boundary

The original adjacent-primitive proof gives full \(b=2\)
depth-zero injection for \(h\ge2\), or odd \(q\ge5\).
Its later \(h\ge3\) bound belongs to its further combination
with the bare scalar channel. Intersect the depth-zero generic
open with the positive-depth open; the net space is irreducible.
The spin witness itself need not satisfy the depth-zero theorem.

The original general rank-one raw theorem is still only proved
for odd \(q\ge9\). Its \(q=7\) compression/body-annihilator
exception is not generally resolved here. The present \(b=2\)
small-shadow theorem has its own direct rank-one proof and
therefore really applies for \(q\ge5\).

For the original eta route, retain:

- actual \(k=1\) cohomology injection for odd \(q\ge7\),
  body degrees at most \(q\), with full incoming image;
- the complete cubic-primitive elimination for odd \(q\ge9\),
  before using any literal raw equation;
- all eta boundaries, primitive corrections, the complete
  body target, and the spectator coefficient.

Full eta does not preserve the body projections above.
The new theorem is an exclusion of actual raw sources after
the valid reduction, not a direct projection of eta cohomology.

## 6. Concrete remaining targets

The next unsolved strata are now:

1. Actual sources of quadratic body shadow at least six,
   including \(b=2\) sources. No full \(b=2\) compound injection
   has been proved.
2. Scalar small-shadow sources, including the null-power branch
   \(v\otimes(A\otimes L^{s-1}+B\otimes g)\), and scalar
   planes without a rank-three member.
3. Higher positive labels \(b\ge4\). In the inherited rank-two
   response-seven case their individual quadratic rank is
   constantly five, with auxiliary pencil response six.
4. General coefficient-span-image bounds, with the actual
   correlated matrix rather than an independent Grassmannian.

The old all-rank raw quadratic-shadow floor is still five
globally; (1.1) alone does not raise that global floor to six.

For eta, the exact evaluation rank remains

\[
R(\mathcal S)=
\dim(\mathcal S\wedge\Lambda^4Z)
+\dim(\mathcal S\wedge\Lambda^3Z).
\tag{6.1}
\]

One still needs \(\dim\Sigma_{t,r}(\Omega)<r\) for the
remaining actual image strata, or a complete replacement
argument. The quadratic body shadow used in (4.3) is a
different object.

After the full second compound is closed, use the exact
[transfer and filtration bridge](../../20261028-actual-pfaffian-eta-compound/work/transfer-and-filtration.md).
Simultaneous injection of all required actual compounds
\(k=1,\ldots,h\), or an adequate proof for the full corrected
Schur residual, is needed to obtain the first-wall equality
under the scalar dilation. Higher terms and all incoming
images cannot be omitted. The later-\(N\) induction remains
a subsequent independent obligation.

## 7. Verification and files

The spin and degeneration arguments have independent symbolic
reviews. The full higher-depth proof was independently checked
by the representation branch and the primary researcher.
The final all-depth bridge is checked separately in
[three-space-review.md](three-space-review.md).
No finite physical-parameter rank test supports a uniform claim.

The source revision, ranges, and scope are recorded in
[source-audit.md](../source-audit.md). All new writes stay in
this attempt. No earlier attempt or problem statement is edited,
and no completed RC proof or generic RC counterexample is asserted.

