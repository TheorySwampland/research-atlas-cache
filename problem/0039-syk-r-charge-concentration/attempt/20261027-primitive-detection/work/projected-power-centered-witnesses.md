# Centered power and subdiscriminant detection

Date: 2026-10-28 (Asia/Shanghai). Status: proved uniform non-kernel families for the actual rectangle operator, including highest-weight degrees of order $p^2$. No finite parameter enumeration or numerical rank certificate is used.

Put $n=p-1\ge1$ and $D=n(n+1)$. The source is the symmetric polynomials in $p=n+1$ variables $X$, separately of degree at most $n$. Retain the actual operator

$$
\Psi_pP(Y)=\sum_{r=0}^n\mu_r(Y)[x^r]P(Y,x),
\qquad
\mu_r(Y)=\frac{e_r(Y\sqcup Y)}{\binom{2n}{r}},\qquad |Y|=n.
\tag{1}
$$

The source carries the usual $\mathrm{SL}_2$ action with each variable of bounded degree $n$. Symmetric translation-invariant homogeneous inputs of degree $d$ are highest-weight vectors of weight $D-2d$.

The algebraic alphabets used below are uniform symbolic substitutions into the fixed operator (1). They are not numerical physical instances. Repeated output coordinates cause no issue: a single nonzero polynomial substitution proves that $\Psi_pP$ is not the zero polynomial. The established evaluation theorem then transfers this conclusion to the actual rectangle restriction at **every** distinct-weight configuration.

## 1. Every allowable centered power-sum power is detected

Let $m\ge2$, let $\bar X=p^{-1}\sum_iX_i$, and define

$$
C_m(X)=p^{m-1}\sum_{i=1}^{p}(X_i-\bar X)^m.
\tag{2}
$$

This is symmetric, translation-invariant and homogeneous of degree $m$. Each variable has degree at most $m$.

**Theorem.** If $m\ell\le n$ and $\ell\ge1$, then $C_m^\ell$ belongs to the actual source and

$$
\boxed{\Psi_p(C_m^\ell)\ne0.}
\tag{3}
$$

### Uniform symbolic witness

Take the output alphabet to consist of the $m$ roots of $t^m-z^m$, each once, together with $n-m$ zeros. Its sum is zero. Every power sum of positive degree less than $m$ vanishes, while its $m$th power sum is $mz^m$.

Appending the last input $x$ and expanding (2) gives exactly

$$
C_m(Y,x)=A_mz^m+B_mx^m,
$$

$$
A_m=mp^{m-1},\qquad B_m=\frac{n^m+(-1)^mn}{p}>0.
\tag{4}
$$

Indeed, the sum over the $n$ output variables contributes $mz^m+n(-x/p)^m$ before multiplication by $p^{m-1}$, and the final centered coordinate is $nx/p$.

The elementary generating polynomial of the duplicated alphabet is

$$
\prod_{y\in Y}(1+uy)^2
=\left(1-(-zu)^m\right)^2.
$$

Thus its only nonzero moments are at indices $0,m,2m$:

$$
\mu_m=\frac{2(-1)^{m+1}z^m}{\binom{2n}{m}},\qquad
\mu_{2m}=\frac{z^{2m}}{\binom{2n}{2m}}.
$$

The second formula may be used even when its coefficient in the input is zero; $m\le n$ makes its denominator defined. Applying (1) to the $\ell$th power of (4) yields

$$
\boxed{
\Psi_p(C_m^\ell)(Y)
=A_m^\ell z^{m\ell}
\left[
1+\frac{2(-1)^{m+1}\ell B_m}{A_m\binom{2n}{m}}
+\frac{\binom\ell2 B_m^2}{A_m^2\binom{2n}{2m}}
\right].
}
\tag{5}
$$

If $m$ is odd, the bracket is strictly positive. If $m$ is even, the middle term is negative, but

$$
0<\frac{B_m}{A_m}<\frac1m.
$$

