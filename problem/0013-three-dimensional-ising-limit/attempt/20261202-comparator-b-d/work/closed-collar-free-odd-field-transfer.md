# Free native transfer for the actual cap field

The [wired depth envelope](closed-collar-native-odd-depth-envelope.md) treats all odd cap signs as pinned. The actual endpoints can instead be bounded at their finite field strength using the **free** native kernel on the same label set. The opposite contacts are combined into one field at each odd site before taking absolute values.

## Finite-field bound with the actual label weights

Condition on the odd label set \(A\) and the full even spin configuration \(u\). The remaining odd model has native ferromagnetic interactions on \(A\), with fields \(h_v(u)=\sum_x a_{xv}u_x\). For an oriented row star this is \(a(u_{v-e}-u_{v+e})\), with a zero value at a site of the wrong label. Reversing all contrasts sends \(h\) to \(-h\), while \(Z_A(h)=Z_A(-h)\) makes the marginal of \((A,u)\) exactly the same at the two endpoints. Write \(G_A^0(y,v)=\langle V_y V_v\rangle_{A,0}\) for the free native kernel, and \(m_{A,h}(y)\) for the odd spin mean.

For any two signed fields \(h,h'\) on this domain,
\[
 |m_{A,h}(y)-m_{A,h'}(y)|
 \le 2\sum_{v\in A} \tanh\!\big(|h_v-h'_v|/2\big)\,G_A^0(y,v).
\]
To prove this, replace the field at one site at a time and let \(b\) be the half difference of its two values. In the one-site replacement, the midpoint field can have either sign at any site. [Ding–Song–Sun, Theorem 1.1](https://arxiv.org/pdf/2107.09243#page=2) bounds the two spin means' difference by the difference for fields \(\pm |b|{\bf1}_v\) centered at zero. Zero-field spin-flip symmetry and \(e^{bV_v}=\cosh b+V_v\sinh b\) evaluate that difference as \(2\tanh |b|\,G_A^0(y,v)\). Telescoping gives the claim, without a small-field restriction.

Set \(h'=-h\) and divide by two. For \(G=\sum_y g_y V_y\), the difference between opposite endpoints tested against an even-window product \(FG\) therefore satisfies
\[
 |\langle FG\rangle_+-\langle FG\rangle_-|
 \le 2\,\mathbb E_{\mathrm{actual}}\!\left[
    |F|\sum_{y\in A}|g_y|\min\left\{
         \phi_A^{W(A)}(y\leftrightarrow W(A)),
         \sum_{v\in A}\tanh|h_v(u)|\,G_A^0(y,v)
    \right\}\right].
\]
One may take \(W(A)\) to contain just the nonzero field sites for each fixed \(u\), by pinning them at their common extreme signs to bound the conditional response. Both bounds are conditional, so the minimum is taken before averaging. A vanishing local difference \(u_{v-e}-u_{v+e}\) has exactly zero cost in the free-kernel term, even with large nearby cluster masses. Neither free probabilities on a separately sampled reference label geometry nor a new even-spin marginal have been inserted.

## Why the signed gain needs a different estimate

The exact signed kernel before taking absolute values is \(\int_0^1\operatorname{Cov}_{A,th}(V_y,V_v)\,dt\), multiplied by \(h_v\). A pointwise zero-field upper bound on this covariance does not imply a bound obtained by inserting the zero-field kernel into a signed contraction. Even positive-semidefinite domination of the covariance matrix by its zero-field value fails. On a graph of two spins with coupling \(J\) and opposite fields \(b,-b\), set \(r=e^{2J}\) and \(c=\cosh(2b)\). Directly summing the four weights gives
\[
   \operatorname{Var}_{(b,-b)}(V_1-V_2)
      = 4\,\frac{r c+1}{(r+c)^2}.
\]
Its derivative in \(c\) at \(c=1\) is positive whenever \(r>2\). Thus even arbitrarily small opposite fields can *increase* a tangential-difference variance. This rules out a uniform signed quadratic-form upgrade, not the use of smooth windows in the critical cap. A Ward gain still needs spatial control of differences of the actual kernel or cancellation in its joint average with \(u\); the new bound applies to the part for which the measured finite-field cost is already small.
