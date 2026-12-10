# The endpoint magnetic transport error lives near displacement jumps

Let \(P\) be either bounded-step inverse cubical rewire and \(K_P=P K_0 P^{-1}\) the precision at that exact endpoint. For a normalized smooth buffered magnetic profile \(f\), the difference \((K_PG_0-I)f\) has small **raw lattice \(\ell^1\) mass** on a no-Coulomb subsequence with \(p_*>1\) and \(\chi_R/R^2\to0\). Moreover the mass outside lattice distance \(L\) of the displacement jumps is smaller by \(O(L^{1-p})\) for every \(1<p<p_*\). This compares the transported endpoint probes themselves, not only their signed bilinear Ward combination.

## A derivative of the original precision kernel

The [reciprocal symbol bound](closed-collar-original-precision-moment.md) on \(|k|\asymp h\) is \(|\partial^j\widehat K_0(k)|\le C_{p,j}h^{p-j}\). Multiplication by a lattice difference symbol, \(e^{ik\cdot e_i}-1\), adds one power on each shell and obeys the same derivative bookkeeping. Integrating by parts and summing dyadic shells as before gives
\[
 |K_0(z+e_i)-K_0(z)|\le C_p(1+|z|)^{-4-p}.
\]
For bounded integer \(w\), telescoping and enlarging the constant for bounded \(z\) give \(|K_0(z+w)-K_0(z)|\le C_p(1+|z|)^{-4-p}\). In what follows this bound is used only where \(w\ne0\).

## Subtract the constant part of the source image

Use the convention \((Pu)(x)=u(\pi x)\), with \(d(x)=\pi x-x\) of uniformly bounded magnitude. Let \(S_R\) consist of the sites incident to nearest-neighbor edges where \(d\) changes. The [cubical construction](area-optimal-closed-collar.md) gives \(|S_R|\le CR^2\): the step field is constant in the extruded polygons away from the corners and the caps. The same count holds for the inverse. The kernel difference is
\[
 (K_P-K_0)(x,y)=K_0(x-y+d(x)-d(y))-K_0(x-y).
\]
Both row sums are zero by absolute summability and the permutation property. Therefore for any bounded lattice \(s\)-Lipschitz image \(v\),
\[
 |((K_P-K_0)v)(x)|
 \le C_p s\sum_z (1+|z|)^{-3-p}
                  \mathbf 1_{\{d(x)\ne d(x-z)\}} .
 \tag{1}
\]
The gain is from using the difference of the two precision kernels first and then using the zero row sum to subtract \(v(x)\). Estimating the two transported images separately would lose it.

For \(\operatorname{dist}_1(x,S_R)>L\), the summand in (1) is zero for \(|z|_1\le L\): follow any shortest lattice path from \(x\) to \(x-z\). This gives the pointwise bound \(C_p s(1+L)^{-p}\) at such \(x\). For a fixed \(z\), choose one coordinate-order nearest-neighbor path of \(|z|_1\) steps from 0 to \(-z\) and translate it by \(x\). If \(d\) changes, some step meets \(S_R\); the possible starting sites are in at most \(1+|z|_1\) translates of \(S_R\). Thus
\[
 \sum_{\operatorname{dist}_1(x,S_R)>L}|((K_P-K_0)v)(x)|
       \le C_p s\,|S_R|\,(1+L)^{1-p}.
 \tag{2}
\]
The same bound at \(L=0\) holds for the full sum, including the jump set, simply by using the translated-path count for all \(x\). These estimates are for the exact endpoint precision and do not posit a short-range approximation to it.

## Apply to the actual normalized magnetic test

Let \(v=G_0f\), with \(f(x)=A_R^{-1}\varphi(x/R)\) for a nonzero fixed smooth compact profile, and \(A_R^2=R^3\chi_R\). The global first difference bound \(s\le C\chi_R/(R A_R)\) follows by moving the lattice difference onto \(\varphi\) inside the original convolution and using the fixed-factor row-sum bound for the support of the difference, uniformly in its location. Off the support neighborhood, the same bound follows from the original distance comparison and \(R^3 q(R)\lesssim\chi_R\). This also gives boundedness of \(v\). The original Fourier inverse gives \(K_0G_0 f=f\), with the convolution well defined by summability. Thus \((K_P-K_0)v=(K_PG_0-I)f\), and \(\|f\|_1\asymp R^3/A_R\) gives
\[
 \frac{\|(K_PG_0-I)f\|_1}{\|f\|_1}\le C_p\frac{\chi_R}{R^2}.
\]
Outside the jump neighborhood the right side gains the factor \((1+L)^{1-p}\). The jump set includes the turns and other interfaces of the particular cubical permutation, not just the support of \(P-I\).

This is a small source error at the two **exact endpoints** under the stated susceptibility condition. It does not yet bound \(G_t|(K_tG_0-I)f|\) in the changed-edge weights of the [monotone path](closed-collar-monotone-precision-path.md). Interior covariances are not permuted original covariances, and raw source mass divided by \(\|f\|_1\) cannot be substituted for the connected Ward error. In particular, (2) is compatible with a nonzero rescaled precision tail between separated physical probes.
