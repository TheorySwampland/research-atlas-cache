# A global inertia bound from the BFSS Jordan defect

## Result

Let $y=(y_1,\ldots,y_9)$ be any tuple of traceless Hermitian $N\times N$ matrices. Write

$$
 d=N^2-1,\qquad Y_i=\sqrt N\,y_i,\qquad
 r^2=\sum_i\operatorname{tr}_N(Y_i^2)=|y|^2,
 \qquad \operatorname{tr}_N=N^{-1}\operatorname{Tr}.
$$

Define the spatial Gram matrix, matrix-radius defect, and full Jordan defect by

$$
 G_{ij}=\operatorname{tr}_N(Y_iY_j),\qquad
 Q=\sum_iY_i^2-r^2I,\qquad F=\|Q\|_{2,N},
$$
$$
 B_{ij}=\frac{Y_iY_j+Y_jY_i}{2}-G_{ij}I,\qquad
 J_N(y)=\sum_{i,j=1}^9\|B_{ij}\|_{2,N}^2.
 \tag{1}
$$

Here $\|A\|_{2,N}^2=\operatorname{tr}_N(A^*A)$. Every $B_{ij}$ is Hermitian and traceless. The scalar $J_N$ is invariant under gauge conjugation and spatial $O(9)$, and is homogeneous of degree four in $y$.

The complete normalized color inertia gap is

$$
 g_N(y)=
 \inf_{\substack{A=A^*,\ \operatorname{Tr}A=0\\
                   \|A\|_{\mathrm{HS}}=1}}
 \sum_i\|[Y_i,A]\|_{\mathrm{HS}}^2
 =
 \lambda_{\min}\!\left(
 N\Lambda_y\big|_{\mathrm{traceless}}\right).
 \tag{2}
$$

The new cap-free, all-radius matrix inequality is

$$
 \boxed{
 g_N(y)\le
 172288\,\frac{N^2}{N^2-512}\sqrt{J_N(y)},
 \qquad N\ge23.
 }
 \tag{3}
$$

In particular, with the fixed constant $C_{\mathrm J}=2^{19}$,

$$
 \boxed{\qquad
 g_N(y)\le C_{\mathrm J}\sqrt{J_N(y)},
 \qquad N\ge32.
 \qquad}
 \tag{4}
$$

No matrix cap, positive Gram eigenvalue, irreducibility premise, small-defect assumption, or regularity of a moving eigenspace is needed. Every traceless color direction, including a true commutant kernel, remains in (2).

The defect in (1) is directly related to the original BFSS quartic potential:

$$
 \boxed{
 J_N(y)=r^4+F^2-\operatorname{Tr}_{\mathbb R^9}(G^2)
                -\frac{N^2}{d}U_N(y).
 }
 \tag{5}
$$

Consequently every tuple at rank $N\ge32$ obeys the strict nonsaturation bound

$$
 \boxed{
 \frac{N^2}{d}U_N(y)
 \le r^4+F^2-\operatorname{Tr}(G^2)
       -2^{-38}g_N(y)^2.
 }
 \tag{6}
$$

In a region $g_N\ge g_*>0$, the last term is a rank-uniform positive deficit from the Clifford/Jordan upper ceiling. This is an upper bound for the quartic potential, not positive potential coercivity. It supplies a quantitative necessary matrix condition for the surviving good-inertia current.

## Native normalization and the exact potential identity

The accepted original normalization is

$$
 L_N=-d^{-2}\Delta+2U_N+2\Phi_N\ge0,
 \qquad
 U_N(y)=\frac d{2N}
       \sum_{i<j}\|[y_i,y_j]\|_{\mathrm{HS}}^2.
 \tag{7}
$$

It is recorded in the pinned [actual heat/source bridge](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-actual-heat-source-bridge.md) and [irreducible-fiber inertia calculation](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-irreducible-fiber-inertia.md). All source-unit references remain pinned to commit 104716666422a5bb310d009b335baf713fea58a5 and read-only.

Set

$$
 S=\sum_iY_i^2,\qquad
 K=\sum_{i<j}\|[Y_i,Y_j]\|_{2,N}^2.
$$

The dilation $Y_i=\sqrt N\,y_i$ gives exactly

$$
 U_N=\frac d{2N^2}K.
 \tag{8}
$$

Cyclic tracing yields

