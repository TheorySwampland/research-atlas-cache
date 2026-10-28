# Casimir spectral counting at all integer ranks

## Result

The [min-entropy screening theorem](min-entropy-screening.md) supplies a new microcanonical comparison for the explicit family
\[
\widehat H_{N,m}^{a,c}=H_{N,m}^{\mathrm{amb}}
 +cN^{-a}\mathcal C_N,\qquad 0\le a<1/5,\quad c>0.
\tag{1}
\]
Its conclusion is stronger than equality of canonical pressure envelopes: actual cumulative counts are compared before taking a Laplace transform. No concavity of a limiting entropy, positivity of a path-integral integrand, or equivalence of ensembles is assumed.

At each fixed strictly positive mass, the physical and penalized models have identical right-regularized upper and lower spectral-entropy envelopes along **all integer ranks**. Away from at most countably many energies, the unregularized envelopes agree as well. A continuous fixed-energy entropy limit for either model transfers to the other. Independently, their normalized ground-energy upper and lower rank limits agree without any energy regularization. These statements still do not prove that an upper envelope equals its lower envelope.

After taking rank first and regulator second, a common leading low-energy counting power and coefficient exist for one model if and only if they exist for the other. This directly connects the original coefficient problem to the explicit ambient polynomial Hamiltonian (1), including its actual self-interaction and total Casimir, rather than to a formal moment budget.

## Finite-rank entropy inequality

Retain the notation and constants of the companion. Let
\[
s_N(x)=N^{-2}\log(1+\mathcal N_N^s(x)),\qquad
\widehat s_N(x)=N^{-2}\log(1+\widehat{\mathcal N}_N(x)).
\tag{2}
\]
The padding handles a zero count and does not insert a physical state. The count inequality in the companion gives, uniformly for 0<=x<=E_* and large N,
\[
\boxed{
s_N(x)\le\widehat s_N(x)
\le\left(\frac{M_N}{N}\right)^2
 s_{M_N}(x+2\Delta_N)+b_N,
}
\tag{3}
\]
where
\[
M_N=N+\left\lceil\sqrt{R+1}\,N^{(1+a)/2}\right\rceil,
\quad \Delta_N=CN^{-\gamma},\quad\gamma=(1-5a)/14,
\]
\[
b_N=N^{-2}\log\left[
\frac{\mathcal A_N(E_*+2\Delta_N)}
 {(1-\epsilon_N)\Delta_N}\right]
=O(N^{a-1}\log N)\longrightarrow0.
\tag{4}
\]
For (3), enlarge the smaller target threshold in the companion by monotonicity. Its multiplicative count factor is at least one, so the same estimate holds after adding one to each count.

On every bounded energy interval the two sequences in (2) are bounded uniformly in rank at fixed m. Indeed, at any fixed positive beta_0,
\[
\widehat{\mathcal N}_N(x)
\le e^{\beta_0xN^2}\operatorname{Tr}_{\mathrm{amb}}
 e^{-\beta_0\widehat H_N}
\le e^{\beta_0xN^2}Z_{N,m}^{\mathrm{amb}}(\beta_0),
\]
and the elementary oscillator bound in [vanishing-Casimir screening](vanishing-casimir-screening.md) bounds its normalized logarithm. Thus the rank-normalization factor in (3) contributes o(1), uniformly on such intervals. This step uses no mass-uniform physical heat-covering estimate.

## Bounded additive rank recovery for actual counts

A small supplementary consequence of the same screening construction is needed because M_N does not visit every integer. This is proved here at the counting level, rather than inferred from a pressure continuity theorem.

Fix an integer r_0>=1 and an upper density E_*. For all integers 1<=r<=r_0, set M=N+r and start with the uniform **physical** source spectral density below xN^2. Repeat the companion's radial localization. The only charge is the trivial representation, so its representation factor equals one and its clipped moments vanish. The source moment-screen theorem has
\[
\mathfrak B=1,\qquad z=r/N,
\qquad J\le256N/r.
\]
Consequently the mean-energy allowance is at most
\(C N^2(r/N)^{1/7}\), while the output operator-norm gain is at most J, by the same isometric-branch argument. All constants can be chosen uniformly over the finite set 1<=r<=r_0.

Let d_N=C_{m,E_*,r_0}N^{-1/7}. The Markov/projection trace step of the companion proves
\[
\mathcal N_{N+r}^s\!\left[
\left(\frac N{N+r}\right)^2(x+2d_N)\right]
\ge\frac{(1-\epsilon_N)d_N}
 {\lceil256N/r\rceil(x+2d_N)}\mathcal N_N^s(x).
\tag{5}
\]
Thus, after padding,
\[
\boxed{
s_N(x)\le\left(\frac{N+r}{N}\right)^2
 s_{N+r}(x+2d_N)+O(\log N/N^2),
\qquad 1\le r\le r_0.
}
\tag{6}
\]
For r=0 use the identity. No individual eigenvector is assumed to survive a restriction map. The estimate compares counts of the full original operators and allows their eigenvalues to have arbitrary multiplicity and clustering.

