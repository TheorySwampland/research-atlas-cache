# One normalization for the neutral kernel and the charged line

The [Atlas formulation](source.md) is used, including the free CAR, the Krein adjoint and the sign in A.10. This section proves compatibility of the normalization conditions used in [neutral.md](neutral.md) and [line.md](line.md). Its analytical inputs from those files are **lower-order** estimates and identities for the extension at one order. The argument here does not use an adiabatic limit.

**Proposition.** For each \(m>0\) the time-ordered products on the full symbolic algebra can be chosen to satisfy A.1–A.10 and global charge conservation, with the following additional properties at all orders.

* For the connected numerical coefficient with \(h\) currents and all other entries \(\mathcal L\), remove overall momentum conservation. For \(h=0,2\) the coefficients of its isotropic expansion at joint zero through degrees \(4,2\), respectively, vanish. The degree-zero coefficient for \(h=4\) vanishes too.
* The connected one-charge coefficient with no marked current satisfies (L7) of [line.md](line.md), on both the electron and the positron shells. One real mass constant at each order suffices. Neither an off-shell derivative at the mass shell nor the zero-momentum normalization of a charged self energy is imposed.

The construction is independent of the sector measures, profile, switching and test vectors. The proposition supplies a scheme. The all-order estimates and limiting identities of the modified series require separate arguments.

## Convention and source

