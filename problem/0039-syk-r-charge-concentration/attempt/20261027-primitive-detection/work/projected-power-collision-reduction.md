# A consecutive-primitive intersection and a further collision reduction

Date: 2026-10-28 (Asia/Shanghai).

**Status.** The same-weight intersection theorem below, the injectivity of the lowest even block of the actual collision operator, and the resulting smaller square criterion are proved for every symbolic parameter. Generic invertibility of the final square operator is not proved. No finite-parameter enumeration or numerical rank certificate is used.

This continues the actual definitions and exact sequence in [the primitive Frobenius note](projected-power-primitive-frobenius.md), and the coherent weight translation in [the cluster coefficient note](projected-power-cluster-coefficient.md). The two weight-dependent primitive forms below always use the same weights.

## 1. Actual maps and the new intersection

Let

$$
T=T_{3q}=\mathbb C[z_1,\ldots,z_{3q}]/(z_i^2),\qquad q\ge1,
$$
with Boolean raising $L=\sum z_i$, linear deletion $f$, primitive space $P_j=\ker f|_{T_j}$, and orthogonal primitive projector $\pi_j$. Put

$$
W=\sum w_i z_i,\qquad G=\pi_q(W^q),\qquad J=\pi_{q-1}(W^{q-1}),
$$
$$
V=P_q,\qquad U=P_{q-1},\qquad Q=T_{2q+1},\qquad A=T_{2q+2}.
$$
For generic weights, the already proved primitive cubic form of $G$ supplies the actual direct sum

$$
T_{2q}=GV\oplus fQ,
\qquad x=G P_Gx+fR_Gx.
\tag{1}
$$
In particular $\ker R_G=GV$, and the maps $P_G,R_G$ are rational in the same weights.

**Theorem 1.** On a nonempty generic open in the actual weight space,

$$
\boxed{L^2J\,U\cap GV=0,\qquad
R_G\circ\mu_{L^2J}:U\longrightarrow Q\text{ is injective}.}
\tag{2}
$$
The notation for the intersection in (2) includes injectivity of multiplication by $L^2J$ on $U$. More explicitly, the proved statement is

$$
L^2Ju=Gv,\quad u\in P_{q-1},\quad v\in P_q
\quad\Longrightarrow\quad u=v=0.
\tag{3}
$$
Thus this is a joint actual intersection theorem. It is stronger than separately proving that the two multipliers have ambient maximal rank.

### A uniform consecutive-primitive identity

Split the sites into $C,D$ of sizes $q,2q$, and take $W=L_C$. Write $X=L_C$, $Y=L_D$. Normalize the invariant primitive multipliers by their highest Y coefficients:

$$
G=\lambda_G g,\qquad
J=\lambda_J j,
$$
$$
g=\sum_{u=0}^q(-1)^u\binom{q+u}{u}X^uY^{q-u},
\qquad
\lambda_G=\frac{(-1)^q q!}{(q+2)_q}\ne0,
\tag{4}
$$
$$
j=\sum_{u=0}^{q-1}(-1)^u\frac{q-u}{q}
\binom{q+u+1}{u}X^uY^{q-1-u},
\qquad
\lambda_J=\frac{(-1)^{q-1}q!}{(q+4)_{q-1}}\ne0.
\tag{5}
$$
At $q=1$, the second formula simply means $j=J=1$.

For (5), applying $f_C+f_D$ gives the recurrence

$$
\frac{[X^{u+1}Y^{q-2-u}]j}{[X^uY^{q-1-u}]j}
=-\frac{(q-1-u)(q+2+u)}{(u+1)(q-u)},
$$
which is exactly the displayed coefficient ratio. The actual scalar follows from the Y-degree $q-1$ coefficient of the projector applied to $X^{q-1}$:

$$
f_C^{q-1}X^{q-1}=(q-1)!q!,
$$
and the primitive projector denominator is $(q+4)_{q-1}$. Thus both multipliers are the actual projected powers, with no free replacement.

Set

$$
\eta_q=\frac{2(q+1)}q.
$$
Then in the Boolean algebra,

$$
\boxed{L^2J=\frac{\lambda_J}{\lambda_G}
G\,(Y+\eta_qX).}
\tag{6}
$$
To prove (6), use formal coefficient prefixes through X-degree q. The series for $g$ is $(1+x)^{-q-1}$, while that for $j$, including its zero coefficient in degree q, is

