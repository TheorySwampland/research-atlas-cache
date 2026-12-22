# Signed adjunction on the actual minimizing source: trace rigidity and the critical recovery cost

Date: 2026-10-29 UTC. Sixth continuation. Status: complete new deductions under the stated inputs, pending independent mathematical review.

## 1. Scope, inputs, and what is new

Let \(X\) be the smooth strict projective complex CY threefold in the audited nonfibred smooth-flop sector, and let
\[
H\text{ be integral nef-big},\qquad V=H^3=\mu_{\mathrm{mov}}(X).
\]
Use the actual minimum selector, rather than an arbitrary polarization. The inherited inputs used here are:

1. Every nonzero integral class in the rational closed movable cone is big in this sector.
2. Section atomicity:
   \[
   h^0(X,H-D)\le1\quad\text{for every nonzero effective integral divisor }D.
   \tag{1.1}
   \]
3. In the actual retained construction, the complete first \(H\)-map is birational, and on a principalization
   \[
   a:Z\longrightarrow X,\qquad P=a^*H=M+F,
   \]
   its generated moving part satisfies
   \[
   \Delta:=V-M^3<26V^{3/4}.
   \tag{1.2}
   \]
4. For the optional statements about three-dimensional images, the inherited arbitrary-six-section surface-projection theorem: any six-dimensional subsystem of \(H^0(X,H)\) with surface image forces
   \[
   s(X):=h^{1,1}(X)+h^{2,1}(X)\le42.
   \tag{1.3}
   \]
5. In the nonempty zero-quadratic-adjoint-defect branch, the actual complete base ideal \(I=\mathfrak b_H\) is finite curvilinear. Locally it is \((x,y,z^{k_p})\), with
   \[
   \Delta=\sum_p k_p>0,\qquad
   \operatorname{length}(\mathcal O_X/I^q)
   =\Delta\binom{q+2}{3}.
   \tag{1.4}
   \]
   Every \(I^q\) is integrally closed.

Items 1–3 retain the adopted-input and inherited-proof qualifications of the current assumption audit. The use of item 5 for the actual selector additionally retains the separately audited internal normal-Du-Val-member/free-double input, which is pending independent mathematical review and is not one of the three explicitly adopted manuscripts. The local curvilinear calculations themselves were independently proved in the preceding continuation. This note does not upgrade any input's evidence status.

The existing degree-one-section-rings note already proves source-trace preservation for nonnegative adjunction. The new statements here are:

- degree-one trace preservation for arbitrary signed exceptional corrections, hence also negative canonical adjunction;
- a precise deterioration inequality for the actual base threshold under negative adjunction on a fixed original principalization;
- an exact section-count/first-moving-volume tradeoff for the complete curvilinear ideal-power cuts, showing that small auxiliary moving volume and a recovery lower bound with exponent below \(1/12\) cannot coexist in this construction along a hypothetical unbounded residual sequence;
- a necessary size for a signed adjoint in degree \(p\) to acquire a source fixed divisor, the only possible way this construction could produce the new class \(pH-D\).

No new minimum-selector CY family is constructed, no old quartic MMP threshold is estimated, and no smaller complete integral CY source volume is obtained.

## 2. Degree-one source trace is rigid under every signed exceptional correction

**Proposition 2.1.** Let \(b:T\to X\) be a smooth projective birational model, and let \(E\) be any integral \(b\)-exceptional divisor, with no sign restriction. Suppose
\[
\mathcal W=H^0(T,b^*H+E)
\]
has dimension at least two. Resolve its base and remove its complete fixed divisor. The resulting moving divisor has source divisor-class trace \(H\). Its complete source volume is exactly \(V\).

The same conclusion holds for any linear subspace of \(\mathcal W\) of dimension at least two.

**Proof.** A section of \(b^*H+E\), viewed as a rational source section of \(H\), has no pole along any source prime: all permitted additional poles are over codimension at least two. Normality of \(X\) extends it across that locus. Equivalently,
\[
b_*\mathcal O_T(E)\subseteq\mathcal O_X,
\]
so the identified section space is a subspace of \(H^0(X,H)\).

If a nonzero source prime \(D\) were fixed in this space, dividing by its equation would give at least two independent sections of \(H-D\), contrary to (1.1). Thus every fixed divisor on a resolved model is source-exceptional. Both the original divisor and its moving part therefore push to the divisor class \(H\). The volume assertion concerns the complete source divisor \(H\), and follows from its definition. \(\square\)

