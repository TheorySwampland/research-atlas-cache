# Baseline audit: the minimum, sublinear estimates, and their actual scope

## Sixth-continuation update: stronger constants, unchanged minimum

The estimates below retain their historical constants and input audit. The new [dense even-surface note](dense-even-hodge-control.md) proves, in exactly the high-volume residual range \(V\ge168^4\), \(s(X)>42\), the sharper bound \(s(X)<2976V^{3/4}-2N_0-1874\) using the previously audited input level. Adding the separately recorded all-Chern Du Val/free-double and quartic-generation inputs gives \(s(X)<1048V^{3/4}-2N_0-722\). Here \(N_0=\lfloor(V-36)/(m(m+1)(m+2))\rfloor\); the dense point tuple is chosen anew. Both routes retain the pending-review intrinsic small-model Chern theorem. Neither changes the exponent, supplies a source-volume competitor, or bounds \(V\).

Date: 2026-10-28 (user time).
Reference snapshot: TheorySwampland/calabi-yau-threefold at 535f63be490220aa2c32d32dcb444323f30d7892.
Status: targeted hypothesis and proof-chain audit for the new source-recovery attempt. This does not certify every inherited research proof independently.

### Fifth-batch addition: inherited Du Val input, separately scoped

On 2026-10-29 UTC the pinned `work/all-chern-canonical-section-normality.md` was recovered and read in full, together with its `nef-big-conductor-normality.md` dependency. In the actual **nonfibred smooth-flop minimum-selector** sector, for \(V\ge730\), it supplies a general normal Du Val \(H\)-member and freeness of \(|2H|\), with **no Chern restriction**. Its conductor theorem is an internal **pending-review** research proof, not one of the three adopted manuscripts in §2. Our application audit does not claim independent certification of its entire conductor/cusp calculation.

The [new source-recovery note](du-val-source-recovery.md) records the exact input and proves its plt consequences, one-canonical complete-ring recovery, and freeness of all complete multiples from degree two on the original qualified marked tuple. The [curvilinear equality classification](curvilinear-adjoint-equality.md) uses this free-double conclusion when applied to the actual selector. Its local theorem is independently proved assuming that freeness.

By contrast, the [positive-moving-multiple cohomology and exact normalization-gap formula](graded-normalization-cohomology.md) need only the previously audited degree-one equality and strict CY hypotheses. They do not require this additional normality input. Neither proof layer changes the following Chern/Hodge assumptions, supplies a smaller complete integral source volume, or bounds the old quartic MMP \(\tau\).

## 1. Correct minimum and model

For a smooth strict projective complex Calabi–Yau threefold, use

\[
\mu_{\rm mov}(X)=
\min\{\operatorname{vol}_X(D):
 D\in\operatorname{Pic}(X),\ [D]\in
\overline{\operatorname{Mov}}^1(X)\cap\operatorname{Big}(X)\}.
\]

“Movable” here is a condition on the closed movable cone, not a requirement that \(|D|\) itself already have no fixed divisor. The positive integral spectrum is nonempty. Big movable integral divisors can be flopped to integral nef-big divisors on smooth projective Calabi–Yau threefolds, and their volumes become positive integral cubes. Thus the minimum is attained. Strict transform identifies complete section spaces across a flop; therefore both the volume and its minimum are invariant under flops.

After choosing a smooth nef representative, rename that model \(X\) and its minimizing divisor \(H\). Then \(V=H^3=\mu_{\rm mov}(X)\). Set \(c=c_2(X)H\) **on this same nef model**. An arbitrary initial nonnef trace need not have cube \(V\), nor need its pairing with the initial model's \(c_2\) equal this \(c\). This model distinction must be retained in any source transfer.

The definition of the positive minimum itself does not require excluding fibrations. The stronger assertion that every nonzero rational closed movable class is big does require the nonfibred smooth-flop-class hypothesis together with the accepted rational nef realization and numerical semiampleness inputs.

Primary internal references:

- hodge-bounds/work/movable-volume-saturation.md, Result and equations (1)–(3).
- hodge-bounds/work/small-wall-nef-trace-production.md, equations (1)–(2).
- hodge-bounds/work/section-preserving-volume-replacement.md, “A minimum-volume selector.”