$$
\left(1-\frac{x}{q}\frac{d}{dx}\right)(1+x)^{-q-2}
=\frac{1+\eta_qx}{(1+x)^{q+3}}.
$$
Multiplying by $(1+x)^2$ proves (6) through degree q. Higher X degrees vanish because $X^{q+1}=0$. This finite symbolic prefix is an analytic identity valid for every q, not a finite-instance calculation.

### Proof of Theorem 1

At this same witness, the [strong Lefschetz theorem](projected-power-strong-lefschetz.md) proves that

$$
G:T_q\longrightarrow T_{2q}
\tag{7}
$$
is an isomorphism: its proof uses exactly the q-site cluster $C$, and the feasible Schur minors are nonzero in every separate primitive string. The primitive cubic form of G is also nondegenerate at this witness by its own two-cluster proof, so (1) is available there.

Suppose $L^2Ju=Gv$, with $u\in U$, $v\in V$. By (6) and (7),

$$
v=\frac{\lambda_J}{\lambda_G}(Y+\eta_qX)u.
\tag{8}
$$
Let $E_C=\sum_{i\in C}z_i\partial_{z_i}$ be the C-degree operator on squarefree monomials. The actual commutators are

$$
[f,X]=q-2E_C,\qquad [f,L]=3q-2\deg_z.
$$
Since $fu=0$ and $\deg u=q-1$, they give

$$
\begin{aligned}
f\bigl((Y+\eta_qX)u\bigr)
&=\bigl[(q+2)+(\eta_q-1)(q-2E_C)\bigr]u\\
&=2(q+2)\left(1-\frac{E_C}{q}\right)u.
\end{aligned}
\tag{9}
$$
Every C degree on $T_{q-1}$ lies between 0 and q−1. Hence $1-E_C/q$ is invertible there. Since v is primitive, (8) and (9) imply $u=0$, and then $v=0$.

This proves (3) at one uniform actual witness. The corresponding combined matrix has full column rank there, so the condition is a nonempty Zariski-open condition. Equivalently, on the independently proved open where (1) holds, a full column minor of $R_G\mu_{L^2J}$ is nonzero. This proves Theorem 1. $\square$

## 2. The actual lowest even block is generically injective

Return to the original pair collision, with $p=q+1$. The actual B coefficient is

$$
H=S_{2,p}(W^p),\qquad
S_{2,p}=\sum_{r=0}^p\frac{(-1)^rL^rf^r}{r!(p+1)_r}.
$$
Its even source is

$$
E=\ker f^3|_{T_{q+1}}
=P_{q+1}\oplus LP_q\oplus L^2P_{q-1}.
\tag{10}
$$
At $q=1$, interpret $P_{q+1}=0$; the decomposition remains valid.

For $\phi\in E$, retain the exact product rows

$$
a_0(\phi)=H\phi,
\qquad
a_1(\phi)=-\frac12\bigl(Hf\phi+(fH)\phi\bigr),
$$
$$
a_2(\phi)=\frac14\bigl(Hf^2\phi+(fH)(f\phi)+(f^2H)\phi\bigr).
\tag{11}
$$
The previous square operator is

$$
\mathcal T_H:E\longrightarrow A\oplus Q\oplus Q\oplus Q,
\quad
\phi\longmapsto\bigl(a_0(\phi),a_1(\phi),R_Ga_2(\phi),HP_Ga_2(\phi)\bigr).
\tag{12}
$$
Define its lowest even third-row block by

$$
\boxed{\mathcal B_H:U\longrightarrow Q,
\qquad \mathcal B_Hu=R_Ga_2(L^2u).}
\tag{13}
$$
**Theorem 2.** The actual $\mathcal B_H$ is generically injective, simultaneously with the earlier G splitting. Its source dimension is

$$
\dim U=\binom{3q}{q-1}-\binom{3q}{q-2}.
\tag{14}
$$
**Proof.** Translate every B weight by the same scalar t. As proved in the coherent-translation calculation, G and J remain unchanged, hence so do $P_G,R_G$. The actual H is quadratic and has leading term

$$
H(w+t)=\kappa_q t^2L^2J+O(t),
\qquad
\kappa_q=\frac{q(q+1)}{(q+2)(q+3)}\ne0.
\tag{15}
$$
For $u\in U$, the exact string identities are

$$
f(L^2u)=2(q+1)Lu,
\qquad f^2(L^2u)=2(q+1)(q+2)u.
$$
The same identities hold with u replaced by J. Substituting these identities into all three terms of (11) gives

