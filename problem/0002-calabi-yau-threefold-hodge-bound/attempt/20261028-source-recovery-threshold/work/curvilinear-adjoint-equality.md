# The zero quadratic adjoint defect: actual curvilinear bases and exact threshold

Date: 2026-10-29 UTC. This continues the actual minimum-selector construction through commit `c8735e1fee12997e18e32d5ed267442083da3aa8`. The new classification is a conditional theorem about the actual complete base ideal, not a construction of Calabi–Yau examples.

## 1. Hypotheses, the two gaps, and evidence status

Let \(X\) be a smooth strict projective CY threefold and let \(H\) be the actual integral nef-big minimum-volume selector in the audited nonfibred smooth-flop sector. Write
\[
V=H^3,\qquad a:Z\longrightarrow X,\qquad a^*H=M+F,
\]
where \(a\) principalizes the complete base ideal \(I=\mathfrak b_H\), \(M\) is generated and big, and the first \(H\)-map is birational. There is no fixed source prime. Use the source volume form to choose \(K_Z=K_{Z/X}\ge0\), and put
\[
\Delta=V-M^3,\qquad \eta=K_ZM^2.
\]

The two defects are
\[
\epsilon_n=h^0(X,nH)-h^0(Z,nM),\qquad
\delta_n=h^0(X,nH)-h^0(Z,K_Z+nM).
\tag{1.1}
\]
Thus \(\epsilon_n\) is the **normalized first-image gap** and \(\delta_n\) is the **one-adjoint gap**. They are different, and \(0\le\delta_n\le\epsilon_n\).

The [previous adjoint calculation](uniform-residual-adjoint-recovery.md) gives
\[
\delta_n=\frac{n^3-n}{6}\Delta-\frac{n^2-n}{4}\eta,
\qquad \eta\in2\mathbb Z_{\ge0},\quad 0\le\eta\le2\Delta.
\tag{1.2}
\]
For the actual reserve-21 construction, \(m=\lfloor V^{1/4}\rfloor\ge51\) and \(\Delta<26m^3\). The all-degree marked quotient is isomorphic to the original quotient, so \(\epsilon_n\) is also the actual marked normalization gap.

The new input used below is **freeness of the complete \(|2H|\)**. In the present selector sector this follows from the pinned internal all-Chern Du Val theorem, whose scope and pending-review status are audited in [du-val-source-recovery.md](du-val-source-recovery.md). It is not one of the three explicitly adopted `openai/math` manuscripts and is not being presented as a published theorem. The local classification below is independently proved assuming \(|2H|\) free. The triple-adjoint test additionally uses \(|3H|\) free, also proved in that note under the same inherited input.

## 2. Quadratic adjoint equality detects a threshold, not freeness

Let
\[
J_n=\mathcal J_X(I^n),\qquad Z_n=V(J_n).
\]
Local vanishing identifies
\[
a_*\mathcal O_Z(K_Z-nF)=J_n,\qquad
H^1(X,nH\otimes J_n)=0,
\]
the second assertion following from Kawamata–Viehweg vanishing for \(K_Z+nM\) and Leray. Therefore the quotient sequence gives
\[
\boxed{\delta_n=h^0(Z_n,\mathcal O_{Z_n}(nH)).}
\tag{2.1}
\]
These are multiplier ideals of powers of the **degree-one** base ideal. They are not the base ideals of the complete systems \(|nH|\).

Because \(2H\) is globally generated, any nonempty \(Z_2\) receives a nonzero restricted global section of \(2H\). Hence
\[
\boxed{\delta_2=0
\ \Longleftrightarrow\ J_2=\mathcal O_X
\ \Longleftrightarrow\ \operatorname{lct}(I)>2.}
\tag{2.2}
\]
The strict inequality matters: at the first jumping number the multiplier ideal is already nontrivial. For the unit ideal, set \(\operatorname{lct}(I)=+\infty\).

In contrast, the [quadratic normalization criterion](quadratic-normalization-test.md) gives
\[
\epsilon_2=0\quad\Longleftrightarrow\quad I=\mathcal O_X.
\tag{2.3}
\]
In the present stronger scope this has a short proof: \(H^0(Z,2M)\) consists of source sections lying in \(\overline{I^2}\), so all of them vanish at every base point, whereas the complete \(2H\) has a nonvanishing section there. Equality is impossible if the base is nonempty.

