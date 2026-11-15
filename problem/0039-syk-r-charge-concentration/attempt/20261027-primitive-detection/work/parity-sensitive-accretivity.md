# Parity-sensitive accretivity near twice the stable threshold

Date: 2026-10-28. Batch: 11, resumed from the published tenth batch. Status: proved as a mathematical argument, not formally verified.

This note improves the **stable lift**, not the full finite-variable rectangle map. It uses the fact that every negative Fock term contains an even-indexed oscillator. The earlier weighted multiplication estimate ignored this support. Extracting one such oscillator improves the loss by a factor of order $1/d$ for fixed contraction degree. A finite binomial convolution then gives a rational loss bound and accretivity up to $2n-O(n^{3/4})$, with $n=p-1$.

The finite-variable kernel remains an admissibility/intersection problem. No full rectangle-injection, critical-determinant or RC theorem is claimed.

## 1. Setup and dependency

Reuse the actual lift and Hermitian-part identity from [stable accretivity](projected-power-stable-accretivity.md), Sections 1-3, and the finite-evaluation identification from [highest evaluation](projected-power-highest-evaluation.md). These files were read at research-atlas-cache commit `520d11a71d31f4ead628c40173cb1fea976e5cc1`; their tenth-batch publication is `f0a605ed864c90ad3f231cf00d12be5004b3ee4d`.

On $\Lambda=\mathbb C[p_1,p_2,\ldots]$, with $\deg p_j=j$, use

$$
\langle p_\lambda,p_\mu\rangle_{1/2}
=\delta_{\lambda\mu}2^{-\ell(\lambda)}z_\lambda.
$$

Write $q_r=h_r[2X]$, $\omega(p_j)=(-1)^{j-1}p_j$, and $q_r^\pm=(q_r\pm\omega q_r)/2$. For

$$
T_n=\sum_{r=0}^n\binom{2n}{r}^{-1}M_{e_r[2X]}h_r^\perp
$$

the exact identity is

$$
\operatorname{Re}\langle F,T_nF\rangle
=\sum_{r=0}^n\binom{2n}{r}^{-1}
\bigl(\|M_{q_r^+}^*F\|^2-\|M_{q_r^-}^*F\|^2\bigr).
\tag{1}
$$

The old weighted estimate, valid for homogeneous $g\in\Lambda_r$, is

$$
\|M_g^*|_{\Lambda_d}\|^2\le\binom dr\|g\|^2.
\tag{2}
$$

Also

$$
b_r:=\|q_r^-\|^2=\frac{r+1-\binom2r}{2};
\quad b_0=b_1=0,\quad b_2=1.
\tag{3}
$$

No new external theorem is used below.

## 2. An oscillator-support improvement

**Lemma.** Let $S$ be a collection of positive integer oscillator indices, all at least $a\ge1$. Suppose every monomial of a homogeneous $g\in\Lambda_r$ contains an oscillator indexed by $S$. For $d\ge r\ge a$,

$$
\boxed{\|M_g^*|_{\Lambda_d}\|^2
\le\frac da\binom{d-a}{r-a}\|g\|^2.}
\tag{4}
$$

The smaller of (2) and (4) may always be taken. The two estimates do not uniformly dominate each other.

**Proof.** Put $x_j=p_j/\sqrt{j/2}$, so $M_{x_j}^*=\partial_{x_j}$. Let

$$
K_S=\sum_{j\in S}x_j\partial_{x_j}.
$$

It counts the selected oscillators, not their weighted degree. It is positive and invertible on the monomial support of $g$. Define

$$
g_j=\partial_{x_j}K_S^{-1}g\quad(j\in S).
$$

Only finitely many terms are nonzero. Directly on the orthogonal monomial basis,

$$
g=\sum_{j\in S}x_jg_j,\qquad
\sum_{j\in S}\|g_j\|^2
=\langle K_S^{-1}g,g\rangle\le\|g\|^2.
\tag{5}
$$

Moreover $g_j$ has weighted degree $r-j$. For $F\in\Lambda_d$, the selected occupation is at most $d/a$, hence

$$
\sum_{j\in S}\|\partial_{x_j}F\|^2
=\langle F,K_SF\rangle\le(d/a)\|F\|^2.
\tag{6}
$$

Taking adjoints in (5), applying (2) to $M_{g_j}^*$ on degree $d-j$, and then Cauchy-Schwarz gives

$$
\begin{aligned}
\|M_g^*F\|^2
&=\left\|\sum_{j\in S}M_{g_j}^*\partial_{x_j}F\right\|^2\\
&\le\left(\sum_{j\in S}\binom{d-j}{r-j}\|g_j\|^2\right)
\left(\sum_{j\in S}\|\partial_{x_j}F\|^2\right).
\end{aligned}
$$

