# Two-port cancellation of the opposite-side Ward companion

The [conditional complement](ward-companion-complement.md) removed a symmetric one-port lobe from the signed opposite-side companion response. A genuinely two-port lobe need not cancel: a reflection can interchange its ports. In that case its signed influence is the product of the isolated local port contrast and the isolated exterior port contrast. The exterior need not have the same reflection. No near-disconnection assumption on either half is required.

## Exact factorization in the original complement

Keep the same finite free doubled-current law, conditioned on the odd record, an actual magnetic bridge event, and its exposed anchor-side cluster. Work on the remaining optional Ising quotient after identifying every forced odd component. Use \(v\) for the opposite endpoint label and \(w_\pm\) for the two transverse companion labels. Require both companions to lie in that exterior. Split this quotient into ferromagnetic graphs \(L,H\) with disjoint edge sets and exactly two shared vertices \(s,t\), with \(w_\pm\) in \(L\) and \(v\) in \(H\). All raw lattice edges between collapsed clusters are retained, including parallel edges. Define the following **isolated zero-field** correlations:
\[
 r=G_L(s,t),\quad h=G_H(s,t),\qquad
 d_i=G_L(w_+,i)-G_L(w_-,i),\quad g_i=G_H(v,i)
 \quad(i=s,t).
\]
For the glued graph \(K=L\cup H\) the signed contrast is exactly
\[
 G_K(v,w_+)-G_K(v,w_-)
 =\frac{d_sg_s+d_tg_t}{1+rh}.
 \tag{1}
\]
To prove it, the isolated boundary law of \(L\) has density \(1+r\,\sigma_s\sigma_t\) relative to the uniform two-spin law. The odd function given by multiplying that density by the conditional mean of \(\sigma_{w_+}-\sigma_{w_-}\) has Fourier coefficients \(d_s,d_t\) on \(\sigma_s,\sigma_t\) (the only two odd characters). Integrating it against the isolated \(H\) law with insertion \(\sigma_v\) gives the numerator. The same calculation without insertion gives \(1+rh\). The formula also works if \(v\) is a shared port. It has no inverse factor \(1-r^2\), so no deterioration when the two ports of a half are strongly aligned.

If an isolated reflection of \(L\) exchanges \(w_+\leftrightarrow w_-\) and \(s\leftrightarrow t\), then \(d_t=-d_s\) and (1) becomes
\[
 \frac{[G_L(w_+,s)-G_L(w_+,t)]\,[G_H(v,s)-G_H(v,t)]}{1+rh}.
 \tag{2}
\]
A reflection fixing both ports instead makes both local coefficients zero. More generally, (1) splits into one symmetric and one antisymmetric product, since its numerator is
\[
 \tfrac12(d_s+d_t)(g_s+g_t)+\tfrac12(d_s-d_t)(g_s-g_t).
\]
Thus an approximate local reflection error only enters the even port combination \(d_s+d_t\); the antisymmetric combination still pays the exterior contrast.

## Quantitative attenuation and the remaining term

For any zero-field FK pair difference \(G(x,s)-G(x,t)\), the cluster indicators coincide on \(s\leftrightarrow t\). Thus in (2) the absolute local and exterior factors are bounded by \(1-r\) and \(1-h\), respectively. In particular the complete conditional signed contrast is bounded by \((1-r)(1-h)/(1+rh)\), rather than a sum of two connection probabilities. If, for example, \(H\) has optional direct parallel edges of total Ising coupling \(J_0\) between its two ports, then \(h\ge\tanh J_0\) by ferromagnetic monotonicity, so its loss factor is at most \(2e^{-2J_0}\). If the two exterior raw labels already belong to the same forced odd component, they are one quotient label from the outset; the reflected contrast is then exactly zero by the one-port identity. A disjoint exterior still can transmit a sign: take \(L\) as two identical edges from \(w_+\) to \(s\) and \(w_-\) to \(t\), and let \(H\) connect \(v\) only to \(s\). The signed contrast is exactly the product of the two edge hyperbolic tangents. Thus equality of the local branch shapes alone does not annul a port-swapping lobe.

Multiply (1) or (2) by the original companion multiplier \(c-1\) and the original oriented bridge sign. These are pointwise statements at the original bridge/odd-record/anchor-side-cluster weight and apply to a measurable choice of lobe at those data. Rather than charging every such lobe by its total probability, the outside Ward remainder on the symmetric two-port class can now be charged by the bridge-weighted product of the two isolated contrasts. This does not price a third contact, companions inside the exposed side, or the prevalence of the two-port class at the required macroscopic normalization.
