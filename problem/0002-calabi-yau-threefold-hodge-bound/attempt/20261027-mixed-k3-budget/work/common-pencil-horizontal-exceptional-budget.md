# A quantitative common-pencil bound with horizontal exceptional roots

Date: 2026-10-28, Asia/Shanghai. Status: a new bound in terms of the total fiber degree of the actual boundary-exceptional configurations. The base actions are arbitrary and the generated involution group need not be finite. The proof retains the actual common polarization. Terminal and whole-path conclusions are relative to the pinned source index, MMP and semistable-path inputs.

## Statement and the remaining integer

Use the actual smooth projective semistable K3-path setup, with rationally connected caps and two conic Mori endpoints selected by one central ample rational divisor. On the transported common smooth K3 surface \(S\), write
\[
h_i:S\longrightarrow B_i,\qquad
A_i=n_i+b_i-b_j\ge0,\qquad i\ne j,
\tag{HE1}
\]
for the actual generically degree-two boundary maps, transported normals, and complementary allocations. The actual nef base terms are
\[
b_i=\Theta^{-1}h_i^*L_i,
\qquad L_i\text{ nef on }B_i,\qquad \Theta>0.
\tag{HE2}
\]
This is [source KPM11–12 and KPM21–22](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-cap-polarized-mmp.md). In particular
\[
b_iC=0\quad\text{for every }h_i\text{-exceptional prime }C.
\tag{HE3}
\]
No replacement of \(L_i\), \(b_i\), or the actual allocations is made.

Let \(E_i\) be the reduced \(h_i\)-exceptional configuration and \(\sigma_i\) its lifted deck involution. Suppose both involutions preserve a primitive nonzero nef class \(F\), \(F^2=0\). Write
\[
m=\#\{i:\sigma_i\text{ acts trivially on the base of }|F|\},
\qquad
h_i^{\rm exc}=FE_i,
\qquad
H=h_1^{\rm exc}+h_2^{\rm exc}.
\tag{HE4}
\]
Here \(H\) is a nonnegative integer. It counts the total fiber degree of the horizontal exceptional roots; vertical roots contribute zero. There is no assumption that the pencil descends through either birational boundary contraction.

For the original cap/link occurrence list, retaining all repetitions and the original coefficients, put
\[
A=A_1+A_2=\sum_\alpha c_\alpha C_\alpha,
\qquad c_\alpha\ge1/r,
\qquad r=\operatorname{lcm}(1,\ldots,20),
\]
\[
M=\sum_\alpha c_\alpha,
\qquad G=\sum_\alpha c_\alpha g(\widetilde C_\alpha).
\]
Define
\[
\begin{aligned}
T_m&=8+12256m,\\
K_{m,H}&=8m+680H,\\
L_{m,H}&=T_m+12240+1095480H.
\end{aligned}
\tag{HE5}
\]

**Theorem.** In this actual common-pencil setting,
\[
\boxed{M\le34L_{m,H},\qquad
G\le(1+rK_{m,H})L_{m,H}.}
\tag{HE6}
\]
Moreover the terminal and smoothing Betti numbers have the explicit bounds below, depending only on \(m,H\) and the fixed source constants. Consequently a uniform bound for \(H\) suffices for a uniform Hodge bound in this common-pencil class.

The theorem does not bound \(H\) itself. Its new content is that no additional unknown test degree \(P_iE_i\), polarization denominator, mutual displacement, or genus of an exceptional curve is needed. When \(H=0\), all displayed budgets recover the preceding [vertical-contraction theorem](common-pencil-vertical-contractions-all-actions.md).

## The individual trace and the full discriminants

