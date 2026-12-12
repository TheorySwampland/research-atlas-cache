# The uniform domain and the relative modifier

The definitions and signs are those of [Atlas #109, a722fed](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/109-qed-modified-scattering-adiabatic-limit.md#conjecture). The estimates below are derived here. In particular the proof does not require a domain-preservation assertion from Duch, [arXiv:1906.00940v3](https://arxiv.org/abs/1906.00940v3), Theorem 5.10.

**Theorem.** For every allowed mass and sector, clause (0) holds, including the formal composition and Krein-adjoint identities. Every coefficient of each profile intertwiner commutes with both free charges \(Q_{\rm BRST}\) and \(Q_{\rm gh}\). For every scheme satisfying the stated axioms the finite-cutoff part of (1) holds to every order. These statements require no further normalization.

The quantitative estimate below proves convergence of the two relative cutoff modifiers on packets and gives a sufficient bound for (2). This bound for the full scattering coefficients remains a separate obligation. A final proposition reduces the profile dependence under (1) to finitely many moments on each fixed class of packets. The theorem above by itself gives neither the adiabatic limit in (1) nor (2) or (3).

## A multiplier estimate on the massive shell

Write \(s=+1\) for out and \(s=-1\) for in. Let \(p_i=m v_i=(E_i,\mathbf p_i)\), \(a=v_1\cdot v_2\), and use Euclidean norms for estimates. For \(\mathbf p_1\ne\mathbf p_2\) put

\[
\Lambda=(2+|\mathbf p_1|^2+|\mathbf p_2|^2+
                  |\mathbf p_1-\mathbf p_2|^{-2})^{1/2}.
\]

In a two-particle kernel estimate \(O_*(b)\) means that for every multi-index \(\alpha\) the absolute value of the derivative in \((\mathbf p_1,\mathbf p_2)\) is at most \(C_\alpha\Lambda^{N_\alpha} b\). Each exponent is finite and independent of the cutoff. Constants may depend on \(m>0\) and finitely many Schwartz seminorms of the indicated functions. The basic separation bound follows from the mean-value estimate for \(E(\mathbf p)\) along the line segment between the two momenta,

\[
2m^2(a-1)
=|\mathbf p_1-\mathbf p_2|^2-(E_1-E_2)^2
\ \ge\ \frac{m^2|\mathbf p_1-\mathbf p_2|^2}
                  {m^2+\max_i|\mathbf p_i|^2}.
\]

In particular \(a-1\gtrsim_m\Lambda^{-4}\), \(a+1\lesssim_m\Lambda^2\).

**Coulomb estimate.** For arbitrary real Schwartz \(f_1,f_2\), put \(M_i=\int f_i\) and \(\ell_\epsilon=1+|\log\epsilon|\). There are smooth \(O_*(1)\) functions \(C_s(f_1,f_2)\) independent of \(g\), and \(G_s(g)\) independent of the \(f_i\), such that

\[
\Phi_s(f_1,f_2,g_\epsilon,p_1,p_2)=
 M_1M_2\left(\frac{\log(1/\epsilon)}{4\pi\sqrt{a^2-1}}+G_s(g)\right)
 + C_s(f_1,f_2)+O_*(\epsilon\ell_\epsilon).
\tag{D1}
\]

The velocity arguments in \(C_s,G_s\) are suppressed. If either mean vanishes this proves the required limit, with all its derivatives and their global bounds. No lower bound on the relative velocity is assumed.

**Proof.** In the position-space integral write \(x_i=z_i+s\tau_i v_i\), \(\tau_i\ge0\). At any fixed positive \(\epsilon\) the changes of variables and parameter integrations are justified by absolute convergence against the positive measure \(D(x_1-x_2)\,d^4x_1d^4x_2\). Indeed the time component bounds \(\int_0^\infty (1+\tau)^j|(\partial^\beta f)(x-s\tau v)|\,d\tau\) by \(C_j\langle x\rangle^j\) since \(v^0\ge1\), and \(g_\epsilon\) is Schwartz. Here \(\langle x\rangle=(1+|x|^2)^{1/2}\).

Choose a smooth nonnegative \(\chi\) supported in \((1,2)\) with \(\int\chi(t)\,dt/t=1\). Decompose the constant function on \(\mathbb R_+\) as

\[
1=\chi_0(u)+\int_1^\infty\chi(u/L)\,\frac{dL}{L},
\qquad
\chi_0(u)=1-\int_0^u\chi(t)\,\frac{dt}{t}.
\]

Apply this with \(u=\tau_1+\tau_2\). The compact part \(K_s(\epsilon)\) with weight \(\chi_0\) satisfies \(K_s(\epsilon)=K_s(0)+O_*(\epsilon)\). To see this, integrate in \(x_i\) against the fixed measure, with the profiles shifted by bounded proper times. Every required derivative in the momenta and one derivative in \(\epsilon\) cost only polynomial factors of \(\langle v_1,v_2\rangle\) in the Schwartz seminorms of the shifted profiles.

In the other part set \(\tau_i=L t u_i\) with \(u_1=b,\ u_2=1-b,\ 0\le b\le1\), \(d=1/L,\ h=\epsilon L\). The factor \(L^2\) in the Jacobian cancels by homogeneity of \(D\). The resulting integral is \(\int_1^\infty J_s(1/L,\epsilon L)\,dL/L\), where

\[
\begin{split}
J_s(d,h)=\int &t\chi(t)\,dt\,db\,d^4z_1\,d^4z_2\,
 D\bigl(A+d(z_1-z_2)\bigr)\\
 &{}\times\prod_{i=1}^2\left[f_i(z_i)\,
              g\bigl(h(s t u_i v_i+d z_i)\bigr)\right],
\qquad A=s t(bv_1-(1-b)v_2).
\end{split}
\tag{D2}
\]

For \(0<d\le1,\ 0\le h\le 1/d\) the function \(J_s\), its first derivatives in \(d,h\), and its mixed derivative \(\partial_d\partial_h J_s\) are all \(O_*(1)\). The same estimates hold at \(d=0\) for each finite \(h\), by smooth extension. We give the details since keeping the loss polynomial in the momenta is essential here.

* Split by a smooth cutoff in \(d\Lambda^6 Z\), \(Z=(1+|z_1|^2+|z_2|^2)^{1/2}\), equal to one up to \(c_m\) and zero beyond \(2c_m\) for a sufficiently small constant \(c_m>0\). On its support the quadratic \(Q(b)=(A+d(z_1-z_2))^2\) in the Minkowski metric differs from
    \[
    t^2\bigl(1-2(1+a)b(1-b)\bigr)
    \]
    by at most \(C_m c_m\Lambda^{-5}\) on \([0,1]\). Hence \(Q(0),Q(1)\ge 1/2\), \(Q(1/2)\le -c'_m\Lambda^{-4}\), and the leading coefficient is \(2t^2(1+a)\). There are exactly two simple interior roots. At either root \(|Q'|\gtrsim_m \Lambda^{-2}\) by the value at the minimum, and both \(u_i\gtrsim_m\Lambda^{-2}\) by the endpoint values and \(\sup |Q'|\lesssim_m\Lambda^2\). Thus the \(b\) integral is a sum over roots with weights \(1/(4\pi |Q'|)\). By implicit differentiation their locations and weights have derivatives bounded by polynomials in \(\Lambda,Z\), at every fixed order. At the roots \(|s t u_i v_i+d z_i|\gtrsim_m\Lambda^{-2}\) by the time component. All powers of \(h\) introduced by differentiation of \(g\) are therefore absorbed by Schwartz decay with polynomial loss in \(\Lambda\). Differentiating the cutoff also costs only powers of \(\Lambda,Z\). Integrating against the two profiles proves the claim on this part, including \(d=0\).