## 3. Local classification of the actual ideal

**Theorem.** For an ideal \(I\) on a smooth complex threefold, \(\operatorname{lct}(I)>2\) holds if and only if either \(I=\mathcal O_X\), or its zero scheme is finite and at each point \(p\) one can choose formal regular coordinates with
\[
\boxed{\widehat I_p=(x,y,z^{k_p}),\qquad k_p\ge1.}
\tag{3.1}
\]
This is a statement about the raw ideal after completion, not just its integral closure.

**Proof.** A positive-dimensional component of the zero scheme has generic codimension at most two. Its source-prime valuation in codimension one, or the ordinary blowup of its smooth generic locus in codimension two, has log discrepancy at most two and positive ideal order, forcing \(\operatorname{lct}(I)\le2\). Thus the zero scheme is finite.

Fix a point \(p\), and consider the image of \(I_p\) in \(\mathfrak m_p/\mathfrak m_p^2\). If its dimension is at most one, choose a regular coordinate \(x\) spanning that image when it is nonzero. Then
\[
\widehat I_p\subset (x)+(y,z)^2.
\]
The monomial valuation of weights \((2,1,1)\) has log discrepancy four and order at least two on this ideal, again giving threshold at most two. The zero-dimensional linear image is covered by the same containment. Therefore \(I_p\) contains two elements with independent linear parts.

Take these elements as regular parameters \(x,y\). The image of \(I_p\) in the regular one-dimensional quotient \(\mathcal O_{X,p}/(x,y)\) is generated by \(z^k\) times a unit, for some finite \(k\ge1\). Since \(x,y\) already belong to the ideal, subtracting their multiples from a lifted generator and dividing by a lifted unit gives \(I_p=(x,y,z^k)\) in regular parameters. In particular the displayed completed normal form holds.

Conversely the Newton polyhedron of \((x,y,z^k)\) is
\[
P_k=\{(u,v,w)\in\mathbb R_{\ge0}^3:ku+kv+w\ge k\}.
\]
Howald's formula gives local log canonical threshold \(2+1/k>2\). There is also an explicit resolution check: blow up the point and continue in the sole chart with residual ideal \((u,v,z^{k-1})\). After \(j\) point blowups, the remaining chart has
\[
x=z^j u_j,\quad y=z^j v_j,\qquad
I\mathcal O=z^j(u_j,v_j,z^{k-j}).
\]
Each next point lies only on the newest exceptional component. The process ends after \(k\) steps, with simple normal crossing exceptional support and coefficients \(b_j=j\), \(a_j=2j\) on the final strict transform of the \(j\)-th exceptional divisor. It computes the threshold as \(\min_{1\le j\le k}(2j+1)/j=2+1/k\). This proves the equivalence. \(\square\)

Combining (2.2) and the theorem, the zero quadratic adjoint gap is exactly the finite curvilinear-base branch. A general \(H\)-member is then smooth: Bertini applies off the finite base, and at each base point its general linear term is nonzero. The form (3.1) by itself is **not** evidence that such a nonempty base is realized by a minimum-volume CY selector.

## 4. Exact residual endpoint and one half canonical correction

For an exceptional valuation let \(b(v)=v(I)\), and let \(a_X(v)=A_X(v)-1\) be its ordinary discrepancy. The intrinsic smooth endpoint is
\[
\sigma_H=\inf_{b(v)>0}\frac{a_X(v)}{b(v)}.
\]
It is computed on a log resolution and is the same residual endpoint as in the actual marked construction.

If \(\delta_2=0\), then \(\operatorname{lct}(I)>2\), so
\[
a_X(v)+1>2b(v).
\]
Integrality implies \(a_X(v)\ge2b(v)\), hence \(2F\le K_Z\). If the base is nonempty, its ordinary point blowup has \(a=2\) and \(b=1\), by (3.1). It attains the bound. Consequently
\[
\boxed{\delta_2=0\ \Longleftrightarrow\ \sigma_H\ge2,\qquad
I\ne\mathcal O_X, \delta_2=0\ \Longrightarrow\ \sigma_H=2.}
\tag{4.1}
\]
For the free case \(\sigma_H=+\infty\). Conversely, \(\sigma_H\ge2\) gives \((a_i+1)/b_i>2\) on a finite log resolution, which verifies the strict lct statement used in (4.1).

