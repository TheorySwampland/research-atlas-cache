# Original current-forest contractions: finite trace reduction and improved metric cost

Research date: 2026-10-28 (Asia/Shanghai), continuation batch 8. The source remains read-only at `adaae4f7dae63e75d0921576afbdae399a83a47b`. This note continues the [complete first return](complete-first-return.md). It proves a universal reduction of its actual four-, five- and six-current **Lie contractions**, retaining both mixed source orders and the complete nonabelian three-current tensor.

The reduction uses invariance, antisymmetry and Jacobi, not a low-rank fit or a classification of current algebras. After the original factors two in the three-current sources are included, every conversion coefficient is an integer. The resulting sufficient estimate replaces the two separately raised alternating tensors by one alternating contraction with at most two Killing insertions. This improves the preceding coarse bound in a specified range of original metric costs. It does not identify those costs with the magnetic clearing `c` and does not prove the Lin–Pei target.

## 1. Actual source data and the new invariant list

Keep the preceding notation

\[
\kappa(x,y)=x_1y,\qquad B_{\mathfrak g}=-\kappa,\qquad
 t(x,y,z)=\kappa([x,y],z),\qquad
 J=\kappa^{-1}\operatorname{Kill},\qquad d=\dim\mathfrak g.
\tag{1}
\]

All forms, brackets, current lattices and duals are the original ones. The complete source is

\[
Q=\frac{(-1)^hc}{m^3}\{H(Z)+2T_3(F)\},
\qquad S=\ell_0(Q_1Q)-\ell_0(Q_3Q),
\qquad 4U=S-A-8P.
\tag{2}
\]

Here `F_I=F_n(-;zeta^(i-k),zeta^(j-k))` is the full alternating trace tensor for each actual three-slot subset, and `Z_I=Z_(j-i)` for each two-slot subset. Neither source is replaced by its commuting part. The functional remains the physical permutation-twisted seed vacuum, not an ordinary reflected grade trace.

Each actual form in the span of `t,tau_s` has, over the original fraction field, a representation

\[
F(x,y,z)=\kappa(A_F[x,y],z),
\qquad A_F\text{ is self-adjoint and in the centroid of }\mathfrak g.
\tag{3}
\]

Indeed `A_t=1`, and `A_(tau_s)=J_s/2` with `J_s=kappa^(-1)K_s`, by the already established identity `2tau_s(x,y,z)=K_s([x,y],z)`. This use of an endomorphism is only an algebraic representation: the original integral label remains `tau_s`, and no integral division by two is inferred.

Define, for `a=0,1,2`,

\[
\boxed{\mathcal I_a(F,G)=\langle F,J^aG\rangle_{B_{\mathfrak g}},
\qquad (J^aG)(x,y,z)=G(J^ax,y,z).}
\tag{4}
\]

The centroid can be moved between all three arguments; thus `J^aG` is still alternating. Invariance and the original Killing contraction give

\[
\boxed{\mathcal I_a(F,G)=\operatorname{Tr}_{\mathfrak g}
(A_FA_GJ^{a+1}).}
\tag{5}
\]

There is no semisimple or positivity assumption here. Two centroid operators commute on `[g,g]`, since both `A B[x,y]` and `B A[x,y]` equal `[Ax,By]`. All tensors in (3) see this derived subspace. Moreover `J` kills the center and its image lies in `[g,g]`, because `[g,g]=Z(g)^perp` for a nondegenerate invariant metric. Hence the product in (5) is independent of the order needed in a connected contraction.

The complete invariant list required below is

\[
d,\quad \Xi=\operatorname{Tr}J,\quad
\mathcal I_0(t,F),\ \mathcal I_1(t,F),\quad
\mathcal I_0(F,G),\ \mathcal I_1(F,G),\ \mathcal I_2(F,G).
\tag{6}
\]

In particular the six-current calculation requires no additional independent higher Lie-invariant tensor. Substituting the already known decomposition `F_I=f_I t+sum_s g_(I,s)tau_s` into (5) uses only

