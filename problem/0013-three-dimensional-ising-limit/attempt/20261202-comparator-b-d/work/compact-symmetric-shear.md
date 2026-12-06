# Symmetric compact shear, its switching test, and rotation contact

The [trace-free site-centered representative](compact-trace-free-ward-flux.md) is already symmetric pointwise. Its off-diagonal terms are weighted **differences of the two diagonals of ordinary plaquettes**. Both diagonals have identical original two-point weights, so the connected part of the shear is a direct comparison of two switching probabilities. A localized rigid rotation gives a second contact test of exactly the same tensor, with no interior strain.

## Exact symmetry and plaquette formula

For \(i\ne q\) write \(\delta_j\sigma(x)=[\sigma_{x+e_j}-\sigma_{x-e_j}]/2\). The link current before symmetrization is \(J_i^q(x)=2b(\delta_q\sigma)(x)\sigma_{x+e_i}\). Inversion across its link midpoint sends \(\delta_q\sigma(x)\) to \(-\delta_q\sigma(x+e_i)\), and sends the other endpoint to \(x\). Thus the symmetrized link current is
\[
 b\big[(\delta_q\sigma)(x)\sigma_{x+e_i}-\sigma_x(\delta_q\sigma)(x+e_i)\big].
\]
Averaging this with the preceding link gives
\[
 M_i^q(x)=b\big[(\delta_i\sigma)(x)(\delta_q\sigma)(x)
                         -\sigma_x(\delta_i\delta_q\sigma)(x)\big].
\]
The centered differences commute, so \(M_i^q=M_q^i\) exactly. Removing the trace as before does not change this symmetry or any of the preceding \(O(\chi_R/R^2)\) response estimates.

For a scalar lattice weight \(w\) of finite support, on the plaquette with \(A=x,\ B=x+e_i,\ C=x+e_q,\ D=x+e_i+e_q\) one has
\[
 \sum_x w(x)M_i^q(x)=\frac b4\sum_{\square}
 (w_A+w_B+w_C+w_D)(\sigma_B\sigma_C-\sigma_A\sigma_D).
 \tag{1}
\]
Expand \(M_i^q/b=\tfrac14\sum_{s,t=\pm1}st[\sigma_{x+s e_i}\sigma_{x+t e_q}-\sigma_x\sigma_{x+s e_i+t e_q}]\). For each square its two diagonals obtain the same signed difference once from each of the four vertices. This argument also applies when \(w\) changes sign.

## A native signed switching comparison with no diagonal prefactor mismatch

Let \(G_d=G(0,e_i+e_q)=G(0,e_i-e_q)>0\), by cubic reflection. For two fixed spin locations \(y,z\) separated from the collar, denote by \(p_{uv;yz}\) the original two-current switching probability that \(u\) connects to \(y\) in the union of the independent currents sourced at \(\{u,v\}\) and \(\{y,z\}\). The signed connected part of the plaquette in (1) against \(\sigma_y,\sigma_z\) is **exactly**
\[
 U_4(B,C,y,z)-U_4(A,D,y,z)
       = -2G_dG(y,z)\,[p_{BC;yz}-p_{AD;yz}].
 \tag{2}
\]
This uses only the original switching identity, with intra-plaquette bonds at actual microscopic separation. For normalized nonnegative separated probes \(f,g\), both probabilities in (2) can first be averaged over the identical normalized source-pair weight proportional to \(f(ay)g(az)G(y,z)\); there is no need for two separately tilted source laws. The plaquette weights then multiply that difference directly, with the common factor \(-bG_d\langle X_R(f)X_R(g)\rangle/2\). Signed probes can be handled by linearity. Individual positivity does not decide this difference. The diagonal trace-free sector is still required for a general closed geometry. A compact continuum velocity with all diagonal strains \(\partial_i v_i=0\) would vanish identically, because each component would be independent of its own coordinate.

## Rigid rotation with the same exact normalization of the contact

Take an antisymmetric constant matrix \(\Omega\) and \(u(z)=c+\Omega z\), and choose
\[
 A(z)=\tfrac12 c\times z+\tfrac13(\Omega z)\times z
\]
in the buffered interior, smoothly cut off to zero outside the chosen collar. The curl there is exactly \(u\), since \(\operatorname{div}u=0\) and the two terms have degrees zero and one. The centered discrete curl gives that same affine field wherever all its stencils stay in the interior, since centered differences differentiate polynomials of degree at most two exactly. Its centered strain \(\delta_i(v_a)_q/a\) is exactly \(\Omega_{qi}\) in the affine region. That part contracts to zero with the symmetric tensor, so this test is supported on the collar, not on the magnetic probes.

Summing the exact compact divergence identities over \(q\) with this vector cutoff, the two-point part of the contact for a buffered inner probe \(f\) and outer probe \(g\) on any original two-point convergent subsequence is
\[
 -2\gamma\int f(z)\,u(z)\cdot\nabla(K*g)(z)\,dz
   =2\gamma\,\langle\Phi(u\cdot\nabla f)\Phi(g)\rangle .
\]
The equality uses \(\operatorname{div}u=0\) and the compact probe support. The conversion from forward to centered flux is controlled by the same full-response \(O(\chi_R/R^2)\) bound because the cutoff is smooth and (1) of the preceding trace-free note applies to this curl as well. If both probes are inside, the sum of their affine contact terms vanishes on a rotationally invariant two-point tangent: \((\Omega(z-z'))\cdot\nabla K(z-z')=0\) for radial \(K\), in the distributional sense. If both are outside the contacts are zero. Thus translation and rotation have the same fixed positive \(2\gamma\) two-point contact normalization, with no strain in their rigid interior. The signed higher contacts and bulk-breaking terms remain, and neither tensor tightness nor continuum Ward matching follows. Equations (1)–(2) simply expose an actual native quantity whose controlled sign or smallness would pay part of that remaining estimate.
