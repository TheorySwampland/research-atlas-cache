# Two-port dipole transfer from zero-field correlations

The [balanced-branch reduction](closed-collar-balanced-cap-branch.md) applies to one root with two paths. A zero-field native patch with exactly **two** exterior ports can be reduced without assuming a tree or a planar patch. Two ordinary correlation differences control its full field-reversal error, at finite dipole strength. The even part of the same reduction has an explicit ferromagnetism test.

## Exact trace over the patch

Let \(x,y\) be the retained spins, and \(l,r\) the two interior cap contacts. All connections between the eliminated patch and the exterior go through \(x,y\); put all further exterior fields and interactions outside the patch. Work at fixed actual labels and even spins. Assume the only fields on eliminated spins are the dipole \(\pm t(V_l-V_r)\); this applies to an isolated uniform-cap run with equal bounding even signs and no other field on its native patch. Include any native \(x,y\) bond that is assigned to the patch in its free zero-field law. Denote its expectations by brackets and set
\[
   c=\langle V_xV_y\rangle,\quad p=\langle V_lV_r\rangle,\quad
   w=\langle V_lV_rV_xV_y\rangle,\quad
   d_i=\langle(V_l-V_r)V_i\rangle\quad (i=x,y).
\]
With \(m=\tanh t\), the unnormalized traced weight on \(V_x=s,V_y=u\), divided by \(Z_0\cosh^2(t)/4\), is exactly
\[
    U_\pm(s,u)=1-m^2p+(c-m^2w)su\ \pm m(d_xs+d_yu).
\]
Multiply \((1+sV_x)(1+uV_y)\) by \((1\pm mV_l)(1\mp mV_r)\) in the zero-field expectation; all odd monomials vanish. No field-free assumption on the *exterior* is needed, since the trace is computed for each port assignment first.

Let \(A=1-m^2p\), \(B=c-m^2w\). The sign-reversal trace ratio is \((1+L)/(1-L)\), with
\[
    L(s,u)=\frac{m(d_xs+d_yu)}{A+Bsu}.
\]
The denominator is at least \((1-m^2)(1-c)\), by the conditional identity \(A+Bsu=(1+csu)(1-m^2\langle V_lV_r\mid s,u\rangle)\). With bounded port interaction sums, free finite energy bounds \(1-c\) away from zero uniformly in the interior size. Thus both \(d_i\) vanishing is necessary and sufficient for identical weights at \(t\ne0\), and an \(o(1)\) bound on both \(d_i\) gives uniform \(o(1)\) likelihood contrast for bounded \(t\). The separated exterior probe \(Y\) sees the exact difference \(2\operatorname{Cov}_{\lambda}(Y,L)/(1-\langle L\rangle_\lambda^2)\), where \(\lambda\) includes the traced even weight \(A+Bsu\) and the unchanged exterior weight. This keeps the normalization loss out of the local error. A reflection fixing both ports and exchanging the contacts is a sufficient criterion \(d_x=d_y=0\), even if the patch is biconnected and its two ports have different exterior environments.

## The retained even interaction

The traced even weight is a scalar times an Ising coupling \(\operatorname{atanh}(B/A)\) on the two ports. It is ferromagnetic exactly when \(c\ge m^2w\). In a ferromagnetic patch the second Griffiths inequality gives \(w\ge cp\), so \(B/A\le c\): the dipole midpoint weakens the retained coupling. One uniform compensation is a direct native port bond \(J_0\) included in the trace with \(\tanh J_0\ge m^2\). Ferromagnetic monotonicity gives \(c\ge\tanh J_0\ge m^2\), and \(w\le1\) pays the test. With only separate branches from \(x\) to \(l\) and from \(y\) to \(r\) and no native link between them, \(c=0\) and \(w\) is the product of their positive transmissions, so the midpoint coupling is strictly antiferromagnetic.

This replaces the finite-strength internal computation on a two-port zero-background patch with two differences of free two-point functions and one explicit coupling test. It neither bounds the number or source weights of such patches in the actual geometry nor covers patches with other internal fields or more active ports.