$$
 K=\operatorname{tr}_N(S^2)
       -\sum_{i,j}\operatorname{tr}_N(Y_iY_jY_iY_j).
$$

For the symmetric products,

$$
 \sum_{i,j}
 \left\|\frac{Y_iY_j+Y_jY_i}{2}\right\|_{2,N}^2
 =\operatorname{tr}_N(S^2)-\frac K2.
$$

Subtracting their scalar traces therefore gives

$$
 J_N=\operatorname{tr}_N(S^2)-\frac K2-\sum_{i,j}G_{ij}^2.
$$

Since $\operatorname{tr}_N(S^2)=r^4+F^2$, (8) proves (5). In addition,

$$
 F^2=\left\|\sum_iB_{ii}\right\|_{2,N}^2\le9J_N.
 \tag{9}
$$

Thus small Jordan defect in a bounded core already implies small matrix-radius defect; the new contribution is the global comparison with full inertia and the exact quartic identity, rather than an unrelated additional thin-set exclusion.

## Gram coordinates and cap-free sign control

Apply a spatial orthogonal transformation so that the positive semidefinite Gram matrix becomes diagonal:

$$
 G=\operatorname{diag}(\lambda_1,\ldots,\lambda_9),
 \qquad \lambda_1\ge\cdots\ge\lambda_9\ge0.
 \tag{10}
$$

The quantities $J_N$, $g_N$, $r$, $F$, and $U_N$ do not change. Write

$$
 e_{ij}=\|B_{ij}\|_{2,N},\qquad
 J_N=\sum_{i,j}e_{ij}^2,\qquad e_{ij}=e_{ji}.
$$

Fix an arbitrary threshold $\tau>0$. Keep the $k\le9$ active directions with $\lambda_i\ge\tau$, and disregard the rest temporarily. For each active direction set

$$
 a_i=\sqrt{\lambda_i},\qquad Z_i=Y_i/a_i,\qquad
 U_i=\operatorname{sign}(Z_i),\qquad E_i=Y_i-a_iU_i.
 \tag{11}
$$

At a zero eigenvalue choose the sign to be $+1$. Then each $U_i$ is a Hermitian unitary. It need not be traceless; only its unitary conjugation will be used. Functional calculus gives

$$
 \|E_i\|_{2,N}\le\frac{e_{ii}}{\sqrt{\lambda_i}},
 \tag{12}
$$

because $\big||x|-a_i\big|\le |x^2-a_i^2|/a_i$.

The following sign estimate avoids products of an uncontrolled original matrix with an error term:

$$
 \boxed{
 \varepsilon_{ij}:=\|U_iU_j+U_jU_i\|_{2,N}
 \le2\left[
 \frac{e_{ij}}{\sqrt{\lambda_i\lambda_j}}
 +\frac{e_{ii}}{\lambda_i}
 +\frac{e_{jj}}{\lambda_j}
 \right],\qquad i\ne j.
 }
 \tag{13}
$$

To prove it, use the odd, nondecreasing, 1-Lipschitz clipping function

$$
 f(x)=\max\{-1,\min\{1,x\}\}.
$$

For arbitrary Hermitian $A,B$, diagonalizing $A$ gives

$$
 \|\{f(A),B\}\|_{2,N}\le\|\{A,B\}\|_{2,N},
 \tag{14}
$$

since $|f(a)+f(b)|=|f(a)-f(-b)|\le|a+b|$ entry by entry. Applying the same argument in a $B$-eigenbasis gives

$$
 \|\{f(A),f(B)\}\|_{2,N}\le\|\{A,B\}\|_{2,N}.
 \tag{15}
$$

Both clipped matrices are contractions. Moreover,

$$
 \|\operatorname{sign}(Z_i)-f(Z_i)\|_{2,N}
 \le\|Z_i^2-I\|_{2,N}
 =\frac{e_{ii}}{\lambda_i}.
$$

Replacing each clipped contraction in (15) by its sign costs at most twice its normalized HS error. Since $G_{ij}=0$ for $i\ne j$, one has
$\|\{Z_i,Z_j\}\|_{2,N}=2e_{ij}/\sqrt{\lambda_i\lambda_j}$. This proves (13) without an operator-norm hypothesis.

Squaring (13) yields

$$
 \varepsilon_{ij}^2
 \le12\left[
 \frac{e_{ij}^2}{\lambda_i\lambda_j}
 +\frac{e_{ii}^2}{\lambda_i^2}
 +\frac{e_{jj}^2}{\lambda_j^2}
 \right].
 \tag{16}