The upper bound follows from $n^m+n<(n+1)^m$ for $n,m\ge2$. Also $\ell\le n/m$ and, for $2\le m\le n$,

$$
\binom{2n}{m}\ge\binom{2n}{2}=n(2n-1).
$$

Therefore the absolute value of the negative term is strictly less than

$$
\frac{2}{m^2(2n-1)}<1.
$$

The last term in (5) is nonnegative. The bracket is positive in all cases, proving (3).

In particular, taking $\ell=1$ gives a specified non-kernel highest-weight vector in **every degree $2\le d\le n$**. The theorem also detects the named higher powers within this range. It does not assert their image independence when two different choices have the same total degree.

## 2. Subdiscriminants reach substantially higher highest-weight degree

For $r\ge1$ define (with the empty Vandermonde equal to one)

$$
\mathfrak D_r(X)=\sum_{\substack{I\subseteq[p]\\|I|=r}}\Delta(X_I)^2.
\tag{6}
$$

These are the usual subdiscriminant polynomials, with the sum convention in (6). They are symmetric and translation-invariant. Their total degree is $r(r-1)$, while each variable has degree at most $2(r-1)$.

**Theorem.** For all integers $k,\ell\ge1$ with $2k\ell\le n$,

$$
\boxed{\Psi_p(\mathfrak D_{k+1}^{\,\ell})\ne0.}
\tag{7}
$$

These inputs have highest-weight degree $d=\ell k(k+1)$. In particular, for $n\ge2$, $k=\lfloor n/2\rfloor$ and $\ell=1$ give

$$
d=\left\lfloor\frac n2\right\rfloor
\left(\left\lfloor\frac n2\right\rfloor+1\right),
\tag{8}
$$

which grows quadratically in $p$.

### Exact one-variable specialization

Let $\mathcal R$ be the $k$ roots of $t^k-z^k$, each once, and take

$$
Y=\mathcal R\sqcup0^{n-k},\qquad
\delta=\Delta(\mathcal R)^2\ne0\quad(z\ne0).
$$

Then

$$
\boxed{
\mathfrak D_{k+1}(Y,x)
=\delta\left(Az^{2k}+Bz^kx^k+Cx^{2k}\right),
}
\tag{9}
$$

where

$$
A=n-k+1,\qquad
B=n-k-1-\frac nk,\qquad
C=\frac nk.
\tag{10}
$$

Here is a direct derivation that also tracks every possible subset in (6).

The degree in $x$ is at most $2k$. Simultaneous multiplication of all variables by a $k$th root of unity permutes $Y$; the total degree $k(k+1)$ is divisible by $k$. Therefore only the powers $1,x^k,x^{2k}$ can occur.

At $x=0$, a nonzero $(k+1)$-subset must contain all $k$ distinct nonzero roots and one of the $n-k+1$ zeros. Moreover,

$$
\Delta(0,\mathcal R)^2=z^{2k}\delta.
$$

This gives the constant coefficient $A$.

The coefficient of $x^{2k}$ is $\mathfrak D_k(Y)$. A nonzero $k$-subset is either all of $\mathcal R$, or all but one root together with one zero. For any missing root $r$,

$$
\frac{\Delta(0,\mathcal R\setminus\{r\})^2}{\Delta(\mathcal R)^2}
=
\frac{\prod_{t\ne r}t^2}{\prod_{t\ne r}(r-t)^2}
=
\frac{z^{2k}/r^2}{(kr^{k-1})^2}
=\frac1{k^2}.
$$

There are $k(n-k)$ such choices. Hence the coefficient ratio is

$$
C=1+\frac{n-k}{k}=\frac nk.
$$

Finally put $x=r\in\mathcal R$. Any nonzero subset consists of all $k$ distinct nonzero root values and a zero. The value $r$ has multiplicity two, so the value of (6) is $2(n-k)z^{2k}\delta$. This gives $A+B+C=2(n-k)$, and determines $B$ as in (10). The same counting works for $k=1$, where the only possible powers are $1,x,x^2$.

