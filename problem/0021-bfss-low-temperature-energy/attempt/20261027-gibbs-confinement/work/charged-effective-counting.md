# Charged effective counting and controlled spectral order

## Result

The [Gauss-compatible Schur reduction](gauss-penalized-schur-reduction.md) supplies an ordinary positive effective Hamiltonian with a quadratic low-energy-density error, while retaining the exact physical multiplicity. This note gives two consequences. First, an explicit hierarchy of monotone polynomial pencils approximates the entire physical low-energy spectrum to any prescribed order in energy density, with no factor counting states. Logarithmically growing order makes the density error summable along geometric rank sequences. Second, at fixed positive mass the finite-window comparison transfers to the original uncut spectrum. Its ordered rank-first, mass-second low-energy counting exponent and coefficient are unchanged by the effective reduction whenever such a common asymptotic exists.

These results do not evaluate that exponent or coefficient. The polynomial pencils beyond first order are nonlinear spectral certificates, not ordinary Hamiltonians whose Gibbs traces can be silently substituted for the physical trace. The construction remains at target rank M=qn with a fixed q>=2; it has not filled the missing comparison between different ranks or promoted a divisible-rank subsequence to all ranks.

## Finite-window notation

Retain the preceding note's density-normalized penalized operator and blocks
\[
h_\sharp=h+\kappa(I-\Pi)=\begin{pmatrix}A&B^*\\B&C\end{pmatrix},
\qquad A\succeq\kappa I,\qquad h_\sharp\succeq0,
\tag{1}
\]
where Pi is the true target Gauss projector. Below kappa, h_sharp has exactly the physical spectrum of the prescribed finite-window BFSS operator. Define
\[
D=C-BA^{-1}B^*,\quad Z=I+BA^{-2}B^*,\quad
h_{\rm eff}=Z^{-1/2}DZ^{-1/2},
\tag{2}
\]
\[
F(x)=C-xI-B(A-xI)^{-1}B^*.
\]
All matrices are finite; the large dimension is never replaced by a presumed polynomial bound. The metric Z is positive and invertible.

## Monotone higher-order pencil

For an integer p>=1 set
\[
F_p(x)=C-xI-\sum_{r=0}^{p}x^r B A^{-(r+1)}B^*,
\qquad \widehat F_p(x)=Z^{-1/2}F_p(x)Z^{-1/2}.
\tag{3}
\]
In particular, widehat F_1(x)=h_eff-xI. For 0<=x<kappa the finite geometric identity for the resolvent gives exactly
\[
F_p(x)-F(x)=x^{p+1}B A^{-(p+1)}(A-xI)^{-1}B^*\succeq0.
\tag{4}
\]
Because A>=kappa I, the remainder satisfies
\[
\boxed{0\preceq\widehat F_p(x)-Z^{-1/2}F(x)Z^{-1/2}
\preceq r_p(x)I,\qquad
r_p(x)=\frac{x^2}{\kappa-x}\left(\frac{x}{\kappa}\right)^{p-1}.}
\tag{5}
\]
Indeed A^{-(p+1)}(A-xI)^{-1} <= kappa^{-(p-1)}(kappa-x)^{-1} A^{-2}, and BA^{-2}B^*<=Z. This is a relative-metric estimate; it has no growing factor involving ||B||, the Fock dimension, or the number of low levels.

For every x>=0, not just below kappa,
\[
F_p'(x)=-I-\sum_{r=1}^{p}r x^{r-1}B A^{-(r+1)}B^*\preceq-Z.
\tag{6}
\]
Thus widehat F_p decreases at least at unit speed in the Loewner order. Its value at zero is h_eff>=0, and it tends to a negative definite matrix as x tends to infinity, since widehat F_p(x)<=h_eff-xI. Each ordered eigenvalue curve therefore crosses zero once, counting coincident crossings with multiplicity. Let t_j^(p) be these nonnegative crossing parameters in nondecreasing order. Equivalently, their counting function is the number of nonpositive eigenvalues of F_p(x). This definition requires neither differentiable eigenvalue branches nor a gap between their roots.

Let e_j<kappa be a physical finite-window eigenvalue density. Inertia of the exact Schur complement and (4) show that fewer than j polynomial roots can lie below e_j. At x=e_j, (5) gives
\[
\widehat F_p(e_j+r_p(e_j))
\preceq\widehat F_p(e_j)-r_p(e_j)I
\preceq Z^{-1/2}F(e_j)Z^{-1/2}.
\]
The last matrix has at least j nonpositive eigenvalues. This proves the multiplicity-preserving bound
\[
\boxed{0\le t_j^{(p)}-e_j\le r_p(e_j),\qquad e_j<\kappa.}
\tag{7}
\]
The pencil remains defined when e_j+r_p(e_j)>=kappa, so no extra assumption is hidden in this argument. For p=1, (7) is the ordinary effective-Hamiltonian estimate.

