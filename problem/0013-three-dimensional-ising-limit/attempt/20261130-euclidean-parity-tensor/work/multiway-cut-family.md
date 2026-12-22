# Multiway cut family after affine core subtraction

**Status.** The raw-price target has been replaced by normalized affine witnesses. The latest continuation gives automatic compatibility for connected-shore cuts and a product bound over actual source blocks, including full-current activation; see Section 7. The critical source-weighted estimate remains open.

## 1. What the two-cut price establishes

For a compatible physical cut family, the exact equilateral identity remains
\[
 H_{\alpha\gamma}
 =\ell\left(r_\alpha+r_\gamma-\tfrac12c_{\alpha\gamma}\right),
 \qquad
 D=\sum_{\alpha,\gamma}\nu_\alpha\nu_\gamma I_{\alpha\gamma}
       2^{\,2(r_\alpha+r_\gamma)-2H_{\alpha\gamma}/\ell}.
 \tag{1}
\]
It identifies the old overlap rank with a spectral-price deficit. It does not bound that deficit.

The original three-map example needed a factor-of-two and coefficient-field correction, now made in [parity-relation-tensor.md](parity-relation-tensor.md). Pairwise-independent outputs can have a triple relation, but that fact alone does not improve a second moment.

Two stronger obstructions now delimit the price-only route:

* [Signed affine geometry](signed-affine-geometry.md) gives event families with identical full multiway tensor prices at every placement and \(D=1\) versus \(D=2^r\).
* [The ladder](ladder-obstruction.md) has actual source-compatible critical FK records, raw price \(O(R)\), and conditional connection probability exponentially small in \(R\).

The four-region packing estimate also does not identify the number of disjoint cycles with the matching rank. Thus no inference from a small total price to a constant matching probability is retained.

## 2. A sound source quotient

There is already one exact preliminary reduction: [source block reduction](source-block-reduction.md) marginalizes all cycle factors in blocks outside the two-terminal block-cut corridor. The retained two-source odd graph has exactly its uniform affine cycle law. Its connection is a subevent of original connection, and no outer FK/source weight is changed. This removes independent tensor factors without conditioning them to be zero. It can discard helpful neutral relays, so it is an optional lower-certificate construction, not an equality for the original connection probability.

Begin with the actual physical marked cuts. A linear quotient preserving the exact equality event leaves its rank and all joint ranks unchanged. To lower the rank, enlarge the event using a valid physical implication.

A quotient is sound when every one of its vertex classes is guaranteed connected in every allowed odd-union realization. The source-mandatory vertices
\[
 D(K;s,t)=\bigcap_{\gamma:s\leadsto t}V(\gamma)
\]
give such a class: every two-source odd graph contains an \(s\)-to-\(t\) path.
After grouping only such classes, equality of aggregate traces still forces four-source connection. If the marks occupy at most \(k\) classes, the compatible event has probability at least \(2^{1-k}\).

The full proof and a strict rank reduction are in [source-quotient.md](source-quotient.md). This step is an available physical certificate, not a theorem that typical critical source records have few classes. It does not identify distant sites at zero Euclidean spectral price.

There is a stronger adaptive form. First reveal the entire red odd graph under its original uniform cycle law and aggregate its actual connected components by \(Q_{\eta_r}\). Handshaking makes every red source-cut trace equal to \(e_o\), the unit vector of its source component. A blue cut selected after this reveal supplies the event
\[
 Q_{\eta_r}T_b(\gamma_b+\xi_b)=e_o,
 \qquad \xi_b\sim\operatorname{Unif}Z(K_b).
\]
Its probability is zero or \(2^{-\operatorname{rank}(Q_{\eta_r}T_b|_{Z(K_b)})}\). The blue family and its common events may depend on the revealed red graph. All red samples are subsequently averaged with their original weights. This is a legitimate extension of the original choice rule, which fixed both cuts before either color was revealed.

## 3. Remove a common affine event before taking the second moment

Fix a source FK record, including a red reveal if the adaptive construction is used, and any finite family of valid events \(E_\alpha\). Each event has the form
\[
 E_\alpha=\{L_\alpha z=d_\alpha\},\qquad
 z\sim\operatorname{Unif}V.
\]
Let
\[
 p_\alpha=P(E_\alpha),\quad
 p_{\alpha\gamma}=P(E_\alpha\cap E_\gamma).
\]
These are exactly zero or the inverse power of two supplied by the corresponding compatible binary rank. The uniform space \(V\) is the joint cycle space for a family fixed before either color, or \(Z(K_b)\) for a family selected after the red reveal.

