# Area variance for the actual diagonal shear sheet

This is an original-lattice variance estimate for one flat strain
geometry, complementary to the [exterior filter](checkerboard-exterior-filter.md).
The cancellation is a reflection across the *diagonal* lattice
plane, not a Wick cancellation for the scaling limit.

## A summable reflected magnetic kernel

Let \(P=\{x_1=x_2\}\subset\mathbb Z^3\), let \(\theta\) swap the
first two coordinates, and put \(n=e_1-e_2\). The two sides of
\(P\) have no direct nearest-neighbor edges. For a positive-side
site \(u\) with \(u_1-u_2=h\ge1\), define the magnetic
antisymmetric readout at a translated plane point \(x\) by
\(d_{u,x}=\sigma_{x+u}-\sigma_{x+\theta u}\). For \(u,v\) on
the positive side set
\[
 \begin{split}
 M_{u,v}(z)
 &=\tfrac12 \langle d_{u,0}d_{v,z}\rangle\\
 &= G(z+v-u)-G(z+\theta v-u), \qquad z\in P .                 \tag{1}
 \end{split}
\]
In a symmetric finite free box, conditional on the plane spins,
the two halves are independent and are reflected copies with
the same boundary values. The corresponding finite-box kernel
is the mean of the conditional positive-half magnetic
covariance. It is therefore pointwise nonnegative by FKG, also
for \(u\ne v\). Local spin moments in free exhaustion give (1)
with the same nonnegativity in infinite volume. There is no
need to assert independence after conditioning on an infinite
plane in the limiting state.

On the diagonal in \(u,v\), (1) is \(G(z)-G(z+h n)\);
reflection permits replacing the second term by its average
over \(+hn,-hn\). The original Fourier infrared bound
\(\widehat G(dk)\le C\lambda(k)^{-1}dk\) away from zero, with
\(\lambda(k)=\sum_j(1-\cos k_j)\), suffices to prove
\[
                    \sum_{z\in P}M_{u,u}(z)\le C h.          \tag{2}
\]
Use product triangular weights on \(z=(i,i,j)\), namely
\((1-|i|/L)_+(1-|j|/L)_+\), and let \(L\to\infty\).
Their Fourier multipliers are two nonnegative Fejér kernels
in \(p=k_1+k_2\) and \(k_3\), respectively, each with normalized
mass one. The magnetic multiplier accompanying them is
\(1-\cos(h(k_1-k_2))\). On the circle, telescoping
\(\exp(i h k_1)-\exp(i h k_2)\) gives
\(1-\cos(h(k_1-k_2))\le C h^2\lambda(k)\); it is also at most
two. Thus for every fixed \(p,k_3\), the integral along
\(t=k_1\), \(k_2=p-t\), of this multiplier divided by
\(\lambda(k)\) is at most
\(\int_{-\pi}^\pi C\min(h^2,|t|^{-2})dt\le C'h\).
Any zero-momentum atom drops out. The weighted real-space
sums are nonnegative and increase to the full sum.
For the infrared input see the [random-current lectures,
Section 5.4](https://www.ihes.fr/~duminil/publi/Courspeccot2.pdf#page=90).

For two different offsets the same Fejér-weighted sums are
scalar products of the \(d_{u,x}\) and \(d_{v,x}\) sums on an
\(L\)-square of plane sites, divided by \(2L^2\). Apply
Cauchy–Schwarz and (2), then monotone convergence of the
weighted sums:
\[
            \sum_{z\in P} M_{u,v}(z)\le C\sqrt{h_u h_v}.     \tag{3}
\]
In particular this proof does not assume a pointwise derivative
bound for \(G\) or an Ising critical exponent.

## Transfer to bounded local odd strain observables

For a fixed finite set of offsets on the positive side,
let \(F_x\) be a translated local real function of those
spins, allowing also dependence on finitely many plane
spins. Write \(L_u\) for one half of its maximum single-spin
oscillation at offset \(u\), uniformly in the plane configuration.
The function may vary with \(x\) as long as these oscillation
bounds are common. Consider \(B_x=F_x-\theta F_x\).
Conditional on the plane in a symmetric free box, its
covariance with \(B_y\) is twice the conditional same-half
covariance of \(F_x,F_y\). The absolute value of this covariance
is bounded by the corresponding covariance of their linear
oscillation envelopes. In fact, if these envelopes are \(L,M\),
then \(L\pm F_x\) and \(M\pm F_y\) are increasing. Add the two
FKG inequalities with matching signs, and then those with
opposite signs, to get
\(\left|\operatorname{Cov}(F_x,F_y)\right|
 \le \operatorname{Cov}(L,M)\).
The plane variables are fixed constants for this comparison,
so no FKG property of an effective multispin action is used.
Pass to free exhaustion. Equations (1) and (3) yield
\[
 |\langle B_x B_y\rangle|
   \le 2\sum_{u,v} L_u L_v M_{u,v}(y-x),\qquad
 \operatorname{Var}\Big(\sum_{x\in P}w_x B_x\Big)
   \le C\left(\sum_u L_u\sqrt{h_u}\right)^2\sum_x w_x^2 .    \tag{4}
\]
Here \(w\) is any real finitely supported weight. The last
inequality uses \(2|w_xw_y|\le w_x^2+w_y^2\) and the row
sums, not positivity of the signed strain correlations. The
mean of \(B_x\) is zero by reflection.

## The nearest-neighbor diagonal strain has nonzero area variance

For the actual trace-free sheet take
\[
 B_x=\sigma_x(\sigma_{x+e_1}-\sigma_{x+e_2}),\quad x\in P.
\]
This is the derivative of increasing the \(e_1\) bond and
decreasing the \(e_2\) bond at each weighted sheet site.
The two-sided finite estimate at \(\beta_c\) is
\[
 c\sum_x w_x^2 \le
   \operatorname{Var}\Big(\sum_x w_x B_x\Big)
   \le C\sum_x w_x^2 .                                      \tag{5}
\]
For the lower bound, choose the larger \(w^2\)-mass parity of
\(x_3\). The sites \(x+e_1,x+e_2\) over this set are all distinct,
in one checkerboard color, and none is a sheet site. Condition on
all other spins in a box containing them. These retained random
sites are independent and each has variance at least
\(\operatorname{sech}^2(6\beta_c)\). The score is affine in them
with coefficients \(\pm w_x\sigma_x\). The conditional variance
is at least \(2\operatorname{sech}^2(6\beta_c)\) times the chosen
parity weight, hence at least \(\operatorname{sech}^2(6\beta_c)\)
times the total. Free exhaustion gives (5).

With \(w_{(i,i,j)}=w(i/R,j/R)\) for fixed compact smooth \(w\),
absolute summability in (4) also gives
\[
 R^{-2}\operatorname{Var}\Big(\sum_x w_x B_x\Big)
   \longrightarrow v_{\rm diag}\int_{\mathbb R^2}w(u)^2\,du,
 \qquad v_{\rm diag}=\sum_{z\in P}\langle B_0B_z\rangle
       \in(0,\infty).
\]
The coordinates and the area measure here are the lattice
parameters \(i,j\), not Euclidean area on \(P\). Apply dominated
convergence to the normalized autocorrelation of \(w\) for each
fixed \(z\); strict positivity comes from (5).

This removes the possible logarithmic row-sum loss of a
Lebowitz-only sheet estimate and proves that the raw sheet
still has an unavoidable \(R\)-order norm. This is a flat
original strain, not the closed-surface flux and not its
variance after projecting to separated exterior data. In
particular (4) does not by itself estimate the signed
closed-collar response or its near-one spectral mass.