For $a\le j\le r\le d$, $\binom{d-j}{r-j}$ is nonincreasing in $j$, because its successive ratio is $(r-j)/(d-j)\le1$ (the case $d=r$ is constant). Equations (5)-(6) prove (4). This proof keeps weighted degree and occupation number distinct.

## 3. Refined loss for the actual lift

Each monomial of $q_r^-$ has an odd, hence positive, number of even-indexed oscillators. Apply (4) with $S=\{2,4,6,\ldots\}$ and $a=2$:

$$
\|M_{q_r^-}^*|_{\Lambda_d}\|^2
\le\frac d2\binom{d-2}{r-2}b_r.
\tag{7}
$$

Thus for $d\ge2$,

$$
\boxed{\operatorname{Re}\langle F,T_nF\rangle
\ge(1-\widetilde B_{n,d})\|F\|^2,\qquad
\widetilde B_{n,d}=
\frac d2\sum_{r=2}^{\min(n,d)}
 b_r\frac{\binom{d-2}{r-2}}{\binom{2n}{r}}.}
\tag{8}
$$

The positive identity term in (1) was retained and the other positive terms discarded. For each summand the new-to-old norm-bound ratio is exactly

$$
\frac{(d/2)\binom{d-2}{r-2}}{\binom dr}
=\frac{r(r-1)}{2(d-1)}.
\tag{9}
$$

A useful alternative loss uses the minimum of the two numerator bounds term by term. Equation (8), however, already yields the following closed result.

## 4. A rational majorant from a finite convolution

For $2\le d\le2n$, define

$$
\boxed{R_{n,d}=
\frac{3d(2n+1)(2n+2)}
{2(2n-d+1)(2n-d+2)(2n-d+3)(2n-d+4)}
-\frac{d}{4n(2n-1)}.}
\tag{10}
$$

Then $\widetilde B_{n,d}\le R_{n,d}$; there is equality when $d\le n$.

For a proof, extend the nonnegative sum in (8) to $r=d$ and put $s=r-2$, $M=2n-2$, $D=d-2$. The elementary convolution

$$
\sum_{s=0}^{D}\binom{s+3}{3}\frac{\binom Ds}{\binom Ms}
=\frac{(M+1)(M+2)(M+3)(M+4)}
{(M-D+1)(M-D+2)(M-D+3)(M-D+4)}
\tag{11}
$$

holds for $0\le D\le M$. Indeed, the ratio in the summand equals
$\binom{M-s}{M-D}/\binom MD$. The numerator sum is the coefficient of $z^D$ in
$(1-z)^{-4}(1-z)^{-(M-D+1)}$, namely $\binom{M+4}{D}$.

Since

$$
b_{s+2}=\tfrac12(s+3-\mathbf1_{s=0}),
$$

the extended loss is

$$
\frac{d}{4(2n)(2n-1)}
\left[
6\frac{(2n-1)(2n)(2n+1)(2n+2)}
{(2n-d+1)(2n-d+2)(2n-d+3)(2n-d+4)}-2\right].
$$

This simplifies to (10). Thus $R_{n,d}<1$ is an explicit sufficient condition for stable accretivity, without assembling any symmetric-function matrix.

For comparison, putting $t=d/(2n)<1$ and extending a geometric series yields

$$
\widetilde B_{n,d}\le
\frac{t^2}{2(d-1)}\left(\frac3{(1-t)^4}-1\right).
\tag{12}
$$

This follows from (9), $\binom dr/\binom{2n}r\le t^r$, and
$\sum b_rt^r=((1-t)^{-2}-(1+t)^2)/2$. The rational bound (10) is preferred for the next theorem.

## 5. A cutoff asymptotic to $2n$

Let

$$
a_n=\left\lfloor2n-2n^{3/4}\right\rfloor
=2n-\min\{k\in\mathbb Z_{\ge0}:k^4\ge16n^3\}.
\tag{13}
$$

For every integer $n\ge2$ and every $2\le d\le a_n$,

$$
\boxed{\operatorname{Re}\langle F,T_nF\rangle
\ge\tfrac14\|F\|^2\qquad(F\in\Lambda_d).}
\tag{14}
$$

Empty degree ranges are understood literally. To see this, write $k=2n-d\ge2n^{3/4}$. The first term of (10) is bounded by

$$
\frac{3n(2n+1)(2n+2)}{(2n^{3/4}+1)^4}\le\frac34.
$$

For a direct positivity certificate set $v=n^{1/4}\ge1$. The numerator margin is

$$
\begin{aligned}
&\tfrac34(2v^3+1)^4-3v^4(2v^4+1)(2v^4+2)\\
&=18v^8(v-1)+6v^4(v^5-1)+18v^6+6v^3+\tfrac34>0.
\end{aligned}
\tag{15}
$$

