# Degree-one jet rings: exact recovery cost and a sublinear original-image defect

**Fourth-continuation update:** [Marked-tuple base preservation](marked-tuple-base-preservation.md) upgrades the all-degree quotient surjection below to an isomorphism. The [quadratic normalization theorem](quadratic-normalization-test.md) improves the fixed-degree freeness test to degree two, identifies source and jet freeness, and proves \(|nQ_m|\) free for every \(n\ge4\) on the same very-general tuple. The [uniform residual adjoint calculation](uniform-residual-adjoint-recovery.md) gives the moving-system profile throughout \(0<t\le\sigma_H\), with \(\sigma_H\ge1/2\). No smaller integral CY source volume follows.

Date: 2026-10-29 (UTC). Continuation after the actual full \(U\)-map was proved birational. New deductions below use the same minimum selector, same retained tuple, and full section spaces. They give a degree-by-degree comparison of normalized-ring defects, an exact marked-point recovery profile, and an obstruction to obtaining a new source class by nonnegative adjunction. No uniform source-volume bound is proved.


All minimum-selector, nonfibred smooth-flop and adopted-input hypotheses remain exactly those in [assumption-audit.md](assumption-audit.md). In particular, the available positivity and section atomicity are not asserted for an arbitrary nef-big polarization. The exact retained tuple and preceding birationality theorem are in [marked-companion-volume-exclusion.md](marked-companion-volume-exclusion.md).

## 1. Actual source, point and normalized image rings

Let \(X\) be the smooth strict CY minimum-selector model, \(H\) integral nef-big, \(V=H^3=\mu_{\rm mov}(X)\), and \(c=c_2(X)H\). Retain
\[
m=\lfloor V^{1/4}\rfloor\ge51,\quad
D_m=m(m+1)(m+2),\quad
N=\left\lfloor\frac{V-36}{D_m}\right\rfloor-21.
\]
Blow up the actual marked points:
\[
\pi:T\to X,\qquad E=\sum_iE_i,\qquad Q_\ell=\pi^*H-\ell E.
\]
The inherited positivity gives \(Q_{m+5}\) nef-big. The previous continuation proves that
\[
U=H^0(T,Q_m)=H^0(X,H\otimes I_{\mathcal P}^m)
\]
is birational. In particular all rings below share the same graded fraction field.

Distinguish
\[
R_H=\bigoplus_{n\ge0}H^0(X,nH),\quad
A_H=\mathbf C[H^0(X,H)],\quad B_H=\overline{A_H},
\]
and
\[
A_U=\mathbf C[U],\quad B_U=\overline{A_U},\quad
S_\ell=\bigoplus_{n\ge0}H^0(T,nQ_\ell)
=\bigoplus_{n\ge0}H^0(X,nH\otimes I_{\mathcal P}^{n\ell}).
\]
Thus \(S_0=R_H\) and
\[
A_U\subset B_U\subset S_m\subset R_H,\qquad
B_U\subset B_H\subset R_H.
\tag{1}
\]
The full section rings \(S_\ell\), \(0\le\ell\le m\), are normal. They are finitely generated: \(Q_\ell\) and \(Q_\ell-K_T=Q_{\ell+2}\) are nef-big, and ordinary base-point-freeness applies. Fujino gives global generation of the complete system \(|1536Q_m|\); this is not a claim that the section ring is generated in degree one.

Normalization of \(A_U\) is not silently identified with \(S_m\). The former retains residual base conditions of the degree-one system; the latter retains only the explicitly prescribed point conditions.

Here \(B_U\) is the full section ring \(R(Y_U,B)\) of the ample hyperplane bundle on the normalized first image. Indeed that ring is normal, has the common fraction field, and is finite over \(A_U\) by the finite normalization of the projective image and Serre finite generation. On a resolution \(g:W\to Y_U\), it is also \(\bigoplus_n H^0(W,nM_U)\), since \(g_*\mathcal O_W=\mathcal O_{Y_U}\). The analogous statement holds for \(B_H\). This explains exactly which residual base orders the two normalized image rings retain.


## 2. Exact point-ring Hilbert function, in every positive degree