\[
\begin{aligned}
\mathcal I_a(F_I,F_J)={}&f_If_J\operatorname{Tr}J^{a+1}\\
&+\frac12\sum_s(f_Ig_{J,s}+f_Jg_{I,s})
\operatorname{Tr}(J_sJ^{a+1})\\
&+\frac14\sum_{s,u}g_{I,s}g_{J,u}
\operatorname{Tr}(J_sJ_uJ^{a+1}).
\end{aligned}
\tag{7}
\]

Equation (7) is a fraction-field evaluation formula. Arithmetic estimates use the integral alternating forms in (4), rather than cancelling these displayed halves or quarters in a source lattice.

## 2. From a Ward forest to a closed Lie contraction

Use the fixed forest sets and explicit decorated binomial kernels `Kcal_m(F;I,J)` from the preceding note. A Ward forest has `N=r+s` ordered current leaves, where `r,s` are two or three. Let `b` be its number of forest components. Each component has one terminal double-pole edge and otherwise simple bracket edges. It therefore has `N-2b` bracket vertices in total.

Attach the original source contractions at the leaves. A two-current source attaches a single inverse-metric edge. A three-current source attaches the alternating tensor (3), represented as one trivalent bracket vertex with the centroid `A_F` on an incident edge. This adds `r+s-4` trivalent vertices. The resulting **closed contraction diagram** has

\[
\boxed{2k=2(N-b-2),\qquad k=N-b-2.}
\tag{8}
\]

The Ward forest itself need not be connected. If it has any edge from the first source block to the second, the closed diagram after attaching the two sources is connected: each source attachment already joins all its own leaves. Thus every centroid insertion can be moved along that connected diagram to one common edge, using (3) and invariance.

Forests without a crossing edge contribute zero to the positive-height return. Each of their two balanced shells has degree zero independently. The Euler-difference decorations preserve this degree, so their kernel is constant in the shell ratio and its `t^m` coefficient is zero for `m>=1`. This deletes only a proved zero kernel, not an observation of unknown valuation.

There are exactly 8, 42, 42 and 261 forests with a crossing edge in the ordered source types `(2,2),(2,3),(3,2),(3,3)`. These 353 forests are a fixed finite list, independent of `m`, the current rank and the VOA. The attached closed graphs have at most six trivalent vertices. A zero-vertex connected diagram occurs only in the `(2,2)` channel and evaluates to `d`.

For sign accounting, use `kappa^(-1)` on all diagram edges. A two-current source had one original `B^(-1)=-kappa^(-1)`; a three-current source had three. Both source types therefore contribute one overall minus sign. The two source signs cancel. The two explicit numerical factors in `2T_3(F)` remain separate and have not yet been used in this paragraph.

## 3. A universal finite graph proof, including the prism

For an unambiguous orientation convention, write each trivalent vertex as an ordered triple of its edge labels. A label occurs twice and is contracted with `kappa^(-1)`. The vertex contributes `t` in its listed order. A centroid product `A` can be placed on any edge of the connected graph.

The following table gives every nonzero graph type needed by the 353 forests, together with one auxiliary bubble graph used in the Jacobi certificate. It also lists the two additional loopless types that vanish. Vertex permutations carry no sign; a permutation of three ports at one vertex carries its ordinary alternating sign.

| Name | Ordered vertex triples | Scalar with one movable centroid `A` |
| --- | --- | --- |
| `Theta` | `(012),(012)` | `-Tr(AJ)` |
| `B4` | `(012),(345),(034),(125)` | `Tr(AJ^2)` |
| `T4` | `(012),(034),(135),(245)` | `Tr(AJ^2)/2` |
| `B6` | `(012),(345),(678),(367),(048),(125)` | `Tr(AJ^3)` |
| `A6` (auxiliary) | `(012),(345),(678),(367),(045),(128)` | `-Tr(AJ^3)` |
| `T6` | `(012),(345),(367),(468),(078),(125)` | `-Tr(AJ^3)/2` |
| `P6` | `(012),(345),(367),(068),(148),(257)` | `Tr(AJ^3)/4` |
| `Z6` | `(012),(345),(367),(467),(058),(128)` | `0` |
| `K33` | `(012),(345),(678),(036),(147),(258)` | `0` |

