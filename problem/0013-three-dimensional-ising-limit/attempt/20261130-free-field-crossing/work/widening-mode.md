# The stress curl in the alternating magnetic channel

On a three-dimensional widening section, a local stress tensor provides
a specific state in the spin-even, transversely mirror-odd channel of
the [two-dipole determinant](separator-determinant.md). The ordinary
free scalar calibrates both the state and the leading error. This gives
a fixed-window test that can stay sensitive all the way to the scalar
unitarity bound if the stress normalization is uniformly smaller than the
ordinary free value. Its transfer to the critical lattice requires
control of the transmitted state.

## Four fixed depth windows

Use a scalar with unit two-point function \( |x-y|^{-2\delta} \),
Lebowitz positivity on four positive windows and Euclidean reflection
positivity. For the stress calculation assume a local Ward-normalized
conformal stress tensor. Put the lower packet centers at radius
\(a\) on the four transverse coordinate rays. Their depths below the
plane are \(s/2-a/2\) for profile \(X\) and \(s/2+a/2\) for \(Y\),
where \(0<a<s/2\). Use \(U=v_X^1v_Y^2-v_X^2v_Y^1\) as in the finite
prism. Its point Wick norm is
\[
 M=2[g(s-a)g(s+a)-g(s)^2],\qquad
 g(t)=2[t^{-2\delta}-(t^2+4a^2)^{-\delta}].
 \tag{1}
\]
In the expansion \(U=\sum_\alpha s_\alpha P_\alpha\) each
\(P_\alpha=X_iY_j\) occurs once. Put \(F_X=\sum_i X_i\),
\(F_Y=\sum_i Y_i\) and prescribe the four windows
\((F_X,F_Y,\Theta F_X,\Theta F_Y)\). Write \(W_F\) for their full
three-pairing Wick sum and \(D_F\) for that sum less their actual
four-point function. The four depth supports are disjoint. The aggregate
deficit contains every opposite-sign term in the signed expansion with
coefficient one. Lebowitz positivity applies also to every remaining
term. For any lower-half probe \(B\) with positive reflected norm,
\[
 D_F/W_F\ge (\Pi-M)_+/W_F,\qquad
 \Pi=|\langle U\Theta B\rangle|^2/\langle B\Theta B\rangle .         \tag{2}
\]
This aggregation fixes all four windows before measuring a quartet.

## Ward projection

Use the lower axis point of depth \(s/2\) and put
\(B=\partial_1 T_{23}-\partial_2 T_{13}\). The time index gives a
minus sign under reflection. In the conventions of the
[angular Ward estimate](lattice-angular-response.md),
\(\lambda=C_{\sigma\sigma T}=-3\delta/(8\pi)\),
\(\gamma=\lambda^2/C_T\). Write \(t_{1,2}=s\mp a/2\) and
\(A_i=t_i^2+a^2\). The exact projection is
\[
 \langle B\Theta B\rangle=4C_T s^{-8},\qquad
 \Pi=256\gamma s^8(3a^2)^{1-2\delta}a^6
                  \frac{(t_1t_2-a^2)^2}{(A_1A_2)^5}.               \tag{3}
\]
For the norm, set \(r=(k_1,k_2,s)\) in the stress two-point tensor.
For transverse \(b,d\), after factoring \(C_Ts^{-6}\), its
\((b3,d3)\) entry through quadratic order in \(k\) is
\[
 -\delta_{bd}/2+s^{-2}[(5/2)\delta_{bd}|k|^2+3k_bk_d].
\]
The opposite sign of the two position derivatives cancels the stress
reflection sign. The two curls contract the quadratic terms to
\(10-6=4\). For the numerator put \(P=(x-z)/|x-z|^2\),
\(Q=(y-z)/|y-z|^2\), with \(z\) the reflected probe. The off-diagonal
three-point tensor before taking the curl is
\[
 \lambda\frac{|x-y|^{1-2\delta}}{|x-z||y-z|}
                 (P_b-Q_b)(P_3-Q_3).
\]
Its transverse curl is the same prefactor times
\(-4(P_3-Q_3)(P_1Q_2-P_2Q_1)\). For orthogonal radius vectors of
length \(a\), the absolute transverse wedge is \(a^2/(A_1A_2)\)
and \(|P_3-Q_3|=a|t_1t_2-a^2|/(A_1A_2)\). All eight terms of
\(U\) add with the same sign. This proves (3). These calculations
involve no four-scalar correlator.

