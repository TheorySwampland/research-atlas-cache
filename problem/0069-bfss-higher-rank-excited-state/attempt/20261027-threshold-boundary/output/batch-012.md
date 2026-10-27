# Batch 012: an exact chiral reduction and a finite-binding obstruction

Date: 2026-10-28. This note is a corrective analytic audit of the local superspin filter. No positive eigenstate is claimed.

## Exact reduction

Let F be the 256-dimensional complex Cl16 module and p_+=(1+Gamma)/2. On the positive physical spectrum write H=1_F tensor h. In the auxiliary right-chiral space, the even-matched range of the local polynomial Z=H^8 E consists of maps of the form p_+ tensor v, with v in the physical superspin multiplicity space. Hence for any admissible finite Hermite seed U,

Z U = iota_+(h^8 v), where v=iota_+^* E U.

The normalization and energy forms are therefore

G(U)=||h^8 v||^2, E(U)=<h^8 v,h h^8 v>.

The ratio E/G is a weighted mean of the original multiplicity spectral measure. This identity makes explicit that exact local symmetry filtering does not itself decrease the energy.

## A sharper necessary condition for a finite binding certificate

Suppose the physical sector essential threshold satisfies inf sigma_ess(h_lambda)>=T>0. If a filtered seed obeys E(U)<T G(U), then its matched multiplicity vector has nonzero spectral mass below T. Indeed the measure on [T,infinity) contributes at least T times its mass. Thus any successful strict certificate already requires the original sector to have subthreshold spectral weight, and the polynomial filter cannot manufacture such weight from a seed supported spectrally above T.

Conversely, if there is an eigenvector v of h_lambda with eigenvalue e in (0,T), then filtered finite Hermite seeds are dense enough in the h^8 graph norm to approximate its chiral lift, provided the original physical Hermite span is a core for H^8. This latter core premise is a substantive operator-domain property; it must not be inferred merely from Hilbert-norm density. Under it, the finite filtered Rayleigh infimum converges to the true lowest positive subthreshold energy. The proof is to approximate the lift in D(H^8), apply Z=H^8 E, and use the energy-form graph norm D(H^{17/2}) rather than D(H^8) alone. In fact D(H^{17/2}) is the sufficient premise. Without this stronger graph core, the convergence claim is not established.

This distinguishes a finite *certificate for a state* from a proof that a state exists. If no state is below T, every filtered trial necessarily has quotient at least T, regardless of truncation size.

## Noncircular research requirement

The next step must give a model-specific variational upper bound below a rigorously controlled sector threshold without assuming a subthreshold state. The existing qualitative high-superspin essential gap and polynomial projection do not supply such a bound. The source's full-operator exterior theorem needs an independent quantitative audit before it can be paired with a variational construction.

No illustrative calculation is required; this is a logical obstruction and a precise correction to the possible graph-core shortcut.