* On the complementary part use \(y=z_1-z_2+A/d\) in place of \(z_1\), so \(D\) becomes \(d^{-2}D(y)\) and the distribution to be tested is fixed. In the new variables \(z_1=y+z_2-A/d\). At fixed \(y,z_2,b,t\) all indicated parameter derivatives of the integrand apart from \(D(y)\) are bounded for every \(N\) by \(C_N\Lambda^K d^{-K}Z^{-N}\) for some \(K\) independent of \(N\). Indeed the derivatives cost only powers of \(d^{-1},\Lambda,Z\) since \(h\le1/d\), and the differentiated profiles retain arbitrary decay. Every surviving term is supported where \(Z\ge c_m/(d\Lambda^6)\). For any \(R\) we can trade \(Z^{-R}\) for \(C_R d^R\Lambda^{6R}\). The integral of the remaining \(Z^{-N+R}\) is at most a fixed power of \(1+\Lambda/d\) if \(N-R\) is a sufficiently large fixed integer. This follows from \(\langle y,z_2\rangle\lesssim_m Z(1+\Lambda/d)\) and polynomial growth of the cone measure \(D(y)\,d^4y\). Taking \(R\) large proves a bound \(O_*(d^j)\) for any desired \(j\). This argument also works for higher fixed derivative orders, giving the asserted extension.

At \(d=0\) the profiles factor out by their integrals, so \(J_s(0,h)=M_1M_2 H_s(h)\), where

\[
H_s(h)=\int t\chi(t)\,dt\,db\,D(A)
                 g(hs t b v_1)\,g(hs t(1-b)v_2).
\]

Here and below \(D(A)\) is evaluated by the simple-root formula. At \(h=0\) the two derivatives of the quadratic at its roots have absolute value \(2t^2\sqrt{a^2-1}\), hence \(H_s(0)=1/(4\pi\sqrt{a^2-1})\). The same root bounds give \(H_s(h)=O_*(\langle h\rangle^{-N})\) for every \(N\) and \(H_s(h)-H_s(0)=O_*(h)\) for \(0\le h\le1\). Thus one may take