$$
a_2(L^2u;w+t)
=\kappa_q(q+1)(2q+3)t^2L^2Ju+O(t).
\tag{16}
$$
Consequently,

$$
\mathcal B_H(w+t)
=\kappa_q(q+1)(2q+3)t^2R_G\mu_{L^2J}|_U+O(t).
\tag{17}
$$
Choose the actual C/D witness from Theorem 1. The leading map in (17) is injective, so one of its full column minors is nonzero. The corresponding minor of $\mathcal B_H(w+t)$ is a nonzero polynomial in t. Therefore $\mathcal B_H$ is injective at a member of this same-weight family, and generically in the full actual weight space.

No independent variation of H, G or J is made. No multiplication-by-f derivation rule is used: both terms involving the lowering of H in (11) are retained in (16). $\square$

## 3. A smaller actual square map

Write

$$
E_0=P_{q+1}\oplus LP_q,
\qquad E=E_0\oplus L^2U.
$$
On the nonempty open from Theorem 2, choose a rational left inverse

$$
\ell_H:Q\longrightarrow U,
\qquad \ell_H\mathcal B_H=\mathrm{id}_U.
\tag{18}
$$
This choice requires no new rank assumption. For example, fix real orthonormal bases of U and Q and take

$$
\ell_H=(\mathcal B_H^{\mathsf T}\mathcal B_H)^{-1}\mathcal B_H^{\mathsf T}.
\tag{19}
$$
This is rational on a nonempty open: the real witness above, followed by a generic real translation t, makes $\mathcal B_H$ injective, so its real Gram matrix in (19) is positive definite. Complex bilinear positivity is not assumed. A nonzero full column minor gives an alternative rational left inverse on its own minor open.

Set

$$
\Pi_H=\mathrm{id}_Q-\mathcal B_H\ell_H,
\qquad K_H=\ker\ell_H,
$$
so $\Pi_H$ projects Q onto $K_H$ along $\operatorname{im}\mathcal B_H$, and

$$
\dim K_H=\dim A=\binom{3q}{q-2}.
\tag{20}
$$
Define the actual source correction

$$
\boxed{\iota_H(u)=u-L^2\ell_HR_Ga_2(u),\qquad u\in E_0.}
\tag{21}
$$
The new reduced operator is

$$
\boxed{
\begin{aligned}
\mathcal S_H:E_0&\longrightarrow A\oplus Q\oplus K_H\oplus Q,\\
u&\longmapsto\bigl(
 a_0(\iota_Hu),\ a_1(\iota_Hu),
 \Pi_HR_Ga_2(u),\ HP_Ga_2(\iota_Hu)
\bigr).
\end{aligned}}
\tag{22}
$$
All the maps in (22) use the original coefficients at the same actual weights. In particular, the source correction in (21) changes all retained rows; it must not be dropped.

**Theorem 3.** The original $\mathcal T_H$ is equivalent, by invertible rational source and target operations on this nonempty open, to

$$
\boxed{\mathrm{id}_U\oplus\mathcal S_H.}
\tag{23}
$$
The operator $\mathcal S_H$ is square of dimension

$$
\boxed{2\left[\binom{3q}{q-2}+\binom{3q}{q-1}\right].}
\tag{24}
$$
Thus it removes the entire lowest even primitive source, of dimension (14), in addition to the entire odd source already removed in $\mathcal T_H$.

**Proof.** Write $\phi=u+L^2v$, with $u\in E_0$, $v\in U$. Its third row is

$$
R_Ga_2(\phi)=R_Ga_2(u)+\mathcal B_Hv.
$$
Split this target row into its coordinates under $Q\simeq U\oplus K_H$, namely $y\mapsto(\ell_Hy,\Pi_Hy)$, and replace the source coordinate by

$$
v'=v+\ell_HR_Ga_2(u).
$$
The third target row becomes