This proposition does not assert that a pencil on \(T\) has moving cube \(V\); it can have moving cube zero. It identifies the complete source class after recovery. In particular, an arbitrarily small moving cube on an auxiliary model is compatible with source trace \(H\).

The conclusion persists under further birational principalizations and normalized models when their polarization is obtained from the same homogeneous series and keeps its source divisor class. Integral closure can enlarge the carried section spaces; it cannot turn a degree-one source class \(H\) into a different divisor class. This assertion is not a statement about changing the function field, allowing fractional gradings without denominator clearing, or choosing an independent divisor on the image.

The numerical class of \(H\) is primitive in the integral numerical divisor lattice: if \(H\equiv kL\) with \(k>1\) and \(L\) integral, then \(L\) lies in the big closed movable cone and has volume \(V/k^3<V\). Hence every integral class on the rational ray \(\mathbf Q_{>0}H\) is an integer multiple of \(H\). Rational regrading along this ray, followed by actual integral denominator clearing, also cannot give a smaller positive source volume.

For a degree-\(p\) subsystem of \(H^0(X,pH)\), the only change in source class obtained by removing its fixed part is
\[
A=pH-D,\qquad D\text{ the actual source fixed divisor}.
\tag{2.1}
\]
At \(p=1\), atomicity forbids \(D\ne0\) whenever the subsystem has at least two sections. At \(p\ge2\), the existence of such a \(D\) is a genuine additional geometric question. It must not be silently ruled out by degree-one atomicity.

## 3. A fixed-model negative-adjunction threshold inequality

Choose the source CY volume form to write
\[
K_Z=K_{Z/X}=\sum_i a_i E_i\ge0,\qquad
F=\sum_i b_iE_i\ge0.
\]
Suppose \(F\ne0\), and put
\[
\sigma=\min_{b_i>0}\frac{a_i}{b_i}.
\tag{3.1}
\]
This is the ordinary-discrepancy recovery endpoint, rather than a log canonical threshold.

For an integer \(r\ge0\), set
\[
W_r=H^0(Z,M-rK_Z)
     =H^0\bigl(Z,P-(F+rK_Z)\bigr).
\tag{3.2}
\]
Assume \(\dim W_r\ge2\), and let \(\sigma_r\) be the analogous ordinary-discrepancy endpoint of the actual source base ideal of this subsystem, after its base is resolved.

**Proposition 3.1.**
\[
\boxed{\quad
\operatorname{trace}_X\operatorname{Mov}(W_r)=H,\qquad
\sigma_r\le\frac{\sigma}{1+r\sigma}.
\quad}
\tag{3.3}
\]

**Proof.** The trace statement is Proposition 2.1. For every divisor \(E_i\) already present on the fixed model \(Z\), the source divisor of every section in (3.2) has order at least
\[
b_i+r a_i.
\tag{3.4}
\]
Choose an \(E_i\) computing (3.1). Its strict transform persists on a common principalization of \(W_r\), and the new base order there is at least (3.4). Therefore
\[
\sigma_r
\le \frac{a_i}{b_i+r a_i}
=\frac{\sigma}{1+r\sigma}.
\]
Extra base conditions can lower this endpoint further. \(\square\)

The qualification “already present on \(Z\)” is essential. For an arbitrary higher valuation \(v\), the order of the pullback of \(K_Z\) is generally smaller than \(a_X(v)\), by the additional relative discrepancy over \(Z\). We do not assert
\[
v(\mathfrak b_{W_r})\ge v(I)+r a_X(v)
\]
for all higher valuations. The one divisor on \(Z\) computing \(\sigma\) suffices for (3.3).

This construction fixes the original principalization before taking negative adjunction. Adding arbitrary further blowups before defining \(W_r\) changes the negative-adjoint series and is not an invariance claim.

## 4. Complete ideal-power cuts in the actual finite curvilinear branch

Assume the nonempty curvilinear branch (1.4). Resolve each local ideal \((x,y,z^k)\) by its \(k\) successive ordinary point blowups along the remaining \(z\)-chart. At the \(j\)-th exceptional divisor, the base coefficient is \(j\) and the ordinary discrepancy is \(2j\). On this explicit global principalization,
\[
\boxed{K_Z=2F.}
\tag{4.1}
\]
For every integer \(q\ge1\), define
\[
Q_q=P-qF,\qquad
W_q=H^0(Z,Q_q)=H^0(X,H\otimes I^q).
\tag{4.2}
\]
The equality uses integral closedness of \(I^q\). For odd \(q=2r+1\), this is exactly the negative adjoint
\[
Q_q=M-rK_Z.
\tag{4.3}
\]