The remaining term in (10) is negative, so $R_{n,d}<3/4$. This proves (14). Degrees zero and one have no negative Fock term.

Combine the new interval with the previously established interval
$b_n=\max\{n+1,\lfloor29n/28\rfloor\}$, and put

$$
\boxed{b_n^{\rm new}=\max\{b_n,a_n\}.}
\tag{16}
$$

The lift $T_n$ is strictly accretive and invertible in every degree at most $b_n^{\rm new}$. On the new interval its inverse norm is at most $4$. The earlier quantitative bounds apply to the remainder. As $n\to\infty$,

$$
b_n^{\rm new}=2n-2n^{3/4}+O(1),
$$

rather than the earlier cutoff asymptotic to $29n/28$. This is a range improvement for the stable operator, not a claim of full finite-variable injectivity in that range.

## 6. Consequence for the actual finite-variable map

Let $V_d$ be the stable Schur span in the rectangle $(n^{n+1})$ and let
$H_d=V_d\cap\ker\mathsf e_{n+1}$. Reuse the centered evaluation ideal
$J_n=(c_{n+1},c_{n+2},\ldots)\subset\mathbb C[c_2,c_3,\ldots]$.
All arguments of the highest-evaluation note now apply with $b_n^{\rm new}$ in place of $b_n$, since $b_n^{\rm new}\le2n+1$ and $b_n^{\rm new}\le n(n+1)/2$ for $n\ge2$.

In particular, for $d\le b_n^{\rm new}$,

$$
\ker\Psi_p\cap H_d=V_d\cap T_{n,d}^{-1}(J_n)_d,
\qquad
\dim(\ker\Psi_p\cap H_d)\le\operatorname{part}(d-n-1),
\tag{17}
$$

$$
\dim(\ker\Psi_p\cap V_d)
\le\sum_{j=0}^{d-n-1}\operatorname{part}(j).
\tag{18}
$$

The sums and partition numbers are zero for negative upper arguments. The explicit highest Hall-test space

$$
H'_d=\{F\in H_d:\langle F,j\rangle_{1/2}=0
\text{ for every }j\in(J_n)_d\}
$$

is injected. Its certified dimension is at least

$$
m_{n,d}=\begin{cases}
\operatorname{part}(d)-\operatorname{part}(d-1),&d\le n,\\
\max\{\operatorname{part}(d)-\operatorname{part}(d-1)
-2\operatorname{part}(d-n-1)-\operatorname{part}(d-n-2),0\},&d>n.
\end{cases}
\tag{19}
$$

With $D_0=n(n+1)$, the already proved source-string lemma therefore detects a joint source submodule of dimension at least

$$
\sum_{d=0}^{b_n^{\rm new}}(D_0-2d+1)m_{n,d}.
\tag{20}
$$

This replaces, rather than adds to, the corresponding old count. No independence from other same-degree families is inferred. The actual rectangle-identification transfers these injection statements to every distinct ambient-weight configuration. The centered ideal is still nonzero above degree $n$, so (17)-(20) do not eliminate its admissible preimages.

## 7. The first candidate is one exact scalar test, still unresolved

At $d=n+1$, every partition fits the source rectangle except the one-row partition $(n+1)$. Evaluation on one variable kills all Schur functions except that one. Hence define

$$
F_n=T_{n,n+1}^{-1}e_{n+1},\qquad
\gamma_n=\operatorname{ev}_1(F_n)(1).
$$

Then

$$
\ker(\Psi_p|_{V_{n+1}})=0\quad\Longleftrightarrow\quad\gamma_n\ne0.
\tag{21}
$$

If $\gamma_n=0$, this kernel is exactly $\mathbb C F_n$ and is highest; if $\gamma_n\ne0$, the candidate violates the source width. This follows from stable invertibility, the one-dimensional degree-$n+1$ evaluation ideal, and the rectangle test just given. A general nonvanishing or sign proof for $\gamma_n$ has not been obtained.

An exploratory exact power-sum calculation for small $n$ was performed to investigate this scalar, using [candidate probe](../check/candidate_probe.py). It is not used in any proof above and is not a physical exterior-algebra rank computation. The probe did not close (21); it is retained to prevent it being mistaken later for an all-parameter result.

## 8. Continuation boundary

The gain is the support-sensitive Fock estimate (4), its closed loss (10), and the larger all-parameter range (16). The scalar-line problem, the rest of the finite-variable rectangle, the collision square and the actual pencil quotient remain open. No unpublished claim from the interrupted preceding turn is adopted without its proof text.

Five scalar identities in the new argument were checked symbolically by [parity_accretivity.py](../check/parity_accretivity.py), with [saved result](../check/parity_accretivity.json). They check algebraic reductions, not the analytic lemma or the RC proposition. Unchanged earlier checks were not rerun.
