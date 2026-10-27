# Highest evaluation defects beyond the complete stable band

Date: 2026-10-28 (Asia/Shanghai). Status: proved. This note passes the established stable accretivity through finite-variable evaluation in a larger uniform degree range. It identifies the possible highest-weight kernel with a small, explicit centered evaluation ideal, constructs jointly detected highest spaces, and propagates them to full source strings. The potential one-dimensional kernel in degree $n+1$ is not eliminated.

No finite physical instances or numerical rank certificates are used. The stable accretivity theorem is reused without rechecking it. The new work is the actual stable translation identity, the structure of the highest part of the evaluation ideal, and its application to finite-variable kernel bounds and explicit Hall-test spaces.

## 1. The established positive lift and a uniform range

Put $n=p-1$, $D=n(n+1)$, and retain

$$
V=\mathbb C[X_1,\ldots,X_{n+1}]^{S_{n+1}}_{\deg_{X_i}\le n}.
$$

Identify its degree-$d$ part $V_d$ with the stable Schur span indexed by $\lambda\subseteq(n^{n+1})$. On $\Lambda=\mathbb C[p_1,p_2,\ldots]$, the actual stable lift is

$$
\mathcal T_n=\sum_{r=0}^n\binom{2n}{r}^{-1}M_{E_r}D_r,
\qquad E_r=e_r[2X],\qquad D_rF=[x^r]F[X+x].
\tag{1}
$$

For $F\in V$,

$$
\Psi_pF=\operatorname{ev}_n(\mathcal T_nF).
\tag{2}
$$

The [full stable accretivity theorem](projected-power-stable-accretivity.md) uses the positive Fock norm

$$
\langle p_\lambda,p_\mu\rangle_{1/2}
=\delta_{\lambda\mu}2^{-\ell(\lambda)}z_\lambda
$$

and proves

$$
\operatorname{Re}\langle F,\mathcal T_nF\rangle_{1/2}
\ge(1-B_{n,d})\|F\|_{1/2}^2,
\qquad
B_{n,d}=\sum_{r=2}^{\min(n,d)}
\frac{r+1-\binom2r}{2}\,
\frac{\binom dr}{\binom{2n}{r}}
\quad(F\in\Lambda_d).
\tag{3}
$$

In particular, $\mathcal T_n$ is invertible on every $\Lambda_d$ with $d\le n+1$. The prior theorem also proves, for $t=d/(2n)<1$,

$$
B_{n,d}\le\frac12\left((1-t)^{-2}-(1+t)^2\right).
\tag{4}
$$

For a convenient rational range, define

$$
\boxed{b_n=\max\left\{n+1,\left\lfloor\frac{29n}{28}\right\rfloor\right\},
\qquad n\ge2.}
\tag{5}
$$

If $d\le29n/28$, then $t\le29/56$, and the right side of (4) is at most

$$
1-\delta_0,\qquad
\delta_0
=1-\frac12\left(\frac{56^2}{27^2}-\frac{85^2}{56^2}\right)
=\frac{4817}{4572288}>0.
\tag{6}
$$

Together with the already proved $d=n+1$ case, this gives

$$
\boxed{\mathcal T_n:\Lambda_d\longrightarrow\Lambda_d
\text{ is strictly accretive and invertible for }d\le b_n.}
\tag{7}
$$

The range satisfies $b_n\le2n+1$ and $b_n\le D/2$ for $n\ge2$. For $n=2$, the latter endpoint is $n+1=D/2$; for $n\ge3$, both numbers in (5) are at most $D/2$. The new range includes $n+2$ whenever $n\ge56$.

One may instead use any larger degree cutoff for which the exact loss (3) is less than one. The arguments below only require accretivity and $d\le2n+1$. The rational constant in (5) makes the resulting theorem unconditional and explicit; it is not an assertion of a sharp cutoff.

## 2. Stable translation covariance before evaluation

For a formal dimension $a$, put

$$
\mathsf e_a
=a\partial_{p_1}
+\sum_{k\ge2}k p_{k-1}\partial_{p_k}.
\tag{8}
$$

