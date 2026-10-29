# Exact residual adjoint recovery and the original normalization defect

**Fifth-batch refinement (2026-10-29 UTC).** The lc-only conclusions below remain valid in their stated scope. Under the separately audited, internal pending-review all-Chern Du Val input, [du-val-source-recovery.md](du-val-source-recovery.md) strengthens \(F_H\le2K_Z\) to \(F_H\le K_Z\), \(\sigma_H\ge1/2\) to \(\sigma_H\ge1\), and two canonical corrections to one. The [curvilinear equality note](curvilinear-adjoint-equality.md) classifies \(\delta_2=0\); the [graded cohomology note](graded-normalization-cohomology.md) computes the distinct normalization gap. The old quartic \(\tau\) and complete source-volume obstruction remain unchanged.

Date: 2026-10-29 UTC. Continuation of the actual reserve-twenty-one construction. This note uses the [marked-tuple base-preservation theorem](marked-tuple-base-preservation.md), the proved birationality of the full \(U\)-map, and the same adopted minimum-selector and local-positivity inputs as the [assumption audit](assumption-audit.md). It gives exact section-ring, threshold, and Riemann–Roch identities. It does not give a uniform bound for the selected CY volume.

## 1. Main conclusions

Let \(X\) be the actual smooth strict CY minimum-selector model, let \(H\) be its integral nef-big selector, and put
\[
V=H^3=\mu_{\rm mov}(X),\quad
m=\lfloor V^{1/4}\rfloor\ge51,\quad
N=\left\lfloor\frac{V-36}{m(m+1)(m+2)}\right\rfloor-21.
\]
Choose the actual marked tuple sufficiently very generally, as in the base-preservation theorem. Write
\[
\pi:T=\operatorname{Bl}_{\mathcal P}X\to X,\quad
E=\sum_iE_i,\quad Q_\ell=\pi^*H-\ell E,
\quad U=H^0(T,Q_m).
\]
Resolve the original complete \(|H|\)-base once:
\[
a_0:Z\to X,\qquad a_0^*H=M_H+F_H,
\]
where \(M_H\) is generated and big. The base-preservation theorem identifies the resolved full \(U\)-system on \(W=\operatorname{Bl}_{\mathcal P}Z\) as
\[
M_U=r^*M_H-mE.
\tag{1.1}
\]
All marks are in the common isomorphism open, away from the original exceptional support.

Define the original normalization defect and canonical intersection degree by
\[
\Delta_H=V-M_H^3,\qquad t_H=K_ZM_H^2.
\]
Then the actual residual defect and residual ordinary-discrepancy threshold satisfy
\[
\boxed{
\Delta_{\rm res}=\Delta_H<26m^3,
\qquad \sigma_{\rm res}=\sigma_H\ge\frac12,
\qquad \sigma_U=\frac2m.
}
\tag{1.2}
\]
The residual ideal has log canonical threshold at least one. Its first adjoint obstruction vanishes:
\[
\boxed{\delta_{\rm adj}=0,
\qquad
A=H^0(X,H\otimes I_{\mathcal P}^{m-2}).}
\tag{1.3}
\]
For every integer \(n\ge1\), the residual and original higher adjoint defects are equal and have the exact polynomial
\[
\boxed{
\delta_n^{\rm res}=\delta_n^H
=\frac{n^3-n}{6}\Delta_H-
\frac{n^2-n}{4}t_H.
}
\tag{1.4}
\]
In particular
\[
\boxed{t_H\in2\mathbb Z_{\ge0},\qquad
t_H\le2\Delta_H<52m^3\le52V^{3/4}.}
\tag{1.5}
\]
These are statements about the actual complete systems. The normalized first image still need not be a crepant CY model, and its smaller hyperplane cube is not an eligible replacement for the integral source selector.

## 2. What base preservation says about ideals and valuations

The [base-preservation proof](marked-tuple-base-preservation.md) first shows that any new base point of the transformed complete \(U\)-system would depend on a single mark through a correspondence dominant and generically finite in both directions. The new point would therefore be individually very general. On the two-point blowup, the actual one-point Seshadri lower bound makes
\[
\pi^*H-(m+2)E_q-3E_x
\]
nef and big. Vanishing separates the complete one-point order-\(m\) system at \(x\), excluding that correspondence. Thus no new residual point, curve, or infinitely near base condition survives away from the prescribed marks.