The quotient construction and signed trace correction of
[orbit-root-discriminant-budget.md, (O6)–(O18)](orbit-root-discriminant-budget.md)
apply individually, without a finite generated-group assumption:
\[
S\xrightarrow{\pi_i}\overline B_i=S/\langle\sigma_i\rangle
\xrightarrow{g_i}B_i,
\tag{HE7}
\]
where \(\overline B_i\) is a smooth rational surface, \(\pi_i\) is finite of degree two, and \(g_i\) is birational onto the klt Q-factorial base. Let \(R_i\) be the reduced ramification divisor of \(\pi_i\). With the **total** effective discriminant pullback \(U_i=h_i^*\Delta_i\), there is a signed exceptional divisor \(D_i\) satisfying
\[
n_i+\sigma_i^*n_i=4R_i-U_i+D_i,
\qquad \operatorname{Supp}D_i\subset E_i,
\qquad D_i\le1360E_i.
\tag{HE8}
\]
The last inequality follows from the actual source normal inequalities \(n_iC\ge0\), the ramification-root bound \(R_iC\le2\), and the inverse ADE Cartan row bound \(170\). Its support statement uses the kernel of pushforward under \(g_i\), rather than the larger kernel for the degree-two map. These arguments also apply to horizontal exceptional roots.

The two possible base actions still give
\[
FR_i=4\quad\text{or}\quad0
\]
according as the action is trivial or nontrivial. Therefore
\[
\boxed{
FA+\frac12F(U_1+U_2)
=8m+\frac12F(D_1+D_2)
\le8m+680H=K_{m,H}.
}
\tag{HE9}
\]
Both terms on the left are nonnegative. The horizontal correction in (HE9) is retained; the vertical-case identity with right side \(8m\) cannot be used here.

## Nefness of the precursor gives a bounded vertical correction

Let \(V\) be the numerical vertical subspace for \(|F|\), with the invariant functional
\[
\ell(C_j)=1/\sum_jm_j\quad
\text{on a scheme fiber }\sum_jm_jC_j\sim F,
\qquad \ell(F)=1.
\tag{HE10}
\]
As established in [the reducible-pencil budget](reducible-pencil-vertical-budget.md),
\(V_0=\ker\ell\) is negative definite of dimension at most eighteen, all vertical primes have \(1/34\le\ell(C)\le1\), and omitting one multiplicity-one component from each reducible fiber gives an ADE basis for \(V_0\) after replacing \(C_j\) by \(C_j-\ell(C_j)F\). These are numerical whole-fiber facts and do not require a section; see also [Huybrechts, Chapter 11, Proposition 1.6 and Theorem 1.9](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf).

Put \(u_i=Fb_i\ge0\). Choose an individually invariant nef rational precursor \(a_i\) with
\[
a_iF=1,\qquad a_iE_i=0,
\tag{HE11}
\]
as follows.

* If \(u_i>0\), take the actual \(a_i=b_i/u_i\).
* If \(u_i=0\), choose an ample Cartier divisor \(H_{B_i}\) on \(B_i\) and take
  \(a_i=h_i^*H_{B_i}/(Fh_i^*H_{B_i})\).

In the second case the denominator is positive: \(h_i^*H_{B_i}\) is nef and big, and a nonzero nef isotropic class cannot be perpendicular to it. This choice is only a test precursor. The actual \(b_i\) is left unchanged. As before, nefness and Hodge index imply \(b_i\in\mathbb R_{\ge0}F\) when \(u_i=0\).

Apply the signed vertical correction and isotropic shift of
[the all-actions budget](common-pencil-all-actions-budget.md)
to \(a_i\). It gives invariant rational classes \(q_i\) with
\[
q_i^2=0,\qquad q_iF=1,\qquad q_i|_V=\ell,
\]
and decompositions
\[
a_i=q_i+t_iF+v_i,
\qquad v_i\in V_0,
\tag{HE12}
\]
\[
b_i=u_iq_i+\tau_iF+w_i,
\qquad w_i\in V_0.
\tag{HE13}
\]
For \(u_i>0\), (HE13) is \(u_i\) times (HE12); for \(u_i=0\), it is the isotropic nef conclusion just noted.

