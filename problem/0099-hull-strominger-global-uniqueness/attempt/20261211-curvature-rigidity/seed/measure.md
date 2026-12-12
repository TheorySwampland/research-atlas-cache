# A positive matrix convolution obstruction

## Statement

Use complex three-dimensional frequency space \(V=\mathbb C^3\) with its usual real addition. Write \(P_p=pp^\dagger/|p|^2\) for \(p\ne0\), \(s(p,q)=1-\operatorname{tr}(P_pP_q)\) and
\[
 Q(p,q)=*_I(P_p\wedge P_q).
\]
Here matrices are identified with real \((1,1)\)-forms in the column convention, and \(*_I\) uses the Euclidean Kähler metric. The matrix \(Q\) is positive semidefinite of trace \(s(p,q)\), supported on the orthogonal complement of \(p,q\). This follows by taking \(p\) along the first coordinate axis and \(q\) in the first two-plane. In particular \(Q=0\) for complex-parallel inputs, including opposite frequencies.

Let \(M\) be a finite even positive semidefinite matrix-valued measure on \(V\setminus\{0\}\). Its trace measure is \(\mu\). Suppose, in the sense of integration against compactly supported continuous test functions away from zero,
\[
 \int \varphi(k)\,dM(k)=
 \iint\varphi(p+q)\,Q(p,q)
       \left(d\mu(p)d\mu(q)+\operatorname{tr}(dM(p)dM(q))\right).
 \tag{1}
\]
Then \(M=0\). There is no restriction to a fixed lattice. This stronger version allows a change of frequency scale before passage to a limit in [the torus application](spectrum.md).

## Angular mass

Write \(dM(p)=J(p)d\mu(p)\), with \(J(p)\ge0,\ \operatorname{tr}J(p)=1\) almost everywhere. These statements follow from scalar Radon–Nikodym applied to the entries and positivity on a countable dense set of vectors. Thus \(0\le\operatorname{tr}(J(p)J(q))\le1\). Assume \(\mu\ne0\). Taking traces gives
\[
 d\mu(k)=\int_{p+q=k}
 s(p,q)\bigl(1+\operatorname{tr}(J(p)J(q))\bigr)\,d\mu(p)d\mu(q)
 \tag{2}
\]
where the right side denotes the pushforward under addition. Both sides extend by zero to the origin, since the kernel vanishes at opposite frequencies.

For \(v\ne0\) put \(F(v)=\int s(v,q)\,d\mu(q)\). Equation (2) implies \(\mu(V)\le 2\int F\,d\mu\). Either there is a support point \(v\ne0\) with \(F(v)>1/2\), or \(F=1/2\) almost everywhere and equality holds. In the latter case
\[
 \operatorname{tr}(J(p)J(q))=1
 \quad\text{for almost every nonparallel pair}.
\]
Hence (2) is precisely the equation with kernel \(2s\) on the entire product up to a null set. In the first case take \(b=1\), in the latter \(b=2\) and any support point \(v\) with \(F(v)=1/2\). In either case
\[
 \mu\ \ge\ (+)_*(b s\,\mu\otimes\mu),\qquad 2b F(v)>1.
 \tag{3}
\]
In particular the support contains two nonparallel points \(v,q_0\) and contains \(p+q\) whenever it contains two nonparallel points \(p,q\), by continuity and positivity of \(s\) on such pairs. Inductively \(k_j=jv+q_0\) belongs to the support for every positive integer \(j\).

## Large translates

Choose a compact symmetric annulus \(A\) away from zero and a small \(\delta>0\) so the finite even scalar measure
\[
 d\nu(q)=2b\,\mathbf1_A(q)(s(v,q)-\delta)_+\,d\mu(q)
\]
has mass strictly greater than one. This is possible by (3). For any fixed \(R>0\), take \(j\) sufficiently large. Uniformly for \(p\) in the ball of radius \(5R+2\sup_A|q|\) about \(k_j\) and \(q\in A\), we have \(s(p,q)\ge(s(v,q)-\delta)_+\). This ball is disjoint from \(A\). For outputs in the ball of radius \(4R\) about \(k_j\), the two disjoint contributions in (3) where either input belongs to \(A\) now give
\[
 \mu\ \ge\ \nu*\mu
 \quad\text{on } B_{4R}(k_j).
 \tag{4}
\]
The factor two here is essential.

