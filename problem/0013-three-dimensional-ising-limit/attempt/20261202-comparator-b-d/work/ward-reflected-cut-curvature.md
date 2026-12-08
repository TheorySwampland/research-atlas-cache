# Reflected magnetic probes: exact odd cut cancellation and the first even defect

Take the original periodic transverse cylinder, \(P=T/\lambda_{\max}\), and let \(Q\) be the unscaled, real skew-adjoint native flat shear current. Let \(U\) be reflection of the longitudinal tangential coordinate. Suppose the fixed single magnetic source state \(\varphi_k\) has one tangential momentum in that direction and comes from a real transverse profile even under this reflection (for example a plane Fourier mode with zero momentum in the other tangent). Then \(U\varphi_k=\overline{\varphi_k}\), with a choice of origin on the reflection plane. Use this same state on both sides of the cut, in the complex scalar product. This corresponds to the usual antisymmetric cosine-sine cross test on the two reflected real profiles.

At fixed total depth \(2m\), consider the native amplitude at displacement \(j\) from the central cut:
\[
 B_m(j)=\frac{1}{\mathrm i a}
       \langle\varphi_k,P^{m+j}Q P^{m-j}\varphi_k\rangle ,
 \qquad |j|\le m .
\]
Since \(U\) commutes with \(P\), \(UQU^{-1}=-Q\), and \(P,Q\) are real, the scalar numerator is purely imaginary. Skew adjointness exchanges \(j\) and \(-j\) with a minus conjugation, hence \(B_m(j)=B_m(-j)\) exactly. In particular the first centered displacement and every odd centered difference vanish in these original 3D probes, without scaling assumptions. The endpoint generator is constant in \(j\).

## An even-displacement test on the original cylinder

Set \(F=P^{-1/2}[Q,P]P^{-1/2}\), the [three-site transfer operator](flat-shear-conservation-defect.md). For the reflected probes,
\[
 B_m(1)-B_m(0)
   =\frac{1}{2\mathrm i a}
      \langle\varphi_k,P^{m-1/2}[F,P]P^{m-1/2}\varphi_k\rangle .
 \tag{1}
\]
Indeed average the \(j=+1\) and \(-1\) numerators, subtract the midpoint, then factor the remaining operator \(P^2Q-2PQP+QP^2=[P,[P,Q]]=P^{1/2}[F,P]P^{1/2}\). Thus the **first visible** cut-motion error in the matched reflected test is a double commutator, rather than the odd part of the difference from the two outward moves. This is not a claim that the one-sided difference vanishes.

A useful signed estimate follows directly if one can bound the relevant buffered commutator. Let \(B(j)\) be as above and \(\Delta^2B(j)=B(j+1)-2B(j)+B(j-1)\). At general \(j\) the same factorization (without midpoint symmetry) inserts \([F,P]/(\mathrm i a)\) between \(P^{m+j-1/2}\) and \(P^{m-j-1/2}\). Evenness gives the exact discrete integration formula
\[
 B(j)-B(0)=\tfrac j2\Delta^2B(0)
                  +\sum_{k=1}^{j-1}(j-k)\Delta^2B(k),\quad j\ge1 .
 \tag{2}
\]
For a positive fixed buffer and \(|j|\le d/a\), an unscaled buffered bound \(o(a^3)\) on this second commutator suffices for agreement with the midpoint uniformly. In the energy basis for \(H_a\), on bounded energies the double commutator gains two factors of \(a\) times the square of the energy difference. But for the native insertion \(Q/a\), obtaining a vanishing signed matrix element after this weighting remains the estimate to prove. Nearly equal energies are suppressed automatically; nonzero energy differences are not.

## Why the midpoint alone does not calibrate the reflected channel

Even if all central cuts at all total depths are calibrated, that information alone need not determine the displacement test. For a transfer Hamiltonian with three energies \(E-d,E,E+d\), \(E>d>0\), let the state have equal real coefficients on the three energy vectors. At fixed nonzero momentum write the unscaled generator in units of \(\mathrm i a\), and add a real symmetric defect with entries \(D_{-,+}=D_{+,-}=1,\ D_{0,0}=-2\), and all other entries zero (use the opposite sign in the conjugate momentum sector). The perturbed reflected amplitude adds
\[
 2e^{-2m_{\rm phys}E}\bigl(\cosh(2d\,j_{\rm phys})-1\bigr)
\]
up to the fixed squared coefficient of the state. It is zero at every midpoint and nonzero at every nonzero displacement. The two off-diagonal energies and the central diagonal share the same total energy in the midpoint test. This is a calibration counterexample, not a claim that those levels occur in the Ising spectrum.

For actual magnetic probes, one should include displaced cuts at identical total separation and use (1)–(2) to look for a signed estimate in the reflection-even displacement sector. This removes odd contributions exactly, but leaves the common amplitude and the compact return surface to be checked.