The nef precursor supplies a uniform estimate not used in the preceding vertical-only argument. For every component of a reducible fiber,
\[
0\le a_iC_j\le1/m_j\le1,
\]
because \(\sum_jm_j a_iC_j=a_iF=1\). Hence on the chosen finite root basis
\[
|v_iC_j|=|a_iC_j-\ell(C_j)|\le1.
\]
Let \(\mathsf C\) be its positive block-diagonal ADE Cartan matrix. Its inverse has nonnegative entries and row sums at most \(170\). There are at most eighteen rows, so
\[
\boxed{\mathcal B_i:=-v_i^2\le18\cdot170=3060.}
\tag{HE14}
\]
The empty root system has \(\mathcal B_i=0\). Finally \(a_i\) is nef, so
\[
0\le a_i^2=2t_i-\mathcal B_i,
\qquad t_i\ge\mathcal B_i/2.
\tag{HE15}
\]

## A horizontal exceptional root has controlled test degree

Set \(P_i=q_i+2F\). The all-actions prime-curve calculation gives
\[
P_i^2=4,\quad P_iF=1,\quad
P_iC\ge1/34\text{ for every prime},\quad
P_iC\ge1\text{ for every horizontal prime}.
\tag{HE16}
\]
In particular \(P_i\) is nef and big.

Let \(C\) be a horizontal \(h_i\)-exceptional root, and abbreviate
\[
a=FC\in\mathbb Z_{\ge1},\qquad x=q_iC,\qquad B=\mathcal B_i.
\]
Write
\[
C=a q_i+xF+z,\qquad z\perp q_i,F.
\]
Since \(C^2=-2\),
\[
-z^2=2+2ax.
\]
Both \(v_i,z\) lie in the negative definite orthogonal complement of the hyperbolic plane. Cauchy–Schwarz and \(a_iC=0\) therefore give
\[
x+t_i a=-v_iC
\le\sqrt{B(2+2ax)}.
\tag{HE17}
\]
If \(x\le0\), the desired upper bound is immediate. If \(x>0\), use \(t_i\ge B/2\) and square the nonnegative sides:
\[
(x+Ba/2)^2\le B(2+2ax),
\qquad (x-Ba/2)^2\le2B.
\]
Thus in every case
\[
x\le\frac B2a+\sqrt{2B}.
\]
Using (HE14), \(\sqrt{6120}<79\), and \(a\ge1\),
\[
\boxed{
P_iC=x+2a
\le1532a+\sqrt{6120}
\le1611a=1611FC.
}
\tag{HE18}
\]
This is where the **actual** vanishing \(b_iC=0\) is essential when \(u_i>0\). The estimate is not asserted for an arbitrary horizontal root or an arbitrary invariant test center.

The vertical part of \(E_i\) has at most eighteen components, since its negative definite span injects into \(F^\perp/\mathbb RF\). Each has \(\ell(C)\le1/2\). Combining this with (HE18),
\[
\boxed{P_iE_i\le9+1611h_i^{\rm exc},
\qquad \sum_iP_iE_i\le18+1611H.}
\tag{HE19}
\]

## The actual paired energy and occurrence budgets

Put \(s=q_1q_2\ge0\). Equation (HE13) and the identical vertical degree profiles imply
\[
(P_1-P_2)(b_1-b_2)=-s(u_1+u_2).
\tag{HE20}
\]
The ramification estimates proved in the all-actions budget concern the finite quotients \(\pi_i\), so they apply unchanged:
\[
P_iR_i\le6130\text{ for a trivial base action},
\qquad P_iR_i\le2\text{ for a nontrivial one}.
\tag{HE21}
\]
For the first estimate, the invariant generic degree-zero Picard lemma makes \(R_i-4q_i\) vertical, bounds its finite-root norm, and uses \(R_i^2=2K_{\overline B_i}^2\le16\). For the second, the reduced ramification lies in at most two pencil fibers. Neither estimate requires \(g_i\) to contract only vertical curves.