Equation (6) inherits the source recovery geometry and the ambient positivity/radial estimate. It does not require the old all-temperature physical pressure continuity result or the long extensive heat theorem.

## The sparse image has bounded gaps

Let \(\nu=(1+a)/2<1\). Since
\(\sqrt{R+1}[(N+1)^\nu-N^\nu]<1\) eventually, the sequence M_N in (4) is strictly increasing and has successive gaps at most two. Its relative deviation M_N/N-1 tends to zero.

For fixed m, write
\[
S_-(x)=\liminf_{N\to\infty}s_N(x),\qquad
S_+(x)=\limsup_{N\to\infty}s_N(x),
\]
\[
S_{{\rm im},-}(x)=\liminf_{N\to\infty}s_{M_N}(x),\qquad
S_{{\rm im},+}(x)=\limsup_{N\to\infty}s_{M_N}(x).
\tag{7}
\]
For every fixed h>0, with thresholds inside an enlarged bounded interval, (6) applied to preceding and following image points gives
\[
\boxed{
S_{{\rm im},+}(x)\le S_+(x)\le S_{{\rm im},+}(x+h),
\qquad
S_-(x)\le S_{{\rm im},-}(x)\le S_-(x+h).
}
\tag{8}
\]
Here is the direction-sensitive argument. The upper sampled envelope is at most the all-rank upper envelope by inclusion. Recover an arbitrary rank to its next image point, at distance at most one; (6) gives the other upper inequality. The all-rank lower envelope is at most the sampled lower one by inclusion. Recover the preceding image point to each arbitrary rank to obtain the other lower inequality. Repeating each image point at most twice does not change a liminf or limsup. Only a one-sided energy-buffered recovery was used.

This is not a claim of pointwise continuity of spectral counts in rank or energy. The fixed h must be retained until after the rank envelopes are taken.

## Equality at continuity points and with right regularization

Define \(\widehat S_\pm(x)\) by replacing s with widehat s in (7). Combining (3) and (8), using h/2 for each necessary threshold buffer, proves
\[
\boxed{
S_\pm(x)\le\widehat S_\pm(x)\le S_\pm(x+h)
\quad\hbox{for every fixed }h>0.
}
\tag{9}
\]
For the upper sign, the upper sampled envelope in (3) is already bounded by the all-rank upper envelope. For the lower sign, its sampled liminf is moved back to the all-rank liminf by the second part of (8). This distinction prevents an unjustified replacement of a sampled liminf by the full one.

All four functions are nondecreasing and finite at fixed m. Therefore
\[
\boxed{
\widehat S_\pm^{\,r}(x)=S_\pm^{\,r}(x),
\qquad F^{\,r}(x):=\lim_{h\downarrow0}F(x+h).
}
\tag{10}
\]
At every point where both physical envelopes are right continuous,
\(\widehat S_\pm(x)=S_\pm(x)\). Monotone finite functions have at most countably many discontinuities on a bounded interval, giving the stated countable exceptional set. The set can depend on the fixed mass and other parameters. No uniform exceptional set after mass removal is asserted.

There is also a useful fixed-parameter existence implication. Suppose either model has a common rank entropy limit on a neighborhood of x, and this limiting function is continuous at x. Then the other model has the same full-sequence limit at x. To see the direction from ambient to physical, use (9) at x-h to obtain
\[
\widehat S_-(x-h)\le S_-(x)
\le S_+(x)\le\widehat S_+(x),
\]
then let h decrease to zero. The reverse direction follows directly from (9). The continuous limit is an additional hypothesis, not a consequence of the comparison.

## Ground-energy envelopes without a threshold regularization

Let
\[
g_N=N^{-2}\inf\sigma(H_{N,m}^s),\qquad
\widehat g_N=N^{-2}\inf\sigma(\widehat H_N).
\tag{11}
\]
Both are between zero and the fixed invariant Gaussian energy density c_m=(45+9m^2)/4. Choose E_*>c_m in the companion. Its theorem is uniform in x, so it may be applied at the N-dependent threshold x=widehat g_N, whose source count is positive. A positive recovered count implies
\[
g_{M_N}\le\left(\frac N{M_N}\right)^2
 (\widehat g_N+2\Delta_N),
\qquad \widehat g_N\le g_N.
\tag{12}
\]
Likewise (5), applied to x=g_N, gives
\(g_{N+r}\le g_N+2d_N\) for bounded r. Preceding/following image points now show that the sampled and all-rank upper and lower envelopes of g are equal: the energy inequality has the opposite direction to the count inequality, and the two brackets are both used. Applying these equalities to (12) gives
\[
\boxed{
\liminf_N\widehat g_N=\liminf_Ng_N,
\qquad
\limsup_N\widehat g_N=\limsup_Ng_N.
}
\tag{13}
\]
This is a zero-temperature spectral statement obtained without interchanging a beta limit with a rank limit. It does not determine either value or imply finite-temperature energy convergence. Subsequent ordered mass envelopes also agree because (13) holds at each fixed m.

