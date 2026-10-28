# Fourteenth continuation: exact pole-free coefficient detector and rank boundary

Date: 2026-10-28. The original universal signed dressed-entropy identity remains open.

## A pole-free detector

The preceding Newton identity gives, at every transverse coefficient,
\[
I_N(x)=(1-x)\sum_{\ell=0}^{N}\frac{B_\ell(x)}{(x;x)_{N-\ell}},
\qquad B_\ell\in\mathbb Z[x],\quad [B_\ell]_{H<\ell}=0.
\]
Here the complete source, physical relation \(q=xuv/p\), and SU subtraction have already been assembled. For \(0\le J<N\), let
\[
R_{N,J}=\sum_{\ell=J}^{N-1}\frac{B_\ell}{D_{N-\ell}}+(1-x)B_N,
\qquad D_m=\prod_{j=2}^m(1-x^j).
\]
The exact polynomial numerator \(Q_{N,J}=D_{N-J}R_{N,J}\) is therefore a *pole-free coefficient detector* of the residual signed array. At a fixed original transverse coefficient of cost \(h\), the sum has only \(J\le\ell\le\min(N,h)\). Thus all residue cancellation among distinct scalar roots is performed before the numerator is formed. This observation is algebraic and does not give a lower bound.

## A useful non-cancellation criterion

For any \(N\), any scalar charge \(a\), and any fixed transverse monomial \(m\), set
\[
r_{N,J}(a,m)=[x^a m]R_{N,J},\quad
q_{N,J}(a,m)=[x^a m]Q_{N,J}.
\]
Then the convolution identity
\[
q_{N,J}(a,m)=\sum_{d=0}^{\deg D_{N-J}}
[x^d]D_{N-J}\,r_{N,J}(a-d,m)
\]
is exact. For any interval \(A\) containing all the shifted scalar charges \(a-d\) appearing here,
\[
\max_{b\in A}|r_{N,J}(b,m)|
\ge \frac{|q_{N,J}(a,m)|}{\|D_{N-J}\|_1}
\ge\frac{|q_{N,J}(a,m)|}{2^{N-J-1}}
\quad(N-J\ge2).
\]
Here \(\|D_m\|_1\le2^{m-1}\); equality is not required and is not generally valid because subset exponents can coincide and cancel. This normalization correction is recorded in the fifteenth continuation; the safe transfer bound is unchanged.

The denominator cost is only \(O(N)\), not \(O(N^2)\). Thus an actual exponentially large coefficient of the *fully assembled polynomial* \(Q_{N,J}\) would transfer its \(N^2\)-rate to some coefficient of the original residual, **provided the full scalar shift interval fits the prescribed local window**.

This last qualification is decisive: \(\deg D_{N-J}=\Theta(N^2)\) for \(J=o(N)\), so the displayed detector is not local in scalar charge and does not itself prove the prescribed shrinking-window lower bound. A new localized detector \(Q\) with \(o(N^2)\) scalar shift width, or a proven concentration theorem for the convolution, is required. The finite charge-stencil theorem of batch eleven does not remove this issue automatically.

## Rank-boundary localization

At a fixed transverse degree \(h\), \(B_\ell=0\) for \(\ell>h\). Hence for \(h<N\),
\[
I_N\big|_{H=h}=(1-x)\sum_{\ell=0}^{h}\frac{B_\ell\big|_{H=h}}{(x;x)_{N-\ell}}.
\]
This gives a finite, exact rank-boundary formula without exchanging the full transverse series with \(N\to\infty\). In the target regime \(h\asymp N^2\), however, the full \(\ell\le N\) range remains, so the formula does not establish a low-rank approximation. The next target is a genuinely signed estimate for the \(J\asymp N\) sector sum or a local scalar detector; neither follows from absolute summation.

## Status

This batch identifies the exact polynomial detector and proves its coefficient transfer inequality, but also identifies the macroscopic scalar-shift obstruction. It does not claim a new signed coefficient lower rate, a contributing physical saddle, or the gravitational equality. The earlier entropy-invariance theorem for \(J=o(N)\) is retained unchanged. No numerical examples or independent rechecks were undertaken.