In the nonfree actual sector the preceding Du Val input gives the overall range
\[
1\le\sigma_H\le2.
\]
Thus \(\delta_2>0\) is exactly the remaining range \(1\le\sigma_H<2\); it is not excluded here.

The integral recovery at the equality endpoint is
\[
\boxed{R(Z,2M+K_Z)=R(X,2H).}
\tag{4.2}
\]
Indeed \(2M+K_Z=a^*(2H)+(K_Z-2F)\), and the parenthesized divisor is effective and exceptional. On the actual marked model \(W=\operatorname{Bl}_{\mathcal P}Z\),
\[
\boxed{R(W,2M_U+K_W)=R(T,2Q_{m-1}),}
\tag{4.3}
\]
and the complete-volume profile becomes
\[
\boxed{\operatorname{vol}_W(K_W+tM_U)
=t^3V-N\max\{tm-2,0\}^3\quad(0<t\le2).}
\tag{4.4}
\]
The full marked endpoint remains \(\sigma_U=2/m\); (4.4) tracks the remaining point conditions beyond that endpoint. Unloading the points in (4.3) recovers \(2H\), of complete source volume \(8V\). Dividing by two only returns the same rational presentation of \(H\); it does not produce a smaller integral source class. None of these endpoints is the old proper-quartic MMP number \(\tau\).

## 5. Length, every multiplier ideal, and the remaining normalized gap

For \(I_k=(x,y,z^k)\), membership in the ordinary power is equivalent to
\[
x^\alpha y^\beta z^\gamma\in I_k^n
\ \Longleftrightarrow\ k\alpha+k\beta+\gamma\ge nk.
\tag{5.1}
\]
This follows because \(\alpha+\beta\) is integral: if \(\alpha+\beta<n\), the necessary remaining power of \(z\) is exactly \(k(n-\alpha-\beta)\). Every power is therefore integrally closed. There are
\[
\operatorname{length}(\mathcal O/I_k^n)
=k\binom{n+2}{3}
\tag{5.2}
\]
missing monomials, obtained by writing \(\gamma=kq+r\), \(0\le r<k\), and counting \(\alpha+\beta+q<n\).

The three general sections used to calculate \(H^3\) generate \(I_p\) at every finite base point: a general three-by-three matrix on \(I_p/\mathfrak m_pI_p\) is invertible. Their local intersection multiplicity is therefore \(\operatorname{length}(\mathcal O_p/I_p)=k_p\). Away from the base, the remaining intersection degree is \(M^3\), using a general complete intersection on the generated resolution. Hence
\[
\boxed{\Delta=\operatorname{length}V(I)=\sum_p k_p,\qquad \eta=2\Delta.}
\tag{5.3}
\]
An independent canonical-surface proof appears in [canonical-surface-defects.md](canonical-surface-defects.md): each ideal \((u,z^{k_p})\) requires exactly \(k_p\) successive simple surface base points.

Howald's interior condition at integral coefficient \(n\) is
\[
k(\alpha+1)+k(\beta+1)+(\gamma+1)>nk.
\]
Because the left side is integral, it is equivalent to
\(k\alpha+k\beta+\gamma\ge(n-2)k\). Thus, globally in this branch,
\[
\boxed{\mathcal J_X(I^n)=I^{\max(n-2,0)},\qquad
\delta_n=\Delta\binom n3\quad(n\ge1).}
\tag{5.4}
\]
The successive point principalization above verifies the multiplier-ideal equality directly in regular local parameters. Its inequalities are \(j\alpha+j\beta+\gamma\ge(n-2)j\) for \(1\le j\le k\); for \(n\ge2\) the final inequality \(j=k\) implies all the others and is precisely membership in \(I^{n-2}\). For \(n=1\) every inequality is automatic. Thus no compatibility with a hypothetical singular normalized blowup is needed. Globally, if the base is nonempty,
\[
\operatorname{lct}(I)=2+\frac1{\max_p k_p}.
\]

