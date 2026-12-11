# Three retained ports can hide a dipole from every two-point readout

The [two-port criterion](closed-collar-zero-field-two-port-dipole.md) uses only the differences \(d_i=\langle(V_l-V_r)V_i\rangle\). This does not extend to three ports, even on a bounded-degree ferromagnetic local graph at zero background field. All three \(d_i\) can vanish exactly while the dipole still changes a separated probe after exterior matching.

## An explicit ferromagnetic patch

Take three ports \(x_1,x_2,x_3\). Connect the first interior contact \(l\) to every port at strength \(a\). Connect a separate hub \(h\) to every port at strength \(b>0\), and the other contact \(r\) only to \(h\) at strength \(K>0\). There are no other interactions or fields. Write \(k=\tanh K\in(0,1)\) and \(S=V_{x_1}+V_{x_2}+V_{x_3}\). At fixed port signs, the difference of the contact means is
\[
   f_a(S)=\tanh(aS)-k\tanh(bS).
\]
The first term comes from the direct star, the second from the hub and its leaf. The free port weight is proportional to \(\cosh(aS)\cosh(bS)\), and is permutation invariant, so \(d_1=d_2=d_3=\mathbb E[f_a(S)S]/3\). This continuous expression is strictly negative at \(a=0\) and strictly positive at \(a=b\), since \(S\) is never zero. Pick \(a_*\in(0,b)\) where it vanishes.

At this choice \(f_{a_*}\) is not identically zero. If both \(f_{a_*}(1)\) and \(f_{a_*}(3)\) vanished, the two ratios \(\tanh(3a_*)/\tanh(a_*)\) and \(\tanh(3b)/\tanh b\) would agree. For positive \(v\) the ratio is \((3+\tanh^2 v)/(1+3\tanh^2 v)\), strictly decreasing with \(v\), a contradiction. For \(P=V_{x_1}V_{x_2}V_{x_3}\), the values of \((S,P)\) at \(S=1,3\) are \((1,-1),(3,1)\). Both have positive weight. Consequently the nonzero odd \(f_{a_*}\), already orthogonal to \(S\), cannot be orthogonal to \(P\). In particular
\[
   d_{123}=\langle(V_l-V_r)V_{x_1}V_{x_2}V_{x_3}\rangle\ne0 .
\]

## Finite field and a downstream magnetic probe

Trace the two opposite dipoles \(\pm t(V_l-V_r)\) over the interior. For fixed port signs \(s_i\) write the unnormalized weights \(W_\pm(s)\). After division by the same positive constant \(Z_0\cosh^2(t)/8\), expand \(\prod_i(1+s_iV_{x_i})\) in the free patch. The odd part of the traced weight is exactly \(\pm\tanh(t)d_{123}s_1s_2s_3\): the single-port terms vanish by construction. The even part is spin-flip invariant, so the two partition functions are equal when joined to any zero-field exterior.

To detect the cubic term, add a ferromagnetic exterior bond \(J>0\) between ports \(x_1,x_2\), and attach a separate magnetic readout spin \(z\) to \(x_3\) with coupling \(J'>0\). Summing \(z\) leaves a constant in the denominator and gives \(\mathbb E[V_z\mid s]=\tanh(J')s_3\) in the numerator. The difference is nonzero: the cubic term times \(s_3\) contributes \(\sum_s e^{Js_1s_2}s_1s_2=8\sinh J\). The same effect reaches a longer isolated path with the usual product of bond transmissions. Thus the missing coefficient is a response channel, not merely an unobserved discrepancy between local weights.

This is a finite weighted native-graph counterexample to a two-point-only three-port matching rule, not evidence that this tuned patch occurs at uniform critical lattice couplings. A genuine three-port reduction must control the cubic coefficient in addition to the three two-point differences, or use the exterior correlations to show its contribution negligible.