The use of numerical semiampleness on the nonbig boundary is not to be confused with the ordinary basepoint-free theorem for a big nef divisor.

## 2. Accepted input and evidence status

Both units' input/README.md explicitly adopt three openai/math manuscripts at commit 1581d4cbdd69a0faf34b2089614fe2a814316a6a:

1. Numerical Semiampleness of Nef Adjoint Divisors, 2026-10-03;
2. Log abundance in characteristic zero, 2026-09-24;
3. Minimal models and Mori fibre spaces for generalized log canonical Q-pairs, 2026-09-24.

Their conclusions are accepted under their actual original hypotheses; the repository instructs against assigning a new independent proof audit of these inputs. Earlier research notes retain their own “pending separate mathematical review” status. The present use of their conclusions should say “in the adopted-input and inherited-proof framework”; it should not present every internal theorem as a published theorem or add an unstated absolute boundedness input.

## 3. Atomicity and local positivity required by the Chern estimate

In the nonfibred class, actual minimality and strict volume decrement imply

\[
h^0(X,H-E)\le1 \qquad (0<E\text{ integral effective}).
\]

Indeed, two independent sections would give a nonzero integral movable moving part \(M\le H-E\). Its nef trace is big in the nonfibred class, and its complete volume is strictly less than \(H^3\), contradicting the minimum. In particular, every subsystem with at least two independent sections has no fixed prime.

The inherited minimum-volume covering theorem gives

\[
H^2S\ge V \quad\text{for moving prime surfaces},\qquad
V\le27(HC)^3 \quad\text{for covering families of integral curves}.
\]

Its common-open/Chow argument upgrades these to the simultaneous conditions needed for local positivity. This is a substantial inherited research theorem, not a consequence of minimality of the cubic alone.

Ein–Küchle–Lazarsfeld, Theorem 3.1, then gives at a very general point

\[
\epsilon(H;1)\ge V^{1/3}/3.
\]

Küchle, Theorem 1.1, for a nef-big line bundle and \(N\ge2\), gives

\[
\epsilon(H;N)\ge
\min\{V^{1/3}/3,\ V^{1/3}(N-1)^{2/3}/N\}.
\]

The dropped published term \(V^{1/3}/2\) is larger than the first retained term. These are finite-\(N\), nef-big results; no freeness, ampleness of \(H\), or Nagata conjecture is assumed.

Original published sources checked in this audit:

- EKL: https://www.math.stonybrook.edu/~roblaz/Reprints/Ein.Kuchle.Laz.LPALB.pdf, Theorem 3.1, printed p. 208.
- Küchle: https://www.numdam.org/article/AIF_1996__46_1_63_0.pdf, Theorem 1.1, printed p. 65.
- Fujino: https://www.math.kyoto-u.ac.jp/~fujino/effective-final.pdf, Theorem 1.1 and Remark 1.2, printed p. 475, used below.

Internal covering source: hodge-bounds/work/minimum-volume-birationality.md. Its proof separately handles exceptional evaluation, so neither a covering family being a fibration nor \(\rho(X)=1\) is assumed.

## 4. Exact Chern statement and proof

Assume:

- \(X\) smooth, connected, complex and projective, \(K_X\simeq\mathcal O_X\);
- \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\);
- no smooth projective flop model is fibred;
- \(H\) is the actual integral nef-big minimum selector;
- \(V\ge27^4=531441\).

Put

\[
m=\lfloor V^{1/4}\rfloor,\quad
D_m=m(m+1)(m+2),\quad
N=\left\lfloor\frac{V-36}{D_m}\right\rfloor,\quad
R_0=V-ND_m\ge36.
\]

At suitable distinct very general points define

\[
\mathcal I=\bigcap_i\mathfrak m_{q_i}^{m},\quad
U=H^0(X,H\otimes\mathcal I),\quad
u=\dim U,\quad
j=h^1(X,H\otimes\mathcal I).
\]

Nef-big vanishing and Riemann–Roch give the exact identity

\[
u=c/12+R_0/6+j\ge6.
\]