For the normalization gap, integral closedness of every power gives
\[
H^0(Z,nM)=H^0(X,nH\otimes I^n).
\]
Since \(H^1(X,nH)=0\), the source evaluation sequence yields the distinct exact formula
\[
\boxed{\epsilon_n=
\Delta\binom{n+2}{3}-h^1(X,nH\otimes I^n).}
\tag{5.5}
\]
No higher-direct-image assertion for \(\mathcal O_Z(-nF)\) is needed for this argument. In particular \(\delta_2=0\) leaves
\[
\epsilon_2=4\Delta-h^1(X,2H\otimes I^2)>0
\quad\text{whenever }\Delta>0.
\tag{5.6}
\]
The strict positivity follows from complete \(|2H|\) freeness, not from a conjectural estimate on the cohomology. At degree one the same sequence gives \(h^1(X,H\otimes I)=\Delta\). The general threefold formula, including positive-dimensional bases, is proved in [graded-normalization-cohomology.md](graded-normalization-cohomology.md).

The actual geometric budget only gives
\[
\sum_p k_p=\Delta<26m^3\le26V^{3/4}.
\]
It bounds the total finite-base length; it neither forces that length to vanish nor supplies a uniform bound for \(V\).

## 6. The exact adjoint hierarchy and a cubic freeness test

Without imposing \(\delta_2=0\), rewrite (1.2) using \(\eta=2\Delta-2\delta_2\):
\[
\boxed{\delta_n=\binom n3\Delta+\binom n2\delta_2\quad(n\ge1).}
\tag{6.1}
\]
In particular \(\delta_3=\Delta+3\delta_2\). Because the complete \(|3H|\) is free, (2.1) shows
\[
\delta_3=0\quad\Longleftrightarrow\quad \mathcal J(I^3)=\mathcal O_X
\quad\Longleftrightarrow\quad\operatorname{lct}(I)>3.
\]
Any nonunit ideal on a smooth threefold has threshold at most three: a source-prime valuation, or the blowup of the smooth generic locus of a component of codimension \(c\ge2\), has log discrepancy \(c\le3\) and positive ideal order. Therefore
\[
\boxed{\delta_3=0\ \Longleftrightarrow\ \Delta=0
\ \Longleftrightarrow\ |H|\text{ free}
\ \Longleftrightarrow\ \epsilon_2=0.}
\tag{6.2}
\]
For the implication \(\Delta=0\Rightarrow\delta_3=0\), use \(0\le\eta\le2\Delta\) in (1.2). The surface proof also proves \(\eta=0\) equivalent to these conditions and checks that contracted crepant curves cannot hide a zero-cost base component.

This sharpens the remaining research question. The zero **quadratic adjoint** branch is geometrically classified, but it can retain a nonzero **quadratic normalization** gap. To prove freeness one must also eliminate its finite curvilinear length, or prove the cubic adjoint gap vanishes. Even freeness alone would still leave the problem of producing a different actual integral source class with sublinear complete volume.

## 7. Verification, references, and scope

The local classification and its surface counterpart were derived independently in this session. The exact polynomial, monomial-power, colength, multiplier-ideal and threshold calculations are checked by [check_canonical_defects.py](../script/check_canonical_defects.py); its finite checks supplement the general proofs above and do not certify the CY inputs or their geometric realization.

- J. A. Howald, *Multiplier ideals of monomial ideals*, Main Theorem, original preprint PDF p. 2, [arXiv:math/0003232](https://arxiv.org/pdf/math/0003232); published in Transactions of the AMS 353 (2001), 2665–2671, [DOI 10.1090/S0002-9947-01-02720-9](https://doi.org/10.1090/S0002-9947-01-02720-9). The Newton-interior formula and its proof were read directly; all calculations for \((x,y,z^k)\) above are explicit specializations.
- R. Lazarsfeld, *A short course on multiplier ideals*, Theorems 2.2–2.3 (local vanishing) and the log-resolution definition, [author PDF](https://www.math.stonybrook.edu/~roblaz/Reprints/Lazarsfeld.PCMI.Short.Course.MI.pdf).
- Internal input status and exact reference blobs: [du-val-source-recovery.md](du-val-source-recovery.md) and [SOURCES.md](../SOURCES.md).
- Earlier actual marked geometry and adjoint RR: [marked-tuple-base-preservation.md](marked-tuple-base-preservation.md), [uniform-residual-adjoint-recovery.md](uniform-residual-adjoint-recovery.md).

There is no newly constructed minimum-selector example, counterexample, estimate for the old quartic \(\tau\), or integral CY source-volume descent. The single-branch constraints do not establish global Hodge or birational boundedness, and do not imply deformation finiteness of all smooth models.
