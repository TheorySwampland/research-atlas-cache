# Removing the cap-corner rim from both cubical rewire paths

The area-optimal cubical construction can excise the actual cap-corner intersections on both branches, using a single deletion mask in the original lattice. The cut starts from a common trimmed graph and keeps the normalized exact Ward data. Its Wick-subtracted linear test still has the same limiting target. The extra cuts stay in a two-step halo of the removed region.

## A common preimage cut

Use the two bijections \(\pi_\pm=\pi^{\pm1}\) of [the cubical collar](area-optimal-closed-collar.md). Let \(V\) be any finite set of sites to insulate. Write \(E_0\) for the original nearest-neighbor bonds and define
\[
 U=\pi_+^{-1}V\cup\pi_-^{-1}V,\qquad
 D=\{\{x,y\}\in E_0:x\in U\text{ or }y\in U\}.
\]
Use \(E_0\setminus D\) as the preimage of **both** endpoints. In physical coordinates, start both straight paths from the original graph with just the bonds incident to \(V\) removed. The plus endpoint is \(\pi_+(E_0\setminus D)\) and the minus endpoint is \(\pi_-(E_0\setminus D)\). Every site of \(V\) is isolated throughout both paths: the site is isolated at the base and its preimage was isolated for each endpoint. The base cancels from the signed log-density score. The two endpoint deletions respectively isolate \(V\cup\pi_+^2 V\) and \(V\cup\pi_-^2 V\), so their extra isolated sites are within two lattice steps of \(V\). The coupling masks themselves have no deleted bond without an endpoint in these sets. In particular this is not an instruction to delete all bonds in a wider slab.

For the actual nested rectangles, choose \(V\) to be the lattice \(\ell^1\) tube of integer radius \(w\ge1\) about the rectangle-corner sites in the two active cap planes \(x_3=\pm R\). In each such plane the four corner sequences are four arithmetic progressions, each of \(2R+1\) sites, with successive steps \((\pm1,\pm1,0)\). Each progression lies in a line segment of length \(O(R)\). Cover a segment by \(O(1+R/w)\) balls of radius \(O(w)\); their lattice volume is \(O(w^3)\) each. Thus \(|V|\le C(Rw^2+w^3)\) and \(|D|\le12|V|\). For fixed \(w\) large enough to contain the incident range-three bonds at each cap corner, this removes the entire cap-corner intersection neighborhood at linear cost in \(R\). The extended in-plane folds away from the caps are not removed.

## The target and its linear Wick subtraction

Use the same original buffered windows and variance normalization as in [the matched-rim test](closed-collar-matched-rim-defect.md). The exact signed rewire endpoint response differs from the untrimmed target by at most \(C|D|\chi_R/R^3\). This uses the *same* preimage law for both endpoints, even though the physical masks can differ. It applies to \(w\le R\) with \(w^2\chi_R/R^2\to0\), in particular fixed \(w\) on a subsequence with \(\chi_R=o(R^2)\).

The linear signed log-density difference can still be tested in the **undeformed** critical law. There is no need to claim equal degree after trimming. In its Wick part the change from an edge \(\{x,y\}\in D\) is, up to a sign and the factor \(\beta_c R/2\),
\[
 (u_{\pi_+ x}v_{\pi_+ y}+u_{\pi_+ y}v_{\pi_+ x})
 -(u_{\pi_- x}v_{\pi_- y}+u_{\pi_- y}v_{\pi_- x}),
\]
where \(u=G_0f\), \(v=G_0g\). Each difference of products places one discrete gradient on a smooth-window convolution, because \(|\pi_+ x-\pi_- x|_1\le2\); the other convolution is undifferentiated. On the rim the bounds are \(C\chi_R/(R A_R)\) and \(C\chi_R/A_R\), respectively, with \(A_R^2=R^3\chi_R\). Hence the total Wick change is again \(C|D|\chi_R/R^3\). Combined with the untrimmed two-gradient bound \(C\chi_R/R^2\), the Wick part vanishes in the same regime. No separate pointwise degree cancellation at the new boundary is required.

The two estimates permit the trimmed connected response to be tested against the original exact Ward target. They do not bound the change of its connected part: the pulled-back four-spin insertion changes shape at bends, and moving a smooth window only controls the translated Wick factors, not a general cumulant at that bend. Also, changing the starting measure from the original law to the trimmed base would change the connected test; the bound above was evaluated in the original law. The construction removes the microscopic cap-corner junction itself as an obligatory place to linearize, not the signed estimate on the remaining collar and halo.
