# Native reflected-plaquette sign test after linear plane subtraction

For the [signed plaquette shear](compact-symmetric-shear.md), diagonal reflection gives a conditional-square lower bound in the original Ising measure. The useful part is **the variance of the conditional covariance**, not its mean squared: when the microscopic plane predicts a magnetic probe linearly, the latter is exactly the Wick term. An explicit error bound quantifies how accurately the plane must be predicted before the conditional variance can pay a signed connected response.

## Exact finite-volume test

Use a finite free cubic-lattice domain invariant under reflection \(\theta\) interchanging the \(i,q\) coordinates through \(x_i=x_q\) (with integer shifts of the origin allowed). The separating plane consists of the fixed lattice sites. For a plaquette on its diagonal, label \(A,D\) as fixed sites and \(B,C=\theta B\) on opposite sides. No nearest-neighbor edge jumps between the two open half domains, since the difference of the two coordinates changes by at most one per edge. Therefore, conditional on the entire plane configuration \(\eta\), the two half domains are independent and reflected copies of one another, with the original Gibbs couplings. The following estimates are exact for the critical finite free law, without an assertion about conditional independence in an infinite-volume disintegration.

Let \(Y\) be any real finite magnetic linear combination on the \(B\)-side, away from the plaquette if desired. Write
\[
 b=\mathbb E[\sigma_B\mid\eta],\quad m=\mathbb E[Y\mid\eta],\quad
 c=\operatorname{Cov}(\sigma_B,Y\mid\eta),\quad d=\sigma_A\sigma_D,\quad
 S=\sigma_B\sigma_C-\sigma_A\sigma_D.
\]
For a linear plane function \(\ell\), let \(Y_\ell=Y-\ell,\ r=m-\ell\). Reflection fixes \(\ell\). Conditional independence gives
\[
 \mathbb E[S Y_\ell\,\theta Y_\ell\mid\eta]
       =(c+br)^2-dr^2.
 \tag{1}
\]
Indeed the crossing diagonal inserts the same conditional mixed two-spin expectation on each side, while the other diagonal is a fixed plane factor. In particular with the full nonlinear predictor \(\ell=m\) the right side is \(c^2\). Its average is at least \((\mathbb E c)^2=(\mathbb E[\sigma_B Y]-\mathbb E[\sigma_C Y])^2\). This follows directly from the original two-point function but is not yet an estimate for the connected shear.

## Subtracting Wick exactly identifies the fluctuation

Choose \(\ell\) as the \(L^2\) orthogonal projection of \(Y\) onto the linear span of all plane spins. Thus \(\varepsilon=\|m-\ell\|_2^2\) measures precisely the nonlinear part of prediction, and \(Y_\ell\) is still a finite linear magnetic test. The desired four-cumulant difference is
\[
 {\cal L}
   =\kappa_4(\sigma_B,\sigma_C,Y_\ell,\theta Y_\ell)
       -\kappa_4(\sigma_A,\sigma_D,Y_\ell,\theta Y_\ell).
\]
The covariance of \(S\) with \(Y_\ell\theta Y_\ell\) subtracts
\(\mathbb E[b^2-d]\,\mathbb E r^2\) from the expectation in (1). The remaining cross-Wick terms of the in-plane diagonal vanish by orthogonality against \(\sigma_A,\sigma_D\). For the crossing diagonal they are \(u^2+v^2\), where \(v=\mathbb E[br]\) and \(u=\mathbb E c+v\). Hence, on the original weights,
\[
 {\cal L}
 =\operatorname{Var}(c)
  +2\mathbb E[(c-\mathbb E c)br]
  +\operatorname{Cov}(b^2-d,r^2)
  -2(\mathbb E br)^2 .
 \tag{2}
\]
This takes no sign premise on either individual four-cumulant. It retains any finite-boundary asymmetry between the two diagonal two-point functions: if they are equal, as in a box symmetric about the plaquette or the homogeneous cubic law, the mean of \(b^2-d\) is simply zero.

Since \(|b|\le1, |d|\le1\), one obtains the one-sided estimate
\[
 \boxed{\quad {\cal L}\ge \operatorname{Var}(c)
     -2\sqrt{\operatorname{Var}(c)\,\varepsilon}-6\varepsilon
     \ \ge\ \tfrac12\operatorname{Var}(c)-8\varepsilon. \quad}
\]
In a diagonal-balanced box the coefficient \(6\) can be replaced by \(4\), using that the covariance term is then an ordinary expectation. In the linear-prediction case \(\varepsilon=0\), the signed connected diagonal response is exactly \(\operatorname{Var}(c)\). Consequently proving a large **mean** boundary-to-bulk conditional covariance does not pay this sign test: Jensen's entire mean-square gain can be canceled by Wick.

For a nonnegative weight on any collection of plaquettes on the same reflection plane, use the *same* projected magnetic test at every plaquette. Before any asymptotic limit, (2) gives the summed lower bound \(\tfrac12\sum_\square w_\square\operatorname{Var}(c_\square)-8\varepsilon\sum_\square w_\square\). Thus a sufficient quantitative comparison is a lower bound on the averaged boundary fluctuations that dominates the quadratic prediction error, at the actual normalization and with the plane projection kept in the readout. No independence between different plaquettes is needed.

## What is left to certify

This is a signed estimate for a native linear test, not a conditional change of measure, but that test includes the microscopic plane component \(\ell\). Consequently it is not already the two separated buffered probes of the compact Ward test or a separated non-Gaussian witness. To use it there one must control the effect of removing the plane subtraction or construct a compatible fixed physical projection. The original-model estimate \(\operatorname{Var}(c_\square)\) versus the best linear prediction error at the relevant scale is also unproved. Without it, neither the conditional-square trick nor the fact that the diagonals have equal original weights establishes the desired sign.
