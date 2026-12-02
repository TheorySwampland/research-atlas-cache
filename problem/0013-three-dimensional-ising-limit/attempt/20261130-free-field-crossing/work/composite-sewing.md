# Composite GFF sewing and a matching-order mixed tail

## Result

For a three-dimensional generalized-free scalar \(\sigma\) of dimension
\(\delta\), set \(\epsilon=:\!\sigma^2\!:/\sqrt2\), of dimension
\(2\delta\). The mixed product has both a three-particle part and a
one-particle contraction. Keeping the contraction gives two useful,
compatible conclusions:

* At a fixed external descendant cutoff, the trace-leg mixed Gram is
  its central two-point pairing plus a positive correction of rank at
  most two. The whitened correction is \(O(\delta-1/2)\).
* The full local product map on all trace descendants is unbounded.
  Nevertheless, its specified, normalized Laplacian preparation at the
  crossing frame has a uniform \(O(\delta-1/2)\) squared norm and an
  exponential squared-norm tail of the same order.

Thus a prepared-vector tail can be controlled without claiming a
bounded multiplication map on every external state. All the estimates
here concern this explicit GFF family, not unknown Ising correlators.

## Exact particle decomposition

Use the radial one-particle space and coherent kernel
\[
\langle k_x,k_y\rangle
=(1-2x\cdot y+x^2y^2)^{-\delta}.
\]
Let \(f\) denote a polynomial descendant of \(\sigma\) at the origin,
let \(g=k_y\), and put \(G=\|g\|^2\). Wick's theorem gives
\[
\sigma_f\epsilon(y)|0\rangle
=\frac{a^\dagger(f)a^\dagger(g)^2}{\sqrt2}|0\rangle
+\sqrt2\,\ell_y(f)a^\dagger(g)|0\rangle.                 \tag{1}
\]
Here \(\ell_y(f)\) is the local two-point contraction with
\(\sigma(y)\). It is generally different from \(\langle f,k_y\rangle\).
The two terms belong to orthogonal particle sectors, so
\[
\boxed{\|\sigma_f\epsilon(y)|0\rangle\|^2
=G^2\|f\|^2+2G|\langle f,g\rangle|^2+2G|\ell_y(f)|^2.} \tag{2}
\]
The independent six-field Wick sum, with internal contractions within
each normal-ordered composite removed, is
\[
K_{xx'}K_{yy'}^2+2K_{xy'}K_{x'y}K_{yy'}
+2C_{xy}\overline{C_{x'y'}}K_{yy'}.
\]
This also proves (2) for arbitrary finite differential probes.

For \(\delta>1/2\), write \(\mathcal N\) for the trace-descendant
subspace. It is a dilation/rotation subspace, not a conformal submodule.
The three-particle map alone has exact Gram
\[
T_g^\dagger T_g\big|_{\mathcal N}
=G^2I+2G|\Pi_{\mathcal N}g\rangle\langle\Pi_{\mathcal N}g|,
\]
and squared norm \(G^2+2G K_{\mathcal N,\delta}(|y|^2)\).
The last term of (2) is essential for the full local product.

## Exact finite-cutoff Gram

Set \(y=\rho n\), \(0<\rho<1\), and define the finite polynomial
\[
\mathcal K_{\delta,N}(z)=\sum_{j=2}^{N}d_j(\delta)z^j,
\qquad
d_j(\delta)=\frac{(2\delta)_j}{j!}
-\frac{(\delta)_j}{(1/2)_j}.                             \tag{3}
\]
Unlike the infinite kernel, this polynomial is meaningful at \(z>1\).
The trace space through level \(N\) has dimension
\(d_{\mathcal N}(N)=\binom{N+1}{3}\).

The formal identity
\[
|x-y|^{-2\delta}
=\rho^{-2\delta}K_\delta(x,y/\rho^2)
\]
shows that the finite Riesz vector of \(\ell_y\) is the trace
projection of \(\rho^{-2\delta}k_{y/\rho^2}\), truncated before using
this expression. Let that vector be \(h_N\), and let
\(g_N=\Pi_{\mathcal N,\le N}k_y\). Then
\[
a_N:=\|g_N\|^2=\mathcal K_{\delta,N}(\rho^2),\qquad
b_N:=\|h_N\|^2=\rho^{-4\delta}\mathcal K_{\delta,N}(\rho^{-2}),
\]
\[
c_N:=\langle g_N,h_N\rangle
=\rho^{-2\delta}\mathcal K_{\delta,N}(1).                \tag{4}
\]
For \(N\ge2\), in an orthonormal trace basis, the exact mixed Gram is
\[
\boxed{M_N=G^2I+2G\bigl(|g_N\rangle\langle g_N|
                         +|h_N\rangle\langle h_N|\bigr),
\quad G=(1-\rho^2)^{-2\delta}.}                         \tag{5}
\]
Consequently it is injective, and its correction to the central
pairing has rank at most two. Its largest eigenvalue is
\[
G^2+G\left[a_N+b_N+
\sqrt{(a_N-b_N)^2+4c_N^2}\right].                       \tag{6}
\]
All but at most two eigenvalues are exactly \(G^2\). In polynomial
descendant coordinates the central metric is \(G^2 S_{\mathcal N,N}\);
(5) has already whitened \(S_{\mathcal N,N}\).

At \(\delta=1/2+\varepsilon\), differentiation of the two Pochhammer
products in (3) gives
\[
d_j(\tfrac12+\varepsilon)
=\varepsilon(3H_j-2H_{2j})+O(\varepsilon^2).             \tag{7}
\]
Thus \(M_N/G^2=I+O(\varepsilon)\) at every fixed \(N,\rho\).
The constant depends on \(N\): the factor \(\rho^{-2j}\) in \(b_N\)
prevents a uniform exchange of the cutoff and free-limit operations.

This is an exact local, centered configuration. No unproved scalar
prefactor is used to identify it with the earlier antipodal descendant
frame. A conformal change of frame must also transport its differential
probes and pair metric.

## Failure of the unrestricted map

For \(v_k=(P^2)^k|\delta\rangle\),
\[
\ell_y(v_k)=4^k(\delta)_k(\delta-\tfrac12)_k
\rho^{-2\delta-2k},
\]
while the exact trace norm gives
\[
\boxed{\frac{|\ell_y(v_k)|^2}{\|v_k\|^2}
=\frac{(\delta)_k(\delta-\tfrac12)_k}{k!(3/2)_k}
\rho^{-4\delta-4k}.}                                  \tag{8}
\]
For fixed \(\delta>1/2\), the Pochhammer ratio grows or decays only
polynomially, whereas \(\rho^{-4k}\) grows exponentially. Therefore
the full map in (1) is unbounded on \(\mathcal N\). Already this
one-dimensional sequence proves the obstruction.

For fixed \(k\), the leading ratio is
\[
\frac{|\ell_y(v_k)|^2}{\|v_k\|^2}
=\frac{\varepsilon\,\rho^{-2-4k}}{k(2k+1)}
+O(\varepsilon^2).                                    \tag{9}
\]
Smallness in \(\varepsilon\) is therefore consistent with exponential
growth in the external cutoff. It cannot be promoted to a uniform
sewing estimate.

## Exact local damping threshold

Let \(Q_q=q^{D-\delta}\), \(0<q\le1\), act on the first external
leg. The trace Riesz norm of the damped local contraction is
\[
\boxed{\|\ell_y Q_q|_{\mathcal N}\|^2
=\rho^{-4\delta}K_{\mathcal N,\delta}((q/\rho)^2),
\qquad q<\rho.}                                      \tag{10}
\]
This follows coefficient by coefficient from (4). It diverges for
\(q\ge\rho\): at equality the positive coefficients have divergent
sum, and above equality they have exponential growth. In particular,
for fixed \(\delta>1/2\),
\(d_j(\delta)\sim j^{2\delta-1}/\Gamma(2\delta)\), since the
subtracted harmonic term has the smaller power \(j^{\delta-1/2}\).

The three-particle part is bounded for \(q\le1\). Thus the full
damped local map on \(\mathcal N\) is bounded **if and only if**
\(q<\rho\). One explicit bound is
\[
\|\sigma_{Q_q\,\cdot}\epsilon(y)|0\rangle\|_{\rm op}^2
\le G^2q^4+2G\left[
K_{\mathcal N,\delta}(q^2\rho^2)
+\rho^{-4\delta}K_{\mathcal N,\delta}((q/\rho)^2)\right]. \tag{11}
\]
The \(q^4\) uses the lowest trace level, two. The kernel estimate in
[external-null-ladder.md](external-null-ladder.md) makes both bracketed
terms \(O(\varepsilon)\), uniformly for \(1/2\le\delta\le1\) at fixed
\(q<\rho\).

Damping also changes the central metric to
\(G^2 S_{\mathcal N,N}Q_q^2\). Whitening that metric on a finite
cutoff inserts \(Q_q^{-1}\); its norm grows as \(q^{-N}\). Equation
(11) is therefore not a free improvement of the undamped tensor
comparison. The metric cost must remain explicit.

## Exact antipodal mixed defect

The unrestricted obstruction does not prevent control of a specified
preparation. Return to the antipodal crossing coordinates, put
\(x=rn\), \(y=-rn\), \(t=r^2\), and define
\[
\Psi_{\sigma\epsilon}(r)=(2r)^{3\delta}
\sigma(rn)\epsilon(-rn)|0\rangle,
\qquad
\Xi_{\sigma\epsilon}(r)=r^2(2r)^{3\delta}
(\partial^2\sigma)(rn)\epsilon(-rn)|0\rangle.
\]
The odd pair has no vacuum component. With \(\chi=2\delta(2\delta-1)\),
set
\[
G=(1-t)^{-2\delta},\qquad
F=\chi[6+4(2\delta-1)t+\chi t^2](1-t)^{-2\delta-4},
\]
\[
h=\chi t(1+t)^{-2\delta-2},\qquad
c=\chi(2r)^{-2\delta-2}.
\]
These are respectively the coherent norm, Laplacian norm, reflected
cross-overlap, and local contraction. Direct Wick evaluation at the
separated physical points yields
\[
\boxed{\|\Xi_{\sigma\epsilon}(r)\|^2
=t^2(4t)^{3\delta}\left(G^2F+2Gh^2+2Gc^2\right).}        \tag{12}
\]
Here \(P^2k_{rn}\) is an infinite descendant vector. Its local
contraction at \(-rn\) is evaluated from the physical two-point
function (equivalently by an Abel limit), rather than by assuming that
the unbounded functional in (2) extends continuously to its polynomial
expansion. The six-field calculation establishes (12) independently of
that assumption.
In particular,
\[
\boxed{\|\Xi_{\sigma\epsilon}(r)\|^2
=\frac{96t^{7/2}}{(1-t)^7}\varepsilon+O(\varepsilon^2).} \tag{13}
\]
Both the crossed three-particle term and the one-particle term start
at order \(\varepsilon^2\). The latter satisfies the useful exact check
\[
\Pi_{\rm one}\Xi_{\sigma\epsilon}
=\frac{\chi}{4}\Pi_{\rm one}\Psi_{\sigma\epsilon}.
\]
This is also the earlier primary coefficient
\(c_{3\delta}(\delta,0)=\chi/4\).

## Uniform tail at crossing

Choose \(R=1/\sqrt2\). The three positive contributions in (12),
divided by \(\varepsilon=\delta-1/2\), are respectively
\[
\begin{aligned}
A(\delta)&=\delta(\delta^2+\tfrac72\delta+4)2^{9\delta+4},\\
B(\delta)&=\frac{32}{81}\delta^2(\delta-\tfrac12)
 (512/81)^\delta,\\
C(\delta)&=2\delta^2(\delta-\tfrac12)2^{3\delta}.
\end{aligned}
\]
Each is increasing on \([1/2,1]\). Their values at one are
\(69632,8192/6561,8\), so
\[
\boxed{\|\Xi_{\sigma\epsilon}(R)\|^2
\le C_{\rm mix}\varepsilon,
\qquad C_{\rm mix}=69640+\frac{8192}{6561}<69642.}         \tag{14}
\]
The constant is deliberately coarse. The complete prepared vector has
radial covariance
\[
e^{sD}\Xi_{\sigma\epsilon}(r)
=\Xi_{\sigma\epsilon}(e^s r).
\]
Therefore its full intermediate-energy projection satisfies
\[
\boxed{\|(1-P_{\le L})\Xi_{\sigma\epsilon}(r)\|^2
\le (r/R)^{2L}C_{\rm mix}\varepsilon.}                   \tag{15}
\]
At \(r_*=\sqrt2-1\), the ratio squared is \(6-4\sqrt2<7/20\).
Consequently the exact rational estimate at \(L=32\) is
\[
\|(1-P_{\le32})\Xi_{\sigma\epsilon}(r_*)\|^2
<69642(7/20)^{32}\varepsilon
<1.8\times10^{-10}\varepsilon.                         \tag{16}
\]
The estimate remains of the same order as the small external trace
metric; it does not lose a factor \(1/\varepsilon\).

For spin two, the earlier primary-overlap identity reads
\[
c_{3\delta}(\Delta,2)
=\frac{(\Delta-3\delta-2)(\Delta-3\delta+3)}4.
\]
Thus the primary weight of \(\Psi_{\sigma\epsilon}(r_*)\) above
\(3\delta+2+\gamma\), \(\gamma>0\), obeys the explicit GFF bound
\[
\mu_{{\rm prim},2}([3\delta+2+\gamma,\infty))
\le\frac{16C_{\rm mix}\varepsilon}
{\gamma^2(\gamma+5)^2}.                                 \tag{17}
\]
The lowest odd spin-two primary at \(\Delta=3\delta+2\) has zero
coefficient and is retained, including \(7/2\) in the ordinary free
field. Equations (15)–(17) concern this selected GFF preparation;
they are not a tail certificate for every entry of an interacting
mixed crossing matrix.

## Reproduction and next input

[verify_composite_sewing.py](../script/verify_composite_sewing.py)
enumerates the six-field Wick contraction, independently checks a
Bargmann-Fock norm and coordinate derivatives, checks the finite
contraction coefficients and null limits, and proves the stated
algebraic/rational comparisons. Its generated record is
[composite-sewing-verification.json](../output/composite-sewing-verification.json).

The corrected finite crossing witness is in
[mixed-identity-crossing.md](mixed-identity-crossing.md). The missing
interacting input is a bound on its realigned even block and its
whitened tails. The GFF computation supplies a calibration and a
failure mechanism; it does not supply those unknown correlators.
