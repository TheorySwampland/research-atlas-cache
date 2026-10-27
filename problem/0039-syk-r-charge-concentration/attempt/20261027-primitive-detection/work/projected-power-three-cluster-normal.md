# An exact three-cluster degeneration and its complete first normal

Date: 2026-10-28 (Asia/Shanghai).

**Status.** This note gives an actual coherent specialization of the reduced double-collision operator, its entire kernel, and the exact generic rank of its first weight-splitting normal map. The rank gain is strictly positive for every q≥2. A nonzero highest primitive sector survives every first normal, so no complete determinant conclusion is drawn.

All parameters are symbolic. There is no finite-(q,N) enumeration or numerical rank calculation. The [auxiliary scalar verification](../check/collision_normal.py), with [saved output](../check/collision_normal.json), is an identity calculation in $\mathbb Q(q)$. It checks scalar simplifications only, not the full primitive-map proof.

## 1. Retain the actual smaller collision map

Use the notation of [the further collision reduction](projected-power-collision-reduction.md):

$$
T=T_{3q},\quad q\ge2,\quad L=\sum z_i,\quad
G=\pi_q(W^q),\quad J=\pi_{q-1}(W^{q-1}),
$$

$$
H=S_{2,q+1}(W^{q+1}),\quad
V=P_q(T),\quad U=P_{q-1}(T),\quad
Q=T_{2q+1},\quad A=T_{2q+2}.
$$

The even source has its fixed Lefschetz decomposition

$$
E=P_{q+1}\oplus LP_q\oplus L^2P_{q-1}.
$$

Write $\phi=u+Lv+L^2t$, with $u\in P_{q+1}$, $v\in P_q$, $t\in P_{q-1}$. The actual product rows are

$$
a_0=H\phi,\qquad
 a_1=-\frac12\bigl(Hf\phi+(fH)\phi\bigr),
$$

$$
a_2=\frac14\bigl(Hf^2\phi+(fH)(f\phi)+(f^2H)\phi\bigr).
\tag{1}
$$

It is convenient to compute normals on the exact augmented square map

$$
\boxed{\mathfrak A_H(\phi,\beta)
=(a_0,a_1,a_2-G\beta,H\beta),
\qquad (\phi,\beta)\in E\oplus V.}
\tag{2}
$$

Its size is

$$
d_q=\binom{3q+2}{q}.
$$

The two previously proved eliminations identify it, on their actual nonempty open, with

$$
\mathrm{id}_V\oplus\mathrm{id}_U\oplus\mathcal S_H,
$$

where

$$
\mathcal S_H:P_{q+1}\oplus LP_q
\longrightarrow A\oplus Q\oplus K_H\oplus Q,
\quad \dim K_H=\dim A,
$$

has size

$$
s_q=2\left[\binom{3q}{q-2}+\binom{3q}{q-1}\right].
\tag{3}
$$

Those eliminations retain the weight dependence of $G,P_G,R_G$, the left inverse of the lowest even block, and the complete source correction. Computing a first normal on (2) is therefore equivalent to computing it on $\mathcal S_H$: parameter-dependent invertible source and target changes do not alter the induced map from the old kernel to the old cokernel.

## 2. An actual point with H proportional to LG

Use the weight operator $\mathscr R=\sum_iw_i-\sum_iw_i^2\partial_{w_i}$ and the exact common-translation formula from [the actual cluster coefficient note](projected-power-cluster-coefficient.md). Split B into clusters C,D of sizes q and 2q. Start with $W=L_C$, and translate every B weight by t. The primitive G and J are unchanged. At this initial point,

$$
\pi_{q+1}(W^{q+1})=0,\qquad
\mathscr R G=0,\qquad \mathscr R J=J,\qquad \mathscr R^2J=0.
$$

For example, the second and fourth assertions follow from the coefficient-evaluation identity for $\mathscr R$: there are only q nonzero weight sites, whereas the corresponding Boolean coefficient degrees are q+1. The coherent translation formula consequently becomes

$$
H(w+t)=\frac{2(q+1)}{q+2}t\,LG
+\frac{q(q+1)}{(q+2)(q+3)}t
\left(t+\frac2{q+2}\right)L^2J.
\tag{4}
$$