Let \(C\) be an affine event contained in every \(E_\alpha\), with probability \(q\). One may take the full common intersection; if it is incompatible, set \(C=\varnothing\) and \(q=0\). Put
\[
 t=\sum_\alpha(p_\alpha-q),\qquad
 O=\sum_{\alpha\ne\gamma}(p_{\alpha\gamma}-q).
 \tag{2}
\]
Here \(O\ge0\) counts only overlap outside the common event. The variable
\[
 Y=\sum_\alpha\bigl(\mathbf1_{E_\alpha}-\mathbf1_C\bigr)
\]
vanishes on \(C\), has \(\mathbb EY=t\), and has \(\mathbb EY^2=t+O\).
Its nonzero set is contained in the physical connection event outside \(C\).
Therefore
\[
 \boxed{p_{\mathrm{conn}}(K_r,K_b)
       \ge q+\frac{t^2}{t+O}.}
 \tag{3}
\]
If \(t+O=0\), the fraction is defined as zero. All probabilities in (2)--(3) are taken in the original conditional cycle-space law, not in a law conditioned to avoid the core.

If every distinct pair of witnesses meets exactly in \(C\), then \(O=0\) and (3) is the exact union probability
\[
 P\Bigl(\bigcup_\alpha E_\alpha\Bigr)
 =q+t=\sum_\alpha p_\alpha-(N-1)q.
\]
Large individual ranks are compatible with a constant union probability.

This is strictly stronger than merely choosing a better old prior. For \(V=\mathbb F_2^m\), \(M=2^m\), and \(N\) distinct nonzero vectors, take \(E_v=\{0,v\}\). Every old nonnegative prior has
\[
 D\ge \frac M4\left(1+\frac1N\right),
\]
whereas core subtraction gives the exact probability \((N+1)/M\).
Taking \(N\) proportional to \(M\) separates an exponentially small old certificate from a constant new one. This is an abstract affine example, not a critical FK occurrence estimate.

[Affine core subtraction](affine-core-subtraction.md) also supplies an actual marked-cut realization for three binary lines and its tensor-product extension. Repeated neutral factors can make the best old family denominator grow exponentially; a blockwise affine identity removes them exactly. On that validation graph physical connection is already certain. The example validates the stronger certificate and does not prove favorable critical mass.

## 4. The quantitative estimate now required

Let \(\mathbb P_R^{\mathrm{src}}\) be the original four-source FK law: endpoints carry their prescribed nonnegative profile weights times \(G_{ab}G_{cd}\), with the original normalizer, and the two FK graphs are conditioned on their respective source connections.

For the adaptive version, extend this record law by the full original red uniform cycle sample. In the following expectation notation this red sample is included when used; the outer FK source bias and its normalizer remain unchanged.

Choose a measurable set \(F_R\) of records on which the family is defined, before sampling its remaining uniform variables. On all other records use the zero lower bound. Then
\[
 \begin{aligned}
 p_R
 &\ge \mathbb E_{\mathrm{src}}\!\left[
       \mathbf1_{F_R}\left(q+\frac{t^2}{t+O}\right)\right]\\
 &\ge \mathbb E_{\mathrm{src}}[\mathbf1_{F_R}q]
   +\frac{
       \bigl(\mathbb E_{\mathrm{src}}[\mathbf1_{F_R}t]\bigr)^2
      }{\mathbb E_{\mathrm{src}}[\mathbf1_{F_R}(t+O)]}.
 \end{aligned}
 \tag{4}
\]
The second inequality is Cauchy--Schwarz and retains the mass of \(F_R\).
It does not renormalize onto the favorable set.

For example, the following genuinely new sufficient target would close the connection part along an unbounded exact-critical scale sequence:
\[
 \mathbb E_{\mathrm{src}}[\mathbf1_{F_R}t]\ge c_0>0,
 \qquad
 \mathbb E_{\mathrm{src}}[\mathbf1_{F_R}(t+O)]\le C<\infty.
 \tag{5}
\]
An alternative is
\[
 \mathbb P_{\mathrm{src}}(F_R)\ge\varepsilon,\qquad
 t\ge t_0>0,\quad O\le C_0t^2\quad\text{on }F_R,
 \tag{6}
\]
which gives \(p_R\ge\varepsilon/(t_0^{-1}+C_0)\).

Unlike the old uniform bound on \(D\), these conditions allow the common affine event to contribute a divergent amount to the old second moment. The finite examples prove that this is a genuine relaxation of that obstruction. Neither (5) nor (6) has yet been proved for the critical cubic-lattice source law.