### Nonvanishing after the actual moment contraction

Again

$$
\prod_{y\in Y}(1+uy)^2=(1-(-zu)^k)^2,
$$

so only $\mu_0,\mu_k,\mu_{2k}$ can contribute. The $\ell$th power of (9) therefore gives

$$
\boxed{
\Psi_p(\mathfrak D_{k+1}^{\,\ell})(Y)
=\delta^\ell A^\ell z^{2k\ell}\,\Gamma_{n,k,\ell},
}
\tag{11}
$$

$$
\Gamma_{n,k,\ell}
=1+
\frac{2(-1)^{k+1}\ell B}{A\binom{2n}{k}}
+
\frac{\ell C/A+\binom\ell2(B/A)^2}{\binom{2n}{2k}}.
\tag{12}
$$

The last term is nonnegative, since $A,C>0$. For the middle term, the hypothesis $n\ge2k$ gives

$$
A-B=2+\frac nk>0,\qquad
A+B=2n-2k-\frac nk\ge2k-2\ge0.
$$

Thus $|B|\le A$. Since $\ell\le n/(2k)$ and $\binom{2n}{k}\ge2n$ for $1\le k\le n$, one has uniformly

$$
\frac{2\ell|B|}{A\binom{2n}{k}}
\le\frac1{2k}\le\frac12.
$$

Consequently $\Gamma_{n,k,\ell}\ge1/2>0$ for all allowed parameters. The prefactor in (11) is nonzero for $z\ne0$, proving (7).

## 3. Mixed subdiscriminant and centered-power products

The same symbolic witness detects a larger family. Let $k\ge2$ and let $\ell,j\ge1$ satisfy

$$
k(2\ell+j)\le n.
$$

Then the product $\mathfrak D_{k+1}^{\,\ell}C_k^j$ belongs to the source, is translation-invariant, and satisfies

$$
\boxed{\Psi_p(\mathfrak D_{k+1}^{\,\ell}C_k^j)\ne0.}
\tag{13}
$$

Its highest degree is

$$
d=\ell k(k+1)+jk.
\tag{14}
$$

To prove this, retain the $k$-root alphabet of Section 2, put $t=x^k/z^k$, and write

$$
\mathfrak D_{k+1}(Y,x)
=\delta A z^{2k}(1+bt+ct^2),\qquad
C_k(Y,x)=A_kz^k(1+qt),
$$

where $b=B/A$, $c=C/A$, and $q=B_k/A_k$. The hypothesis implies $n\ge3k$. Consequently

$$
0\le b\le1,\qquad c>0,\qquad 0<q<\frac1k.
$$

For the lower bound on $b$, one uses

$$
B=n-k-1-\frac nk\ge2k-4\ge0;
$$

the upper bound $b\le1$ was already proved in Section 2. The first two coefficients of

$$
(1+bt+ct^2)^\ell(1+qt)^j
=1+a_1t+a_2t^2+\cdots
$$

are

$$
a_1=\ell b+jq,
\qquad
a_2=\ell c+\binom\ell2b^2+\ell jbq+\binom j2q^2\ge0.
$$

Moreover

$$
a_1\le\ell+\frac jk\le\frac{2\ell+j}{2}\le\frac n{2k}.
$$

Since only the three moments at $0,k,2k$ contribute, the actual image is

$$
\boxed{
\Psi_p(\mathfrak D_{k+1}^{\,\ell}C_k^j)(Y)
=\delta^\ell A^\ell A_k^jz^{2k\ell+kj}
\left[
1+\frac{2(-1)^{k+1}a_1}{\binom{2n}{k}}
+\frac{a_2}{\binom{2n}{2k}}
\right].
}
\tag{15}
$$

The bracket is at least

$$
1-\frac{2a_1}{\binom{2n}{k}}
\ge1-\frac1{2k}>0.
$$

