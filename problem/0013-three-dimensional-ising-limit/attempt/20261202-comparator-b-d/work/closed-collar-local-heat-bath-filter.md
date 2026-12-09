# A support-bounded heat-bath filter for the native collar score

A different way to reduce noise is to replace the **local linear** collar score by a new score rather than project the exact likelihood. Alternating conditional expectations give an explicit bounded-support filter that preserves every buffered original-law pairing exactly. A degree-\(m\) filter removes heat-bath modes with relaxation scale much shorter than \(m^2\), without a spectral-gap assumption.

## One native cycle and exact preservation of the probes

In the zero-field nearest-neighbor law at \(\beta_c\), let \(P_E\) and \(P_O\) be the conditional expectation operators that integrate out the even and odd spins, respectively. Work in a finite free host, then exhaust at fixed support. In each update color the spins are independent conditional on the other color, with means \(\tanh(\beta_c\sum_{y\sim x}\sigma_y)\). Each \(P\) is an orthogonal projection in the original \(L^2\). For a local function \(f\), its update uses only spins within distance one of its support. It is identical to integrating out just the sites of that color within the current support, conditional on all other spins. In particular, for **any** bounded observable \(Q\) depending only on spins outside the current support,
\[
 \langle Q,P_E f\rangle=\langle Q,f\rangle,\qquad
 \langle Q,P_O f\rangle=\langle Q,f\rangle.
\]
This equality uses the restricted update, which leaves \(Q\) fixed; the global color update need not leave \(Q\) fixed.

Set \(H=P_E P_O P_E\). It is self-adjoint, \(0\le H\le I\) since \(\langle f,Hf\rangle=\|P_OP_E f\|_2^2\), and \(H1=1\). If \(S_R\) is a centered local collar score and \(Q\) has support at distance \(b_R\) from it, then \(H^jS_R\) is supported in the \(3j\)-neighborhood and has the same pairing with \(Q\) for \(3j<b_R\). This includes the full signed mixed tests and the same-side null tests; it does not require replacing a measured spin by its conditional mean in the test. All operations use the original interaction, not a pair truncation after decimation.

## Accelerating suppression at the same spatial range

For \(0\le\lambda\le1\) write \(\cos\vartheta=2\lambda-1\), and use
\[
 p_m(\lambda)=\left[\frac{\sin(m\vartheta/2)}
                              {m\sin(\vartheta/2)}\right]^2,
 \qquad p_m(1)=1 .
\]
By expanding the squared geometric sum this is a degree-\((m-1)\) polynomial in \(\lambda\); also
\[
 0\le p_m(\lambda)\le\min\{1,[m^2(1-\lambda)]^{-1}\}.
\]
Thus \(S_{R,m}=p_m(H)S_R\) is an explicit local candidate, supported in the \(3(m-1)\)-neighborhood. For \(3(m-1)<b_R\), it has *exactly* the original pairings, since its polynomial coefficients sum to one. It is centered and has no larger \(L^2\) norm. One may average the \(E,O,E\) and \(O,E,O\) versions to recover one-step translation covariance with the same range and norm bound.

If \(\nu_R\) is the spectral measure of \(S_R\) for \(H\), including its unnormalized mass \(\|S_R\|_2^2\), then for any \(u>0\)
\[
 \|S_{R,m}\|_2^2 \le \nu_R([1-u,1])
      +\frac{\|S_R\|_2^2}{m^4u^2},\qquad
 \langle S_{R,m},(I-H) S_{R,m}\rangle \le m^{-2}\|S_R\|_2^2 .
\]
Using a fixed positive power of \(p_m\) gives any fixed power of suppression on the fast sector while increasing the support only by that fixed factor. Plain \(H^m\) gives the analogous cutoff only at \(1-\lambda\) of order \(1/m\); the polynomial reaches order \(1/m^2\) with the same spatial enlargement. The finite-host inequalities pass to the infinite law because any fixed polynomial and all the tests depend on a finite set.

Apply this to the bounded-range [trace-free collar score](compact-trace-free-ward-flux.md). One may take \(m\to\infty\) with \(m=o(R)\) while keeping a fixed macroscopic buffer and adding vanishing physical support. Unlike masking or noising the raw rewire, this construction starts with an already local insertion and changes neither its magnetic contact normalization nor its signed residual on those tests. It therefore preserves any actual Ward estimate for that insertion, but cannot supply a missing pairing or fix a wrong one. For a variance result it remains to control the near-one spectral mass of the **original score** under this native conditional-expectation cycle. No mixing time or positive rate on that mass is assumed here.