Moreover F_(p+1)(x)<=F_p(x) for x>=0. Therefore, for every j corresponding to a physical level below kappa,
\[
e_j\le t_j^{(p+1)}\le t_j^{(p)},\qquad
\lim_{p\to\infty}t_j^{(p)}=e_j.
\tag{8}
\]
The low physical spectral subspace can have exponentially large dimension. All estimates remain unchanged.

## Order needed for a summable rank error

Fix an energy-density window 0<=x<=e_*<kappa and put theta=e_*/kappa in (0,1). The uniform error is
\[
\eta_p=\frac{e_*^2}{\kappa-e_*}\theta^{p-1}.
\tag{9}
\]
For any prescribed r>0, the choice
\[
p(M)=1+\left\lceil\frac{r\log M}{|\log\theta|}\right\rceil
\tag{10}
\]
gives eta_p(M)<=C_(e_*,kappa) M^(-r). In particular its supremum over later ranks has a summable geometric tail. This is an algebraic precision statement, not a computational complexity estimate: the matrices are still exponentially large, and their coefficients involve actual inverses of A.

For a partial trace containing the first R physical levels with e_R<=e_*, (7) gives
\[
e^{-\beta M^2\eta_p}\sum_{j=1}^{R}e^{-\beta M^2e_j}
\le\sum_{j=1}^{R}e^{-\beta M^2t_j^{(p)}}
\le\sum_{j=1}^{R}e^{-\beta M^2e_j}.
\tag{11}
\]
Hence the normalized logarithmic error is at most beta eta_p, independently of R. The sum in the middle is a sum over certified roots. For p>1 it is not being declared the trace of an ordinary polynomial-pencil Gibbs operator, nor is the same R assumed to equal a count at an unshifted root threshold.

This removes a low-energy approximation error should a later comparison use the effective pencil. It does not establish the missing multiplier-rank inequality for its coefficients or for its roots.

## Transfer to the original fixed-positive-mass spectrum

Fix q>=2 and 0<m<=1. Choose a buffered density threshold 0<e_0<kappa. The earlier [high-number spectral tail](high-number-spectral-tail.md) supplies a sufficiently large fixed K=K(m,e_0), enlarged once to absorb its guard band, such that the physical compression h_s^L in the window L=ceil(KM^2) has ordered eigenvalues e_j^L satisfying
\[
0\le e_j^L-e_j^{\rm full}\le\epsilon_M,
\qquad e_j^{\rm full}\le e_0,\qquad
\epsilon_M\le C_{m,e_0}e^{-c_{m,e_0}M^{3/2}}.
\tag{12}
\]
Here e_j^full are eigenvalues of H_(M,m)^s/M^2. The bound includes multiplicities, and no trace estimate is needed. Positivity and compact resolvent at fixed positive mass are retained from the prescribed realization. Neither its massless continuum version nor a bound uniform as m goes to zero is asserted.

Construct (1)--(3) with precisely this finite window. For large M, every level in (12) lies below kappa after compression. The first-order effective operator therefore obeys
\[
\boxed{e_j^{\rm full}\le t_j
\le\frac{\kappa(e_j^{\rm full}+\epsilon_M)}{\kappa-e_j^{\rm full}-\epsilon_M},
\qquad e_j^{\rm full}\le e_0.}
\tag{13}
\]
On any smaller fixed window this is an error of order (e_j^full)^2 plus the stretched-exponential cutoff error. The effective metric remains rank-uniform for the chosen K, but its condition bound may deteriorate when m is removed because K depends on m.

The higher-order pencils give instead
\[
0\le t_j^{(p)}-e_j^{\rm full}
\le\epsilon_M+r_p(e_j^{\rm full}+\epsilon_M).
\tag{14}
\]
For example, choose the full-space window e_j^full<=kappa/2 and buffer the compressed window by 3kappa/4. Applying (10) with theta=3/4 yields a density error C M^(-r)+epsilon_M. This is a choice of symbolic error order, not a calculation of any BFSS eigenvalue.

## State-counting comparison without continuity assumptions

Let N_full(x) and N_eff(x) be the cumulative counts at energy density x for the original physical operator and h_eff, respectively. Write
\[
f(x)=\frac{\kappa x}{\kappa+x},\qquad
 g(x)=\frac{\kappa x}{\kappa-x}.
\tag{15}
\]
For x in a fixed sufficiently small interval and for large M, the finite-window counting theorem and (12) give
\[
\boxed{N_{\rm full}(f(x)-\epsilon_M)
\le N_{\rm eff}(x)\le N_{\rm full}(x),}
\tag{16}
\]
where a negative count threshold is assigned count zero. The upper bound uses both finite-window min--max and the Gauss-penalized Schur comparison; there is no counting of ambient charged eigenvalues below the penalty.

