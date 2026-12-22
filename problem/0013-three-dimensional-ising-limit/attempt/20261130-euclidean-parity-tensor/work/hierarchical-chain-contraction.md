# Exact contraction of the two magnetic visit orders

The two paths can visit the same tagged sites in different orders. The moment estimate for physical intersections bounds each order by a magnetic chain. Here the entire matrix of pairings between these chains has a limit. This computes the loss incurred when the order is forgotten, and identifies the bubble factor that persists even when order is retained. The finite-scale application to the physical probability is in [the native-order estimate](native-order-affinity.md).

Write \(G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}\) for the three-dimensional nearest-neighbor free two-point function, \(Q_D=\{|x|_\infty\le D\}\), and \(B_D=\sum_{Q_D}G^2\). Assume \(B_D\to\infty\) and \(B_{\lfloor tD\rfloor}/B_D\to1\) for every fixed \(t>0\). These assumptions follow on the all-Gaussian contradiction branch from [the inverse-bubble estimate, (2)–(4)][BUB]. The endpoint exponent alone is not used to infer slow variation.

Fix \(k\ge1\), use labels \(0,\ldots,k\), anchor \(y_0=0\), and sum the other \(k\) positions over the lattice. Set \(g_D=G\,\mathbf1_{Q_D}\). For every order \(\pi\) of the labels define
\[
 v_\pi(y)=B_D^{-k/2}\prod_{i=1}^{k}g_D(y_{\pi(i)}-y_{\pi(i-1)}),
 \quad T_D(\pi,\sigma)=\sum_y v_\pi(y)v_\sigma(y).
\]
Prescribing the increments of a chain and the anchored label determines all its positions, even for an interior anchor. Thus \(v_\pi^2\) is a probability law. Under this law the \(k\) increments are independent with mass \(\nu_D(z)=g_D(z)^2/B_D\). The contraction \(T_D\) is the Hellinger affinity of the two resulting position laws.

There is a finite recursive formula for the limiting matrix. In a \(\pi\)-ordered interval of labels, select uniformly one of the links between consecutive labels and cut there. Repeat independently in its two children down to singletons. An order \(\sigma\) agrees with the resulting binary tree if the labels of every subtree are consecutive in \(\sigma\). Both orders of the two children are allowed. Let \(w(\pi,\sigma)\) be the probability of agreement. Then
\[
        T_D(\pi,\sigma)\longrightarrow w(\pi,\sigma),\qquad
        \lim_{D\to\infty}\|T_D\|_{2\to2}=2^k.                       \tag{H1}
\]
Equivalently \(w=1\) for one label. For any longer interval, sum \(w(\pi_L,\sigma_L)w(\pi_R,\sigma_R)/k'\) over the cuts for which the two \(\pi\)-blocks are disjoint consecutive \(\sigma\)-blocks, where \(k'\) is the number of links in that interval. Here \(\sigma_L,\sigma_R\) are the restrictions to the respective label sets. In particular \(w(123,213)=1/2\) while \(w(1234,2413)=0\). A tree on \(k+1\) distinct labeled leaves has exactly \(2^k\) admissible orders by choosing the order of the children at each internal node. Therefore every row of \(w\) sums to \(2^k\). The matrix is symmetric and positive semidefinite as the limit of Gram matrices, hence its constant row sum is its largest eigenvalue. This proves the norm assertion once entrywise convergence is known. For \(k=1,\ldots,6\) the recursion respectively gives \(2,6,22,90,394,1806\) nonzero entries in a fixed row, with row sums \(2,4,8,16,32,64\).

## Separation of lengths under one squared chain

For each fixed \(A>1\), the maximum \(\nu_D\)-mass of a radial interval \([r,Ar]\), \(1\le r\le D\), tends to zero. For bounded \(r\) use \(B_D\to\infty\); for larger \(r\) the mass is bounded by \((B_{\lceil Ar\rceil}-B_{\lfloor r/2\rfloor})/B_D\), with the upper radius truncated at \(D\). Slow variation bounds this fraction uniformly once the lower radius is large. Thus with probability tending to one, the ordered magnitudes of the \(k\) increments are all separated by factors greater than \(A\), their minimum diverges in probability, and their maximum is less than \(D/2\). The latter uses slow variation at \(1/2\). With ties broken independently the relative ranks of their lengths form a uniform permutation. The binary tree obtained by cutting at the largest link recursively consequently has exactly the law specified above.

