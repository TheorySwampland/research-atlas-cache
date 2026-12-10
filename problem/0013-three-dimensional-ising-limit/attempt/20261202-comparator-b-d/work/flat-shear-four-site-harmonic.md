# Four-site row has a strictly negative second-order shear harmonic

For four longitudinal sites at momentum \(k_x=\pi/2\), the [one-row perturbation formula](flat-shear-row-perturbation.md) has just one competing odd row state. Its current is the negative of the original one-flip current, and its magnetic matrix element is **strictly nonzero for all positive longitudinal and axial couplings**. Thus \(B/j_*<0\) wherever the one-flip band is isolated. The sign does not depend on resolving a tiny difference between coupled-row transfer calculations.

## Resolve the one-row sector exactly

Work in the \(X\)-spin basis and label a configuration by its subset of reversed spins. Write \(q=\exp[\operatorname{arctanh}(e^{-2\beta_z})]>1\), \(t=\tanh\beta_x\in(0,1)\), and discard common positive factors in the transfer. The square root of the axial transfer is then diagonal with entry \(q^{2-|S|}\) on subset \(S\). The in-row coupling flips an even subset. Its coefficients are
\[
 E=1+t^4,\qquad A=t+t^3,\qquad C=2t^2
\]
for the empty subset, an adjacent pair, and an opposite pair or the full subset, respectively. This follows by summing the two complementary edge sets with each even boundary on the four-cycle. In particular \(E-C=(1-t^2)^2>0\).

The two odd waves at \(k_x=\pi/2\) are the singleton wave \(\chi\) and the wave \(m\) of holes in the full subset. The transfer block between them has circulant coefficients \((C,A,C,A)\), which vanish at \(k_x=\pi/2\). The two diagonal blocks have Fourier coefficients proportional to \(E-C\). With \(\Lambda\) the raw even Perron value, the normalized eigenvalues are
\[
 \mu=\frac{q^2(E-C)}{\Lambda},\qquad
 \nu=\frac{q^{-2}(E-C)}{\Lambda}.
\]
In the hopping-current formula reversing every \(X\) sign reverses the hopping orientation, while preserving translation. Hence \(j_m=-j_*\ne 0\). The band-isolation condition holds for sufficiently small positive \(\beta_x\) at fixed \(\beta_z>0\): at \(\beta_x=0\), every single reversal has normalized eigenvalue \(q^{-2}\), all multi-reversal states lie at or below \(q^{-4}\), and the one-reversal space at the given longitudinal momentum is exactly the row band. This gives a finite open perturbative regime without numerical gap tests.

## The apparent form-factor cancellation is impossible

Let \(v_0,v_4,v_{\rm a},v_{\rm o}\) be the positive normalized row Perron amplitudes per configuration (empty, full, adjacent pair, opposite pair). The Perron equation at the two even pairs of interest is obtained directly from the flip coefficients above. More explicitly, put \(D=E-C\) and \(S=C(q^2v_0+q^{-2}v_4)+4A v_{\rm a}+2C v_{\rm o}\). The raw transfer equations for the full, empty and opposite-pair configurations reduce to
\[
 (\Lambda-q^{-4}D)v_4=q^{-2}S,\qquad
 (\Lambda-q^4 D)v_0=q^2 S,\qquad
 (\Lambda-D)v_{\rm o}=S.
\]
For example, the four adjacent-pair states each differ from a fixed opposite pair by an adjacent pair, and the other opposite pair differs by the full subset. Since \(S>0\) and \(D>0\), the three equations give
\[
 v_4<q^{-2}v_{\rm o},\qquad v_0>q^2v_{\rm o}.
\]
The normalized spin insertion \(L_0\) factors as \(h\,K_{\rm row}^{-1/2} Z_0 K_{\rm row}^{1/2}\). Projecting onto the normalized hole and singleton waves gives, choosing both Fourier phases real and positive at site zero,
\[
 b_m=\frac{\nu}{2}(q^{-1}v_4-qv_{\rm o})<0,\qquad
 b_\chi=\frac{\mu}{2}(qv_0-q^{-1}v_{\rm o})>0.
\]
For each wave, the two adjacent-pair contributions cancel by phases \(i,-i\); the opposite-pair contribution has the phase \(-1\). In particular \(|b_m|\ge \tfrac{\nu}{2}(q-q^{-3})v_{\rm o}>0\). Since \(L_0\) is Hermitian, \(|a|=|b_\chi|\), and the coefficient therefore has the definite relative sign
\[
 \frac B{j_*}=-2\,|4 b_\chi b_m|^2
 \left[(\mu-\nu)^{-2}-(1-\mu\nu)^{-2}\right]<0.
\]

## Measure the harmonic without the odd orders

On transverse period divisible by four and at least eight, flip alternate rows. This conjugates \(H(g)\) to \(H(-g)\) and preserves the shear current. Transverse translation is conjugated to translation times global spin flip, so in the globally odd band the symmetry takes \(k\) to \(k+\pi\). Transverse reflection takes \(k\) to \(-k\) without reversing the longitudinal current. If \(F_k(g)\) is the diagonal shear expectation, the combination
\[
 \tfrac12(F_0(g)+F_\pi(g))-F_{\pi/2}(g)=4B g^2+O(g^4)
\]
is exactly even in \(g\). The \(0\)-versus-\(\pi\) difference alone misses the quadratic effect. This is a finite-row sign for a native shear diagnostic, not a bound at the isotropic critical coupling. The signed comparison against the endpoint shift still needs control on the actual buffered states.
