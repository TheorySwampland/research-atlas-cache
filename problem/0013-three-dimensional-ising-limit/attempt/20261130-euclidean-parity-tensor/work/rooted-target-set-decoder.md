# Rooted target-set decoder and the source-component interface

**Status.** Exact finite partition-lattice theorem and a valid source-current lower certificate. The marked event that a root component meets a target bundle has a color-decoder condition number depending only on the number of nuisance terminals, not the size of the target bundle. When every non-root terminal is a target, two colors read the event with condition number one. In a finite free volume, the actual red source component enlarged by the independent full-current completion supplies a target bundle of mean width at least the red source separation. This gives a stable final readout after marginalizing the remaining graph; it does not construct an efficient compositional compression or lower-bound the connection coefficient. Non-Gaussianity remains open.

## 1. Rooted target-set functional

Let
\[
T=\{r\}\sqcup B\sqcup\mathcal N,\qquad B\ne\varnothing,
\]
where \(r\) is a distinguished root, \(B\) is a target set, and \(\mathcal N\) is a nuisance set of cardinality \(N\). All sets are finite, and \(q\ge1\) is an integer. Let \(\Pi(T)\) be the partition lattice ordered by refinement. Define
\[
J_B(\pi)=\mathbf1_{\{\text{the block of }r\text{ intersects }B\}}.
\]
For a coloring \(c:T\to[q]\), write
\[
P_\pi(q)(c)=\mathbf1_{\{c\text{ is constant on every block of }\pi\}}.
\]
For a probability law \(\mu\) on \(\Pi(T)\), its raw equality-color tensor is
\[
R_q(\mu)(c)=\sum_{\pi\in\Pi(T)}\mu(\pi)P_\pi(q)(c)
=g_\mu(\operatorname{Eq}(c)),
\qquad
g_\mu(\rho)=\sum_{\pi\preceq\rho}\mu(\pi).
\tag{1.1}
\]
The raw tensor is not a probability distribution on colorings; the partition law \(\mu\) is normalized. Its distinguished coordinates retain the marked connection event.

## 2. Exact Möbius coefficients

Let \(\mathfrak m(\rho,\pi)\) be the partition-lattice Möbius function,
\[
\mathfrak m(\rho,\pi)
=\prod_{D\in\pi}(-1)^{k_D-1}(k_D-1)!,
\]
where \(k_D\) is the number of \(\rho\)-blocks contained in \(D\). The unique expansion of the marked functional in zeta coordinates is
\[
\mathbb E_\mu J_B
=\sum_{\rho\in\Pi(T)}\widehat J_B(\rho)g_\mu(\rho),
\qquad
\widehat J_B(\rho)=
\sum_{\pi\succeq\rho}\mathfrak m(\rho,\pi)J_B(\pi).
\tag{2.1}
\]

**Theorem 1 (rooted target-set Möbius formula).** Let \(\hat1\) be the one-block partition.

1. \(\widehat J_B(\hat1)=1\).
2. If the root block of \(\rho\) already intersects \(B\), then \(\widehat J_B(\rho)=0\) unless \(\rho=\hat1\).
3. Otherwise, let \(b(\rho)\) be the number of non-root blocks intersecting \(B\), and \(j(\rho)\) the number of non-root blocks disjoint from \(B\). Then
   \[
   \boxed{
   \widehat J_B(\rho)=
   \begin{cases}
   (-1)^{j(\rho)+1}j(\rho)!,&b(\rho)=1,\\
   0,&b(\rho)\ge2.
   \end{cases}}
   \tag{2.2}
   \]

