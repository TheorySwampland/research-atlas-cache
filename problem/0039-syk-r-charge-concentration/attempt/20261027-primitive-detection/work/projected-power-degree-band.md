# A uniform injective degree band for the actual rectangle operator

Date: 2026-10-28 (Asia/Shanghai). Status: proved by Schur-positive matrix comparison. The operator is the exact one from the [resultant calculation](projected-power-rectangle-operator.md). No finite parameter enumeration, numerical matrix, or numerical rank certificate is used.

## Statement

Put $n=p-1\ge1$. On symmetric polynomials in $n+1$ variables, separately of degree at most $n$, the actual operator is

$$
\Psi_pP(Y)
=\sum_{r=0}^n
\frac{e_r(Y\sqcup Y)}{\binom{2n}{r}}\,[x^r]P(Y,x),
\qquad |Y|=n.
$$

It preserves total degree. Let $\mathscr P_{p,d}$ denote its homogeneous input part of total degree $d$.

**Theorem.** For every $p\ge2$,

$$
\boxed{
\Psi_p|_{\mathscr P_{p,d}}\ \text{is injective for }
0\le d\le\left\lceil\frac p2\right\rceil.
}
\tag{1}
$$

In this band $d\le n$, so both the input and output degree-$d$ spaces are identified with the usual symmetric-function space $\Lambda^d$ in its Schur basis. On that stable space the map is square and invertible.

The full $\Psi_p$ remains undecided. The theorem excludes a growing degree band uniformly in the original parameter.

## The positive remainder matrix

For $d\le n$, write $P=\sum_{\lambda\vdash d}c_\lambda s_\lambda$ and identify the input $s_\lambda$ in $n+1$ variables with the output $s_\lambda$ in $n$ variables. The $r=0$ term is $P(Y,0)$, hence the identity matrix in this identification. Thus

$$
\Psi_p=I+T_{n,d}.
$$

All entries of $T_{n,d}$ in the Schur basis are nonnegative real numbers. Indeed, Schur branching gives

$$
[x^r]s_\lambda(Y,x)
=\sum_{\substack{\mu\subseteq\lambda\\
\lambda/\mu\text{ a horizontal }r\text{-strip}}}s_\mu(Y),
$$

and

$$
e_r(Y\sqcup Y)=\sum_{a+b=r}e_a(Y)e_b(Y)
$$

is Schur-positive by the elementary Pieri rule. The denominators are positive. These facts apply to each actual term, without replacing its matrix entries.

For $d\ge1$, the $r=1$ term is

$$
\frac1n e_1h_1^\perp.
$$

Its diagonal entry on $s_\lambda$ is the number of removable corners of $\lambda$, divided by $n$. Therefore every diagonal entry of $T_{n,d}$ is at least $1/n$. Put

$$
\eta=\frac1n,\qquad S=T_{n,d}-\eta I.
$$

Then $S$ is entrywise nonnegative and

$$
\Psi_p=(1+\eta)I+S.
\tag{2}
$$

## A weighted column bound

Give the Schur coefficient vector the norm

$$
\|P\|_n=\sum_{\lambda\vdash d}|c_\lambda|w_\lambda,
\qquad w_\lambda=s_\lambda(1^n)>0.
$$

At $Y=1^n$, every normalized moment equals one. Hence

$$
(\Psi_p s_\lambda)(1^n)=s_\lambda(1^{n+1}).
$$

By positivity, the weighted column sum of $T_{n,d}$ is exactly

$$
\frac{s_\lambda(1^{n+1})}{s_\lambda(1^n)}-1.
\tag{3}
$$

The hook-content dimension formula, equivalently the Schur alternant limit at all ones, gives

$$
\frac{s_\lambda(1^{n+1})}{s_\lambda(1^n)}
=\prod_{(i,j)\in\lambda}
\frac{n+1+j-i}{n+j-i}.
\tag{4}
$$

Order the $d$ boxes row by row. The box with position $r$ has row index $i\le r$ and column index $j\ge1$, so $j-i\ge1-r$. The factor $1+1/(n+j-i)$ decreases as the content increases, and all denominators are positive because $d\le n$. Consequently