On the fixed original-base resolution, the residual ideal of \(U\) and the original \(H\)-base ideal have the same invertible pullback \(\mathcal O_Z(-F_H)\). Consequently they have the same **integral closure, every divisorial order, and every multiplier ideal** after the common identifications away from the marks. Equality of their raw evaluation ideals is not asserted.

In particular, since ordinary point blowups subtract the cube of their imposed order,
\[
M_U^3=M_H^3-Nm^3,
\]
and hence
\[
Q_m^3-M_U^3=V-M_H^3=\Delta_H.
\tag{2.1}
\]
The known estimate \(Q_m^3<26m^3\) and \(M_U^3>0\) give the strict upper bound in (1.2).

The same statement holds in every graded degree. Let \(R_{H,n}=H^0(X,nH)\), let \(B_{H,n}=H^0(Z,nM_H)\) be the normalized first-image piece, and let \(S_{m,n}=H^0(T,nQ_m)\). Then
\[
B_{U,n}=B_{H,n}\cap S_{m,n}
\quad\text{inside }R_{H,n}.
\]
The previous jet-multiplication argument gives \(R_{H,n}=B_{H,n}+S_{m,n}\). Therefore
\[
\boxed{S_{m,n}/B_{U,n}\simeq R_{H,n}/B_{H,n}
\qquad(n\ge1).}
\tag{2.2}
\]
The [quadratic normalization test](quadratic-normalization-test.md) detects freeness from the degree-two normalized quotient. The adjoint defects in (1.4) are different spaces; their vanishing must not be substituted for that quadratic test.

## 3. Original complete-system log canonicity and the exact residual threshold

