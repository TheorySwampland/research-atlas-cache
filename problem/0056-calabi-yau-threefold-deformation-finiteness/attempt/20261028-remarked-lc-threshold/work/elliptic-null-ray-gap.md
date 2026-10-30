# Elliptic base null rays: the semiampleness gap and a valid reduction

Date: 2026-10-30. Status: the warning against automatic semiampleness is retained. The fourth-batch proof, reconciled below, supplies the additional effective klt boundary from the actual Calabi–Yau fibration and proves the missing semiampleness in this setting. This note does not claim unrestricted fixed-seed selection.

Let f:Y→B be a smooth projective strict Calabi–Yau threefold with an elliptic fibration onto a smooth projective surface B. Suppose a numerical class D on B is nef, nonzero, D²=0, and c₂(Y)·f*D=0.

**Conditional proposition.** If some positive integral multiple of D is basepoint-free and defines a surjective morphism h:B→C with connected fibres, then g=h∘f:Y→C has general smooth fibre an abelian surface (assuming the generic fibre is connected and smooth). Indeed a general fibre F of g is a smooth projective surface, its normal bundle is trivial, and adjunction gives K_F=0. Its topological Euler number is c₂(Y)·[F]=m c₂(Y)·f*D=0. Among smooth projective surfaces with trivial canonical bundle, K3 has Euler number 24 and abelian surfaces have Euler number 0; thus F is abelian. The assertion requires a genuine morphism h, not merely a nef numerical ray. If the Stein factorization is needed, replace C accordingly; the generic fibre remains of the same type over an algebraic closure.

**Why the extra hypothesis matters.** On a rational surface obtained by blowing up nine suitably general points of a smooth plane cubic, the anticanonical curve E has E²=0 and is nef. If its degree-zero normal bundle O_E(E) is non-torsion, every |mE| consists only of mE: restriction to E has no nonzero sections, and the exact sequences 0→O((m−1)E)→O(mE)→O_E(mE)→0 give h⁰(mE)=1 inductively. Hence E is not semiample despite being integral, effective, nef, and isotropic. This familiar surface phenomenon rules out the inference 'nef square-zero on a rational base ⇒ a pencil' without an additional geometric input. In particular, a vanishing Chern pairing alone does not construct the desired second fibration.

For a relatively minimal elliptic Calabi–Yau fibration with section, when the standard discriminant/Chern formula c₂(Y)·f*D=12(-K_B·D) applies, the numerical kernel condition is (-K_B·D)=0. This identity does not imply that D is semiample. A possible next route is to prove torsion of O_E(E) (or directly finite generation of the section ring of D) from the *actual threefold fibration*, rather than from surface nefness. One must also distinguish a base class from a divisor in the full relative numerical kernel and verify that its pullback is nonzero.

Consequences for the main problem: the conditional abelian-surface fibration can enter the existing bounded-base-Chern model sector, but only after a genuine base morphism and the required marking compatibility are established. No global bound on the optimized lc threshold, no finite-model theorem outside a bounded sector, and no global deformation-finiteness claim follows from this note.

## Resolution using the actual fibration

The surface counterexample above rules out a numerical-only proof. It does not contradict [elliptic-kernel.md, Lemma 3](elliptic-kernel.md), which uses an additional geometric property of this particular base.

[Ambro, Theorem 0.2, restated as Theorem 4.1](https://arxiv.org/pdf/math/0308143), applied to the contraction from the smooth Calabi–Yau threefold, supplies an **effective** rational divisor \(\Delta_B\) with
\[
(B,\Delta_B)\ \text{klt},\qquad K_B+\Delta_B\sim_{\mathbb Q}0.
\]
Strictness of the threefold also forces \(h^1(\widetilde B,\mathcal O)=h^2(\widetilde B,\mathcal O)=0\) on a resolution of the base, by pullback of holomorphic forms. Hence \(\chi(\mathcal O_{\widetilde B})=1\).

For a nonzero nef Cartier multiple \(D\) of the rational isotropic class, surface Riemann–Roch therefore gives
\[
\chi(mD)=1-\tfrac m2K_BD
        =1+\tfrac m2\Delta_BD\ge1.
\]
For large \(m\), Serre duality and intersection with an ample class give \(h^2(mD)=0\). An effective \(E_B\sim mD\) follows. A sufficiently small rational \(\epsilon>0\) makes
\[
(B,\Delta_B+\epsilon E_B)\ \text{klt},\qquad
K_B+\Delta_B+\epsilon E_B\sim_{\mathbb Q}\epsilon mD
\]
nef. [Surface log abundance, Fujino, Theorem 6.1](https://www.math.kyoto-u.ac.jp/~fujino/logsurface27.pdf), proves semiampleness. The resulting actual morphism gives precisely the abelian surface pencil described in the conditional proposition. The detailed proof allows a normal klt base and a genus-one fibration without a section.

The nine-point non-torsion example cannot carry this additional effective klt log Calabi–Yau boundary: clearing denominators would put a multiple of that boundary in \(|-mK_B|=\{mE\}\), forcing coefficient one on \(E\), which is not klt. Thus the actual threefold geometry excludes that example from the base situation used by the proof.

This establishes the auxiliary fibration needed in the bounded-base-Chern theorem. It still gives no uniform bound on that Chern value across all ordinary smooth models.

