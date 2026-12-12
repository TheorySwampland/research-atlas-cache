# Parafermion branching and reduction at 2

Let \(V\) satisfy the problem hypotheses. Suppose there is a vacuum-preserving vertex algebra embedding
\[
U=K(\mathfrak{sl}_2,k)\hookrightarrow V,\qquad k\ge3\text{ odd},
\]
whose conformal vector \(e\) belongs to \(V_2\). The two conformal vectors may differ. Weight compatibility and \(L_V(1)e=0\) follow below. Set
\[
m=k+2,\qquad N=\operatorname{lcm}(3,k,m),\qquad
\delta=\begin{cases}0&k\equiv1\pmod4,\\1&k\equiv3\pmod4.\end{cases}
\]
We prove a contraction \(Z_V=f^t g\) by weakly holomorphic vector-valued modular forms of weights \(6\delta,-6\delta\), respectively, with coefficients in \(\mathbb Z((q^{1/N}))\) at infinity. Their representations are dual and factor through \(\mathrm{SL}_2(\mathbb Z/N)\). The charge-zero projection below is taken on the symmetric sector after reduction modulo 2.

## Branching law

Write \(c_U=2(k-1)/m\). By [Dong–Kac–Ren, Theorem 5.3](https://arxiv.org/pdf/1810.04790#page=10), \(U\) is simple, rational, \(C_2\)-cofinite and of CFT type, with finitely many simple modules \(M_i\). Write \(h_i\) for their lowest weights. By [Abe–Buhl–Dong, Theorem 4.5](https://arxiv.org/pdf/math/0204021#page=9), \(U\) is regular. Thus even as a weak module \(V\) splits and we have a \(U\)-linear retraction \(\pi:V\to U\). Here \(U_1=0\) since the degree-one currents in the defining affine algebra have zero Heisenberg commutant. For \(x\in V_1\), \(e_2x\) is on the vacuum line, but \(e_2\pi(x)\) has zero vacuum component, so \(e_2x=0\). Skew symmetry gives \(x_2e=0\). Since \(L_V(1)x=0\), \(x_2^*=-x_{-2}\) for the invariant form. Hence \(L_V(1)e\) pairs trivially with \(V_1\), proving quasiprimary status. The translation argument below proves \(w_1u=0\) on \(U\) without assuming weight compatibility, so the embedding preserves weights. We obtain the decomposition
\[
V\simeq\bigoplus_i M_i\otimes B_i.
\]
Here \(H=L_V(0)-L_U(0)\) commutes with all \(U\)-modes by weight compatibility. The commuting gradings \(L_V(0),L_U(0)\) are simultaneously diagonalizable since the second is semisimple on the ordinary simple summands and preserves each finite-dimensional \(V_d\). Thus one can take the decomposition separately on each \(H\)-eigenspace. At eigenvalue \(d-h_i\) a copy of \(M_i\) has its top in \(V_d\). The multiplicity is finite, bounded by \(\dim V_d\), and vanishes for \(d<0\). This argument uses no regularity of the commutant.

For \(u\in U\), define columns
\[
F_{u,i}=\operatorname{Tr}_{M_i}o(u)q^{L_U(0)-c_U/24},\qquad
B_i(\tau)=\operatorname{Tr}_{B_i}q^{H-n+c_U/24}.
\]
The argument \(\tau\) distinguishes the branching function from its multiplicity space. The multiplicity bound and convergence of \(Z_V\) give absolute, locally uniform convergence for \(B_i(\tau)\). Zhu's theorem gives holomorphy for the inserted traces, so coefficientwise factorization yields
\[
\operatorname{Tr}_V o(u)q^{L_V(0)-n}=F_u(\tau)^t B(\tau).
\]
All shifts cancel in this equation. In particular \(F_{\mathbf1}\) and \(B\) have integral coefficients.

The bracket weights of states in \(U\) agree in \(U\) and \(V\). To see this, write \(P=L_V(-1)\), \(w=\omega_V-e\) and \(D=w_0\). Translation compatibility gives \(Du=0\) on \(U\). By skew symmetry,
\[
e_0\omega_V=-Pe+P(2e)-\tfrac12 P^2 L_V(1)e+\tfrac16 P^3 L_V(2)e=Pe
\]
since \(e\) is quasiprimary, \(L_V(2)e\) is in the vacuum line, and all higher modes vanish by weight. Hence \(Dw=D\omega_V=Pw\). The zero-mode derivation identity gives \([D,w_j]=(Pw)_j=-j w_{j-1}\). For \(u\in U\), descending from \(w_j u=0\) at large \(j\) using \(Du=0\) proves \(w_j u=0\) for every \(j\ge0\). Consequently bracket \(L[0]\), a linear combination of the ordinary nonnegative Virasoro modes, restricts to that of \(U\).

Let \(\rho_0\) be the modular representation on the full one-point traces of \(U\). The corresponding representation for \(V\) is trivial since it is one-dimensional, \(T\) acts by \(e^{-2\pi i n}=1\), and \(S^2=(ST)^3\). For fixed \(\gamma\in\mathrm{SL}_2(\mathbb Z)\) and fixed \(\tau\in\mathbb H\), Zhu's transformation law applied to both algebras gives
\[
F_u(\tau)^t b=0,\qquad b=B(\tau)-\rho_0(\gamma)^t B(\gamma\tau)
\]
for every bracket-homogeneous \(u\), hence all \(u\) by linearity. See [Krauel–Miyamoto, (1.2)](https://arxiv.org/pdf/1501.00124#page=3).

To show \(b=0\), keep this vector fixed. As functions of \(z\in\mathbb H\), the columns \(F_u(z)\) span a module over holomorphic scalar functions closed under differentiation. Indeed the one-variable case of [Krauel–Miyamoto, Lemma 5, (2.8)](https://arxiv.org/pdf/1501.00124#page=6) expresses the trace with \(o(e)o(u)\) as a finite sum of such columns with holomorphic coefficients. The derivative divided by \(2\pi i\) is that trace minus \((c_U/24)F_u\). Thus every derivative of \(F_u(z)^t b\) vanishes at \(z=\tau\). Analytic continuation gives zero identically.

If \(b\ne0\), choose \(i\) with \(b_i\ne0\) and minimal \(h_i\) among its support. The top spaces of the \(M_j\) are distinct simple modules of the finite-dimensional semisimple Zhu algebra by [Dong–Jiang, Theorem 3.1](https://arxiv.org/pdf/math/0603588#page=5). Choose \(u\) representing the central idempotent selecting the \(i\)-th top. The coefficient of \(q^{h_i-c_U/24}\) in \(F_u^t b\) is \(b_i\dim M_i(0)\ne0\), a contradiction. This proves
\[
B(\gamma\tau)=\rho_0(\gamma)^{-t}B(\tau)
\]
even in the presence of dependent ordinary characters.

## Odd level

Write \(\mathrm e(t)=\exp(2\pi i t)\). The labels in type \(A_1\) are \((\ell,p)\) with \(0\le\ell\le k\), \(p\bmod 2k\), \(p\equiv\ell\bmod2\), identified by \((\ell,p)\sim(k-\ell,p+k)\). Take the unique even \(\ell\) and write \(p=2a\), \(a\in\mathbb Z/k\). Put \(r=\ell+1\), \(x=(r+m)/2\). These \(x\) are representatives for the nonzero pairs \(\{\pm x\}\) modulo \(m\).

By [Dong–Kac–Ren, Theorems 5.3 and 6.2](https://arxiv.org/pdf/1810.04790#page=11), using the affine \(A_1\) sine matrix, the full trace action is
\[
\begin{aligned}
\rho_0(T)_{(r,a)}&=\mathrm e\left(\frac{r^2}{4m}-\frac1{12}-\frac{a^2}{k}\right),\\
\rho_0(S)_{(r,a),(r',a')}&=\frac2{\sqrt{mk}}\sin\left(\frac{\pi rr'}m\right)\mathrm e(2aa'/k).
\end{aligned}
\]
The \(S\)-sum in that theorem runs over both representatives of each class. Their contributions agree because replacing \(r'\) by \(m-r'\) preserves the sine for odd \(r\) and shifting the other charge by \(k\) preserves the phase for even \(p\). This accounts for the factor 2.

Set \(f=\eta^{12\delta} F_{\mathbf1}\), \(g=\eta^{-12\delta}B\). The weight-six multiplier of \(\eta^{12}\) is \(-1\) on both \(S,T\). Denote the twisted representation on \(f\) by \(\rho\), so \(g\) transforms by \(\rho^{-t}\). We claim
\[
\rho=\chi_3\otimes W_{m,+}^{-}\otimes W_{k,-},
\qquad \chi_3(T)=\mathrm e(2/3),\quad\chi_3(S)=1 .
\]
Here \(\chi_3\) comes from the cyclic quotient of order 3 of \(\mathrm{SL}_2(\mathbb F_3)\) by its normal quaternion subgroup, or equivalently \(A_4/V_4\) after quotienting the center. For an odd \(d\) and \(s=\pm1\), write \(G_{d,s}=\sum_{y\bmod d}\mathrm e(sy^2/d)\). The cyclic Weil representation is
\[
W_{d,s}(T)_{y,y}=\mathrm e(sy^2/d),\qquad
W_{d,s}(S)_{y,z}=G_{d,s}^{-1}\mathrm e(-2syz/d).
\]
It factors through \(\mathrm{SL}_2(\mathbb Z/d)\) by [Strömberg, Definition 5.1, Definition 5.10, Remark 5.11 and Lemma 5.12](https://arxiv.org/pdf/1108.0202#page=12), since odd level gives even signature. The superscript minus denotes the odd subspace in the basis \(e_x-e_{-x}\) for the indicated representatives.

For \(T\), one has \(r=2x-m\) and
\[
\frac{r^2}{4m}-\frac1{12}+\frac\delta2
\equiv\frac{x^2}{m}+\frac23\pmod1.
\]
For \(S\), the odd Fourier matrix has numerator \(-2i\sin(4\pi xx'/m)\) and \(\sin(\pi rr'/m)=-\sin(4\pi xx'/m)\). Thus the two asserted representations agree on \(T\) and differ on \(S\) by at most a global scalar. That scalar equals 1 by \(S^2=(ST)^3\). This proves the claim.

Consequently \(f,g\) have the asserted opposite weights and principal level dividing \(N\). Their integral Laurent expansions follow from the diagonal \(T\)-action and the product expansion of \(\eta^{\pm12}\). They are holomorphic on \(\mathbb H\), since \(\eta\) has no zeros there. Every cusp expansion after slashing by a modular transformation is a constant matrix times the corresponding column, with finite principal part and coefficients in \(R=\mathbb Z[\zeta_N,1/N]\). Indeed \(G_{d,s}\overline{G_{d,s}}=d\) by character orthogonality, so these Gauss sums are units in \(R\).

## Symmetric sector

On any quaternion subgroup \(Q_8\subset\mathrm{SL}_2(\mathbb Z/N)\) with central involution \(-I\), the cubic character is trivial, so the action is the stated tensor product of Weil actions pulled back by reduction. From the original sine and Fourier matrices, \(\rho(-I)=\rho_0(S)^2\) is exactly \(a\mapsto-a\). Here the sine matrix with normalization \(2/\sqrt m\) squares to the identity by ordinary sine orthogonality restricted to odd labels, and the normalized charge Fourier transform squares to inversion. Hence both columns, of even weights, satisfy \(f_{x,a}=f_{x,-a}\) and \(g_{x,a}=g_{x,-a}\).

Use the full label basis and its dual for the pairing. The restrictions to the respective invariant sublattices give
\[
Z_V=f^t g=\sum_x f_{x,0}g_{x,0}
+2\sum_{x,\{a,-a\},\,a\ne0} f_{x,a}g_{x,a}.
\]
In particular the symmetric pair basis has Gram entries 2 away from charge zero. No identification of the two symmetric lattices as perfect duals at 2 is required.

Over \(R/2R\), projection of either symmetric column to its charge-zero coordinates intertwines the full modular group with \(\chi_3\otimes W_{m,+}^-\) or its dual, respectively. For \(T\) the charge-zero factor is 1. For \(S\) the charge-zero output in the second factor is \(G_{k,-}^{-1}\sum_a v_a=v_0\) because equal paired terms cancel and \(G_{k,-}\equiv1\pmod2\) by the same pairing. Complex conjugation gives the dual statement. Thus on \(Q_8\) the two targets are the odd Weil representation and its dual, with the usual coordinate pairing modulo 2. This is a quotient map. An equivariant splitting or a projection law modulo 4 has not been assumed.