Pair (HE8) with \(P_i\), sum the actual allocations, and use (HE19)–(HE21):
\[
\begin{aligned}
\sum_iP_iA_i+\frac12\sum_iP_iU_i+s(u_1+u_2)
&=2\sum_iP_iR_i+\frac12\sum_iP_iD_i\\
&\le T_m+680(18+1611H)\\
&=L_{m,H}.
\end{aligned}
\tag{HE22}
\]
All terms on the left are nonnegative. Negative coefficients of \(D_i\) cause no loss; only its coefficientwise upper bound is used.

For each original occurrence use its actual complementary split
\[
z_\alpha=\lambda_\alpha P_1C_\alpha
+(1-\lambda_\alpha)P_2C_\alpha,
\qquad0\le\lambda_\alpha\le1.
\]
Then \(z_\alpha\ge1/34\) and
\[
\sum_\alpha c_\alpha z_\alpha\le L_{m,H}.
\tag{HE23}
\]
This proves the mass bound in (HE6). If \(C_\alpha\) is horizontal, the original coefficient floor and (HE9) imply
\[
a_\alpha=FC_\alpha\le rK_{m,H}.
\]
For each test class, Hodge index and adjunction give
\[
g(\widetilde C_\alpha)
\le1+a_\alpha P_iC_\alpha-2a_\alpha^2.
\]
Average with the actual \(\lambda_\alpha\), and use \(z_\alpha\ge1\):
\[
g(\widetilde C_\alpha)
\le1+a_\alpha z_\alpha-2a_\alpha^2
\le(1+rK_{m,H})z_\alpha.
\tag{HE24}
\]
For a vertical prime its normalization genus is at most \(z_\alpha\). Summation proves the genus bound in (HE6). No lower bound on a split coefficient \(\lambda_\alpha c_\alpha\) was used.

Equations (HE9), (HE22) also give the full discriminant estimates
\[
\boxed{\sum_iP_iU_i\le2L_{m,H},\qquad
\sum_iFU_i\le2K_{m,H}.}
\tag{HE25}
\]

## Contacts with horizontal exceptional curves

For this section abbreviate \(K=K_{m,H}\), \(L=L_{m,H}\), and put
\[
J=(68+4K)L,
\qquad N_H=36+\min(2,H),
\tag{HE26}
\]
\[
\Xi=J+18K+2HL+9H+1611(2KH+H^2)+N_H.
\tag{HE27}
\]

Let \(\overline\Delta_i\) be the reduced strict transform of \(\Delta_i\) on \(\overline B_i\), and set
\[
Z_i=(\pi_i^{-1}\overline\Delta_i)_{\rm red},
\qquad d_i=FZ_i,\quad s_i=P_iZ_i,\quad
k_i=\#\operatorname{Irr}(Z_i).
\]
There are no common components of \(Z_i\) and \(E_i\). At a prime in \(Z_i\), the total pullback \(U_i\) has positive integral ramification coefficient, so \(Z_i\le U_i\), including when exceptional coefficients of \(U_i\) are fractional. Thus
\[
\sum_i d_i\le2K,\qquad
\sum_i s_i\le2L,\qquad
\sum_i k_i\le68L.
\tag{HE28}
\]

For any reduced curve \(Z\) on a smooth K3, the normalization sequence gives
\[
\delta(Z)+g(Z^\nu)=Z^2/2+\#\operatorname{Irr}(Z).
\]
The hyperbolic-plane decomposition relative to \(q_i,F\) implies
\[
Z_i^2/2\le d_i(s_i-2d_i)\le d_is_i.
\]
Consequently
\[
\sum_i\bigl(\delta(Z_i)+g(Z_i^\nu)\bigr)\le J.
\tag{HE29}
\]
Finite quotient invariants bound both the normalization genus and defect of \(\overline\Delta_i\) by those of \(Z_i\), exactly as in
[the all-actions topology note, (AT18)–(AT19)](common-pencil-all-actions-topology.md).

