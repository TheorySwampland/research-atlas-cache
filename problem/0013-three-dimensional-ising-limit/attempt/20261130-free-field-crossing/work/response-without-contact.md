# Sewing conditional two-point functions across a buffer

Place a separating set of spins a positive distance between the two lower
windows and the reflection plane. Measure the two-point function of the
lower windows as the spins on the separator vary. Its variation controls
the scalar term left over in the [angular response bound](lattice-angular-response.md).
The bound uses one boundary marginal and conditional two-point functions.
It neither measures a same-side quartet nor presupposes a four-point deficit.

## Separator bound

Consider a finite zero-field, free-boundary ferromagnetic Ising graph with
the square and reflection symmetries of the angular response calculation.
Write \(P_x=X_{ae_1}X_{-ae_1}\), \(P_y=X_{ae_2}X_{-ae_2}\) for the
products of positive smeared spins in the lower region. The corresponding
upper windows are reflected. Put \(p=\langle P_x\rangle=\langle P_y\rangle\),
\(S=P_x+P_y-2p\), \(Q=P_x-P_y\), and let \(g_d\) be the cross-plane
two-point function between orthogonal packets. The target is
\[
 W_\perp=p^2+2g_d^2,\qquad D_\perp=W_\perp-\langle P_x\Theta P_y\rangle .
\]
Assume a lower cut \(\Gamma\), invariant under the transverse square,
separates all lower packets from the intervening slab and the upper packets.
Its mirror cuts off the reflected region. Let \(\eta,\zeta\) denote the
two cuts in the same reflected coordinates, \(\pi\) their common marginal,
and \(K(\eta,d\zeta)\) the conditional law of \(\zeta\) given \(\eta\).
Define
\[
 F_i(\eta)=\langle P_i\mid\eta\rangle,\qquad
 f(\eta)=F_x(\eta)+F_y(\eta)-2p,\qquad V_\Gamma=\mathbb E_\pi f^2.
\]
Only the single cut is fixed when computing \(F_i\). The nearest-neighbor
Markov property makes it sufficient to solve on the packet side of that
cut, retaining the original outer boundary. Reflection gives detailed
balance for \(K\). Conditional on the two cuts, the two packet regions
are independent, with their conditional laws determined by their
respective cut. Thus
\[
 (S,S)_\Theta=\langle f,Kf\rangle_\pi,\qquad
 (Q,Q)_\Theta=\langle F_x-F_y,K(F_x-F_y)\rangle_\pi .
\]
Reflection positivity gives \((Q,Q)_\Theta\ge0\). More generally use
any independently measured \(A\le (Q,Q)_\Theta\), for example a
quadrupole coupling response divided by its susceptibility as in the
angular response bound. If \(\lambda\) bounds the top Rayleigh quotient
of \(K\) on centered, spin-flip and square invariant functions, then
\[
 \boxed{\displaystyle
 \frac{D_\perp}{W_\perp}\ge
 \frac{[\,2g_d^2+(A-\lambda V_\Gamma)/4\,]_+}{W_\perp}.}            \tag{1}
\]
This follows from
\(D_\perp=2g_d^2+[(Q,Q)_\Theta-(S,S)_\Theta]/4\);
Lebowitz gives the positive part. The choices \(A=0,\lambda=1\)
already give a strict finite example below. They require only the bulk
two-point functions, the marginal of one cut and conditional two-point
responses on that cut. Two replicas independently drawn on the packet
side with the same sampled cut can estimate \(V_\Gamma\).

There is a simple finite bound on \(\lambda\) using the kernel alone.
Lump the cut configurations into spin-flip and square orbits \(i,j\)
and let \(\bar K(i,j)\) be the resulting row-stochastic kernel. Put
\(\epsilon=\sum_j\min_i\bar K(i,j)\). The common subprobability of
mass \(\epsilon\) cancels when comparing the values of \(\bar K v\);
the remaining rows are nonnegative of mass \(1-\epsilon\).
Hence \({\rm osc}(\bar K v)\le(1-\epsilon){\rm osc}(v)\).
Self-adjointness bounds every nonconstant eigenvalue in absolute value
by \(1-\epsilon\). This proof also covers \(\epsilon=1\).

## Telescoping the boundary response

For nested packet regions with cuts \(\Gamma_0,\ldots,\Gamma_k\) moving
away from the packets toward the reflection plane, denote by
\(\mathcal F_j\) the exterior of the corresponding open region,
including its cut. Then \(\mathcal F_{j+1}\subseteq\mathcal F_j\) and
\(f_j=\mathbb E[S\mid\mathcal F_j]=\mathbb E[S\mid\Gamma_j]\) by the
Markov property. The conditional expectation identity gives
\[
 V_{\Gamma_k}=V_{\Gamma_0}
       -\sum_{j<k}\mathbb E[(f_j-f_{j+1})^2].                         \tag{3}
\]
Each difference is a response of conditional *two-point* functions to
moving the cut. Its square is nonnegative, so retaining any subset of
the individually measured losses gives an upper bound on \(V_{\Gamma_k}\).
The all-plus envelope is also nonincreasing with the cut distance,
by averaging the nearer conditional pair values at fixed farther
all-plus boundary. The physical quartet stays fixed throughout.

## A single pinned boundary value