The relevant normal-selector-feedback.md theorem is a **dichotomy**:

1. \(s(X):=h^{1,1}(X)+h^{2,1}(X)\le42\); or
2. the complete kernel \(U\) has three-dimensional image.

In the second case resolve its full actual base ideal, with generated moving divisor \(M\) and \(d=M^3\). Every additional base curve and infinitely near condition is retained. The stronger actual nef comparison \(\pi^*H-m\sum E_i\) gives

\[
d\le V-Nm^3<4V^{3/4}.
\]

For its nondegenerate full image, with generic degree \(e_U\),

\[
e_U(u-3)\le d.
\]

Hence the exact joint constraint is

\[
e_U(c+12j+2R_0-36)\le12d.
\]

Discarding only \(e_U\ge1\) and retaining \(j\ge0\) yields

\[
\boxed{c+12j<48V^{3/4}-36.}
\]

The earlier threshold \(V\ge20^4\) yields the weaker constant \(96\). Freeness of \(|H|\), first-image normality, jet surjectivity and rank one are all absent from the theorem's hypotheses.

The surface-image alternative is the inherited arbitrary-six-section theorem hodge-bounds/work/minimum-selector-surface-projection-bound.md. A curve image is excluded by the minimum and the section count. These two geometric steps cannot be replaced by the bare inequality \(h^0(H)\sim V/6\).

Useful precise positivity check: \(N\ge m-3\), \(V\ge27m^3\), and

\[
(m+1)(m+2)(m-4)^2-m^2(m-3)^2
=m^3-15m^2+32m+32>0
\]

for \(m\ge27\). Therefore the quoted finite-point Seshadri theorem really does license the larger weight \(m\).

## 5. The Hodge-sum estimate is a further theorem with a higher threshold

The Chern estimate alone controls neither \(h^{1,1}\) nor the Hodge sum. The exact chain is:

### Small ample model

nef-model-hodge-transfer.md proves that section atomicity makes \(H\) descend integrally to an ample Cartier divisor \(A\) on its canonical Gorenstein ample model \(Y\). No denominator clearing is introduced. A prime contracted to a point contradicts section atomicity. A prime contracted to a curve implies

\[
7c\ge2V-24.
\]

The proof uses line-bundle descent over a klt target and the orbifold \(c_2\) comparison

\[
c_2(X)H=\widehat c_2(Y)A
+\sum_\alpha
\left(n_\alpha+1-\frac1{|G_\alpha|}\right)A C_\alpha.
\]

The coefficient is at least \(3/2\). Combining this with \(c<48V^{3/4}-36\) excludes every divisorial contraction once

\[
V\ge168^4=796594176.
\]

The resulting presentation is projective, small and crepant:

\[
f:X\longrightarrow Y,\qquad H=f^*A,
\]

where \(Y\) has isolated terminal Gorenstein singularities. It includes \(f=\mathrm{id}\). It does not assert that \(H\) is ample on \(X\), free in degree one, or that \(Y\) is globally smoothable.

### Euler–Chern comparison on that same small model

small-model-chern-bound.md proves the intrinsic inequality

\[
e(X)+96c\ge
\sigma(Y)+Q(4096V,16c)\ge0.
\]

Here \(16A\) is very ample and the local correction
\(\sigma(Y)=\sum_p(\mu_p+n_p)\) is retained. It follows that

\[
h^{2,1}(X)\le h^{1,1}(X)+48c.
\]

The proof uses the full projectivization of the singular principal-parts sheaf, a regular zero-locus calculation, and extension of sections across the small exceptional locus. It does not incorrectly declare the jet bundle \(J_X^1(kH)\) nef. The extension from an ample polarization to the nef pullback is performed by taking the section-growth limit first for each fixed ample approximation, so no uniformity in the approximation error is implicitly required.

### Full source Picard number

positive-hodge-production.md uses \(q=1536\), \(k=m-2\), the actual point blowup \(W\), and a smooth surface \(S\) cut out by the generated even adjoint multiple. With the same \(N\),

\[
h^{1,1}(X)+N
\le\frac{q^3(V-Nk^3)+2q^2Nk^2+qc-2}{2}.
\]