$$
\frac{s_\lambda(1^{n+1})}{s_\lambda(1^n)}
\le\prod_{r=1}^d\frac{n+2-r}{n+1-r}
=\frac{n+1}{n+1-d}.
\tag{5}
$$

Equality is possible only for the column partition $\lambda=(1^d)$: every box would have to satisfy $i=r,j=1$. Conversely that column attains equality.

Set

$$
\delta=\frac{d}{n+1-d}.
$$

Equations (3)-(5) imply

$$
\|S\|_n\le\delta-\eta.
\tag{6}
$$

Here $d\ge1$ ensures $\delta\ge\eta$.

## Strict interval and quantitative estimate

If $d<(n+2)/2$, then

$$
\delta<1+\frac2n=1+2\eta.
$$

By (2) and (6),

$$
\boxed{
\|\Psi_pP\|_n
\ge
\left(1+\frac2n-\frac{d}{n+1-d}\right)\|P\|_n
>0
\quad(P\ne0).
}
\tag{7}
$$

This proves injectivity throughout the strict interval. Degree zero is immediate, since $\Psi_p(1)=1$.

## The remaining endpoint

The only additional integer needed for (1) is $n$ even and $d=(n+2)/2$, with $n\ge2$. Then $\delta=1+2\eta$ and (6) reads $\|S\|_n\le1+\eta$.

Suppose $\Psi_pP=0$. Then

$$
SP=-(1+\eta)P.
$$

Equality holds in the norm bound. Since $S$ is entrywise nonnegative, the weighted column estimate can be an equality only if every nonzero coefficient of $P$ belongs to a column attaining (5). There is only one such partition, $(1^d)$. Thus $P$ would be a scalar multiple of $s_{(1^d)}$.

The corresponding diagonal entry of $S$ is nonnegative, so $S$ cannot act on that one-dimensional supported vector as the strictly negative scalar $-(1+\eta)$. Comparing that coordinate gives a contradiction. This proves endpoint injectivity.

Combining the strict interval, this endpoint and degree zero gives (1), including $n=1$ through the strict-interval argument.

## Consequence for the actual projected-power family

The previously proved exact kernel identification holds at every distinct-weight configuration:

$$
\ker\!\left(M(a)|_{R_p[\mathscr P_p](a)}\right)
=R_p[\ker\Psi_p](a).
$$

Therefore the actual multiplier is injective on the images of all rectangle modes of total degree at most $\lceil p/2\rceil$, for every distinct weight configuration. The input and output evaluation maps in that identification are already proved injective; no new specialization argument is needed.

If any rectangle kernel exists, it has a nonzero homogeneous component. Since $\Psi_p$ commutes with total differentiation, applying that nilpotent operator as many times as possible gives a nonzero translation-invariant kernel vector. The degree-band theorem forces its degree to be at least

$$
\boxed{\left\lceil\frac p2\right\rceil+1.}
$$

Thus the remaining fixed-operator problem is confined to higher-degree translation-invariant inputs. The result does not prove full rectangle injectivity or full determinant nonvanishing.

## Fifth-batch follow-up

The [source-string theorem](projected-power-string-injection.md) propagates this low-degree injection to the entire SL2 submodule generated by those highest spaces and to the reflected high total-degree band. The [centered and subdiscriminant witnesses](projected-power-centered-witnesses.md) detect further explicit highest lines, including degrees of quadratic size; their complete source strings are also injective. These line detections do not assert full injectivity of every higher homogeneous degree.


## Ninth-batch full-band improvement

The [full stable-band accretivity theorem](projected-power-stable-accretivity.md) supersedes the complete half-band above: every actual degree $d\le n=p-1$ is injected. The stable operator has a uniform $1/8$ lower bound in a positive Fock norm on all power-sum modes. The whole source module generated by the highest spaces in this larger band, and the reflected full band $d\ge n(n+1)-n$, are injected. At the next degree $n+1$, an explicit Hall-test hyperplane is injected and the remaining actual kernel has dimension at most one. Its possible final line and the full rectangle question remain open.