On $a$ ordinary variables this is total differentiation. In the stable formulas, $p_0=a$.

The appended-variable identity gives

$$
D_r\mathsf e_{n+1}F
=\mathsf e_nD_rF+(r+1)D_{r+1}F.
\tag{9}
$$

The normalized actual moments $\mu_r=E_r/\binom{2n}{r}$ satisfy

$$
\mathsf e_n\mu_r=r\mu_{r-1}.
\tag{10}
$$

Summing (9)–(10) in the actual finite sum (1) yields the precise boundary identity

$$
\boxed{
\mathsf e_n\mathcal T_nF-\mathcal T_n\mathsf e_{n+1}F
=-(n+1)\mu_nD_{n+1}F.}
\tag{11}
$$

Every admissible source has stable separate degree at most $n$, hence $D_{n+1}F=0$. Therefore the actual source satisfies the stronger, pre-evaluation identity

$$
\boxed{\mathsf e_n\mathcal T_nF
=\mathcal T_n\mathsf e_{n+1}F
\qquad(F\in V).}
\tag{12}
$$

This is useful beyond finite derivative covariance: a highest admissible source has a highest stable output. It would be incorrect to apply (12) without its separate-degree condition; (11) displays the missing term in that case.

Write

$$
H_d=\ker(\mathsf e_{n+1}:V_d\to V_{d-1}),
\qquad I_n=\ker\operatorname{ev}_n,
\qquad J_n=I_n\cap\ker\mathsf e_n.
\tag{13}
$$

If $F\in H_d$ is an actual kernel vector, then

$$
\mathcal T_nF\in (J_n)_d.
\tag{14}
$$

This replaces the larger ambient evaluation ideal $I_n$ by its highest part.

## 3. The centered evaluation ideal has an explicit basis

Let $\tau_t$ denote stable translation with formal dimension $n$:

$$
\tau_t(p_k)=\sum_{j=0}^k\binom kj t^{k-j}p_j,
\qquad p_0=n.
$$

Define centered elementary coordinates

$$
c_j=\tau_{-p_1/n}(e_j),\qquad j\ge2.
\tag{15}
$$

Since $c_j=e_j+$ a polynomial in $p_1,e_2,\ldots,e_{j-1}$, the change of coordinates is triangular, and

$$
\Lambda=\mathbb C[p_1,c_2,c_3,\ldots],
\qquad
\mathsf e_n=n\partial_{p_1}
\quad\text{in these coordinates}.
\tag{16}
$$

In particular

$$
\ker\mathsf e_n=\mathbb C[c_2,c_3,\ldots].
\tag{17}
$$

After evaluation in $n$ variables, the coordinates $p_1,c_2,\ldots,c_n$ are algebraically independent: they are a triangular change of the elementary generators $e_1,\ldots,e_n$. Every $c_j$ with $j>n$ evaluates to zero, since it is an elementary polynomial of degree $j$ in the centered $n$-variable alphabet. Thus

$$
\boxed{
I_n=(c_{n+1},c_{n+2},\ldots)
\subset\mathbb C[p_1,c_2,c_3,\ldots],}
\tag{18}
$$

and

$$
\boxed{
J_n=(c_{n+1},c_{n+2},\ldots)
\subset\mathbb C[c_2,c_3,\ldots].}
\tag{19}
$$

These are two descriptions in different coefficient rings. They imply the exact graded vector-space decomposition

$$
I_n=\mathbb C[p_1]\otimes J_n.
\tag{20}
$$

For $n+1\le d\le2n+1$, a monomial in $(J_n)_d$ has exactly one factor of degree at least $n+1$, since two such factors would have degree at least $2n+2$. Put $t=d-n-1$. A basis is indexed by ordinary partitions $\nu\vdash t$:

$$
\boxed{
j_\nu=c_{n+1+m_1(\nu)}
\prod_{a\ge2}c_a^{m_a(\nu)}.}
\tag{21}
$$

Indeed, the number $m_1(\nu)$ is absorbed into the degree of the unique large factor. All other parts are at most $t\le n$, so this representation is unambiguous.