In each interval its largest red increment dominates the displacement between any point in one child and any point in the other. For \(A>10k\) every such displacement, up to sign, differs from that increment by at most \(k/A\) of its length. If \(\sigma\) disagrees with the tree, take the first subtree, descending from the root, where its child blocks do not occur contiguously. The \(\sigma\) traversal crosses between these children at least twice. The two resulting increments have comparable lengths, within a factor of two. This property has probability \(o(1)\) under \(v_\sigma^2\). By Cauchy–Schwarz its contribution to the affinity is \(o(1)\). Red samples violating fixed-\(A\) length separation or the outer cutoff also have vanishing affinity mass. The analysis applies to chains with any anchored label and to both orientations of every link.

## Relative weights of agreeing orders

On agreement, each internal node provides exactly one \(\sigma\) link crossing its two children. This pairs the \(k\) increments of \(\sigma\) bijectively with the \(k\) increments of \(\pi\); write the paired increments as \(\tilde e=\pm e+h\), \(|h|_\infty\le k|e|_\infty/A\). Since the largest \(|e|_\infty\) is below \(D/2\), all \(\tilde e\) are inside the cutoff. It remains to compare their angular and radial magnetic weights.

Put \(q(n)=G(ne_1)\). For \(|h|_\infty\le |z|_\infty/(8k+8)\), telescoping the lattice gradient estimate gives
\[
 |G(z+h)-G(z)|\le C\frac{|h|_\infty}{|z|_\infty}\,
                       q(\lfloor c|z|_\infty\rfloor)
\]
for sufficiently large \(|z|_\infty\). Indeed the axial-direction absolute difference in the proof of the gradient estimate is bounded by \(Cq(n)\log(2q(\lfloor n/2\rfloor)/q(n))/n\le C'q(\lfloor n/2\rfloor)/n\), with \(n\) the maximal coordinate. The transverse differences are bounded by a fixed number of these axial differences. Summing along coordinate steps stays at a comparable distance. [Aizenman–Duminil-Copin, proof of the gradient estimate, (4.50)–(4.51)][GRAD]

Under \(\nu_D\), \(q(\lfloor c|e|_\infty\rfloor)/G(e)\) is bounded in probability, uniformly in \(D\): its second moment is at most \(C\), since the numerator-square sum over \(Q_D\) is at most \(CB_D\). For the latter comparison send each \(e\) to the coordinatewise contraction \(\lfloor c'e\rfloor\) with \(c'>0\) sufficiently small. Its multiplicity is bounded by a fixed constant and MMS gives \(G(\lfloor c'e\rfloor)\ge q(\lfloor c|e|_\infty\rfloor)\) outside a fixed ball. Thus except on red probability \(Ck/A\), all \(k\) ratios are at most \(\sqrt A\). With \(A\) sufficiently large depending on \(k\), the product \(v_\sigma/v_\pi\) on agreeing red samples satisfying these bounds is \(1+O_k(A^{-1/2})\). The red exceptional set contributes at most the square root of its probability to any affinity. First take \(D\to\infty\) at fixed \(A,k\), then \(A\to\infty\). The agreeing contribution converges to its tree probability \(w(\pi,\sigma)\), completing (H1).

The calculation remains valid for a tagged point in the interior of an observation box with distance at least \(cD\) from its boundary, when all other sites are required to remain in that box. With red probability \(1-o(1)\) all increments are shorter than \(cD/(2k)\); the entire path of labels then lies inside. Upper bounds with an arbitrary sentinel site near the boundary still follow by extending the position sums to the entire lattice.

## What the contraction can contribute to a physical intersection

Summing all nonnegative visit orders gives an unnormalized contracted diagram asymptotic to
\[
                  (k+1)!\,2^k B_D^k                                      \tag{H2}
\]
in the unrestricted anchored sum. The same coefficient holds for an interior anchor as above. The term with \(\pi=\sigma\) already contributes \(B_D^k\) for every fixed \(\pi\). This identifies precisely which combinatorial factor is saved by keeping visitation order, and why that calculation by itself leaves the return bubble. The physical ordered-backbone moment is bounded above by these chains after the two actual source normalizations; removing the history-dependent deleted-domain restrictions to obtain those chains is a separate inequality. An exact coefficient or distributional limit for the physical number of meetings would require control of that inequality.

[BUB]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md
[GRAD]: https://www.ihes.fr/~duminil/publi/20194dising.pdf#page=29
