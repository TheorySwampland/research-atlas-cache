# A probabilistic Euclidean price for random partitions

**Status.** Exact finite probability invariant. It extends the tensor paper's mean-width formula from deterministic shared labels to normalized random color channels, while retaining the channel amplitude. For a two-terminal random partition with connection probability \(p\), the price is exactly \(d\log_2(1+p)\), rather than the algebraic rank price \(d\) for every \(p>0\). Applied to the two current source components, this gives an information-geometric quantity whose order-\(R\) lower bound is equivalent to the desired non-Gaussian connection floor. No such lower bound is proved.

## 1. Max-information across a cut

For finite random variables \(X,Y\), define the order-\(\infty\) mutual information
\[
I_\infty(X;Y)
:=D_\infty(P_{XY}\Vert P_X\otimes P_Y)
=\log_2\max_{x,y:\,P_{XY}(x,y)>0}
\frac{P_{XY}(x,y)}{P_X(x)P_Y(y)}.
\tag{1.1}
\]
It is nonnegative, contracts under separate stochastic maps on \(X\) and \(Y\), and is additive under independent products:
\[
I_\infty((X_1,X_2);(Y_1,Y_2))
=I_\infty(X_1;Y_1)+I_\infty(X_2;Y_2)
\]
when the two pairs are independent. These are the data-processing and tensor-product properties needed for a probability-preserving analogue of wire price.

For a finite random vector \(X=(X_1,\ldots,X_m)\), with site positions \(x_i\in\mathbb R^3\), let
\[
I_{u,t}=\{i:u\cdot x_i\le t\},
\qquad u\in S^2.
\]
With normalized surface measure \(d\sigma(u)\), define
\[
\boxed{
\mathcal W_\infty(X;x)
=2\int_{S^2}\int_{\mathbb R}
I_\infty(X_{I_{u,t}};X_{I_{u,t}^c})\,dt\,d\sigma(u),
}
\tag{1.2}
\]
taking the integrand to be zero if one side is empty. The integral is finite because the integrand vanishes outside the projection interval of the finite site set. It is translation- and rotation-invariant and scales linearly with spatial dilation.

## 2. Exact recovery of the tensor paper's mean-width law

Let \(\pi\) be a deterministic partition of the sites. Assign an independent uniform \(q\)-valued color to each block of \(\pi\), and let every site inherit its block's color. For a hyperplane cut, let \(c_\pi(u,t)\) be the number of blocks of \(\pi\) meeting both sides.

The two sides share exactly \(c_\pi(u,t)\) independent uniform labels. All other labels are local to one side. Therefore
\[
I_\infty(X_{I_{u,t}};X_{I_{u,t}^c})
=c_\pi(u,t)\log_2q.
\]
Integrating block by block gives
\[
\begin{aligned}
\mathcal W_\infty(X;x)
&=2\log_2q\sum_{D\in\pi}
  \int_{S^2}\operatorname{width}_u(D)\,d\sigma(u)\\
&=\sum_{D\in\pi}W(D)\log_2q\\
&=\sum_{D\in\pi}H(\Delta_D(q);x).
\end{aligned}
\tag{2.1}
\]
Here \(W(D)=2\int_{S^2}\operatorname{width}_u(D)d\sigma(u)\), the three-dimensional normalization of the paper's mean width. Thus the new functional agrees **exactly** with the sum of Euclidean spectral prices of the diagonal tensors of a deterministic partition.

For a random partition \(\Pi\), first sample \(\Pi\), then color its blocks independently and uniformly. The resulting color law is a normalized probability tensor. Its \(\mathcal W_\infty\) retains the probabilities of different partitions; it is not the average of (2.1), because \(I_\infty\) is nonlinear in mixtures.

## 3. The noisy-wire calculation

