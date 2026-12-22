# Exact three-current reconstruction and the complete weight-three vacuum channel

Research date: 2026-10-27 (UTC). The original source remains read-only at commit adaae4f7dae63e75d0921576afbdae399a83a47b. This note completes the nonabelian three-current term retained in [the first odd neutral source](neutral-odd-source.md). It gives a finite rational trace formula using only seed dimensions and actual zero-mode trace forms through the original critical grade, then performs the original top contraction and the physical-vacuum contraction with their exact orbit factors.

The observed three-current scalar has at most twice the current inverse-metric cost. If the actual current metric is unimodular, that scalar lies in \(6cR\), and the complete one-step \(C_3\) vacuum channel is integral whenever the preceding \(C_2\) channel is integral. No unimodularity is assumed in the general formula, and the original magnetic clearing scalar \(c\) is not identified with a seed-metric clearing.

## 1. Actual seed data and alternating trace tensors

Retain the coordinate-stable seed order \(S\), its integral invariant form \(B_V\), and the actual current lattice \(S_1\) from the pinned [permutation-top-lattice.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/permutation-top-lattice.md). Put \(\mathfrak g=V_1\), and use

\[
[x,y]=x_0y,\qquad x_1y=\kappa(x,y)\mathbf1,\qquad
\kappa=-B_V|_{\mathfrak g}.
\tag{1}
\]

Write \(d_s=\dim V_s\), and define the actual trace forms

\[
K_s(x,y)=\operatorname{Tr}_{V_s}(x_0y_0),\qquad
\tau_s(x,y,z)=\operatorname{Tr}_{V_s}(x_0y_0z_0),\qquad
t(x,y,z)=\kappa([x,y],z).
\tag{2}
\]

These are integral on the supplied current lattice. Every current zero mode is skew-adjoint for the nondegenerate invariant form on \(V_s\), so its trace is zero. Cyclic trace and reversal then give

\[
\boxed{\tau_s\text{ is alternating},\qquad
2\tau_s(x,y,z)=K_s([x,y],z).}
\tag{3}
\]

The current form is invariant, hence \(t\) is alternating as well. In particular \(\tau_0=0\). No division by two is used when treating \(\tau_s\) as the original integral triple trace.

For \(k+\ell+r=0\), let

\[
T_N(k,\ell,r;x,y,z)
=\operatorname{Tr}_{V_N}(x_k y_\ell z_r).
\tag{4}
\]

The composed operator preserves grade \(N\). When its intermediate grades are negative, its value is zero. The current commutator and its invariant transpose are

\[
[x_k,y_\ell]=[x,y]_{k+\ell}
+k\kappa(x,y)\delta_{k,-\ell},\qquad
(x_k)^\vee=-x_{-k}.
\tag{5}
\]

The central term in an adjacent interchange of (4) is a scalar times a one-current zero-mode trace, and therefore vanishes. This fact is used only after retaining the complete commutator.

## 2. A finite normal-order trace algorithm

For a fixed ordered triple \((x,y,z)\), define the trilinear-valued pair expression

\[
\mathcal P_s(k)=
\begin{cases}
0,&s<0,\\
2\tau_s,&k=0,\ s\ge0,\\
|k|\,t\displaystyle\sum_{u=u_0}^{\lfloor s/|k|\rfloor}
d_{s-u|k|},&k\ne0,\ s\ge0,
\end{cases}
\qquad
u_0=
\begin{cases}0,&k>0,\\1,&k<0.\end{cases}
\tag{6}
\]

This is exactly \(\operatorname{Tr}_{V_s}([x,y]_kz_{-k})\). For \(k=0\), this is (3). For \(k\ne0\), rectangular trace cyclicity and the actual central current commutator give the displayed terminating sum; the remaining current zero-mode trace is zero.

For positive integers \(a,b\), put

\[
\mathcal N_N(a,b)
=\sum_{u=1}^{\lfloor N/a\rfloor}
\left(\mathcal P_{N-ua}(-b)
-\mathcal P_{N-ua}(-a-b)\right).
\tag{7}
\]

The completely sign-ordered three-mode traces are

\[
\boxed{
\begin{aligned}
T_N(0,0,0)&=\tau_N,\\
T_N(-a,0,a)
&=2\sum_{u=1}^{\lfloor N/a\rfloor}\tau_{N-ua}
-a\,t\sum_{u=1}^{\lfloor N/a\rfloor}(u-1)d_{N-ua},\\
T_N(-a,-b,a+b)&=\mathcal N_N(a,b),\\
T_N(-a-b,a,b)&=\mathcal N_N(b,a).
\end{aligned}}
\tag{8}
\]

