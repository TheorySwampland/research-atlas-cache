# Exact Weyl-character formula for fixed-type channel multiplicities

This note reduces the required Spin(8) tensor-product multiplicities to an exact finite coefficient formula. It does not claim the large multiplicities or the crossing kernel have been evaluated.

## Chirality-resolved physical fibers

Let \(G_0=\mathrm{Spin}(8)\), and denote its vector and half-spin representations by \(V_8,S_+,S_-\), with characters \(v,s_+,s_-\). A one-quantum oriented-root factor is \(U_+=V_8\oplus S_+\) or \(U_-=V_8\oplus S_-\). Including the Cartan Clifford factors, the occupation characters are
\[
\begin{array}{c|c|c}
\text{block}&(p,q)&\chi_{p,q}\cr
P&(3,3)&(v+s_+)^3(v+s_-)^3\\
T_+&(3,4)&(v+s_+)^3(v+s_-)^4\\
T_-&(4,3)&(v+s_+)^4(v+s_-)^3\\
D&(4,4)&(v+s_+)^4(v+s_-)^4.
\end{array}
\tag{1}
\]
The tensor products are graded in the physical realization; (1) is the ordinary character before parity projection.

The exact total fermion-parity projector is
\[
\boxed{\chi_{p,q}^{\varepsilon}
=\frac12\left[(v+s_+)^p(v+s_-)^q
+\varepsilon(v-s_+)^p(v-s_-)^q\right],}
\tag{2}
\]
where \(\varepsilon=+1\) selects even and \(-1\) selects odd parity. The two Cartan factors of each chirality are already included in \(p,q\).

For coefficient extraction, use the standard unweighted characters
\[
v=\sum_{i=1}^4(e^{e_i}+e^{-e_i}),\quad
s_+=\sum_{\prod_i\sigma_i=+1}e^{\frac12\sum_i\sigma_ie_i},\quad
s_- =\sum_{\prod_i\sigma_i=-1}e^{\frac12\sum_i\sigma_ie_i},
\tag{3}
\]
where each \(\sigma_i\in\{\pm1\}\). There is no extra factor of \(1/2\) in either spinor character.

## Exact multiplicity formula

The parent restriction is multiplicity-free:
\[
\operatorname{Res}^{\mathrm{Spin}(9)}_{G_0}V_{(9,9,9,0)}
=\bigoplus_{r=0}^{9}V_{\mu_r},\qquad \mu_r=(9,9,r,0).
\tag{4}
\]
Let \(\rho=(3,2,1,0)\) be the D4 Weyl vector, and let \(\mathcal W(D_4)\) be the order-192 even-signed permutation group. Define \(m_{p,q}^{\varepsilon}(\nu)=[e^\nu]\chi_{p,q}^{\varepsilon}\), the weight multiplicity in (2). For \(l\ge0\), let \(\Lambda_l=(l,0,0,0)\). Then
\[
\boxed{
\mathsf M_{r,l}^{p,q,\varepsilon}
=\dim\operatorname{Hom}_{G_0}
\left(V_{\mu_r},\mathcal F_{p,q}^{\varepsilon}\otimes V_{\Lambda_l}\right)
=\sum_{w\in\mathcal W(D_4)}(-1)^{\ell(w)}
m_{p,q}^{\varepsilon}\bigl(\mu_r+\rho-w(\Lambda_l+\rho)\bigr).
}
\tag{5}
\]
This follows by multiplying the character of \(\mathcal F\otimes V_{\Lambda_l}\) by the Weyl denominator and extracting the coefficient of \(e^{\mu_r+\rho}\). Formula (5) includes all lower weights and Weyl cancellations; it is strictly stronger than the support-function necessary inequality.

Every term is an integer coefficient in a finite Laurent polynomial. In particular, (5) is an exact symbolic-algebra target; no diagonalization of a huge physical Hamiltonian is required to evaluate these representation multiplicities.

## Chirality-resolved support bound

For dominant \(v=(1,b,c,d)\), \(1\ge b\ge c\ge d\ge0\), the supports are
\[
h_\pm(v)=\max\left\{1,\frac{1+b+c\pm d}{2}\right\}.
\]
Occurrence requires
\[
l\ge9+9b+rc-p h_+(v)-q h_-(v).
\]
Optimizing the piecewise-linear expression gives
\[
\boxed{
\begin{aligned}
P=(3,3):\quad&l\ge12+\max(0,r-3),\\
T_+=(3,4):\quad&l\ge11+\max(0,r-3),\\
T_-=(4,3):\quad&l\ge\left\lceil11+\max(0,r-\tfrac72)\right\rceil,\\
D=(4,4):\quad&l\ge10+\max(0,r-4).
\end{aligned}}
\tag{6}
\]
At \(r=9\), the minima are \(18,17,17,15\). The radial coefficient is \(((l+3)^2-1/4)/2\), giving \(1763/8,1599/8,1599/8,1295/8\).

## Scope and next step

Formula (5) has not been evaluated across all \(r,l\), and it does not yet impose the Spin(7) body covariance, Weyl identification between root labels, or the actual BFSS coupling maps. The next exact algebraic task is to evaluate (5) on the first allowed harmonic degrees and the physical parity sectors, then construct the actual Yukawa and bend matrices on the resulting multiplicity spaces.

No numerical spectral computation is involved. No crossing injectivity, stationary radiation lower bound, embedded eigenstate, or SU(3) point-spectrum bound is claimed.
