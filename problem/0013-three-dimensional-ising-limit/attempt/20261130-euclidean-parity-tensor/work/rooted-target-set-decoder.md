# Rooted target-set decoder and the source-component interface

**Status.** Exact finite partition-lattice theorem and an exact source-current application. The marked event that a root component meets a target bundle has a color-decoder condition number depending only on the number of nuisance terminals, not the size of the target bundle. In particular, when every non-root terminal is a target, two colors read the event with condition number one. The actual red source component, enlarged by the independent full-current completion, supplies such a target bundle on every source record and has deterministic mean width at least the red source separation. This removes the fixed-four-port rarity from the *interface representation*. It does not lower-bound the conditional connection coefficient, so it does not prove non-Gaussianity.

## 1. Rooted target-set functional

Let
\[
T=\{r\}\sqcup B\sqcup N,\qquad B\ne\varnothing,
\]
where \(r\) is a distinguished root, \(B\) is a target set, and \(N\) is a nuisance set. Let \(\Pi(T)\) be the partition lattice ordered by refinement. Define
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
be the ordered Bell number. If \(N=|N|\), then
\[
\boxed{
L_N:=\sum_{\rho\ne\hat1}|\widehat J_B(\rho)|
=\sum_{r=0}^{N}\binom Nr2^{N-r}F_r.
}
\tag{3.1}
\]
This depends only on the nuisance count \(N\), not on the target-set size \(|B|\). Its exponential generating function and asymptotic are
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

For necessity, the partition with root singleton, one block containing all of \(B\), and all \(N\) nuisance terminals singleton has \(N+2\) blocks and a nonzero Möbius coefficient \((-1)^{N+1}N!\). It is invisible with fewer than \(N+2\) colors. For sufficiency, every partition with nonzero coefficient in (2.2) has at most \(N+2\) blocks. The top zeta coordinate is constant on probability laws and cancels in differences; the remaining dual norm is (3.1). Sharpness follows by choosing the signs of the non-top zeta-coordinate perturbations to match \(\widehat J_B\), applying Möbius inversion, and scaling the resulting zero-mass signed perturbation around a strictly positive law.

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
This is one coefficient readout, with no amplification in \(|B|\).

## 4. Application: the actual source-component bundle

Use the exact current coupling from [full-current activation](contact-activation.md). For each source record, let \(\eta_r,\eta_b\) be the two native parity currents and let \(\zeta\) be the independent Bernoulli-\(\tanh^2\beta_c\) completion satisfying
\[
\operatorname{supp}(n_r+n_b)
\stackrel{\rm law}{=}\eta_r\cup\eta_b\cup\zeta.
\]
Reveal \(\eta_r\) and \(\zeta\), and let \(B_R\) be the vertex set of the component of \(\eta_r\cup\zeta\) containing the red source pair \(a,c\). This set is physically connected to both red sources in the full current union. It contains \(a,c\), so its Euclidean mean width obeys
\[
W(B_R)\ge |a-c|\ge c_0R
\tag{4.1}
\]
for the prescribed separated source profiles. This is true on every source record; it is not a fixed-four-port event.

Independently sample the auxiliary blue FK graph used to expose the conditional uniform parity law. Let \(K_b\) be its source component containing \(b,d\). Conditional on this FK graph, the blue parity on \(K_b\) is uniform over edge sets with boundary \(\{b,d\}\). Every such parity has \(b,d\) in the same connected component. Ignore all other blue FK components; this only discards possible joining paths.

For each remaining blue parity, take its induced connectivity partition on the terminal set
\[
\{r\}\sqcup B_R,
\]
where \(r\) is the logical root obtained by contracting the always-connected pair \(b,d\). Vertices of \(B_R\) outside \(K_b\) are simply isolated target terminals. Let \(\mu_R\) be this conditional partition law. Then
\[
p_R(\mathcal H):=\mathbb E_{\mu_R}J_{B_R}
\]
is the conditional probability that the blue source component in the retained FK source component hits \(B_R\). Such a hit joins the two original current source components, hence is a sufficient event for the four-source switching connection.

The binary color assignment \(r=0\), \(B_R=1\) reads this conditional probability exactly:
\[
\boxed{
p_R(\mathcal H)=1-R_2(\mu_R)(c^\star).
}
\tag{4.2}
\]
There are **zero nuisance terminals**, regardless of how many vertices \(B_R\) contains. The conditional readout is stable in absolute coefficient error one-for-one. Averaging (4.2) over every original endpoint and current record, with the original two-point normalizers unchanged, gives a valid lower bound on the original four-source joining probability and hence on the already-normalized Binder deficit.

The two source bundles are both macroscopic: \(B_R\) has width at least \(c_0R\), and the blue root pair has wire price \(|b-d|\log_2 2\asymp R\). Thus the old fixed four-port rarity is not an obstruction to representing this random interface. The remaining issue is the value of the coefficient \(p_R(\mathcal H)\), not its color-decoding condition number or the occurrence of a prescribed four-port row.

## 5. What this does not prove

The fact that \(B_R\) is large and has Euclidean price \(\Theta(R)\) does not force the blue source component to hit it. For a fixed pair of sites, the two-terminal probability tensor
\[
P_p=(1-p)\frac{J_2}{4}+p\frac{I_2}{2}
=
\frac14\begin{pmatrix}1+p&1-p\\1-p&1+p\end{pmatrix}
\]
has rank two for every \(p>0\), and all such \(P_p\) are locally \(\mathrm{GL}_2\times\mathrm{GL}_2\)-equivalent. Its ordinary Euclidean spectral price is therefore the full wire price \(d\), independent of how small \(p\) is. The marked coefficient in (3.4) retains \(p\), but the unmarked algebraic price does not.

This is the exact amplitude obstruction for the source-component interface. A useful continuation must control a probability-sensitive invariant or a marked crossing functional of the rooted kernel. The mean-width theorem supplies the geometric scale; it does not supply the missing source-weighted lower bound.

## Verification

[verify_rooted_target_decoder.py](../script/verify_rooted_target_decoder.py) checks the Möbius coefficients for every nonempty target set through seven terminals and verifies the exact \(L_N\) values. The recorded exact-integer output is [rooted-target-decoder-verification.json](../output/rooted-target-decoder-verification.json).