Here the labels remain in their displayed order \(x,y,z\). A permutation of labels acts on \(t,\tau_s\) by its sign.

For the second formula, cycle the first negative mode through the rectangular trace to grade \(N-a\), commute the positive mode past it, and then move the zero mode back. This gives

\[
T_N(-a,0,a)
=T_{N-a}(-a,0,a)+2\tau_{N-a}
-a\,t\sum_{u\ge1}d_{N-a-ua}.
\tag{9}
\]

Iteration proves the asserted coefficient \(a(u-1)\). For two negative modes, the same operation gives

\[
T_N(-a,-b,a+b)
=T_{N-a}(-a,-b,a+b)
+\mathcal P_{N-a}(-b)-\mathcal P_{N-a}(-a-b),
\tag{10}
\]

which proves (7). The last formula in (8) follows by the actual three-current transpose and reversal of the labels; its two minus signs cancel.

For an arbitrary balanced mode triple, move negative modes to the left, zero modes to the middle, and positive modes to the right. Each adjacent inversion is replaced by the swapped three-mode word plus its actual pair expression (6). For a swap of the first two positions the pair's first mode is \(k+\ell\); for a swap of the last two it is \(k\). Its tensor sign is the sign of the current label ordering. Every swap reduces the number of sign inversions, and (8) then terminates the calculation.

This is a finite exact algorithm for every (4), using only

\[
t\,d_s,\quad \tau_s,\qquad 0\le s\le N.
\tag{11}
\]

All scalar coefficients are integers. In particular, the algorithm never replaces an integral \(\tau_s\) with a potentially nonintegral expression \(K_s([x,y],z)/2\).

## 3. Finite rational reconstruction of the three-current field

Set \(J_x(z)=zY(x,z)=\sum_kx_kz^{-k}\). The balanced fixed-grade three-field trace is

\[
F_N(x,y,z;X,Y)
=\operatorname{Tr}_{V_N}
J_x(X)J_y(Y)J_z(1)
=\sum_{k,\ell}T_N(k,\ell,-k-\ell;x,y,z)
X^{-k}Y^{-\ell}.
\tag{12}
\]

The trace means the grade-preserving coefficient of the product, with the actual intermediate grades retained.

Put

\[
\Delta(X,Y)=(X-Y)(X-1)(Y-1)
=X^2Y-X^2-XY^2+Y^2+X-Y.
\tag{13}
\]

Then

\[
\boxed{
P_N(X,Y)=X^NY^N\Delta(X,Y)F_N(X,Y)
\in\operatorname{Tri}(\mathfrak g,K)[X,Y],
\quad
\deg_XP_N,\deg_YP_N\le2N+2.}
\tag{14}
\]

This is actual sphere rationality with an explicit polynomial bound. A current-current OPE has a double central pole and a simple bracket pole. In this three-field trace its double-pole coefficient is the trace of the remaining current, which vanishes. Thus every diagonal has at most a simple pole, removed by (13).

For the endpoint bounds, put the \(X\)-field at the left after locality. Its mode \(x_k\) maps grade \(N+k\) to grade \(N\); \(k<-N\) is impossible. Therefore the highest \(X\)-power in the corresponding expansion of the trace is at most \(N\). Multiplying by \(\Delta\) adds at most two. Put the field at the right for the expansion at zero; \(k>N\) then kills \(V_N\), so its lowest \(X\)-power is at least \(-N\). The same argument applies to \(Y\). The locality-multiplied expansions consequently have simultaneous finite Laurent bounds, and multiplication by \(X^NY^N\) proves (14). No analytic evaluation of a divergent series at a root of unity is used.

Let \(d_{ab}\) be the six coefficients in (13). Every polynomial coefficient is explicitly

\[
\boxed{
[X^iY^j]P_N
=\sum_{(a,b)}d_{ab}\,
T_N\!\left(N+a-i,N+b-j,-2N-a-b+i+j\right),
\quad0\le i,j\le2N+2.}
\tag{15}
\]

Equations (6)–(8) evaluate each entry. Thus there are explicit rational functions \(f_{N,s}\) and \(g_{N,s}\), determined by this integer algorithm, such that