Write \(e_i=P_iE_i\). For the reduced union \(Z_i\cup E_i\), its fiber degree is now \(d_i+h_i^{\rm exc}\), rather than \(d_i\). The same normalization and Hodge formulas give
\[
\delta(Z_i\cup E_i)
\le(d_i+h_i^{\rm exc})(s_i+e_i)
+k_i+\#\operatorname{Irr}(E_i).
\tag{HE30}
\]
Normalization genera and the negative square term have only been discarded. Also
\[
Z_iE_i=\delta(Z_i\cup E_i)-\delta(Z_i)-\delta(E_i).
\]
The total number of exceptional components is at most \(N_H\): a vertical configuration has at most eighteen roots; any configuration has at most nineteen; and at most \(\min(2,H)\) endpoints have positive integer exceptional fiber degree.

Expand the product in (HE30). Equations (HE19), (HE28), and \(\sum_i h_i^{\rm exc}=H\) give
\[
\begin{aligned}
\sum_i d_i e_i&\le18K+3222KH,\\
\sum_i h_i^{\rm exc}s_i&\le2HL,\\
\sum_i h_i^{\rm exc}e_i&\le9H+1611H^2.
\end{aligned}
\]
Together with \(\sum_i(d_is_i+k_i)\le J\), which follows from (HE28), these estimates prove the contact bound
\[
\boxed{\sum_i\#(Z_i\cap E_i)
\le\sum_iZ_iE_i\le\Xi.}
\tag{HE31}
\]
It includes horizontal exceptional curves and all contacts subsequently collapsed by \(g_i\). No descent of the pencil to \(B_i\) is used.

## Discriminant, terminal and whole-path topology

The reduced-curve Euler formula and the finite-quotient comparisons imply
\[
\sum_i|e(\overline\Delta_i)|\le136L+2J.
\]
Under \(g_i\), a strict-transform curve changes only by replacing its contact points with exceptional image points. Each image point on \(\Delta_i\) has at least one contact. The number of contacts downstairs is bounded by (HE31) upstairs. There are at most nineteen exceptional image points per endpoint. Therefore
\[
\boxed{\begin{aligned}
\sum_i|e(\Delta_i)|&\le136L+2J+\Xi,\\
\sum_i\#\operatorname{Sing}\Delta_i&\le J+38.
\end{aligned}}
\tag{HE32}
\]
As in the preceding topology note, these statements do not assert a bound on the algebraic normalization defect at a singular point of \(B_i\).

The rational klt bases have \(e(B_i)=2+\rho(B_i)\le22\), \(\rho(B_i)\le20\), and at most nineteen singular points. Retain the source boundary/index input
\[
\#\operatorname{Sing}W_i\le19,\qquad rK_{W_i}\text{ Cartier}.
\]
Delete \(\operatorname{Sing}B_i\cup f_i(\operatorname{Sing}W_i)\), at most thirty-eight points on each side. On the remaining smooth open set the conic Euler formula applies. Each omitted reduced fiber has Euler characteristic at most \(2r+1\), by [source CB19 and its following local-cover argument](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-conic-base-bound.md).

The same accounting as in the all-actions topology note, now using (HE32), gives
\[
\sum_i|e(W_i)|
\le136L+3J+\Xi+430+152r.
\tag{HE33}
\]
Since \(\rho(W_i)=\rho(B_i)+1\le21\), the source terminal Betti identities give
\[
\boxed{
\frac{b_3(W_1)+b_3(W_2)}2
\le C_{m,H}:=68L+\frac32J+\frac12\Xi+259+76r.
}
\tag{HE34}
\]