Since \(K_T=2E\),
\[
nQ_m-K_T
=n\left(\pi^*H-(m+2/n)E\right)
\]
is nef-big for every integer \(n\ge1\). Kawamata–Viehweg therefore gives \(H^i(T,nQ_m)=0\) for \(i>0\).

The point-blowup pushforward is
\[
\pi_*\mathcal O_T(-nmE)=I_{\mathcal P}^{nm},\qquad
R^j\pi_*\mathcal O_T(-nmE)=0\quad(j>0).
\]
The higher-direct-image vanishing follows, for example, from formal functions and the vanishing of higher cohomology of all nonnegative twists on the exceptional \(\mathbf P^2\)'s. Consequently the actual evaluation to all fat points of order \(nm\) is surjective.

Nef-big CY Riemann–Roch and the fat-point length give the exact formula
\[
\boxed{
\dim S_{m,n}
=\frac{n^3(V-Nm^3)}6
-\frac{n^2Nm^2}2
+\frac{n(c-4Nm)}{12}
\qquad(n\ge1).
}
\tag{2}
\]
In particular
\[
\boxed{
\dim R_{H,n}-\dim S_{m,n}
=N\binom{nm+2}{3}.
}
\tag{3}
\]
The marked-point saturation loss is therefore explicit in every degree, not just asymptotically. Its cubic coefficient is \(Nm^3=V-O(V^{3/4})\).

The same computation applies to \(S_\ell\), replacing \(m\) by \(\ell\), for every \(0\le\ell\le m\).

## 3. A new degree-by-degree comparison with the original first image

The previous positivity actually gives
\[
H^1(X,H\otimes I_{\mathcal P}^{m+3})=0.
\]
Therefore the complete degree-one space \(H^0(X,H)\) surjects onto *all* jets through degree \(m+2\) at all marked points, including lower orders.

### Jet multiplication lemma

For every \(n\ge1\), the degree-\(n\) algebra piece \(A_{H,n}\) already surjects onto
\[
\bigoplus_i H^n|_{q_i}\otimes
\mathcal O_{X,q_i}/\mathfrak m_{q_i}^{\,n(m+2)+1}.
\tag{4}
\]

To prove this, fix a point \(q_i\) and a monomial \(z^\alpha\) of total degree at most \(n(m+2)\). Split it into a product of \(n\) monomials of degrees at most \(m+2\), allowing degree zero. For each factor choose an actual section of \(H\) whose jet at \(q_i\) is that monomial modulo \(\mathfrak m_{q_i}^{m+3}\), and whose jets at every other marked point are zero modulo the same order. Their product belongs to \(A_{H,n}\), has leading term \(z^\alpha\) at \(q_i\), and differs from that monomial only in higher total degree. At every other marked point it vanishes to order at least \(n(m+3)\).

Choose one such product for every monomial and every marked point. Ordered by total degree, the resulting coefficient matrix is triangular with diagonal one in the finite jet quotient, and the different marked points are separated. This proves (4). The argument does not assume surjectivity of any global multiplication map onto the full section ring.

Since \(nm\le n(m+2)+1\), every section in \(R_{H,n}\) can therefore be corrected by an element of \(A_{H,n}\subset B_{H,n}\) to vanish to order \(nm\) at all marked points. In other words,
\[
R_{H,n}=S_{m,n}+A_{H,n}.
\tag{5}
\]
Together with \(B_U\subset B_H\), this proves the natural surjection
\[
\boxed{
S_{m,n}/B_{U,n}\ \twoheadrightarrow\
R_{H,n}/B_{H,n}
\qquad(n\ge1).
}
\tag{6}
\]

This is stronger than a volume inequality. The original normalized first-image defect in every degree is controlled by the residual normalization defect of the actual birational high-jet system.

### Consequences

Let \(d_H\) be the ample hyperplane cube on the normalized complete \(|H|\)-image, and \(d_U\) that on the normalized \(U\)-image. Put
\[
q=Q_m^3=V-Nm^3.
\]
Taking the cubic asymptotics in (6) gives
\[
\boxed{
0\le V-d_H\le q-d_U<26V^{3/4}.
}
\tag{7}
\]
This is a sublinear bound for the **original first-image volume defect**. It is not an eligible smaller source volume.