Let \(u=\langle P_x\mid\eta\equiv+\rangle
=\langle P_y\mid\eta\equiv+\rangle\). Then \(|F_i(\eta)|\le u\).
Indeed fixing the cut induces fields \(h_v=\sum_{z\in\Gamma}J_{vz}\eta_z\)
in the packet component. All-plus fields \(h_v^+=\sum J_{vz}\) satisfy
\(|h_v|\le h_v^+\). To prove comparison for a spin product, double the
system with respective fields \(h^+,h\). Write
\(t_i=(\sigma_i+\tau_i)/2,\ s_i=(\sigma_i-\tau_i)/2\).
The doubled exponent has nonnegative coefficients, since its edge
terms are \(2J_{ij}(t_it_j+s_is_j)\) and its field terms are
\((h_i^++h_i)t_i+(h_i^+-h_i)s_i\).
Each of \(\prod_{i\in I}\sigma_i\pm\prod_{i\in I}\tau_i\) also expands
with nonnegative coefficients in \(s,t\). The uniform single-site
average of every monomial is nonnegative (mixed positive powers vanish).
Termwise expansion gives the desired absolute bound for spin products,
and positive smearing preserves it. Consequently
\[
 V_\Gamma\le4(u^2-p^2),\qquad
 \frac{D_\perp}{W_\perp}\ge
 \frac{[\,2g_d^2-\lambda(u^2-p^2)\,]_+}{W_\perp}.                  \tag{2}
\]
The default \(\lambda=1\) simplifies this to \([1-u^2/W_\perp]_+\).
This last bound also follows directly by bounding the product of the
two conditional pair expectations. For arbitrary separated pairs with
possibly different shapes the same argument gives
\([1-u_{\rm lower}u_{\rm upper}/W]_+\), without square symmetry.

## Fixed-window normalization

With uniformly bounded smeared second moments at fixed widths,
\(V_\Gamma\) is bounded independently of mesh. In fact by Jensen and
the same-half Lebowitz bound,
\[
 V_\Gamma\le \langle S^2\rangle
     \le 2(h_0^2+p^2+2h_d^2),
\]
where \(h_0=\langle X_0^2\rangle\) and \(h_d\) is the same-side
diagonal covariance. The expression used in (1) is \(V_\Gamma\)
itself, for which no four-point input and no spin supremum are needed.
If \(W_\perp>0\) and \(\lambda V_\Gamma-A\le
8g_d^2-4cW_\perp\) on a refining sequence, then (1) gives a
normalized deficit at least \(c>0\) there. Bounded second moments
alone give no such margin. The supremum over boundary conditions in
(2) needs separate control when used at successive scales. Conditioning
on a microscopic cut in a classical scaling limit also requires no
identification of its limiting sigma algebra to use the lattice inequalities.

## Finite check

A \(3\times 3\times 6\) slab has periodic transverse axes, open ends
and strictly positive nearest-neighbor couplings. The two-site packets
have weights \(1,2\) at layers \(0,1\), with lower cut at \(2\),
reflected cut at \(3\), and upper windows at \(4,5\). No cut site is
a packet site. All four target windows are disjoint. With \(A=0\) the
exact-arithmetic check gives the following values, rounded for display.

| In-plane, vertical edge ratios | Pinned (2), \(\lambda=1\) | Conditional (1), \(\lambda=1\) | Conditional (1), orbit bound | Measured deficit |
|---|---:|---:|---:|---:|
| \(2,2\) | .631415 | .637124 | .637267 | .637301 |
| \(5/3,7/4\) | .259154 | .388394 | .394477 | .395973 |
| \(3/2,3/2\) | 0 | .019627 | .032978 | .035113 |

Each conditional value in the first three result columns uses two-point
data at fixed boundary. The optional contraction uses the joint
law of the two buffer layers. Only the last column evaluates the target.
The cut has 512 configurations and 51 square/flip orbits. The last
row shows why measuring boundary variability can matter even when the
largest admissible conditional value gives an inconclusive bound.

On a \(3\times3\times8\) slab at edge ratios \(3/2,3/2\), put the
packets at \(0,1\) and \(6,7\). Moving the lower cut from layer 2
to 3 reduces its variance by \(0.0180334\,(4W_\perp)\). With
\(\lambda=1,A=0\) the nearer cut certifies zero, the farther cut
certifies \(0.0028566\), and the measured deficit is \(0.0032176\),
each normalized to \(W_\perp\) and rounded for display. The verifier
checks the conditional variance identity on every far-cut configuration
before averaging; neither cut touches a packet.

## Refining Ising path and Gaussian control

On a stationary zero-field Ising path of mesh \(1/n\), choose
\(\rho_n=\tanh J_n=n/(n+1)\). Average spins over \(n\)-cell windows
starting at \(0,2,4,6\). For the left pair \(P\) and its reflected
right pair, the conditional two-point function given one intervening
spin equals \(p=\langle P\rangle\) for either sign by global spin flip.
The Markov property therefore gives \(\langle P\Theta P\rangle=p^2\)
exactly. For two windows separated by \(d=2,4,6\) units the covariance
is a common window factor times \(\rho_n^{dn}\). Hence the pinned
bound saturates at
\[
 \frac{D}{W}=\frac{2}{\rho_n^{-4n}+2}
   \longrightarrow \frac{2}{e^4+2}>0 .
\]
All four physical widths and gaps stay positive. This is the
one-dimensional massive telegraph scaling, where a single spin
separates the pairs. The three-dimensional critical separator has
many fluctuating spins.

For comparison the centered stationary Gaussian Markov chain with
the very same covariance has conditional pair value
\(p+c(Z^2-1)\) at a unit-variance central cut value \(Z\).
The covariance factorization across a cut gives \(c^2\) equal to the
product of the near and far reflected-window covariances. Thus its
variance \(2c^2\) equals exactly the two Wick cross pairings. If the
midpoint is between lattice sites one may insert the Markov bridge
midpoint with half-step correlation \(\sqrt{\rho_n}\), which preserves
the joint law on all original sites. Conditional sewing gives zero
deficit for this Gaussian chain at every mesh.

The [verifier](../script/verify_response_without_contact.py) and its
[exact record](../output/response-without-contact-verification.json)
include all four slabs and five path meshes.