For the whole path put
\[
M_{m,H}=34L,\qquad
G_{m,H}=(1+rK)L,
\qquad
Q_{m,H}=\max_{0\le d\le rM_{m,H}}D'_d+2+19\cdot119.
\tag{HE35}
\]
The source [terminal-MMP and semistable formulas FT23–41](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-path-fano-terminal-bound.md) imply
\[
\boxed{\begin{aligned}
h^{1,1}(X_t)&\le41+(r+1)M_{m,H},\\
h^{2,1}(X_t)&\le C_{m,H}+G_{m,H}+21
+\frac{rM_{m,H}}2Q_{m,H}.
\end{aligned}}
\tag{HE36}
\]
The point-contraction constants \(D'_d\) are precisely the source constants; no numerical evaluation or independent proof is claimed.

## Recovery and exact scope

When \(H=0\),
\[
K=8m,\qquad L=T_m+12240,
\qquad J=(68+32m)L,
\qquad \Xi=J+144m+36.
\]
Equation (HE34) becomes
\[
C_{m,0}=68L+2J+72m+277+76r,
\]
exactly the preceding vertical-contraction bound. The sharper vertical-only topology estimates, and the smaller finite-boundary budgets when \(E_1=E_2=0\), remain available.

For \(H>0\), the theorem is a quantitative extension, not an assertion that this integer is automatically bounded. It shows that the remaining common-pencil problem can be addressed by bounding the total fiber degree of the actual exceptional roots, or by replacing that step with a further geometric argument. The precursor estimate (HE14) and the null-root estimate (HE18) eliminate a separate dependence on the unbounded actual polarization or on \(P_iE_i\).

No finiteness of \(\langle\sigma_1,\sigma_2\rangle\), section of the pencil, or descent of the pencil through horizontal contractions was assumed. All imported source results retain their pending independent mathematical review status. No construction of a suitable K3 degeneration for an arbitrary Calabi–Yau threefold, nor an unconditional global Hodge bound, is supplied here.

## A high-genus fixed component bounds the exceptional fiber degrees

The remaining integer \(H\) is uniformly bounded in a further geometric subclass.

**Corollary.** Suppose that, for one endpoint \(i\), the reduced ramification divisor \(R_i\) of the smooth finite quotient \(\pi_i:S\to\overline B_i\) contains a smooth fixed component \(Q\) of genus at least two. Then the action of \(\sigma_i\) on the pencil base is trivial, and
\[
\boxed{FC\le9\quad\text{for every exceptional root }C\subset E_i,
\qquad FE_i\le171.}
\tag{HE37}
\]

**Proof.** Suppress the endpoint index. By adjunction,
\[
q:=Q^2=2g(Q)-2\ge2.
\]
The irreducible curve \(Q\) is nef: it has nonnegative intersection with every other prime, and positive self-intersection. It is also big. Hodge index therefore gives \(FQ>0\), since a nonzero nef isotropic class cannot be perpendicular to a positive-square class. If the base action were nontrivial, every pointwise fixed curve would be vertical, contradicting \(FQ>0\). The base action is consequently trivial, so the ramification degree calculation gives
\[
f:=FQ\le FR=4.
\tag{HE38}
\]

We check the intersection with an exceptional root individually. The exceptional configuration is \(\sigma\)-stable and negative definite; its components are smooth rational \((-2)\)-curves.

* If \(C\) is fixed pointwise, it is a component of \(R\). The fixed curves of a nonsymplectic involution are smooth and pairwise disjoint. Since \(C\) is rational and \(Q\) has genus at least two, they are distinct and \(QC=0\). In this case \(RC=-2\); an inequality \(QC\le RC\) is not used.
* If \(C\) is preserved but not fixed pointwise, its involution as a smooth rational curve has exactly two fixed points. At each such point the tangent character on \(C\) is \(-1\), whereas the ambient fixed curve has tangent character \(1\). The intersections with the fixed locus are transverse, and \(RC=2\). Since \(C\) is not a component of \(R\), this gives \(0\le QC\le2\).
* If \(C\) is exchanged with \(\sigma(C)\), it is not a component of \(R\). Every fixed point of \(C\) lies in \(C\cap\sigma(C)\). Negative definiteness of the two-root intersection matrix implies \(C\sigma(C)\le1\); if they meet, their intersection is transverse. The local intersection with the fixed curve is bounded by the intersection with \(\sigma(C)\). Equivalently, in local linearized coordinates with fixed curve \(y=0\), the ideal \((C,\sigma(C))\) is contained in \((C,y)\), so its quotient length is at least the fixed-curve intersection length. Thus \(0\le QC\le RC\le1\).

These cases prove
\[
0\le c:=QC\le2.
\tag{HE39}
\]
They are the same individual local ramification cases as in [the signed-trace proof](orbit-root-discriminant-budget.md#ramification-degree-on-a-root), and do not require a finite group generated by the two involutions.

Decompose \(F,C\) orthogonally to the positive-square class \(Q\):
\[
F=\frac f qQ+F^\perp,\qquad
C=\frac c qQ+C^\perp.
\]
The orthogonal complement of \(Q\) is negative definite. Since \(F^2=0\) and \(C^2=-2\),
\[
-(F^\perp)^2=\frac{f^2}{q},\qquad
-(C^\perp)^2=2+\frac{c^2}{q}.
\]
Negative-definite Cauchy–Schwarz, (HE38), and (HE39) give
\[
\begin{aligned}
FC
&\le\frac{fc}{q}
+\sqrt{\frac{f^2}{q}\left(2+\frac{c^2}{q}\right)}\\
&\le4+\sqrt{32}<10.
\end{aligned}
\tag{HE40}
\]
The classes \(F,C\) are integral, so \(FC\) is a nonnegative integer and hence at most nine. Each \(E_i\) has at most nineteen components, proving \(FE_i\le9\cdot19=171\). \(\square\)

If **both** ramification divisors have a smooth fixed component of genus at least two, the corollary yields
\[
\boxed{m=2,\qquad H\le342.}
\tag{HE41}
\]
Thus the theorem gives absolute coefficient, genus, terminal and whole-path Hodge bounds in this subclass, even when the actual boundary maps contract horizontal curves.

If one endpoint has such a fixed component and **every exceptional curve of the other endpoint is vertical**, then
\[
\boxed{m\in\{1,2\},\qquad H\le171.}
\tag{HE42}
\]
This is another absolute subclass. For a single uniform choice of constants one can use \(m=2\) in both cases, since all the displayed bound functions are nondecreasing in \(m,H\).

Here are the resulting coefficient parameters, with \(\bar H\) the chosen upper bound for \(H\):

| Geometric hypothesis | \(\bar H\) | \(K_{2,\bar H}\) | \(L_{2,\bar H}\) | \(M\le34L_{2,\bar H}\) |
| --- | ---: | ---: | ---: | ---: |
| A high-genus fixed component on both sides | \(342\) | \(232576\) | \(374690920\) | \(12739491280\) |
| A high-genus fixed component on one side, all exceptions vertical on the other | \(171\) | \(116296\) | \(187363840\) | \(6370370560\) |

More explicitly, put
\[
\bar M=34L_{2,\bar H},\qquad
\bar G=(1+rK_{2,\bar H})L_{2,\bar H},\qquad
\bar C=C_{2,\bar H},\qquad
\bar Q=\max_{0\le d\le r\bar M}D'_d+2+19\cdot119.
\tag{HE43}
\]
Then the absolute whole-path bounds in the respective subclass are
\[
\boxed{\begin{aligned}
h^{1,1}(X_t)&\le41+(r+1)\bar M,\\
h^{2,1}(X_t)&\le\bar C+\bar G+21+\frac{r\bar M}{2}\bar Q.
\end{aligned}}
\tag{HE44}
\]
These use exactly the inherited source topology inputs stated earlier.

The high-genus hypothesis means a component fixed **pointwise**, belonging to \(R_i\). Setwise invariance alone does not supply (HE39). A fixed genus-one component has square zero and does not permit the positive-square decomposition used here. If only one side has a high-genus fixed component while the other has uncontrolled horizontal exceptional curves, the corollary bounds only the first side's contribution to \(H\). It does not bound \(H\) for arbitrary common-pencil pairs, and it does not produce a degeneration for every Calabi–Yau threefold.


