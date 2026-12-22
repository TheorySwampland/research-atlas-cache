# Discrete current cost of the near-diagonal charge layer

Date: 2026-10-31 (Asia/Shanghai); attempt started 2026-10-30. Status: exact operator decomposition and corrector formula; no new decaying current bound is asserted. No numerical calculation was performed.

## Question and answer

The sharp capacity calculation isolates a second logarithmic contribution from test auxiliary labels
\[
b=a-d,\qquad 1\ll d\ll a,
\]
with rapidity Fourier variable \(q\asymp d^{-1}\). Can the exact comoving transfer phase turn these directions into slowly varying scalar charges with a quantitatively small full discrete current under
\[
\Psi=\tau_{-5}\theta_{2,0}?
\]

The currently proved operator input gives a full current cost bounded by a fixed constant times the charge norm, uniformly over these directions. It does not give a cost tending to zero with \(a\) or \(d\). A precise obstruction is a positive off-invariant current Gram that the dressed phase does not determine. The required additional estimate is expressed below by an exact positive corrector functional.

This is a diagnosis of the remaining dynamical estimate, not a proof that slow currents in the new layer are impossible. It also does not identify the rapidity Fourier variable with physical momentum.

## Exact momentum derivative

Use the canonical anchored-density Hilbert space of the reference and write
\[
U(k)=\theta_{2,0}(k),\qquad U_0=U(0).
\]
Here \(k\) is physical momentum. The [discrete-current-map construction](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/discrete-current-map.md) proves that \(U(k)\) is operator-norm analytic near the real axis, unitary for real \(k\), and satisfies \(\sup_k\|U'(k)\|\leq M_2<\infty\).

Let \(q_0\) be a canonically anchored conserved scalar charge vector, so \(U_0q_0=q_0\). The exact discrete continuity identity is
\[
U(k)q_0-q_0=(e^{ik}-1)c_{q_0}(k).
\]
Consequently its zero-momentum full current is
\[
c_{q_0}(0)=-iU'(0)q_0.
\tag{1}
\]
For the moving symbol \(V(k)=e^{-5ik}U(k)\), the full moving current is therefore
\[
c^{\rm mov}_{q_0}=-iU'(0)q_0-5q_0.
\tag{2}
\]
Equations (1)–(2) concern the entire continuity current, before projection onto any conserved subspace.

Define the bounded selfadjoint operator
\[
Q=-iU_0^*U'(0).
\tag{3}
\]
Selfadjointness follows by differentiating \(U(k)^*U(k)=I\). Since \(U_0q_0=q_0\),
\[
c^{\rm mov}_{q_0}=U_0(Q-5I)q_0,
\qquad
\|c^{\rm mov}_{q_0}\|\leq(M_2+5)\|q_0\|.
\tag{4}
\]
In particular (4) is uniform for finite combinations approximating the near-diagonal Fourier innovations. It gives an \(O(1)\) relative current cost, not the desired vanishing estimate.

## Positive current component missing from a phase calculation

Let \(P\) be the orthogonal projection onto \(\ker(I-U_0)\). All scalar transfer-charge vectors belong to this subspace; no assertion that they exhaust it is needed. Put
\[
A=PQP\big|_{P\mathcal H},\qquad
B=PQ(I-P)QP\big|_{P\mathcal H}\geq0.
\]
For every \(q_0\in P\mathcal H\), orthogonality gives the exact identity
\[
\boxed{
\|c^{\rm mov}_{q_0}\|^2
=\|(A-5I)q_0\|^2+\langle q_0,Bq_0\rangle.
}
\tag{5}
\]
The second term is the squared norm of the part of the current that leaves the invariant-density subspace. It is nonnegative and cannot be removed by cancellation of the first term.

The [comoving phase calculation](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/comoving-transfer-dispersion.md) gives, for the fixed probe of size two,
\[
R_4(|q|/2)=2+3\cosh q,\qquad R_4(0)=5.
\tag{6}
\]
Thus its phase multiplier after drift subtraction is \(3(\cosh q-1)=O(q^2)\). In the new contact layer this is formally \(O(d^{-2})\). This is an exact statement about the Fourier multiplier in the dressed phase relation. That relation does not identify the full operator \(Q\) in (3), nor prove an operator norm bound on it in a transfer-charge Fourier packet.

Even if an additional theorem identified the relevant compressed operator \(A\) with a small dressed velocity on the chosen packets, the quantity \(\langle q_0,Bq_0\rangle\) in (5) would remain uncontrolled. It depends on current components outside the invariant subspace. Neither the static charge Gram nor the static contact innovation computes it. Thus replacing the full cost in a product trial by the square of the multiplier in (6) discards a positive term.

The conclusion holds with the projection onto the closed scalar transfer-charge span as well: that span is invariant pointwise under \(U_0\), and its complementary current component is still positive. Using the full invariant projection makes the corrector statement below particularly transparent.

## What a density corrector must control

The full current depends on the local density representative. A spatial-density correction has momentum representative
\[
q_r(k)=q_0+(e^{ik}-1)r,
\]
and represents the same zero-momentum conserved charge. Differentiate its discrete continuity identity to obtain the exact current change
\[
\boxed{
c^{\rm mov}_{q_r}=c^{\rm mov}_{q_0}+(U_0-I)r.
}
\tag{7}
\]
For a finite local scalar \(r\), this is an ordinary admissible density gauge. Such vectors are dense in the scalar Hilbert space, so the following optimization can be approximated by finite local correctors at each fixed positive regularization parameter.

For \(\eta>0\), define the regularized optimal cost
\[
\mathcal E_\eta(q_0)
=\inf_r\left\{
\|c^{\rm mov}_{q_0}+(U_0-I)r\|^2
+\eta^2\|r\|^2\right\}.
\tag{8}
\]
The second term measures the size required of the corrector. It does not itself control physical support or exponential locality.

Let
\[
K=(I-U_0)^*(I-U_0)=2I-U_0-U_0^*.
\]
Because \(U_0-I\) is normal, minimization of the positive quadratic form gives
\[
\boxed{
\mathcal E_\eta(q_0)
=\eta^2\left\langle c^{\rm mov}_{q_0},
(\eta^2+K)^{-1}c^{\rm mov}_{q_0}\right\rangle.
}
\tag{9}
\]
For completeness, the minimizer in the completed Hilbert space is
\[
r_\eta=-(U_0^*-I)(\eta^2+K)^{-1}c^{\rm mov}_{q_0}.
\]
Substitution uses \((U_0-I)(U_0^*-I)=K\) and proves (9). Boundedness of the operators in this formula makes approximation by finite local correctors legitimate for each fixed \(\eta\).

If \(\mu_{q_0}\) is the positive spectral measure of \(U_0\) in \(c^{\rm mov}_{q_0}\), then
\[
\boxed{
\mathcal E_\eta(q_0)
=\int_{-\pi}^{\pi}
\frac{\eta^2}{\eta^2+|1-e^{i\vartheta}|^2}
\,\mu_{q_0}(d\vartheta).
}
\tag{10}
\]
In particular
\[
\lim_{\eta\downarrow0}\mathcal E_\eta(q_0)
=\|Pc^{\rm mov}_{q_0}\|^2
=\|(A-5I)q_0\|^2.
\tag{11}
\]
This qualitative limit explains how a density gauge can eventually remove the off-invariant component. It supplies no rate uniform over \(a,d\), and the optimizing corrector can have a large norm or long spatial support.

For a near-diagonal normalized packet \(q_{a,d}\), a usable slow-current estimate therefore needs a bound such as
\[
\mathcal E_{\eta(a,d)}(q_{a,d})\ll\|q_{a,d}\|^2
\tag{12}
\]
together with an admissible control of the associated corrector on the product-trial separation scale. A static small projected velocity would address only the atom in (10); the spectral mass in a shrinking neighborhood of the unit phase controls the rest.

## Research implication

The new contact asymptotic identifies which normalized charge directions deserve attention: the innovation layer with auxiliary gap \(d\) and rapidity Fourier scale \(d^{-1}\). Equations (5) and (9) identify the missing dynamical quantity for precisely those directions. The direct phase calculation alone does not lower the full current cost used in the variational trial.

The most concrete next computation is the full two-point current Gram, or equivalently the positive response (10), for these innovation packets under the fixed transformation \(\theta_{2,0}\). The fused phase supplies an exact representative of the current, but its physical spatial susceptibility sum must be retained. Controlling only its conserved projection, its expectation in a thermodynamic state, or its dressed phase leaves the positive component in (5) untouched.