$$

## The ordered conjugation average

Let $\mathcal H_N$ be the real Hilbert space of Hermitian matrices, with the ordinary HS inner product. Define the orthogonal conjugation involutions and their projections

$$
 \mathcal A_i(X)=U_iXU_i,\qquad
 P_i=\frac{I+\mathcal A_i}{2},\qquad
 P_i^-=\frac{I-\mathcal A_i}{2}.
$$

Use the Gram ordering in (10) and define

$$
 \mathcal E=P_1P_2\cdots P_k.
 \tag{17}
$$

For $k=0$, put $\mathcal E=I$. Each factor is a contraction, preserves the trace and the identity, and maps Hermitian matrices to Hermitian matrices. Thus so does $\mathcal E$.

Its expansion is an average of $2^k$ unitary conjugations, one for each ordered subword $W_a$ of $U_1,\ldots,U_k$. The real operator HS norm satisfies

$$
 \|\mathcal E\|_{\mathrm{HS}(\mathcal H_N)}^2
 =4^{-k}\sum_{a,b}|\operatorname{Tr}(W_a^*W_b)|^2
 \ge\frac{N^2}{2^k}.
 \tag{18}
$$

Here the operator on $\mathcal H_N$ complexifies to the same conjugation operator on $\operatorname{End}_{\mathbb C}(\mathbb C^N)$. A real Hermitian HS orthonormal basis is also a complex HS orthonormal basis of that complexification. Therefore its real operator HS norm equals the usual complex superoperator HS norm. The latter inner product of two conjugations is exactly
$|\operatorname{Tr}(W_a^*W_b)|^2$, and every term is nonnegative. Keeping the $a=b$ terms proves (18).

The identity direction $I/\sqrt N$ is fixed by both $\mathcal E$ and $\mathcal E^*$. Its contribution is exactly one, so

$$
 \|\mathcal E|_{\mathrm{traceless}}\|_{\mathrm{HS}}^2
 =\|\mathcal E\|_{\mathrm{HS}}^2-1
 \ge\frac{N^2}{2^k}-1.
 \tag{19}
$$

No assumption that the average is a projection or that its factors commute has been made.

### Passing a commutator through the ordered factors

Write $D_i(X)=[U_i,X]$. It maps Hermitian matrices into anti-Hermitian matrices; multiplication by $i$ identifies the latter space isometrically with the former. The commutator itself is not asserted to be an isometry. For $j\ne i$, a direct calculation gives

$$
 D_iP_j=P_j^-D_i+R_{ij},\qquad
 R_{ij}=\frac12(D_i\mathcal A_j+\mathcal A_jD_i).
 \tag{20}
$$

With $A_{ij}=U_iU_j+U_jU_i$,

$$
 R_{ij}(X)=\frac12(A_{ij}XU_j-U_jXA_{ij}).
$$

The left/right multiplication identity
$\|L_AR_B\|_{\mathrm{HS}}=\|A\|_{\mathrm{HS}}\|B\|_{\mathrm{HS}}$
therefore implies

$$
 \|R_{ij}\|_{\mathrm{HS}}\le N\varepsilon_{ij}.
 \tag{21}
$$

Every surrounding $P_j$ or $P_j^-$ has operator norm at most one. Also $D_iP_i=0$ exactly. Passing $D_i$ successively through only the earlier factors $P_1,\ldots,P_{i-1}$ in (17) thus gives

$$
 \|D_i\mathcal E\|_{\mathrm{HS}}
 \le N\sum_{j<i}\varepsilon_{ij}.
 \tag{22}
$$

This ordering is essential. Only indices $j<i$, with
$\lambda_j\ge\lambda_i$, enter the weighted error. It avoids a second inverse power of the smallest active Gram eigenvalue.

By (16), for $j<i$,

$$
 \lambda_i\varepsilon_{ij}^2
 \le\frac{12}{\tau}
       (e_{ij}^2+e_{ii}^2+e_{jj}^2).
 \tag{23}
$$

Each diagonal error appears at most $k-1$ times in the pair sum. The off-diagonal pair sum is at most $J_N/2$. Hence, for $k\ge2$,

$$
 \sum_{i=1}^k\lambda_i\sum_{j<i}\varepsilon_{ij}^2
 \le\frac{12(k-1)}{\tau}J_N.
 \tag{24}