At

$$
t_*=-\frac2{q+2},\qquad
w_C=\frac q{q+2},\qquad w_D=-\frac2{q+2},
$$

one has the actual identity

$$
\boxed{H=\sigma_q LG,\qquad
\sigma_q=-\frac{4(q+1)}{(q+2)^2}\ne0.}
\tag{5}
$$

This is an actual three-cluster configuration of the original full problem: the colliding A pair still has weight zero. H has not been varied independently of G.

Below divide H by the fixed nonzero scalar $\sigma_q$. This is implemented in (2) by dividing the even target rows by $\sigma_q$, replacing the odd source coordinate by $\beta/\sigma_q$, and dividing the odd target row by $\sigma_q^2$. These are fixed invertible operations. Thus the normalized family has $H_0=LG$ at the base point and $G$ remains the actual unscaled projected power.

At the same point, the ambient map $G:T_q\to T_{2q}$ is an isomorphism and its primitive cubic form is nondegenerate, by the previously proved uniform q+2q witnesses. No new rank hypothesis is introduced.

## 3. Complete kernel of this specialization

At $H_0=LG$, primitivity of G gives $fH_0=qG$, $f^2H_0=0$. Put

$$
c_v=\frac{q^2}{4},\qquad c_t=(q+1)^2.
$$

Using all terms in (1),

$$
a_2=G(c_vv+c_tLt),
$$

$$
a_1=-\frac q2 Gu-qLGv-\frac{3q+2}{2}L^2Gt.
\tag{6}
$$

The bottom even equation in (2), together with ambient invertibility of G, implies

$$
\beta=c_vv+c_tLt.
$$

Since $\beta,v$ are primitive and $fLt=(q+2)t$, it follows that $t=0$, $\beta=c_vv$. The odd equation then says $LGv=0$; the second even equation reduces to $Gu=0$. The first even equation follows automatically. Therefore

$$
\boxed{\ker\mathfrak A_{H_0}
=\{(u+Lv,c_vv): Gu=0,\ LGv=0\}.}
\tag{7}
$$

The lowest even source correction used to define $\mathcal S_H$ vanishes on $P_{q+1}\oplus LP_q$ at this point, because $R_Ga_2=0$ there. Hence (7) also gives

$$
\boxed{\ker\mathcal S_{H_0}
=\ker(G|_{P_{q+1}})\oplus L\ker(LG|_{P_q}).}
\tag{8}
$$

After invertible row changes, the specialized remaining map is simply $(u,v)\mapsto(Gu,LGv)$, with its other two row spaces zero. In particular the strategy of enforcing H proportional to LG loses at least $2\dim A$ dimensions whenever this number is positive.

### Exact C/D primitive types

Let

$$
\mu_m(i)=\binom mi-\binom m{i-1}
\quad(0\le i\le m/2),
$$

and put $\mu_m(i)=0$ outside the primitive range. Write X=$L_C$, Y=$L_D$. A separate primitive pair of degrees (i,j) has string capacities

$$
A_0=q-2i,\qquad B_0=2q-2j.
$$

The global degree-r primitive lift exists precisely when

$$
0\le t_r=r-i-j\le\min(A_0,B_0),
$$

and its invariant string coefficients alternate strictly in sign. At this witness

$$
G=g_0\sum_{u=0}^q(-1)^u\binom{q+u}{u}X^uY^{q-u},
\qquad g_0=\frac{(-1)^qq!}{(q+2)_q}\ne0.
\tag{9}
$$

For a degree-(q+1) primitive lift, its product with G fits the two-string capacity exactly when $t_{q+1}\ge2$. In that case all terms contributing to each surviving coefficient have the same sign, and the coefficient at C exponent $A_0$ has a nonzero term. Hence no additional kernel appears. Thus

$$
\ker(G|_{P_{q+1}})
=\bigoplus_{\substack{i+j=q\text{ or }q+1\\\text{admissible at degree }q+1}}
P_i(C)\otimes P_j(D).
\tag{10}
$$