A self-edge at any trivalent vertex is zero by alternation. The two listed zero types have an orientation-reversing automorphism; the finite certificate records such a permutation. The field has characteristic zero, so their scalar contraction equals its negative and is zero. This is not cancellation of two in an integral state quotient.

The table follows from only two elementary identities. First, with `kappa`-dual bases,

\[
\sum_{a,b}t(e_a,e_b,x)t(e^a,e^b,y)
=-\operatorname{Kill}(x,y).
\tag{9}
\]

A double-edge bubble consequently removes two trivalent vertices and inserts `-J`, with the sign dictated by the two listed port orders. Since `J` is itself a self-adjoint centroid, it can be moved to the edge already carrying `A`. This proves the rows `Theta,B4,B6,A6`, and reduces `T6` to `-T4` with one additional `J`.

Second, Jacobi in four external variables gives the oriented three-diagram relation

\[
t(a,b,x)t(x,c,d)+t(b,c,x)t(x,a,d)
+t(c,a,x)t(x,b,d)=0,
\tag{10}
\]

with the internal `x` paired by `kappa^(-1)`. At edge `0` of the listed `B4`, its three terms are `B4,-T4,-T4`. At edge `0` of `T6`, they are `T6,P6,P6`. Therefore

\[
\boxed{B4=2T4,\qquad T6=-2P6.}
\tag{11}
\]

The bubble identities and (11) prove the tetrahedral and prism coefficients in the table for every metric Lie algebra with these movable centroids. No numerical Lie algebra is used to establish a coefficient. The finite checker exhausts the original forest list and supplies the actual signed graph isomorphisms, bubble steps, orientation reversals and Jacobi triples. This is a finite universal tensor certificate, rather than an empirical extrapolation from `sl_2`.

## 4. Original source factors remove all graph denominators

For a forest with a crossing edge, let `sigma_F` be the sign of its isomorphism to the oriented table, and let `rho_F` be that row's scalar coefficient of `Tr(AJ^k)`. Zero graphs have `rho_F=0`. For the zero-vertex `(2,2)` graph set `sigma_F rho_F=1`. Define

\[
\boxed{g_F=2^{r+s-4}\sigma_F\rho_F.}
\tag{12}
\]

The power of two in (12) is exactly the number of original three-current source factors. The table proves that every `g_F` is an integer. More precisely:

| Source type | Killing power `k` | Integer coefficient `g_F` belongs to |
| --- | --- | --- |
| `(2,2)` | `0,1` | `Z` |
| `(2,3)` or `(3,2)` | `1` | `2Z` |
| `(2,3)` or `(3,2)` | `2` | `Z` |
| `(3,3)` | `1` | `4Z` |
| `(3,3)` | `2` | `2Z` |
| `(3,3)` | `3` | `Z` |

For `k>=1` the common lower bound is `g_F in 2^(b-1)Z`, where `b` is the number of Ward-forest components. In particular the apparent quarter in a six-vertex prism is absorbed by the original `2 times 2`; no extra scalar is inserted and no source relation is divided by four. The complete mixed source similarly supplies the factor two needed for a tetrahedron.

Collect the explicit old binomial kernels by this **integer** conversion:

\[
\mathcal L_{rs,k}(I,J)=
\sum_{\substack{F\in\mathcal F_{r+s}\text{ with a crossing edge}\\
                 r+s-b(F)-2=k}}
 g_F\,\mathscr K_m(F;I,J).
\tag{13}
\]

