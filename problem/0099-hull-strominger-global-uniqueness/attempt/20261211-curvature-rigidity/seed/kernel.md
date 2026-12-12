# A finite-rank curvature kernel in two variables

## Local statement

Let \(t,z\) be independent complex variables on a product of disks. Write \(x,b\) for smooth complex functions of \(t,\bar t\) and \(Y\) for a smooth complex function of \(z,\bar z\). Put
\[
 K=\begin{pmatrix}b&x\\-Y&1\end{pmatrix},
 \qquad H=b/x,\qquad s=H+Y,\qquad d=\det K=xs .
\]
Use subscripts for complex partial derivatives and set
\[
 A=H_t H_{\bar t},\quad P=H_{t\bar t},\quad
 U=(\log x)_t,\quad L=(\log x)_{t\bar t},\qquad
 B=Y_zY_{\bar z},\quad Q=Y_{z\bar z}.
\]
Assume \(x,A,B\) are nonzero on the respective disks, possibly after shrinking. No positivity of \(K\) or reality of the functions is required. On \(s\ne0\), let \(S=\bar\partial(K^{-1}\partial K)=\sum S_{i\bar j}\,dz_i\wedge d\bar z_j\), and put
\[
 \mathcal R(K)=\operatorname{tr}(S_{t\bar t}S_{z\bar z}
                               -S_{t\bar z}S_{z\bar t})
       +\operatorname{tr}S_{t\bar t}\operatorname{tr}S_{z\bar z}
       -\operatorname{tr}S_{t\bar z}\operatorname{tr}S_{z\bar t}.
\]
Suppose \(\mathcal R(K)\) is a sum of finitely many products of a function of \(t,\bar t\) with a function of \(z,\bar z\), valid for all pairs with \(s\ne0\). Then
\[
 Q/B=R(Y),\qquad R'+R^2=0
\]
for a rational function \(R\). Thus either \(Q=0\) or \(R(Y)=1/(Y-Y_0)\) for a constant \(Y_0\) outside the attained range. This is a local assertion and does not require the maps to have open image in the complex plane.

## Trace calculation

At an evaluation point subtract \(x\) times the second row from the first row and add \(Y\) times the second column to the first column, freezing both multipliers at that point. These constant operations conjugate the curvature by the right multiplication matrix. The value of the transformed \(K\) is \(\operatorname{diag}(d,1)\). Its first derivatives have entries \(d_i,x_i,-Y_i,0\) in row order and its second derivatives have upper-left entry \(d_{i\bar j}-x_iY_{\bar j}-x_{\bar j}Y_i\). Accordingly
\[
 S_{i\bar j}=
 \begin{pmatrix}
  -(\log d)_{i\bar j}+x_iY_{\bar j}/d
    &d_{\bar j}x_i/d^2-x_{i\bar j}/d\\
  -Y_{\bar j}d_i/d+Y_{i\bar j}
    &-Y_{\bar j}x_i/d
 \end{pmatrix}
\]
in the transformed frame. All logarithms here enter only through their derivatives. The product of traces contributes the determinant of the two-variable complex Hessian of \(\log d\). Subtracting twice this determinant from the full expression leaves
\[
 \left(-L/s+U H_{\bar t}/s^2\right)(Q-B/s)
 -U H_{\bar t}B/s^3 .
\]
Indeed the first term comes from the upper-right entry of \(S_{t\bar t}\) times the lower-left entry of \(S_{z\bar z}\). The second comes from \(x_tY_{\bar z}(\log d)_{z\bar t}/d\). Since
\[
 \det((\log d)_{i\bar j})=
 L(Q/s-B/s^2)+PQ/s^2-(PB+AQ)/s^3 ,
\]
we obtain
\[
 \boxed{\quad
 \mathcal R(K)=L(Q/s-B/s^2)
 +(2P+U H_{\bar t})Q/s^2
 -2\{AQ+(P+U H_{\bar t})B\}/s^3 .
 \quad}
 \tag{1}
\]

## Moving poles

After division by \(B\), the function (1) belongs for each fixed \(t\) to a fixed finite span of functions of \(z,\bar z\), away from \(s=0\). Denote an upper bound on the number of product terms by \(N\). Pick \(N+1\) points in the first disk giving distinct values \(H_j\) of \(H\). There is a nontrivial constant relation among the coefficient vectors of these \(N+1\) functions in the finite sum. Substituting (1) into the relation gives
\[
 f(Y)Q/B+g(Y)=0
\]
for rational functions \(f,g\), except where \(Y=-H_j\). The function \(f\) cannot vanish identically. Each of the original coefficients of \(Q/B\) has its own pole of order three at \(Y=-H_j\), since \(A\ne0\). Thus \(Q/B=R(Y)\) with \(R=-g/f\) except for finitely many values of \(Y\). Because \(Y\) has nowhere zero differential and \(Q/B\) is smooth, any attained pole would be impossible by continuity. The identity extends across all omitted attained values.

Now substitute \(R(Y)\) for \(Q/B\) in (1) divided by \(B\). Apart from finitely many \(H\)-values the moving pole at \(Y=-H\) must cancel completely. Otherwise choose \(N+1\) distinct such poles away from the fixed poles of \(R\). The corresponding rational functions of \(Y\) are linearly independent by their distinct poles. The finite sum gives a relation valid at infinitely many attained \(Y\)-values, hence an identity of rational functions, a contradiction.

Put \(W=U H_{\bar t}\). Vanishing of the three Laurent coefficients at the moving pole gives
\[
 AR+P+W=0,\qquad
 -2AR'+(2P+W)R-L=0,\qquad
 -AR''+(2P+W)R'+LR=0,
 \tag{2}
\]
with \(R\) and its derivatives evaluated at \(-H\). These identities hold on the open set obtained by removing finitely many \(H\)-values.

## Rational classification

Suppose \(J=R'+R^2\) is not identically zero. On omitting the finitely many zeros and poles of \(J\), set \(r=J'/J\). Eliminating \(W,L\) from (2) gives
\[
 (P-AR)J=A J',\qquad
 \frac PA=R+r,\qquad \frac U{H_t}=-2R-r,\qquad
 \frac LA=rR-2R'.
\]
Differentiate \(U=(-2R-r)H_t\) by \(\partial_{\bar t}\), remembering that the argument is \(-H\). As \(L=\partial_{\bar t}U\), this yields
\[
 r'-r^2-4Rr+4R'-2R^2=0 .
 \tag{3}
\]
The identity holds as a rational identity in one variable because \(H\) takes infinitely many values on the open set under consideration.

Any finite pole of \(R\) of order greater than one is excluded by \(-2R^2\) in (3), since \(r\) has only simple poles. At a simple pole of \(R\) of residue \(\lambda\ne1\), the residue of \(r\) is \(-2\). The coefficient at order minus two in (3) is then \(-2(\lambda-1)^2\), a contradiction. At a simple pole of residue one the order \(k\) of \(J\) is at least \(-1\), so \(r\) has residue \(k\) there, including zero in the regular case. The coefficient at order minus two now equals \(-(k+2)(k+3)\), again impossible. Thus \(R\) is a polynomial. Since \(r=O(1/Y)\) at infinity, the highest power in (3) excludes every nonzero polynomial \(R\). This contradicts \(J\not\equiv0\), and proves \(R'+R^2=0\) as claimed.