For a degree-q lift, put $t=q-i-j$. The product LG fits only when $t\ge1$. It is nonzero whenever it fits. To see the last point, remove the alternating signs from the coefficient sequence of G times the primitive lift. Up to the relevant C exponent $A_0\le q$, this is a convolution of positive lift coefficients with the strictly increasing sequence $\binom{q+u}{u}$. It is therefore strictly increasing. The C-exponent-$A_0$ coefficient after multiplying by X+Y is the difference of two successive positive coefficients, and is nonzero. Consequently

$$
\boxed{\ker(LG|_{P_q})
=\bigoplus_{i+j=q}P_i(C)\otimes P_j(D).}
\tag{11}
$$

These arguments are on irreducible C/D pair types, each of which occurs with multiplicity one in a global primitive degree. They determine the whole kernels, not merely invariant vectors.

Define

$$
M_q=\sum_{i=0}^{\lfloor q/2\rfloor}
\mu_q(i)\mu_{2q}(q-i),
$$

$$
Y_q=\sum_{i=1}^{\lfloor(q-1)/2\rfloor}
\mu_q(i)\mu_{2q}(q-i),
$$

$$
Z_q=\sum_{i=1}^{\lfloor q/2\rfloor}
\mu_q(i)\mu_{2q}(q+1-i),
\qquad \mathcal K_q=M_q+Y_q+Z_q.
\tag{12}
$$

Then the exact specialized kernel dimension of either remaining square map is $\mathcal K_q$. Here M counts the middle primitive source, Y the one-step highest lifts with i+j=q, and Z the bare highest primitive source with i+j=q+1.

## 4. Which first normals can survive the old image?

Now perturb the actual B weights. Let a centered D direction be $w=(w_a)_{a\in D}$, write $Z_w=\sum_{a\in D}w_a z_a$, and let

$$
f_w=\sum_{a\in D}w_af_a.
$$

The normal is the exact map

$$
N_w:\ker\mathfrak A_{H_0}\longrightarrow\operatorname{coker}\mathfrak A_{H_0},
\qquad x\longmapsto[\partial_w\mathfrak A_H(x)].
\tag{13}
$$

In particular, the third row is differentiated as

$$
\partial_w a_2-(\partial_wG)\beta.
\tag{14}
$$

The second term in (14) is essential; it is retained below.

A weight derivative in one cluster changes its two-row primitive index by at most one. This follows directly from the one-site primitive branching rule
$P_i(T_m)|_{S_{m-1}}=P_i(T_{m-1})\oplus P_{i-1}(T_{m-1})$, with the usual zero boundary terms: tensoring with the permutation representation is induction after restriction, so a two-row index can change only by 0 or ±1. In the lowering channel, the multiplicity is one and the actual map is a scalar multiple of $f_w$.

All base kernel types have total C/D primitive degree q or q+1. The Q target rows have total index at most q−1, whereas A and $K_H$ have total index at most q−2. Therefore only an index-q source lowered once can contribute to the first normal, and its target has total index exactly q−1.

For a target pair i+j=q−1, its capacities are

$$
A_0=q-2i,\qquad B_0=2i+2.
$$

If $A_0\ge2$, both the middle and highest source lifts exist, and the two nonzero maps in (8) fill the two Q coordinates. Such a target gives no first-normal cokernel.

The quotient representation assertion for $K_H$ can be made with an equivariant left inverse at this cluster point. Since the lowest block is injective, its cokernel has character $Q-P_{q-1}\cong T_{q-2}$, and hence the same type support as A. This justifies the bound on its possible pair indices independently of its dimension.

The only possibilities are therefore:

- $q=2s$: $i=s,j=s-1$, with C capacity zero and a two-dimensional cokernel string space. Only the middle source $P_s(C)\otimes P_s(D)$ can reach it.
- $q=2s+1$: $i=j=s$, with C capacity one and a one-dimensional cokernel string space. The middle source and the one-step highest source both have type $P_s(C)\otimes P_{s+1}(D)$.