For separated profiles \(w_{abcd}\), the exact transfer is
\[
 -\frac{\sum w_{abcd}U_4(a,b,c,d)}
        {2\sum w_{abcd}G_{ab}G_{cd}}=p_R.
\]
To obtain a Binder floor for a chosen field probe, the ratio of this source normalizer to its variance squared must retain its already required positive lower bound. That normalization is not replaced by an unweighted geometric probability.

## 5. Why microscopic price is not the target

[Microscopic price](microscopic-price.md) proves, with uniform conditional lower-tail control, that the raw source cycle tensor pays for a positive density of local cycles attached to the source component. Its price is comparable to the component's actual vertex mass, not automatically the ambient volume.

This confirms that the relevant compression must act on a justified observable or witness family. The source quotient and affine core removal both specify exactly what is removed and why the resulting connection implication remains true. A generic macroscopic aggregation or an upper bound on raw total price does not do so.

## 6. Next research question

The next Ising input must construct actual physical cuts for which enough witness mass remains after the common-event subtraction and the residual overlap in (4) is controlled under the original source law. A useful first structure would be a family whose distinct intersections equal one affine core, or factor into a bounded number of cores with a controlled remainder.

The finite algebra is now available, including compatibility, source-dependent offsets, and exact counting. The unsolved part is the probability and geometry of that family at criticality. No exponent, macroscopic cluster-volume law, or genericity of the affine kernels is assumed.

## 7. Continuation: an explicit normalized block estimate

Three new finite results make the construction more concrete.

First, [full-current activation](contact-activation.md) realizes the positive support union as
\[
 \eta_r\cup\eta_b\cup\zeta,
 \qquad \zeta\sim\operatorname{Ber}(\tanh^2\beta_c)
\]
independently of the native parities. The auxiliary FK supplements are generated independently of \(\zeta\). They retain the usual source-conditioned FK marginal and uniform affine parity law, but are not required to contain the full current. Reveal \(\eta_r,\zeta\), and use the actual components of their union as the quotient classes.

Second, [the connected-shore theorem](quotient-rank.md) replaces the unspecified compatibility test by a checkable sufficient geometry. In a blue source block, take a source-separating cut whose two shores are connected. If endpoint marks use \(k_B\) known connected classes, including the red source class, the cycle trace image is the entire even code on those classes. The affine source image is the entire odd coset. The root-unit event therefore has exact probability \(q_B=2^{1-k_B}\), with no extra affine hypothesis.

Third, [normalized gluing](normalized-gluing.md) composes the independent cycle variables of distinct source-corridor blocks. With each bond chosen before the blue draw,
\[
 \boxed{
 p_R\ge E_{\rm src}\left[1-\prod_B(1-q_B)\right]
 \ge(1-e^{-1})E_{\rm src}
        \min\left\{\sum_Bq_B,1\right\}.
 }
 \tag{7}
\]
The original source weight, red reveal, and completion probability are all inside this expectation. A stronger local affine-core certificate may replace \(q_B\); its equal-first-and-second-moment normalization is given in the gluing note. The earlier residual-overlap target remains useful inside a large block whose simple bond certificate is too small.

The real quantitative trial was to activate all nearest-neighbor native contacts and substitute the inherited thick-window estimates. Using TH's proved containment for a Gaussian source profile, together with its source-comparison and SQ inputs, the result is still only
\[
 p_R\ge c/(R^2A_R^4\mathcal L_R),
\]
and at bounded SQ height \(c/(R^2\log R)\). This does not improve the older \(cR^{-2}\) bound on the same SQ sequence. The full-current coupling is an unconditional finite-volume identity. The first-moment estimate uses the proved containment and the selected-scale source comparisons; no Gaussian scaling-limit assumption occurs. The earlier wording treating “Gaussian containment” as an additional hypothesis is corrected.

Thus the remaining issue is the actual source-law distribution of root-touched bonds and their background-class cover sizes. On a branch with \(p_R\to0\), every fixed-cost such bond must disappear in probability, as quantified in the gluing note. Excluding that source geometry, or obtaining a stronger local certificate within its large blocks, is the next physical step. No critical occurrence bound is inferred from the finite encounter examples.

## Read-only input

* [Original affine cut-routing certificate](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/shared-parity-routing.md).
* [Original native thick-overlap limitation](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-non-gaussian-tangent/work/native-thick-overlap.md).
* [Full-response cancellation warning](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-ope-scale/work/shared-mass-cancellation.md).

The subtractions here are exact event decompositions inside a valid switching-connection certificate. They do not substitute a conditional discrepancy for the marginal Binder deficit.



## 8. Multi-terminal extension: retain the full partition output