If $\operatorname{part}(t)$ is the partition function, set it to zero for $t<0$, and put $S(t)=\sum_{a=0}^t\operatorname{part}(a)$, also zero for $t<0$. Then

$$
\boxed{
\dim(J_n)_d=\operatorname{part}(d-n-1),
\qquad
\dim(I_n)_d=S(d-n-1)
\quad(d\le2n+1).}
\tag{22}
$$

The second formula follows either from (20) or from the Schur basis of the evaluation ideal. In the first new degree, $c_{n+1}=e_{n+1}$, because $\mathsf e_ne_{n+1}=0$; hence (21) recovers the previous single exceptional vector exactly.

## 4. Actual highest-kernel bounds and explicit detected spaces

Fix $d\le b_n$. The invertibility in (7), equation (14), and (22) give

$$
\boxed{
\dim(\ker\Psi_p\cap H_d)
\le\operatorname{part}(d-n-1).}
\tag{23}
$$

This is zero for $d\le n$. For $d=n+k$, $k\ge1$, it bounds the highest kernel by $\operatorname{part}(k-1)$, while the corresponding whole-degree kernel bound is

$$
\boxed{\dim(\ker\Psi_p\cap V_{n+k})\le S(k-1).}
\tag{24}
$$

The actual possible highest kernels have the exact reduced description

$$
\boxed{
\ker\Psi_p\cap H_d
=V_d\cap \mathcal T_{n,d}^{-1}\bigl((J_n)_d\bigr).}
\tag{25}
$$

Here $\mathcal T_{n,d}$ is the restriction to $\Lambda_d$. The forward inclusion was proved above. For the reverse, an admissible $F$ with $\mathcal T_nF\in J_n$ satisfies

$$
0=\mathsf e_n\mathcal T_nF
=\mathcal T_n\mathsf e_{n+1}F.
$$

The lift is invertible in degree $d-1$, so $\mathsf e_{n+1}F=0$. Its stable output also lies in $I_n$, giving the actual kernel. Thus (25) tests the original highest space by preimages of the explicit $\operatorname{part}(d-n-1)$ basis vectors (21), with the original source rectangle still imposed.

There is also an explicit detected highest space requiring no unknown kernel complement. Let $\sigma_a(p_k)=ap_k$ and use the Hall inner product. The established identity

$$
\langle\sigma_{1/2}F,Z\rangle_{\mathrm H}
=\langle F,Z\rangle_{1/2}
\tag{26}
$$

holds for all modes. Define

$$
\boxed{
H'_d=
\left\{F\in H_d:
\langle\sigma_{1/2}F,j_\nu\rangle_{\mathrm H}=0
\text{ for every }\nu\vdash d-n-1\right\}.}
\tag{27}
$$

For $d\le n$, there are no conditions and $H'_d=H_d$.

**Highest Hall-test theorem.** The actual map $\Psi_p$ is injective on $H'_d$, and

$$
\boxed{\dim H'_d\ge
\max\{\dim H_d-\operatorname{part}(d-n-1),0\}.}
\tag{28}
$$

If a nonzero $F\in H'_d$ were killed, its stable output would belong to $J_n$. The conditions (27) would give

$$
0=\langle\sigma_{1/2}F,\mathcal T_nF\rangle_{\mathrm H}
=\langle F,\mathcal T_nF\rangle_{1/2},
$$

contradicting strict accretivity. The dimension estimate is the number of displayed linear conditions. No independence of those conditions is assumed.

Compared with testing the entire evaluation ideal, this uses only $\operatorname{part}(d-n-1)$ constraints, rather than $S(d-n-1)$. The improvement is structural: it uses the actual pre-evaluation translation identity and the highest ideal (19).

## 5. Explicit source multiplicities and full-string detection

For $d\le2n+1$, the partitions excluded from the source rectangle by excessive width and excessive length are disjoint. Indeed, simultaneous conditions $\lambda_1\ge n+1$, $\ell(\lambda)\ge n+2$ require at least $2n+2$ boxes.