$$
\bigl(v',\Pi_HR_Ga_2(u)\bigr).
$$
In every other row, subtract its known value on $L^2v'$. The remaining source is exactly $\iota_H(u)$ from (21), so the other retained rows are exactly (22). These invertible operations give (23).

The previous square dimension is

$$
\dim E=\dim A+3\dim Q.
$$
Subtracting $\dim U=\dim Q-\dim A$ gives (24). The codomain in (22) has the same dimension by (20). $\square$

The kernel isomorphism is explicit:

$$
\ker\mathcal S_H\xrightarrow{\sim}\ker\mathcal T_H,
\qquad u\longmapsto\iota_H(u).
\tag{25}
$$
There is likewise a cokernel isomorphism from the row operations. The exact defect identities previously established for $\mathcal T_H$ therefore hold with $\mathcal S_H$ in its place.

Under the inherited double-collision determinant criterion, the original scalar $c_p$ is nonzero if and only if $\mathcal S_H$ is generically invertible. The construction of $\mathcal S_H$ uses only inverses whose generic existence has been proved separately. Its generic invertibility remains the new residual question.

## 4. Exact raising defects for the actual cluster coefficient

The actual H has its own universal raising relation, even though it is not B-primitive. This gives a useful independent inverse for the pair collision.

For this section, let the original total number of sites be $3p-1$, let a zero-weight cluster have size $a$, and put

$$
1\le a\le2p-1,\qquad n=3p-1-a\ge p,\qquad
H=S_{a,p}(W^p)\in T_n.
$$
Since the original primitive multiplier h satisfies $L_{\mathrm{total}}^ph=0$, extracting the zero-cluster-degree-zero coefficient gives

$$
L^pH=0.
\tag{F1}
$$
**Theorem 4.** Let $0\le c<p$, $\alpha=p-c$, and $D=p+c$. For generic actual B weights,

$$
\ker(L^cH:T_r\to T_{r+D})=L^\alpha T_{r-\alpha}
\qquad(2r+D\le n),
\tag{F2}
$$
$$
\operatorname{im}(L^cH:T_r\to T_{r+D})
=\ker(L^\alpha|_{T_{r+D}})
\qquad(2r+D\ge n).
\tag{F3}
$$
The exact rank is therefore

$$
\begin{cases}
\displaystyle\binom nr-\binom n{r-\alpha},&2r+D\le n,\\[4pt]
\displaystyle\binom n{r+D}-\binom n{p-1-a-r},&2r+D\ge n.
\end{cases}
\tag{F4}
$$
Every multiplication $L^cH^k$, with $k\ge2$ and $c\ge0$, has generic ambient maximal rank in all degrees. All these assertions hold on one nonempty open. Negative grades and out-of-range binomial coefficients mean zero.

**Proof.** Use the actual witness from the cluster-coefficient theorem: a p-site cluster C inside B has weight one, and the remaining $n-p$ sites D have weight zero. Up to the known nonzero actual scalar,

$$
H=\sum_{u=0}^p(-1)^u h_u(1^p)L_C^uL_D^{p-u}.
$$
The coefficient prefix of $L^cH^k$, through C-degree p, is consequently

$$
(-1)^u h_u(1^{kp-c}).
\tag{F5}
$$
For the first power, its positive parameter is $\alpha$. On a separate primitive type $(i,j)$, set

$$
A_0=p-2i,\quad B_0=n-p-2j,\quad t=r-i-j,
\quad \ell=\min(A_0,t)+1.
$$
In the injection range $2r+D\le n$, the source B-bound is inactive. The feasible target interval starts at $d=\max(0,D+t-B_0)$ and contains $\ell$ consecutive positions, by the same interval inequalities as in the forced-kernel proof. The first s rows and columns, for $s\le\min(\ell,\alpha)$, have nonzero determinant

$$
\det[h_{d+u-v}(1^\alpha)]_{u,v=0}^{s-1}
=s_{(d^s)}(1^\alpha)>0.
$$
Equation (F1) supplies the universal kernel $L^\alpha T_{r-\alpha}$. Its dimension on this type is

$$
\beta=\max\{0,\min(A_0,t-\alpha)+1\}.
$$
When $t\le A_0$, one has $\ell-\beta=\min(\ell,\alpha)$. When $t\ge A_0$, the injection inequality becomes

$$
2t\le A_0+\alpha-1-a-2j,
$$
so $t\le\alpha-1-a-2j$, $\beta=0$, and $\ell\le\alpha$. Thus the nonzero minor reaches the universal rank bound in every type. This proves (F2). Frobenius transposition proves (F3); the transposed lower kernel has grade $n-r-2p=p-1-a-r$, giving (F4).

For $k\ge2$, only $kp+c\le n$ matters. It implies $c\le p-2$, hence $kp-c\ge p+2$, whereas every source block has $\ell\le p+1$. The full feasible Schur minor with the parameter $kp-c$ in (F5) is nonzero. Frobenius transposition handles the other half. A single witness works for all the finitely many nonzero maps, proving the simultaneous open assertion. $\square$

In particular, for $1\le a\le p$, the balanced map

$$
\boxed{L^{a-1}H:T_{p-a}\longrightarrow T_{2p-1}}
\tag{F6}
$$
is generically an isomorphism: here $\alpha=p-a+1$ is one greater than the source degree, and source and target dimensions coincide. No conclusion about a primitive restriction is taken from this ambient isomorphism.

## 5. Two additional actual complementary inverses

The same translation also gives two useful generic statements, independently of the unresolved odd restriction $H:P_q\to Q$.

First,

$$
\boxed{LH:T_{q-1}\longrightarrow T_{2q+1}\text{ is generically an isomorphism}.}
\tag{26}
$$
For $q\ge2$, use the forced-kernel theorem on $J=\pi_{q-1}W^{q-1}$, in dimension $3q$, with a raising factor $L^3$. Its parameter is $M=q+3$, so the residual exponent is $M-3=q$. At source degree $q-1$, the forced lower source is zero; the source and target dimensions agree. Hence $L^3J:T_{q-1}\to Q$ is generically an isomorphism. Equation (15) makes it the nonzero leading coefficient of LH. The leading determinant argument proves (26). For $q=1$, the leading map is a nonzero scalar multiple of $L^3:T_0\to T_3$, so the same conclusion follows directly.

In particular,

$$
T_q=\operatorname{Ann}_q(H)\oplus LT_{q-1},
\qquad
\pi_q:\operatorname{Ann}_q(H)\xrightarrow{\sim}P_q.
\tag{27}
$$
Indeed (26) supplies both ambient surjectivity of H and injectivity on its L-divisible complement. Explicitly, for $v\in P_q$,

$$
v-L(LH)^{-1}Hv\in\operatorname{Ann}_q(H)
$$
is its unique lift in (27). The odd restriction is thus the graph slope $(LH)^{-1}H|_{P_q}$. It is surjective exactly when this slope is surjective, or equivalently when $f:\operatorname{Ann}_q(H)\to T_{q-1}$ is surjective; here $fL:T_{q-1}\to T_{q-1}$ is an isomorphism by the ordinary Lefschetz strings. No surjectivity of this slope is inferred from (27).

Second, the [balanced primitive-form extension](projected-power-balanced-frobenius.md) applies to LJ on $P_q$: its degree is q, and $3q-q=2q$. Thus

$$
\mathcal F_{3q}(LJ\,v v'),\qquad v,v'\in P_q,
$$
is generically nondegenerate. Since

$$
fH(w+t)=2(q+1)\kappa_qt^2LJ+O(t),
$$
the primitive form of the actual fH is also generically nondegenerate. It gives another actual splitting

$$
\boxed{T_{2q}=(fH)P_q\oplus fT_{2q+1}.}
\tag{28}
$$
At $q=1$, the leading primitive form is the ordinary nondegenerate Lefschetz pairing with L. This second inverse is auxiliary; it is not substituted for the original G inverse in (22).

## 6. Exact remaining boundary

The new injective block is the actual $R_Ga_2$ on $L^2P_{q-1}$, not a freely chosen block of the same size. Its nonvanishing follows from a same-weight consecutive-primitive identity and coherent translation, with all Boolean lowering corrections retained.

After the new elimination, the entire remaining source is

$$
P_{q+1}\oplus LP_q.
$$
The unknown square map on this source is explicitly (22); its dimension is (24). Neither the primitive degree-q summand nor the highest degree-(q+1) primitive summand has been independently eliminated. Their coupling through the actual correction (21), the moving quotient $K_H$, and the common coefficients H,G remains to be controlled.

The special witness used to prove the new block's injectivity has repeated C/D weights. It certifies that particular block uniformly, and is not claimed to make the full critical determinant nonzero. No new complete RC range is claimed.


## Tenth-batch continuation

The [full consecutive decomposition](projected-power-consecutive-decomposition.md) strengthens Theorem 1 to a joint direct sum of all lower projected-power primitive images for $N\ge3q$, and supplies an explicit complete quotient coordinate system. In the collision it permits a residual complement fixed along common translation, with the source corrections above unchanged. The [actual three-cluster normal](projected-power-three-cluster-normal.md) separately computes the whole $H=\sigma_qLG$ kernel and its complete first-normal rank, retaining $\partial G$; a nonzero bare highest sector requires a corrected second normal.