## Near the scalar unitarity bound

Put \(\xi=a/s\), \(\epsilon=2\delta-1\) and
\(q=C_{T,\mathrm{free}}/C_T\) with \(C_{T,\mathrm{free}}=3/(32\pi^2)\).
At \(s=1\), (1) gives
\(M=128\delta^2(2\delta+2)\xi^6[1+O(\xi^2)]\) by expanding the
two dipole covariances. Dividing (3) by (1) gives
\[
 \frac{\Pi}{M}=q\,\xi^{-2\epsilon}
                 \frac{3^{1-\epsilon}}{3+\epsilon}
                 L(\xi^2,\epsilon), \qquad L(0,\epsilon)=1 .       \tag{4}
\]
Here \(L\) is real analytic near \((0,0)\). The powers of squared
distances in (1) are analytic after taking out \(\xi^6\). Their
leading coefficient is bounded away from zero. The analytic factor
in (3) is rational in \(\xi^2\) after factoring the indicated power.
For any fixed \(\delta>1/2\) and \(0<C_T<\infty\), the ratio
therefore exceeds one for a sufficiently small fixed aspect ratio.

The ordinary free scalar has \(\epsilon=0,q=1\). With \(s=1\) its
two expansions are
\[
 \begin{split}
 M &=96\xi^6-960\xi^8+6240\xi^{10}+O(\xi^{12}),\\
 \Pi &=96\xi^6-960\xi^8+4440\xi^{10}+O(\xi^{12}).
 \end{split}
\]
Thus a single local descendant captures the entire leading norm
and its first correction. In particular,
\(L(\xi^2,\epsilon)=1-(75/4)\xi^4+O(\epsilon\xi^2+\xi^6)\)
uniformly near this endpoint.

* If \(q\ge 1+\eta\) for fixed \(\eta>0\), choose \(\xi>0\)
  small enough at the endpoint that \((1+\eta)L(\xi^2,0)>1\).
  Continuity then keeps (2) uniformly positive for all sufficiently
  small \(\epsilon\ge0\) at this **one fixed aspect ratio**. Its lower
  bound depends on \(\eta\).
