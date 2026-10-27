# Full stable-band accretivity of the rectangle operator

Date: 2026-10-28 (Asia/Shanghai). Status: proved. This note advances the actual fixed rectangle map from the previous complete half-band to **every total degree at most $n=p-1$**. It controls the even power sums as well as the odd algebra. At the immediately following degree $n+1$, it gives an explicit codimension-one detected subspace and bounds the entire remaining kernel by one dimension.

The proofs are general in $n$. They do not use finite physical instances, numerical ranks, a positive moment measure, or an unproved Jack diagonalization. The new ingredients are a weighted Fock multiplication estimate and an exact decomposition of the actual operator's Hermitian part.

## 1. Actual stable lift and the positive Fock norm

Retain the stable symmetric-function algebra

$$
\Lambda=\mathbb C[p_1,p_2,\ldots],\qquad \deg p_k=k,
$$

and the actual lift established in [the rectangle note](projected-power-rectangle-operator.md) and [the odd-compression note](projected-power-odd-compression.md):

$$
\mathcal T_n=\sum_{r=0}^{n}\binom{2n}{r}^{-1}M_{E_r}D_r,
\qquad E_r=e_r[2X],\qquad D_r=h_r^\perp.
\tag{1}
$$

Here $D_rF=[x^r]F[X+x]$, and $[2X]$ duplicates an alphabet. If $F$ has stable separate degree at most $n$, then

$$
\Psi_p(\operatorname{ev}_{n+1}F)=\operatorname{ev}_n(\mathcal T_nF).
\tag{2}
$$

Put a positive Hermitian norm on **all** of $\Lambda$, rather than only its odd-power-sum algebra:

$$
\boxed{\langle p_\lambda,p_\mu\rangle_{1/2}
=\delta_{\lambda\mu}\,2^{-\ell(\lambda)}z_\lambda.}
\tag{3}
$$

The first argument is conjugate-linear. Define

$$
\sum_{r\ge0}q_rz^r
=\exp\left(2\sum_{k\ge1}\frac{p_kz^k}{k}\right),
\qquad q_r=h_r[2X].
\tag{4}
$$

Since $M_{p_k}^*=(k/2)\partial_{p_k}$, equation (4) gives

$$
M_{q_r}^*=D_r.
\tag{5}
$$

Let $\omega(p_k)=(-1)^{k-1}p_k$. It is a unitary self-adjoint involution for (3), and

$$
E_r=\omega q_r.
$$

Write

$$
q_r^+=\frac{q_r+\omega q_r}{2},\qquad
q_r^-=\frac{q_r-\omega q_r}{2}.
\tag{6}
$$

These are orthogonal. The minus part contains precisely the power-sum monomials having an odd number of even-indexed factors.

## 2. Exact Hermitian-part identity

For every $F\in\Lambda$, expansion of $M_{q_r^+-q_r^-}(M_{q_r^+}^*+M_{q_r^-}^*)$ gives

$$
\operatorname{Re}\langle F,M_{E_r}D_rF\rangle_{1/2}
=\|M_{q_r^+}^*F\|_{1/2}^2
-\|M_{q_r^-}^*F\|_{1/2}^2.
\tag{7}
$$

The two mixed terms are complex conjugates with opposite signs, so their real parts cancel. Consequently

$$
\boxed{
\operatorname{Re}\langle F,\mathcal T_nF\rangle_{1/2}
=\sum_{r=0}^{n}\binom{2n}{r}^{-1}
\left(\|M_{q_r^+}^*F\|_{1/2}^2
-\|M_{q_r^-}^*F\|_{1/2}^2\right).}
\tag{8}
$$

This is not positivity term by term: even modes create the displayed negative terms. The following estimate bounds their entire contribution.

The generating functions in (4) and the diagonal norm (3) give

$$
\sum_{r\ge0}\|q_r\|_{1/2}^2t^r=(1-t)^{-2},
\qquad
\sum_{r\ge0}\langle q_r,\omega q_r\rangle_{1/2}t^r=(1+t)^2.
$$

