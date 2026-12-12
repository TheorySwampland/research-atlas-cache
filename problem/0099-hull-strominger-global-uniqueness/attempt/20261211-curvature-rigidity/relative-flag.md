# A relative flag estimate on a curved background

## Theorem

For every fixed datum of [#99](source.md) and every \(c_0>0,K<\infty\), there is \(\eta_0>0\) such that any normalized solution satisfying
\[
 \boxed{\quad g\ge c_0g_0,\qquad
 \|\operatorname{tr}_0 g\|_{L^9(dV_0)}\le K,\qquad
 \eta=a(1+\|R_g\|_{\infty,g})<\eta_0\quad}
\tag{1}
\]
is the local pair. In contrast to [the trace moment theorem](entropy.md), this requires a lower eigenvalue bound. The exponent on curvature is now one and there is no pointwise upper metric bound. Two-sided metric comparison is a special case. The [distortion theorem](distortion.md) separately allows loss of the lower eigenvalue under a pointwise distortion bound.

The proof replaces the constant section on a torus in [the flat proof](flat.md) by an identity homomorphism on a tensor bundle. A projection to the section's orthogonal complement removes the derivative of its norm. At high distortion, one column still tests a full flag. No global holomorphic frame on the underlying manifold is used.

## Notation and first derivatives

Use \(M=\|R_g\|_{\infty,g}\), \(m=1+M\), \(T_0=\operatorname{tr}_0 g\), \(L=\max(2,\sup T_0)\), \(f=\|\Omega\|_g/\|\Omega\|_0\), \(\rho=f^{-1}\), \(d\mu=f\,dV_g=\rho\,dV_0\). Unmarked pointwise tensor norms and energy integrals in this proof use \(g,\mu\); subscript \(0\) denotes the fixed norms. A fixed metric is used on any **source** tensor bundle below. Constants depend only on the inputs of (1). The submean argument for (6) in [the first trace proof](trace.md) uses just the trace moment and curvature bound for the peak estimate. Thus
\[
 L\le C m^{1/2},\qquad a L\le C\eta .
\tag{2}
\]
We take \(g_*=g_0\) first, then take \(g_*\) on the local branch at the same coupling. Put
\[
 v=\omega-\omega_*,\quad j=\min(1,|v|_0),\quad y^2=\int |dv|^2d\mu,\quad
 A=\nabla'_g-\nabla'_{g_*},\quad W=g^{-1}g_* .
\]
Write \(x\) for the square root of [the relative entropy (3)](entropy.md). We will use
\[
 x\le C y,\qquad \int j^2 d\mu\le Cx^2,\qquad
 P:=\int \sum_i\operatorname{tr}(A_i^\dagger W A_i)d\mu\le C y^2,\qquad
 \int |A|^2d\mu\le C L y^2 .
\tag{3}
\]
Here and below contractions indexed by \(i\) are in a \(g\)-unitary frame. On \(\{|v|_0\le B\}\) for any fixed \(B\), the last upper bound improves to \(C_B y^2\) by the estimate on \(P\).

Here is why (3) holds under the present hypotheses. Use (3)–(8) of [the entropy proof](entropy.md), starting directly from \(g\ge c_0g_0\). The only loss of \(\sqrt L\) in the estimate for \(x\) there was in (8). With a ninth moment we have
\[
 \|dv\|_{18/11,0}\le Cy,\qquad
 \|e\|_{9/4,0}\le Cy,\qquad
 \|\Psi-\Psi_*\|_{9/5,0}\le Cx .
\]
The first bound follows from (3) of [the weighted proof](weighted-trace.md), the second is the fixed Hodge estimate for the coexact part of \(v\), and the third uses \(|\Psi-\Psi_*|_0\le C|v|_0\), \(\Psi=f\omega^2/2\), and the control of \(|v|_0/\sqrt{T_0}\) in \(L^2\) from the entropy. Therefore \(|I-J|\le Cxy\) in that argument, giving \(x\le Cy\) for small \(a\). This does not use \(a m^2\) small. The derivative square estimate with fixed-norm trace pairing in [the final powers](entropy.md) gives \(P\le C(y^2+x^2)\), and \(W\ge c L^{-1}I\) proves (3).

Let \(Z=f\omega-f_*\omega_*\). The star identity in [comparison](comparison.md) and the two-form bound in [the weighted proof](weighted-trace.md) give
\[
 \int D_c v\wedge Z\ge c y^2,\qquad
 \||dZ|/f\|_{2,\mu}\le Cy,\qquad D_c=i\partial\bar\partial.
\tag{4}
\]
Indeed the starred torsion error costs \(Ca Lx\) in the derivative norm, absorbed using (2)–(3). Also \(\|Z\|_{2,0}\le Cx\), as in [the entropy proof](entropy.md).

## The section and its projection

Use the holomorphic tangent bundle \(B=T^{1,0}X\), its functor \(V(B)=B\otimes\Lambda^2 B\), and the Hermitian holomorphic bundle
\[
 \mathcal H=\operatorname{Hom}(V(B,g_*),V(B,g)).
\]
The identity \(\sigma\) is a nowhere zero holomorphic section. Let \(\pi\) be the orthogonal projection onto \(\mathbb C\sigma\), \(\beta=\nabla'\pi\), and \(\mathcal R,\mathcal S\) the curvature and its coefficient contraction for \(\mathcal H\). Write \(D_V\) for the infinitesimal tensor representation, so
\[
 \mathcal R_{i\bar j}\sigma=D_V(R_{i\bar j}-R_{*,i\bar j})\sigma .
\]
Here \(\sigma\) identifies the two copies in the same holomorphic frame. For an endomorphism \(U\) of \(B\), define \(Q\) by
\[
 \operatorname{tr}(QU)=
 \frac{\langle D_V(U)\sigma,\sigma\rangle}{|\sigma|^2},
\]
using the action on the target and a pairing linear in the first variable. \(Q\) is Hermitian for \(g\), commutes with \(W\), and is also Hermitian for \(g_*\). To see this, diagonalize the two metrics simultaneously. In the resulting orthonormal tensor bases \(\sigma\) is diagonal with positive singular values, and the normalized expression is a convex combination of the diagonal infinitesimal weights \(U_{ii}+U_{jj}+U_{kk}\) for \(e_i\otimes e_j\wedge e_k\), \(j<k\). At \(g=g_*\) it equals \(\operatorname{tr}U\). Hence
\[
 |Q-I|+|Q-I|_0\le Cj,\qquad |\nabla_g Q|\le C|\beta|.
\tag{5}
\]
For the derivative, the defining contraction is the partial trace of \(\pi\) followed by the dual of \(D_V\), a parallel bundle map of bounded norm. Since \(\pi\) is self-adjoint, \(|\nabla''\pi|=|\nabla'\pi|\).

The log norm identity for a holomorphic section gives, after integration,
\[
 \int|\beta|^2d\mu
 =\int\operatorname{tr}\big((Q-I)(S_g-g^{i\bar j}(R_*)_{i\bar j})\big)d\mu
 \le C y^2 .
\tag{6}
\]
For the equality use the vanishing integrated scalar determinant difference as in (6) of [the weighted proof](weighted-trace.md). For the inequality repeat the derivative square estimate with \(Q-I\) in place of \(W-I\). More explicitly, separate \(-L_g(D_cv)\) using the metric formula (5) in [comparison](comparison.md). All other terms cost \(C(y^2+x^2)\) by (5), using fixed norms in the trace of the inverse-coefficient changes on starred tensors. The remaining pairing is against \(f[(\operatorname{tr}(Q-I))\omega-g(Q-I)]\), interpreting the lowered tensor as a \((1,1)\)-form. Its exterior derivative divided by \(f\) has norm at most \(C(|\beta|+|dv|+aj)\): the alternation of the Chern covariant derivative adds a term \(O(|T_g|j)\) and \(|du|\le C|T_g|\) for \(u=\log f\). Integration by parts costs \(Cy(\|\beta\|_{2,\mu}+y+ax)\), giving (6).

## Projected Bianchi estimate

For endomorphisms of \(\mathcal H\) use \(Y^\perp=(I-\pi)Y\pi\). In this notation
\[
 \beta_i=(I-\pi)\beta_i\pi,\qquad
 \big(\nabla_{\bar j}\beta_i\big)^\perp=-\mathcal R_{i\bar j}^{\perp}.
\tag{7}
\]
Indeed \(\nabla'\pi\) sends the line to its complement and annihilates the complement by holomorphicity of the line. Apply the curvature commutator on the endomorphism \(\pi\); the projection of \(\nabla_i\nabla_{\bar j}\pi\) to this block vanishes by the opposite block type of \(\nabla_{\bar j}\pi\) and the product rule.

We obtain
\[
 \int|\mathcal R^\perp|^2 d\mu
 \le C\int|\mathcal S^\perp|^2d\mu+C m y^2 .
\tag{8}
\]
In fact use (7) and integrate once by parts with \(d\mu\). The curvature divergence is
\(\sum_j\nabla_j\mathcal R_{i\bar j}=\nabla_i\mathcal S+T_g*\mathcal R\),
where the last term contracts only the base indices by differential Bianchi. After applying the projection, its norm is bounded by \(C |T_g||\mathcal R^\perp|\). Commute the projection through the derivatives of curvature and mean curvature. Each resulting error in the pairing with \(\beta\) costs at most \(C m|\beta|^2\), since \(|\mathcal R|+|\mathcal S|\le Cm\) in the **Hom** norm by the fixed lower metric bound. Integrate the projected mean derivative back onto \(\beta\) and use (7) again to get \(\int|\mathcal S^\perp|^2d\mu\). The remaining torsion error is bounded by \(\tfrac12\int|\mathcal R^\perp|^2d\mu+C\int|T_g|^2|\beta|^2d\mu\). The [pointwise bound (9)](gap.md) gives \(|T_g|^2\le Cm\) when \(\eta\le1\). This proves (8) by (6).

## Relative torsion derivative

Fix a small positive constant \(b_0\) and use
\[
 U=\{|v|_0\le b_0\},\quad V=X\setminus U,\qquad
 \mathcal B=\int_U |R_g-R_*|^2d\mu+\int_V |R_g|^2d\mu,\quad
 J=\int |D_c v|^2d\mu .
\]
Here \(R_g-R_*\) on \(U\) uses the \(g\)-norm on both the form indices and the tangent endomorphism. On \(V\), \(\mu(V)\le C x^2\). We claim
\[
 \begin{split}
 &\int_U\big(|S_g-g^{i\bar j}(R_*)_{i\bar j}|^2+
               |\nabla''T_g-\nabla_*''T_*|^2\big)d\mu\\
 &\hspace{8mm}+\int_V\big(|S_g|^2+|\nabla''T_g|^2\big)d\mu
 \le C(J+m y^2).
 \end{split}
\tag{9}
\]
For the mean terms use the metric identity as above. On \(U\) the lower-order differences have norm at most \(C(|dv|^2+a|dv|+j)\). On \(V\) use \(|D_c\omega_*|\le Ca\), \(|T_g|\le C(|dv|+a)\). In both regions \(|dv|^2\le Cm\).

Here are the details for the derivative terms. Write \(H=i(\partial-\bar\partial)v\), \(H_*=i(\partial-\bar\partial)\omega_*\). Then
\[
 |dH|\le 2|D_cv|,\qquad
 |d^*_g H|\le C\big(|T_g||H|+a(|A|+j+|dv|)\big).
\tag{10}
\]
To verify the second bound, \(d(f *_g(H+H_*))=d(f_* *_{g_*}H_*)=0\). Subtract their codifferential identities. In the term acting on \(H_*\) the inverse-metric change costs \(Caj\) using the fixed \(O(a)\) derivative bound. For the Levi-Civita connections we use
\[
 |\nabla^g_{\rm LC}-\nabla^{g_*}_{\rm LC}|_g
 \le C\big(|A|+|dv|+a\sqrt L\,j\big).
\]
This follows immediately by writing each Levi-Civita connection as Chern plus contorsion: the difference of the two contorsions is bounded by \(C(|dv|+a\sqrt L\, j)\) since all lowered torsions are exterior derivatives. The term on \(H_*\) therefore costs \(C a (|A|+|dv|+a\sqrt L j)\). Here \(a\sqrt L\le C\) by (2). For the Lee forms use \(|d\log(f/f_*)|\le C(|dv|+a j)\), again by the inverse difference on \(d\omega_*\). This proves (10).

Apply the ordinary Hodge–Weitzenböck argument in [the flat proof (6)](flat.md) to \(H\) with weight \(f\) only. In the curvature error write
\[
 |\mathrm{Rm}^g|
 \le C\big(m+|\nabla^g_{\rm LC}H|+a(1+|A|+|dv|+a\sqrt L\, j)\big)
\]
by contorsion and the derivative of \(H_*\). The derivative term times \(|H|^2\) is absorbed at cost \(C\int|H|^4d\mu\le Cm y^2\). Equations (2)–(3) and (10) control the other errors, giving
\(\int|\nabla^g_{\rm LC}H|^2d\mu\le C(J+m y^2)\). The same holds for the Chern derivative. On \(V\), \(\nabla H_*\) has norm \(\le C a(1+|A|)\), and the integral of the constant there costs \(C a^2 x^2\). On \(U\), subtract the starred derivative before raising indices, at cost \(C a(j+|A|)\). In fact the difference of Chern connections is controlled by \(A\) in the equivalent norms on this set, and raising with different inverse metrics there costs \(O(j)\). This proves (9).

## Recovering the curvature

We show
\[
 \mathcal B\le C(J+m y^2).
\tag{11}
\]
On \(U\), the map \(Y\mapsto(D_V(Y)\sigma)^\perp/|\sigma|\), with perpendicular here meaning orthogonal projection of the section value off the line, has kernel the scalar matrices. Indeed \(D_V(Y)=Y\otimes I+I\otimes\Lambda^2_{\rm Lie}(Y)\) is scalar only if \(Y\) is scalar, by taking a partial trace. Compact matrix ranges give a uniform bound on the tracefree part of \(R_g-R_*\) by \(|\mathcal R^\perp|\). The remaining scalar coefficients are bounded by that part and the defect of interchanging the first and third holomorphic indices: a scalar-valued tensor \(F_{i\bar j}\delta_k^l\) with zero such defect vanishes by choosing \(k\ne i,\ l=k\). The interchange defect is exactly the torsion derivative difference in (9). All norms here are uniform on \(U\).

On \(V\), in a simultaneous orthogonal basis order the relative eigenvalues decreasingly. The identity \(\sigma\) has a column of largest norm in the target direction \(e_1\otimes(e_1\wedge e_2)\), at least \(|\sigma|/3\) since there are nine columns measured in orthonormal source and target bases. Project the output of this column off its own direction. The subtracted scalar multiple of \(\sigma\) in \(\mathcal R^\perp\) does not affect it. The source curvature contribution divided by \(|\sigma|\) is \(O(1)\) in the source norm with \(g\)-form indices by (1). Thus all strict lower triangular entries of \(R_g\) are bounded by \(C(|\mathcal R^\perp|+1)\), exactly as in [the flat algebra (8)](flat.md). Use adjoints, interchange, and \(S_g\) to recover the other entries. The additive constant costs \(O(x^2)\) on \(V\). Similarly \(|\mathcal S^\perp|\) is bounded on \(U\) by the first term in (9) before squaring up to a constant factor, and on \(V\) by \(C(|S_g|+1)\). Equations (8)–(9) now give (11).

## Anomaly and the final absorption

For either starred metric the following tangent estimate holds:
\[
 \left|\int(P_g-P_{g_*})\wedge Z\right|
 \le C\left((1+a L)\mathcal B+m y^2\right).
\tag{12}
\]
To see this, take a smooth cutoff \(\chi\) which is zero on \(|v|_0\le b_0\), one for \(|v|_0\ge 2b_0\). On the part \(1-\chi\) the metrics are uniformly comparable, \(|Z|_0\le Cj\), and on the transition layer the use of \(|R_g|^2\) instead of \(|R_g-R_*|^2\) costs at most an additional \(Cx^2\). Expansion of the curvature difference gives a bound \(C(\mathcal B+x^2)\) there.

On the remaining part write
\[
 \chi Z=\chi f\omega-\chi\omega_0-\chi(f_*\omega_*-\omega_0).
\]
Against \(\chi f\omega\) the two curvature squares cost \(C(\mathcal B+x^2)\), since \(P_{g_*}\) is bounded in fixed norm and \(g^{-1}\) is bounded. For the last test the cost is \(Ca L(\mathcal B+x^2)\) because the fixed-norm \(O(a)\) form divided by \(f\) has \(g\)-norm at most \(Ca L\). The middle test is the important one: \(\omega_0\) is closed, so (3) of [the first gap theorem](gap.md) moves one derivative onto the cutoff only. On the transition layer,
\(\|d\chi\|_2\le C(\|A\|_{2,\mathrm{layer}}+a x)\le C y\)
in either metric by (3), since the derivative of the metric difference is controlled by \(A\) and \(O(a|v|_0)\) there. The relative transgression therefore costs \(C m y^2\). This proves (12).

First use the reference pair at zero. Write \(E_F=\int|F_h|_{g,h}^2d\mu\). The pointwise gauge bound gives \(a^2|F_h|^2\le C\eta\), so the anomaly equation implies
\[
 J\le C\eta^2(\mathcal B+1)+C\eta E_F .
\]
Indeed on \(U\), the volume \(\mu(U)\) and the reference curvature in equivalent norms are bounded. From (11) and absorption for small \(\eta\),
\[
 \mathcal B\le C(m y^2+\eta E_F+\eta^2).
\tag{13}
\]
Pair anomaly with \(f\omega\). The closed reference term in \(Z\) is irrelevant to \(D_c\omega\) and to the exact curvature differences. The integral of \(P_{g_0}\wedge f\omega\) is bounded by the trace integral since \(f\le C\). Thus (4), (12), the HYM identity, and (13) yield
\[
 c y^2+a E_F\le Ca+C\eta y^2+Ca\eta E_F .
\]
In particular \(y^2\le Ca\), \(x^2\le Ca\). Switching to the local pair gives the same smallness of \(x\) by the comparability of the two entropies up to \(O(a^2)\) as in [the trace moment proof](entropy.md).

Use the local pair from now on. The weighted gauge argument at the end of [the trace moment proof](entropy.md) applies, since only the lower bound of \(g\), the moment bound, \(x\) small and \(a L\) small are used in it. Thus \(h\) is uniformly comparable to \(h_*\), and for \(G=F_h-F_{h_*}\) and \(E_G=\int|G|_{g,h_*}^2d\mu\),
\[
 \int(P_h-P_{h_*})\wedge Z\ge c E_G-C(x^2+xy) .
\]
Subtract the two anomaly equations. On \(U\) bound the tangent curvature square difference by \(Cm|R_g-R_*|\); on \(V\) bound it by \(C(m|R_g|+1)\). For the gauge difference use the common bundle norm and the pointwise smallness of \(a|F_h|\). We obtain
\[
 J\le C\eta^2(\mathcal B+x^2)+C\eta E_G,\qquad
 \mathcal B\le C(m y^2+\eta E_G)
\]
by (11). Finally (4) and (12) imply
\[
 c y^2+ca E_G
 \le Ca\big(\mathcal B+m y^2+Lx^2\big)
 \le C'\eta y^2+C'a\eta E_G .
\]
For small \(\eta\) this forces equality of the metrics by (3) and of the normalized gauge pair by uniqueness. This proves (1).