$$

It vanishes for $k\le1$. Cauchy--Schwarz in (22) now yields

$$
 \sum_{i=1}^k\lambda_i
       \|D_i\mathcal E\|_{\mathrm{HS}}^2
 \le\frac{12N^2(k-1)^2}{\tau}J_N
 \qquad(k\ge1).
 \tag{25}
$$

## Inertia numerator and optimization

For any Hermitian matrix $A$,

$$
 \|\operatorname{ad}_A\|_{\mathrm{HS}}^2
 =2N\operatorname{Tr}(A^2)-2(\operatorname{Tr}A)^2
 \le2N^2\|A\|_{2,N}^2.
 \tag{26}
$$

Using $Y_i=a_iU_i+E_i$, (12), (25), contraction of $\mathcal E$, and the inequality
$\|A+B\|_{\mathrm{HS}}^2\le2\|A\|_{\mathrm{HS}}^2+2\|B\|_{\mathrm{HS}}^2$, the total active contribution obeys

$$
 \begin{split}
 \sum_{i\le k}
 \|\operatorname{ad}_{Y_i}\mathcal E\|_{\mathrm{HS}}^2
 &\le
 2\sum_{i\le k}\lambda_i\|D_i\mathcal E\|_{\mathrm{HS}}^2
 +2\sum_{i\le k}\|\operatorname{ad}_{E_i}\|_{\mathrm{HS}}^2\\
 &\le
 [24(k-1)^2+4]\frac{N^2}{\tau}J_N\\
 &\le1540\,\frac{N^2}{\tau}J_N.
 \end{split}
 \tag{27}
$$

The last uniform bound also covers $k=0$, whose active contribution is zero. The inactive terms satisfy, because their original matrices are traceless and $\lambda_i<\tau$,

$$
 \sum_{i>k}
 \|\operatorname{ad}_{Y_i}\mathcal E\|_{\mathrm{HS}}^2
 \le2N^2\sum_{i>k}\lambda_i
 \le18N^2\tau.
 \tag{28}
$$

On the other hand, the full inertia quadratic form is at least $g_N$ on every traceless Hermitian output of $\mathcal E$. Summing over a real orthonormal basis and using (19) therefore gives

$$
 g_N\left(\frac{N^2}{2^k}-1\right)
 \le
 \sum_{i=1}^9
 \|\operatorname{ad}_{Y_i}\mathcal E\|_{\mathrm{HS}}^2
 \le
 N^2\left(\frac{1540J_N}{\tau}+18\tau\right).
 \tag{29}
$$

The identity basis vector contributes zero to the numerator. This establishes the Rayleigh comparison on the original real traceless color space, rather than only on a larger complex or unphysical space.

When $N^2>512$, replace $2^k$ by $512$. For $J_N>0$, choose $\tau=8\sqrt{J_N}$. Then

$$
 \frac{1540J_N}{\tau}+18\tau
 =\frac{673}{2}\sqrt{J_N},
$$
$$
 g_N\le
 \frac{512N^2}{N^2-512}\frac{673}{2}\sqrt{J_N}
 =172288\frac{N^2}{N^2-512}\sqrt{J_N}.
 \tag{30}
$$

If $J_N=0$, let $\tau\downarrow0$ in (29), which gives $g_N=0$. This proves (3). For $N\ge32$, $N^2-512\ge N^2/2$, so the displayed coefficient is at most $344576<2^{19}$. Equation (4), and then (6), follow.

## Transfer to the actual source and current

The matrix comparison is pointwise and homogeneous. Therefore, for any nonnegative threshold function $\Gamma_N(y)$, any $t>0$, and $N\ge32$,

$$
 \boxed{
 \left\{J_N<
       \left(\frac{t\Gamma_N}{C_{\mathrm J}}\right)^2\right\}
 \subset
 \{g_N<t\Gamma_N\}.
 }
 \tag{31}
$$

This applies both to the already published radius-weighted threshold $\Gamma_N^{\mathrm w}$ and to any separately established endpoint Hardy threshold $\Gamma_N^{\mathrm H}$. It adds no new localization or derivative cost.

For example, retain the published quantities

$$
 \rho(y)=\max\{1,|y|\},\qquad
 \Gamma_N^{\mathrm w}
 =2^{-14}N^{-9/4}\rho^{-3},
