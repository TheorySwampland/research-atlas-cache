# Folding bounds the connected cap-corner correction

The [straight-line reflection](closed-collar-corner-reflection.md) leaves a mixed even–odd magnetic test. Folding the original nearest-neighbor law gives a bound on this test for arbitrary smooth windows. Including the tips, trimming a width-\(w\) cap-corner tube changes the Ward-normalized original-law connected linear response by at most \(C(w+4)^3\chi_R/R^2\). In particular the full linear test, not just its Wick part, is unchanged in the limit for fixed \(w\) off Coulomb.

## Folded spin domains

Let \(S\) be one of the affine diagonal reflections from the corner geometry. Use an \(S\)-invariant finite free host, then take the original free limit. No nearest-neighbor edge joins the two strict sides of the diagonal lattice plane \(x_1\pm x_2=k\), with \(k\) integer. For each strict plus-side representative \(x\) put \(U_x=(\sigma_x+\sigma_{Sx})/2\), \(V_x=(\sigma_x-\sigma_{Sx})/2\). On the fixed plane put \(U=\sigma\) and \(V=0\); extend \(U\) evenly and \(V\) oddly to the other side. Each strict-side representative has a label specifying which of \(U,V\) is nonzero.

Given the label set \(A\) of the \(U\) sites, the two nonzero sign fields are independent zero-field Ising fields on induced graphs: \(U\) on \(A\) together with the fixed plane, and \(V\) on the strict-side complement. In fact a paired interior bond contributes \(2J(U_xU_y+V_xV_y)\); a paired bond to the fixed plane contributes \(2J U_x U_y\); any fixed-plane bond retains its original weight. There is exactly one fair sign per strict-side site before weighting, regardless of label, and one per fixed-plane site. Thus the label law has weight the product of the two partition functions written relative to fair signs.

The normalized zero-field log partition function is increasing and supermodular in the selected nonnegative edge couplings: its first derivatives are nonnegative and its mixed second derivatives are covariances of spin products, nonnegative by Griffiths. For induced edge sets, intersection is exact and union is contained in the edge set induced by the union of the vertex sets. Consequently the increasing supermodularity passes to the domain selection. The plane is included in every \(U\) domain, and complementation for \(V\) exchanges union and intersection without changing the supermodularity inequality. The label weight is therefore log-supermodular and the label law is FKG.

For strict representatives or plane sites, write \(F(A)=\mathbb E[U_aU_c\mid A]\), \(H(A)=\mathbb E[V_bV_d\mid A]\), with absent variables zero. These are nonnegative, respectively increasing and decreasing in \(A\) by Griffiths and the domain extension by zero. Independence at fixed labels and the spin flips imply \(\operatorname{cum}(U_a,U_c,V_b,V_d)=\operatorname{Cov}(F,H)\); in particular the bound includes coincident indices. The label FKG sign and \(FH\ge0\) give
\[
 0\le -\operatorname{cum}(U_a,U_c,V_b,V_d)
 \le \mathbb E[U_aU_c]\,\mathbb E[V_bV_d].
\]

## One odd contraction gives a window gradient

In a plus image bond \(\{a,b\}\) the odd spin product is \(U_aV_b+V_aU_b\). In the mixed term with an even magnetic window and an odd one, expand them on representatives (with the usual factor two at strict sites). For endpoints on the minus side reflect them to representatives, retaining the sign on the odd variable. The bound above then sums against absolute weights on the half-space. The even convolution is bounded by \(C\chi_R/A_R\). For the odd one the kernel on strict representatives is nonnegative by the folded law and is
\[
 \mathbb E[V_b V_d]=\tfrac12[G_0(b-d)-G_0(Sb-d)].
\]
For an odd profile \(g_{\rm odd}\), the odd extension of \(|g_{\rm odd}|\) from the positive half-space is globally Lipschitz with the same order of Lipschitz constant: \(g_{\rm odd}\) vanishes on the fixed plane, so the bound across the plane follows by the line segment through it. Its coefficient scale is \(A_R^{-1}\) and its Lipschitz scale is \((R A_R)^{-1}\). The absolute-weight half-space sum against the positive kernel is a whole-space convolution against this extension, up to the factor two. Translating that convolution moves the kernel difference to the profile. It costs at most \(C|b-Sb|_1\chi_R/(R A_R)\), or zero when \(b\) is fixed. The same estimate applies with \(a\) as the odd endpoint. This argument uses translation invariance only after passing the folded sign bound to the original infinite-volume free law.

Each endpoint in a straight image class is \(O(w+4)\) from its reflection plane. For \(w\) smaller than a sufficiently small fixed fraction of \(R\), there are \(O(R(w+4)^2)\) such bonds, and the Ward factor is \(R\). With \(A_R^2=R^3\chi_R\), summing the product of the even and odd bounds gives \(C(w+4)^3\chi_R/R^2\). The tips have \(O((w+4)^3)\) bonds and cost the same using the ordinary cross-pairing bound, without a gradient. Thus one may also take slowly increasing trim widths with \((w+4)^3\chi_R/R^2\to0\). The original-law connected correction is now controlled without changing the buffered window pair. The proof does not transfer cumulants to the trimmed starting law or bound signed curvature along the modified paths.
