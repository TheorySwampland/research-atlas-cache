# The exterior still sees a dipole after local elimination

A [native detour](closed-collar-dipole-detour-compensation.md) makes the conditional midpoint ferromagnetic at small fixed contrast and identifies when a paired terminal readout cancels. The normalization seen by the exterior is a different term. It can distinguish the two orientations even after the center, detour **and both terminals** have been summed. The statement below is for sparse disjoint reversals in the physical endpoint, with all other terms kept fixed.

## One retained spin detects the orientation

Use the detour motif, keeping the physical label at each eliminated site. Let \(z\) be a retained odd site whose sign changes the native odd field at \(s\) by \(2J_z\), \(J_z>0\), but changes neither the field at \(t\), the path's interior fields, nor \(H\). On a flat cap take \(z\) one step transverse to the oriented row from \(s\); the detour lies in the row's vertical plane. Fix the exterior spins other than \(z\). The original local conditions are realized by specifying the center to be even, both terminals and path interiors to be odd, and the exterior neighbor labels and signs giving \(|H|\ge H_0>0\). For a single oriented row direction, one may use an even neighbor of the center in the transverse direction for \(H\), and label the other native neighbors of the center odd. The unused asymmetric terms involving \(s,t\) have their other endpoints fixed. All these specifications concern a bounded set of physical spins and are compatible for the flat motif.

For \(z=\pm1\), the local exterior partition function at the two orientations is \(Z_*(z)(1\pm l(z))\), with
\[
 l(z)=k\,[m_s(z)-m_t(z)],\qquad
 k=\tfrac12\tanh H\,\tanh(2a).
\]
Here the means are in the conditional two-spin midpoint. The even factor \(Z_*(z)\) is common to the two choices of orientation, not constant as \(z\) varies. In particular the log-odds of the retained spin at the two orientations differ by exactly
\[
     2\,[\operatorname{atanh} l(+1)-\operatorname{atanh} l(-1)].
\]
This identity includes the exterior normalization and is independent of any conditional terminal readout.

With respect to the field \(h_s\) of the midpoint,
\[
 \partial_{h_s}(m_s-m_t)
 =\operatorname{Var}(s)
  \left[1-\tfrac12\big(\mathbb E[t\mid s=+]-\mathbb E[t\mid s=-]\big)\right].
\]
All four midpoint weights, after normalization, are bounded below by a positive constant uniformly in this bounded motif and bounded contrasts. Hence the derivative is uniformly positive: the variance factor is bounded below, and the conditional difference stays strictly below \(2\). Integrating through the field step \(2J_z\), and using \(|H|\ge H_0\), gives a retained log-odds difference of absolute size at least \(c|a|\) for small fixed contrasts. This detector does not require the terminal probe to have unequal coefficients. For example, at an exterior configuration giving terminal fields \(h_s=-h_t\ne0\), the previous paired terminal-sum response vanishes, but \(l=k(m_s-m_t)\) is nonzero if \(H\ne0\).

## Sparse batch consequence

Choose \(N\) potential patches at mutually separated cap positions, with their supports enlarged to include the selector \(z\) and all bonds touching the sites eliminated. Reverse the chosen center contrasts between the two laws, keeping all other physical terms the same. Retain all labels and all spins outside the eliminated sets, including the \(N\) selector signs. Separation can be chosen so that after conditioning on the retained record other than those signs, each sign is in its own factor after local elimination; no eliminated patch touches two selectors. This applies also on configurations where the labels fail to realize the detour. Good patches are those realizing the label and background conditions of the one-selector calculation. Goodness is determined without any selector sign.

The conditional affinity (the sum of square roots of the products of probabilities) of the selector signs is at most \((1-c'a^2)^M\) if \(M\) patches are good: the conditional laws are products, their single-site probabilities stay in a fixed compact subinterval of \((0,1)\) by finite energy, and each good site's log-odds difference is at least \(c|a|\). Bad sites cost at most one. If \(p_\pm\) are the marginals of the remaining retained record, the affinity of the complete retained records is bounded by
\[
 \sum_x \sqrt{p_+(x)p_-(x)}\,e^{-c'a^2 M(x)}
 \le \big(\mathbb E_+e^{-2c'a^2M}\big)^{1/2}.
\]
The last step is Cauchy–Schwarz. The moment is evaluated under the actual physical plus law. On disjoint prescribed supports, each good event has probability at least \(p_0>0\) conditional on every spin outside its support, by bounded physical interactions; the condition only requires a bounded compatible pattern. Revealing good events sequentially therefore bounds the moment by \([1-p_0(1-e^{-2c'a^2})]^N\). The retained-record affinity is at most \(\exp(-c''a^2N)\) in a fixed small-contrast range. Keeping the label record is part of this result; it does not assert the same bound after projecting to the two magnetic windows alone.

Thus local restoration of ferromagnetism and cancellation on a balanced terminal probe do not by themselves make the **retained exterior laws** close. The macroscopic route should aim for a signed estimate after projection to the buffered windows, rather than a small likelihood error on the entire exterior.