\[
G_s(g)=\int_0^1\bigl(H_s(h)-H_s(0)\bigr)\frac{dh}{h}
             +\int_1^\infty H_s(h)\frac{dh}{h}.
\]

For the residual \(E_s(d,h)=J_s(d,h)-J_s(0,h)\), the derivative bounds imply

\[
E_s(d,0)=O_*(d),\qquad
E_s(d,h)-E_s(d,0)=O_*\bigl(d\min(1,h)\bigr).
\]

For \(h\le1\) use the mixed derivative, and for \(h>1\) integrate just the \(d\) derivative, always staying in \(dh\le1\). The last error integrates to \(O_*(\epsilon\ell_\epsilon)\) since \(\int_1^\infty L^{-2}\min(1,\epsilon L)\,dL=\epsilon\ell_\epsilon\). Taking

\[
C_s(f_1,f_2)=K_s(0)+\int_1^\infty E_s(1/L,0)\,\frac{dL}{L}
\]

proves (D1), including differentiation under the convergent integrals. The partition in proper time is used only to evaluate the prescribed expression. In particular, when \(M_1M_2=0\), no independent finite-part prescription occurs. \(\square\)

**Passage to arbitrary particle content.** Suppose \(F(P,r,\omega)\) is an admissible extension vanishing on \(U_M\) for all massless variables. Let \(d_P=\min(1,\min_{i<j}|\mathbf p_i-\mathbf p_j|)\), with value one for fewer than two massive particles. For every integer \(L\ge0\) and every derivative \(D_0\) made of massive, radial and angular derivatives,

\[
|D_0F(P,r,\omega)|\le C_{N,L,D_0}\,d_P^L(1+|P|+|r|)^{-N}.
\tag{D3}
\]

For \(d_P<1\) move one member of a closest pair to the other and apply Taylor's theorem along the segment. Every jet at the coincidence vanishes, the shift has length at most one, and the same Schwartz weight is comparable along the segment. The constant is controlled by finitely many seminorms of \(F\) and is independent of the width of \(U_M\). Equation (D3) absorbs every finite product of the polynomial losses in (D1) and their derivatives, even at simultaneous coincidences. Products with \(F\) extend by zero on \(U_M\) and satisfy all required seminorm bounds. The factor \(p_i\cdot p_j/m^2\) costs only polynomial growth. In particular for a profile difference the cutoff multiplier times \(F\) converges with error \(O(\epsilon\ell_\epsilon)\) in every stated seminorm.

## Proof of the intertwiner theorem

On a canonical massive configuration \(P\) with charges \(q_i=\pm1\), let

\[
\mu=\sum_iq_i\delta_{p_i},\qquad
\nu=\varrho_0+\left(\sum_iq_i\right)\varrho_1,\qquad
\lambda=\mu-\nu.
\]

The total mass of \(\lambda\) is zero. These are multiplication operators in the massive variables by the CAR, so an ordinary density product means the full product of the corresponding measures. The Wick density pair uses \(\sum_{i\ne j}q_i q_j\) instead. All the operators in this section are decomposable over these massive configurations. The formulae respect the canonical particle symmetries. A finite permutation sum can always use the intersection of the corresponding permuted open neighbourhoods.

For \(k=r\theta,\ \theta=(1,\omega)\), set

\[
K_f^\xi(k)=\widetilde f(k)\int \xi(dp)\,\frac{p}{p\cdot k}\qquad (r>0).
\]

A superscript \(\xi\) here denotes one of the above measures or a single unit point mass. The lower bound \(p\cdot\theta\ge m^2/(p^0+|\mathbf p|)\) makes all angular and massive derivatives of \(p/(p\cdot\theta)\) polynomially bounded. If \(\int f=0\), then \(\widetilde f(r\theta)/r\) extends smoothly for all real \(r\) by the fundamental theorem of calculus, with all radial and angular derivatives rapidly decreasing at infinity. Thus \(K_f^\xi\) in this case has the same radial and angular bounds up to a polynomial in \(P\). Sector integrations respect these bounds by compactness and finite total variation, including atoms at any physical velocity.

For profiles \(\alpha,\beta\) abbreviate the scalar Weyl kernel after density integration by

\[
w(\alpha,\beta)=
 \int d\mu_0(k)\,
 \left(K_\alpha^\lambda\cdot\overline{K_\beta^\lambda}
           -\overline{K_\alpha^\lambda}\cdot K_\beta^\lambda\right).
\]

The difference must be formed in the integrand. It equals the integrand with \(\alpha\) replaced by \(\alpha-\beta\) in both terms. It and all its massive derivatives therefore grow at most as \(r^{-1}\) near zero, with polynomial dependence on \(P\) and rapid radial decay at infinity. Since \(d\mu_0=r\,dr\,d\Omega/(2(2\pi)^3)\), the integrals are absolutely convergent. Equivalently the original antisymmetric numerator vanishes linearly before either measure is integrated. Thus Fubini applies in total variation and gives the prescribed purely imaginary scalar, even when the two density variables coincide.