*Proof.* If the root block already meets \(B\), every coarsening has \(J_B=1\); the Möbius sum over the interval \([\rho,\hat1]\) vanishes unless \(\rho=\hat1\). Otherwise the sum of the Möbius function over all coarsenings is zero. Subtract the coarsenings in which the root block still avoids \(B\). Such a coarsening may merge the root block with any subset of the \(j(\rho)\) nuisance-only blocks, but not with a target block. The Möbius sum over partitions of \(s\) remaining atoms is zero for \(s\ge2\) and one for \(s=0,1\). Hence the only nonzero no-join term occurs when exactly one non-root block meets \(B\) and all nuisance-only blocks are absorbed into the root block. Its Möbius weight is \((-1)^{j(\rho)}j(\rho)!\). The desired join coefficient is its negative. \(\square\)

## 3. Sharp condition number

Let \(S(r,j)\) be a Stirling number of the second kind and let
\[
F_r=\sum_{j=0}^r S(r,j)j!
\]
be the ordered Bell number. Then
\[
\boxed{
L_N:=\sum_{\rho\ne\hat1}|\widehat J_B(\rho)|
=\sum_{r=0}^{N}\binom Nr2^{N-r}F_r.
}
\tag{3.1}
\]
To count the nonzero coefficients, every target belongs to one block, distinct from the root block. Choose the \(r\) nuisance terminals in neither of these two blocks, attach each of the other \(N-r\) nuisance terminals to either block, and partition the chosen \(r\) terminals into \(j\) nuisance-only blocks. Their coefficient has absolute value \(j!\), giving \(\binom Nr2^{N-r}S(r,j)j!\). Summing proves (3.1). Thus the constant depends only on \(N\), not on \(|B|\). Its exponential generating function and asymptotic are
\[
\sum_{N\ge0}L_N\frac{x^N}{N!}
=\frac{e^{2x}}{2-e^x},
\qquad
\boxed{L_N\sim\frac{2N!}{(\log2)^{N+1}}.}
\tag{3.2}
\]
The first values are \(1,3,11,51,299,2163,\ldots\).

**Theorem 2 (sharp color stability).**

- The functional \(J_B\) is determined by the raw \(q\)-color tensor for every partition law if and only if \(q\ge N+2\).
- For \(q\ge N+2\),
  \[
  \boxed{
  |\mathbb E_\mu J_B-\mathbb E_\nu J_B|
  \le L_N\|R_q(\mu)-R_q(\nu)\|_\infty.
  }
  \tag{3.3}
  \]
  The constant \(L_N\) is the sharp local Lipschitz constant on the probability simplex.

For necessity, let \(\rho_0\) have a root singleton, one block containing all of \(B\), and all \(N\) nuisance terminals singleton. It has \(N+2\) blocks and a nonzero coefficient \((-1)^{N+1}N!\). With fewer colors, its zeta coordinate is unobserved. Set a signed zeta perturbation to one at \(\rho_0\) and zero everywhere else, including the top coordinate. The invertible zeta transform gives a nonzero signed partition measure of total mass zero. Adding and subtracting a sufficiently small multiple of this measure around a strictly positive probability law produces two laws with identical observed color tensors and different marked probabilities. This proves necessity on probability laws, not just on the ambient vector space.

For sufficiency, every partition with nonzero coefficient in (2.2) has at most \(N+2\) blocks. The top coordinate is constant on probability laws and cancels in differences, so the remaining dual norm is (3.1). For sharpness, set every non-top zeta perturbation with nonzero coefficient to its coefficient's sign and set all other coordinates to zero. Möbius inversion again gives a zero-mass signed measure; sufficiently small perturbations of a strictly positive law attain the ratio \(L_N\) in (3.3). These necessity and sharpness claims concern arbitrary partition laws. A restricted family arising from a particular physical graph can have better identifiability or conditioning.

In particular \(N=0\) gives \(q=2,L_0=1\). If \(c^\star(r)=0\) and \(c^\star(b)=1\) for every \(b\in B\), then
\[
P_\pi(2)(c^\star)=1-J_B(\pi),
\]
so
\[
\boxed{
\mathbb P_\mu(r\leftrightarrow B)
=1-R_2(\mu)(c^\star).
}
\tag{3.4}
\]
This is one coefficient readout, with no amplification in \(|B|\). Its stability concerns an already-formed terminal marginal. Computing that coefficient, or obtaining it through local sewing while retaining the needed partition state, can still contain the full connection problem.