For example, these identities follow by multiplying the exponential norms of each independent $p_k$ oscillator. Therefore

$$
\boxed{b_r:=\|q_r^-\|_{1/2}^2
=\frac{r+1-\binom2r}{2}.}
\tag{9}
$$

Thus $b_0=b_1=0$, $b_2=1$, and $b_r=(r+1)/2$ for $r\ge3$. Throughout, a binomial coefficient outside its usual nonnegative range is zero.

## 3. A weighted Fock multiplication estimate

The necessary norm bound must use weighted degree, not the number of power-sum factors.

**Lemma.** If $g\in\Lambda_r$, then on $\Lambda_d$, $d\ge r$,

$$
\boxed{\|M_g^*|_{\Lambda_d}\|^2\le\binom dr\|g\|_{1/2}^2.}
\tag{10}
$$

Equivalently, for $h\in\Lambda_{d-r}$,

$$
\|gh\|_{1/2}^2\le\binom dr\|g\|_{1/2}^2\|h\|_{1/2}^2.
\tag{11}
$$

To prove this, use the orthonormal monomials

$$
u_a=\frac{\prod_k p_k^{a_k}}
{\sqrt{\prod_k a_k!(k/2)^{a_k}}},
\qquad |a|_w=\sum_kka_k.
$$

Their products satisfy

$$
u_au_b=\sqrt{\prod_k\binom{a_k+b_k}{a_k}}\,u_{a+b}.
$$

Write $g=\sum_a g_au_a$, $h=\sum_bh_bu_b$. For fixed $c=a+b$, Cauchy–Schwarz bounds the squared product coefficient by

$$
\left(\sum_{\substack{a\le c\\|a|_w=r}}
\prod_k\binom{c_k}{a_k}\right)
\left(\sum_{\substack{a+b=c\\|a|_w=r}}|g_a|^2|h_b|^2\right).
$$

The first factor is

$$
[t^r]\prod_k(1+t^k)^{c_k}
\le[t^r](1+t)^{\sum_k kc_k}=\binom dr.
$$

The inequality is coefficientwise, because $1+t^k\le(1+t)^k$ coefficientwise. Summing over $c$ proves (11), hence (10). This is also the norm estimate obtained from the weight-$(r,d-r)$ coproduct component; no identification of weighted degree with oscillator count is made.

## 4. Uniform accretivity on the full stable degree band

For $F\in\Lambda_d$, equations (8)–(10), keeping just the positive identity term, give

$$
\boxed{
\operatorname{Re}\langle F,\mathcal T_nF\rangle_{1/2}
\ge(1-B_{n,d})\|F\|_{1/2}^2,
\qquad
B_{n,d}=\sum_{r=2}^{\min(n,d)}b_r\frac{\binom dr}{\binom{2n}{r}}.}
\tag{12}
$$

If $d\le n$, then

$$
\frac{\binom dr}{\binom{2n}{r}}
=\prod_{j=0}^{r-1}\frac{d-j}{2n-j}\le2^{-r}.
$$

By (9),

$$
B_{n,d}\le\sum_{r\ge0}b_r2^{-r}
=\frac12\left((1-1/2)^{-2}-(1+1/2)^2\right)=\frac78.
$$

Hence the actual stable lift satisfies the uniform estimate

$$
\boxed{
\operatorname{Re}\langle F,\mathcal T_nF\rangle_{1/2}
\ge\frac18\|F\|_{1/2}^2
\qquad(F\in\Lambda_d,\ 0\le d\le n).}
\tag{13}
$$

In particular $\mathcal T_n$ is invertible on every such homogeneous degree and

$$
\|\mathcal T_nF\|_{1/2}\ge\tfrac18\|F\|_{1/2}.
\tag{14}
$$

There is a sharper exact finite loss. Elementary beta integration gives, for $0\le d\le M$,