The injection is for all \(H^2(W)\), not merely Cartier classes on \(Y\). Its proof uses the perverse pushforward for the small map and Artin vanishing, over both \(\mathbf Q\) and \(\mathbf F_2\). Evenness makes the mod-two restriction image totally isotropic. The \(H_1\)-torsion contributions cancel when converting the mod-two dimension inequality to rational Betti numbers. Thus no torsion-free cohomology or simply connectedness premise is hidden.

Using \(V-Nk^3<10V^{3/4}\), \(Nk^2<V^{3/4}\), and the Chern bound gives

\[
h^{1,1}(X)<18\,121\,789\,440V^{3/4}
\]

and then

\[
\boxed{s(X)<36\,243\,581\,184V^{3/4}.}
\]

This displayed constant is valid for \(V\ge168^4\) in the nonfibred residual outside \(s\le42\). It is not the advertised constant for every bounded alternative.

## 6. Correct sequence statement

The safe conclusion is:

> If \(s(X_i)\to\infty\), pass to the residual nonfibred minimum-selector sector after deleting the known Hodge-bounded alternatives. Then \(V_i\to\infty\) and \(c_i/V_i\to0\). On this sector one also has \(s(X_i)/V_i\to0\).

The first implication uses the already accepted fact that a uniformly bounded positive integral movable volume gives a birationally and Hodge-bounded collection. Its concrete proof uses a universal free multiple of the nef trace and bounded degree; the flop/deformation spectrum theorem is stronger than what is needed merely for this implication.

One must not state that **every** sequence with \(V_i\to\infty\) satisfies the Chern ratio conclusion without removing the Hodge-\(42\) alternative. Nor does an unbounded set of Hodge numbers imply a limit along an arbitrarily interspersed sequence; choose a subsequence with \(s_i\to\infty\).

For each \(\varepsilon>0\), in the residual branch,

\[
c\ge\varepsilon V
\quad\Longrightarrow\quad
V< (48/\varepsilon)^4
\]

above the threshold. Including the lower-volume sector gives the safe bound
\(\max\{27^4,(48/\varepsilon)^4\}\), and the excluded \(s\le42\) sector is Hodge bounded separately.

## 7. What has and has not been supplied to the source-recovery problem

The hypotheses do supply:

- a genuine integral minimum with \(V\in\mathbf Z_{>0}\);
- section atomicity on its nef smooth representative;
- exact jet-kernel dimension, including superabundance \(j\);
- point-positivity certificates and sublinear moving degree;
- eventual smallness of the selector's ample model;
- sublinear Chern and full Hodge estimates on the stated residual branch.

They do not supply:

- a uniform upper bound on \(V\);
- a lower bound for a different divisor's relative MMP compatibility threshold;
- equality of the volume of a generated divisor on a blowup and that of its source trace;
- a uniform bound for every first-image ramification or extracted valuation;
- freedom to reapply the minimum-selector theorem to an auxiliary non-Calabi–Yau blowup;
- any implication from Hodge boundedness alone to birational boundedness;
- finiteness of deformation classes of all smooth models from birational boundedness alone.

In particular, if a newly produced integral movable-big \(D_X\) has \(W=\operatorname{vol}(D_X)\), minimality only gives \(W\ge V\). The sublinear theorem applies with the actual minimum \(V\), not with an auxiliary moving cube and not automatically with \(W\) when \(D_X\) is nonminimal. A proposed new estimate for its recovery price must use additional geometry.

## 8. Audit outcome

No new missing freeness, rank-one, simple-connectedness, or target-normality assumption was found in the recorded \(O(V^{3/4})\) proof chain. The essential corrections to a short summary are the residual-sector dichotomy, the thresholds, use of the same nef source model for \(c\), and the explicit adopted-input/inherited-research-proof status. The published positivity and effective basepoint-free statements were checked in their original sources; the large inherited covering-curve and surface-projection theorems remain adopted at their recorded research status, not newly independently certified.


## Reference resolution

All inherited-note filenames above refer to the immutable reference snapshot recorded in [SOURCES.md](../SOURCES.md). The new deductions of this attempt are distinguished from the inherited research proofs; both remain subject to mathematical review.