A centered C direction cannot reach either boundary: it would have to lower a source C index larger than $\lfloor q/2\rfloor$. Cluster-constant directions preserve the index and also give zero normal. Thus the D direction computes the complete first-normal rank in the full actual B-weight space.

## 5. Exact derivative coefficients

This section records the actual coefficients used below, so the normal does not rely on a formal independent choice of H or G.

For the normalized family H/$\sigma_q$, retain the primitive decomposition

$$
H=U_+ +LK+L^2J_2,
$$

where before normalization

$$
U_+=\pi_{q+1}W^{q+1},\quad
K=\frac{2(q+1)}{q(q+2)}\mathscr RG,\quad
J_2=\frac{q}{(q+2)^2(q+3)}\mathscr R^2J.
$$

At the actual point (5), for a centered D direction,

$$
\partial_wK=\frac{q-2}{2q}\,\partial_wG,
\qquad
\partial_wJ_2=\frac{q^2}{2(q+1)(q+2)(q+3)}\,\partial_wJ.
\tag{15}
$$

All quantities in (15) are after the fixed normalization by $\sigma_q$. To verify these constants, at a two-cluster weight (c,d), any centered D derivative of a degree-r translation-invariant primitive polynomial scales as $(c-d)^{r-1}$. On its value, the weight operator $\mathscr R$ acts by
$qc+2qd-(r-1)(c+d)$. Differentiating $\mathscr R$ itself contributes $-2d\partial_w$. At $c=q/(q+2),d=-2/(q+2)$, this gives

$$
\partial_w(\mathscr RG)=\frac{2-q}{q+2}\partial_wG,
\qquad
\partial_w(\mathscr R^2J)=-\frac{2q}{q+2}\partial_wJ,
$$

and (15) follows. This accounts for the derivative of the raising operator, not only the derivative of its argument.

Extract the terms of C degree zero and one, factoring out g0 and $Z_w$. The following table gives the coefficients of $Y^d$ and $XY^{d-1}$, where d is the remaining degree after removing $Z_w$:

| Actual derivative | d | C degree zero coefficient | C degree one coefficient |
|---|---:|---:|---:|
| $\partial_wG/g_0$ | q−1 | $-q(2q+1)$ | $q(q-1)(2q+1)$ |
| $\partial_wH/g_0$ | q | $-(7q^2+10q+4)/4$ | $q(7q^2+q-2)/4$ |
| $\partial_w(fH)/g_0$ | q−1 | $q(-q^2+2q+2)/2$ | $q^2(q-1)^2/2$ |
| $\partial_w(f^2H)/g_0$ | q−2 | $q^2(q-1)(q+2)/2$ | $-q(q-1)(q-2)(q+1)(q+2)/2$ |

The C-degree-zero coefficients before assembling this table are

$$
\frac{\partial_wG|_{C=0}}{g_0}
=-q(2q+1)Z_wY^{q-1},
$$

$$
\frac{\partial_wJ|_{C=0}}{g_0}
=\frac{(q-1)(q+2)(q+3)}2 Z_wY^{q-2},
$$

$$
\frac{\partial_wU_+|_{C=0}}{\sigma_q g_0}
=-\frac{(2q+1)(q+2)^2}{2(q+1)}Z_wY^q.
\tag{16}
$$

They follow directly from the actual primitive projector: after differentiating $W^r$ at $W=L_C$, the only term with C degree zero has all remaining C factors deleted. The C-degree-one coefficient ratios of $\partial_wG$ and $\partial_wJ$ are respectively $-(q-1)$ and $-(q-2)(q+1)/q$, by the two-string primitive recurrence with one D-primitive factor. Equations (15)–(16), together with

$$
fH=qK+2(q+1)LJ_2,\qquad
f^2H=2(q+1)(q+2)J_2,
$$

give the table.

The lowering component of multiplication by $Z_w$ is also exact. For $\eta\in P_j(D)$, put $\ell=2q-2j+2$. Then

$$
\boxed{Z_w\eta\equiv
-\frac{Y^2f_w\eta}{\ell(\ell-1)}
\pmod{P_{j+1}(D)\oplus YP_j(D)}.}
\tag{17}
$$