### 4.1 Exact section loss bound

Since \(I\) is the complete degree-one base ideal, \(H^0(X,H I)=H^0(X,H)\). The sequence
\[
0\longrightarrow H I^q\longrightarrow H I
\longrightarrow H\otimes(I/I^q)\longrightarrow0
\]
and (1.4) give
\[
\boxed{
\dim W_q\ge h^0(X,H)
 -\Delta\left[\binom{q+2}{3}-1\right].
}
\tag{4.4}
\]
No surjectivity of the displayed restriction map and no vanishing of its first cohomology are assumed.

Nef-big vanishing, CY Riemann–Roch, and \(c_2(X)H\ge0\) give
\[
h^0(X,H)=\frac V6+\frac{c_2(X)H}{12}\ge \frac V6.
\tag{4.5}
\]

If \(\dim W_q\ge2\), the actual source trace is \(H\) by Proposition 2.1. The first ordinary blowup at any one of the nonempty curvilinear base points has discrepancy two and \(I\)-order one; its \(W_q\)-base order is at least \(q\). Thus
\[
\boxed{\sigma_q\le\frac2q.}
\tag{4.6}
\]
This is an inequality for the actual subsystem. Additional base can make it strict.

### 4.2 Three-dimensional image in the Hodge residual

Assume \(s(X)>42\) and \(\dim W_q\ge6\). Then \(W_q\) has three-dimensional image.

A surface image would persist after a generic projection to six independent sections, contradicting the inherited theorem (1.3). To exclude a curve image, resolve the map and take its Stein curve \(C\). Pullback of one-forms gives \(g(C)=0\), so \(C\simeq\mathbf P^1\). The generated moving divisor is the pullback of \(\mathcal O_{\mathbf P^1}(e)\). Since the map is given by \(\dim W_q\) independent sections, \(e\ge\dim W_q-1\ge5\).

Let \(A\) be the pushforward of a general Stein fibre. It is a nonzero integral movable divisor on \(X\); it has at least two sections, so it cannot be numerically zero. Absence of source fixed divisors gives
\[
H\sim eA.
\]
The inherited nonfibred condition makes \(A\) big, and actual minimum volume gives
\[
V=e^3\operatorname{vol}(A)\ge e^3 V,
\]
impossible for \(e\ge5\). A zero-dimensional image is incompatible with independent sections of dimension at least two.

Let \(N_q\) be the generated degree-one moving divisor on a principalization of \(W_q\), and set \(d_q=N_q^3\). Three-dimensional image means \(d_q>0\), and the degree bound for a nondegenerate threefold in \(\mathbf P^{\dim W_q-1}\) gives
\[
\boxed{
d_q\ge\dim W_q-3
\ge h^0(X,H)-\Delta\left[\binom{q+2}{3}-1\right]-3.
}
\tag{4.7}
\]
More generally, (4.7) holds whenever the \(W_q\)-map is generically finite, without imposing \(s(X)>42\). No birationality of this newly cut system is asserted.

### 4.3 A critical-scale family with many sections and no small-volume budget

Suppose
\[
t:=\left(\frac{V}{2\Delta}\right)^{1/3}\ge8.
\]
Choose
\[
r=\left\lfloor\frac{t-3}{2}\right\rfloor,\qquad q=2r+1.
\tag{4.8}
\]
Then
\[
q+2\le t,\qquad q>t-4\ge t/2.
\]
Consequently,
\[
\Delta\binom{q+2}{3}\le\frac{\Delta(q+2)^3}{6}
\le\frac V{12},
\]
and (4.4)–(4.6) give
\[
\boxed{
\dim W_q\ge V/12+\Delta,\qquad
\sigma_q<4\left(\frac{2\Delta}{V}\right)^{1/3}
<4\cdot52^{1/3}V^{-1/12}.
}
\tag{4.9}
\]
These are actual complete subsystems on the original minimizing source, conditional on existence of that source in this branch.

There are three different volumes, and their accounting is explicit:

1. The complete recovered source class is \(H\), with volume \(V\).
2. The full auxiliary divisor \(Q_q=P-qF\) has
   \[
   \boxed{\operatorname{vol}_Z(Q_q)\ge V-q^3\Delta>V/2.}
   \tag{4.10}
   \]
   Indeed,
   \[
   h^0(Z,nQ_q)=h^0(X,nH I^{nq})
   \ge h^0(X,nH)-\Delta\binom{nq+2}{3};
   \]
   divide by \(n^3/6\) and take the volume limit. Formula (4.10) is about the full section ring of \(Q_q\), not the first degree-one moving cube.