For a photon kernel \(F\) write

\[
L(F)=\int d\mu_0(k)
       \bigl(F^\mu(k)a_\mu^*(k)-\overline{F^\mu(k)}a_\mu(k)\bigr).
\]

We use this operator for \(F=K_{\alpha-\beta}^\lambda\), never for either singular summand separately. Creation appends one radial and angular variable with the above bounds and symmetrizes. Annihilation integrates an existing variable with the indicated density and a fixed matrix from the commutator. For derivatives in retained variables one differentiates under that integral, using the joint bounds of the input extension and the kernel. For each desired output weight one can retain an integrable factor \(\langle r_{\rm integrated}\rangle^{-4}\) and absorb every polynomial in \(P\) in the input weight. This proves the Schwartz bounds for the extension to **all** retained real radii. Both operations keep the original massive zero set, because it is independent of every integrated variable. Multiplication by \(w\) and by the Coulomb difference is allowed by the preceding estimates and (D3). These arguments apply inductively to every finite composition, and the physical restriction only uses the input at physical radii. Thus all coefficients are well-defined operators on \(\mathcal D_2^{\rm u}\), independently of the choice of generating extension.

For the algebra, the CCR with the prescribed minus sign give

\[
[L(F),L(H)]=\sigma(F,H)1,\qquad
\sigma(F,H)=\int d\mu_0(k)
   \bigl(\overline F\cdot H-F\cdot\overline H\bigr)
\]

fibrewise. This commutator is central among the operators in question. Expanding the two differences directly gives

\[
\sigma(K_{\alpha-\beta}^{\lambda},K_{\beta-\gamma}^{\lambda})
    = w(\alpha,\gamma)-w(\alpha,\beta)-w(\beta,\gamma).
\]

Consequently the formal BCH correction with coefficient \(e^2/2\) produces precisely the scalar phase for \((\alpha,\gamma)\). For the Coulomb factor define

\[
B_{s,\epsilon}(f_1,f_2)=
 \sum_{i\ne j}q_iq_j(v_i\cdot v_j)\,
          \Phi_s(f_1,f_2,g_\epsilon,p_i,p_j).
\]

It is real and symmetric in its two real arguments. Thus \(B_{s,\epsilon}(\alpha-\beta,\alpha+\beta)\) is the difference of the two diagonal values, so these expressions telescope at positive cutoff. Taking the convergent differences by (D1) proves telescoping with the prescribed sign \(s\,i e^2/2\). This argument never subtracts separate infinite limiting phases.

The Krein adjoint of \(L(F)\) on the common domain is \(-L(F)\) by the defining adjoint rule and absolute integrability of the packet pairings. Both scalar exponents are purely imaginary and commute with it. The diagonal intertwiner is one. These facts prove

\[
V_s(\alpha,\beta)V_s(\beta,\gamma)=V_s(\alpha,\gamma),
\qquad V_s(\alpha,\beta)^*=V_s(\beta,\alpha)=V_s(\alpha,\beta)^{-1}
\]

coefficient by coefficient. This completes (0).

Finally \([Q_{\rm BRST},a_\mu^*(k)]=-k_\mu c_1^*(k)\) and \([Q_{\rm BRST},a_\mu(k)]=k_\mu c_1(k)\). The massive densities are even and commute with \(Q_{\rm BRST}\). Since \(k\cdot K_{\alpha-\beta}^\lambda=\widetilde{(\alpha-\beta)}(k)\lambda(H_m)=0\), the commutator vanishes, with no distribution supported at \(r=0\) introduced by these integrals. Ghost number commutes as well. Hence if profile covariance is proved and (3) holds at one profile, (3) follows at every profile.

## The finite-cutoff pairing

Fix \(0<\epsilon<1\). From the time-component bound used in (D1), \(g_\epsilon(x)j_s^\mu(f,p;x)\) is Schwartz in \(x\) with every massive derivative bounded in each Schwartz seminorm by a polynomial in \(\mathbf p\). Fourier transformation and restriction to \(k=r\theta\) give the full radial and angular bounds, including an extension to negative radii. Testing the fixed tempered kernel \(D(x-y)\) on two such scalar functions gives polynomially bounded derivatives of the cutoff Coulomb kernel everywhere, including the massive diagonal. It follows by the creation, annihilation and multiplier argument above that each coefficient of \(R,S_s^{\rm as}\), their inverses and their Krein adjoints preserves the domain. All the bounds here may depend on \(\epsilon\).

