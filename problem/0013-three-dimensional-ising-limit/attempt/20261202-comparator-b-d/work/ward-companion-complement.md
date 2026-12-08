# The opposite-side companion is a conditional two-point function

In the [centered bridge sum](centered-ward-bridge-weights.md), the positive excess $c-1$ comes from an even companion that would reconnect the two magnetic sides. After one side is exposed, this part of the directional response is an ordinary ferromagnetic two-point function on its complement. In particular, a lobe with a single attachment can be removed from this signed test by matching a two-point function, regardless of the rest of the magnetic geometry.

## The conditional complement

Use the original finite free doubled-current law with sources $(yz,\varnothing)$ and set $c=\cosh(2\beta_c)$. Condition on the odd support $\omega$. Fix an odd queried bridge $e=uv$ with the shear anchor at $u$. If $e$ does not separate $y,z$ in $\omega$, its bridge contribution is zero. Otherwise choose a deterministic odd magnetic path. In the graph with $e$ deleted its two path pieces attach $y,z$ to the distinct endpoints, in one order or the other. Consequently the actual bridge event $\mathcal B_e$ is precisely $u\not\leftrightarrow v$ after deleting $e$.

On this event expose $U=C(u)$ in the support with $e$ deleted. The exterior on $K=V\setminus U$ has exactly the FK law with the remaining odd edges forced and optional opening parameter $p=1-c^{-1}$. To see this, in the graph with $e$ deleted the cluster event only requires connectivity inside $U$ and closure of all edges across its boundary. The cluster weight and the edge weights then factor across $U,K$. Restoring the forced $e$ joins two distinct components and multiplies the weight by the same $1/2$ for every configuration with this $U$; it does not tilt $K$. This argument also works with the interior support of $U$ exposed. In particular it neither resamples the magnetic sources nor assumes the entire bridge-conditioned even-support law is FK.

If the transverse neighbor $w$ is outside $U$, its companion $uw$ is closed and even. The excess in the centered bridge sum is $c-1$ exactly when $w\leftrightarrow v$ in $K$, and zero otherwise. After collapsing the forced odd components in $K$, use bars for the resulting labels and write $G_K$ for the zero-field spin pair on the quotient multigraph. The couplings on optional edges are $J=\tfrac12\log c$, so $\tanh J=(c-1)/(c+1)=\tanh^2\beta_c$. Thus the contribution of all outside transverse companions of $e$, with signs $s_j\in\{1,-1\}$, is exactly
$
 (c-1)\sum_j s_j\,\mathbf1_{\{w_j\notin U\}}G_K(\bar v,\overline{w_j})
$
conditional on $\omega,\mathcal B_e,U$, before multiplying by the oriented sign of $e$. A neighbor inside $U$ belongs to a different term; the displayed equality makes no estimate of that term.

## Exact cancellation through one exterior port

Suppose the two transverse neighbors are outside $U$, and their quotient labels are in a subgraph $L$ of $K$ that meets the rest only at $t$, with $\bar v$ in the rest. This includes distinct lobes with the same attachment $t$, by taking their union. Then
$
 G_K(\bar v,\bar w_+)-G_K(\bar v,\bar w_-)
 =G_{K\setminus(L\setminus\{t\})}(\bar v,t)
  \bigl[G_L(t,\bar w_+)-G_L(t,\bar w_-)\bigr].
$
Indeed, the two spin systems are independent conditional on $\sigma_t$; spin-flip symmetry gives each zero-field half the same partition function at $\sigma_t=+1$ and $-1$. This also covers an optional graph with parallel edges and deterministic identifications made before choosing $L$.

Hence a port-fixing reflection of the actual identified lobe cancels its directional contribution **without reflecting or balancing the remote magnetic geometry**. Equality of the two local port correlations is sufficient. In particular the result distinguishes local cancellation from an unconditional reflection that would move the original magnetic windows.

## A path budget on the remaining exterior

There is a complementary absolute estimate when the outside target has a distinct quotient label. For quotient vertices $a\ne b$,
$
 G_K(a,b)\le \min\left(1,\sum_{\gamma:a\to b\ \mathrm{simple}}q^{|\gamma|}\right),
 \qquad q=\tanh^2\beta_c .
$
Here paths specify the individual optional edges if there are parallel edges, and links within a forced component have already been collapsed. In the high-temperature expansion delete a deterministically selected simple path from each odd subgraph with boundary $\{a,b\}$. For a specified path the remaining graph is even and avoids that path. Its summed weight is at most the full even partition sum, proving the bound. A disconnected quotient gives zero and coincident labels have pair value one. For a one-port contribution the same bound can be used separately for the local imbalance and the transmission $G(\bar v,t)$. It costs $q$ rather than the upper FK opening probability $p$ for an optional step. High-degree forced quotient vertices still require an actual path count. For example, if the first $m$ steps must cross only singleton forced components (degree at most six) before reaching the target or a nonsingleton component, the usual path deletion bound applies to those prefixes. For a fixed prefix ending at $a'$, the residual partition-function ratio is a pair correlation from $a'$ to the target on the graph with the prefix removed, at most one. Summing prefixes gives $6q(5q)^{m-1}$ for $m\ge1$. This bound is in optional steps and does not charge displacement within large odd components.

All these comparisons are made at the original weight $\mathbb P(\mathcal B_e,d\omega,dU)$. Thus the cancellation on matched single-port lobes is exact in the original signed response, and the path bound pays only the original bridge-weighted unmatched piece. The next needed estimate is the original-law weight of outside neighbors connected through unmatched multiport lobes or directly to the opposite forced side, together with the signed same-side companion terms. The argument is uniform before free exhaustion, but does not supply a vanishing bound on those residuals.