$$
\sum_{r=0}^{d}(r+1)\frac{\binom dr}{\binom Mr}
=\frac{(M+1)(M+2)}{(M-d+1)(M-d+2)}.
$$

For instance, substitute $\binom Mr^{-1}=(M+1)\int_0^1t^r(1-t)^{M-r}\,dt$ and sum the binomial series and its first derivative. Applying this with $M=2n$ gives, for $d\le n$,

$$
B_{n,d}=\frac12\left[
\frac{(2n+1)(2n+2)}{(2n-d+1)(2n-d+2)}
-1-\frac dn-\frac{d(d-1)}{2n(2n-1)}\right].
\tag{15}
$$

In particular

$$
1-B_{n,n}=\frac18+\frac3{n+2}-\frac1{8(2n-1)}>\frac18.
\tag{16}
$$

The simple constant $1/8$ in (13) is retained for a uniform statement.

More generally, if $d<2n$, putting $t=d/(2n)$ gives

$$
B_{n,d}\le\frac12\left((1-t)^{-2}-(1+t)^2\right).
\tag{17}
$$

It is enough for the right side to be less than one. Its threshold in $0<t<1$ is the unique root of $t^4-4t+2=0$. This is a stable-operator bound; finite-variable evaluation beyond degree $n$ still requires a separate test.

## 5. Full actual injection through degree $n$, with complete strings

For $d\le n$, all degree-$d$ symmetric functions have stable separate degree at most $n$, and both evaluations in (2) are faithful. Therefore (13) proves

$$
\boxed{\Psi_p|_{V_d}\text{ is injective for every }0\le d\le n=p-1,}
\tag{18}
$$

where $V$ is the original $(n+1)$-variable source with separate degree at most $n$. This is the whole degree component, including arbitrary mixtures of even and odd power-sum monomials. It strictly extends the prior complete band $d\le\lceil(n+1)/2\rceil$ whenever that band is smaller than $n$.

Put $D=n(n+1)$ and retain the actual source SL2 operators from [the string note](projected-power-string-injection.md). Let $H_d=\ker(e:V_d\to V_{d-1})$. The established derivative covariance $e_Y\Psi_p=\Psi_pe$ and the string propagation lemma imply that the canonical source submodule $U_n$ generated by **all** $H_d$, $0\le d\le n$, is jointly injected.

If $\operatorname{part}(d)$ counts partitions and $\operatorname{part}(-1)=0$, then

$$
\boxed{
\dim U_n=(D-2n+1)\operatorname{part}(n)
+2\sum_{d=0}^{n-1}\operatorname{part}(d),}
\tag{19}
$$

and its degree-$j$ profile is

$$
\boxed{\dim(U_n\cap V_j)
=\operatorname{part}(\min\{n,j,D-j\}).}
\tag{20}
$$

Thus the reflected full band is detected as well:

$$
\boxed{\Psi_p|_{V_j}\text{ injective if }j\le n\text{ or }j\ge D-n.}
\tag{21}
$$

A nonzero kernel still must contain a highest vector, now of degree at least $n+1=p$. This reasoning uses only derivative covariance; it does not assert that $\Psi_p$ itself intertwines the whole SL2 action.

Older highest spaces at degrees greater than $n$ can still be combined with $U_n$, choosing at each such degree a certified largest space when joint independence is unproved. The full low-degree pieces, their strings, and odd-algebra subspaces contained in them must not be counted again. The high-degree Schur-Q Hall-test spaces from the previous batch remain useful separately.

## 6. The next degree has at most a one-dimensional actual kernel

The stable operator is also strictly accretive on $\Lambda_{n+1}$. For $n\ge2$, use the same finite-sum identity as in (15), then remove its $r=n+1$ term because the actual operator stops at $n$. This yields

$$
\boxed{
1-B_{n,n+1}
=\frac{(n-1)(n-2)}{4n(2n-1)}
+\frac{n+2}{2\binom{2n}{n+1}}>0.}
\tag{22}
$$

