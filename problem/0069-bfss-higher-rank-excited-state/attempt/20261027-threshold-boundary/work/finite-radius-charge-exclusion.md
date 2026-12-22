# A penalty-free finite-radius test for physical positive point spectrum

Date: 2026-10-28. Cache batch: 008. Status: a proved sufficient exclusion and multiplicity criterion, conditional on a stated first-moment budget for the actual energy eigenspaces. No numerical budget, finite-matrix inequality, or BFSS exclusion interval is established.

## What is being tested

Use the original undeformed physical Hamiltonian \(H_N=Q^2\), with all sixteen supercharges, both parities and every rotation type. The [spatial enclosure](spatial-charge-enclosure.md) defines on \(B_{2R}\) the full Dirichlet **charge-residual form**

\[
\mathfrak q_{R,a}[v]=\|(Q-a)v\|^2,
\qquad v\in H^1_0(B_{2R};F_N)^{SU(N)},
\tag{1}
\]

and its min--max values \(\nu_{R,k}(a,0)\). All charge output is retained. This is not the square of a projected first-order charge and is not a Hamiltonian with an imposed valley boundary.

The companion note proves a convergent finite lower and upper enclosure for (1), at **zero penalty**, using complete Dirichlet-Laplacian spectral spaces. In particular, for its constants at \(\tau=0\),

\[
\boxed{
\ell_{R,L,k}(a):=
\max\!\left\{0,\min\!\left[
\left(1-\frac{2A}{h}\right)\underline\mu_{R,L,k}(a,0)
-\frac{2B}{h},\frac h2\right]\right\}
\le\nu_{R,k}(a,0),
}
\tag{2}
\]

where \(h>2A\), \(\underline\mu\) is a certified lower eigenvalue bound of the full finite form matrix, and

\[
\begin{gathered}
c_N=4\sqrt{2N(N^2-1)},\quad C=2a^2+2c_NR,\\
V=16R^4+2c_NR+8|a|R^2,\quad A=16a^2,\\
B=AC+2V^2,\qquad h=L_+/2-C.
\end{gathered}
\tag{3}
\]

The upper-enclosure reference frequency \(L_+\) is a certified lower bound for the omitted scalar Dirichlet kinetic spectrum. The high-frequency remainder is fully accounted for by (2)--(3). No physical eigenstate moment is needed to prove that finite enclosure.

## Moment premise only for the atom implication

For a fixed physical energy e>0 assume

\[
\|(1+|X|^2)^{1/2}u\|\le C_*\|u\|
\quad\text{for every }u\in\ker(H_N-e),\qquad C_*\ge1.
\tag{4}
\]

The requirement is on the whole eigenspace, not on one chosen basis. For the complete SU(3) band \(0<e\le M\), the inherited [zero-accumulation note](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-zero-accumulation.md), equation (3), supplies such a qualitative \(C_M\). Its value and its research proof chain have not been independently certified here. At other ranks this note asserts no band-wide moment theorem.

Set \(a=\sqrt e\), and restrict first to the positive charge eigenspace \(\mathscr E_a=\ker(Q-a)\). On that space (4) applies because \(Qu=au\) implies \(u\in D(Q^2)\) and \(H_Nu=e u\).

Take the companion's physical radial cosine cutoff \(\chi_R\), equal to one for r<=R and zero for r>=2R, with \(|\nabla\chi_R|\le\pi/(2R)\). For any \(u\in\mathscr E_a\),

\[
\|\chi_Ru\|^2
\ge\left(1-\frac{C_*^2}{1+R^2}\right)\|u\|^2.
\tag{5}
\]

Indeed the lost mass is supported on r>R, where \(1+r^2\ge1+R^2\). The full residual is exactly \((Q-a)\chi_Ru=[Q,\chi_R]u\). The kinetic Clifford symbol gives

\[
\|(Q-a)\chi_Ru\|^2
=\tfrac12\int|\nabla\chi_R|^2|u|^2
\le\frac{\pi^2 C_*^2}{8R^2(1+R^2)}\|u\|^2.
\tag{6}
\]

Local ellipticity of Q puts u in \(H^1_{\rm loc}\), so \(\chi_Ru\in H^1_0(B_{2R})\). This use of the charge form is legitimate even if the extension by zero does not belong to the global Hamiltonian operator domain. No derivative of u enters the right side of (6).

For \(1+R^2>C_*^2\), the cutoff map is injective on \(\mathscr E_a\). Its full image has residual Rayleigh quotient bounded by

\[
\boxed{
\Theta_R(C_*)=
\frac{\pi^2 C_*^2}{8R^2(1+R^2-C_*^2)}.
}
\tag{7}
\]

If \(r_a=\dim\mathscr E_a\), min--max therefore gives

\[
\boxed{\nu_{R,k}(a,0)\le\Theta_R(C_*)\quad(1\le k\le r_a).}
\tag{8}
\]

If \(\mathscr E_a\) were infinite dimensional, its injective image would give arbitrarily large finite trial spaces with the uniform Rayleigh bound (7), contradicting compact resolvent of (1). Thus (4) itself suffices for finiteness of this eigenspace. No independent rank-finiteness premise is needed in (8).

This is a physical cutoff estimate for the *original* eigenvector. The squared charge residual forced by an atom is \(O(R^{-4})\), using only its first spatial moment. It is not an assumption that all approximate eigenvectors have a bounded moment.

## Use the complete supersymmetry multiplicity