Convolve locally with a nonnegative continuous bump supported in \(B_{2R}(0)\) and strictly positive on \(B_{3R/2}(0)\), writing \(u\) for its convolution with \(\mu\). On the closed ball \(\bar B=\overline{B_R(k_j)}\) we have \(u>0\) since \(k_j\) is in the support, and \(u\ge\nu*u\) by (4). Divide by \(u\), integrate over \(B\) against ordinary six-dimensional volume, and restrict the inner integral to \(x-q\in B\). Evenness gives
\[
 \begin{aligned}
 |B|&\ge \int d\nu(q)\int_{B\cap(B+q)}
                \frac{u(x-q)}{u(x)}\,dx\\
 &=\frac12\int d\nu(q)\int_{B\cap(B+q)}
 \left(\frac{u(x-q)}{u(x)}+\frac{u(x)}{u(x-q)}\right)dx\\
 &\ge\int |B\cap(B+q)|\,d\nu(q).
 \end{aligned}
\]
For large \(R\) the volume ratio tends uniformly to one on the compact \(A\), independently of the center \(k_j\). This contradicts \(\nu(V)>1\). Thus (1) has only the zero solution.

## Stability in total variation

Fix \(C<\infty\). Denote by \(\mathcal Q(M)\) the right-hand side of (1). For finite even positive semidefinite matrix measures off zero, there is a constant \(c(C)>0\) such that
\[
 \boxed{\quad
 \|M-\mathcal Q(M)\|_{\rm TV}\ \ge c(C)\,\mu(V)
 \quad\text{if }\mu(V)\le C .\quad}
 \tag{5}
\]
Here total variation uses the nuclear matrix norm, so \(\|M\|_{\rm TV}=\mu(V)\). We do not assume a common modulus of continuity or a common frequency cutoff.

In fact, suppose the relative defect tends to zero along a nonzero sequence \(M_j\). As \(\operatorname{tr}\mathcal Q(M_j)(V)\le2\mu_j(V)^2\), the masses are bounded below by \(1/2-o(1)\). Rescale frequencies by positive scalar dilations to arrange
\[
 \mu_j(\{|p|<1\})\le1/4,\qquad
 \mu_j(\{|p|\le1\})\ge1/4.
\]
This uses a quantile, valid also with atoms, and leaves (1) homogeneous. Take a subsequence converging vaguely as matrix measures on all of \(V\), including the origin, using the uniform bound. The limit has trace mass at least \(1/4\) on the closed unit ball and mass at most \(1/4\) at zero.

Let \(m\) denote the atom at zero of the limiting trace. Whenever \(|p+q|\le t\) but \(\max(|p|,|q|)>Lt\), we have \(s(p,q)\le L^{-2}\), since wedging with one input is unchanged by replacing the other by the sum. Thus
\[
 \mu_j(\bar B_t(0))\le
 2\mu_j(\bar B_{Lt}(0))^2+2C^2/L^2+o_j(1).
\]
Take the limit first for fixed \(L>1\) and continuity radii \(t,Lt\), then \(t\downarrow0\), and then \(L\to\infty\). We get \(m\le2m^2\). Since \(m\le1/4\), this gives \(m=0\).

For a compactly supported test function in (1), the same wedge estimate makes the contribution where either frequency tends to infinity uniformly negligible. The contribution of frequencies near zero is negligible in the limit by \(m=0\) and the upper mass bound. On compact annuli the kernels are continuous and products of vaguely convergent finite measures converge against compactly supported continuous functions, by separated approximation. Therefore the nonzero limit satisfies (1), a contradiction. This proves (5).