For $n=1$, $q_0^-=q_1^-=0$, so (8) gives accretivity directly. These are boundary cases of the same norm identity, not finite-rank certificates.

To pass through evaluation, use the Hall inner product and alphabet-scaling automorphism $\sigma_a(p_k)=ap_k$. On all of $\Lambda$,

$$
\langle\sigma_{1/2}F,Z\rangle_{\mathrm H}
=\langle F,Z\rangle_{1/2}.
\tag{23}
$$

Consequently, in any degree for which $B_{n,d}<1$, a source space of stable separate degree at most $n$ is injected by the actual map whenever its Hall test $\sigma_{1/2}F$ is orthogonal to $I_n=\ker\operatorname{ev}_n$. This is the full-mode version of the previous odd-algebra Hall criterion.

In degree $n+1$,

$$
(I_n)_{n+1}=\mathbb C e_{n+1}.
$$

Identify $V_{n+1}$ with its unique stable lift, namely the Schur span with $\lambda_1\le n$, and define the explicit subspace

$$
\boxed{
K_{n+1}=\left\{F\in V_{n+1}:
\langle\sigma_{1/2}F,e_{n+1}\rangle_{\mathrm H}=0\right\}.}
\tag{24}
$$

If $\Psi_pF=0$ for $F\in K_{n+1}$, then $\mathcal T_nF\in\mathbb Ce_{n+1}$. Equations (22)–(24) make its strictly positive real quadratic form zero, so $F=0$. The test functional is nonzero on $V_{n+1}$, because $e_{n+1}\in V_{n+1}$ and

$$
\langle\sigma_{1/2}e_{n+1},e_{n+1}\rangle_{\mathrm H}
=\|e_{n+1}\|_{1/2}^2>0.
$$

It follows that

$$
\boxed{
\Psi_p|_{K_{n+1}}\text{ is injective},\qquad
\operatorname{codim}_{V_{n+1}}K_{n+1}=1,\qquad
\dim\ker(\Psi_p|_{V_{n+1}})\le1.}
\tag{25}
$$

Any surviving kernel in this degree is killed by $e$, because its derivative belongs to the already injected degree $n$. In particular the explicit highest space $H_{n+1}\cap K_{n+1}$ is jointly detected and may be propagated by the string lemma. For $n\ge2$, its dimension is at least

$$
\max\{\operatorname{part}(n+1)-\operatorname{part}(n)-2,0\}.
\tag{26}
$$

One may safely add its source strings to $U_n$, since their highest degrees differ. No claim is made that the possible final one-dimensional kernel vanishes.

## 7. Scope

The actual fixed operator is now injected on the complete degree band $0\le d\le p-1$, the reflected band, and the entire source SL2 submodule generated by the corresponding highest spaces. This replaces the previous half-band statement. The next degree $p$ has an explicitly detected hyperplane and at most a one-dimensional kernel.

The result transfers to the actual projected-power rectangle restriction for every distinct ambient-weight configuration by the previously proved exact resultant/evaluation identification. It does not prove the full rectangle injection, the full primitive determinant scalar, or RC. Above the new band the finite evaluation kernel remains an essential issue, even when the stable operator is accretive.

All operator coefficients in this argument are the actual coefficients in (1). No new external theorem is imported. The elementary Hall and Schur evaluation facts used in Section 6 are the same ones already recorded in the preceding odd-compression note.


## Tenth-batch finite-evaluation continuation

The [highest-evaluation theorem](projected-power-highest-evaluation.md) proves the exact stable translation boundary and identifies the highest part of the finite-evaluation ideal in centered elementary coordinates. It obtains explicit small partition kernel bounds and jointly detected highest strings through $b_n=\max(n+1,\lfloor29n/28\rfloor)$. The possible degree-$n+1$ line remains the original rectangle-admissibility test; stable accretivity alone does not remove it.
