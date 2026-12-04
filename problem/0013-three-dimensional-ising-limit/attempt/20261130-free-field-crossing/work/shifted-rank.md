# A shifted-shell lower bound for the positive crossed rank

Let \(U_h\) be an exact free-scalar Fock energy shell, let \(W_E\) be the physical Fock space of energy at most \(E\), and write \(d(h)=\dim U_h\), \(D(E)=\dim W_E\). In occupation bases, \(C_h\) multiplies normalized Fock monomials. Suppose
\[
 A'=C_h^\dagger W C_h,\qquad A'-\Gamma Z=I+H,\qquad Z\succeq0.
\]
Here \(W\) is any Hermitian output weight and \(\Gamma\) transposes the external occupation index. Select two distinct modes \(i,j\) of the same single-particle energy \(\epsilon\). For exact crossing,
\[
 \boxed{\operatorname{rank}Z\ \ge\ d(h-\epsilon)D(E-\epsilon).}                    \tag{1}
\]
This bound allows arbitrary amplification and energy mixing in \(W\). The proof only uses the vanishing of one compression of \(A'\), so it applies to other creation Grams with the same multiplication relation.

## Multiplication relation on the whole shifted shell

Work on \(\mathcal S=U_{h-\epsilon}\otimes W_{E-\epsilon}\) with dimension \(M\), assuming \(h,E\ge\epsilon\). With \(b\) external and \(a\) physical oscillators, use the ordinary raising operators
\[
 V_{st}=b_s^\dagger\otimes a_t^\dagger:\mathcal S\longrightarrow U_h\otimes W_E,
 \qquad J=(V_{ji}-V_{ij})/\sqrt2 .
\]
The input occupations of the two selected modes can be arbitrary. Under the polynomial realization \(e_\alpha=x^\alpha/\sqrt{\alpha!}\), the operators \(b_s^\dagger,a_s^\dagger\) are multiplication by \(x_s\) on their respective legs. Thus \(C_h V_{ji}=C_h V_{ij}\) as maps, including all square-root occupation factors. In particular \(J^\dagger A'J=0\).

Write \(\Gamma_{\mathcal S}\) for the passive external transpose. Rectangular external raising matrices have real entries, so
\[
 \Gamma_{\mathcal S}(V_{st}^\dagger(\Gamma Z)V_{uv})=V_{ut}^\dagger ZV_{sv}.
\]
Let \(X=V_{ii}^\dagger ZV_{jj}\) and \(B=(X+X^\dagger)/2\). Compress the crossed identity by \(J\), multiply by \(-1\), and apply \(\Gamma_{\mathcal S}\). The result is
\[
 B=\tfrac12(V_{ji}^\dagger Z V_{ji}+V_{ij}^\dagger ZV_{ij})
   +\Gamma_{\mathcal S}(J^\dagger J)+\Gamma_{\mathcal S}(J^\dagger HJ).             \tag{2}
\]

## The positive floor

Put \(m_s=a_s^\dagger a_s\) and \(K=b_i\otimes a_j^\dagger-b_j\otimes a_i^\dagger\), with zero action where annihilation is impossible. Direct commutation of the two marked oscillator pairs gives
\[
 2\Gamma_{\mathcal S}(J^\dagger J)
 = K^\dagger K + I\otimes(m_i+m_j+2I)\ \succeq 2I_{\mathcal S}.                     \tag{3}
\]
In detail, with \(n_s=b_s^\dagger b_s\), the two diagonal products on the left are \((n_i+1)(m_j+1)+(n_j+1)(m_i+1)\). The cross terms are \(-b_i^\dagger b_j\otimes a_i^\dagger a_j\) and its adjoint. The same cross terms occur in \(K^\dagger K\), whose diagonal products are \(n_i(m_j+1)+n_j(m_i+1)\). The equal mode energies keep the number-preserving terms within the stated energy cutoffs.

For \(H=0\), (2) and (3) imply \(B\succeq I\). Any vector in \(\ker X\) has zero \(B\)-quadratic form, hence \(X\) is invertible. Since \(\operatorname{rank} X\le\operatorname{rank}Z\), this proves (1). The finite-shell statement counts the surviving directions irrespective of their eigenvalues.

## Rank density in the three-dimensional scalar

Take the two modes at \(\epsilon=3/2\) from the first excited level. Write \(N=2h\), \(S=\lfloor2E\rfloor\). The exact-shell generating function has the Euler-product multiplicities \(p(n)=n\) for odd \(n\), zero for even \(n\). The cumulative generating function has the same multiplicities with \(p(1)\) increased by one. Both are reduced (the support has greatest common divisor one) and their multiplicities are polynomially bounded. Bell's ratio theorem for reduced partition identities therefore gives consecutive-coefficient ratio tending to one for both sequences. Iteration three times yields
\[
 \frac{d(h-3/2)}{d(h)}\to1,\qquad \frac{D(E-3/2)}{D(E)}\to1 .
\]
The theorem is stated as Theorem A of Bell and Burris, *Partition Identities I: Sandwich Theorems and Logical 0–1 Laws*, Electronic Journal of Combinatorics **11** (2004), R49, [author's PDF](https://www.math.uwaterloo.ca/~snburris/htdocs/MYWORKS/PREPRINTS/sand.pdf).

Consequently, whenever \(h\) and \(E\) both tend to infinity, independently of their ratio and uniformly over admissible exact reweightings,
\[
 \boxed{\frac{\operatorname{rank}Z}{d(h)D(E)}\longrightarrow1.}                      \tag{4}
\]
In particular the physical shifted-output rank target \(\operatorname{poly}(L)D(2L)\) is excluded at \(h=E=L\), where the central and shifted entropy coefficients are respectively \(2c_3\) and \(2^{2/3}c_3\). The result concerns multiplication in the free Fock model.

## A small central defect

Assume \(\|H\|_{\rm op}\le\eta\). The first two terms on the right side of (2) together form an operator \(B_0\succeq I\). On \(\ker X\) the compression of \(B\) vanishes, so
\[
 (M-\operatorname{rank}Z)_+ \le \|B-B_0\|_F^2
  =\|J^\dagger HJ\|_F^2\le M\eta^2\|J\|_{\rm op}^4 .
\]
Here the partial transpose preserves the Frobenius norm. The raising-operator norms on the shifted domain give \(\|J\|_{\rm op}^2\le2\lfloor h/\epsilon\rfloor\lfloor E/\epsilon\rfloor\). Hence rank density one also holds if \(\eta hE\to0\). For comparable shells the [adaptive-marker refinement](adaptive-marker.md) gives density one for every vanishing error and a positive rank fraction for fixed \(\eta<1\).

The [exact verifier](../script/verify_shifted_rank.py) checks the multiplication relation, rectangular partial transpose, positive floor, and centered error identity on an occupied two-mode fixture with a complex energy-mixing output weight. Its [record](../output/shifted-rank-verification.json) also gives direct finite-shell values of the dimension lower bound in three dimensions.