The two-terminal decomposition is a special case of the exact multi-terminal boundary-syndrome factorization. For connected pieces \(H_i\) whose sources and shared vertices lie in their boundaries, the uniform global affine cycle law factors into a uniform affine code of compatible boundary syndromes and independent local cycle spaces. This remains true inside one two-connected block; articulation structure is not required.

For each revealed background, a local cycle configuration induces a partition of the background-component classes meeting that piece. The global physical connection event is exactly the statement that the join of these local partitions identifies the red-root class with the blue-source class. The resulting partition-kernel contraction is recorded in [multi-terminal-partition-tensor.md](multi-terminal-partition-tensor.md).

The corrected three-port triangle shows information beyond boundary syndrome: its two allowed parities have different connections to the root. It does not improve on the admissible root-unit bond family. The source-separating bond \(\delta(\{a\})\), with one endpoint marked per crossing edge, gives the same exact probability \(1/2\). The earlier comparison used a non-source-separating cut and a two-endpoint trace and is withdrawn.

A stochastic approximation can be controlled by uniform row-wise total variation: errors \(\varepsilon_i\) change the global connection probability by at most \(\sum_i\varepsilon_i\). This is sufficient, not necessary. Section 10 below gives an original-law marked error bound for monotone refinement even when the worst-row total variation is one. A Euclidean price bound alone provides neither error estimate.

The critical target is now the original-source-weighted expectation of the partition-tensor contraction, or a probability-safe compressed approximation to it. No positive critical lower bound has been obtained.


## 9. Four-port crossing seed

For a four-cycle with all four boundary ports odd, the two uniform parity configurations are the two alternating matchings. Their partition kernel is a positive equal mixture of the pairings \(\{12\}|\{34\}\) and \(\{23\}|\{41\}\). Its raw auxiliary color tensor has the verified square-placement bound
\[
H\le\min\{2\ell\log_2q+2\ell,\;2\sqrt2\,\ell\log_2q\}.
\]
The center-star bound is stronger for binary colors. The formula remains an algebraic embedding of one partition row, not a probability-preserving crossing operation.

Two new obstructions make this distinction precise. [Stochastic partition sewing](stochastic-partition-sewing.md) proves that ordinary color contraction weights closed components by \(q\), and that distinct realizable parity kernels can have identical binary color tensors but different marked connection probabilities. This remains a compositional problem after component-color normalization.

[The price audit](euclidean-price-audit.md) proves that any positive approximation to the normalized opposite-wire tensor of label sizes \(m,n\), with error \(\varepsilon\) and ranks \(r_k\) across the two alternate cuts, obeys
\[
\sum_k r_k\ge(1-2\varepsilon)_+mn.
\]
The tensor paper's generic crossing rank saving therefore cannot be retained by a nonnegative implementation with small stochastic error. This does not rule out a restricted physical partition family, or a signed method with an independently controlled marked contraction.

## 10. A paid physical interface and marked compression error

The [marked-interface estimate](marked-partition-estimate.md) applies the inherited full-current envelope under the unchanged original source law. A finite parity piece with exactly four fixed mutually \(R\)-separated odd ports has original probability
\[
\alpha_R\le CA_R^2/R^3\le C/R^2.
\]
The coarse row probability is included. Thus the fixed \(C_4\) row does not provide constant mass at four prescribed macroscopic sites. Constant contribution through comparable fixed separated port bundles requires at least order \(R^{3/2}/A_R\gtrsim R\) physical candidates per bundle. Adaptive choice among \(M_R\) prescribed four-port sets retains the bound \(CM_RA_R^2/R^3\), and hence needs \(M_R\gtrsim R^3/A_R^2\gtrsim R^2\) for such a contribution. These are physical interface budgets, not universal rank lower bounds.

There is also a useful sufficient compression theorem. Couple each changed partition to a refinement \(\rho\preceq\pi\), keeping the original source syndrome and a pointwise valid connection certificate. If all changes have physical support in a fixed source-free box \(Q_\ell\), then
\[
0\le E_{\rm src}J-E_{\rm src}\widetilde J
\le \min\{1,C\ell^2A_R^2\mathcal L_R/R\}.
\]
The proof does not sum errors over the local factors: any lost source-joining path produces a macroscopic arm from that same box. A deterministic collection of boxes gives the sum of its arm bounds. Adaptive selection must instead retain its label budget or information; if the selected-arm probability is \(\delta\) and the fixed-box bound is \(p\), then \(I(\mathcal H;X)\ge\delta\log(1/p)-h_2(\delta)\).

This supplies an event-sensitive alternative to worst-row total variation. It has not constructed a compressed kernel with a positive original source-joining average. That estimate, with the marked error paid and the source-to-Wick comparison fraction retained, remains the next physical target.
