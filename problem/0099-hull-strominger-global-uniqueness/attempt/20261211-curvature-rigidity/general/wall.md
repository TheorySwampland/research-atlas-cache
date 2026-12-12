# A gauge normalization at a wall with locally free factors

## Statement

Consider the sequence in [the lower bound theorem](lower.md). Suppose the limiting class \([\eta]\) admits a filtration
\[
  0=E_0\subset E_1\subset\cdots\subset E_d=E
  \tag{1}
\]
by holomorphic subbundles with locally free, slope-stable quotients of degree zero for \([\eta]\). Then the holomorphic bundle and its metrics can be presented as in (6) below. The holomorphic structures converge smoothly to the direct sum, and the metrics converge in measure to a smooth split HYM metric. The factors can have multiplicities. We use no bound on the bundle metrics or on a spectral gap at the varying polarization.

This is an independent auxiliary lemma. The covering argument in [the lower bound analysis](lower.md) does not require it. We assume (1), the convergence and bounds in (2) below, and the original determinant and HYM conditions. For a merely torsion-free quotient the transition to a smooth direct sum in the proof is unjustified. The conclusion alone does not rule out trace concentration.

Use \(a,m,\epsilon,\omega,g,\rho,f,d\mu,\Psi,\sigma,T,Z\) as there, with sequence indices suppressed. In particular
\[
 \omega\ge c\omega_0,\qquad \int T\,dV_0\le C,\qquad
 \epsilon=am\to0,\qquad
 \omega\to\eta\text{ in measure},\qquad
 \delta=\|\Psi-\Psi_\eta\|_{L^1(dV_0)}\to0 .
 \tag{2}
\]
Here \(\Psi_\eta=f_\eta\eta^2/2\), and \(d\mu_\eta=f_\eta dV_\eta\) is a constant multiple of \(dV_\eta\). Write \(S_g(F)=i\Lambda_g F\), so \(S_g(F)d\mu=iF\wedge\Psi\).

## A smooth split reference