\[
\boxed{
F_N(x,y,z;X,Y)
=t(x,y,z)\sum_{s=0}^N d_s f_{N,s}(X,Y)
+\sum_{s=1}^N\tau_s(x,y,z)g_{N,s}(X,Y).}
\tag{16}
\]

Each function has an integer polynomial numerator and denominator dividing \(X^NY^N\Delta(X,Y)\). They are therefore integral at the arithmetic primes when \(X,Y,1\) are distinct \(m\)-th roots, with \(m>3\) prime.

At the seed vacuum, (15) gives the exact normalization

\[
\boxed{
P_0(X,Y)=t\,XY,\qquad
F_0(x,y,z;X,Y)
=t(x,y,z)\,\phi(X,Y),\qquad
\phi(X,Y)=\frac{XY}{(X-Y)(X-1)(Y-1)}.}
\tag{17}
\]

For example, the coefficient \(T_0(1,0,-1)\) is
\(\kappa(x,[y,z])=t(x,y,z)\), fixing the positive sign in (17).

## 4. Actual three-slot orbits and the original Casimir state

Retain \(h=nm\), \(m>\max(2n,3)\) prime, and \(\epsilon=(-1)^h\). Choose one representative \(I=(i,j,k)\), with a fixed order of its three distinct positions, for each translation orbit of **unordered** three-element subsets of \(\mathbb Z/m\mathbb Z\). Define

\[
D_I(x,y,z)=\sum_{u\in\mathbb Z/m\mathbb Z}
x^{(i+u)}y^{(j+u)}z^{(k+u)}.
\tag{18}
\]

Every orbit has length \(m\): a nontrivial stabilizing translation would generate the prime cyclic group, whereas the set has only three elements and \(m>3\). Hence the three-current multidegree space is an integral direct sum of copies of \(S_1^{\otimes3}\), with