$$
$$
 \beta_N=\frac{8(N-1)}{9N-8},\qquad
 \delta_N^{\mathrm w}
 =2^{-20N}+\frac{2\pi^2}{(\log2)^2d^2}.
$$

Define the intrinsic quartic-deficit threshold

$$
 \Delta_N^{\mathrm w}
 =\left(\frac{\Gamma_N^{\mathrm w}}{C_{\mathrm J}}\right)^2
 =2^{-66}N^{-9/2}\rho^{-6}.
 \tag{32}
$$

The existing weighted full-inertia theorem and (31) immediately imply, on the original physical form domain and for $0<t\le1$,

$$
 \boxed{
 \|\rho\,\mathbf1_{\{J_N<t\Delta_N^{\mathrm w}\}}u\|^2
 \le t^{\beta_N/2}
       \bigl(8q_{L_N}[u]+\delta_N^{\mathrm w}\|u\|^2\bigr),
 \qquad N\ge32.
 }
 \tag{33}
$$

Layer cake gives, for $0<p<\beta_N/2$,

$$
 \int\rho^2
 \left[\left(\frac{\Delta_N^{\mathrm w}}{J_N}\right)^p-1\right]_+
 |u|^2
 \le
 \frac{p}{\beta_N/2-p}
 \bigl(8q_{L_N}[u]+\delta_N^{\mathrm w}\|u\|^2\bigr).
 \tag{34}
$$

Singular multipliers are defined by monotone truncation. At $p=1/4$, the factor is at most $19/13$, exactly as for the previous inverse-inertia half-power.

For the original hard-current application, let

$$
 Z_N^{\mathrm J}
 =\mathbf1_{\{J_N<\Delta_N^{\mathrm w}\}}
       \left(\frac{\Delta_N^{\mathrm w}}{J_N}\right)^{1/4}.
$$

Equation (4) gives the pointwise domination

$$
 0\le Z_N^{\mathrm J}
 \le
 \mathbf1_{\{g_N<\Gamma_N^{\mathrm w}\}}
       \left(\frac{\Gamma_N^{\mathrm w}}{g_N}\right)^{1/2}
 =Z_N^{\mathrm g}.
 \tag{35}
$$

The already proved all-radius positive curvature majorant therefore also holds with $Z_N^{\mathrm J}$:

$$
 Z_n^{\mathrm J}|M_{n,\alpha}|
 \preceq
 \frac{512}{13}n^{-2/3}H_n+Cn^{-7/3}I,
 \qquad n\ge32.
 \tag{36}
$$

This is a direct application of a positive scalar domination; no differentiation of the Jordan-defect mask is used. It includes the preceding large-child current theorem as a corollary. The stronger parent-rank-adaptive application below treats every nonabelian child, using the new companion theorem.

### The Hardy endpoint and adaptive gate

Write $\sigma(y)=\sqrt{1+|y|^2}$. The companion [Hardy result](endpoint-hardy.md) establishes the finite scalar geometric constant

$$
 \kappa_n=
 \sup_{0\ne v\in C_c^\infty(\mathbb R^{9d_n})}
 \frac{\int g_n^{-1}|v|^2}{\int|\nabla v|^2}
 \in(0,\infty),
 \qquad d_n=n^2-1,\quad h_n=d_n^{-1}.
$$

Its capped intrinsic threshold is

$$
 \Gamma_n^{\mathrm H}
 =\min\left\{\frac{h_n^4}{\kappa_n},
                  2^{-14}n^{-9/4}\right\}\sigma^{-3}.
 \tag{37}
$$

The geometric constant is finite at each rank, but no rank-uniform or polynomial estimate for it is claimed. The pointwise matrix inequality (4) gives

$$
 \sigma^{-1}J_N^{-1/2}
 \le C_{\mathrm J}\sigma^{-1}g_N^{-1}.
 \tag{38}
$$

Equivalently, a calibrated source weight satisfies
$\Gamma_N^{\mathrm H}/(C_{\mathrm J}\sqrt{J_N})
 \le\Gamma_N^{\mathrm H}/g_N$.
The endpoint constant is simply multiplied by $C_{\mathrm J}$; no new Hardy proof is being claimed here. In particular the actual source normalization obeys

$$
 \int \sigma^2
 \frac{\Gamma_n^{\mathrm H}}{C_{\mathrm J}\sqrt{J_n}}|u|^2
 \le
 h_n^2q_{L_n}[u]
 +\left(8\sqrt2h_n^2+\frac{h_n^4}{2}\right)\|u\|^2,
 \qquad n\ge32.
 \tag{39}