There is also a finite-degree sufficient criterion. [The pinned original degree-one normalization theorem](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/degree-one-normalization-base-obstruction.md) gives
\[
|H|\text{ free}\Longleftrightarrow B_{H,4}=R_{H,4}.
\]
Thus (6) yields
\[
\boxed{B_{U,4}=S_{m,4}\ \Longrightarrow\ |H|\text{ free}.}
\tag{8}
\]
For completeness, [Liu, Theorem 1.2](https://arxiv.org/pdf/1809.00481) makes \(|4H|\) free on the smooth CY source. If \(|H|\) had positive base order \(b\) at an exceptional valuation, every element of \(B_{H,4}\) would have order at least \(4b\), while some section of the free \(|4H|\) has order zero there. Thus equality in degree four forbids every base valuation. Conversely a free birational \(|H|\) has normalized image ring equal to its full section ring. No assertion that \(4Q_m\) is free is used.

The fourth-degree defect has the explicit upper bound
\[
\begin{aligned}
\dim(R_{H,4}/B_{H,4})
&\le\dim(S_{m,4}/B_{U,4})\\
&\le\frac{32}{3}q-8Nm^2+\frac c3-\frac43Nm.
\end{aligned}
\tag{9}
\]
In the audited low-Chern residual \(c<48V^{3/4}\), it follows that
\[
\boxed{
\dim(R_{H,4}/B_{H,4})<\frac{880}{3}V^{3/4}<294V^{3/4}.
}
\tag{10}
\]
The exact expression (9) is preferable when retaining the actual \(c,m,N\).

A geometric check of (7) is available. Resolve \(U\) and \(|H|\) on one model without changing neighborhoods of the marked planes:
\[
a^*H=M_U+mE+F_{\rm res}=M_H+F_H.
\]
Since \(U\subset H^0(X,H)\) and \(|H|\) is generated at the marked points, \(F_H\le F_{\rm res}\). The divisor
\[
D_U=M_U+mE
\]
is nef: its restriction to each marked plane is zero, and on every other curve it is a nef divisor plus an effective divisor with nonnegative intersection. Moreover
\[
D_U^3=d_U+Nm^3,\qquad M_H\ge D_U.
\]
Volume monotonicity gives \(d_H\ge d_U+Nm^3\), exactly (7).

Neither (7) nor (10) forces the residual defect to vanish. The actual minimum cannot be applied to \(d_H\), \(d_U\), or \(D_U^3\) without a crepant CY model carrying the proposed integral class.

## 4. The actual full point-ring cube has the sharp \(4/3\) recovery scale

The exact floor range is
\[
m-24\le N\le m-20,\qquad
36+21D_m\le R_0:=V-ND_m<36+22D_m.
\]
Since
\[
q=R_0+N(3m^2+2m),
\]
we obtain
\[
24m^3-7m^2-6m+36\le q
<25m^3+8m^2+4m+36.
\]
For \(m\ge51\),
\[
23m^3<q<26m^3.
\]
Using \(m^4\le V<(m+1)^4\) and \(23(51/52)^3>21\) yields
\[
\boxed{21V^{3/4}<q<26V^{3/4}.}
\tag{11}
\]
Equivalently
\[
(q/26)^{4/3}<V<(q/21)^{4/3}.
\tag{12}
\]
This is an exact two-sided scale for the actual full nef point ring. It does not require an artificial generated pencil or a speculative new source.

Along a hypothetical unbounded source sequence, the recovery exponent \(4/3\) is therefore realized by these very point-ring models. Without existence of such a sequence, this is not a counterexample to any proposed global bound. It says precisely what this particular model's small polarization volume has discarded.

## 5. Normalization and fixed shifts cannot erase the marked conditions

For \(0\le\ell<k\le m\), the inclusions
\[
S_k\subsetneq S_\ell
\]
are inclusions of normal finitely generated rings with the same graded fraction field. They are not finite, and their conductor is zero.

For a direct proof of the latter, choose a degree-one section \(u\in S_\ell\) of exact order \(\ell\) at one marked point, using the available jet surjectivity. For a nonzero homogeneous \(b\in S_k\) of degree \(d\), set
\[
\beta=\operatorname{ord}_{q_i}(b)-dk\ge0.
\]
Then
\[
\operatorname{ord}_{q_i}(bu^r)-(d+r)k
=\beta+r(\ell-k)<0
\]
for large \(r\), so \(bu^r\notin S_k\). A nonhomogeneous prospective conductor element is treated by a nonzero homogeneous component; degrees prevent cancellation. Thus no fixed conductor multiplier repairs the inclusion. Nonfiniteness also follows directly from normality and the common fraction field.

For a fixed integer \(j\ge0\), \(j<m\), the adjunction/point-unloading shift is
\[
Q_{m-j}=Q_m+jE,
\]
and its cube is
\[
Q_{m-j}^3=q+N(3m^2j-3mj^2+j^3)
\le(26+4j)V^{3/4}.
\tag{13}
\]
Every such complete ring still has source trace \(H\). More generally \(j=o(m)\) leaves its cube \(o(V)\), while preserving that same source class. A smaller auxiliary cube after a bounded number of adjunction shifts is not a new source divisor.

The residual normalization defect is separate. If \(B_U\ne S_m\), its conductor into \(S_m\) is also zero. An actual positive residual base valuation forces linear vanishing in \(B_U\); a nonvanishing section of the free \(|1536Q_m|\) and its powers violate any fixed conductor multiplier.

In fact the same argument gives the finite test
\[
\boxed{
|Q_m|\text{ free}\Longleftrightarrow
B_U=S_m\Longleftrightarrow
B_{U,1536}=S_{m,1536}.
}
\tag{14}
\]
This detects residual base on \(T\); it does not remove the marked point conditions relative to \(X\).

## 6. Exact adjoint volume profile and its integral-source limitation

On the actual point blowup,
\[
K_T+tQ_m=t\pi^*H+(2-tm)E.
\]
For rational \(0<t\le2/m\), the exceptional remainder is effective, so the complete section ring equals the source ring of \(tH\) in divisible degrees. For \(t>2/m\), the divisor is nef-big, with point coefficient \(tm-2>0\). Consequently for every real \(t>0\),
\[
\boxed{
\operatorname{vol}_T(K_T+tQ_m)
=t^3V-N\bigl(\max\{tm-2,0\}\bigr)^3.
}
\tag{15}
\]
The exact full-source recovery endpoint for this family is \(2/m\).

This is a different parameter from the old normal-closure MMP \(\tau\), whose retained new quartic branch at this point count has now been excluded. It is not a claimed bound for that \(\tau\).

At the endpoint, the recovered source class is the rational class \((2/m)H\). Its small rational volume does not satisfy the integral minimum. The numerical class of \(H\) is primitive: divisibility by an integer greater than one in the integral numerical lattice would give a smaller integral big class in the closed movable cone, contradicting actual minimality. Thus the least denominator clearing returns \(H\) when \(m\) is even and \(2H\) when \(m\) is odd. The resulting complete integral source volume is \(V\) or \(8V\), respectively.

There is also a direct descent calculation. Within the lattice generated by \(\pi^*H\) and the marked exceptional planes, a class
\[
aQ_m+\sum_i b_iE_i
\]
can descend through their blowdown only if its restriction to every \(E_i\) vanishes, i.e. \(b_i=am\). It then equals \(a\pi^*H\). Thus simply adding exceptional corrections cannot preserve the small cube while producing an integral polarization on the original CY.

## 7. Nonnegative complete adjunction preserves the source trace

Let \(a:W\to X\) be any smooth resolved graph of the actual \(U\)-map and \(M\) its generated moving divisor. Then \(a_*M\sim H\). Use the source volume form to write
\[
K_W=E_W\ge0,
\]
with \(E_W\) source-exceptional.

For every pair of integers \(p\ge1\), \(r\ge0\), the complete system \(|pM+rK_W|\) contains
\[
\Omega_W^r\cdot \operatorname{Sym}^p U.
\]
The product system generates \(pM\), so this subsystem has fixed divisor exactly \(rE_W\). If \(Z_{p,r}\) is the complete system's full fixed divisor, then
\[
0\le Z_{p,r}\le rE_W.
\]
Its complete moving divisor therefore has the exact source divisor-class trace
\[
\boxed{
a_*\operatorname{Mov}|pM+rK_W|\sim pH,\qquad
\operatorname{vol}_X(pH)=p^3V.
}
\tag{16}
\]
This equality concerns the pushed-forward divisor class and its **complete source volume**; it does not identify the carried subsystem with all of \(H^0(X,pH)\). Further smooth base resolutions only add canonical exceptional divisors and preserve this statement. Any full graded model preserving these complete sections preserves the same trace.

This extends the inherited pencil trace obstruction to the actual birational \(U\)-system. Repeated nonnegative adjunction and normalization may improve auxiliary models, but these operations alone cannot generate a different, smaller integral source class.

## 8. Compatibility with the actual projective plane contraction

The full projective construction is proved in [degree-one-point-unloading.md](degree-one-point-unloading.md). On the normalized \(U\)-image \(Y_U\), the marked \(T_i\simeq\mathbf P^2\) lie in its smooth locus, with normal bundle \(\mathcal O(-1)\), and the ample hyperplane \(B\) restricts to \(\mathcal O(m)\). The birational map is an isomorphism near these planes: the actual \(U\)-map is an immersion there, and proper birationality over a normal target has connected fibres.

Set
\[
D=B+m\sum_iT_i.
\]
For sufficiently large \(n\), Serre vanishing gives \(H^1(Y_U,nB)=0\) and generation of \(nB\). Add the disjoint \(T_i\) one at a time. At the \(j\)-th addition for a given plane, \(1\le j\le nm\), its restriction is
\[
\mathcal O_{\mathbf P^2}(nm-j).
\]
These have vanishing \(H^1\), so the successive restriction maps are surjective and preserve \(H^1=0\). Summing their section dimensions gives
\[
\boxed{
h^0(Y_U,nD)-h^0(Y_U,nB)
=N\binom{nm+2}{3}
\qquad(n\gg0).
}
\tag{17}
\]
The final restriction is \(\mathcal O_{T_i}\), which supplies a nonvanishing section at every point of each plane. Off the planes the generated \(nB\) subsystem supplies generation. Hence \(|nD|\) is free for large \(n\), and its contraction unloads exactly these planes.

This argument is correct for sufficiently large \(n\). One must not extend it to every \(n\) for \(B_U\) without additional cohomology: the residual base may create low-degree \(H^1\). Formula (3), by contrast, is exact for every \(n\ge1\) because it concerns the full nef point ring and uses Kawamata–Viehweg vanishing.

Residual smooth blowups disjoint from the marked planes commute with the original point blowups. Their centers map isomorphically to smooth closed centers disjoint from the marked points, and the same statement persists at each subsequent stage.

Unloading restores exactly \(Nm^3\):
\[
D^3=d_U+Nm^3,\qquad
V-D^3=q-d_U.
\]
The remaining deficit is the actual residual normalization/base defect. It is \(O(V^{3/4})\), and (6)–(10) control the original first-image defect by it, but no argument here forces it to vanish or produces a crepant CY polarization of that smaller volume.

## Sources and evidence status

- Current attempt marked-companion-volume-exclusion.md, for actual full-\(U\) birationality and the retained tuple.
- Current attempt intrinsic-recovery-threshold.md, for the distinction between complete-ring and complete-volume recovery.
- Reference commit 535f63be490220aa2c32d32dcb444323f30d7892:
  degree-one-normalization-base-obstruction.md, crepant-volume-recovery.md, and iterated-degree-production.md.
- Fujino, Effective base point free theorem for log canonical pairs—Kollár type theorem, Theorem 1.1 and Remark 1.2, for the explicit 1536 multiple:
  https://www.math.kyoto-u.ac.jp/~fujino/effective-final.pdf .
- [Jie Liu, Note on quasi-polarized canonical Calabi–Yau threefolds](https://arxiv.org/pdf/1809.00481), Theorem 1.2 and Lemma 2.1(2), read directly. The full point-blowup ring is not put into the CY theorem's scope.

All claims remain within the adopted-input framework and are research deductions for independent mathematical review.