The full section ring of the nef-big \(H\) has a Cartier ample model
\[
f:X\to Z_H,\qquad H=f^*A_H,
\]
where \(Z_H\) is Gorenstein canonical, \(K_{Z_H}\sim0\), and \(f\) is crepant. This is the Cartier descent in [Liu, Lemma 2.1(2) and the proof of Theorem 1.2](https://arxiv.org/pdf/1809.00481).

[Kawamata, Proposition 4.2](https://arxiv.org/pdf/math/0003169), PDF pp. 9–10, says that a general ample Cartier member \(D\in|A_H|\) gives a log canonical pair \((Z_H,D)\). Its pullback is the corresponding general member \(S\in|H|\), and
\[
K_X+S=f^*(K_{Z_H}+D).
\]
Thus \((X,S)\) is log canonical. If \(\mathfrak b_H\) is the original complete base ideal, every divisorial valuation satisfies
\[
v(\mathfrak b_H)\le v(S)\le A_X(v).
\tag{3.1}
\]
This is a statement about an lc pair; no canonical-singularity assertion for the general surface is needed.

Use the source volume form to choose \(K_Z\ge0\). In the actual section-atomic selector scope, \(|H|\) has no fixed source divisor. Thus every component of \(F_H\) is exceptional over the smooth source and has an ordinary discrepancy \(a\ge1\). If its base coefficient is \(b>0\), equation (3.1) gives
\[
b\le a+1\le2a.
\]
Consequently
\[
F_H\le2K_Z,
\qquad
\sigma_H:=\min_{b>0}\frac ab\ge\frac12.
\tag{3.2}
\]
Set \(\sigma_H=+\infty\) if \(F_H=0\). The minimum is invariant under further smooth resolution, as proved in the [intrinsic recovery note](intrinsic-recovery-threshold.md). The absence of fixed source divisors is essential here: ordinary discrepancy is zero along a source prime, even though (3.1) still uses its positive log discrepancy.

Base preservation identifies all residual divisorial orders with those of \(F_H\). It follows that
\[
\sigma_{\rm res}=\sigma_H,\qquad
\operatorname{lct}(\mathfrak b_{\rm res})
=\operatorname{lct}(\mathfrak b_H)\ge1.
\tag{3.3}
\]
Each prescribed marked plane has base coefficient \(m\) and ordinary discrepancy two. Hence the exact intrinsic threshold for the full \(U\)-system is
\[
\sigma_U=\min\{2/m,\sigma_H\}=2/m,
\]
because \(m\ge51\). The marked valuations attain this endpoint. Neither \(\sigma_H\) nor \(\sigma_U\) is the MMP number of an older proper quartic field.

## 4. Complete rings and the adjoint volume profile

The residual resolution \(p:W\to T\) is an isomorphism near the marked planes. With the same volume form,
\[
K_W=2E+r^*K_Z,
\qquad
M_U=p^*Q_m-r^*F_H.
\]
For every rational \(0<t\le\sigma_H\),
\[
K_W+tM_U
=p^*(K_T+tQ_m)+r^*(K_Z-tF_H),
\qquad K_Z-tF_H\ge0.
\tag{4.1}
\]
The remainder is effective and exceptional over \(T\). Projection formula therefore gives, in every sufficiently divisible degree \(n\), the exact complete-section identity
\[
\boxed{
H^0(W,n(K_W+tM_U))
=H^0\left(X,ntH\otimes
I_{\mathcal P}^{\,n\max\{tm-2,0\}}\right).
}
\tag{4.2}
\]
Divisibility makes the line-bundle multiple and the fat-point exponent integral. This identifies the corresponding complete Veronese rings; it does not merely compare the cubes of carried moving divisors.

For \(t\le2/m\), all marked remainders are effective exceptional as well, so the right side is the full ring of \(tH\). For \(2/m<t\le\sigma_H\), the complete divisor on \(T\) is
\[
K_T+tQ_m=tQ_{m-2/t},
\]
which is nef and big. Consequently, by taking its cube and using continuity for real parameters,
\[
\boxed{
\operatorname{vol}_W(K_W+tM_U)
=t^3V-N\max\{tm-2,0\}^3
\quad(0<t\le\sigma_H).
}
\tag{4.3}
\]
In particular this formula is uniform throughout \(0<t\le1/2\). If \(F_H=0\), the convention \(\sigma_H=+\infty\) makes it valid for all \(t>0\).

The fixed integral adjunction with two canonical copies removes the entire residual discrepancy:
\[
M_U+2K_W=p^*Q_{m-4}+r^*(2K_Z-F_H).
\]
Since the last term is effective exceptional, there is an all-degree ring equality
\[
\boxed{R(W,M_U+2K_W)=R(T,Q_{m-4})=S_{m-4}.}
\tag{4.4}
\]
After unloading the marked points, the corresponding identity is
\[
\boxed{R(Z,M_H+2K_Z)=R(X,H).}
\tag{4.5}
\]
Thus two canonical corrections suffice for the residual part. The prescribed order \(m-4\) remains in (4.4), while (4.5) recovers the same original integral divisor \(H\). Its complete source volume is \(V\); no smaller integral source class has been produced.

## 5. The first adjoint obstruction is exactly zero

Let \(\mathfrak b\) denote the residual base ideal on \(T\), and let \(J=\mathcal J_T(\mathfrak b)\). The original coefficient-one multiplier ideal satisfies
\[
\mathfrak b_H\subseteq\mathcal J_X(\mathfrak b_H)
\subseteq\mathcal O_X.
\]
Every section of the **complete** \(H\) belongs locally to \(\mathfrak b_H\). Therefore
\[
H^0\bigl(X,H\otimes\mathcal J_X(\mathfrak b_H)\bigr)
=H^0(X,H).
\tag{5.1}
\]
This does not assert that the multiplier ideal is trivial.

By base preservation, the residual multiplier condition for \(U\) is precisely this old condition, supported away from the marks. It is therefore satisfied by every section with the additional marked orders \(m-2\). Hence
\[
A=H^0(T,(K_T+Q_m)\otimes J)
=H^0(T,K_T+Q_m),
\tag{5.2}
\]
which proves \(\delta_{\rm adj}=0\).

The earlier exact sequence now becomes
\[
0\to U\to A\to
\bigoplus_iH^0\bigl(\mathcal O_{2E_i}(K_T+Q_m)\bigr)
\to0.
\tag{5.3}
\]
At each mark the two layers are \(\mathcal O_{\mathbb P^2}(m-2)\) and \(\mathcal O_{\mathbb P^2}(m-1)\), with total section dimension \(m^2\). Thus \(\dim A-\dim U=Nm^2\), and every mark has actual adjoint order exactly \(m-2\).

## 6. Higher adjoint defects and exact Riemann–Roch

For integers \(n\ge1\), define
\[
\begin{aligned}
\delta_n^{\rm res}
&=h^0(T,K_T+nQ_m)-h^0(W,K_W+nM_U),\\
\delta_n^H
&=h^0(X,nH)-h^0(Z,K_Z+nM_H).
\end{aligned}
\tag{6.1}
\]
These numbers are nonnegative. For example, with
\[
J_n=\mathcal J_T(\mathfrak b^n),\qquad Z_n=V(J_n),
\]
local vanishing and Kawamata–Viehweg give
\[
\delta_n^{\rm res}=h^0(Z_n,K_T+nQ_m).
\tag{6.2}
\]
Here \(\mathfrak b^n\) is the power of the degree-one residual base ideal. It is not the base ideal of the full \(|nQ_m|\).

The same calculation that gave (5.1) proves \(\delta_1^H=0\), and (5.2) gives \(\delta_1^{\rm res}=0\). Higher \(n\) do not automatically vanish. In particular, for \(n>1\), (6.2) need not equal \(h^1(T,nQ_m\otimes J_n)\) alone: the correct identity also includes the rank of \(H^0(T,nQ_m)\to H^0(Z_n,nQ_m)\). A fixed first-degree multiplier condition is not silently imposed on all higher complete sections.

On a smooth projective threefold the exact polynomial is
\[
\chi(K+nL)=\frac{n^3}{6}L^3+
\frac{n^2}{4}KL^2+
\frac n{12}(K^2+c_2)L-\chi(\mathcal O).
\tag{6.3}
\]
All smooth models here are birational to the strict CY, so \(\chi(\mathcal O)=0\). Kawamata–Viehweg computes the dimensions in (6.1) by (6.3), since \(Q_m,M_U,H,M_H\) are nef and big.

For the residual difference, the cubic coefficient is \(\Delta_H/6\). The quadratic coefficient is \(-t_H/4\), because
\[
K_TQ_m^2=2Nm^2,
\qquad
K_WM_U^2=2Nm^2+K_ZM_H^2=2Nm^2+t_H.
\tag{6.4}
\]
Its constant term is zero. Its value at \(n=1\) is also zero, which determines the remaining linear coefficient. The same argument for the original difference uses \(K_X=0\). This proves, in all positive degrees,
\[
\delta_n^{\rm res}=\delta_n^H
=\frac{n^3-n}{6}\Delta_H-
\frac{n^2-n}{4}t_H.
\]
The birational changes in the \(K^2+c_2\) terms have not been discarded: their combined linear coefficient is determined exactly by the first-degree identity.

At degree two,
\[
0\le\delta_2^H=\Delta_H-t_H/2.
\]
This proves \(t_H\le2\Delta_H\). It also proves that \(t_H\) is even, since both \(\Delta_H\) and \(\delta_2^H\) are integers. Geometrically, the same parity follows by adjunction on a general complete-intersection curve of two members of the generated \(|M_H|\).

If \(Y_H\) is the normalized first image with ample Cartier hyperplane \(B_H\), then
\[
t_H=B_H^2K_{Y_H}^{\Omega},
\]
where the canonical Weil divisor is defined using the original CY volume form. Projection formula on \(Z\) proves this even when \(Y_H\) is not Q-Gorenstein. Thus (1.5) bounds the actual hyperplane degree of the extracted canonical divisors. It does not remove them or make their model crepant.

## 7. Scope of the recovery result

The new geometric input identifies every remaining residual condition with the original \(|H|\)-base. It gives exact equality of the normalized-ring quotients, vanishing of the first adjoint obstruction, and a uniform residual ordinary-discrepancy threshold. It also separates the known marked-point cost from the old original-system defect on a complete interval of adjoint parameters.

The original defect \(\Delta_H\) is still allowed to be positive. Its bound is sublinear in \(V\), while the first-image cube is \(V-\Delta_H\); this is a near-full image volume, not a new small CY polarization. The complete integral source ring recovered by (4.5) is still \(R(X,H)\). These conclusions do not establish a uniform bound for \(V\), global Hodge or birational boundedness, or deformation finiteness of all smooth CY models.

## Appendix. Independent threshold proof from the six-step margin

Before using base preservation, one can obtain \(\sigma_{\rm res}\ge1/2\) directly from completeness and the actual multipoint margin. This supplies an independent check of the residual threshold, though (3.3) is stronger after base preservation.

The adopted multipoint inequality is
\[
\epsilon(H;N)\ge
\min\{V^{1/3}/3,\;V^{1/3}(N-1)^{2/3}/N\}.
\]
Use \(27\le N\le m-20\), monotonicity of \(N^3/(N-1)^2\) for \(N\ge3\), and
\[
m^4>27(m+6)^3,
\qquad m^4(m-21)^2>(m+6)^3(m-20)^3
\quad(m\ge51).
\]
For a direct sign certificate, the second difference is
\[
213m^4-7336m^3+27360m^2+604800m+1728000.
\]
At \(m=51+u\), its ascending coefficients are
\(571596237,59171364,2229030,36116,213\), all positive. The first difference has ascending coefficients
\(1764990,267435,10989,177,1\), also positive. Thus \(\epsilon(H;N)>m+6\).

On the full point-ring model \(Z_P=\operatorname{Bl}_{\mathcal P}Z_H\), put
\[
B=\beta^*A_H-mE',\qquad B_+=\beta^*A_H-(m+6)E'.
\]
Both are ample Cartier; for \(B_+\), interpolate between a small ample point subtraction and a nef subtraction strictly above \(m+6\). This is the full section-ring model, not the normalized first \(U\)-image. It is Gorenstein canonical, \(K_{Z_P}=2E'\), and the base of the complete \(|B|\) is disjoint from \(E'\).

On a fixed log resolution, a general \(D\in|B|\) is a smooth moving member plus the fixed base divisor, transverse to the exceptional simple-normal-crossing support. Hence
\[
\operatorname{lct}(D)=\min\{1,\operatorname{lct}(\mathfrak b_{|B|})\},
\]
and, for a threshold \(c<1\), every lc center lies in the base. Suppose \(c\le2/3\). Then
\[
B-K_{Z_P}-cB=(2/3-c)B+(1/3)B_+
\]
is ample, including at equality. Openness preserves this positivity under the arbitrarily small tie-breaking perturbation in the proof of Kawamata's Proposition 4.2. A minimal lc center \(C\) is a point or curve disjoint from \(E'\). Subadjunction and vanishing give
\[
K_C+\Delta_C\sim_{\mathbb Q}(c+\varepsilon)B|_C,
\quad H^0(Z_P,B)\twoheadrightarrow H^0(C,B|_C),
\]
with \((C,\Delta_C)\) klt and \(c+\varepsilon<1\). Curve Riemann–Roch, or the point case directly, makes the target nonzero, contradicting \(C\subset\operatorname{Bs}|B|\).

Thus the residual ideal has threshold \(>2/3\). Crepant pullback to \(T\), followed by integrality, gives \(b<3(a+1)/2\le2a\) for \(a\ge3\), while \(a=1,2\) give \(b\le2,4\). Therefore \(\sigma_{\rm res}\ge1/2\). The argument uses the proof of Kawamata's result with the displayed ample difference; it does not incorrectly assume \(K_{Z_P}=0\).

## Primary-source and proof locators

- [Kawamata, *On effective non-vanishing and base-point-freeness*](https://arxiv.org/pdf/math/0003169), Proposition 4.2 and proof, PDF pp. 9–10; Theorem 3.1, pp. 7–8. General ample Cartier member on a Gorenstein canonical CY gives an lc pair; its perturbation/vanishing argument is used explicitly in the appendix.
- [Kawamata, *Subadjunction of log canonical divisors II*](https://arxiv.org/pdf/alg-geom/9712014), Theorem 1, PDF p. 1, and perturbation in its proof on p. 4. The center is normal and receives a klt boundary after an arbitrarily small ample perturbation.
- [Jie Liu, *Note on quasi-polarized canonical Calabi–Yau threefolds*](https://arxiv.org/pdf/1809.00481), Lemma 2.1(2) and proof of Theorem 1.2, PDF pp. 2–3. Cartier ample crepant full-ring descent.
- [Lazarsfeld, *A short course on multiplier ideals*](https://www.math.stonybrook.edu/~roblaz/Reprints/Lazarsfeld.PCMI.Short.Course.MI.pdf), local vanishing Theorem 2.3, PDF p. 11, for the higher adjoint defect interpretation.
- Current attempt: [marked-tuple base preservation](marked-tuple-base-preservation.md), [quadratic normalization test](quadratic-normalization-test.md), [degree-one section rings](degree-one-section-rings.md), [point unloading](degree-one-point-unloading.md), and [intrinsic recovery threshold](intrinsic-recovery-threshold.md).

All deductions remain inside the adopted-input research framework and are recorded for independent mathematical review.
