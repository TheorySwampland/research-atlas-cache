# A single cubical collar has almost area-order signed precision cost

The [common-image precision test](closed-collar-common-precision-probe.md) has signed quadratic endpoint error
\[
 [b(v)]^{\mathsf T}K_0 d_-(w)-[d_+(v)]^{\mathsf T}K_0 b(w),
 \quad b=d_++d_-,\quad d_\pm=P^{\pm1}-I.
\]
For the [cubical rewire](area-optimal-closed-collar.md), this is \(O(\chi_R R^{-3}(1+\log R))\) before division by \(2a\). This improves the translated average, and applies to one collar. It uses translation invariance of the **original** precision, not of the intermediate path.

## Work on a periodic host before exhaustion

Put the original critical model on an even torus of side \(N\gg R\) and the same permutation strictly inside a fundamental cube. The raw precision \(K_0\) is a Fourier multiplier with norm uniformly bounded by the independent-set conditioning estimate. For either image \(z=G_0 f\) or \(G_0 g\), use \(s=C\chi_R/(R A_R)\), \(A_R^2=R^3\chi_R\), as the bound on first differences in the region of the collar, with second differences bounded by \(Cs/R\). These bounds hold for \(N\) sufficiently large at fixed \(R\), with \(C\) independent of \(R\): transfer the differences to the smooth source, and use convergence of correlations on the finitely many sites involved. The critical infinite-volume Gibbs state is unique by vanishing plus magnetization and the monotone plus/minus coupling ([Aizenman–Duminil-Copin–Sidoravicius](https://arxiv.org/abs/1311.1937)), so periodic hosts give the same original law. The paths also give the original local perturbations in the thermodynamic limit: each path measure at fixed \(R\) is a bounded finite-bond tilt of the original law, with the bound allowed to depend on \(R\). No infinite-volume inverse is needed.

Write \(bz=b_{\rm bulk}z+b_{\rm turn}z\), by zeroing each part off its indicated support. Away from the four families of loop corners the forward and reverse steps are opposite. The bulk has amplitude \(Cs/R\) and \(O(R^3)\) sites; \(d_\pm z\) has amplitude \(Cs\) on \(O(R^3)\) sites. Consequently the bulk contribution to either pairing is \(O(s^2 R^2)\).

## Match the two factors in each frequency band

For each fixed \((x_2,x_3)\), there are at most four \(x_1\) positions in the corner set: the corner families lie in planes \(x_1\pm x_2=\mathrm{const}\). There are \(O(R^2)\) such fibers in the support. Write \(Q_{\le\lambda}\) for the Fourier projection onto \(|k|_\infty\le\lambda\). First projecting in \(k_1\) alone and using Parseval in the other coordinates shows
\[
 \|Q_{\le\lambda} b_{\rm turn}z\|_2^2
   \le C s^2 R^2(\lambda+N^{-1}).
\]
Indeed on each fiber the low-frequency Fourier coefficients of at most four entries of size \(Cs\) have squared modulus \(O(s^2/N)\) per mode. There are \(O(1+N\lambda)\) such modes.

For \(D=d_\pm z\), a shift by \(h e_i\) of length \(1\le h\le R\) gives
\[
 \|(\tau_{h e_i}-I) D\|_2^2\le C s^2 R^2 h .
\]
Where the step direction is unchanged, telescoping second differences costs at most \(Cs h/R\) per site in a volume \(O(R^3)\). Where the direction changes, the cost is \(Cs\) on at most \(CR^2 h\) sites. The latter count follows by telescoping the constant-step field: the exceptional edges for one lattice step are on a fixed collection of planar polygon boundaries, the turn sets, or the two caps, and number \(O(R^2)\); a path of length \(h\) encountering one of them is covered by \(h\) translates of that edge set. The bound also holds for \(h=O(R)\), with an enlarged constant, by the trivial norm estimate for \(h\ge R\).

For a dyadic band \(\lambda/2<|k|_\infty\le\lambda\), \(\lambda\gtrsim R^{-1}\), take \(H=\lceil C_0/\lambda\rceil\) with \(C_0\) an absolute large constant. At least one coordinate obeys \(|k_i|>\lambda/2\); the geometric sum of \(e^{ih k_i}\) shows that \(H^{-1}\sum_{h=1}^H|e^{ih k_i}-1|^2\ge c>0\) in that coordinate. Summing over coordinates, Parseval and the shift bound give \(\|Q_{\rm band}D\|_2^2\le Cs^2R^2/\lambda\). In the lowest ball \(|k|_\infty\le O(R^{-1})\), use \(\|D\|_2\le CsR^{3/2}\). The bound on \(b_{\rm turn}\) on the lowest ball is \(CsR^{1/2}\).

The product of the two norms is therefore at most \(Cs^2R^2\) in **every** band, including the lowest ball. Orthogonality and the multiplier property eliminate all off-band pairings. At most \(C(1+\log R)\) bands occur. The result follows since \(s^2 R^2=O(\chi_R/R^3)\). This argument does not assert any decay of the precision kernel in position space.

## What is paid

In Ward units the signed endpoint error is \(O((1+\log R)\chi_R/R^2)\). The usual degree estimate for the bare interaction part stays \(O(\chi_R/R^2)\). Thus if \((1+\log R)\chi_R/R^2\to0\), the connected precision path integrals with common original covariance images have the exact mixed limiting Ward response. This also holds on every subsequence with a fixed power deficit below \(R^2\) in susceptibility. The unknown factor \(K_{t,\pm}G_0\) inside the path remains: the Fourier multiplier argument here uses \(K_0\) only at the endpoints, and does not give a local insertion for the original interacting law.