For the intervening \(S^T\) one only needs a pairing. At a fixed coefficient, A.5 writes a term as a numerical tempered distribution \(t(x_1,\ldots,x_j)\) times an ordinary normal product. In a finite-packet pairing, after evaluating the CAR and CCR delta functions, every nonzero term pairs each remaining creation or annihilation variable of this normal product with an external variable. Spectator variables may occur on both sides. The spinors have polynomial growth by the given formulae. For fixed remaining shell variables \(Z'\), the spacetime test is a product of \(g_\epsilon(x_i)\) times plane waves with linear combinations of the on-shell momenta as frequencies. Each Schwartz seminorm is bounded by \(C_\epsilon\langle Z'\rangle^N\) for some finite \(N\) depending on the seminorm. The same bound, with a changed power, includes the spinors. The shell measures are locally finite and of polynomial growth. The product of the two packet bounds after spectator identification absorbs any polynomial, since every independent variable occurs on at least one side.

More explicitly, moving the entire left modifier to the bra and the right modifier to the ket is allowed already at the level of individual contractions. Indeed a chain of contracted massive density variables runs to an external packet on its outer side. It cannot close, because contractions run from an annihilator to a creator farther to its right, and each density is already normal ordered. Every auxiliary photon variable occurs in a rapidly decreasing cutoff kernel or a packet. The polynomial dependence of these kernels on massive variables causes no loss of absolute integrability, since the modifiers keep the massive configuration of the corresponding packet. Scalar multiplier integrals obey the same bounds, with compact sector variables integrated in total variation. Thus even before the auxiliary integrations the integrand is absolutely integrable in each spacetime Schwartz seminorm. The integrals converge in the complete Schwartz space, and the continuous functional \(t\) commutes with them. This also justifies the original prescribed order of testing and shell integration term by term. The order-zero and empty-product cases use the same estimates with trivial spacetime test. This proves the finite-cutoff assertion, without a choice of extension of the limiting form or an assumption that \(S^T(g_\epsilon)\) preserves the massive zero set.

## Quantitative convergence of the relative modifier

The following estimates describe the error of replacing each finite-cutoff bracket of the profile identity by its prescribed intertwiner. They also specify a sufficient hypothesis on scattering coefficients for this replacement **inside** a moving sandwich.

### A shell estimate

Let \(U_{s,\epsilon}(f,p,k)\) be \(-i\) times the Fourier transform of \(g_\epsilon j_s^\mu(f,p)\), with the vector index suppressed. This is the creation coefficient in the modifier's linear exponent after removing \(e\). For \(r>0\) put \(b_v=v\cdot\theta\), \(v=p/m\), and \(K_f^p=K_f^{\delta_p}\). For every integer \(j,N\ge0\) and every combination \(D'\) of massive and angular derivatives,

\[
\begin{split}
|D'\partial_r^j U_{s,\epsilon}(f,p,k)|
 &\le C\langle\mathbf p\rangle^M\langle r\rangle^{-N}
                (r+\epsilon)^{\zeta-1-j},\\
|D'\partial_r^j (U_{s,\epsilon}(f,p,k)-sK_f^p(k))|
 &\le C\langle\mathbf p\rangle^M\langle r\rangle^{-N}
               \frac{\epsilon\, r^{\zeta-1}}{(r+\epsilon)^{1+j}}
               \quad\text{if }\ \zeta=1\ \text{or }\ j=0.
\end{split}
\tag{D4}
\]

One can always take \(\zeta=0\) and can take \(\zeta=1\) when \(\int f=0\). For \(\zeta=0\) and arbitrary \(j\), the second bound holds with \(r^{-1-j}\epsilon/(r+\epsilon)\) in place of the displayed radial factor.

To prove this set

\[
I_s(u,w,v)=\int_0^\infty e^{isu t}g(w+s t v)\,dt,
\qquad u=rb_v/\epsilon.
\]

After scaling proper time the shell kernel is

\[
U_{s,\epsilon}=-i\epsilon^{-1}v
     \int e^{ik\cdot z} f(z) I_s(u,\epsilon z,v)\,d^4z.
\]

For \(u\ge0\), any fixed number of \(w,v\) derivatives of \(\partial_u^j I_s\) is bounded by a polynomial in \(\langle w,v\rangle\) times \(\langle u\rangle^{-1-j}\). For \(u\ge1\) the same derivatives of \(\partial_u^j(I_s-isg(w)/u)\) gain one further power of \(u^{-1}\). Indeed after \(j\) frequency derivatives the integrand has a factor \(t^j\). Integration by parts \(j+2\) times gives the first boundary coefficient by the \(j\)-th derivative at zero, and the rest obeys the improved estimate. The absolute integrals of all needed derivatives have polynomial bounds by \(v^0\ge1\) and decay of \(g\).

Taylor expansion in \(w\) around zero now gives