Indeed $f_D^2(Z_w\eta)=-2f_w\eta$, while
$f_D^2(Y^2 f_w\eta)=2\ell(\ell-1)f_w\eta$. Thus (17) follows without treating Boolean deletion as a derivation.

## 6. Even q: a nonzero two-coordinate normal

Let $q=2s$, and take

$$
v=\xi\eta,\quad \xi\in P_s(C),\quad\eta\in P_s(D),
\qquad (\phi,\beta)=(Lv,c_vv).
$$

The target lowering type is $P_s(C)\otimes P_{s-1}(D)$, with C capacity zero and D capacity q+2. Use the target string coordinates

$$
(a_1,b,a_-)
\quad\text{along}\quad
(Y^{q+2},Y^{q+1},Y^{q+2})\,\xi f_w\eta,
$$

where $b=a_2-G\beta$ and $a_-=H\beta$. The old image is the line

$$
g_0\left(-\frac{3q+2}{2},(q+1)^2,0\right).
$$

A cokernel coordinate pair is consequently

$$
\left((q+1)^2a_1+\frac{3q+2}{2}b,\ a_-\right).
\tag{18}
$$

Using the table, (17) with $\ell=q+2$, and the cross derivative (14), the actual normal in these coordinates is

$$
\boxed{\frac{g_0q^2}{16(q+1)(q+2)}
\begin{pmatrix}
-(3q+2)(10q^2+17q+6)\\
7q^2+10q+4
\end{pmatrix}
\xi f_w\eta.}
\tag{19}
$$

In particular it is nonzero. The second coordinate alone certifies this; the first coordinate records the complete quotient correction from the old lower-even image.

Since $f_w:P_s(T_{4s})\to P_{s-1}(T_{4s})$ is generically surjective by the established weighted-lowering theorem, the exact generic full first-normal rank is

$$
\boxed{R_{2s}=\mu_{2s}(s)\mu_{4s}(s-1).}
\tag{20}
$$

On this boundary source, the remaining normal kernel is exactly
$P_s(C)\otimes\ker f_w$. Every other old kernel type has zero first normal.

## 7. Odd q: one cokernel coordinate and two source copies

Let $q=2s+1\ge3$. On the target boundary type take

$$
\xi\in P_s(C),\qquad \tau\in P_s(D),
$$

with capacities 1 and q+1. The target coordinates of (2), after omitting the absent a0 row, are

$$
(a_1,b_0,b_1,a_-)
\quad\text{along}\quad
(XY^{q+1},Y^{q+1},XY^q,XY^{q+1})\,\xi\tau.
$$

The old columns, divided by g0, are

$$
\begin{array}{c|ccc}
&\text{middle even}&\text{lowest even}&\text{odd}\\ \hline
 a_1&q(2q+1)&(3q+2)(q-1)/2&0\\
 b_0&c_v&(q+1)^2&-1\\
 b_1&-2(q+1)c_v&-q(q+1)^2&2(q+1)\\
 a_-&0&0&-(2q+1)
\end{array}.
\tag{21}
$$

They are independent. Their one-dimensional cokernel is represented by

$$
\boxed{\Lambda_q=\left(
\frac q4,
\frac{q(5q+3)}{4(q+1)},
\frac{13q^2+15q+4}{8(q+1)^2},
1\right).}
\tag{22}
$$

Substitution into (21) proves directly that (22) annihilates all three old columns.

The two kernel source copies have $\xi\in P_s(C)$, $\eta\in P_{s+1}(D)$. Their chosen lifts are

$$
\text{middle: }(\phi,\beta)=(L\xi\eta,c_v\xi\eta),
$$

$$
\text{highest: }(\phi,\beta)=((Y-(q-1)X)\xi\eta,0).
\tag{23}
$$

Using (17) with $\ell=q+1$, the derivative coordinates, with the common factor $g_0\xi f_w\eta$ removed, are:

