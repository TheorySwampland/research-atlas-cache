# Improved complete-source real and signed pressure on the four-angle box

Date: 2026-10-28. Fourth continuation. All statements apply to the same four independent physical angles and fixed one-nome moduli as the third continuation. The previous certificates, the full SU normalization, and the source's admissible contour are retained.

## Result

Let $\Omega_*$ be the closed physical phase box

\[
 |\alpha-0.3209109977740863|\le10^{-6},\qquad
 |\beta_j+1.6732632256093569|\le10^{-6}\quad(j=1,2,3).
\]

Here $p=e^{-1/17+i\alpha}$, $x_j=e^{-1+i\beta_j}$ and $q=x_1x_2x_3/p$. Put $A_m=\operatorname{Re}f_m$, $b_m=\operatorname{Im}f_m$, and let $V(\omega)$ be the complete real-energy pressure.

The new certified bounds are

\[
 \boxed{2.03<V(\omega)<\frac{2589}{1250}=2.0712,}
\tag{1}
\]
\[
 \boxed{
 |\mathcal I_N(\omega)|
 \le\exp\!\left(N^2[V(\omega)-67\cdot10^{-9}]
                  +187N+185\right),\quad N\ge2.
 }
\tag{2}
\]

In particular, the certified uniform upper exponent for the actual signed SU index is

\[
 \frac{2589}{1250}-\frac{67}{10^9}
 =2.071199933.
\tag{3}
\]

The old real-pressure cap was $2.083543$, and the old safe signed debit was $2\cdot10^{-9}$. The improved debit is 33.5 times that former conservative debit. Both are bounds on the *canonical integrand* at these fixed physical moduli, not coefficient-window estimates and not a gravitational threshold crossing.

## Third-moment positivity

The saved exact interval source certificate establishes on the entire four-angle box

\[
 A_1<\frac{31}{8},\qquad
 A_2<-\frac{23}{80},\qquad
 A_3<\frac{21}{100},\qquad
 A_m<\frac25\quad(m\ge4).
\tag{4}
\]

The new explicit $A_3$ comparison is checked directly against the earlier saved rational interval, not a floating sample. All omitted modes beyond 256 satisfy the same $2/5$ upper bound by the already certified geometric tail.

Write $r=|z_1|$. Rotate eigenangles to make $z_1=r\ge0$, and use the exact constrained logarithmic Haar-energy inequality

\[
 \mathcal H(\rho)=\sum_{m\ge1}\frac{|z_m|^2}{m}\ge J(r),
\quad
 J(r)=
 \begin{cases}
 r^2,&r\le1/2,\\
 \tfrac14-\tfrac12\log[2(1-r)],&r\ge1/2.
 \end{cases}
\tag{5}
\]

Inserting (4) in the complete energy, without deleting the negative Haar tail, gives

\[
 E(\rho)\le
 \frac{139}{40}r^2
 -\frac{11}{32}|z_2|^2
 -\frac{19}{300}|z_3|^2
 -\frac35J(r).
\tag{6}
\]

For any probability measure, $\operatorname{Re}z_2\ge2r^2-1$. In addition, letting $X=\cos\theta$ and using $\int X\,d\rho=r$, the identity

\[
 X^3-(3r^2X-2r^3)=(X-r)^2(X+2r)\ge0
 \qquad(r\ge1/2,\ -1\le X\le1)
\]

proves

\[
 \operatorname{Re}z_3=4\int X^3d\rho-3r\ge4r^3-3r.
\tag{7}
\]

For $0\le r\le3/4$, (6) is at most $1251/640<2.05$. For $3/4\le r\le9/10$, dropping only the extra negative third-mode term gives the concave function

\[
 F(r)=\frac{139}{40}r^2
 -\frac{11}{32}(2r^2-1)^2-\frac3{20}
 +\frac3{10}\log[2(1-r)].
\tag{8}
\]

Its second derivative is negative on $[3/4,1)$ and its derivative at $9/10$ is positive. Hence $F$ is increasing through $9/10$, where the exact atanh-series log enclosure gives $F(9/10)<41/20$.

For $9/10\le r<1$, (7) is strictly positive. Thus (6) is bounded by

\[
 \Phi(r)=F(r)-\frac{19}{300}(4r^3-3r)^2.
\tag{9}
\]

Since
\[
 F''(r)=\frac{97}{10}-\frac{33}{2}r^2
        -\frac{3}{10(1-r)^2}<0,
\]
and
\[
 \frac{d^2}{dr^2}(4r^3-3r)^2=480r^4-288r^2+18>0
 \qquad(r\ge9/10),
\]
$\Phi$ is strictly concave throughout this interval.