The width exclusion has size $S(d-n-1)$, by conjugating the Schur evaluation-ideal count, and the length exclusion has size $S(d-n-2)$. Therefore

$$
\boxed{
v_{n,d}:=\dim V_d
=\operatorname{part}(d)
-S(d-n-1)-S(d-n-2)
\qquad(d\le2n+1).}
\tag{29}
$$

Throughout $d\le b_n\le D/2$, the actual source SL2 decomposition gives $\dim H_d=v_{n,d}-v_{n,d-1}$. In particular, for $d=n+k$, $k\ge1$,

$$
\boxed{
\dim H_{n+k}
=\operatorname{part}(n+k)-\operatorname{part}(n+k-1)
-\operatorname{part}(k-1)-\operatorname{part}(k-2).}
\tag{30}
$$

Define the explicit guaranteed multiplicity

$$
m_{n,d}=
\begin{cases}
\operatorname{part}(d)-\operatorname{part}(d-1),&0\le d\le n,\\[2mm]
\max\{\operatorname{part}(d)-\operatorname{part}(d-1)
-2\operatorname{part}(d-n-1)-\operatorname{part}(d-n-2),0\},
&n<d\le b_n.
\end{cases}
\tag{31}
$$

The highest Hall spaces (27) have dimension at least $m_{n,d}$. Select an $m_{n,d}$-dimensional subspace of each $H'_d$. Their different highest degrees cannot cancel under the degree-preserving map. The established derivative-covariant [string propagation lemma](projected-power-string-injection.md) therefore gives a jointly injected source submodule of dimension at least

$$
\boxed{
R_n^{\mathrm{eval}}
=\sum_{d=0}^{b_n}(D-2d+1)m_{n,d}.}
\tag{32}
$$

Its guaranteed degree-$j$ profile is

$$
\boxed{
r_n^{\mathrm{eval}}(j)
=\sum_{d=0}^{\min\{b_n,j,D-j\}}m_{n,d},
\qquad 0\le j\le D.}
\tag{33}
$$

These are safe joint dimensions. In particular the full previously detected module $U_n$, with

$$
R_n^{(0)}=(D-2n+1)\operatorname{part}(n)
+2\sum_{d=0}^{n-1}\operatorname{part}(d),
$$

is the part of (32) from $d\le n$; it is not counted again. The $d=n+1$ summand reproduces the prior codimension-one highest Hall test. Higher summands are new finite-evaluation consequences of the same positive lift, with the smaller highest-defect count (23).

Other certified highest spaces may be combined by taking a maximum of guaranteed dimensions at each highest degree and selecting a corresponding certified space. No joint independence between unrelated same-degree families is inferred. General high-degree Schur-Q spaces that are not highest spaces still require their previously established degree-lifting rule instead of this string count.

## 6. Remaining first-degree line and limits of the conclusion

At $d=n+1$, formula (25) is exactly

$$
\ker\Psi_p\cap H_{n+1}
=V_{n+1}\cap
\mathbb C\,\mathcal T_{n,n+1}^{-1}e_{n+1}.
\tag{34}
$$

Eliminating this line requires proving that its nonzero stable preimage violates the source rectangle. Accretivity by itself does not prove that: the vector $e_{n+1}$ lies in the finite evaluation kernel, so stable invertibility cannot replace the admissibility test. This note retains (34) as an unresolved exact scalar-line condition.

For higher $d\le b_n$, the same admissibility question is reduced to the explicit small space (21), whose dimension depends on the excess $d-n-1$, rather than the full degree. The new highest detection covers almost all multiplicities in those degrees when the excess is small, but (23) is a bound, not a proof that those kernels vanish.

All statements transfer to the actual projected-power rectangle restriction at every pairwise-distinct ambient-weight configuration by the already proved resultant/evaluation identification. Full rectangle injection, the critical primitive determinant, and RC remain unresolved.

No new external theorem is imported. The algebraic independence, ideal decomposition, basis count, and source-rectangle count are proved above from elementary symmetric-function coordinates. The only reused research inputs are the actual operator formula, the already proved accretivity estimate, and the derivative-covariant source-string lemma.
