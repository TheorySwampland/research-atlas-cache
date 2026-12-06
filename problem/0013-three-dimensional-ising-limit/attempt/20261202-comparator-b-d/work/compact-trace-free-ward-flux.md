# Trace removal for the compact Ising Ward flux

The [compact native divergence identity](compact-shear-source-contact.md) has a range-bounded, **exactly trace-free** representative for divergence-free localized translations. Replacing the original collar flux by this representative costs \(O(\chi_R/R^2)\) in the **full** two-magnetic-probe response, not just in its Wick part. The representative's own Wick term has the same bound. This removes the spin-zero trace before asking for the signed microscopic connected estimate on the sub-Coulomb branch.

## Put all components at a lattice site

Use the compact identity for each translated axis \(q\), with \(J_i^q(x)\) based on the face from \(x\) to \(x+e_i\). All coefficients are related by cubic rotations. For inversion \(I\sigma_y=\sigma_{-y}\), set
\[
 \bar J_i^q(x;\sigma)=\tfrac12[J_i^q(x;\sigma)+J_i^q(-x-e_i;I\sigma)].
\]
The translated-coordinate expression in the second term is another bounded-range polynomial at the face. It has the same divergence: the backward difference becomes minus the backward difference at the inverted site, and the original contact and breaking terms are each odd under inversion of axis \(q\). This proves the full compact identity remains exact using \(\bar J\). In particular no contact was changed by this symmetrization. Define the site-centered representative
\[
 M_i^q(x)=\tfrac12[\bar J_i^q(x)+\bar J_i^q(x-e_i)],\quad
 S(x)=\tfrac13\sum_j M_j^j(x),\quad
 \widehat M_i^q(x)=M_i^q(x)-\delta_{iq} S(x).
\]
The components are now invariant under inversion about \(x\), and their trace is zero as a lattice operator, not just after expectation. This does not assert tensor symmetry in the two indices.

## Exact discrete solenoidality and a full response comparison

Let the compact smooth vector potential \(A\) be linear near the buffered interior and zero outside, such that \(v=\operatorname{curl}A\) is a constant translation \(e_1\) on the interior. For instance use \(A(z)=u(z)(e_1\times z)/2\) with \(u=1\) inside, zero outside. With central differences \(\delta_i w(x)=[w(x+e_i)-w(x-e_i)]/2\), put \(v_a=a^{-1}\delta\times A(a\cdot)\). It agrees *exactly* with the two constant fields away from the collar, and \(\sum_i\delta_i(v_a)_i=0\) pointwise by commuting differences. Contracting any scalar multiple of the diagonal with this discrete strain gives zero:
\[
 -a^{-1}\sum_{x,i,q}\delta_i(v_a)_q(x)\,\widehat M_i^q(x)
   =-a^{-1}\sum_{x,i,q}\delta_i(v_a)_q(x)\,M_i^q(x).
 \tag{1}
\]
This identity removes the full operator trace, including any connected contribution, without asserting absence of every spin-zero mixing at higher orders.

Compare (1) to the exact compact flux
\[
 {\cal F}_a(v)=-a^{-1}\sum_{x,i,q}[v_q(a(x+e_i))-v_q(ax)]\bar J_i^q(x).
\]
After reindexing the \(M\) average, the weight before \(a^{-1}\) in (1) at the anchor of \(\bar J_i^q(x)\) is \(\tfrac12[\delta_i(v_a)_q(x)+\delta_i(v_a)_q(x+e_i)]\). The difference from the corresponding forward weight in \({\cal F}_a(v)\) is \(O(a^3)\) uniformly. Both approximate \(a\partial_i v_q\) at the same face midpoint to this accuracy: \(v_a-v=O(a^2)\) also in smooth derivatives by Taylor expansion of the centered curl, and the average of the two center derivatives is midpoint-accurate. Only \(O(R^3)\) anchors in a fixed collar contribute. If \(X_R(f),X_R(g)\) are the fixed normalized smooth magnetic probes, an individual centered bond \(Z\) in either score satisfies
\[
 |\langle Z X_R(f)X_R(g)\rangle| \le C_{f,g}\chi_R/R^3 .
\]
Indeed, expand the probes into spins and use the two cross-contractions as the upper bound on the nonnegative spin-pair covariance (the fourth connected spin correlation is nonpositive). Apply the original local row sums to absolute values of the two tests, with fixed-factor susceptibility comparability. This estimate is on the full response. Therefore replacing \({\cal F}_a(v)\) by the centered trace-free score in (1) changes that response by at most \(C_{v,f,g}\chi_R/R^2\), using \(a^{-1}R^3a^3=R\). It changes neither the contact nor the breaking term by approximation outside this explicit response error.

## The trace-free Wick term is of the same small order

Each \(M_i^q\) is a sum of bonds. The sum of bond coefficients is zero off diagonal, and is the same constant \(-1+4b\) on every diagonal before subtracting \(S\). Thus after subtraction all coefficient sums are zero. By inversion about its site anchor, the sum of those coefficients times the sum of the two endpoint offsets is also zero. For \(u^f_a(x)=\chi_R^{-1}\sum_y G(x-y) f(ay)\), and likewise for \(g\), smooth derivatives through second order are uniformly bounded via the same local susceptibility bound (move the derivative onto the test). Taylor expansion of the cross-pairings at each bond therefore gives \(O(a^2\chi_R/R^3)\) for the Wick part of each \(\widehat M_i^q(x)\) after restoring the normalization of the two probes. Inserting the bounded strain \(\delta v_a/a\) and summing proves
\[
 |\mathrm{Wick}(\widehat{\cal F}_a(v);f,g)|\le C_{v,f,g}\chi_R/R^2 .
\]
This cancellation is at operator-trace level for the scalar subtraction and at second-order Taylor level for the remaining Wick contractions; no assumption on the continuum covariance shape is used.

## Consequence for the original target

On an actual subsequence with \(\chi_R/R^2\to0\), the compact contact formula therefore has a trace-free even collar score whose Wick contribution and full replacement error both vanish. The reference contact is still \(2\gamma \langle\Phi(\partial_1f)\Phi(g)\rangle\), for an inner \(f\) and outer \(g\), with the positive \(\gamma\) of the compact source identity. Any nonzero matching flux must arise entirely from the **signed connected** response of the trace-free score. Equivalently one must control the integrated higher source-contact and Wick-free bulk terms jointly. This does not transfer the microscopic spin split to positive separation or establish tightness of the tensor; the estimate removes a scalar contaminant rather than deciding the interacting response.