At the exact rational tangent point $r_0=1161/1250=0.9288$, the new certificate proves

\[
 -\frac1{1000}<\Phi'(r_0)<0,\qquad
 \Phi(r_0)<2.0711,
\]
\[
 \sup_{9/10\le r<1}\Phi(r)
 \le\Phi(r_0)+\Phi'(r_0)(9/10-r_0)
 <2.0712.
\tag{10}
\]

These ranges cover every probability measure and prove the strict upper half of (1). The lower half is the inherited degree-12 nonnegative density certificate. The proof uses neither a first-mode truncation nor a guessed equilibrium density.

## Revised complete contour remainder

The previous exact interval certificate already gave

\[
 \mathcal A_1:=\sum_{m\ge1}m|A_m|<185,\qquad
 B_0:=2\sum_{m\ge1}|b_m|<28,\qquad
 B_1:=2\sum_{m\ge1}m|b_m|<372.
\tag{11}
\]

In the original bound, $B_0<30$, $B_1<400$ and the geometric bound 5700 were used separately, leading to the conservative contour remainder $C(\epsilon)<11{,}000{,}000$. To avoid losing the correlated finite-mode information again, fix $0<\epsilon\le10^{-6}$ and split the *complete* source at mode 256. For the head,

\[
 \sum_{m=1}^{256}m|f_m|e^{2m\epsilon B_0}
 \le371e^{256\cdot56\cdot10^{-6}}
 <371\frac{203}{200}.
\tag{12}
\]

The tail uses the previously certified bound $|f_m|\le15P^m$, with $P=e^{-1/17}$ for $m\ge2$. Since

\[
 P e^{56\cdot10^{-6}}<e^{-1/19}<19/20,
\]

\[
 \sum_{m=257}^\infty m|f_m|e^{2m\epsilon B_0}
 \le15\sum_{m=257}^\infty m(19/20)^m<\frac15.
\tag{13}
\]

The rational inequality $e^x\le(1+x/2)/(1-x/2)$ for $0\le x<2$ certifies every exponential comparison above. Thus the complete tilted source satisfies

\[
 \sum_{m\ge1}m|f_m|e^{2m\epsilon B_0}<377.
\tag{14}
\]

Substitute into the **actual inherited** contour remainder

\[
 C(\epsilon)=\frac12B_1^2
 \left[\frac{\sinh(\epsilon B_0)}{\epsilon B_0}\right]^2
 +2B_0^2\sum_{m\ge1}m|f_m|e^{2m\epsilon B_0}.
\]

The square bracket is at most $e^{2\epsilon B_0}<1001/1000$. Hence

\[
 C(\epsilon)<
 \tfrac12(372)^2\frac{1001}{1000}+2(28)^2(377)
 =660397.192<661000.
\tag{15}
\]

This is a uniform all-mode bound with the same original Jacobian, SU scalar, and admissibility assumptions. It does not substitute a truncated index for the physical one.

Choose $\epsilon=1/3125000=3.2\cdot10^{-7}$. The preceding high-energy transport-residual theorem (for $E\ge2$) supplies

\[
 (V-E)+\epsilon L\ge
 \frac{9\epsilon/4}{16/3+16368\epsilon}.
\]

The new arithmetic certificate checks exactly that

\[
 \frac{9\epsilon/4}{16/3+16368\epsilon}
 -661000\epsilon^2>\frac{67}{10^9}.
\tag{16}
\]

For $E<2$, the separately certified $V>2.03$ gives more than enough slack to absorb (15). The original Fourier strip condition $2\epsilon B_0<1/17$ is satisfied. The finite-rank linear cost still obeys

\[
 \frac32+D_++4\epsilon B_0B_1+2\epsilon^2B_1^2<187,
\]

and the complete SU scalar prefactor has logarithm less than 185 in modulus. The inherited finite-rank contour theorem now yields (2).

## Certificate and provenance

The dependency-free Python script sharper_signed_certificate.py reads the *prior saved exact interval outputs* phase-box-pressure-certificate.json and phase-box-debit-certificate.json, asserts the inherited strict source inequalities, and computes the new polynomial derivative, logarithm enclosure, geometric tail, remainder and finite-rank bounds using exact rational arithmetic. Its saved JSON result reports PASS. Its assertions are a finite arithmetic check; the angular positivity, Haar energy, contour/homology and collision arguments are proved here or explicitly inherited.

The source repository is read-only and pinned at fa83ee2114784bf15feb4deebdc192b9a7d71d37. The original universal coefficient-window entropy proposition remains unresolved; the inherited coefficient upper benchmark $8.133312$ is not improved by this fixed-modulus canonical estimate.
