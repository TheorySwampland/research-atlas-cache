# The first transverse wavelength correction is a one-row spectral sum

The [finite-cylinder pilot](../experiment/flat-shear-cut-pilot/README.md) sees a wavelength-dependent calibration of the native shear. To identify which microscopic states can cause it, vary only the transverse in-slice coupling \(g\) out of decoupled \(xz\) rows. The isolated one-row magnetic band has **no first-order correction** to its normalized shear. The second-order difference between transverse momenta is a \(\cos(2k_y)\) harmonic whose coefficient only uses **other odd one-row states at the same longitudinal momentum**. In particular no growing three-dimensional transfer computation is needed to evaluate that coefficient.

## Put the current in a fixed representation

Use the [native transfer representation](flat-shear-transfer-current.md). The longitudinal and axial couplings are fixed and positive; the shear is in the longitudinal \(x\) direction, read across axial \(z\) slices. Let \(D(g)^2=D(0)^2 e^{gW}\), where \(W=\sum_{x,y} Z_{x,y}Z_{x,y+1}\), with at least five periodic rows. The interslice \(K\) is independent of \(g\). Define the positive transfer and the fixed Hermitian current in the conjugate representation by
\[
 H(g)=K^{1/2}D(g)^2 K^{1/2},\qquad \mathcal J=J/i.
\]
The earlier unitary \(V=T^{-1/2}D K^{1/2}\) gives \(V^*TV=H\) and \(V^* QV=J\). Thus the diagonal matrix element of \(\mathcal J\) in a normalized eigenstate of \(H(g)\), divided by \(\sin k_x\) up to the orientation convention, is its native-to-endpoint shear ratio. At fixed cylinder width it is also the large-buffer ratio whenever this eigenbranch is the top eigenstate supported by the probe in its momentum sector. No large-buffer approximation is used in the diagonal matrix element itself.

Normalize the one-row transfer so its simple even Perron vector \(0\) has eigenvalue \(1\); divide \(H(g)\) by the same fixed product normalization. At \(g=0\), \(H(0)\) is a tensor product of row transfers \(h\). The one-row current \(\mathfrak j\) commutes with \(h\) since the transverse term in the [exact commutator](flat-shear-conservation-defect.md) is absent. It also commutes with row spin flip. The current \(\mathcal J\) is the sum of these row currents and annihilates the product vacuum (the real row Perron state is unique, whereas \(\mathfrak j\) changes sign under complex conjugation). Fix an odd row eigenstate \(\chi\) of nonzero momentum \(k_x\) with \(\sin k_x\ne 0\):
\[
 h\chi=\mu\chi,\qquad \mathfrak j\chi=j_*\chi,\qquad 0<\mu<1 .
\]
Let \(\chi_r\) have this excitation on row \(r\) with vacuum on all other rows. Assume at total longitudinal momentum \(k_x\) the \(\mu\)-eigenspace of \(H(0)\) is exactly the span of these states. Then its \(k_y=k\) Bloch vector \(u_k\) is simple in that joint momentum sector and has an analytic normalized continuation \(u_k(g)\). The gap and radii of analyticity here are only finite-cylinder ones.

## Second order and the row parity rule

Write \(M=H'(0)=\sum_e M_e\), indexed by adjacent row pairs \(e\). Let \(R\) be the reduced inverse of \(\mu-H(0)\) on the orthogonal complement of the whole band in the fixed longitudinal momentum space. It commutes with the individual row spin flips and \(\mathcal J\). The derivative of \(u_k(g)\) in the orthogonal gauge is \(R M u_k\). Since \((\mathcal J-j_*)u_k=0\), expansion of the normalized expectation gives
\[
 \langle u_k(g),\mathcal J u_k(g)\rangle
 =j_*+g^2\langle M u_k, R(\mathcal J-j_*)R M u_k\rangle+O(g^3).
 \tag{1}
\]
This cancels all first-order shifts even though the transfer eigenvalue can disperse at first order. It also cancels the unknown second derivative of the eigenvector.

Each \(M_e\) toggles precisely the parities of the two rows in \(e\). Thus the contribution involving input rows \(r,r'\) and edges \(e,e'\) vanishes unless \(\{r\}\triangle e=\{r'\}\triangle e'\). For \(r\ne r'\) this forces the two edges to share one vertex and their other endpoints to be \(r,r'\). Consequently the quadratic coefficient is \(A+2B\cos(2k)\), by transverse translation and reflection. This excludes a first-neighbor harmonic at quadratic order; it is not an expansion in the numerical value of \(k\).

## Compute the coefficient from a single row

For a longitudinal position \(x\), write \(L_x=K_{\rm row}^{1/2}D_{\rm row}^2 Z_x K_{\rm row}^{1/2}\) with the same row Perron normalization as \(h\). The edge operator on \(e\) is \(\sum_x L_x\otimes L_x\) on those two rows, times \(h\) on every untouched row. Take a joint eigenbasis of \(h,\mathfrak j\) and translation on the odd row sector at momentum \(k_x\). Write the other eigenstates as \(m\), with eigenvalues \(\nu_m,j_m\) for \(h,\mathfrak j\). Let \(n_x\) be the row length, \(a=\langle 0,L_0\chi\rangle\), and \(b_m=\langle m,L_0 0\rangle\). The cross coefficient between input rows at distance two is
\[
 B=\sum_{m\ne\chi}|n_x a b_m|^2(j_m-j_*)
       \left[\frac1{(\mu-\nu_m)^2}
                    -\frac1{(1-\mu\nu_m)^2}\right].
 \tag{2}
\]

To see (2), take the two input outer rows and the single middle row connecting them. There are exactly two matching parity patterns. If both edges move the odd excitation into the middle, both input branches require the outer rows to end in vacuum. The intermediate state is then a single \(m\) at momentum \(k_x\), with transfer eigenvalue \(\nu_m\) and current \(j_m\). Each matrix element is \(n_x a b_m\), by longitudinal translation. The state \(\chi\) is excluded by the reduced inverse. If both edges instead add two odd rows, the common intermediate state must have \(\chi\) on both outer rows because each branch leaves one of them untouched. The middle row has momentum \(-k_x\) and can be the complex conjugate of \(m\). Its eigenvalue is still \(\nu_m\) and its current is \(-j_m\), since the transfer is real and \(\mathfrak j\) is imaginary. The product of the two edge matrix elements is \(\mu^2 |n_x a b_m|^2\), with \(\mu\) from the untouched excitation in each branch. The intermediate full eigenvalue is \(\mu^2\nu_m\) and its current minus \(j_*\) is \(j_*-j_m\). Inserting both denominators gives the difference in (2). The triple with \(m=\chi\) has exactly zero current defect. No disconnected terms from distant rows enter this harmonic.

The bracket in (2) is positive for every contributing \(m\), because \((1-\mu\nu_m)^2-(\mu-\nu_m)^2=(1-\mu^2)(1-\nu_m^2)\). The unresolved sign is thus a **weighted difference of one-row current eigenvalues**, not a cancellation between unknown transverse correlations. If every coupled row state has current \(j_*\), the quadratic wavelength mismatch vanishes exactly. The formula does not give the sign when those current differences have both signs, and it cannot be continued to the isotropic critical coupling without control of higher orders and of the transfer gaps.