3. Independently, if \(s(X)>42\), then the many sections in (4.9) and §4.2 give
   \[
   \boxed{d_q\ge V/12+\Delta-3.}
   \tag{4.11}
   \]
   This is the first degree-one moving cube. Its lower bound follows from image degree and section count, not from the full-volume assertion (4.10).

Thus the constructed critical-scale system does not carry an \(O(V^{3/4})\) auxiliary budget of either kind. The threshold collapse in (4.9) is not a counterexample to a lower bound for the old normal-closure branch. It measures the cost of this different, explicitly defined negative-adjoint operation.

## 5. Small moving volume forces critical threshold loss in this construction

There is a sharper implication that does not preselect \(q\) by (4.8).

**Proposition 5.1.** Suppose \(W_q=H^0(X,H I^q)\) has three-dimensional image. Then its actual moving cube and recovery endpoint obey the necessary tradeoff
\[
\boxed{
\Delta\left[\binom{q+2}{3}-1\right]\ge h^0(X,H)-d_q-3,
\qquad \sigma_q\le2/q.
}
\tag{5.1}
\]
In particular, if
\[
d_q+3\le V/12,\qquad
t=(V/(2\Delta))^{1/3}\ge4,
\]
then
\[
\boxed{
q+2>t,\qquad
\sigma_q<4\left(\frac{2\Delta}{V}\right)^{1/3}
<4\cdot52^{1/3}V^{-1/12}.
}
\tag{5.2}
\]

**Proof.** The first inequality in (5.1) is (4.7) rearranged. The hypotheses and (4.5) imply
\[
\Delta\left[\binom{q+2}{3}-1\right]\ge V/12.
\]
Since \(\binom{q+2}{3}-1<(q+2)^3/6\), we obtain \(q+2>t\). Thus \(q>t-2\ge t/2\), and (4.6) proves (5.2). \(\square\)

For any fixed \(C>0\), the condition \(d_q\le C V^{3/4}\) implies \(d_q+3\le V/12\) once, for example,
\[
V\ge\max\{(24C)^4,72\}.
\]
The condition \(t\ge4\) also holds eventually under (1.2). Thus this exact family cannot simultaneously provide
\[
d_q=O(V^{3/4}),\qquad
\sigma_q\ge aV^{-\gamma},\qquad \gamma<1/12,
\]
along a hypothetical sequence with \(V\to\infty\). The two estimates would force \(V\) bounded. This is a structural incompatibility for the specified complete ideal-power cuts, not a proof that such an unbounded CY sequence exists.

One can equivalently eliminate \(q\) from (5.1). Since \(\sigma_q\le2/q\) implies \(q\le2/\sigma_q\), the same section count gives the useful necessary inequality
\[
d_q+3+
\Delta\left[\frac{(2/\sigma_q+2)^3}{6}-1\right]\ge V/6.
\tag{5.3}
\]
In particular, a lower bound \(\sigma_q\ge aV^{-\gamma}\), \(\gamma<1/12\), forces
\[
d_q\ge(1/6-o(1))V
\]
under \(\Delta=O(V^{3/4})\). The \(V^{3/4}\) estimate has been used once to compare the original base-length budget with \(V\); no new auxiliary variety has been treated as another minimizing CY source.

These \(\sigma_q\) are not the original \(\sigma_H=2\), nor the old quartic MMP parameter \(\tau\). The current original \(H\)-system remains birational. The newly cut systems need only be generically finite, and no normal-closure volume theorem for them is asserted.

## 6. When can a higher-degree signed adjoint first change the source class?

The degree-one barrier remains absolute while there are at least two sections. In higher degree the only potential escape within this construction is a genuine source fixed divisor.

On the same explicit curvilinear principalization, for integers \(p\ge1\), \(r\ge0\), put
\[
q=p+2r,\qquad
W_{p,q}:=H^0(Z,pM-rK_Z)
=H^0(X,pH I^q).
\tag{6.1}
\]
Set
\[
s=\left\lceil\frac qp\right\rceil.
\]

**Proposition 6.1.** If \(\dim H^0(X,H I^s)\ge2\), then \(W_{p,q}\) has no source fixed prime, and its moving source trace is \(pH\), with complete volume \(p^3V\).