\[
U_{s,\epsilon}
 =-i\epsilon^{-1}v\widetilde f(k)I_s(u,0,v)+R_{s,\epsilon},
\qquad
|D'\partial_r^j R_{s,\epsilon}|
 \le C\langle\mathbf p\rangle^M\langle r\rangle^{-N}
                    \epsilon(r+\epsilon)^{-1-j}.
\]

For clarity, the integral remainder uses \(\epsilon z\cdot\nabla_w I_s(u,t'\epsilon z,v)\) integrated in \(0\le t'\le1\), with the ordinary coordinate derivative. Each chain derivative in \(r\) on \(I_s\) costs at most a polynomial in \(\mathbf p\) times \((r+\epsilon)^{-1}\), because \(b_v\) and \(1/b_v\) have polynomial bounds. Angular and massive derivatives on \(u\) cost powers of \(u\) times polynomial factors, absorbed by the corresponding frequency derivatives. Factors \(r\) from angular derivatives of the plane wave and arbitrary rapid decay at infinity are handled by integrating by parts in \(z^0\). Derivatives falling on \(f\) or \(I_s\) retain the bounds just proved. This proves the remainder estimate, taking extra decay for \(r\ge1\) as necessary.

For the leading term use \(|\widetilde f(r\theta)|\lesssim r^\zeta\) near zero, also after angular derivatives. When \(u\ge1\), \(g(0)=1\) gives the leading kernel \(sK_f^p\) and the extra \(u^{-1}\) gives the error in (D4), using \((r+\epsilon)/r\le1+b_v\). For \(u\le1\) we have \((r+\epsilon)/\epsilon\le1+1/b_v\). The bounds on \(U_{s,\epsilon}\) and on \(K_f^p\) separately then suffice, using smooth divisibility by \(r\) for \(\zeta=1\). This proves (D4). The estimates extend by integration to any of the measures \(\mu,\nu,\lambda\), denoted by a superscript on \(U\).

### The sector and the scalar phase

Define \(P_{s,\epsilon}(f)=R(f,g_\epsilon) S_s^{\rm as}(f,g_\epsilon)^s\) for a profile \(f\). Then \(S_{\rm mod}^T=P_{+,\epsilon} S^T P_{-,\epsilon}^{-1}\). For either sign the relative operator is \(P_{s,\epsilon}(\alpha)P_{s,\epsilon}(\beta)^{-1}\). In the right bracket of the Atlas identity the order of the profiles is reversed. Write

\[
A(f)=U_{-,\epsilon}^\nu(f),\qquad
B(f)=s U_{s,\epsilon}^\mu(f),\qquad
Z(f)=A(f)+B(f).
\]

Their respective pointwise limits at \(r>0\) are \(-K_f^\nu,\ K_f^\mu,\ K_f^\lambda\). The photon part of the relative operator, including its scalar Weyl phase, is exactly

\[
\exp\bigl(eL(Z(\alpha-\beta))\bigr)
\exp\left(\frac{e^2}{2}
 \bigl[\sigma(A(\alpha),B(\alpha))-\sigma(A(\beta),B(\beta))
                   -\sigma(Z(\alpha),Z(\beta))\bigr]\right).
\tag{D5}
\]

The remaining factor is the Coulomb exponential with \(s\,i e^2 B_{s,\epsilon}(\alpha-\beta,\alpha+\beta)/2\). These are finite-cutoff BCH identities using the displayed operator order.

Put \(f=\alpha-\beta\). Rewrite the bracket in (D5) as

\[
\sigma(A(f),B(\alpha))+\sigma(A(\beta),B(f))
                 -\sigma(Z(f),Z(\beta)).
\]

Now each integral contains a mean-zero factor. The error on replacing both entries by their pointwise limits is \(O(\epsilon\ell_\epsilon)\) with polynomial massive derivative bounds, without a diagonal loss. Indeed (D4) bounds the radial integral of the error by a constant times \(\int_0^\infty\langle r\rangle^{-2}\epsilon/(r+\epsilon)\,dr\), including the shell measure. In the limit the first two terms cancel pointwise, since for either profile \(b\) the integrand of \(\sigma(-K_b^\nu,K_b^\mu)\) is zero by reality of the measures. The last term tends to \(w(\alpha,\beta)\). Thus ordinary density products, including the coincident sector terms, give exactly the required sign and scalar. Combined with (D1), all relative scalar coefficients converge with error \(O(\epsilon\ell_\epsilon)\) after multiplication into any admissible packet, with all Schwartz seminorms.

### Packet convergence and a sufficient hypothesis for covariance

For each coefficient the relative operator minus \(V_s(\alpha,\beta)\), applied to a fixed test packet, has positive Fock norm \(O(\epsilon\sqrt{\ell_\epsilon})\) if the scalar errors are omitted. Including the scalar errors the bound is \(O(\epsilon\ell_\epsilon)\). To see this, telescope finite products, with one error at a time. For a photon kernel error the \(L^2(d\mu_0)\) bound is \(O(\epsilon\sqrt{\ell_\epsilon})\) by integrating \(r\langle r\rangle^{-4}\epsilon^2/(r+\epsilon)^2\). The other mean-zero kernels have bounded \(L^2\) norms up to polynomial factors in the massive variables. On each fixed finite photon sector the creation and annihilation norm bounds follow from symmetrization and Cauchy–Schwarz, with a fixed polarization matrix. The preceding scalar estimates and (D3) handle the remaining massive integral.

A stronger bound useful for passing to forms uses any fixed \(0<\gamma<1\). For each packet component consider all seminorms

\[
p_{N,D,\gamma}(F)=
 \sup_{P,r_j>0,\omega}
   (1+|P|+|r|)^N
   \prod_j\left(\frac{r_j}{\langle r_j\rangle}\right)^\gamma
   |D F(P,r,\omega)|,
\tag{D6}
\]

where \(D\) is any product of massive derivatives, angular derivatives and \(r_j\partial_{r_j}\). Every relative coefficient on the packet differs from the corresponding \(V_s\) coefficient by \(O(\epsilon^\gamma)\) in each such seminorm. Indeed (D4) with \(\zeta=1\) gives the factor \(\epsilon/(r+\epsilon)\) also after radial Euler derivatives. A created variable absorbs it by its weight in (D6). For an annihilated variable the inverse weight of the input costs at most \(C(1+r^{-\gamma})\), integrable with the shell density and the rapidly decaying kernel. With the error factor included its integral is \(O(\epsilon)\) since \(\gamma<1\). Other operators are uniformly bounded from finitely many such seminorms to any chosen one, by the same estimates and the Taylor argument in (D3), which keeps the radii fixed. The scalar errors are \(O(\epsilon\ell_\epsilon)=O(\epsilon^\gamma)\). These estimates permit finite compositions and also cover adjoints by reversing the profiles.

**Conditional implication.** Fix a reference profile, switching function and order \(n\). Suppose at that profile the coefficient pairings through order \(n\) converge on the specified domain. Suppose also that, on each fixed pair of particle contents and fixed massive zero neighbourhoods, each such cutoff pairing is bounded by a finite sum of products of (D6) seminorms of the two arguments, times \(C\epsilon^{-\delta}\) for some \(0\le\delta<\gamma<1\). All constants and seminorms must be independent of the two packets and \(\epsilon\). Then through order \(n\) the pairings at every other profile converge and obey (2) for this switching function. If these hypotheses hold for every switching function and the reference limits are switching-independent, so are the resulting limits.

Indeed the exact finite-cutoff identity acts on both packets by the corresponding relative coefficients with profiles in the order \((\eta,\eta')\) after the left Krein adjoint. Replacing them by their fixed limiting coefficients costs \(O(\epsilon^{\gamma-\delta})\) in the finite sum, by (D6) and preservation of the common zero neighbourhoods. The remaining pairings have fixed arguments in the original domain and converge by hypothesis. In particular no new value of a limiting form on an enlarged domain is required. The ordinary radial derivatives in (D4) can grow at \(r\sim\epsilon\). Convergence on each fixed pair of packets alone has not supplied the bound in (D6) for the scattering form.

## A finite-moment reduction under (1)

Here is a consequence using only convergence of the prescribed pairings, with no extra bound such as (D6). The number of moments in the conclusion is finite but is not estimated by this argument.

**Proposition.** Fix the mass, sector and scheme, an order \(n\), input and output particle contents, and one massive zero neighbourhood on each side. Suppose (1) holds through order \(n\) at a reference profile \(\beta\), for all switching functions and test pairs. There is an integer \(M\) such that for every profile \(\alpha\) with

\[
\int x^\kappa(\alpha-\beta)(x)\,d^4x=0
                         \quad (|\kappa|\le M)
\tag{D7}
\]

the pairings at \(\alpha\) on those packet classes converge through order \(n\) for all switching functions and satisfy (2) relative to \(\beta\). Their limits are independent of switching. If (1) holds at **all** profiles through order \(n\), \(M\) may be taken independent of both profiles. In that case, for a fixed reference \(\beta_0\) and each fixed pair of packets in the classes, the coefficient

\[
 [e^n]\bigl(V_+(\beta_0,\alpha)\, S_{\rm mod}(\alpha)\,
                         V_-(\alpha,\beta_0)\bigr)(\Psi,\Psi')
\tag{D8}
\]

is a polynomial of degree at most \(n\) in the moments \(\int x^\kappa\alpha(x)\,d^4x\) for \(|\kappa|\le M\). Here \(S_{\rm mod}(\alpha)\) denotes the series of limit forms. Full covariance through this order would require the corresponding polynomials to be constant.

**Proof.** Use the Fréchet space of Schwartz extensions for each component, with the closed linear constraints of vanishing on \(U_M\) and of canonical permutation symmetry where applicable. The neighbourhoods can be shrunk by taking finite intersections with their permuted copies. Only finitely many contents occur after applying modifier coefficients of total order at most \(n\). Work with all those contents, keeping the same massive neighbourhoods.

At fixed positive cutoff the preceding estimates give continuous pairings on these Fréchet spaces. Each coefficient of order \(j\le n\) is a polynomial of degree at most \(j\) separately in the real switching function and the real profile. This follows by counting one factor of each per power of \(e\) in a modifier and one switching function per microscopic vertex. Under the convergence hypothesis, for each fixed choice of the arguments the coefficient is bounded uniformly for \(0<\epsilon<1\), using continuity in \(\epsilon\) away from zero. Subtract a fixed normalized switching function to parametrize the affine space by the real Schwartz space with value zero at the origin. For the simultaneous assertion about all profiles do the same with a fixed profile and the space of zero-integral functions. Finite polynomial interpolation and polarization preserve pointwise boundedness and give finitely many families of continuous multilinear forms, taking real vector spaces if needed.

Each such family is bounded uniformly by a constant times a product of finitely indexed seminorms. To recall the argument, uniform boundedness gives the one-variable case. Fix the last argument and use induction on the others. The sets of last arguments for which a specified product bound holds with a specified integer constant are closed, and countably many cover the space by choosing increasing defining seminorms. Baire's theorem gives one such set with interior. Taking differences gives a bound on a neighbourhood of zero, then homogeneity gives a continuous seminorm bound in the last variable. In particular there is a finite maximum \(J\) of the ordinary radial derivative orders needed in the two packet variables, uniform for every switching function, and also for every reference profile in the simultaneous assertion. Seminorms of switching functions and profiles can enter the constants when evaluated at particular choices.

Take \(M\ge J+1\). For \(f=\alpha-\beta\) satisfying (D7), a higher Taylor version of (D4) gives, for \(0\le j\le J\),

\[
|D'\partial_r^j(U_{s,\epsilon}(f,p,k)-sK_f^p(k))|
 \le C\langle\mathbf p\rangle^{K}\langle r\rangle^{-N}
             \epsilon (r+\epsilon)^{M-1-j},
\qquad r>0.
\tag{D9}
\]

To verify it, expand \(I_s(u,\epsilon z,v)\) through degree \(M\) in \(w=\epsilon z\) at zero. In a term of degree \(l\ge1\), \(l\le M\), the Fourier transform of the moment-weighted profile \(z^\kappa f\), \(|\kappa|=l\), vanishes to order \(M+1-l\) at zero. If \(j_1\) radial derivatives fall on that transform and \(j_2=j-j_1\) on the oscillatory integral, the bound at \(0<r\le1\) up to polynomial massive factors is

\[
C\epsilon^l(r+\epsilon)^{-1-j_2}
       (r+\epsilon)^{\max(M+1-l-j_1,0)}
 \le C'\epsilon(r+\epsilon)^{M-1-j}.
\]

The integral remainder of degree \(M+1\) has bound \(C\epsilon^{M+1}(r+\epsilon)^{-1-j}\) by the proof of (D4). In the degree-zero term subtract \(sK_f^p\). For \(u\ge1\), the improved oscillatory bound on \(I_s-is/u\) against the zero of order \(M+1\) gives \(C\epsilon r^{M-1-j}\) up to polynomial losses. For \(u\le1\), \(r+\epsilon\lesssim(1+1/b_v)\epsilon\) and the two terms separately give the required bound, using the zero of order \(M\) in \(K_f^p\). Angular derivatives preserve each order of vanishing. At \(r\ge1\) arbitrary extra decay follows as in (D4). The same estimates hold on the negative radial extension with \(|r|\) in place of \(r\) by reality, and at zero by smoothness.

Consequently the relative operators on each fixed packet converge in every required seminorm up to radial order \(J\), with error \(O(\epsilon\ell_\epsilon)\). In fact the kernel error in (D9) is \(O(\epsilon)\) in these seminorms up to polynomial massive factors, and (D3) absorbs the losses of the scalar multipliers without increasing radial order. Telescope as before. The uniform multilinear bounds now justify the exact sandwich limit and give (2) for each pair satisfying (D7).

In the simultaneous case the cocycle identities applied to this conclusion show that (D8) is unchanged between any two profiles with the same moments through \(M\). When applying the pairwise conclusion inside (D8), take the finite maximum of the requisite bounds over the additional particle contents produced by its outer intertwiners. Expression (D8) is a polynomial of degree at most \(n\) in the affine profile variable, by counting factors at finite cutoff and taking the pointwise limit on every finite-dimensional affine subspace by interpolation. The moment map onto its finite-dimensional affine image has an affine section obtained by choosing preimages of a basis of differences. Evaluating (D8) on that section proves the asserted finite-dimensional polynomial representation. \(\square\)

This reduction isolates a possible defect involving low moments. In particular equality on profiles with matching moments of high enough order cannot by itself exclude a defect in their first moments.