## 4. Application: the actual source-component bundle

Work first in a finite free nearest-neighbor volume \(\Gamma\), at zero field and \(\beta=\beta_c\), with the prescribed four endpoints \(a,b,c,d\). Use the exact coupling in [full-current activation](contact-activation.md), Sections 1--2: draw the independent native parities \(\eta_r,\eta_b\), with source pairs \(ac\mid bd\), and independently draw \(\zeta\sim\operatorname{Ber}(\tanh^2\beta_c)^{\otimes E(\Gamma)}\). Then
\[
\operatorname{supp}(n_r+n_b)
\stackrel{\rm law}{=}\eta_r\cup\eta_b\cup\zeta.
\]
Build the auxiliary blue FK graph \(\omega_b\) by supplementing the drawn \(\eta_b\) with independent Bernoulli-\(\tanh\beta_c\) edges outside \(\eta_b\). Its supplementary randomness is independent of \(\eta_r,\zeta\); \(\omega_b\) is **not** independent of \(\eta_b\). This is the native-parity auxiliary coupling, not the coupling that requires FK to contain the full positive current support.

Reveal \(\mathcal H=(a,b,c,d,\eta_r,\zeta,\omega_b)\), and let \(\mathcal B_{\Gamma,R}\) be the vertex set of the component of \(\eta_r\cup\zeta\) containing \(a,c\). It is a physically connected subset of the full union and contains both red sources. With the mean-width convention of the tensor paper,
\[
W(\mathcal B_{\Gamma,R})\ge |a-c|\ge c_0R
\tag{4.1}
\]
on the prescribed separated endpoint supports. No volume-independent upper bound on this random set's diameter or mean width is asserted.

Let \(K_b\) be the component of \(\omega_b\) containing \(b,d\). Conditional on \(\mathcal H\), the blue parity on \(K_b\) is uniform over edge sets with boundary \(\{b,d\}\). Every such edge set has a source component \(S_b\) containing both \(b,d\). Define the conditional certificate
\[
q_\Gamma(\mathcal H)
:=\mathbf P\bigl(S_b\cap\mathcal B_{\Gamma,R}\ne\varnothing
                    \mid\mathcal H\bigr).
\]
Every hit joins the two original source pairs in the full current union. Conversely, the full joining event can also use neutral blue components and other revealed background components; this direct-hit certificate need not be exhaustive.

If \(\mathcal B_{\Gamma,R}\cap\{b,d\}\ne\varnothing\), the hit is certain and \(q_\Gamma(\mathcal H)=1\). On the complementary records, form the blue-parity connectivity partition on
\[
\{r\}\sqcup\mathcal B_{\Gamma,R},
\]
where the label \(r\) identifies the always-connected pair \(b,d\). This identification is solely in the connectivity partition. It is not a zero-cost physical contraction of their separated spatial locations. Targets outside \(K_b\) are isolated in this partition. All nonterminal vertices are marginalized, and the induced conditional partition law is denoted by \(\mu_{\Gamma,\mathcal H}\).

The binary coloring \(c^\star(r)=0\) and \(c^\star=1\) on \(\mathcal B_{\Gamma,R}\) is well defined on these disjoint records, and (3.4) gives the exact readout
\[
\boxed{
q_\Gamma(\mathcal H)
=1-R_2(\mu_{\Gamma,\mathcal H})(c^\star).
}
\tag{4.2}
\]
Thus zero nuisance terminals give absolute error constant one. The entire blue graph has already been marginalized into this coefficient; this readout alone supplies no efficient way of computing or bounding it.