## Ordered mass removal and the leading low-energy coefficient

For X in {s,hat}, define extended ordered envelopes
\[
s_{X,-}(x)=\liminf_{m\downarrow0}\liminf_{N\to\infty}s_{X,N,m}(x),
\qquad
s_{X,+}(x)=\limsup_{m\downarrow0}\limsup_{N\to\infty}s_{X,N,m}(x).
\tag{14}
\]
Fix a,c throughout. Constants and the rank threshold in (3)-(6) may depend on m; this is allowed because m is fixed in the inner limit. Taking the indicated mass envelopes in (9) retains
\[
s_{s,\pm}(x)\le s_{\mathrm{hat},\pm}(x)
\le s_{s,\pm}(x+h),\qquad h>0.
\tag{15}
\]
Their right regularizations therefore agree whenever finite, and the inequality remains valid for extended values.

For any alpha>0, D>0 and finite s_0>=0,
\[
\boxed{
\begin{aligned}
s_{s,\pm}(x)&=s_0+D x^\alpha+o(x^\alpha)
\quad(x\downarrow0)\\
&\Longleftrightarrow\\
s_{\mathrm{hat},\pm}(x)&=s_0+D x^\alpha+o(x^\alpha)
\quad(x\downarrow0).
\end{aligned}}
\tag{16}
\]
Both signs in either assertion must have the same coefficient. For the forward implication, take h=zeta x in (15), divide the difference from s_0 by x^alpha, take x to zero, and then zeta to zero. For the reverse implication, use (15) at (1-zeta)x with h=zeta x. It gives
\(s_{\mathrm{hat},-}((1-\zeta)x)\le s_{s,-}(x)\),
while \(s_{s,+}(x)\le s_{\mathrm{hat},+}(x)\). This proves the reverse squeeze. No continuity at a fixed energy, concavity, or Laplace inversion is invoked.

For the BFSS target, take alpha=9/14 and
\[
D=\frac{14}{9}C_{\rm target}^{5/14},\qquad
C_{\rm target}=\frac9{14}4^{13/5}15^{2/5}(\pi/7)^{14/5}.
\tag{17}
\]
Thus proving the common counting asymptotic for the concrete ambient family (1) would prove the same all-integer-rank counting asymptotic for the original physical problem. Under the separately stated warm physical heat bound, the previous [ordered counting-pressure theorem](ordered-counting-pressure.md) then gives the common leading canonical energy-envelope coefficient. Neither (16) nor (17) establishes that asymptotic or the original fixed-parameter energy-limit existence.

The present equivalence is not merely a reapplication of pressure-envelope equality from batch 13. Canonical data alone can lose nonconcave microcanonical information. The output norm bound and actual counts in (5) supply the missing direct spectral information before any canonical transform.

## Evidence boundary and continuation

New input beyond the preceding thermal comparison is the subunital norm budget for the actual screening branches. Its proof and the mean-energy-to-count step are given in the companion. The geometric screening and Gram-normalized tube isometries retain their inherited source status. The finite-rank counting and ground-energy results need only that recovery, ambient positivity, the finite-rank radial estimate and elementary fixed-mass oscillator bounds. They do not use the long extensive physical heat-covering theorem or dilute-block pressure lower bound. Only the optional final canonical-coefficient implication invokes the separate warm physical heat hypothesis.

All mass dependence is explicitly fixed before the rank limit. The result does not permit m=0 in the full-space count, assert a uniform diagonal mass path, establish singlet-probability concentration, or yield a same-rank trace-distance comparison of Gibbs states. It does not provide an isometry preserving every source eigenvalue; the allowed count loss is exp(o(N^2)).

The next dynamical target is now explicit: control the low-energy counting function of (1), including its bosonic momentum/Casimir interaction and full Yukawa coupling, or prove its continuous fixed-parameter entropy limit. No such spectral law is assumed in (5)-(13), and none has been proved by them.

This batch contains no numerical example, parameter scan, old-script rerun, independent subagent review or formal verification. The original all-temperature-within-the-required-low-range full-sequence energy limits, regulator-removal energy limit, and the exact 14/5 coefficient remain unresolved.