$$

For a parent rank $N$, choose the evaluated fifth-power profile

$$
 m_N=\lceil N^{2/3}\rceil,\qquad
 \lambda_{N,n}=\min\{1,(n/m_N)^5\},\qquad
 t_{N,n}=\lambda_{N,n}^{1/\beta_n}.
$$

The companion [all-rank current theorem](adaptive-current.md) permits the combined gate

$$
 \Theta_{N,n}(y)
 =\max\{t_{N,n}\Gamma_n^{\mathrm w}(y),
                  \lambda_{N,n}\Gamma_n^{\mathrm H}(y)\},
 \qquad n\ge2.
 \tag{40}
$$

One may omit the second entry if only the explicit polynomial threshold is desired. Retain the original compact projections $C_a=1-P_{n_a,\tau_a}$, complete forced source, $\tau_a=N^{-3}$, and source floor $r_N=O(N^{-13/4})$. The adaptive theorem gives relative bad-current cost $O_{A,B}(N^{-13/18})$ and a direct-sum Gram loss $O_{A,B}(N^{-7/3})=o(h_N)$. It includes every child rank $n\ge2$, every radius, all spectator spaces, and the same source cross columns.

By (31), for each child with $n\ge32$,

$$
 \left\{
 J_n<\left(\frac{\Theta_{N,n}}{C_{\mathrm J}}\right)^2
 \right\}
 \subset\{g_n<\Theta_{N,n}\}.
 \tag{41}
$$

The Jordan-defect part of the current and its corresponding direct-sum Gram are therefore bounded by those same quantities. No extra source payment is added. More significantly, every already retained good-inertia summand at $n\ge32$ necessarily satisfies the explicit quartic ceiling

$$
 \boxed{
 \frac{n^2}{n^2-1}U_n
 \le r_n^4+F_n^2-\operatorname{Tr}(G_n^2)
       -\left(\frac{\Theta_{N,n}}{C_{\mathrm J}}\right)^2.
 }
 \tag{42}
$$

The child ranks $2\le n\le31$ retain their inertia gate only; rank-one curvature is zero. Conditional on the inherited canonical reduction of an exact point-spectrum witness, the surviving leading current remains $q/3+o(q)$. This is a termwise current restriction, not replacement of the coefficient by a simultaneous sharp product of all child masks.

For clarity, the evaluated exponents follow from the existing envelope bounds. The relative current is
$O(N^{-1/2}m_N^{-2/3}+N^{3/2}m_N^{-10/3})$, whose two powers are $-17/18$ and $-13/18$. The direct-sum Gram is
$O(N^{-1}m_N^{-7/3}+Nm_N^{-5})$, whose powers are $-23/9$ and $-7/3$. The source and projection identities proving these envelope bounds remain the companion theorem's inputs.

## Finite-rank exception and remaining boundary

An onset is unavoidable. At $N=16$, take the standard nine Hermitian Clifford generators $\gamma_i$ on $(\mathbb C^2)^{\otimes4}$, with

$$
 \{\gamma_i,\gamma_j\}=2\delta_{ij}I,\qquad
 Y_i=(r/3)\gamma_i.
$$

They are traceless, have scalar common commutant, and satisfy $J_{16}=0$. The conjugation operators by the nine generators commute and have product equal to the identity. Their nontrivial character sectors have at least two negative signs, attained by a grade-two Clifford monomial. Consequently

$$
 g_{16}=\frac{8r^2}{9}>0\qquad(r>0).
$$

Thus no theorem $g_N\le C\sqrt{J_N}$ can hold at every rank. The proof above uses only the explicit dimensional inequality $N^2>2^9$, with the uniform constant simplified at $N\ge32$.

The joint quadratic relations in (1) are not independent random target constraints. There are only $9d$ real input coordinates, whereas their forty-five symmetric matrix outputs are highly dependent. The proof exploits their Clifford algebra structure and the full inertia instead of multiplying unrelated small-ball estimates.

The result does not prove positive potential coercivity, control a derivative of the inertia or Jordan masks, or close the good-inertia current. It gives a rank-uniform, cap-free quantitative obstruction to saturation of the actual quartic/Jordan ceiling, together with its exact original-source and current consequences. The finite-mass positive point-spectrum problem remains unresolved.