For completeness, let \(p_\Gamma(a,b,c,d)\) be the full joining probability under the original independent sourced integer currents. Let \(w_R(a,b,c,d)\ge0\) be the prescribed endpoint coefficients and set
\[
\mathcal N_{\Gamma,R}
=\sum_{a,b,c,d} w_R(a,b,c,d)
       G_\Gamma(a,c)G_\Gamma(b,d),\qquad
\pi_{\Gamma,R}(a,b,c,d)
=\frac{w_R(a,b,c,d)G_\Gamma(a,c)G_\Gamma(b,d)}
       {\mathcal N_{\Gamma,R}}.
\]
The sums are over the retained endpoints in \(\Gamma\). Sample this unchanged endpoint prior, followed by every native and auxiliary record above, and denote expectation by \(\widetilde{\mathbf E}_{\Gamma,R}\). The pointwise sufficient event gives
\[
\boxed{
\overline p_{\Gamma,R}
:=\mathbf E_{\pi_{\Gamma,R}}p_\Gamma(a,b,c,d)
\ge\widetilde{\mathbf E}_{\Gamma,R}q_\Gamma(\mathcal H).
}
\tag{4.3}
\]
In the convention \(U_{4,\Gamma}=\langle\sigma_a\sigma_b\sigma_c\sigma_d\rangle-\text{the three Wick products}\), the switching identity consequently yields
\[
-\frac12\sum_{a,b,c,d}w_R(a,b,c,d)U_{4,\Gamma}(a,b,c,d)
=\mathcal N_{\Gamma,R}\overline p_{\Gamma,R}
\ge\mathcal N_{\Gamma,R}
   \widetilde{\mathbf E}_{\Gamma,R}q_\Gamma(\mathcal H).
\tag{4.4}
\]
All original source normalizers, failed records, and exterior connections are retained.

Take the prescribed free-volume exhaustion at each fixed \(R\) before sending \(R\) to infinity. On the inherited SQ scales where the source-profile and Wick comparison has been established, its normalization gives, with the Binder deficit denoted by \(\mathfrak B_R(\varphi)\),
\[
\overline p_R\ge
\limsup_{\Gamma\uparrow\mathbb Z^3}
  \widetilde{\mathbf E}_{\Gamma,R}q_\Gamma,\qquad
\mathfrak B_R(\varphi)\ge
w_*\,\limsup_{\Gamma\uparrow\mathbb Z^3}
  \widetilde{\mathbf E}_{\Gamma,R}q_\Gamma.
\tag{4.5}
\]
This formulation needs no unproved convergence or finite mean width of an infinite-volume target bundle. The fixed \(w_*>0\) is the previously paid fraction for the same separated profiles, not a new normalization assumption. No scale-uniform positive lower bound on the right side has been obtained.

## 5. What this does not prove

The geometric lower bound \(W(\mathcal B_{\Gamma,R})\ge c_0R\) does not force the blue source component to hit the target. Nor does the logical identification of \(b,d\) remove their physical separation. For a fixed pair of sites, the two-terminal probability tensor
\[
P_p=(1-p)\frac{J_2}{4}+p\frac{I_2}{2}
=
\frac14\begin{pmatrix}1+p&1-p\\1-p&1+p\end{pmatrix}
\]
has rank two for every \(p>0\), and all such \(P_p\) are locally \(\mathrm{GL}_2\times\mathrm{GL}_2\)-equivalent. Its ordinary Euclidean spectral price is therefore the full wire price \(d\), independent of how small \(p\) is. The marked coefficient in (3.4) retains \(p\), but the unmarked algebraic price does not.

This is the amplitude obstruction for the source-component interface. A useful continuation must control a probability-sensitive invariant or a marked crossing functional under the original source law. The mean-width theorem identifies a geometric scale, while the single coefficient identifies the desired direct-hit probability after marginalization. Neither statement supplies a positive lower bound for that probability, an efficient local representation of it, or a probability-preserving crossing theorem.

## Verification

[verify_rooted_target_decoder.py](../script/verify_rooted_target_decoder.py) checks the Möbius coefficients for every nonempty target set through seven terminals and verifies the exact \(L_N\) values. The recorded exact-integer output is [rooted-target-decoder-verification.json](../output/rooted-target-decoder-verification.json).
