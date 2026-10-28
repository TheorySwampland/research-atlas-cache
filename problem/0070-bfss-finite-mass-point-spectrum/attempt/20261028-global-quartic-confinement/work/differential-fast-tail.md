# Differential control on the exponentially small fast tail

## Result

The exponentially small fast-tail observation also controls the original Cartesian gradient there. This provides a weighted first-order differential estimate, rather than only a small norm for the discarded vector.

Use the notation and original domains of [global quartic observation](global-quartic-observation.md) and [fast-tail source](fast-tail-source.md). Thus

\[
 t=V/\rho,\quad \rho=(1+r^2)^{1/2},\quad
 C=\kappa_N+E+\tfrac1{32},\quad T=8C/3,\quad
 f(t)=\tfrac14(t-T)_+.
\]

On the entire original physical or canonical low spectral range,

\[
 \boxed{\quad
 \|\rho^{-1/2}e^{f(t)}\nabla P_E\|\le4\sqrt C.
 \quad}
 \tag{1}
\]

The gradient in (1) is the original distributional Cartesian derivative, with all physical fermion components. It is not a derivative after projection into a fast ground line.

For an actual parent ordered-root partition, put

\[
 w_j=\mathbf1_{\{r\ge R,\,\tau_j\ge b\}}a_j,
 \qquad A=512\sqrt2 N^3/b^2,\qquad L=R/A.
\]

For s>=0, R>=1, and L>=max(T,4s+2),

\[
 \boxed{\quad
 \left\|\left(r^s w_j\nabla P_E\right)_j\right\|^2
 \le16\sqrt2\,C R^{2s+1}e^{-(L-T)/2}.
 \quad}
 \tag{2}
\]

This contains no moment of the input radius and no chart-count factor. It leaves the low-energy good-fast region unconstrained.

## 1. Retain the kinetic term in spectral absorption

The damped localization proof for the affine phase gives both

\[
 \|e^{f(t)}P_E\|^2\le2
\]

and, before discarding either positive term,

\[
 \tfrac12\|\nabla(\rho^{-1/2}e^{f(t)}u)\|^2
 +\tfrac34\int t e^{2f(t)}|u|^2
 \le2C\|u\|^2,
 \qquad u\in\operatorname{Ran}P_E.
 \tag{3}
\]

The proof first uses f_L=min(f,L). The spectral term is bounded by the compressed operator norm as in the companion note, not by commuting the weight and H. The uniform estimate passes to f by monotone convergence of positive integrals and weak H1 compactness of the damped vectors.

For a unit u, equation (3) yields

\[
 \|\nabla(\rho^{-1/2}e^f u)\|\le2\sqrt C,
 \qquad \|t^{1/2}e^fu\|\le\sqrt{8C/3}.
 \tag{4}
\]

The force bound |nabla t|^2<=8V and f'<=1/4 imply

\[
 \|\rho^{-1/2}e^f(\nabla f)u\|
 \le\sqrt{4C/3}.
\]

The damping derivative satisfies

\[
 \|\rho^{-1/2}e^f\nabla\log(\rho^{-1/2})u\|
 \le\sqrt2/4.
\]

Expand the distributional derivative in (4) and use the triangle inequality. Since C>=8 for N>=2,

\[
 2\sqrt C+\sqrt{4C/3}+\sqrt2/4\le4\sqrt C.
\]

This proves (1). The proof applies to vector-valued derivatives even though their individual components need not satisfy the physical gauge constraint; the physical nonnegativity was used on the scalar-damped vector, not on each derivative component.

## 2. Pay every positive radius weight on the removed region

On the actual bad-fast region, the geometric inequality already proved in the companion note is

\[
 r\le A t,\qquad t\ge L,\qquad \rho\le\sqrt2r.
\]

Thus, using sum_j |a_j|^2<=1,

\[
 \sum_j\|r^s w_j\nabla u\|^2
 \le\left[\sqrt2 A^{2s+1}
       \sup_{x\ge L}x^{2s+1}e^{-(x-T)/2}\right]
       \|\rho^{-1/2}e^f\nabla u\|^2.
\]

For L>=max(T,4s+2), the scalar factor is largest at L. Equation (1) then gives (2), since A L=R. No derivative of w_j has been taken in this observation statement.

For the spectator-adapted active-child geometry in the companion note, rho<=Omega<=A_{n,delta,b}t. The same argument gives

\[
 \left\|\left(\Omega^s w_j\nabla P_E\right)_j\right\|^2
 \le16 C R^{2s+1}e^{-(R/A_{n,\delta,b}-T)/2}
\]

under the corresponding threshold and partition hypotheses. The factor sqrt(2) is unnecessary there because rho<=Omega.

## 3. A precise differential application

Suppose, on the same charts, a family of first-order differential expressions has principal rows B_j(X) satisfying

\[
 |B_j(X)\xi|\le B_N r^m|\xi|
\]

for the full Cartesian derivative vector xi, with m>=0 fixed and a stated finite B_N. Then (2) with s replaced by s+m gives

\[
 \left\|\left(r^s w_j B_j(X)\nabla P_E\right)_j\right\|
 \le4\,2^{1/4}B_N\sqrt C\,
 R^{s+m+1/2}e^{-(L-T)/4},
 \tag{5}
\]

provided L>=max(T,4(s+m)+2). Zeroth-order rows with analogous polynomial bounds are paid by the norm or curvature-tail theorem. Thus polynomially bounded local differential remainders genuinely supported in the bad-fast region can be estimated without an unknown positive position moment.

This does not establish such a coefficient bound for an arbitrary nonlocal row, and it does not replace a momentum on the retained good-fast component by a small quantity. In particular a projected Gaussian line, an inherited cross-tree integral, or a hard spectral projection cannot be inserted into (5) without its own mapping theorem. The original source row and exact operator order must first identify where its differential coefficients live.

The point-spectrum target remains open. The new content is a usable local differential estimate for the exponentially removed region, complementary to the explicitly proved fast-gate source row.

This is a forward analytical derivation with no computed example, rank scan, or independent review stage.