Let \(V=\bigoplus E_j/E_{j-1}\), with split holomorphic structure \(\bar D_0\) and an orthogonal sum \(H\) of degree-zero HYM metrics at \(\eta\), using [Uhlenbeck–Yau](https://doi.org/10.1002/cpa.3160390714) and their [supplement](https://doi.org/10.1002/cpa.3160420505). The determinant is canonically identified with that of \(E\), and the squared norm of the prescribed trivialization is constant by its scalar HYM equation. Normalize this constant to one. Denote the resulting Chern connection by \(D_0\). Let \(G\) be the group of invertible complex \(D_0\)-parallel automorphisms with determinant one, and \(\mathfrak p\) the real space of \(D_0\)-parallel tracefree \(H\)-Hermitian endomorphisms. Use the \(L^2(d\mu_\eta,H,\eta)\) pairing and its projection \(\Pi\) onto \(\mathfrak p\).

Choose a smooth splitting of the filtration with the canonical determinant identification. We can and do write the original holomorphic structure on \(V\) as
\[
 \bar D_b=\bar D_0+b,\qquad
 b\text{ strictly upper block triangular},\qquad \bar D_0^*b=0 .
 \tag{3}
\]
Indeed a unipotent upper triangular change starting on the \(j\)-th superdiagonal preserves the lower superdiagonal numbers. On number \(j\) it adds \(\bar D_0 u\) up to a choice of sign. Solve the corresponding equation for \(\bar D_0^*\bar D_0 u\) orthogonally to its kernel. The right side is orthogonal by integration by parts. Successive changes give (3).

For \(q\in G\) the transformed extension and metric are
\[
 b_q=q b q^{-1},\qquad h_q=(q^{-1})^\dagger h q^{-1}
\]
in \(H\)-unitary frames. Here \(h\) is transported first by the chosen splitting. This is a change of presentation of the same pair. In particular the curvature polynomials and all determinant conditions are unchanged. The transforms \(b_q\) lie in a fixed finite-dimensional space of smooth forms because parallel endomorphisms form a finite-dimensional algebra. Every fixed \(C^j\) norm on them is bounded by \(C_j\|b_q\|_2\). They still satisfy \(\bar D_0^*b_q=0\), and \(\inf_q\|b_q\|_2=0\) by diagonal scaling strictly decreasing the earlier blocks relative to the later ones.

For \(B=b_q\) put
\[
 \mathfrak m(B)=\sum_i[B_{\bar i},B_{\bar i}^{\dagger}],
 \qquad M(B)=\Pi\mathfrak m(B)
 \tag{4}
\]
in unitary frames for \(H,\eta\). The connection for \((\bar D_B,H)\) is \(D_0+B-B^\dagger\). Its mean at \(\eta\) is \(\mathfrak m(B)\), since both differentiated terms vanish after contraction by (3) and its adjoint. There is a uniform estimate
\[
 \|M(B)\|_2\ge c'\|B\|_2^2.
 \tag{5}
\]
In fact the images under \(q\) of the partial sums in \(V\) form a parallel flag. Take their orthogonal successive differences. Each \(B_{\bar i}\) maps a block into the sum of earlier blocks. Let \(A\in\mathfrak p\) have scalar weights decreasing by one on the consecutive blocks, with the same constant subtracted on each to kill the trace. Then \(\langle A,\mathfrak m(B)\rangle\ge\|B\|_2^2\) by the block expansion of (4), and \(\|A\|_2\) is uniformly bounded. If the filtration has one block, \(B=0\).

## Choosing the bundle presentation

We first arrange
\[
 B_n=b_{q_n}\to0\text{ smoothly},\qquad H^{-1}h_{q_n}\to I\text{ in measure}.
 \tag{6}
\]
Choose \(\tau_n\downarrow0\) with \(\delta_n=o(\tau_n^2)\). Minimize
\[
 \int\operatorname{tr}\log\cosh s_q\,d\mu_\eta,\qquad
 s_q=\log(H^{-1}h_q),\qquad q\in G,\quad \|b_q\|_2\le\tau_n .
\]
The constraint set is nonempty and closed in \(G\). For each \(n\), \(h\) before applying \(q\) is bounded above and below by positive multiples of \(H\), with constants allowed to depend on \(n\). The singular values of \(q\) are constant over \(X\). Divergence of \(q\) or \(q^{-1}\) forces the functional to infinity by the extremal eigenvalues and \(\log\cosh x\ge |x|-\log 2\). Thus a minimizer exists.

Write \(B=b_{q_n}\), \(P_0=(\tanh s_{q_n})_0\), where the zero subscript denotes tracefree part, and \(p_0=\Pi P_0\). The derivatives along \(q\mapsto e^{tA}q\), \(A\in\mathfrak p\), of the objective and squared constraint are \(-2\langle A,P_0\rangle\) and \(2\langle A,M(B)\rangle\). The first follows by differentiating the trace of a matrix function with derivative \(x\mapsto(\tanh\log x)/x\) at the positive matrix \(H^{-1}h_q\). The second follows from \(\dot B=[A,B]\). By (5) the constraint is regular even just on these directions if it is active. The multiplier condition gives
\[
  p_0=\lambda M(B),\qquad \lambda\ge0,\qquad
  \lambda=0\ \text{if }\|B\|_2<\tau_n .
 \tag{7}
\]

Apply [the bounded test](gauge-cutoff.md), (2)–(3), to \(h_{q_n}\) versus \(H\) for the common structure \(\bar D_B\). Only the actual metric needs to be HYM in these two identities. With \(D_H^B\) the reference connection, the dissipation is
\[
 \begin{split}
 0\le c'\int|D_H^B P_0|_{g,H}^2d\mu
 &\le D_H=-\int\operatorname{tr}(P_0\,iF_H^B)\wedge\Psi\\
 &=-\langle P_0,\mathfrak m(B)\rangle+O(\delta_n)
 \le C(\tau_n^2+\delta_n).
 \end{split}
 \tag{8}
\]
The error uses the uniform smooth bound of the reference curvature and \(|P_0|\le C\). By \(d\mu\ge c'\,dV_0\), \(|\xi|_0\le\sqrt T\,|\xi|_g\) on one-forms and (2), we get \(\|D_0P_0\|_{1,0}=o(1)\), also using \(D_H^B-D_0=O(\tau_n)\). Thus \(\|P_0-p_0\|_{1,0}=o(1)\). For instance, compactness of fixed \(W^{1,1}\) in \(L^1\) gives only parallel subsequential limits, and \(\Pi\) is continuous there.

Since \(\|\mathfrak m(B)\|_\infty\le C\tau_n^2\), (8) yields
\[
 0\le D_H=-\lambda\|M(B)\|_2^2+o(\tau_n^2).
\]
On the boundary, (5) gives \(\|p_0\|_2=\lambda\|M(B)\|_2=o(1)\). In the interior \(p_0=0\). The pointwise equivalence \(|P_0|\asymp\min(1,|s_{q_n}|)\) for tracefree \(s_{q_n}\) proves (6). No derivative of a limiting singular metric is used.