Let \(X,Y\) be uniform \(q\)-valued variables generated as follows: with probability \(p\), set \(Y=X\); with probability \(1-p\), draw \(Y\) independently and uniformly. Then
\[
P(X=x,Y=y)=
\frac{p}{q}\mathbf1_{\{x=y\}}+\frac{1-p}{q^2},
\]
and
\[
\boxed{I_\infty(X;Y)=\log_2(1+(q-1)p).}
\tag{3.1}
\]
For \(q=2\), this is \(\log_2(1+p)\). If the two variables are placed at sites \(x,y\), the hyperplane definition gives
\[
\boxed{
\mathcal W_\infty(X,Y;x,y)
=|x-y|\log_2(1+(q-1)p).
}
\tag{3.2}
\]
At \(p=1\), this recovers the ordinary wire price \(|x-y|\log_2q\). At \(p=0\), it vanishes continuously. For binary colors and \(0\le p\le1\),
\[
p\le\log_2(1+p)\le\frac{p}{\ln2},
\tag{3.3}
\]
so a constant stochastic wire price per unit distance is equivalent to a constant connection probability.

## 4. Exact interface to the Ising Binder deficit

Condition on the four source endpoints and sample the two original independent currents with the unchanged source weights. Their two source pairs are each connected in their own current support. Assign an independent fair bit to every connected component of the **union** support. Let \(X_a\) and \(X_b\) be the colors at one red source and one blue source.

If the two source components remain disjoint, \(X_a,X_b\) are independent. If they join, the colors agree. Hence, after averaging the current configurations,
\[
P(X_a=x,X_b=y)
=\frac{p_R}{2}\mathbf1_{\{x=y\}}
+\frac{1-p_R}{4},
\]
where \(p_R\) is the original source-weighted four-source joining probability at these endpoints. Therefore
\[
\boxed{
\mathcal W_\infty(X_a,X_b;a,b)
=|a-b|\log_2(1+p_R).
}
\tag{4.1}
\]
The full four-terminal color vector can only increase the cut max-information relative to this two-anchor marginal, by data processing. Thus (4.1) is a rigorous lower contribution to the probabilistic Euclidean price of the source partition.

For the prescribed separated source profiles, \(|a-b|\asymp R\) on the chosen cross-pair support. By (3.3), a positive order-\(R\) lower bound on the source-averaged stochastic wire price is equivalent to a positive lower bound on the original joining probability, and hence to the desired Binder deficit after retaining the already-paid Wick normalization fraction.

This construction retains the exact current law and all source normalizers. It does not condition on a favorable FK record. The source-component target-set decoder in [rooted-target-set-decoder.md](rooted-target-set-decoder.md) supplies an exact binary coefficient for the same conditional joining event, with zero nuisance terminals. The probabilistic price supplies the complementary amplitude-sensitive geometric quantity.

## 5. Why this is not yet a proof

The original tensor price is invariant under arbitrary local invertible transformations and therefore assigns the same full wire price to every nonzero two-terminal matrix \(P_p\), \(p>0\). The new \(\mathcal W_\infty\) deliberately restricts to normalized classical probability laws and local stochastic maps; it is not a spectral point on the full algebraic tensor semiring. The shifted-crossing theorem and CAT(0) extension do not automatically transfer to it. The positive-crossing obstruction is a warning that a probability-preserving crossing decomposition may not retain the algebraic rank saving.

The precise new target is now:
\[
\boxed{
\limsup_{R\to\infty}
\frac1R\,
\mathbb E_{\rm src}\,
\mathcal W_\infty(X_a,X_b;a,b)>0.
}
\tag{5.1}
\]
By (4.1)--(3.3), this is equivalent, up to fixed geometric constants, to the original non-Gaussian joining-probability target. A useful tensor-theoretic advance would be a lower bound on this normalized stochastic price from a positive, normalization-preserving crossing factorization of the source partition kernel. No such crossing inequality is proved here.

## Verification

The deterministic-partition identity (2.1) follows by counting the independent block labels crossing each hyperplane. The noisy-wire formula (3.1) is a direct four-entry calculation. The Ising relation (4.1) follows by conditioning on whether the two source components are joined. These are exact finite probability identities; no critical exponent or numerical input is used.
