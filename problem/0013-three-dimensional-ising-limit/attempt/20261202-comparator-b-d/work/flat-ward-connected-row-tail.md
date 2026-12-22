# Exponential row tail with the external attachment retained

The [exact support cuts](flat-ward-current-cut-indicators.md) give a way to combine exponential row-length suppression with the two external attachment factors. The bare high-temperature loop flip does not preserve the connection restrictions. Here the gain comes instead from positive association of the **total support conditional on its odd edges**.

## Conditional support law

Write \(S=P\triangle Y\) as in the cut formula and use the original total-current law under \((S,\varnothing)\) in a finite zero-field cylinder. Let \(\omega=\{e:m_e\ {\rm odd}\}\) and \(E_m=\{e:m_e>0\}\). For fixed \(m\) with boundary \(S\), the number of colorings of the edge copies with first source set \(S\) is
\[
 2^{\sum_e(m_e-\mathbf1_{e\in E_m})}\,
 2^{|E_m|-|V|+k(E_m)}
 =2^{\sum_e m_e-|V|+k(E_m)} .
\]
The cycle-space dimension gives the second factor, and the parity assignment is feasible. Hence \(m\) has weight proportional to
\[
 {\bf1}_{\partial m=S}\,
 2^{k(E_m)-|V|}\prod_e\frac{(2\beta_c)^{m_e}}{m_e!}.
\]
After summing over multiplicities at fixed \(\omega\), its even-occupied edges \(B=E_m\setminus\omega\) have weight
\[
 ( \cosh(2\beta_c)-1 )^{|B|}2^{k(B\cup\omega)}
 \qquad
 (B\subseteq E\setminus\omega).
\]
This is a ferromagnetic random-cluster law of parameter \(q=2\) with the edges in \(\omega\) wired. It obeys FKG in \(B\). Each optional edge, given all the others, has opening probability at least \(p_*=(\cosh(2\beta_c)-1)/(\cosh(2\beta_c)+1)>0\): adding it loses at most a factor of \(2\) from the component weight.

## A cut cannot contain an odd intersection with any supported cycle

Each individual parity query for \(D_s\) at length \(j\) is either \(L(I)\) or \(L(I)\cup B(I)\), or the corresponding set for \(I+1\); \(B(I)\) here is the cache notation for the queried transverse edges, not the optional support set above. For each such query \(A\), use the \(j\) edge-disjoint rectangles of six edges in the transfer-normal and second transverse directions from the [cache geometry](https://github.com/TheorySwampland/ising-model-cache/blob/ffdcccef1a920c6e3e42d9a59c5de787bc7a81a8/research/critical-3d-ising-stress-renormalization/work/transverse-fold-drift.md). Each rectangle crosses exactly one queried future edge and none of the queried transverse edges. Take nonwrapping segments with distinct anchors and a cylinder wide enough to keep these loops distinct. If \(A\) is an exact cut on the support, **none** of the \(j\) cycles can be fully supported. Call this necessary decreasing event \(\mathcal D_A\).

Uniformly in \(\omega\), the probability of \(\mathcal D_A\) is at most \((1-p_*^6)^j\): before inspecting one rectangle, condition on the outcomes of the earlier ones. They use disjoint edges, and conditional on any configuration outside the current rectangle, opening every optional edge in it has probability at least \(p_*^6\). Forced edges are already open. Let \(V_s\) be the local endpoints and the vertices touched by all four queries. The event \(\mathcal T=\{y_1\leftrightarrow V_s\}\) is increasing in support. Therefore conditional FKG gives
\[
 \mathbb P(\mathcal D_A\cap\mathcal T\mid\omega)
 \le (1-p_*^6)^j\,\mathbb P(\mathcal T\mid\omega).
\]
The bound survives averaging over \(\omega\). Again, the rectangle is used as a necessary support test, not as a flip on a graph already restricted by connectivity.

In the exact two-law difference for this character, the integrand vanishes outside \(\{A\text{ is a cut}\}\cap\mathcal T\). On connected totals this follows because the cut separates \(y_1,y_2\) and any connecting path must hit a queried edge. On disconnected totals the component of \(y_1\) must contain another source from \(P\), since every total-current component has even charge. The integrand has magnitude at most \(2\). Switching \(y_1\) to each possible attachment \(v\in V_s\) and then pairing the remaining four spins yields
\[
\begin{split}
 |G_S\,\mathbb E^{S,\varnothing}D_s-
       G_PG_Y\,\mathbb E^{P,Y}D_s|
 &\le C(1-p_*^6)^j
     \sum_{v\in V_s}G_{y_1v}G_{S\triangle\{y_1,v\}}\\
 &\le C(1-p_*^6)^j
 \sum_{v\in V_s}G_{y_1v}
               \sum_{w\in P\cup\{v\}}G_{y_2w}.
\end{split}
\]
The alternate unconditioned expectation of \(D_s\) is zero by the local midpoint reflection, but the inequality was proved for the actual difference, retaining both attachment factors. It does not require assuming a Gaussian scaling law. For fixed \(j\) all estimates pass along the free transfer-direction exhaustion.

## Consequence for the native row-current test

With two fixed smooth volume probes normalized by \(A_R^2=R^3\chi_R\), the summed external factors at any pair of bounded-physical-coordinate anchors cost at most \(C\chi_R/R^3\), by the usual susceptibility row-sum estimate (or with a polynomial bound sufficient for the truncation). The number of query vertices per row anchor is \(O(j)\). For cross-sectional area \(O(R^2)\), multiplying by \(a^{-1}=R\) bounds the Ward-normalized one-step tail at length \(j\) by \(C\chi_R\,j(1-p_*^6)^j\). A polynomial coefficient envelope and even \(O(R)\) cut steps change only the polynomial prefactor. Thus truncating at \(j=K\log R\) makes the omitted **connection-sensitive** drift tend to zero, with any prescribed polynomial accuracy for sufficiently large fixed \(K\).

This is a long-row reduction, not a smallness estimate for the short rows, including \(j=1\). Their signed cancellation and the current amplitude at one cut remain separate obligations.