Every summand in (13) was already a closed scalar formula in roots and ordinary binomial coefficients. Thus (13) has no unevaluated mode or current tensor. It is tame integral, with the stronger two-divisibility given in the table.

The entire original scalar is now

\[
\boxed{
\begin{aligned}
S=\frac{c^2}{m^{12}}\bigg\{&
\sum_{|I|=|J|=2}Z_IZ_J
 \bigl[d\mathcal L_{22,0}(I,J)
       +\Xi\mathcal L_{22,1}(I,J)\bigr]\\
&+\sum_{|I|=2,|J|=3}Z_I
 \sum_{a=0}^{1}\mathcal L_{23,a+1}(I,J)\mathcal I_a(t,F_J)\\
&+\sum_{|I|=3,|J|=2}Z_J
 \sum_{a=0}^{1}\mathcal L_{32,a+1}(I,J)\mathcal I_a(F_I,t)\\
&+\sum_{|I|=|J|=3}
 \sum_{a=0}^{2}\mathcal L_{33,a+1}(I,J)\mathcal I_a(F_I,F_J)
\bigg\}.
\end{aligned}}
\tag{14}
\]

Both mixed orders and every original unordered slot subset remain. Formula (14) replaces all the high-rank forest contractions by the short invariant list (6). It retains exactly the original `c^2` and the already justified `m^(-12)` coordinate factor.

## 5. Improved original metric bounds and their exact limitation

Let `delta_cur` and `delta_wedge3` be the original inverse-current metric and third exterior-minor costs. For every `a=0,1,2`, the form
`pi^(a delta_cur) J^aG` is integral and alternating. The original determinant contraction therefore gives

\[
\boxed{
\pi^{\delta_{\wedge3}+a\delta_{\rm cur}}
\mathcal I_a(F,G)\in6R.}
\tag{15}
\]

The factor is still `3!`, not its square. No extra inverse metric is paid for an independently raised second alternating source: the graph reduction has combined the two sources into (4).

The remaining Killing scalar has a separate useful parity estimate:

\[
\boxed{\pi^{\delta_{\rm cur}}\Xi\in2R.}
\tag{16}
\]

To prove it, the matrix `H=pi^delta_cur kappa^(-1)` is integral symmetric. The original Killing matrix is also integral symmetric and has even diagonal. Indeed `ad x` is skew-adjoint for `kappa`, hence `Tr(ad x)=0`, and the integral matrix identity
`Tr(A^2)=(Tr A)^2-2e_2(A)` gives `Kill(x,x) in 2R`. In `Tr(H Kill)`, the diagonal terms and the paired off-diagonal terms are both in `2R`. This proves (16). The factor two comes from actual Killing trace arithmetic; a single HH graph need only be `plus or minus Xi`.

Combining the coefficient table with (15)–(16) gives the channel-wise bounds

\[
\begin{aligned}
S_{HH}&\in c^2\bigl(R+2\pi^{-\delta_{\rm cur}}R\bigr),\\
S_{HT}+S_{TH}&\in c^2\bigl(
12\pi^{-\delta_{\wedge3}}R
+6\pi^{-(\delta_{\wedge3}+\delta_{\rm cur})}R\bigr),\\
S_{TT}&\in c^2\bigl(
24\pi^{-\delta_{\wedge3}}R
+12\pi^{-(\delta_{\wedge3}+\delta_{\rm cur})}R
+6\pi^{-(\delta_{\wedge3}+2\delta_{\rm cur})}R\bigr).
\end{aligned}
\tag{17}
\]

Consequently

\[
\boxed{
S\in c^2\left(R+2\pi^{-\delta_{\rm cur}}R
+6\pi^{-(\delta_{\wedge3}+2\delta_{\rm cur})}R\right).}
\tag{18}
\]

If there are fewer than three currents, the alternating terms vanish and are omitted. In the abelian case `t=F=J=0`, so (14) directly gives `S in c^2R` even when the supplied abelian current metric is not unimodular.

Put

