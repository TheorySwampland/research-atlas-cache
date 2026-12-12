# No directed three-cycle and the full separated theorem

## Result

On any complex three-torus let the balanced matrix in the [row convention](separated.md) be a constant Hermitian matrix plus three arbitrary smooth Hermitian matrix profiles, each depending on just one of the three complex linear coordinates and its conjugate. Every smooth positive solution of [#99](../../../problem.md) in this family, at any positive coupling, equals the reference pair.

The [single stationary point theorem](separated.md) removes any case with a profile having zero real differential at a point. The [constant-entry theorem](constant-entry.md) removes any case with a constant diagonal entry. By [the exclusion of reverse arrows](mutual.md), the only graph still possible has one directed cycle. We prove it impossible below. No algebraic or analytic hypothesis on the smooth profiles is needed.

## Plane and mixed equations

Use \(z,y,t\) for the three complex coordinates. After relabeling our remaining matrix has the form
\[
 H=
 \begin{pmatrix}
 a(t)&w(t)&\bar v(y)\\
 \bar w(t)&b(z)&u(z)\\
 v(y)&\bar u(z)&d(y)
 \end{pmatrix}.
 \tag{1}
\]
Each argument includes its complex conjugate. All profiles are periodic on their respective coordinate lines by the argument in [the separated theorem](separated.md). Each of \(a,b,d\) is positive and nonconstant. Each of \((a,w),(b,u),(d,v)\) has nowhere vanishing real differential. Thus \(u,v,w\) are nonconstant as well.

Write \(G=\operatorname{adj}H\) for the form matrix, and \(S_{i\bar j}\) for the coefficients of \(\bar\partial(H^{-1}\partial H)\). Let \(\Delta_z=\partial_z\partial_{\bar z}\) and similarly for the other variables. Define
\[
 f(A,B)=\operatorname{tr}(AB)+\operatorname{tr}A\operatorname{tr}B,\qquad
 \mathcal R_{zy}=f(S_{z\bar z},S_{y\bar y})-f(S_{z\bar y},S_{y\bar z}).
\]
With the gauge curvature zero, the plane equation from [the cofactor calculation](off-diagonal.md) is
\[
 b\,\Delta_y d-2\operatorname{Re}(u_z v_{\bar y})=-2\alpha'\mathcal R_{zy}.
 \tag{2}
\]
The mixed coefficient with holomorphic indices \(z,y\) and antiholomorphic indices \(z,t\) gives
\[
 -a\,\Delta_z u+b_{\bar z}\partial_y\bar v
 =-2\alpha'\big(f(S_{z\bar z},S_{y\bar t})-f(S_{z\bar t},S_{y\bar z})\big).
 \tag{3}
\]
Indeed its left member is
\(\Delta_z G_{23}-\partial_z\partial_{\bar t}G_{21}
-\partial_y\partial_{\bar z}G_{13}+\partial_y\partial_{\bar t}G_{11}\).
Use \(G_{23}=\bar w\bar v-au,\ G_{21}=uv-d\bar w,\ G_{13}=wu-b\bar v,\ G_{11}=bd-|u|^2\). The curvature convention behind (2) and (3) is (3) of [the mutual-dependence proof](mutual.md).

At fixed \(z,t\), the right side of (3) is the evaluation on \(\partial_y\) of a one-form \(\Gamma\) in the three formal variables \(d,v,s=\bar v\). It is a polynomial in the entries of \(N=H^{-1}\) and linear in their differentials, with coefficients depending on the fixed \(z,t\) jets. To check this use
\[
 S_{j\bar k}=N H_{\bar k}N H_j-N H_{j\bar k}.
\]
In the two terms containing \(H_y\), the mixed second derivative is zero, and inside every trace \(H_y\) has adjacent factors \(N\) on both sides, by cycling the trace. Replace \(N H_y N\) by \(-\partial_y N\). This proves the claim including the products of traces. It implies that \(\Gamma\) extends regularly along a complex curve branch wherever the entries of \(N\) do.

## No profile contained in a finite union of curves

Suppose the \(y\)-profile is contained in a finite union of algebraic curves and points in the complex coordinates \(d,v,s\). Since \(s\) is nonconstant, we can choose an open patch of nonzero differential of \(s\) mapping into the smooth locus of a single irreducible curve, with \(s\) nonconstant there. Indeed away from finitely many intersection and singular points the curve is locally unique. Use its smooth projective normalization. The nonconstant meromorphic function \(s\) has a pole on this compact curve. We only use the basic facts that a rational function on a curve has a Laurent expansion in a local parameter of its normalization, and that a meromorphic differential vanishing on an infinite set with an ordinary accumulation point vanishes identically.

At a pole of \(s\), take the largest pole order among \(d,v,s,vs\), multiply all four functions by that power of the local parameter and take limits. They have the form \((\lambda,0,\rho,\mu)\ne0\), since any pole of \(v\) would be strictly smaller in order than the pole of \(vs\). The corresponding leading determinant coefficient of \(H\) is
\[
 D_*=(ab-|w|^2)\lambda+\rho\bar w\bar u-b\mu .
 \tag{4}
\]
All entries of the adjugate have at most this maximal order, so if \(D_*\ne0\), all entries of \(N\) extend holomorphically across this point.

Some pair with \(db\ne0,\ da\ne0\) has \(D_*\ne0\). Otherwise (4) vanishes on this whole product. If \(\rho=0\), varying \(b\) gives \(\lambda a-\mu=0\) for every \(da\ne0\), contradicting variation of \(a\) and nontriviality. If \(\rho\ne0\), choose \(t\) with \(da\ne0,\ w\ne0\). Such a point exists because if \(w=0\) throughout \(da\ne0\), a boundary point of that open set has \(da=dw=0\). The vanishing of (4) then makes \(\bar u\) an affine function of \(b\) on \(db\ne0\), and a boundary point gives \(db=du=0\). The boundaries used here are nonempty since a nonconstant periodic real function has extrema and also points of nonzero differential.

Fix such a \(z\) and two nearby \(t_1,t_2\) with \(a_1\ne a_2\) and \(D_*\ne0\) at both. Apply (3) at these two points, multiply respectively by \(a_2,a_1\) and subtract. The result on the curve is
\[
 (a_2-a_1)b_{\bar z}\,ds=a_2\Gamma_1-a_1\Gamma_2 .
 \tag{5}
\]
Indeed the two sides evaluated on the image of \(\partial_y\) agree on the original patch, and that image is a nonzero complex tangent to the curve. To see the nonvanishing, the three coordinates are \(d,v,\bar v\) with \(d\) real, so their \(\partial_y\) derivatives cannot all vanish where the real differential of the profile is nonzero. Thus (5) holds as a meromorphic differential identity. At the chosen pole its right side is regular, but \(ds\) has a pole and its multiplier is nonzero. This contradiction applies to any of the three profiles by cyclic permutation.

## A surface gives a two-by-two limit

It follows that the complex Zariski closure of each profile has dimension at least two. For the third profile in the variables \(a,w,s=\bar w\), select an irreducible component of dimension at least two. It is preserved by the real structure \((a,w,s)\mapsto(\bar a,\bar s,\bar w)\), since the actual real points are Zariski dense off the other components. If \(a\) is nonconstant on this component, at least one of the projections to \((a,w)\) or \((a,s)\) must have dimension two. Otherwise both \(w,s\) are algebraic over \(\mathbb C(a)\), contradicting the dimension. By the real structure both projections have dimension two. Therefore we can fix \(a\) at a finite complex value and find a sequence on the component with \(w\to\infty\). For example, in dimension two the component is an irreducible hypersurface in \(\mathbb C^3\) whose equation has positive degree in \(s\). At a generic fixed \(a\) it can be solved for \(s\) for all but finitely many \(w\). If \(a\) is constant the component is the entire coordinate plane and the same conclusion holds. Dimension three is immediate.

For each fixed \(z,y\), (2) after clearing denominators is a polynomial identity on the Zariski closure, so holds along this same sequence. Pass to a subsequence where \(s\) diverges in modulus or \(s\to c\in\mathbb C\). In the first case \(N\to e_3e_3^t/d\) with the derivatives needed in \(z,y\), since \(-wsd\) dominates the determinant. As in [the off-diagonal proof](off-diagonal.md), curvature traces then reduce to those of the line metric \(d(y)\), with zero curvature square. Integrating (2) over \(z\) forces \(d\) constant, a contradiction.

If \(s\to c\), the limit after swapping the first two columns and taking the Schur complement of the large entry \(w\) is the block
\[
 K_0=\begin{pmatrix}c&u(z)\\v(y)&d(y)\end{pmatrix}.
\]
Consequently (2) holds with \(\mathcal R_{zy}(K_0)\) on its right wherever the block is invertible. In fact the inverse of the column-swapped matrix tends to zero off the complementary block, with limit \(K_0^{-1}\) on that block. The connection matrices have image in that subspace in the limit and restrict to \(K_0^{-1}\partial K_0\). Smooth local convergence gives the same reduction for curvature traces. The constant permutation does not change them.

## The limit cannot have \(c\ne0\)

Swap the two rows and columns in \(K_0\) and divide the last row by \(c\). The block becomes
\[
 K=\begin{pmatrix}d&v\\-Y&1\end{pmatrix},\qquad Y=-u/c.
\]
It has the form of [the finite-rank kernel](kernel.md) with \(t\) there denoted here by \(y\), \(x=v\), \(H_*=d/v\) where \(v\ne0\), and \(s_*=H_*+Y\). The left side of (2) is a sum of at most three separated products. Both \(v\) and \(Y\) are nonconstant.

If \(v/d\) were constant, any extremum of \(d\) would give a stationary second profile. There is an open disk on which \(v\ne0\) and \((H_*)_y(H_*)_{\bar y}\ne0\). Indeed if the product of the two complex first derivatives of a smooth complex function vanishes everywhere, the function is locally holomorphic or antiholomorphic where its differential is nonzero. It is harmonic there and in the interior of the critical set, hence everywhere by continuity. Apply this observation to the periodic function \(v/d\). For the same reason \(B=Y_zY_{\bar z}\) is nonzero on some open disk.

By [the kernel lemma](kernel.md), \(Q=\Delta_z Y\) either vanishes or satisfies
\[
 (Y-Y_0)Q=B
 \tag{6}
\]
for a constant \(Y_0\). The same alternative with the same rational function holds over the entire set \(B\ne0\). In fact one can choose the same four points of the first disk and the same relation among the three coefficients of (2) throughout the \(z\)-torus, as in the moving-pole argument of that lemma. This determines \(Q/B\) away from finitely many \(Y\)-values. On \(B\ne0\) the map \(Y\) has nonzero real differential and continuity suffices. In the interior of \(B=0\), \(Q=0\) by the local holomorphic or antiholomorphic argument. Thus the alternative extends to the entire torus. The first possibility would make \(Y\) constant. In the other case \(\log|Y-Y_0|\) is harmonic wherever finite. Its maximum is attained there, so the maximum set is open and closed and \(Y-Y_0\) has constant positive modulus. Moreover \(\partial_z\log(Y-Y_0)\) and \(\partial_{\bar z}\log(Y-Y_0)\) are respectively holomorphic and antiholomorphic periodic functions, hence constant. Therefore \(Y-Y_0\) is a constant times a nontrivial unitary character, \(B\) is a nonzero constant times \((Y-Y_0)^2\), and \(Q\) is the same constant times \(Y-Y_0\).

At every fixed \(y\) with \(v\ne0\), the expression (1) of [the kernel calculation](kernel.md) is now a rational function of \(Y\) with only possible pole \(-H_*(y)\), and it tends to zero at infinity. In particular the two leading constants in \(Q/s_*-B/s_*^2\) cancel. Except for finitely many \(H_*\)-values, this moving pole cancels as well, by the same finite-rank argument using (2) on infinitely many \(Y\)-values. The expression is then identically zero. Integrating (2) over \(z\) gives \(\Delta_y d=0\) at these points. The omission of \(s_*=0\) in the original identity causes no problem since a nonconstant character is not constant on any open set.

On an open region where \(H_*\) is one of the exceptional constants, the expression reduces to
\((\Delta_y\log v)\Delta_z\log(H_*+Y)\). If \(H_*=-Y_0\), the second factor is zero. If \(H_*+Y\) has a zero but \(H_*\ne-Y_0\), then the second factor is unbounded near the zero by the formula \(Q/s_*-B/s_*^2\) and \(B\ne0\), so its prefactor must vanish. Otherwise the second factor has integral zero as the derivative of a globally defined logarithmic derivative. Integrating (2) gives \(\Delta_y d=0\) in all these cases. On the interior of \(v=0\), the limiting block is triangular with diagonal \(d,1\) so again \(\mathcal R_{zy}=0\). By continuity \(\Delta_y d=0\) everywhere. This is the final contradiction when \(c\ne0\).

## The three zero limits

The sequence for each of the three profiles must therefore give \(c=0\). For the third profile, interchange columns in \(K_0\). The block is triangular with diagonal \(u(z),v(y)\), so (2) takes the form
\[
 b(z)\Delta_y d-2\operatorname{Re}(u_z v_{\bar y})
   =-2\alpha' P(z)Q(y),\qquad
 P=\Delta_z\log u,\quad Q=\Delta_y\log v
 \tag{7}
\]
where \(uv\ne0\). The two cyclic versions hold on their respective nonzero sets, using also \(R=\Delta_t\log w\). A logarithmic derivative is independent of any choice of logarithm.

Suppose one of \(P,Q,R\) vanishes identically on its domain. Then the log modulus of its function is harmonic wherever finite and the maximum principle forces constant positive modulus without zeros. Consider the cyclic equation where this nowhere-zero function is the **second** one. Its diagonal is nonconstant, so for some fixed second-coordinate point the Laplacian of that diagonal is positive, since its integral vanishes. The remaining equality on the nonzero set of the first function gives a strictly positive multiple of its positive diagonal equal to a fixed real-linear functional of its first derivatives. Such an equality extends to the closure. The first function cannot vanish on an open set since a boundary point of the interior of its zero set has all first derivatives zero. It is therefore nonzero on a dense set, and integration over the first variable now contradicts nonconstancy of the second diagonal. This excludes an identically vanishing logarithmic Laplacian.

Consequently all three logarithmic Laplacians are nontrivial. Each extends smoothly over the entire coordinate torus by fixing the other coordinate at a point of nonzero logarithmic Laplacian in (7) or its cyclic versions. The zero sets of the three original functions have empty interior. Here is a direct proof. If \(U\) is one of the functions and \(\Delta\log U\) has a smooth extension, an open set of zeros would allow the real part of the extension to be modified on that open set to have strictly positive mean \(m\). Solve the torus Poisson equation with this modified extension minus its mean as right side, with solution \(g\). Then \(\log|U|-g\) has Laplacian \(m>0\) where finite. It attains a finite maximum there since it tends to negative infinity at the zero set, a contradiction.

All three identities now hold globally by continuity. Integrating (7) in \(y\) gives \(\int Q=0\) since \(P\) is nontrivial. Its cyclic versions give \(\int R=\int P=0\). Integrating (7) in \(z\) then gives \((\int b)\Delta_y d=0\), contradicting positivity and nonconstancy. This rules out the last possible directed graph and proves the theorem.
