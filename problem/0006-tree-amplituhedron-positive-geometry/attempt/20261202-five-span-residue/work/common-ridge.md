# Common real ridge at arbitrary external corank

For \(k\ge2\), \(n\ge k+4\), and arbitrary strictly positive external data, the reached ridge of five consecutive labels is the common real boundary closure of the two outer facets. At a dense relatively open set it is the boundary of a two-sided wedge. The middle physical divisor meets that patch only at the ridge. The two outer facets induce opposite orientations there. This extends the [corank-one argument](corank-one-common-ridge.md); it does not compute the facet forms.

## Exact rank of the exterior projection

Write \(q:\mathbb R^n\to V=\mathbb R^{k+4}\) for the external map with columns \(Z_i\); \(I=12345\), \(S_0=\mathbb R^I\), \(S=qS_0\), and \(J=I^c\) in label order. Put \(d=k-2\). Let \(W\) be a nonnegative source \(k\)-plane, and \(U\) its exterior projection of rank \(r\). In a representative matrix of \(W\), choose \(k-r\) inside columns completing the exterior column span. Taking determinants with these fixed inside columns shows that all exterior maximal minors in the induced orientation on \(U\) are nonnegative. The ordering is uniform because every inside label precedes every exterior one.

The induced exterior map \(Z':\mathbb R^J\to V/S\) has strictly positive \((k-1)\)-minors: use the quotient volume form that prepends \(Z_1,\dots,Z_5\) to a determinant. We claim \(\operatorname{rank}(Z'|_U)=\min(r,k-1)\). For \(r\le k-1\), nonzero vectors in \(U\) have at most \(r-1\) sign changes after dropping zeros, while every nonzero vector of \(\ker Z'\) has at least \(k-1\). For \(r=k\), failure of surjectivity would give a nonzero vector in \(\operatorname{row}(Z')\cap U^\perp\). Its maximum sign variation when filling zeros would be at most \(k-2\) from the first subspace and at least \(k\) from the second. These are the positive/nonnegative sign-variation bounds and dual bounds of [Karp, Theorem 1.1, Lemma 1.11 and Corollary 1.12](https://arxiv.org/pdf/1503.05622). The case \(r=0\) is immediate. The same kernel bound with \(q\) before quotienting also gives injectivity on \(W\). Hence
\[
 \dim(qW\cap S)=k-\min(r,k-1).
\]
The entire reached Schubert ridge \(\mathcal A\cap\{Y:\dim(Y\cap S)\ge2\}\) is therefore exactly the image of the closed source region \(r\le d\).

The dense source cell is the one with precisely the bases using at least two inside labels. The moment-curve Taylor construction in the [corank-one proof](corank-one-common-ridge.md#the-closed-source-region) is nonempty for arbitrary finite \(|J|\) by taking its spacing parameter small enough. The [positroid closure order](https://math.mit.edu/~apost/papers/tpgrass.pdf#page=65) and compactness give the full reached ridge as the closure of the dense cell image.

## A lifted patch fills the actual wedge

At a dense source point, \(W+S_0\) is disjoint from \(\ker q\): its exterior part in the kernel would lie in \(U\cap\ker Z'=0\), and \(q\) is injective on \(S_0\). Choose a complement \(H\) to \(\ker q\) containing \(W+S_0\). Pull back each nearby point of the smooth Schubert ridge via the inverse of \(q:H\to V\). Its source has exterior rank at most \(d\) because the lift preserves its intersection with \(S_0\); all initially allowed minors remain strict. This yields a smooth source lift of a full ridge patch.

In a lifted representative, let \(c_i\) be the inside columns and let \(B\) be the \(d\times |J|\) coefficient matrix in an oriented exterior basis, with all maximal minors positive. Perturb just the **last** exterior column by
\[
 (-1)^{k-1}\tau c_1+(-1)^{k-2}\eta c_5,\qquad \tau,\eta\ge0.
\]
Adjoining the last standard coordinate row to \(B\) gives all nonnegative maximal minors: expansion in this last row gives a positive minor of \(B\) when the last column is selected and zero otherwise. A minor with one inside label and \(d+1\) exterior labels factors into one of those minors times the determinant of that inside column, the \(d\) basis columns and the perturbation. Moving \(c_1\) to the first slot and \(c_5\) to the second gives nonnegative coefficients, strict when the inside label differs from the contributing endpoint and the exterior set includes the last column. Minors using more exterior columns vanish. Initially positive minors stay positive locally.

For the outer physical brackets \(p_1,p_5\), omitting labels 1 and 5 respectively, Cauchy–Binet now gives strictly positive factors times \(\eta,\tau\), with no cross term. For the middle bracket \(p_3\), both coefficients are strictly positive by the same calculation with inside label 3. Every other physical bracket has a complementary source basis using two inside labels and is strict along the ridge patch. The transverse Jacobian in \((p_1,p_5)\) is invertible; adjoining the smooth lifted ridge variables gives a local diffeomorphism through the patch. Since the physical signs also constrain the image to \(p_1,p_5\ge0\), the local real image is exactly the quadrant. The middle bracket vanishes only at the corner in that neighborhood. The two outer facets are \(1234\) and \(2345\); their induced ridge orientations are the opposite boundary orientations of the two quadrant faces. Taking closure of the dense patch image gives the same full reached ridge on both sides. A simultaneous signed cyclic shift handles any five consecutive labels; the shift signs agree for ranks \(k\) and \(k+4\).

This proves where the two actual residues can meet and fixes their relative orientation. Unit normalization and recursive residue existence for the facet forms remain open.