| Coordinate | Middle copy | Highest copy |
|---|---|---|
| $a_1$ | $(9q^3-5q^2+4q+4)/(8(q+1))$ | $(q-1)(2q+1)(q-2)/(4(q+1))$ |
| $b_0$ | $-q^2(4q+5)/(8(q+1))$ | $-q(q-1)(q+2)/(8(q+1))$ |
| $b_1$ | $(4q^4-q^3-9q^2+2q+4)/(8(q+1))$ | $(q-1)(q+2)(q^2-q-1)/(4(q+1))$ |
| $a_-$ | $-q^2(7q^2+q-2)/(16(q+1))$ | 0 |

The b rows in the middle column include $-c_v\partial_wG\,\xi\eta$. Thus this table includes the actual inverse/old-image effect; it is not the derivative of the even block alone.

Applying (22), the normal on the two source copies is

$$
\boxed{N_w(v,u)=g_0\,\bigl(\mathrm{id}\otimes f_w\bigr)
\bigl(\mu(q)v+\nu(q)u\bigr),}
\tag{24}
$$

where

$$
\mu(q)=\frac{2q^6-101q^5-242q^4-117q^3+78q^2+76q+16}
{64(q+1)^3},
$$

$$
\nu(q)=\frac{(q-1)P(q)}{32(q+1)^3},
\qquad
P(q)=12q^5+12q^4-51q^3-87q^2-46q-8.
\tag{25}
$$

The highest-copy scalar is nonzero throughout the asserted range. In fact, with h=q−3,

$$
P(q)=12h^5+192h^4+1173h^3+3342h^2+4211h+1582>0
\quad(q\ge3).
\tag{26}
$$

The established weighted-lowering theorem applies to
$f_w:P_{s+1}(T_{4s+2})\to P_s(T_{4s+2})$, since $4s+2\ge3(s+1)-1$. Therefore the exact generic full first-normal rank is

$$
\boxed{R_{2s+1}=\mu_{2s+1}(s)\mu_{4s+2}(s).}
\tag{27}
$$

The entire surviving normal kernel on the boundary pair is exactly

$$
\{(v,u):(\mathrm{id}\otimes f_w)(\mu(q)v+\nu(q)u)=0\}.
\tag{28}
$$

Since $\nu(q)\ne0$, this consists of one unrestricted copy of the original pair type together with one copy tensored with $\ker f_w$. All the other old kernel types have zero first normal.

## 8. Actual generic rank gain and the unavoidable remaining sector

**Theorem.** At the actual configuration (5), the old kernel has exact dimension $\mathcal K_q$ from (12), and the complete first normal in generic B-weight directions has exact rank Rq from (20) or (27). Consequently,

$$
\boxed{\operatorname{rank}_{\mathrm{gen}}\mathcal S_H
\ge s_q-\mathcal K_q+R_q.}
\tag{29}
$$

The gain Rq is positive. It is achieved by a generic centered D direction; allowing all B directions adds no further first-normal rank at this specialization.

By the previous augmented first-normal comparison with the original pair-splitting matrix, the original projected-power matrix at p=q+1 also satisfies the valid general lower bound

$$
\boxed{\operatorname{rank}_{\mathrm{gen}}M
\ge\binom{3q+2}{q}-\mathcal K_q+R_q.}
\tag{30}
$$

This is a new rank gain over this actual degeneration. No assertion is made that (30) dominates every earlier bound in the repository.

For the comparison with M, write the actual pair-splitting matrix as $\begin{pmatrix}M_++O(\epsilon^2)&\epsilon B+O(\epsilon^3)\\ \epsilon C+O(\epsilon^3)&D+O(\epsilon^2)\end{pmatrix}$. Scale the odd source columns by $\epsilon^{-1}$ and the odd target rows by $\epsilon$. Its limit is the augmented upper-triangular map $\begin{pmatrix}M_+&B\\0&D\end{pmatrix}$, with $B$ the known nonzero scalar multiple of the G block. Thus its rank is a lower bound on the generic original rank, also after the B-weight perturbation used here.

The usual rank-gain argument is elementary: choose constant bases splitting the old kernel and image. A nonzero Rq minor of the induced first normal supplies, together with an old maximal minor, a nonzero minor of the perturbed matrix. The actual eliminated identity blocks transfer the same defect bound between $\mathfrak A_H$ and $\mathcal S_H$. The comparison to M uses the actual odd-to-even pair normal from the existing collision theorem, retaining the old diagonal images; it does not assume those diagonal blocks have maximal rank.

