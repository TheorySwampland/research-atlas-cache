# Exact resultant reduction of the rectangle action

Date: 2026-10-28. Status: proved. This continues the [actual projected-power interpolation formula](projected-power-interpolation.md). No finite parameter enumeration or numerical rank is used.

The result removes the ambient-weight dependence from the entire rectangle-mode action. It gives an exact, weight-independent operator whose kernel equals the actual rectangle-mode kernel at every distinct-weight configuration. Injectivity of this operator, and nonvanishing of the full determinant scalar, remain open.

## Setup

Let $p\ge2$, $m=3p-1$, and retain

$$
T=\mathbb C[z_1,\ldots,z_m]/(z_i^2),\quad V=P_p(T),\quad
h(a)=\pi_p\!\left((\sum_i a_i z_i)^p\right),\quad M(a)k=h(a)k.
$$

All weights are pairwise distinct. Put $F_a(t)=\prod_{i=1}^m(t-a_i)$. Let $\mathscr P_p$ be the space of symmetric polynomials in $p$ variables, of degree at most $p-1$ in each variable. The previous note proves that

$$
R_p[P](a)=\sum_{|I|=p}\frac{\Delta(a_I)^2 P(a_I)}{\prod_{i\in I}F_a'(a_i)}z_I
$$

is primitive for every $P\in\mathscr P_p$, and that the map $R_p[-](a)$ is injective. Its image has dimension $\binom{2p-1}{p}$.

For an alphabet $Y=(y_1,\ldots,y_{p-1})$, write $Y^{[2]}$ for the alphabet in which each variable occurs twice. Define the actual finite-dimensional operator

$$
\boxed{
\Psi_pP(Y)=\sum_{r=0}^{p-1}
\frac{e_r(Y^{[2]})}{\binom{2p-2}{r}}\,[x^r]P(Y,x).
}
\tag{1}
$$

This is symmetric in $Y$. Each output variable has degree at most $p+1$.

## Exact action theorem

For every $P\in\mathscr P_p$, every distinct-weight configuration, and every $(p-1)$-subset $J$,

$$
\boxed{
[\star(h(a)R_p[P](a))]_J
=-\frac{p!p}{2p-1}\,[R_{p-1}(a)]_J\,\Psi_pP(a_J).
}
\tag{2}
$$

In particular, the factor after $[R_{p-1}]_J$ depends only on the weights indexed by $J$. The weights in its complement disappear from the divided symmetrization exactly, without setting ambient symmetric parameters to zero.

### Reduction to pure symmetric tensors

The polynomials

$$
P_Q(X)=\prod_{i=1}^p Q(x_i),\qquad \deg Q\le p-1,
\tag{3}
$$

span $\mathscr P_p$: this is the ordinary fact that pure powers span $\operatorname{Sym}^p(\mathbb C[t]_{\le p-1})$ in characteristic zero. It therefore suffices to establish (2) on (3).

Write $Q(t)=\sum_{r=0}^{p-1}q_rt^r$. On such a pure tensor, (1) says

$$
\Psi_pP_Q(Y)=\left(\prod_{j=1}^{p-1}Q(y_j)\right)
\sum_{r=0}^{p-1}q_r\frac{e_r(Y^{[2]})}{\binom{2p-2}{r}}.
\tag{4}
$$

### Sylvester resultant identity

For a $2p$-element alphabet $S$ and polynomials $A,B$ of degree at most $p$, let

$$
\mathcal L_S(G)=\sum_{\substack{I\subset S\\|I|=p}}
\frac{G(a_I,a_{S\setminus I})}
{\prod_{i\in I,k\in S\setminus I}(a_i-a_k)}.
$$

Then

$$
\boxed{
\mathcal L_S\!\left(\prod_{i\in I}A(a_i)
\prod_{k\in S\setminus I}B(a_k)\right)
=\operatorname{Res}_{p,p}(A,B).
}
\tag{5}
$$

The subscript means that both polynomials are homogenized to the specified nominal degree $p$. This convention matters when an actual leading coefficient vanishes.

To prove (5), form the evaluation matrix whose two sets of columns are $t^rA(t)$ and $t^rB(t)$ for $0\le r<p$. Its determinant, divided by the Vandermonde of $S$, is its coefficient determinant in degrees $0,\ldots,2p-1$, since every column has degree at most $2p-1$. With columns ordered as the $A$ block followed by the $B$ block and coefficient rows in ascending degree, this coefficient determinant is $(-1)^{p^2}\operatorname{Res}_{p,p}(A,B)$. Laplace expansion gives the same factor $(-1)^{p^2}$ times the left side, so the two signs cancel. The normalization can also be checked at $A=t^p,B=1$, for which both sides equal one. Thus (5) is an identity independent of $S$.

### Projector and beta integral

The actual primitive projector gives

$$
h_I=\frac{p!}{2}\sum_{r=0}^p
\frac{(-1)^{p-r}}{\binom{2p-1}{p-r}}
 e_r(a_I)e_{p-r}(a_{I^c}).
\tag{6}
$$

Use the elementary beta identity

$$
\frac1{\binom{2p-1}{k}}
=2p\int_0^1 t^k(1-t)^{2p-1-k}\,dt.
$$

For $c=t/(1-t)$, equation (6) becomes the coefficient formula

$$
h_I=p!p\int_0^1(1-t)^{2p-1}[u^p]
\prod_{i\in I}(1+ua_i)
\prod_{k\in I^c}(1-cu a_k)\,dt.
\tag{7}
$$

Only finitely many polynomial coefficients are involved. The apparent denominator at $t=1$ cancels to the integrable powers displayed below.

Fix $J$, put $S=J^c$ and $P_J(v)=\prod_{j\in J}(v-a_j)$. The preceding interpolation note gives exactly

$$
[\star(hR_p[P_Q])]_J
=-[R_{p-1}]_J\,
\mathcal L_S\!\left(h_I\prod_{i\in I}P_J(a_i)
\prod_{k\in S\setminus I}Q(a_k)\right).
\tag{8}
$$

In (7)-(8), use (5) with

$$
A(v)=P_J(v)(1+uv),\qquad B(v)=Q(v)(1-cu v).
$$

Resultant multiplicativity, with nominal degrees $(p-1,p-1)$ for $P_J,Q$, gives

$$
\begin{aligned}
\operatorname{Res}_{p,p}(A,B)
={}&\left(\prod_{j\in J}Q(a_j)\right)
\left(\prod_{j\in J}(1-cu a_j)\right)\\
&\times u^{p-1}Q(-1/u)\times u(1+c).
\end{aligned}
\tag{9}
$$

Here $u^{p-1}Q(-1/u)$ is the homogeneous resultant of $1+uv$ and the nominal degree-$(p-1)$ polynomial $Q$. It remains the correct factor when $\deg Q<p-1$. This also supplies the right normalization for $Q=1$.

There is one additional factor $\prod_{j\in J}(1-cu a_j)$ from (7). Therefore the divided symmetrization in (8) is

$$
p!p\left(\prod_{j\in J}Q(a_j)\right)
\int_0^1(1-t)^{2p-1}(1+c)
[u^0]\!\left(Q(-1/u)\prod_{j\in J}(1-cu a_j)^2\right)dt.
\tag{10}
$$

Taking the constant coefficient yields

$$
[u^0]\!\left(Q(-1/u)\prod_{j\in J}(1-cu a_j)^2\right)
=\sum_{r=0}^{p-1}q_r c^r e_r(a_J^{[2]}).
$$

The remaining integral is

$$
\int_0^1(1-t)^{2p-1}(1+c)c^r\,dt
=\int_0^1t^r(1-t)^{2p-2-r}\,dt
=\frac1{(2p-1)\binom{2p-2}{r}}.
\tag{11}
$$

Equations (4), (8), (10) and (11) prove (2) on the spanning set (3), hence on all of $\mathscr P_p$.

## Exact kernel and constant rank on the distinct locus

Let $\mathscr Q_p$ denote the symmetric polynomials in $p-1$ variables of degree at most $p+1$ in each variable. Evaluation on all $(p-1)$-subsets of $m$ distinct weights is injective on $\mathscr Q_p$.

Indeed, the Schur polynomials indexed by the rectangle $((p+1)^{p-1})$ form a basis. Multiplying their evaluations on each subset by its nonzero Vandermonde gives the minors of the $m\times2p$ Vandermonde matrix with exponent columns $0,\ldots,2p-1$. This matrix has full column rank because $m=3p-1\ge2p$. Its $(p-1)$st exterior power is injective. Removing the nonzero row factors proves the claim.

The same argument already established the injectivity of $R_p[-](a)$ on $\mathscr P_p$. Every coefficient $[R_{p-1}]_J$ is nonzero on the distinct locus. Consequently (2) proves

$$
\boxed{
\ker\!\left(M(a)|_{R_p[\mathscr P_p](a)}\right)
=R_p[\ker\Psi_p](a),
\qquad
\operatorname{rank}\!\left(M(a)|_{R_p[\mathscr P_p](a)}\right)
=\operatorname{rank}\Psi_p.
}
\tag{12}
$$

This holds for **every** pairwise-distinct configuration, not only a generic one. Thus the structured rank and kernel are independent of the ambient weights after the explicit rational-Vandermonde identification.

The entire rectangle restriction is injective exactly when $\Psi_p$ is injective. Any nonzero vector in $\ker\Psi_p$ would instead give an explicit nonzero kernel vector of the full actual projected-power multiplier at every distinct-weight configuration, proving $c_p=0$ for that parameter. At present neither outcome is asserted.

Even if $\Psi_p$ is injective for every $p$, its domain dimension $\binom{2p-1}{p}$ is smaller than the full source dimension $\binom{3p-1}{p-1}$. That would yield a uniform distinct-weight rank theorem, not full determinant nonvanishing by itself.

## Structural property and a positivity limitation

The operator preserves total degree and commutes with simultaneous translation. The moment translation identity is

$$
\frac{e_r((Y+b)^{[2]})}{\binom{2p-2}{r}}
=\sum_{k=0}^r\binom rk b^{r-k}
\frac{e_k(Y^{[2]})}{\binom{2p-2}{k}}.
\tag{13}
$$

It follows by choosing which factors supply the shift in the elementary symmetric polynomial. This identity makes the translation covariance in (1) literal.

Put $n=p-1$ and $\mu_r=e_r(Y^{[2]})/\binom{2n}{r}$. For real $Y$ and $n\ge2$,

$$
\mu_1=\frac{\sum_i y_i}{n},\qquad
\mu_2-\mu_1^2
=-\frac{n\sum_i y_i^2-(\sum_i y_i)^2}{n^2(2n-1)}.
\tag{14}
$$

The right side is strictly negative unless all $y_i$ coincide. Therefore these moments cannot be the moments of a positive real probability measure in the generic real configuration. A positivity proof based on treating (1) as an average of real evaluations is invalid.

Equivalently, on degrees at most $n$, the moment functional is the algebraic continuation of the Dirichlet moment formula with all parameters equal to $-2$:

$$
\mu_r=\frac{r!}{(-2n)_r}
\sum_{r_1+\cdots+r_n=r}
\prod_i\frac{(-2)_{r_i}}{r_i!}y_i^{r_i}.
$$

The denominator is nonzero in this degree range, and each $(-2)_{r_i}$ vanishes for $r_i>2$. This is an algebraic identity, not a convergent positive Dirichlet integral. It suggests a negative-parameter symmetric-function operator, but no Jack-polynomial diagonalization or injectivity theorem is imported.

## A precise polar and an actual SL2-covariant family

The same moments have a useful binary-form expression. Put $n=p-1$ and $Q_Y(t)=\prod_{i=1}^n(t-y_i)$. Direct coefficient differentiation gives

$$
\boxed{
\sum_{r=0}^n(-1)^r\binom nr\mu_r(Y)t^{n-r}
=\frac{n!}{(2n)!}\frac{d^n}{dt^n}Q_Y(t)^2.
}
\tag{15}
$$

Indeed, the coefficient equality is

$$
\frac{\binom nr}{\binom{2n}{r}}
=\frac{n!(2n-r)!}{(n-r)!(2n)!}.
$$

This is the precise polar of the binary square that enters the actual tensor; it does not assert an abstract isomorphism is the desired operator.

Extend $\mu_j=e_j(Y^{[2]})/\binom{2n}{j}$ to $0\le j\le2n$. Define, on the same source space,

$$
\Psi^{(k)}P(Y)=\sum_{r=0}^n\mu_{r+k}(Y)[x^r]P(Y,x),
\qquad 0\le k\le n.
$$

The original operator is $\Psi^{(0)}=\Psi_p$. Every output still has separate degree at most $n+2$.

For the $n+1$ input variables $X$ and the $n$ output variables $Y$, use the differential operators

$$
\mathsf e_X=\sum_i\partial_{X_i},\qquad
\mathsf f_X=\sum_i(X_i^2\partial_{X_i}-nX_i),
$$

$$
\mathsf e_Y=\sum_i\partial_{Y_i},\qquad
\mathsf f_Y=\sum_i(Y_i^2\partial_{Y_i}-(n+2)Y_i).
$$

These are the usual polynomial realizations of the two SL2 root operators, up to a common sign convention, on the indicated bounded-degree spaces. The exact intertwining identities are

$$
\boxed{
\mathsf e_Y\Psi^{(k)}-\Psi^{(k)}\mathsf e_X
=k\Psi^{(k-1)},
}
\tag{16}
$$

$$
\boxed{
\mathsf f_Y\Psi^{(k)}-\Psi^{(k)}\mathsf f_X
=-(n-k)\Psi^{(k+1)}.
}
\tag{17}
$$

The zero coefficients at the endpoints remove the undefined neighboring operators.

For a direct proof, the elementary-symmetric identities give

$$
\sum_i\partial_{Y_i}\mu_j=j\mu_{j-1},
$$

$$
\sum_iY_i^2\partial_{Y_i}\mu_j
=2e_1(Y)\mu_j-(2n-j)\mu_{j+1}.
$$

Insert $P(Y,x)=\sum_{r=0}^n c_r(Y)x^r$. In (16), the derivatives of $c_r$ cancel and the remaining coefficient is $(r+k)-r=k$. In (17), the coefficients of $e_1(Y)c_r$ cancel and the remaining coefficient of $\mu_{r+k+1}c_r$ is $-(2n-r-k)-(r-n)=-(n-k)$. This proves both identities without an imported representation theorem.

Consequently the linear map defined by $P\otimes t^k\mapsto\Psi^{(k)}P$ is an actual SL2-equivariant map

$$
\operatorname{Sym}^{n+1}(\operatorname{Sym}^n\mathbb C^2)
\otimes\operatorname{Sym}^n\mathbb C^2
\longrightarrow
\operatorname{Sym}^{n}(\operatorname{Sym}^{n+2}\mathbb C^2).
$$

This identifies a concrete covariant family containing the desired operator. It does not establish injectivity of its $k=0$ component. No injectivity claim is inferred from the representation notation.

There is nevertheless an exact reduction of the kernel test:

$$
\boxed{\Psi_p\text{ is injective}
\quad\Longleftrightarrow\quad
\Psi_p|_{\ker\mathsf e_X}\text{ is injective}.}
\tag{18}
$$

Equation (16) at $k=0$ makes $\ker\Psi_p$ invariant under $\mathsf e_X$. This differentiation operator is nilpotent on the finite-dimensional source. Every nonzero invariant kernel therefore contains a nonzero vector annihilated by $\mathsf e_X$: apply the largest power that leaves a chosen nonzero vector nonzero. The converse implication is immediate. Thus it suffices to test the actual operator on translation-invariant input polynomials; its injectivity there is still unproved.

## Remaining obligation

The previously tentative moment profile is now an exact actual-operator formula. The remaining rectangle problem is a parameter-free injectivity question for (1). The degree bound, evaluation injectivity and normalization are all proved. No evaluation at selected physical instances, no numerical ranks, and no generic-matrix replacement enter the derivation.

No external literature result is needed for the proof. The only ingredients beyond the preceding interpolation note are the Sylvester determinant, pure-power polarization, elementary beta integration and Vandermonde exterior powers.

## Fourth-batch follow-up

The [degree-band theorem](projected-power-degree-band.md) proves injectivity of (1) in every homogeneous degree $d\le\lceil p/2\rceil$, uniformly for $p\ge2$. Together with (18), it confines any nonzero kernel to a translation-invariant homogeneous vector of degree at least $\lceil p/2\rceil+1$. The [symmetrization obstruction](rectangle-symmetrization-obstruction.md) excludes one proposed factorization of the complete covariant family and gives a separate faithful centered-evaluation comparison. Full injectivity of (1) and its relation to that comparison remain open.