This proves (13). The prefactor includes the degree of $\delta^\ell$, so its total homogeneous degree is exactly (14).

The mixed family adds higher odd highest degrees that cannot arise from pure subdiscriminant powers. For example, uniformly for every odd integer $k\ge3$ and every integer $n$ with $3k\le n<k(k+2)$, the choice $\ell=j=1$ detects highest degree $k(k+2)>n$. This is an infinite symbolic parameter range, not a finite-instance calculation.

## 4. Consequence for entire source strings

Let $P_d$ be any of the specific highest-weight vectors proved nonzero under $\Psi_p$ above. It generates an irreducible $\mathrm{SL}_2$ source submodule of dimension

$$
D-2d+1.
$$

The exact identity $\mathsf e_Y\Psi_p=\Psi_p\mathsf e_X$ makes the kernel stable under $\mathsf e_X$. Any nonzero invariant subspace for this nilpotent operator in a single irreducible string contains the highest line. Since that line is not in the kernel, $\Psi_p$ is injective on the whole generated string.

For several distinct highest degrees, the sum of these strings is direct. Its intersection with the kernel is graded and $\mathsf e_X$-stable. A nonzero homogeneous kernel vector could therefore be raised to a nonzero homogeneous highest vector in that sum. Distinct highest degrees prevent cancellation between different highest lines. Consequently $\Psi_p$ is injective on their direct sum as well.

Take the previously proved complete highest-weight band through $b=\lceil p/2\rceil$. The vectors $C_d$ for $b<d\le n$ add a direct sum of detected strings of total dimension

$$
\boxed{
\sum_{d=b+1}^n(D-2d+1)
=(n-b)(n^2-b).
}
\tag{16}
$$

In addition, one may choose one named subdiscriminant power or mixed product at each **distinct** highest degree above $n$ in the set

$$
\begin{split}
\mathcal E_n={}&\{\ell k(k+1): k,\ell\ge1,\ 2k\ell\le n\}\\
&{}\cup\{\ell k(k+1)+jk:k\ge2,\ \ell,j\ge1,\ k(2\ell+j)\le n\}.
\end{split}
\tag{17}
$$

and add its dimension $D-2d+1$. This fifth-batch argument alone does not establish image independence of different choices at the same degree. The [sixth-batch same-degree theorem](projected-power-same-degree.md) now supplies specified independent highest spaces; overlap is accounted for degree by degree rather than added without proof.

The actual rectangle action and evaluation theorem hold on every pairwise-distinct weight configuration. Thus each of these detected source submodules gives a genuine uniform distinct-weight rank contribution. Full rectangle injectivity, the remaining highest multiplicity spaces and full determinant nonvanishing remain unresolved.

## 5. Faithful centered restriction: available but not substituted

There is a separate elementary fact relevant to a future full proof. Let $P$ be symmetric and translation-invariant in $p$ variables with each variable degree at most $p-1$. Restrict it to the centered hyperplane together with one coordinate zero:

$$
\sum_iX_i=0,\qquad X_p=0.
$$

This restriction is injective on that source space. If the restriction vanished, translation invariance would imply that $P$ vanishes whenever $X_p-\bar X=0$. Symmetry would make it vanish on every hyperplane $X_i-\bar X=0$. Their distinct linear equations are pairwise coprime, hence

$$
\prod_{i=1}^p(X_i-\bar X)\mid P.
$$

For $p\ge3$, that product has degree exactly $p$ in each individual variable, contradicting the source bound unless $P=0$. For $p=2$, the two linear equations are proportional, but a symmetric translation-invariant polynomial is a polynomial in $(X_1-X_2)^2$, so the separate-degree-one bound again forces it to be constant, and its centered-zero restriction is faithful.

This ordinary restriction is not the actual $\Psi_p$. No invertible post-operator relating the two has been established. The detection proofs in Sections 1-3 use the exact moments of (1) directly, so they do not depend on that missing identification.
