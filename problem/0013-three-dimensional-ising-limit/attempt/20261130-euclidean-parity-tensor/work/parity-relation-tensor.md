# Parity relation tensors and Euclidean price

## 1. The exact Ising interface

Fix a finite pair of FK source components \(K_r,K_b\) and the two source paths \(\gamma_r,\gamma_b\) used in the existing four-source routing construction. All cycle spaces, trace maps, and ranks use \(\mathbb F_2\). All tensors below have coefficients in \(\mathbb C\), with bases indexed by these finite binary spaces. These are two different roles for a field; no change of characteristic is invoked. Let
\[
V=Z(K_r)\oplus Z(K_b)
\]
be the direct sum of their cycle spaces. A candidate pair of marked cuts \(\alpha\) defines a linear trace-difference map
\[
L_\alpha:V\longrightarrow P_\alpha.
\]
The affine offset is denoted \(d_\alpha\). Under the uniform cycle-space law, the matching event is
\[
L_\alpha z=d_\alpha.
\]
Writing \(U_\alpha=\operatorname{row}(L_\alpha)\subset V^*\) and
\(r_\alpha=\dim U_\alpha\), its probability is exactly
\[
\mathbf 1_{\{d_\alpha\in\operatorname{im}L_\alpha\}}\,2^{-r_\alpha}.
\]
For two candidate cut pairs \(\alpha,\gamma\), put
\[
r_{\alpha\gamma}=\dim(U_\alpha+U_\gamma),\qquad
c_{\alpha\gamma}=\dim(U_\alpha\cap U_\gamma)
=r_\alpha+r_\gamma-r_{\alpha\gamma}.
\]
Their simultaneous matching probability is the affine compatibility indicator times \(2^{-r_{\alpha\gamma}}\).

This is the exact linear-algebraic quantity in the existing second-moment certificate:
\[
D(K_r,K_b)=
\sum_{\alpha,\gamma}\nu_\alpha\nu_\gamma
I_{\alpha\gamma}\,2^{c_{\alpha\gamma}},
\]
where \(\nu\) is a probability on individually compatible, physically valid marked-cut certificates, and \(I_{\alpha\gamma}\) is simultaneous affine compatibility. The cuts and \(\nu\) may depend on the FK record and source locations, before the uniform cycle variables are sampled. If no compatible certificate is available, the bound on that record is zero; it cannot be discarded without paying its original probability.

For a family available on the whole original source-weighted law, a uniform bound on \(\mathbb E_{\rm src}D\) gives \(\mathbb E_{\rm src}(1/D)\ge 1/\mathbb E_{\rm src}D\). More generally, on a measurable favorable set \(F\), Cauchy--Schwarz gives a connection lower bound \(\mathbb P_{\rm src}(F)^2/\mathbb E_{\rm src}[\mathbf1_F D]\). Returning through the original switching identity requires the original two-point normalizers and fixed positive source-profile fraction. No such uniform estimate has been established here.

## 2. Two-cut relation tensor

For linear maps \(A:V\to W_A\) and \(B:V\to W_B\), define
\[
T_{A,B}=\sum_{z\in V}e_z^{(0)}\otimes e_{Az}^{(1)}
                                  \otimes e_{Bz}^{(2)}.
\]
Let \(U_A,U_B\subset V^*\) be their row spaces, with
\[
r_A=\dim U_A,\quad r_B=\dim U_B,\quad
c=\dim(U_A\cap U_B).
\]

Choose a basis of \(U_A\cap U_B\), extend it separately to bases of \(U_A,U_B\), and then to a basis of \(V^*\). The corresponding invertible changes of coordinates on the three tensor legs put \(T_{A,B}\) into the tensor product
\[
\Delta_{\{0,1,2\}}(2)^{\otimes c}
\otimes E_{01}(2)^{\otimes(r_A-c)}
\otimes E_{02}(2)^{\otimes(r_B-c)}
\otimes L_0.
\]
Here \(L_0\) is a nonzero local tensor at party \(0\); it contributes zero price. Unused output coordinates give fixed local factors or zero padding, removable and reinsertable by local maps. Thus the factorization is an exact equivalence for price, not an inequality.

Place the three parties at \(x_0,x_A,x_B\) in a Euclidean spectral flat. Let
\[
a=\|x_0-x_A\|,\qquad b=\|x_0-x_B\|,\qquad
W_{0AB}=W(\operatorname{conv}\{x_0,x_A,x_B\}).
\]
The mean-width theorem and tensor-product additivity give
\[
\boxed{
H(T_{A,B})=(r_A-c)a+(r_B-c)b+cW_{0AB}
=r_Aa+r_Bb-c(a+b-W_{0AB}).
}
\tag{2.1}
\]
For a nondegenerate triangle in its plane, \(W_{0AB}\) is half its perimeter. In particular, for an equilateral triangle of side \(\ell\),
\[
\boxed{H(T_{A,B})=\ell(r_A+r_B-\tfrac12c),\qquad
c=2(r_A+r_B-H(T_{A,B})/\ell).}
\tag{2.2}
\]