The relative extension is motivated by the old QED unit `qed-modified-scattering-adiabatic-limit-2/work/joint-normalization.md`. We only use the scalar mass condition of the present attempt. We use [Duch, 1906.00940v3, §2.2](https://arxiv.org/pdf/1906.00940v3#page=10) for the axioms, and [Duch, 1801.10147v2, §2](https://arxiv.org/pdf/1801.10147v2#page=8) and [§4.3, N.FE](https://arxiv.org/pdf/1801.10147v2#page=47) for the graded formalism and basic-field deletion. The proof of the Ward step below uses the mechanism of [Dütsch–Fredenhagen, Appendix B, in particular (B.13)–(B.25)](https://arxiv.org/pdf/hep-th/9807078v2#page=28). In their (3.10)–(3.11) the infinitesimal gauge action on \(\psi\) is \(i\psi\), so multiplying by \(i\) gives \(-\psi\), as in A.10. The earlier Duch v2 paper prints a different prefactor and charge convention in N.W. We use the explicit Atlas identity and check its signs directly.

Write \(\omega\) for the vacuum functional, \(t_n=\omega T_n\), and
\[
 F=\gamma^\mu A_\mu\psi,\qquad \bar F=\bar\psi\gamma^\mu A_\mu.
\]
We specify the graded Wick convention to avoid an ambiguity in component calculations. Complementary free fields in A.5 are extracted with the Koszul sign of the ordinary Wick expansion, as in the prescription immediately following (2.3) of Duch v2. Equivalently take a copy \(z\) of the field symbols, supercommuting with the original ones, expand
\[
 \omega T_n\big(B_1(\phi+z),\ldots,B_n(\phi+z)\big)
 \tag{S1}
\]
by graded multilinearity in the original symbols \(\phi\), and replace each monomial in \(z\) by the corresponding normal product. The notation \(\omega T_n\) on this right side denotes the numerical multilinear data \(t_n\). This prescription automatically accounts for multiplicities and signs. Coefficients of odd insertions can themselves be taken odd in an auxiliary exterior algebra to make the whole source even. Comparing coefficients recovers all graded formulae. Derivatives of symbols used below are left graded derivatives.

For a component formula fix the same ordering for \(A^{s_j}\) and the written product of left derivatives defining \(B_j^{(s_j)}\), with the rightmost derivative acting first. Let \(m_j\) count the odd factors extracted at \(j\), and let \(r_j=|B_j|-m_j\bmod 2\) be the residual parity. In the order \({:}A^{s_1}(x_1)\cdots A^{s_n}(x_n){:}\) the factor multiplying the product of the **separately evaluated** left derivatives in A.5 is
\[
                (-1)^{\sum_j \binom{m_j}{2}+
                           \sum_{i<j}r_i m_j}.
\]
The first sum reverses the odd derivative order within a slot when the complementary monomial is moved to its left. The second moves each complementary monomial past the preceding residual slots. This proves the equivalence with (S1) by expansion on ordered monomials. A convention using the reverse derivative order includes the first sum in the derivatives themselves. With the displayed convention, for even whole arguments the exponent reduces modulo two to \(\binom{\sum_jm_j}{2}\). These signs concern extraction, independently of the sign in permuting the whole arguments.

There is a shorthand in the sentence following (2.3) about even arguments which should be read with care. Exchanging two even **whole** entries has positive sign. If instead one first evaluates left derivatives separately in each slot and then moves the complementary odd fields past the residual fields, these movements still carry signs. For example \(\partial_{\bar\psi}\mathcal L=F\), \(\partial_\psi\mathcal L=-\bar F\). The term leaving \(\bar\psi_1,\psi_2\) outside the expectation in the product at distinct vertices has coefficient \(+t_2(F_1,\bar F_2)\) from the two summands \(\bar z_1 F_1,\bar F_2 z_2\) of (S1). Dropping the extraction sign from the separately evaluated left derivatives would give its negative, contrary to ordinary Wick contraction already off the diagonal. Throughout the proposition A.5 means the graded Wick expansion fixed by ordinary Wick contraction. No alternative sign rule is added to it.

## Relative extension on the full algebra

Induct on **the number of entries**. The empty and one-entry values are fixed by A.1. For \(n\ge2\) assume the axioms, symmetries and stated normalizations for all smaller numbers of entries. Assume also their consequent isotropic neutral estimates (7) of [neutral.md](neutral.md) and single-line estimates (L3) of [line.md](line.md). At the new order all corrections in the proof are corrections of numerical vacuum coefficients, propagated by (S1). This is important for the current and mass slots.

Here are details of the ordinary causal extension used in this induction.

1. Treat the unit by deletion. Off the total diagonal, split the labelled points into two groups on open patches as in A.4 and take the product of the two lower time-ordered products. For example a future timelike linear functional can be chosen to separate its maximal value on the distinct points from the others, ordering the two groups. A.4 and graded locality give equality on overlaps. For two splittings refine by their intersections. The two middle groups which have exchanged order are mutually spacelike and commute with the required grading. Locality of lower products at mutually spacelike groups follows from their Wick expansions. Wick expansion of each causal product reproduces (S1) off the diagonal. Vacuum cross contractions are positive-frequency two-point functions.
2. In \(4(n-1)\) relative variables the off-diagonal numerical distribution has scaling degree at most \(\sum_i\dim B_i\). For clarity, on each fixed relative annulus use a finite smooth partition of the causal patches. In a term with cross contractions use independent relative coordinates for the two factors and a displacement between their centers. The lower rescaled distributions have bounded seminorms after multiplication by their dimension powers times any extra positive power, by the induction bound and uniform boundedness on Schwartz tests. In a cross contraction at scale \(\ell\), rescale shell momentum by \(k\mapsto\ell k\). The shell measure gives \(\ell^{-2}\), a spinor numerator at most one more inverse power, and differentiated fields give their indicated inverse powers. These are exactly the costs of the two removed symbolic field dimensions. The remaining rescaled masses lie in \([0,m]\) for \(0<\ell\le1\). The shell measures with these masses have uniform polynomial growth since \(d^3k/\sqrt{|\vec k|^2+M^2}\le d^3k/|\vec k|\). Finite test derivatives in either lower set of relative variables cost only powers of the rescaled momenta. Fourier decay in the relative displacement controls every such power, since the cross energies all have the same sign and their sum controls each individual momentum. This proves the bound on the annulus, including simultaneous lower coincidences. The unscaled causal products are tempered by the same positive-energy argument. Smooth homogeneous angular partitions outside a ball preserve temperedness there.
3. Extend at the origin with the indicated scaling bound by [Brunetti–Fredenhagen, Theorems 5.2 and 5.3](https://arxiv.org/pdf/math-ph/9903028#page=23). In this application one can subtract test jets at zero through the nonnegative integral orders at most \(\omega_B=\sum_i\dim B_i-4(n-1)\), with a compact bump, and sum on shrinking dyadic annuli. The remaining positive Taylor power makes the sum converge. This changes nothing at infinity. Translation-invariant differences between extensions have the form

    \[
     P(\partial)\Delta_n,\qquad
     \Delta_n=\prod_{i=1}^{n-1}\delta^4(x_i-x_n),\qquad
     \deg P\le \omega_B .
     \tag{S2}
    \]

    A negative upper bound leaves no adjustment. Translation-invariant numerical coefficients give operator-valued tempered distributions on the stipulated \(\mathcal D_0\) by the Wick multiplication theorem [Duch v2, Theorem 2.1](https://arxiv.org/pdf/1801.10147v2#page=11). The ghost factors are spectators.

4. Work on finite-dimensional spaces of symbols of each fixed canonical dimension, with all components included. Average over permutations with grading and over global charge rotations. The latter forces the vacuum coefficient to vanish unless the total charge is zero. Covariant extension under the connected Lorentz cover can be seen directly. The span of the orbit of a lift of the covariant off-diagonal tensor lies in that lift plus the finite-dimensional ambiguity (S2), with tensor indices included. The class modulo the ambiguity is invariant. Complete reducibility of finite-dimensional representations of the real semisimple Lie algebra of \(SL(2,\mathbb C)\) gives an invariant lift, also invariant under the connected group. This uses only an invariant complement in a finite-dimensional representation. Charge conjugation and parity can be imposed by finite averaging, preserving connected covariance. The unit rule and the basic-field prescription below are already covariant. The same construction applies for every degree tuple. There are finitely many field components and only finitely many jet monomials of bounded dimension. Values on the distinguished subspaces spanned by \(\mathcal L,J,F,\bar F\) can therefore be adjusted independently in (S2) by taking equivariant complements at each label, keeping the unit and basic slots separate. The subspaces are stable under the indicated symmetries after including conjugates. Permuting the arguments transports the same adjustment to permuted slots.
5. Use (S1) to define every operator coefficient. In particular a numerical slot with larger field content cannot enter the Wick expansion of a smaller one. Off the diagonal the result agrees with the original products by step 1. At the same order the symmetry constraints, Ward equation with fixed lower right side, and the restrictions on local changes are affine. The anti-chronological operation is affine at this order because the inverse-series coefficient is linear in the new term plus products of lower terms. The latter obey the scaling bound by the same cross-contraction argument, with all factors ordered. For several factors a cumulative energy sum across each successive cut controls all the crossing momenta, so Fourier decay in the independent center differences suffices.

This procedure leaves no obligation to extend the interaction algebra to a larger algebra after taking an infrared limit. The full symbolic algebra is handled at the same inductive step.

## Basic-field slot

For a generator \(a\) let \(P_{aC}(x-y)\) be its free chronological contraction with the generator \(C\). For derivatives of generators use the corresponding distributional derivatives of the basic propagators. This is an admissible convention for the additional derivative slots. A.9 is implemented in the vacuum coefficient by
\[
 t_n(a(x),B_1,\ldots,B_{n-1})
  =\sum_{j,C}(-1)^{|C|\,\sum_{i<j}|B_i|}
     P_{aC}(x-x_j)\,
     t_{n-1}(B_1,\ldots,\partial_C B_j,\ldots,B_{n-1}).
 \tag{S3}
\]
Here \(|\cdot|\) is fermion parity, \(B_j\) is at \(x_j\), and only the matching generator components contribute. At two generator entries this means the fixed free contraction. The variables \(x-x_j\) and the relative coordinates of the remaining labels are independent, so each term is a tensor product in those coordinates. Its scaling bound follows by adding \(\dim a+\dim C\) to the lower bound with \(\dim C\) removed. If more than one generator can be deleted, the successive formulae agree. Either two generators contract together, or each contracts into the remaining entries. In the second case interchanging graded derivatives at a common entry has precisely the sign of interchanging the deleted generators. Off the total diagonal (S3) follows by deleting inside a causal factor or contracting across the factors. A cross propagator equals the appropriately ordered free contraction on the patch, also for derivatives. The rule thus defines a compatible extension. It places no restriction on a new numerical slot without a basic entry. Its full operator version has also the uncontracted free generator, by (S1).

## Neutral jet before the charged normalization

Consider the time-ordered connected vacuum kernels for \(h\) currents and \(n-h\) interactions. Odd \(h\) disappears by charge conjugation. For even \(h\) their allowed local degree is \(4-h\). We explain the induction here to specify exactly where a new-order hypothesis is used.

Before imposing any neutral jet at this order, the proper cuts in (6) of [neutral.md](neutral.md) are built from **lower** time-ordered and anti-time-ordered products. Near joint zero the cut with a massive cross particle has empty support by positive energy. In a connected cut of \(c\ge2\) lower components and \(r\ge c-1\) cross photons every component has an even number \(h_j\ge2\) of current ports. The independent injection count gives degree
\[
 \sum_j d_{h_j}+2r-4(c-1)\ \ge\ 6,\qquad
 d_2=4,\quad d_a=a\quad(a\ge4\text{ even}).
 \tag{S4}
\]
Indeed each \(d_{h_j}\ge4\) and \(r\ge1\). These are tested estimates up to powers of logarithms. The counts, connected reduction and isotropic splitting with \(W=sI\) are given in (5)–(8) of that file. In particular, through degree \(4-h\) for \(h=0,2,4\) there is a unique polynomial jet in the relative momenta. This assertion uses neither new-order unitarity nor new-order transversality. It follows by splitting the lower cut and adding a smooth function. Uniqueness under isotropic testing makes the jet covariant and symmetric under the appropriate label permutations.

Subtract the jet through degree \(4-h\) for each of these \(h\). Equation (S2) permits exactly those terms. A change of an \(n\)-point numerical coefficient changes its connected part by the same amount because subtracted partitions have smaller blocks. No charged coefficient has had its mass value prescribed in this operation.

In particular the neutral numerical Ward equation now follows at order \(n\). By A.4 and the lower identities its possible violation for a distinguished current is supported on the total diagonal, of polynomial degree at most \(5-h\). In the connected coefficient all disconnected subtractions have zero divergence by the lower Ward equations. The new divergence on isotropic tests is \(o(s^{5-h})\) for \(h=2,4\), from the jet subtraction and multiplication by the current momentum. A polynomial of the stated degree obeying this estimate is zero. For even \(h\ge6\) the degree is already negative. Odd \(h\) gives zero. This also covers the case of several identical current insertions, which cannot be treated by making an asymmetric counterterm for a chosen current.

## Relative Ward argument

### Primitive charged entry

Let \(x\) denote the distinguished current argument. For other entries \(B_j\) define the numerical anomaly
\[
 a(x;\mathbf x)=
 \partial_\mu^x t_n(J^\mu(x),\mathbf B)
  -\sum_j\mathbf q(B_j)\delta^4(x-x_j)t_{n-1}(\mathbf B).
 \tag{S5}
\]
It vanishes off the total diagonal. In each causal patch the divergence acts in the factor containing \(x\), the lower Ward equation gives its contacts, and contacts between the separated factors have empty support. For the vacuum equation this uses the lower **operator** Ward equation. The degree of the polynomial multiplying the total delta in (S5) is at most \(1+\omega_{(J,\mathbf B)}\). The contact on the right has the same bound, since adding its delta adds four to the scaling degree.

We need the zero of this polynomial when the distinguished momentum is zero. To prove it, smear the other variables on a compact set, take a temporal bump \(f\) equal to one on a slab containing the set in its interior and take a compact spatial bump equal to one throughout the causal influence of that set in the slab enlarged to contain \(\mathrm{supp}\,f\). Test in \(x\) with their product. In integrating by parts subtract the identically conserved distribution
\(\omega(J^\mu(x) T_{n-1}(\mathbf B))\).
On the spatial transition and the late time transition the difference vanishes by A.4. On the early time transition it is the expectation of the commutator of \(T_{n-1}(\mathbf B)\) with \(J^0(x)\). Its spatial integral is the corresponding commutator with the free charge \(Q\), whose vacuum expectation is zero. More explicitly, the free-field commutator is supported causally relative to each field in the Wick expansion, so enlarging the spatial bump does not affect this integral. At full spatial integration the equal-time CAR give \([Q,\psi]=-\psi,\ [Q,\bar\psi]=\bar\psi,\ [Q,A_\mu]=0\), and current conservation gives the same charge commutator at every time. This calculation can be carried out after smearing in time. It only uses the charge as a commutator, or equivalently the integrated free modes with \(Q\Omega=0\). The contact sum integrates to zero by global charge conservation of \(t_{n-1}\). Locality of \(a\) now implies \(\int d^4x\,a=0\) for arbitrary compact tests in the other entries. Hence its polynomial vanishes for distinguished momentum zero, with all other relative momenta arbitrary.

Omit basic and unit entries for the moment. By charge conservation there are \(r\) entries each of \(F,\bar F\), \(h\) currents **including** the distinguished one, and the remaining arguments are \(\mathcal L\). Since \(\dim F=\dim\bar F=5/2\), the degree of (S5) is at most
\[
                         5-h-3r .
 \tag{S6}
\]
The case \(r=0\) was settled above. For \(r\ge2\) the bound is negative. For \(r=1,\ h\ge2\) it is at most zero, and the integrated identity excludes a constant. Only \(r=h=1\) remains. There the polynomial is linear in the distinguished momentum with **constant** tensor coefficients, since it vanishes when that momentum vanishes. Equivalently
\[
                    a=C^\mu\partial_\mu^x\Delta_n.
\]
Subtract \(C^\mu\Delta_n\) in \(t_n(J^\mu,F,\bar F,\mathcal L,\ldots,\mathcal L)\), transporting the entry by graded symmetry. This is permitted by its degree-zero freedom. The current is unique in this tuple. The map from the constant correction to its divergence is injective, so the correction inherits covariance and the required symmetries from the anomaly. It leaves all neutral choices and the no-current mass slot unchanged. All entries on the right of (S5) have lower order.

### Ward equation with a basic argument

For clarity, collect any other insertions into \(\mathbf B\), making them even by auxiliary Grassmann coefficients when necessary. For the spinor contraction use the normalization
\[
 S(x-y)=t_2(\psi(x),\bar\psi(y))
   =\int\frac{d^4k}{(2\pi)^4}
       \frac{i(\slashed k+m)e^{-ik\cdot(x-y)}}{k^2-m^2+i0}.
\]
In particular \((\gamma\cdot\partial_x+im)S(x-y)=\delta^4(x-y)\) and \(\partial_\mu^x S(y-x)\gamma^\mu-im S(y-x)=-\delta^4(y-x)\). Let
\[
 U(x)=t(\psi(x),\mathbf B),\qquad V(x)=t(\bar\psi(x),\mathbf B).
\]
From (S3), writing \(t(\mathbf B;\partial_C B_j)\) for replacement of slot \(j\),
\[
 \begin{split}
  (\gamma\cdot\partial+im)U(x)
     &=\sum_j\delta^4(x-x_j)t(\mathbf B;\partial_{\bar\psi}B_j),\\
  (\partial_\mu V(x))\gamma^\mu-imV(x)
     &=\sum_j\delta^4(x-x_j)t(\mathbf B;\partial_\psi B_j).
 \end{split}
 \tag{S7}
\]
The sign in the second formula follows from \(t_2(\bar\psi_a(x),\psi_b(y))=-S_{ba}(y-x)\). Only the undifferentiated sub-polynomials are needed in (S7).

If one of the other arguments of (S5) is \(A(y)\), its deletion gives no contraction with the current, and differentiation of a \(B_j\) with respect to \(A\) leaves its charge unchanged. The lower identities suffice. For \(\psi(y)\), deletion gives a contraction with \(J^\mu(x)\) equal to \(S(y-x)\gamma^\mu U(x)\), in addition to contractions with the \(B_j\). Its divergence is
\[
 -\delta^4(x-y)U(x)
 +\sum_j\delta^4(x-x_j)S(y-x_j)
                    t(\mathbf B;\partial_{\bar\psi}B_j).
\]
The first term is the contact of charge \(-1\). The sum restores the unit of charge lost in replacing \(B_j\) by \(\partial_{\bar\psi}B_j\) in the other contractions, where the lower Ward equation applies. For \(\bar\psi(y)\) the contraction with the current is \(V(x)\gamma^\mu S(x-y)\). Its divergence is
\[
 \delta^4(x-y)V(x)
 +\sum_j\delta^4(x-x_j)t(\mathbf B;\partial_\psi B_j)S(x_j-y).
\]
Here the other contractions have coefficient \(-t(\mathbf B;\partial_\psi B_j)S(x_j-y)\) and charge increased by one at the differentiated slot. These signs give contact \(+1\) at \(y\) and the original charges elsewhere. All delta substitutions are tensor products in independent differences, as in (S3). The unit causes no contact.

### From numerical to operator Ward identities

In (S1) replace all \(\mathbf B\) by their translates \(\mathbf B^z\), with \(z\) free fields in the normal symbol. The translated current has four terms. The term with both spinors unshifted uses the numerical Ward equation just proved on each residual sub-polynomial. The term \(\bar z\gamma^\mu z\) has zero divergence by the free equations. For the remaining terms, (S7) and the free equations give
\[
 \partial_\mu\big(\bar z(x)\gamma^\mu U(x)+V(x)\gamma^\mu z(x)\big)
 =\sum_j \delta^4(x-x_j)\,
 t\big(\mathbf B^z\,;\,(\bar z\partial_{\bar\psi}-z\partial_\psi) B_j^z\big)
 \tag{S8}
\]
with spinor indices contracted, and \(U,V\) now taken on \(\mathbf B^z\). The minus in (S8) is the cost of moving \(z\) past the odd derivative. Together the residual charge and this complementary charge act as
\((\bar\psi+\bar z)\partial_{\bar\psi}-(\psi+z)\partial_\psi\) on \(B_j^z\), giving \(\mathbf q(B_j)B_j^z\). Normal ordering the identity gives exactly A.10. This derivation applies coefficientwise to arbitrary odd arguments as well.

## Unitarity and time reversal

It is useful to project onto the remaining symmetries **before** fixing the new mass value. With lower orders fixed the anti-chronological product is
\[
 \bar T_n(\mathbf B)=
  \sum_{j=1}^n(-1)^{n+j}
      \sum_{(I_1,\ldots,I_j)}
        T(B_{I_1})\cdots T(B_{I_j}),
 \tag{S9}
\]
where the sum is over ordered nonempty partitions, with Koszul signs understood, or with every source made even. It obeys reversed causal order. Inversion and a second inversion give the original family. We check preservation of the additional restrictions under (S9).

* **Basic fields.** In the numerical deletion formula for \(\bar T\) the propagator is \(\bar P=W+W^{\rm op}-P\), where the two \(W\)'s are the two orderings of the free contraction including the graded interchange sign. Fix an ordered partition of the other arguments into \(j\) blocks, and fix the target of the contraction in block \(l\). Inserting the basic entry in that same block gives \(-P\) relative to its weight in (S9) for the remaining labels. Inserting it in another existing block gives the negative of a cross contraction. Inserting it as a singleton in a gap gives the positive cross contraction. Before the target there are \(l\) gaps and \(l-1\) other blocks, and after it there are \(j-l+1\) gaps and \(j-l\) other blocks. The net is one of each Wightman ordering. The remaining factors reconstruct the lower \(\bar T\) with the target differentiated, by the graded product rule. Thus (S3) transforms to its anti-chronological version, also for the chosen derivative contractions. The free adjoint or the time reflection takes these anti-chronological propagators back to the chronological ones.
* **Ward equation.** The Ward equation of \(\bar T\) has the negative of the right side of A.10. Indeed the source derivation counting the charge of each entry with contact at \(x\) acts on \(S^{-1}\) by \(\delta S^{-1}=-S^{-1}(\delta S)S^{-1}\). The current derivative obeys the same inverse rule, while the coefficient extracted for an insertion is multiplied by \(i\) in \(S\) and by \(-i\) in \(S^{-1}\). Equivalently use [Dütsch–Fredenhagen after (3.12)](https://arxiv.org/pdf/hep-th/9807078v2#page=9). Taking reversed adjoints reverses charges, restoring A.10. Under time reflection \(J^0\) is even and \(\vec J\) is odd, so its divergence changes sign while the electric charge is unchanged. This too restores A.10.
* **Neutral jets.** The connected anti-chronological vacuum coefficient equals \((-1)^{n+1}\) times the connected chronological one plus proper connected cuts. This follows by isolating the two unmixed terms in the identity for \(S S^{-1}\). Components disconnected from the chosen connected label set cancel by the same identity on the remaining labels, or by taking vacuum cumulants with independent label sources. The proper cuts obey (S4), so cannot restore a jet of degree at most \(4-h\). Adjoint and time reflection preserve the vanishing.

The anti-chronological adjoint involution sends \(T_n(\mathbf B)\) to \(\bar T_n(B_n^*,\ldots,B_1^*)^*\) at the indicated points. It is a real-affine involution at fixed lower orders. Average with it to impose A.7. The time-reflection operation acts by applying the antiunitary free time reversal to \(\bar T\) with the reflected points and correspondingly transformed arguments. Average with this operation to impose time reversal in A.8. It preserves A.7 since adjunction commutes with free time reversal and the inverse-series operations undo each other. These actions square to the identity on the coefficient family with the prescribed covariances. A central fermion-parity sign on the underlying spinors is absorbed by global charge covariance. Conjugating the other symmetries by time reflection leaves their covariance conditions unchanged. Wick expansion is preserved because products respect (S1), and the free transformations preserve normal ordering. These averages therefore preserve the preceding conditions, including all constraints on the full symbolic algebra.

## The real mass slot

At this stage the construction at \(n\) obeys the ten axioms and the neutral jets, while all lower mass conditions hold. Use the annular argument in [line.md](line.md), through the discussion of (L7). Off the total diagonal it uses only the lower time-ordered products, which are already fixed. The unscaled no-current coefficient at zero transfer is \(O(L^{-1})\) on relative annuli of radius \(L\), and the exhaustion in (L7) therefore has a shape-independent finite limit. Before dividing by the external energy factors the limit is an imaginary scalar times the spin identity, independent of \(P\) and equal for electron and positron. The reality step uses A.7 at this order and the \(O(L^{-1})\) bound on the lower proper cuts, so the order of symmetrization above is sufficient.

To exhibit explicitly the adjustment at \(n\ge2\), add to the numerical coefficient in the indicated order of arguments
\[
 \delta t_n(F_a,\bar F_b,\mathcal L,\ldots,\mathcal L)
   = \frac{i^{1-n}c}{n(n-1)}\,\delta_{ab}\,\Delta_n,\qquad c\in\mathbb R .
 \tag{S10}
\]
Use the graded permutations and the equivariant extension to the other symbolic slots described above. The permitted degree is one. The constant spinor matrix in (S10) is the invariant pairing of the spinor and its dual. In (S1) each of the \(n(n-1)\) ordered choices of the two different slots contributes \(\bar z_a F_a\) and \(\bar F_b z_b\) in the stated convention. Consequently
\[
 \delta\big(i^n T_n(\mathcal L,\ldots,\mathcal L)\big)
       = i c\,{:}\bar\psi\psi{:}\,\Delta_n .
 \tag{S11}
\]
Here the vertex on the right is at the common point. No disconnected subtraction at this order contains the new coefficient. It contributes \(2imc\,{\bf1}\) in the undivided matrix element of (L1), for the electron by \(\bar u u=2m\), and for the positron by \(-\bar v v=2m\). Thus one real \(c\) cancels the undivided limit, with no choice depending on momentum or spin.

The change respects lower products and (S3). It leaves every neutral numerical coefficient unchanged. The left side of A.10 at this order cannot see (S10), since a current or its sub-polynomials cannot yield \(F,\bar F\) or \(\mathcal L\). The right side uses lower products. The homogeneous symmetry projections on the difference can also be applied explicitly. On the tuple of \(n\) interactions put \(D=i^n\delta T_n\). The two reflected changes are \(-D^*\) and \(-\Theta D\Theta^{-1}\) at the correspondingly reflected points, where \(\Theta\) is free antiunitary time reversal. This follows from the coefficient \((-1)^{n+1}\) of the single block in (S9). Equation (S11) is fixed by both operations, since its coefficient is imaginary and the scalar is Hermitian and time-even. Charge conjugation and parity fix the scalar as well. On arbitrary entries the projected difference is thus admissible without altering (S11). At the next order the contribution of the changed scalar endpoint slot to the charged Ward contact is proportional to
\((-\delta^4(x-x_F)+\delta^4(x-x_{\bar F}))\Delta_n=0\).
The whole relative Ward argument, including the current vertex slot, is then performed with the new lower mass slot already in place.

Apply the rest of the single-line proof including (L8), and the isotropic neutral conclusion (7), at order \(n\). The induction hypotheses needed for \(n+1\) now hold. This constructs one compatible family at all orders. \(\square\)

## Check on the extraction convention

This is a warning about a possible reading of the sentence on even entries in [Duch v2, p. 10](https://arxiv.org/pdf/1801.10147v2#page=10). The proposition above uses ordinary graded Wick signs from (S1). The following test only concerns a rule that would multiply the separately computed left derivatives with **all** extraction signs suppressed.

Use the standard Dirac basis and \(B_1=\bar\psi_1\psi_2,\ B_2=\bar\psi_2\psi_1\), where subscripts now label spinor components. At spacelike separated \(x,y\) the product is prescribed by A.1 and A.4. Contracting the adjacent \(\psi_2(x),\bar\psi_2(y)\) gives
\[
 +W_{22}(x-y)\,{:}\bar\psi_1(x)\psi_1(y){:},\qquad
 W_{22}(z)=\omega(\psi_2(z)\bar\psi_2(0)).
\]
The left derivatives extracting the two complementary fields are \(\psi_2\) and \(-\bar\psi_2\). Omitting their extraction sign would reverse the displayed coefficient. The change is detectable in a matrix element. At \(x-y=(0,\vec r)\), \(|\vec r|>0\), the spin sum \(\slashed p+m\) gives \(W_{22}=m\Delta_m^+(0,\vec r)>0\). The \(p^0\) term is supported at \(\vec r=0\), the spatial gamma matrices are off-diagonal, and the scalar positive-frequency function there is
\[
 \Delta_m^+(0,\vec r)=\frac{1}{16\pi^2}
   \int_0^\infty s^{-2}e^{-m^2s-|\vec r|^2/(4s)}\,ds
\]
by the Gaussian integral for \(1/\sqrt{|\vec p|^2+m^2}\). Subtract the vacuum multiple of the identity. In the spin-up one-electron kernel at rest, the displayed normal product contributes \(2m\), the other nonzero single contraction leaves spinor components 2 and contributes zero, and the four-field normal product contributes zero. These statements persist as a nonzero difference on smeared tests by continuity near those spacelike points and momenta. Compact smooth spin packets there belong to \(\mathcal D_0\), by smearing \(\bar\psi\) with a Schwartz extension of the desired packet times the dual spinor on the massive shell. Thus the unsigned reading is inconsistent already away from all counterterm supports. It does not give an infrared obstruction to the ordinary graded Wick formulation.