**Proof.** Atomicity gives no fixed source prime for \(H^0(H I^s)\). Its \(p\)-fold product space is therefore also without a fixed source prime: for each source prime one can choose all factors nonvanishing there. Since \(ps\ge q\),
\[
\operatorname{Sym}^p H^0(H I^s)
\subseteq H^0(pH I^{ps})
\subseteq H^0(pH I^q).
\]
The larger complete space cannot acquire a fixed prime absent from this subsystem. Removing its exceptional fixed part leaves trace \(pH\). \(\square\)

Consequently, if the nonzero system \(W_{p,q}\) really has a nonzero source fixed divisor \(D\), then
\[
\boxed{
\Delta\left[\binom{s+2}{3}-1\right]
\ge h^0(X,H)-1\ge V/6-1.
}
\tag{6.2}
\]
Because \(\Delta\ge1\), this implies
\[
s+2>(V/\Delta)^{1/3}.
\]
Also \(s<q/p+1=2+2r/p\), so
\[
\boxed{
\frac rp>
\frac12\left((V/\Delta)^{1/3}-4\right)
>
\frac{1}{2\cdot26^{1/3}}\,V^{1/12}-2.
}
\tag{6.3}
\]

Thus negative canonical corrections with relative size \(r/p=o(V^{1/12})\) cannot even create the source fixed divisor needed to leave the ray of \(H\) in this curvilinear construction. Equation (6.3) is a necessary condition, not a construction of such a divisor at or above the critical scale.

If such a \(D\) does appear and the remaining moving source class \(A=pH-D\) is nonzero, the inherited nonfibred positivity makes \(A\) big. Actual minimum and the already known mixed-intersection minimum inequality then give
\[
\operatorname{vol}(A)\ge V,\qquad
H^2A\ge V,\qquad
H^2D\le(p-1)V.
\tag{6.4}
\]
The inequality (6.4) is a historical consequence, not a new result of this note.

Crucially, once a source fixed \(D\) is removed, its pullback can cancel exceptional base orders. One must recompute the recovery threshold relative to \(A\). The bound \(2/q\) for the series measured relative to \(pH\) is not automatically a bound for recovery of \(A=pH-D\). No proposed volume descent is obtained by overlooking this change.

## 7. Research consequence and limits

The current birational residual has an exact source accounting obstruction stronger than the earlier nonnegative-adjunction observation. Degree-one signed exceptional corrections always return \(H\); in the finite curvilinear branch, complete negative canonical adjunction also has an explicit tradeoff between preserving many sections, reducing its first moving cube, and losing its source recovery endpoint. Higher-degree negative adjunction cannot change the source class without a real source divisor, and (6.2)–(6.3) quantify how late that possibility can arise.

This identifies two genuinely new tasks if one continues in this family:

- produce and analyze an actual source fixed divisor \(D\) in a higher-degree signed adjoint, beyond (6.3), then compute the full movable volume of \(pH-D\) in the CY flop class;
- introduce a source divisor class outside this fixed-ray construction, with complete volume control and without transferring a small noncrepant moving cube as though it were a CY volume.

The results do not close every degree-one residual, any surviving old proper-field normal closure, global Hodge/birational boundedness, or deformation finiteness of all smooth models.

## 8. Sources and audit notes

- Current attempt: assumption-audit.md, degree-one-section-rings.md §7, curvilinear-adjoint-equality.md §§3–5, and graded-normalization-cohomology.md. Read directly; own entry commit 687f9ff1b52bf10c48749fce1d25b07ec61ef74f.
- [Minimum-selector surface-projection theorem](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/minimum-selector-surface-projection-bound.md), read in full at pinned reference 535f63be490220aa2c32d32dcb444323f30d7892; blob 70c23f7347389c4cf2a9ffd8b446fcc0a3379cd8. This is an internal pending-review theorem, used only for the stated image-dimension consequence. Its equation (4) already contains the mixed inequality in (6.4).
- [Boucksom–Favre–Jonsson, Differentiability of volumes of divisors and a problem of Teissier](https://arxiv.org/pdf/math/0608260), Theorem A and the volume-concavity discussion, PDF p. 2, read directly. They give the supporting tangent inequality \(\operatorname{vol}(A)^{1/3}\le H^2A/V^{2/3}\) at nef-big \(H\), also used in the pinned history. This is only a primary-source explanation of (6.4), not a claim that (6.4) is new.
- The nondegenerate image degree inequality in (4.7) is the same elementary minimum-degree inequality already used in the current assumption audit and actual high-jet branch calculation.

All new proofs above are mathematical derivations for independent review. No computation certifies the inherited CY inputs or actual realization of the nonempty curvilinear branch.