The geometry matters. If \(x_0\) lies between \(x_A,x_B\) on a line, then \(W_{0AB}=a+b\), and (2.1) is blind to \(c\). A nondegenerate placement, or a collinear placement with \(x_0\) outside the segment, is required to see common parity information.

For the Ising cut maps, (2.2) yields the exact identity
\[
2^{c_{\alpha\gamma}}
=2^{\,2(r_\alpha+r_\gamma)-2H(T_{L_\alpha,L_\gamma})/\ell}
\]
under an equilateral placement. Consequently the existing second-moment denominator is an exponential moment of a *Euclidean price deficit*. This is a reformulation of \(D\), not yet a bound on it.

## 3. What the price does not see

The affine offsets \(d_\alpha,d_\gamma\) do not enter (2.1). Changing an offset is a local permutation of the output basis, so the spectral price is unchanged. The compatibility indicator \(I_{\alpha\gamma}\) therefore remains a separate affine problem.

The price is also an algebraic invariant, not a probability assigned to the outer FK graph. Conditional on a fixed FK graph, the uniform cycle-space law makes the rank formula exact. Averaging over FK graphs still requires the original source-biased measure. A large price or a compatible record by itself gives no lower bound on its FK probability.

## 4. A multiway lower bound

For maps \(A_i:V\to W_i\), define
\[
T_{\mathcal A}=\sum_{z\in V}e_z^{(0)}
                         \otimes\bigotimes_{i=1}^k e_{A_i z}^{(i)},
\qquad U_i=\operatorname{row}(A_i).
\]
For every nonempty \(I\subseteq\{1,\ldots,k\}\), a basis of
\(\bigcap_{i\in I}U_i\) is readable from the input and from each output in \(I\). Choose a linear section of this shared readout at the input, set all complementary input coordinates to zero, read only the shared coordinates at the retained outputs, and contract other outputs against the all-ones covector. This explicitly gives one summand per shared label, without any cancellation of fibers. Hence
\[
\boxed{
H(T_{\mathcal A};x_0,\ldots,x_k)
\ge
W\!\left(\operatorname{conv}\{x_0\}\cup\{x_i:i\in I\}\right)
\dim\!\left(\bigcap_{i\in I}U_i\right).
}
\tag{2.3}
\]
This is a genuine multiway constraint, but it only sees common intersections.

## 5. A non-distributive example invisible to pairwise intersections

Let \(V=\mathbb F_2^2\), and define
\[
A_1(x,y)=x,\qquad A_2(x,y)=y,\qquad A_3(x,y)=x+y.
\]
The three row spaces are distinct lines, so every pairwise intersection is zero. Nevertheless, after contracting the input leg of \(T_{A_1,A_2,A_3}\) against the all-ones covector, the output tensor is
\[
\mathcal A_G=\sum_{x,y\in G}e_x\otimes e_y\otimes e_{x+y},
\qquad G=\mathbb F_2.
\]
Over \(\mathbb C\), the finite Fourier transform on each leg gives
\[
\mathcal A_G\ \simeq\ \Delta_{\{1,2,3\}}(|G|)
=\Delta_{\{1,2,3\}}(2).
\]
Indeed, the binary Hadamard transform sends this tensor to a nonzero scalar multiple of \(e_0^{\otimes3}+e_1^{\otimes3}\). It is invertible over \(\mathbb C\). It is not invertible in characteristic two, and \(\mathbb F_2\) is not a subfield of \(\mathbb C\). By restriction monotonicity for the complex coefficient tensor,
\[
\boxed{H(T_{A_1,A_2,A_3})\ge
W(\operatorname{conv}\{x_1,x_2,x_3\}).}
\tag{2.4}
\]
For an equilateral output triangle of side \(\ell\), the right side is \(3\ell/2\).

Thus pairwise transverse row spaces do not imply that three outputs are jointly independent: a non-distributive linear relation can create a Fourier-shared label. This finite example does not improve the existing second-moment estimate. Pairwise independence already removes its off-diagonal inflation, and no benefit from a higher moment follows merely from the presence of a three-way relation.

**Correction on continuation.** The first committed version used \(G=\mathbb F_2^2\) after defining one-bit output maps and consequently overstated this bound by a factor of two. It also incorrectly treated a change of characteristic as a field extension. The tensor convention and calculation above replace both claims.

## 6. The next probabilistic construction

The useful higher-order object is an actual intersection of affine witness events, including its compatibility and exact probability. [Affine core subtraction](affine-core-subtraction.md) derives a stronger connection certificate by removing a shared intersection from the second moment and paying it separately. It can improve an exponentially small old certificate to an exact constant in a finite affine example. This is a new finite certificate, not a source-weighted critical estimate.

## References

- OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*, especially the price calculus, mean-width law, Hilbert-space extension, and crossing theorem: https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026
- Existing affine cut-routing identity and its exact source-biased measure: https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/shared-parity-routing.md

