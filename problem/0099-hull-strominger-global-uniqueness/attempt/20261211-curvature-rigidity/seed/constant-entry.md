# Separated profiles when a diagonal entry is constant

## Theorem

For [#99](../../../problem.md) on a complex three-torus, assume the balanced matrix is a sum of three single-coordinate profiles in fixed complex linear coordinates. If **one diagonal entry is constant**, the solution is the reference pair for every positive coupling. Off-diagonal entries may vary, and the profiles need not have stationary points.

## Setting

Take the separated balanced matrix in [the separated theorem](separated.md) on any complex three-torus. Use the convention of that proof for \(H\), so the metric matrix of the form is \(G=\operatorname{adj}H\) and the physical column metric is \(G^t\). Suppose \(H_{33}\) is constant. A constant coordinate scaling normalizes it to one. Write
\[
 H=\begin{pmatrix}
 h_1&w&\bar v\\
 \bar w&h_2&u\\
 v&\bar u&1
 \end{pmatrix},
 \quad h_1=p+a,\quad h_2=q+b.
\]
Here \(q,u\) depend on coordinate 1, \(p,v\) on coordinate 2, and \(a,b,w\) on coordinate 3, always allowing both real variables of each coordinate. The diagonal functions are real.

Suppose there is a nonconstant positive-coupling solution. By [the separated theorem](separated.md) none of the three profiles can have a stationary point as a matrix. In particular \(u,v\) are nonconstant, and if \(w\) is constant, \(a,b\) must both be nonconstant.

For any coordinate plane use \(\mathcal R_{ij}(H)\) from (2) of [the off-diagonal calculation](off-diagonal.md), with the indices relabeled. Thus if \(S=\bar\partial(H^{-1}\partial H)=\sum S_{i\bar j}\,dz_i\wedge d\bar z_j\),
\[
 \mathcal R_{ij}(H)=
 \operatorname{tr}(S_{i\bar i}S_{j\bar j}-S_{i\bar j}S_{j\bar i})
 +\operatorname{tr}S_{i\bar i}\operatorname{tr}S_{j\bar j}
 -\operatorname{tr}S_{i\bar j}\operatorname{tr}S_{j\bar i}.
\]
The \(13\)-plane equation by cofactor expansion is
\[
 h_1\Delta_1 q+\Delta_3 b
 -2\operatorname{Re}\big((\partial_3 w)(\partial_{\bar1}u)\big)
 =-2\alpha'\mathcal R_{13}(H),
 \qquad \Delta_i=\partial_i\partial_{\bar i}.
 \tag{1}
\]
As before the curvature trace is unaffected by multiplying \(H\) on either side by constant invertible matrices. This identity is algebraic and applies also to complex continuations of profile values.

## Escape in one diagonal coordinate

We use the elementary fact that infinitely many realized \(p\)-values allow algebraic continuation to \(p\to+\infty\). Specifically, regard \(p,v,\bar v\) in (1) as three complex variables \(p,v,s\) and clear denominators. We can impose any additional polynomial equations satisfied on a subset of the second profile on which \(p\) takes infinitely many values. There is a complex sequence with \(p\to+\infty\) satisfying all these identities, independently of the first and third coordinates.

For detail, the bounded degree of the cleared equations in the three variables gives a finite spanning set. Over \(\mathbb C(p)\) the resulting polynomial ideal in \(v,s\) is proper, since a representation of one in this ideal would after clearing denominators give a nonzero polynomial in \(p\) vanishing on infinitely many values. By the weak Nullstellensatz, or the finite-extension form of Zariski's lemma applied to a maximal ideal, there is a common zero in a finite extension of \(\mathbb C(p)\). Use a primitive element and express both coordinates as polynomials in that element over \(\mathbb C(p)\). All substituted identities have zero remainder modulo its monic minimal polynomial. Outside finitely many \(p\) the coefficients and these divisions specialize without poles. Taking any complex root of the specialized monic polynomial proves the assertion. Only finite sets of additional equations are used below.

## Mutual variation is impossible

We show that at least one of \(p,q\) is constant. Suppose both vary and take any of the preceding sequences. Put
\[
 L_n=\max(p_n,|v_n s_n|,|v_n|,|s_n|),\qquad
 L_n^{-1}(p_n,v_n s_n,v_n,s_n)\ \longrightarrow\
 (\lambda,\mu,\nu,\rho)
\]
along a subsequence. At least one limit is nonzero and \(\nu\rho=0\). The adjugate of \(H\) is \(O(L_n)\), and by expanding the determinant
\[
 L_n^{-1}\det H\longrightarrow
 (\lambda-\mu)h_2-\lambda |u|^2+\nu w u+\rho\bar w\bar u.
 \tag{2}
\]
Where this expression is nonzero, \(H^{-1}\) stays bounded, hence so does the curvature in the \(13\) plane, since the first and second derivatives of \(H\) on this plane are independent of the continued profile. Dividing (1) by \(p_n\) shows (2) must vanish on the product of \(U=\{\Delta_1 q\ne0\}\) and the whole third coordinate. The closure of \(U\) contains a maximum of \(q\), by the local harmonic maximum principle as in [the mutual dependence argument](separated.md). Consequently \(u\) cannot be constant on \(U\), or even take only finitely many values there, because its differential would vanish throughout \(U\) and hence at that maximum.

First suppose \(w=0\) identically. We can then use \(L_n=\max(p_n,|v_n s_n|)\) in this argument, with \(\nu=\rho=0\). Indeed a constant diagonal similarity in the first coordinate makes both continued off-diagonal entries at most \(\max(1,\sqrt{|v_n s_n|})\) in magnitude. If just one entry vanishes, scale the other to be bounded. This operation leaves all derivatives in the \(13\) plane unchanged. Thus the same adjugate bound and (2) hold with the reduced normalization. Since \(h_2>0\), we must have \(\lambda\ne0\). We get \(|u|^2=(1-\mu/\lambda)h_2\) on the product. The proportionality constant cannot be zero. This forces \(b\) constant, impossible when \(w\) is constant.

Assume now \(w\) does not vanish identically. If \(\nu\ne0\), then \(\rho=0\). Subtract (2) at two third-coordinate points. Since \(u\) is nonconstant on \(U\), \(w\) must be constant and \((\lambda-\mu)b\) constant. Then \(b\) is nonconstant by absence of a stationary third profile, so \(\lambda=\mu\). The equation \(\lambda|u|^2=\nu w u\) on \(U\) would allow only finitely many values, a contradiction. The case \(\rho\ne0\) is identical by conjugation. We conclude that \(\nu=\rho=0\), \(\lambda\ne0\), and
\[
 |u|^2=\sigma h_2\quad\text{on }U,\qquad
 b\text{ constant},\qquad 0<\sigma<1.
 \tag{3}
\]
Here positivity of the \(23\) minor gives the strict upper bound. Interchanging 1 and 2, with the corresponding conjugations, gives
\[
 |v|^2=\tau h_1\quad\text{on }\{\Delta_2 p\ne0\},\qquad
 a\text{ constant},\qquad 0<\tau<1 .
 \tag{4}
\]
In particular \(w\) is now nonconstant.

Repeat the continuation imposing \(v_n s_n=\tau(p_n+a)\), which is possible by (4) since \(p\) takes infinitely many values on that open set. The same argument gives \(\nu=\rho=0\), and \(\lambda\ne0\) after normalization. Thus both \(|v_n|\) and \(|s_n|\) tend to infinity. Moreover comparison of (2) with (3) yields
\[
 \sigma+\tau=1.
 \tag{5}
\]

We now bound the residual curvature at this singular leading determinant. Multiply row one by \(1/s_n\) and column one by \(1/v_n\). On the product over \(U\) the transformed matrix is
\[
 K_n=\begin{pmatrix}
 1/\tau &w/s_n&1\\
 \bar w/v_n& |u|^2/\sigma&u\\
 1&\bar u&1
 \end{pmatrix},
 \qquad
 \det K_n=\frac{w u}{s_n}+\frac{\bar w\bar u}{v_n}
             -\frac{|w|^2}{v_n s_n},
\]
by (5). Set \(\varepsilon_n=\max(|s_n|^{-1},|v_n|^{-1})\). Pass to a subsequence along which the ratios \(1/(s_n\varepsilon_n)\), \(1/(v_n\varepsilon_n)\) converge. Their limits are not both zero. There is a pair in \(U\) times the third coordinate where \(\varepsilon_n^{-1}\det K_n\) tends to a nonzero value. Otherwise fixing any first coordinate in \(U\), where \(u\ne0\), gives a nontrivial complex-linear relation between \(w\) and \(\bar w\), forcing the image of \(w\) into a real line. Its real scalar profile then has an extremum, a stationary third profile since \(a,b\) are constant.

At such a pair, locally \(\det K_n\) has size comparable to \(\varepsilon_n\) and both this determinant and its first derivatives are \(O(\varepsilon_n)\). By the adjugate formula the inverse and its first derivatives are \(O(\varepsilon_n^{-1})\). The first derivative of \(K_n\) in coordinate 1 is bounded and that in coordinate 3 is \(O(\varepsilon_n)\), also with one further derivative. Therefore
\[
 S_{1\bar j}(K_n)=O(\varepsilon_n^{-1}),\qquad
 S_{3\bar j}(K_n)=O(1)
 \quad (j=1,3).
\]
The traced expression \(\mathcal R_{13}(H)=\mathcal R_{13}(K_n)\) is \(O(\varepsilon_n^{-1})=o(p_n)\) since \(|v_n s_n|=\tau|p_n+a|\) and both factors tend to infinity. This contradicts (1) at the chosen point of \(U\). The mutual variation has been excluded.

## A purely off-diagonal profile

By the preceding argument we may interchange the first two coordinates so that \(p\) is constant. The function \(q\) is now arbitrary. Absorb \(p\) into \(a\), so
\[
 h_1=a(z_3)>0,\qquad h_2=q(z_1)+b(z_3)>0.
\]
In this case \(dv\) is nowhere zero by the prohibition on a stationary matrix profile. Write \(s=\bar v\) on actual values, and continue the \(13\) plane equation polynomially in \(v,s\) as before. We prove that both \(q\) and \(b\) are constant. Suppose at least one varies.

### A scalar limit that cannot occur

The polynomial identities obtained by clearing denominators in (1) cannot all hold along a common complex sequence with \(|v|,|s|\to\infty\). Otherwise \(H^{-1}\) tends to \(e_2e_2^t/(q+b)\) locally with derivatives in coordinates 1 and 3. For example the leading determinant term is \(-(q+b)vs\), and only the \(22\) cofactor has this order. Curvature traces thus reduce to the line with metric \(q+b\). Equation (1) gives
\[
 a\Delta_1 q+\Delta_3 b-2\operatorname{Re}
       \big((\partial_3 w)(\partial_{\bar1}u)\big)
 =-4\alpha'
 \frac{(q+b)(\Delta_1 q)(\Delta_3 b)
       -(\Delta_1 q)|\partial_3 b|^2-(\Delta_3 b)|\partial_1 q|^2}
      {(q+b)^3}.
 \tag{6}
\]
If \(b\) is constant, integration in coordinate 3 gives constant \(q\). If \(q\) is constant, integration in coordinate 1 gives constant \(b\). Either case is a contradiction.

Suppose both vary. On the open product where \(\partial_1 q,\partial_3 b\) are nonzero, put
\[
 P_1=\frac{\Delta_1 q}{|\partial_1q|^2},\qquad
 P_3=\frac{\Delta_3 b}{|\partial_3b|^2}.
\]
After division by the product of these two squared derivatives the kernel
\[
 \frac{(q+b)P_1P_3-P_1-P_3}{(q+b)^3}
 \tag{7}
\]
is a sum of at most four products of separate functions by (6). Taking five columns with distinct \(b\)-values gives a nonzero linear relation of their coefficient vectors. The rational coefficient of \(P_1\) in that relation is not identically zero, since each column has its own pole of order three in this coefficient at \(q=-b\). Thus \(P_1\) agrees with a rational function \(R(q)\) except for finitely many \(q\)-values. Similarly \(P_3=S(b)\) is rational. Indeed the relation holds at infinitely many values of the corresponding real coordinate profile, since each has nonzero differential on the indicated open set.

At all but finitely many attained regular \(b\)-values, the pole at \(q=-b\) must cancel. Otherwise five columns with distinct poles away from the fixed poles of \(R\) would be linearly independent as rational functions of \(q\), contradicting the coefficient-vector relation on infinitely many \(q\)-values. Vanishing of the numerator and its first \(q\)-derivative gives
\[
 S(b)=-R(-b),\qquad R'(-b)=-R(-b)^2,
\]
hence \(R=0\) or \(R(q)=1/(q-c_0)\). The rational function is real on the real axis wherever regular since it agrees with \(P_1\) on an interval. At least one of the two distinct extremal values of \(q\) avoids its possible pole. Near that extremal level the identity
\(\Delta_1 q=R(q)|\partial_1q|^2\)
extends everywhere by continuity. Indeed finitely many omitted values give no open exceptions on the regular set, and on the interior of the critical set both sides vanish. Choose a smooth real function \(\Phi\) with \(\Phi''=-R\Phi'\), \(\Phi'>0\) on this interval. Then \(\Phi(q)\) is harmonic there. The extremal set is open by the maximum principle, a contradiction. This excludes (6).

### A differential on the profile curve

By the scalar limit argument, some cleared \(13\) identity is a nonzero polynomial in \(v,s\). The profile \(v\) has no open image by the invertible linear change between \(v,s\) and real and imaginary parts on the actual slice. Its real differential therefore has rank one everywhere. We now use the mixed component of the anomaly with holomorphic indices \(1,2\) and antiholomorphic indices \(1,3\). Its left side up to a common orientation sign is
\[
 \partial_1\partial_{\bar1}G_{23}
 +\partial_2\partial_{\bar3}G_{11}
 -\partial_1\partial_{\bar3}G_{21}
 -\partial_2\partial_{\bar1}G_{13}
 = -a\Delta_1 u+(\partial_{\bar1}q)\partial_2 s .
 \tag{8}
\]
Indeed \(G_{23}=\bar w s-a u,\ G_{11}=q+b-|u|^2,\ G_{21}=uv-\bar w,\ G_{13}=wu-s(q+b)\). The term \(s(q+b)\) gives the last derivative on the right.

For each fixed pair of coordinates \(1,3\), put \(J=H^{-1}\) and \(Y_j=\partial_{\bar j}H\), \(j=1,3\). The \(Y_j\) and their first derivatives in coordinate 1 are independent of \(v,s\). The conjugated curvature coefficients are
\[
 H S_{i\bar j}H^{-1}=-\partial_i(Y_j J).
\]
Consequently the right side matching (8) is the evaluation of a rational one-form \(\Gamma\) in \(v,s\) on \((\partial_2v,\partial_2 s)\). Indeed in each traced product precisely one factor has holomorphic index 2, giving \(-Y_j\,\partial_2J\). The other factor is polynomial in \(J\) with fixed coefficients since \(\partial_1 J=-J(\partial_1 H)J\). The same reasoning applies to the product of traces. Include all numerical constants and the orientation sign in \(\Gamma\), and put
\[
 \Theta=(\partial_{\bar1}q)\,ds-\Gamma,\qquad
 \Theta(\partial_2 v,\partial_2 s)=a\Delta_1 u .
 \tag{9}
\]
In particular \(\Gamma\) has coefficients polynomial in the entries of \(J\) multiplying entries of \(dJ\). On any complex curve where \(J\) extends holomorphically, \(\Gamma\) extends holomorphically as a one-form too.

Write \(\Theta^\#\) for conjugating the coefficients and interchanging \(v,s\) and \(dv,ds\), thus agreeing with the complex-conjugate one-form on the real slice. Likewise \(\Gamma^\#\) remains regular wherever \(J\) does, because \(J^\#=J^t\) by the Hermitian identity, also as a rational identity in \(v,s\). In particular
\[
 \Theta^\#=(\partial_1q)\,dv-\Gamma^\#.
 \tag{10}
\]

The phase direction of the second profile is fixed. To see this choose coordinates \(1,3\) once with \(a\Delta_1u\ne0\), possible since \(u\) is nonconstant. Locally write \(v=V(t)\) with \(t\) a real submersion, \(V'\ne0\), by the constant rank theorem. Equation (9) gives \(\partial_2t=f(t)\ne0\) for a smooth complex function \(f\). Commuting the two complex derivatives gives \(f'\bar f=\bar f'f\). Hence \(\bar f/f\) is constant there. It follows by connectedness and the nonvanishing differential that one fixed \(|\chi|=1\) gives
\[
 (\partial_{\bar2}v,\partial_{\bar2}s)=\chi(\partial_2v,\partial_2 s)
\]
everywhere. In particular \(\partial_2v\ne0\). Conjugating (9) now yields
\[
 \Theta^\#(\partial_2v,\partial_2s)=\chi^{-1}a\overline{\Delta_1u}.
 \tag{11}
\]

Take an irreducible factor of the nonzero plane polynomial such that its curve contains a nonempty open arc of the profile. This follows by the finite closed cover of any small real parameter interval by the vanishing sets of the factors. Denote the factor by \(F(v,s)\). Both coordinates vary on the arc. Every cleared identity (1) vanishes on the whole irreducible curve \(F=0\), since two polynomials in two variables with no common factor have only finitely many common zeros. Similarly for any two choices \(A,B\) of the pair of coordinates \(1,3\), (9) and (11) imply the rational differential identity on this curve
\[
 \big(a\overline{\Delta_1u}\big)_A\,\Theta_B
 =\chi\big(a\Delta_1u\big)_B\,\Theta_A^\# .
 \tag{12}
\]
Indeed both forms give the same value on the nonzero tangent \((\partial_2v,\partial_2s)\) along the real arc. On its smooth part away from the finitely many zeros of \(F_v\), one can substitute \(dv=-F_s\,ds/F_v\) and clear denominators to obtain the identity everywhere as a rational one-form.

We can take a branch at infinity on which \(s\) has a pole. For an elementary construction, \(F\) has positive degree in \(v\) and, over all sufficiently large \(|s|\), nonvanishing leading coefficient and discriminant in \(v\), by irreducibility in characteristic zero. The simple roots form a finite covering there. Put \(s=t^{-m}\) for a positive integer \(m\) killing the finite monodromy, and choose one holomorphic root \(v(t)\) on the punctured disk. The usual polynomial root bound gives polynomial growth in \(1/|t|\), so \(v(t)\) is meromorphic at zero. It cannot have a pole there by (6). Thus \(v(t)\to c\) for some finite \(c\).

Whenever
\[
 \bar u\bar w-c(q+b)\ne0 ,
 \tag{13}
\]
the inverse matrix \(J\) on this branch is regular at \(t=0\). Its determinant denominator has a linear leading term in \(s\) with coefficient (13), while every cofactor is at most linear in \(s\) with holomorphic coefficients. The differential \(dv\) is regular there, but \(ds\) has a pole. Thus \(\Theta^\#\) is regular by (10), whereas \(\Theta\) has a pole if also \(\partial_{\bar1}q\ne0\).

### The diagonal derivatives at a pole

We also use the mixed component with holomorphic indices \(3,1\) and antiholomorphic indices \(3,2\). Its left side, with a consistent orientation, is
\[
 \partial_3\partial_{\bar3}G_{12}
 +\partial_1\partial_{\bar2}G_{33}
 -\partial_3\partial_{\bar2}G_{13}
 -\partial_1\partial_{\bar3}G_{32}
 =-\Delta_3 w+(\partial_3 b)\partial_{\bar2}s
      +(\partial_{\bar3}a)\partial_1\bar u.
 \tag{14}
\]
Here \(G_{12}=s\bar u-w,\ G_{33}=a(q+b)-|w|^2,\ G_{32}=wv-a\bar u\). The curvature side is the evaluation of a rational one-form \(\Gamma_3\) on \((\partial_{\bar2}v,\partial_{\bar2}s)\). This time use the untransformed \(S_{i\bar2}=-(\partial_{\bar2}J)\partial_i H\) for \(i=1,3\). Again \(\Gamma_3\) is a polynomial in entries of \(J\) multiplying entries of \(dJ\), and is regular wherever (13) holds. Set
\[
 \Xi=(\partial_3 b)\,ds-\Gamma_3,\qquad
 C=\Delta_3 w-(\partial_{\bar3}a)\partial_1\bar u.
\]
Then \(\Xi(\partial_2v,\partial_2s)=\chi^{-1}C\), and (11) gives the identity of rational differentials
\[
 \big(a\overline{\Delta_1u}\big)_A\,\Xi_B
 =C_B\,\Theta_A^\#
 \tag{15}
\]
for any two choices \(A,B\) of the pair of coordinates \(1,3\), by the same argument as for (12).

Suppose first that \(c\ne0\) or \(w\) is not identically zero. We can choose \(A\) satisfying (13) with \(\Delta_1u\ne0\). For \(c=0\) choose points with \(w,u\) both nonzero, using that \(u\) cannot vanish on the open set \(\Delta_1u\ne0\). For \(c\ne0\), failure of this choice would give
\[
 c(q+b)=\bar u\bar w
\]
for every third coordinate and every first coordinate where \(\Delta_1u\ne0\). Subtraction at two third coordinates forces \(w\) and then \(b\) constant, since \(u\) varies on that open set. This is impossible by the stationary point criterion for the third profile.

With \(A\) fixed thus, (12) and (15) imply that both \(\Theta_B\) and \(\Xi_B\) are regular at this pole of \(s\). At every \(B\) satisfying (13), the regularity of \(\Gamma,\Gamma_3\) and the pole of \(ds\) therefore give
\[
 \partial_{\bar1}q=0,\qquad \partial_3 b=0.
 \tag{16}
\]
This makes \(q\) constant. Otherwise (13) would have to fail on the whole product of \(\{\partial_{\bar1}q\ne0\}\) and the third coordinate. If \(c\ne0\), this would force \(u\) to vary on that first open set and again imply \(w,b\) constant by subtraction. If \(c=0\) then \(w\) is not identically zero by the present hypothesis, and \(u\) vanishes on \(\{\partial_{\bar1}q\ne0\}\). Its differential would vanish at a maximum of \(q\) in the closure of this set, giving a stationary first profile. Such a maximum exists since otherwise the maximum set would be open.

Now \(q\) is constant and \(u\) is nonconstant. For \(c\ne0\), at every third-coordinate point we can find a first-coordinate value satisfying (13), using \(q+b>0\). Thus \(b\) is constant. For \(c=0\), every third-coordinate point with \(w\ne0\) likewise gives \(\partial_3 b=0\).

### The zero set of the cross entry

We are left with \(c=0\), either \(w\) identically zero or \(q\) constant and \(\partial_3 b=0\) wherever \(w\ne0\). On the interior of \(w=0\), equation (1) depends on \(v\) only through \(|v|^2\) by constant diagonal similarity in the first coordinate. If \(|v|\) varies, this rational identity continues to arbitrarily large positive values of the product with \(v=s\to+\infty\). Thus (6) holds on this interior. If \(w\) vanishes identically the earlier scalar argument gives a contradiction. Otherwise \(q\) is constant and (6) gives \(\Delta_3 b=0\) on the interior as well. Continuity proves constancy of \(b\).

If \(|v|\) is constant, write \(v=r e^{i\psi}\) with \(r>0\) and local real phase. Its phase differential is global and nowhere vanishing. By the phase direction result above, \(\partial_2\psi\) takes values in a fixed real line. Suppose the interior of \(w=0\) is nonempty and fix a third coordinate there. In (8) the curvature side is a multiple of \(\partial_2\psi\) with coefficient independent of coordinate 2. Indeed constant unitary conjugation in the first component removes the phase from the evaluation point and leaves all derivatives in the other variables unchanged. The coordinate 2 first derivative then has a constant matrix coefficient times \(\partial_2\psi\), and the mixed derivatives of \(H\) vanish. Thus (8) takes the form
\[
 a\Delta_1u=(C_1-i r(\partial_{\bar1}q)e^{-i\psi})\,\partial_2\psi
\]
with \(C_1\) independent of coordinate 2. If \(\partial_{\bar1}q\ne0\) at any first-coordinate point, this makes the factor in parentheses range in a fixed real line, impossible for a nontrivial circular arc. Hence \(q\) is constant. Fixing a first-coordinate point where \(\Delta_1u\ne0\) now shows that \(\partial_2\psi\) is constant and nonzero.

Consequently on this same \(12\)-plane all curvature traces in the plane equation are independent of coordinate 2, by the phase conjugation just used, now including the second derivatives. The left side is \(-2\operatorname{Re}((\partial_1u)(\partial_{\bar2}v))\), since \(a,b,q\) are constant on the plane. It cannot be independent of coordinate 2 unless \(\partial_1u=0\), because \(\partial_{\bar2}v=i r e^{i\psi}\partial_{\bar2}\psi\) traces a circular arc. This forces \(u\) constant by periodicity, a contradiction. Thus in the constant-modulus case the interior of \(w=0\) is empty, and (16) already makes both \(q,b\) constant.

## Conclusion

We have proved that constant \(p\) implies constant \(q,b\). By the mutual variation argument at least one of \(p,q\) is constant. Applying the implication in both orders now shows that \(p,q,a,b\) are all constant. The [constant-diagonal theorem](off-diagonal.md) gives the asserted rigidity. The harmonic normalization of [#99](../../../problem.md) fixes the reference metric. The result does not address arbitrary separated profiles with all three diagonal entries varying, or general torus metrics.