At e>0 the normalized sixteen supercharges represent \(\mathrm{Cl}_{16}(\mathbb C)\cong M_{256}(\mathbb C)\) on the complete physical eigenspace. A fixed normalized generator has positive and negative eigenspaces of equal dimension 128 in each irreducible 256-dimensional block. Consequently

\[
\dim\ker(H_N-e)=256m_e,\qquad
r_{\sqrt e}=\dim\ker(Q-\sqrt e)=128m_e.
\tag{9}
\]

The conclusion concerns the actual eigenspace, not the finite matrices. The single-charge residual form and its finite cutoff need not preserve superspin or have exact multiplicity 128.

Combining (8)--(9) proves the following one-radius sufficient test:

\[
\boxed{
\nu_{R,128}(\sqrt e,0)>\Theta_R(C_*)
\quad\Longrightarrow\quad e\notin\sigma_p(H_N).
}
\tag{10}
\]

It is enough to certify the **128th** local form eigenvalue above the threshold; requiring the first one to exceed it is stronger than necessary. This uses the full physical Clifford space and all charge partners. A one-parity or hand-selected angular truncation cannot be inserted into (10).

More generally a strict bound \(\nu_{R,k}(\sqrt e,0)>\Theta_R(C_*)\) implies

\[
\boxed{
\dim\ker(H_N-e)
\le256\left\lfloor\frac{k-1}{128}\right\rfloor.
}
\tag{11}
\]

This is an upper bound for one exact energy, not a bound on the sum over arbitrarily close distinct energies. The same result follows from the finite lower bound (2) when it strictly exceeds (7). Thus the implication can be checked using one finite radius, one complete finite reference form, and explicit tail constants. It does not require taking \(\tau\downarrow0\) or computing a shrinking-height resolvent limit.

## A sound whole-interval certificate

Let \(0<E_-\le E_+\le M\), and suppose a valid number \(C_M\) in (4) is available uniformly for the complete SU(3) band. Choose one radius satisfying \(1+R^2>C_M^2\). Let finitely many charge intervals \([a_j-h_j,a_j+h_j]\) cover

\[
J=[\sqrt{E_-},\sqrt{E_+}].
\]

At each center, obtain a genuine finite lower enclosure \(\ell_j\le\nu_{R,128}(a_j,0)\) from (2), including all arithmetic and reference-frame errors. The square-root min--max Lipschitz inequality gives

\[
\left|\sqrt{\nu_{R,128}(a,0)}-
\sqrt{\nu_{R,128}(b,0)}\right|\le|a-b|.
\tag{12}
\]

It follows by viewing the form as the squared norm of \((Q-a)u\) on a fixed Dirichlet domain and applying min--max in both directions. Therefore

\[
\boxed{
\min_j(\sqrt{\ell_j}-h_j)_+^2>\Theta_R(C_M)
\quad\Longrightarrow\quad
\sigma_p(H_3)\cap[E_-,E_+]=\varnothing.
}
\tag{13}
\]

A finite collection of sampled energies without the h_j error is not a continuous-interval certificate. Likewise, choosing a plausible numerical value for \(C_M\) is not enough: the premise must have a proof or independent certified bound.

The known qualitative existence of \(C_M\) does not evaluate (13). Neither \(C_M\), the required finite eigenvalues, nor a strict margin has been computed here.

## A quantitative converse moment requirement

There is also a useful statement without choosing an upper moment budget. Let \(Qu=au\), \(\|u\|=1\), and let \(m(u)=\langle u,(1+r^2)u\rangle<\infty\). Equations (5)--(6), using the actual moment m(u), imply for every R>0

\[
\boxed{
m(u)\ge
(1+R^2)\frac{\nu_{R,1}(a,0)}
{\nu_{R,1}(a,0)+\pi^2/(8R^2)}.
}
\tag{14}
\]

When m(u)<1+R^2, this is obtained by rearranging the cutoff Rayleigh inequality. When m(u)>=1+R^2, the bound is automatic. The function of \(\nu\) on the right is increasing, so the certified finite lower bound (2), with k=1, can be substituted. This derives a necessary lower moment from actual local spectral information; it does not provide the missing upper band moment.

For a positive-energy eigenspace with a finite uniform moment, (8)--(9) also force

\[
\limsup_{R\to\infty}R^4\nu_{R,128}(\sqrt e,0)
\le\pi^2 C_*^2/8.
\tag{15}
\]

Thus an analytically proved divergence of this quantity would exclude such an atom. No divergence or continuum lower rate is established in this batch. In particular \(\nu_{R,128}=O(R^{-4})\) is only a necessary condition for an atom, not a converse theorem: sufficiently small local residuals can still escape as R grows unless tightness is controlled. The previous compact-persistence criterion retains that separate obligation.

## Evidence boundary

The new completed result is the explicit fixed-radius cutoff implication (7)--(13), together with a finite lower enclosure of its local quantity supplied by the companion note. The standard Dirac product rule, local ellipticity, min--max and the 256-dimensional positive-energy Clifford representation are used at their stated scopes. The only research-chain assumption in complete-band SU(3) exclusion is the stated whole-eigenspace first moment.

No numerical example or auxiliary model was needed. No BFSS local matrix was diagonalized, no real energy interval was excluded, no positive charge eigenvector was constructed, and the original all-rank unbounded positive point-spectrum assertion remains unresolved. The useful next task is to derive an actual strict lower bound for the local physical matrix or establish a persistent compact branch, rather than treat this criterion as if its hypothesis were already met.