\[
B_U(D_I(x,y,z),D_I(x',y',z'))
=mB_V(x,x')B_V(y,y')B_V(z,z').
\tag{19}
\]

There is **no division by \(3!\)** in this orbit decomposition. One ordered coordinate convention for each unordered orbit has been fixed; the arguments range over the entire tensor cube. Changing that convention permutes the labels and the corresponding root positions together.

Set

\[
X_I=\zeta_m^{\,i-k},\qquad
Y_I=\zeta_m^{\,j-k}.
\tag{20}
\]

The actual permutation root action is

\[
\boxed{
\operatorname{Tr}_{V_n}\rho_m(D_I(x,y,z))
=m^{-2}F_n(x,y,z;X_I,Y_I).}
\tag{21}
\]

Indeed each primary current contributes \(m^{-1}\) under the root coordinate, and the orbit contributes \(m\) rotations. The root-position factors are already included in \(J_x(z)=zY(x,z)\). Balanced homogeneity permits the common rescaling making the third position 1. Thus the action factor is \(m^{-2}\), with no extra phase or averaging factor.

Use a current lattice basis \(e_a\) and its actual \(B_V\)-dual basis \(e^a\). The pinned [original neutral transpose](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/permutation-neutral-state-transpose.md), equation (19a), gives

\[
B_U(C_3,D_I(x,y,z))
=\epsilon c\operatorname{Tr}_{V_n}\rho_m(D_I(x,y,z)).
\tag{22}
\]

All three-current states are primary, so the positive-coordinate operation in that transpose is the identity here. Equations (19)–(22) give the complete three-current component

\[
\boxed{
C_3^{111}=
\frac{\epsilon c}{m^3}
\sum_I\sum_{a,b,d}
F_n(e_a,e_b,e_d;X_I,Y_I)
D_I(e^a,e^b,e^d).}
\tag{23}
\]

The state retains three actual output current duals, and exactly one original top scalar \(c\). No independent top coevaluation or seed self-identification has been inserted.

## 5. Exact invariant contractions

The invariant already appearing in the complete weight-two fusion is

\[
\Xi=\operatorname{Tr}_{\mathfrak g}
(\kappa^{-1}\operatorname{Kill}),
\qquad
\operatorname{Kill}(x,y)
=\operatorname{Tr}_{\mathfrak g}(\operatorname{ad}x\,\operatorname{ad}y).
\tag{24}
\]

The new actual scalar is

\[
\boxed{
\Theta_s=
\sum_{a,b,d}\tau_s(e_a,e_b,e_d)t(e^a,e^b,e^d)
=\frac12\operatorname{Tr}_{\mathfrak g}
(\kappa^{-1}K_s\kappa^{-1}\operatorname{Kill}).}
\tag{25}
\]

The matrix expression denotes contraction of the indicated symmetric forms. Both equalities are basis-independent; \(\Theta_s\) is defined first by the actual triple trace, not by choosing a half-integral representative.

For the sign, write \(G\) for the current form \(\kappa\) in a lattice basis, and \(t_{abc}=\kappa([e_a,e_b],e_c)\). The three \(B_V\)-dual factors introduce \((-1)^3\), because \(B_V=-\kappa\). Invariant-form skew-adjointness gives

\[
\operatorname{Kill}_{cd}
=-\sum_{i,j,a,b}t_{cij}t_{dab}
(G^{-1})_{ia}(G^{-1})_{jb}.
\tag{26}
\]

Substitute \(2\tau_s(x,y,z)=K_s([x,y],z)\) into its tensor contraction; the minus sign in (26) cancels the three-dual minus sign, giving the positive matrix formula (25). The same computation for two copies of \(t\) gives

\[
\boxed{
\sum_{a,b,d}t(e_a,e_b,e_d)t(e^a,e^b,e^d)=\Xi.}
\tag{27}
\]

These identities do not require a semisimple decomposition or a proportionality between \(K_s,\kappa\), and the Killing form.

## 6. Complete physical-vacuum value of the three-current component

Apply the same root action (21) at seed grade zero to the output in (23). By (17), (25), and (27), the full scalar is

\[
\boxed{
\begin{aligned}
\ell_0(C_3^{111})
=\frac{\epsilon c}{m^5}
\sum_I\phi(X_I,Y_I)
\bigg[
&\Xi\sum_{s=0}^n d_s f_{n,s}(X_I,Y_I)\\
&+\sum_{s=1}^n\Theta_s g_{n,s}(X_I,Y_I)
\bigg].
\end{aligned}}
\tag{28}
\]

The powers of \(m\) have distinct origins: \(m^{-2}\) from the top root action, \(m^{-1}\) from the orbit Gram, and \(m^{-2}\) from the physical-vacuum action. All are units at two and three.

Changing the ordered representative of an unordered orbit changes the alternating tensor and its position coefficient by the same sign; their product in (28) is unchanged. Translating all positions also leaves (28) unchanged by balanced homogeneity. Thus (28) sums each actual three-slot orbit once, with no missing multiplicity and no hidden factor \(1/6\).

The odd primary is \(Q_3=2C_3-TC_2\). Translation of a weight-two state has at most two occupied slots, so

\[
(Q_3)^{111}=2C_3^{111}.
\tag{29}
\]

If the current algebra is abelian, then \(t=0\), \(\Xi=0\), and every \(\tau_s=0\) by skew-adjointness and commutativity. Formula (28) is consequently zero, as required by the preceding odd-source calculation.

## 7. Actual current-metric costs and their cancellation

Let \(\delta_{\rm cur}\ge0\) be the least exponent for which

\[
H=\pi^{\delta_{\rm cur}}G^{-1}
\tag{30}
\]

is integral in the supplied current lattice basis. This is an actual seed-current metric datum, not the valuation of the original magnetic scalar \(c\).

Mode closure makes \(K_s\) and the Killing matrix integral and symmetric. Moreover, \(K_s(x,x)=\operatorname{Tr}(x_0^2)\) belongs to \(2R\) for every integral current \(x\), since \(\operatorname{Tr}(x_0)=0\) and

\[
\operatorname{Tr}(A^2)
=(\operatorname{Tr}A)^2-2\sum_{i<j}
(A_{ii}A_{jj}-A_{ij}A_{ji}).
\tag{31}
\]

The matrix \(HK_sH\) is therefore integral, symmetric, and has even diagonal. Its trace product with the integral symmetric Killing matrix lies in \(2R\): paired off-diagonal entries contribute a factor two, while diagonal entries already carry that factor. Formula (25) proves

\[
\boxed{\pi^{2\delta_{\rm cur}}\Theta_s\in R.}
\tag{32}
\]

This is the cancellation of the apparent half in the matrix formula; it is valid also at two, without a perfect current metric.

There is a complementary alternating-tensor bound. Both \(\tau_s\) and \(t\) are integral alternating three-forms. For increasing triples \(I,J\), grouping their ordered tensor contractions gives

\[
\boxed{
\pi^{3\delta_{\rm cur}}\Theta_s
=-6\sum_{|I|=|J|=3}
(\tau_s)_I\,t_J\det(H_{I,J})
\in6R.}
\tag{33}
\]

The factor is \(3!\), not its square: one permutation sum is a determinant and the other contributes its six equal signed copies. The corresponding formula with \(\tau_s\) replaced by \(t\) gives

\[
\pi^{3\delta_{\rm cur}}\Xi\in6R.
\tag{34}
\]

The already proved linear-current contraction also gives
\(\pi^{\delta_{\rm cur}}\Xi\in R\), and in residue characteristic two it gives the stronger membership in \(2R\). Thus the coefficient functions in (28), all tame integral, imply the automatic selected-channel bound

\[
\boxed{\pi^{2\delta_{\rm cur}}\ell_0(C_3^{111})\in cR.}
\tag{35}
\]

This improves the naive three-current-dual cost for the observed scalar. It does not declare the whole state (23) integral.

If the **actual current metric is unimodular**, \(\delta_{\rm cur}=0\), then (33)–(34) sharpen this to

\[
\boxed{\Xi,\Theta_s\in6R,\qquad
\ell_0(C_3^{111})\in6cR,\qquad
\ell_0((Q_3)^{111})\in12cR.}
\tag{36}
\]

This is a conditional arithmetic improvement, with the metric condition stated explicitly. It assumes no unimodularity of the complete seed order.

## 8. The full one-step \(C_3\) channel

The preceding odd-source calculation retained all one-slot and two-slot components and proved

\[
Q_3=\frac{\epsilon c}{m^3}
\sum_{r\in\mathscr D}Z(\zeta_m^r)H_r+2C_3^{111},
\tag{37}
\]

where \(H_r\) is the actual derivative-current odd tensor and

\[
Y=\sum_{r\in\mathscr D}
Z(\zeta_m^r)\,\zeta_m^r q'(\zeta_m^r)\in R.
\tag{38}
\]

Its complete derivative-current vacuum contribution is
\(\ell_0(Q_3^{\rm der})=2\epsilon c\,d_1Y/m^5\), with \(d_1=\dim V_1\). Since \(\ell_0(TC_2)=-2\ell_0(C_2)\), the exact full scalar is now

\[
\boxed{
\ell_0(C_3)
=-\ell_0(C_2)
+\frac{\epsilon c\,d_1}{m^5}Y
+\ell_0(C_3^{111}),}
\tag{39}
\]

with the last term explicitly supplied by (28). There is no uncomputed nonabelian three-current numerator in this one-step formula.

It follows that:

- If the actual current metric is unimodular, integrality of \(\ell_0(C_2)\) implies integrality of \(\ell_0(C_3)\), at the same original \(c\).
- More generally, if the separately prescribed original scalar satisfies \(v_\pi(c)\ge2\delta_{\rm cur}\), the same implication follows from (35).

Neither condition is inferred by identifying the original opposite-top dual lattice with the seed \(B_V\)-dual lattice. They are comparisons of separately retained actual data. In particular, the allowed auxiliary-prime choice making the preceding complete \(C_2\) vacuum channel integral also makes this \(C_3\) channel integral under either displayed metric condition.

The statement concerns one-step physical-vacuum observations. The mixed and self two-step families of \(C_2,C_3\) still require the six actual observations in the preceding return theorem. Neither (35) nor (39) is substituted for those different products, and neither controls all higher neutral coefficients or the full original four-field source.

## 9. Reproducible verification

The retained [neutral-return checker](../script/check-neutral-return.py) implements (6)–(8), the six-term coefficient extraction (15), and the finite polynomial support test. Its [record](../output/neutral-return-check.json) reports 405 exact rectangular-cyclicity comparisons, 405 invariant-transpose comparisons, 600 polynomial-support comparisons, and the exact vacuum normalization (17).

An independent implementation of actual affine \(\mathfrak{sl}_2\) modes in PBW bases at levels 2 and 3 through seed grade 2 and at level 4 through grade 3 gives 250 exact comparisons with the symbolic three-current trace algorithm. These verify the nonabelian commutator signs and actual mode traces, rather than only testing a formal coefficient recurrence against itself. They are algebraic mode checks, not VOA-family evidence for the Lin–Pei divisibility.

The polynomial rationality, orbit factors, alternating dual contractions, and current-metric bounds are proved above from the actual identities. No numerical approximation to a root of unity, positivity assumption, new original coevaluation, or division by a presumed integral Casimir state is used.