One should not simply drop epsilon_M at an atom or at a discontinuity of a limiting entropy. Instead, for each fixed x>0 and each fixed zeta in (0,1), sufficiently large M satisfies
\[
N_{\rm full}((1-\zeta)f(x))\le N_{\rm eff}(x)\le N_{\rm full}(x),
\tag{17}
\]
\[
N_{\rm eff}(x)\le N_{\rm full}(x)
\le N_{\rm eff}(g((1+\zeta)x)),
\tag{18}
\]
provided the indicated thresholds stay within the buffered window. Equation (18) follows by applying (13) to every full-space level at most x. The rank threshold may depend on m,x,zeta; no uniformity in m is needed when the rank limit is taken first.

Define padded entropies
\[
s_{X,M,m}(x)=M^{-2}\log(1+N_X(x)),\qquad X\in\{{\rm full},{\rm eff}\}.
\tag{19}
\]
The padding only avoids log zero and does not insert a physical state or assert a zero-energy bound state. For positive extensive counting rates it changes no rate. Define ordered upper and lower envelopes along M=qn by
\[
s_X^{\rm up}(x)=\limsup_{m\downarrow0}\limsup_{n\to\infty}s_{X,qn,m}(x),
\qquad
s_X^{\rm low}(x)=\liminf_{m\downarrow0}\liminf_{n\to\infty}s_{X,qn,m}(x).
\tag{20}
\]
The effective cutoff is chosen at each fixed m as above, before taking n to infinity.

**Conditional asymptotic equivalence.** For any alpha>0 and finite positive D, the assertion
\[
\lim_{x\downarrow0}\frac{s_{\rm full}^{\rm up}(x)}{x^\alpha}
=\lim_{x\downarrow0}\frac{s_{\rm full}^{\rm low}(x)}{x^\alpha}=D
\tag{21}
\]
holds if and only if the identical assertion holds with full replaced by eff.

To prove the forward implication, apply (17), take the rank envelopes first and mass envelopes second, and use f(x)/x -> 1. The limiting lower coefficient is at least D(1-zeta)^alpha and the upper coefficient at most D. Send zeta to zero only after taking the low-energy limit. For the reverse implication use (18) and g((1+zeta)x)/x -> 1+zeta in the same order. This proof neither assumes continuity of the envelopes at a fixed energy nor exchanges the rank and regulator limits.

Only the equivalence is proved: neither side of (21) is evaluated here. Moreover all ranks in this tensor construction have the form qn. Additional rank comparison remains necessary before identifying these envelopes with an all-integer-rank limit.

## Connection to the requested coefficient

The counting exponent corresponding to the proposed energy law is alpha=9/14. Under additional valid microcanonical-to-canonical Laplace and derivative-limit hypotheses, an entropy asymptotic D x^alpha gives the scalar variational saddle
\[
x_\beta=(\alpha D)^{1/(1-\alpha)}\beta^{-1/(1-\alpha)},
\]
\[
p(\beta)\sim\frac{1-\alpha}{\alpha}
(\alpha D)^{1/(1-\alpha)}\beta^{-\alpha/(1-\alpha)}.
\tag{22}
\]
This is just maximization of D x^alpha-beta x. The needed ensemble and limit hypotheses are not supplied by the matrix comparison alone.

For alpha=9/14, the energy coefficient would be (9D/14)^(14/5). Thus the target coefficient C_target in the original statement corresponds to
\[
D_{\rm target}=\frac{14}{9}C_{\rm target}^{5/14},\qquad
C_{\rm target}=\frac9{14}4^{13/5}15^{2/5}(\pi/7)^{14/5}.
\tag{23}
\]
The effective reduction preserves this candidate state-counting coefficient if it can be proved. It does not produce D_target, prove the canonical limits at every fixed small mass and temperature, or resolve their differentiability requirements. In particular, a spectral correspondence and an entropy-preserving low-window isometry do not by themselves imply equality of two full Gibbs energies.

## Continuation target and evidence boundary

The surviving problem is now expressible in a charge-coupled finite matrix: compare D=C-BA^{-1}B^* together with Z=I+BA^{-2}B^* across ranks, or compare the higher inverse moments in (3), with the required reference entropy. The self-energy and metric are not negligible under the existing estimates. The target Gauss projector is already inside A,B,C, so no uncontrolled singlet postselection remains in the same-rank spectral theorem; its quantitative cross-rank evaluation is still missing.

This note uses the explicitly proved algebra of its companion and the previously recorded high-number spectral approximation for the full-space step. It does not use the long heat-covering or dilute-block inputs. The standard Feshbach background is cited in the companion; the monotone-pencils and ordered-envelope deductions are given here in full. No examples, numerical calibration, parameter scan, independent subagent review, or formal verification were performed for this batch. Earlier source results retain their stated evidence status.