\[
\eta=\max\{0,\delta_{\rm cur}-v_\pi(2),
\delta_{\wedge3}+2\delta_{\rm cur}-v_\pi(6)\},
\qquad
\gamma=\max\{0,\delta_{\rm cur},\delta_{\wedge3}-v_\pi(2)\}.
\]

The new and preceding estimates may be combined without choosing a new source normalization:

\[
\boxed{\pi^{\min\{\eta,2\gamma\}}S\in c^2R.}
\tag{19}
\]

Neither bound dominates for every Smith profile. For the three-current channel, when `delta_wedge3=3delta_cur=3a`, the old worst exponent is `6a-2v_pi(2)`, whereas the new one is `5a-v_pi(6)`. The improvement in the worst TT cost is therefore `a+v_pi(6)-2v_pi(2)`, when positive. This is a symbolic comparison of original metric costs, not a scan of VOA examples. The HH and mixed estimates in (17) must also be respected for the complete source.

### Uniform positive-height corollary

The same reduction holds for every positive integer height, not just the first. The actual two-insertion return

\[
J^{QQ}_\ell=\left.Q_{\ell+2}Q_{2-\ell}\right|_{\rm vac},\qquad \ell\ge1,
\]

is the coefficient of `t^(m ell)` in the same balanced two-shell current kernel. Replace the coefficient height `m` by `m ell` in the preceding explicit binomial formula; the common source/coordinate factor is still `c^2/m^12`. The graph reduction is unchanged, all binomial coefficients are integers, and a forest without a crossing edge still has coefficient zero. Thus, with

\[
\mathfrak I=R+2\pi^{-\delta_{\rm cur}}R
+6\pi^{-(\delta_{\wedge3}+2\delta_{\rm cur})}R,
\]

\[
\boxed{J^{QQ}_\ell\in c^2\mathfrak I\quad(\ell\ge1).}
\tag{20}
\]

No higher seed-grade inverse Gram is used to obtain this uniform bound. It concerns the actual primary return; zero height is excluded, since the previously omitted constant-shell forests may contribute there.

The integral return interpolation gives `J_1=S`, `J_2=2S+T_Q`, and `J_3=3S+4T_Q+Z_Q`, where `T_Q=ell_0(Q_3Q)` and `Z_Q=Q_5Q`. Its three-by-three coefficient matrix has determinant one. Consequently

\[
\boxed{S,T_Q,Z_Q\in c^2\mathfrak I.}
\tag{21}
\]

Previously available sharper bounds for a particular top or weight-two coefficient can still be used; (21) supplies one common original-cost ideal for the complete positive-height primary family.

Even an improved integral value of `S` does not divide the original `U` numerator by four. The exact remaining requirement is still

\[
U\in R\quad\Longleftrightarrow\quad S-A-8P\in4R.
\tag{22}
\]

The actual magnetic conductor is independent of `delta_cur` and `delta_wedge3`. The new graph identities improve a sufficient original-cost bound and make the dependence on the actual low-grade trace matrices explicit. They do not establish that these costs are universally absorbed, nor settle higher neutral sources or the exterior/secondary combination.

## 6. Verification retained

The [checker](../script/check-current-forest-traces.py) and [record](../output/current-forest-traces-check.json) exhaust the 362 original ordered-channel forests, including the 353 with crossing edges. The nine omitted forests are certified to have a constant shell kernel. The proof certificate then records the closed-graph classifications, exact alternating signs, bubble identities, the two essential Jacobi triples and the orientation-reversing zero diagrams. All complete-source conversion coefficients and their displayed powers of two are checked as integers.

One reused level-six current fixture from the preceding batch independently verifies the signs of all 353 bare tensor contractions against the original Ward-forest tensor evaluator. It is not used to derive the universal graph identities or their coefficients, and introduces no new parameter-family scan. The universal proof is the explicit finite tensor certificate (8)–(13); the fixture is only an independent check of the original `B=-kappa` normalization.