* If \(q\ge1\) and \(\epsilon\downarrow0\), there is still a
  quantitative bound without any strict stress deficit. Let
  \(m=\epsilon\log(1/\epsilon)\) and choose \(\xi^4=m/100\).
  From (4), \(\log(\Pi/M)\ge (1/2-75/400)m+o(m)\).
  The four prescribed sums satisfy \(W_F\le C s^{-4\delta}
  \xi^{-4\delta}\), since their minimal pair distance is at least
  \(a\). Hence \(D_F/W_F\ge c\,m\xi^{6+4\delta}\ge c' m^3\).
  The last inequality uses \(m^{\epsilon/2}\to1\).
* With \(\delta=13/25\), \(q=1\) and \(a/s=1/8\), (1)–(3) give
  \(\Pi/M>1.11117\) and \(D_F/W_F>4.5343\times10^{-9}\).
  This evaluates the calibrated test at specified inputs.

For each strict point bound, positive smooth mollifiers of small fixed
relative width retain a positive margin because all Ward and covariance
entries are smooth at these separated centers. The stress insertion
can also be smeared. In the first case compactness of a small interval
of dimensions and the explicit normalized kernels permit a common
width. In the second case the width can depend on \(\epsilon\).
Overall dilation preserves the ratio. The result assumes the Ward
response and makes no determination of the critical lattice values of
\(C_T,\delta\) or the calibration of a lattice shear observable.

## Retaining the leading free state at several radii

There is a stronger rate under the same assumption \(q\ge1\).
Use units \(s=1\), fix \(n\ge1,\ \kappa\ge2\), and take
\(r_\ell=\kappa^\ell\), \(0\le \ell<n\). For the signed sum
\(U_c=\sum_\ell c_\ell U(r_\ell\xi)\) choose
\[
 c_\ell=b_\ell r_\ell^{-3},\qquad
 \sum_\ell b_\ell z^\ell
   =\prod_{j=1}^{n-1}\frac{1-z/\kappa^{2j}}{1-1/\kappa^{2j}}.
\]
All profiles fit in the half-space for \(r_{n-1}\xi<1/2\).
In the ordinary free theory the OS vector of \(U(a)\) has an odd
norm-convergent Taylor expansion starting at \(a^3v_3\).
Indeed exchanging \(a\) and \(-a\) reverses both dipoles and exchanges
their depths. Their alternating product changes sign. Its norm squared
in (1) starts in degree six. For convergence, the mixed Wick kernel
of \(U(a),U(b)\) is analytic in \(a,b\) in a complex bidisk at zero.
It is the sum of products of cross-plane covariances at nonzero
separation. The same-side mean vanishes by symmetry, so the coincident
point limit creates no vacuum term. A real positive Gram kernel with
such an extension has a norm-convergent feature-vector Taylor series:
successive difference quotients give coefficient vectors, their inner
products are the corresponding double Taylor coefficients, and Cauchy
bounds on the diagonal coefficients ensure absolute norm convergence
on a smaller disk. Equality with the vector at real \(a\) follows by
expanding its squared difference against the series.

By (3) and free saturation of the leading norm, \(v_3\) is parallel
to the stress curl at the packet center. The chosen coefficients
preserve \(v_3\) and cancel every Taylor vector through degree
\(2n+1\) after degree three. The component perpendicular to the curl
has norm \(O_n(\xi^{3+2n})\). Hence the fractional loss in the free
stress projection is \(O_n(\xi^{4n})\). For \(n=2,\ \kappa=2\) the
first loss is \((69319/8)\xi^8\), checked from the mixed Wick kernel.

For nonzero \(\epsilon\), denote the Ward projection and the Wick norm
of this same sum by \(\Pi_c,M_c\). Each mixed Wick entry is twice a
two-by-two cross-dipole determinant. Its entries use
\[
 2\big[(t^2+(r_\ell-r_j)^2\xi^2)^{-\delta}
        -(t^2+(r_\ell+r_j)^2\xi^2)^{-\delta}\big],\qquad
 t=1+(\pm r_\ell \pm r_j)\xi/2.
\]
For any \(\delta\) near one half the two-dipole Gaussian kernel is
analytic at small packet radii. Reversal of each radius makes its
bilocal odd. Each radius first occurs at cubic order. The
order-one one-packet differences in the product start at order two, and
the antisymmetrization cancels that order. Thus \(M_c/\xi^6\) is
analytic in \((\xi^2,\epsilon)\), with positive value at the origin.
Formula (3) before squaring shows that each signed Ward amplitude
has an overall power \(\xi^{3-\epsilon}\) times an analytic factor
(up to its common sign), and \(r_\ell^{-\epsilon}\) is analytic in
\(\epsilon\). Consequently
\[
 S_n(\xi^2,\epsilon)=q^{-1}\xi^{2\epsilon}\Pi_c/M_c
       =1+O_n(\epsilon+\xi^{4n})
\]
uniformly near the origin. The error bound follows from analyticity
and the free estimate on the entire \(\epsilon=0\) axis. This step
controls the Wick and Ward changes at *nonzero* \(\epsilon\). No
four-point OPE remainder enters the projection proof.

For any fixed \(n\) take \(\xi^{4n}=d_n m\) with
\(m=\epsilon\log(1/\epsilon)\) and \(d_n>0\) sufficiently small.
Then \(-2\epsilon\log\xi=m/(2n)+o(m)\) dominates the possible loss
in \(S_n\). Under \(q\ge1\), \(\Pi_c/M_c-1\ge c_n m\). Prescribe
the lower windows
\(F_X=\sum_\ell \sqrt{|c_\ell|}\sum_i X_{\ell i}\),
\(F_Y=\sum_\ell \sqrt{|c_\ell|}\sum_i Y_{\ell i}\), and their
reflections. Every opposite-sign term has its absolute coefficient
in the positive aggregate deficit. Every cross-radius choice added
in this aggregate has nonnegative deficit. All \(X\) depths lie on
one side of the lower center and all \(Y\) depths on its other side;
the minimum separation within a measured quartet is at least \(\xi\).
The full aggregate Wick sum is \(O_n(\xi^{-4\delta})\). Applying (2)
to the sum proves
\[
 \boxed{\displaystyle D_F/W_F\ \ge\ c'_n
 [\epsilon\log(1/\epsilon)]^{1+2/n}.}
\]
Smearing can depend on \(\epsilon,n\); for each such choice a positive
width retaining half the strict margin follows by continuity before
overall dilation. This rate uses \(q\ge1\) and fixed \(n\), with no
uniform assertion in \(n\).

[Exact verification](../script/verify_widening_mode.py) ·
[Verification record](../output/widening-mode-verification.json)
