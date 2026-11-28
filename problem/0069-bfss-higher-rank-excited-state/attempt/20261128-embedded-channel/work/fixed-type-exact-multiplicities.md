# Exact fixed-type multiplicities and a sector correction

This note evaluates the finite Weyl-character formula for the two candidate parent types. All arithmetic is integer weight-multiplicity arithmetic; no spectral numerics are used.

**Correction on continuation.** The table below has been reproduced by the saved [exact integer character script](fixed_type_multiplicity.py). Its interpretation as independent radial subblocks was incorrect: the complete shape kinetic operator has explicit nonzero couplings between the indicated parent branches, proved in [branch transport](branch-transport-audit.md). The original \((9,9,9,0),C=+1\) actual matching diagnostic remains fixed; \((6,6,6,0)\) is only an auxiliary local probe. Physical color conjugation must be imposed separately.

## Exact coefficient computation

Use the chirality-resolved parity characters and the D4 Weyl-alternation formula in [fixed-type-exact-multiplicity.md](fixed-type-exact-multiplicity.md). To make the finite computation reproducible, each factor is expanded in the doubled orthogonal weight lattice:
- vector weights are \(\pm2e_i\);
- half-spin weights are the eight sign vectors \((\pm1,\pm1,\pm1,\pm1)\) of the prescribed parity;
- convolution counts tensor-product weights with integer multiplicity;
- the parity projector is the half-sum/difference of the two signed convolutions;
- the final multiplicity is the alternating sum over the 192 even-signed permutations.

For fixed parent weight \(\mu\), the Weyl sum has only finitely many potentially nonzero \(l\): in every Weyl term the coordinate carrying \(l+3\) must leave a weight within the coordinate support of the finite fiber. Thus the displayed zero results below are exhaustive, not a cutoff in an unbounded search.

## The previous diagnostic type is absent from the three principal fibers

For \(\lambda=(9,9,9,0)\), every Spin(8) parent branch is \(\mu_r=(9,9,r,0)\). The coefficient formula gives
\[
\boxed{
\mathsf M_{r,l}^{(3,3),+}
=\mathsf M_{r,l}^{(3,4),+}
=\mathsf M_{r,l}^{(4,3),+}
=\mathsf M_{r,l}^{(4,4),+}=0
\quad(0\le r\le9,\ l\ge0).
}
\tag{1}
\]
Odd parity also vanishes. The reason is visible before the full sum: the large Weyl-numerator coordinate can be assigned to at most one of the first two parent coordinates; the other then requires a fiber weight exceeding the maximum available from at most eight \(U_\pm\) factors. The exact Weyl sum confirms that no cancellation subtlety has been mistaken for a nonzero multiplicity.

**Consequence:** the \((9,9,9,0)\) sector is not a useful diagnostic for the three principal collinear occupation fibers \(P,T_+,T_-,D\). No normal Taylor order rescues it there. This does not imply absence from higher occupation bands or from the full BFSS Hilbert space. It does invalidate using the previous three-band crossing program in that parent type.

## Auxiliary high-row type

The main repository already constructs the ordinary type
\[
\lambda_0=(6,6,6,0)
\]
in the decorated dark inclusion, with nontrivial stabilizer coefficient. The exact multiplicities for its Spin(8) branches \(\mu_r=(6,6,r,0)\) are as follows. Entries are \((l,\text{multiplicity})\); omitted entries are exactly zero.

\[
\begin{array}{c|c|l}
r&\text{block}&(l,m)\\
0&P&(6,1)\\
0&T_+&(5,15),(6,24),(7,16)\\
0&T_-&(5,15),(6,24),(7,16)\\
0&D&(4,120),(5,432),(6,676),(7,464),(8,140)\\
1&P&\varnothing\\
1&T_+&(5,12),(6,24),(7,12)\\
1&T_-&(5,12),(6,24),(7,12)\\
1&D&(4,144),(5,609),(6,944),(7,640),(8,160)\\
2&P,T_+,T_-&\varnothing\\
2&D&(4,36),(5,176),(6,296),(7,176),(8,36)\\
r=3,4,5,6& P,T_+,T_-,D&\varnothing
\end{array}
\tag{2}
\]
All odd-parity multiplicities vanish. In particular, the \(r=0\) branch contains all four principal blocks; the \(r=1\) branch has no long-pair source; and the \(r=2\) branch is supported only in the double-short block.

The maximum possible \(l\) in this calculation is bounded a priori: the Weyl term containing \(l+3\) must leave a fiber weight with each coordinate bounded by \(n\le8\), while every coordinate of \(\mu_r+\rho\) is at most 9. Hence \(l\le14\) for a nonzero term. The table's search through this full finite range is exhaustive.

## What this changes

The absence result concerns only this low occupation model. It does not change the fixed sector and complete admitted dimer spectrum in the original matching problem. The pinned main repository already supplies nontrivial Spin(7) intertwiners for the auxiliary type \((6,6,6,0)\), including the triangle dark coefficient and the protected double-short alternative; the low-band support restriction itself was also already known there.

The labels in (2) diagonalize a local stabilizer restriction, not the complete shape Hamiltonian. In particular, \(r=0,1,2\) must be allowed to mix through the actual mechanical and fast connection. Moreover, in the physical negative-conjugation sector the genuine two-quantum long-pair observation is exactly absent by main batch 030. The later main batch 038–046 higher-pair preparation results and global-continuation obstruction already go beyond a further low-band compression. Such a compression is therefore not the next task toward the original matching kernel.

**Scope:** exact finite representation multiplicities. The overextended sector replacement and branchwise-decoupling claims are corrected above. This is not a crossing-kernel computation, radiation injectivity, an embedded eigenstate, or a positive-point-spectrum bound.