### The bare highest source has zero complete first derivative

Let

$$
\mathcal Z_q=\bigoplus_{i+j=q+1}P_i(C)\otimes P_j(D)
\subset P_{q+1},\qquad \dim\mathcal Z_q=Z_q.
\tag{31}
$$

For every actual B-weight direction, including C splitting, the complete smaller operator satisfies

$$
\boxed{\mathcal S_{H_0}\mathcal Z_q=0,
\qquad (\partial\mathcal S_H)_{H_0}\mathcal Z_q=0.}
\tag{32}
$$

Here the second statement includes all source and quotient changes in the definition of $\mathcal S_H$.

To prove it, a first derivative lowers the pair index by at most one, so it can only reach index q from (31). The a0 and a1 rows have no such target type. The bottom even derivative may have index q, but this entire type lies in GPq at the witness; therefore $R_G\partial a_2=0$. The original a2 is zero on (31), so derivatives of $R_G$ and of the left inverse multiply zero. Consequently the derivative of the lower-source correction is also zero. In the last row, the only possible term is $H_0P_G\partial a_2$; its primitive factor has index q, and is killed by $H_0=LG$, as in (11). This proves (32).

In the augmented map, the raw first bottom coefficient can be an old odd-column image. The cancellation in (32) already includes the forced odd-source correction from the G elimination. It would be incorrect to use the uncorrected second coefficient of the augmented map as the second normal on (31).

For q≥2 the sector (31) is nonzero: its i=1,j=q summand has dimension

$$
(q-1)\mu_{2q}(q)>0.
$$

Hence the first normal never completes the reduced square for q≥2. The precise remaining first-normal nullity is $\mathcal K_q-R_q$, with the boundary combinations described in (28) and the even counterpart following (20).

As a further consequence, along any analytic actual weight curve through this point, a local matrix for $\mathcal S_H$ has determinant vanishing order at least

$$
\boxed{\operatorname{ord}\det\mathcal S_H\ge\mathcal K_q+Z_q,}
\tag{33}
$$

unless the determinant is identically zero, in which case the inequality has its usual infinite-order meaning. Choose a basis of the old kernel beginning with $\mathcal Z_q$. Its Zq columns vanish to order at least two by (32); the other old-kernel columns vanish to order at least one. No unproved statement about higher Schur coefficients is used.

## 9. A further useful unquotiented block

For completeness, the full unquotiented bottom row has a stronger lower-source property. Along coherent translation,

$$
a_2(Lv+L^2t;w+z)
=\kappa_qz^2(LJ)
\bigl((q+1)^2v+(q+1)(2q+3)Lt\bigr)+O(z),
$$

$$
\kappa_q=\frac{q(q+1)}{(q+2)(q+3)}.
$$

The ambient map $LJ:T_q\to T_{2q}$ is generically an isomorphism by the forced-kernel theorem (parameter $M=q+3$, raising exponent one, residual exponent q+2). The two source summands $P_q$ and $LP_{q-1}$ are disjoint, so the displayed leading map is injective. Thus

$$
a_2:LP_q\oplus L^2P_{q-1}\longrightarrow T_{2q}
$$

is generically injective in the actual H family. It permits an alternative exact elimination of both lower even pieces from (2), leaving the highest even and odd source, of the same size (3). It does not remove the middle source from $\mathcal S_H$: the quotient by GV and the last H row retain their coupling. The explicit normal analysis above is what supplies the new rank gain.

## 10. Remaining task

The new deformation detects the parity-boundary types exactly and preserves an explicit positive-dimensional highest primitive sector at first order. The next meaningful target is the corrected second normal on $\mathcal Z_q$, together with the surviving boundary combination (28). Both C and D splitting will eventually be needed to leave all cluster collisions.

A D-only curve already realizes the proved first-normal gain, but retains the C collision and is not offered as a complete determinant witness. Nonvanishing of cp for general p and the all-parameter RC proposition remain unproved.
