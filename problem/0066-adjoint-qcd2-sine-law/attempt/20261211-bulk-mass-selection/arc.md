# Closing a long interval with one independent cap

This is an alternative to the two-row, two-output construction. It needs no global change of fermionic polarization between two disconnected unions of circles. The unused color representation is absorbed in **empty modes prepared inside the cap**. In particular the estimate below does not require a local CAR endomorphism of infinite multiplicity.

## Statement and convention

Use the continuum Hamiltonian of [the regulator calculation](regulator.md) at fixed $g>0$ and fixed $m\ge0$, in its local scalar convention. Every use of a growing circle takes place at fixed mass. The cap width, all extra margins, and all smooth crossover functions have fixed physical sizes. They may depend on $N,g,m$. At zero mass keep these choices fixed independently of the lengths.

Suppose a long proper arc has the following data in a parallel frame.

* Two hands of the ordinary locally normal spin CAR, with both parities allowed. The input state is parity invariant, with no restriction to either parity sector. There is a vector (possibly a purification) $\xi$ invariant under a genuine global color action $G(g)$ of $SU(N)$, and the constant center acts trivially. On every fixed-width interval the free occupation in an ordinary local workspace as below has bounded first energy moment.
* The finite electric transports $W(k)$ for paths equal to 1 before and $v$ after their compact interval of change. They have the multiplication and covariance laws
    $$
    W(k)W(l)=W(lk),\qquad G(g)W(k)G(g)^*=W(gkg^{-1}).
    \tag{1}
    $$
    On the CAR the action is $k^{-1}$ in the real test-function convention. For endpoint one they are the paired vector current implementers $\Gamma(k^{-1})$. Smooth fixed-size smears of their infinitesimal electric fields have bounded squared norm on $\xi$. Subtracted electric and free expectations are the local ones. In particular the input has bounded energy per unit length on average, with bounded local moments at both ends and at the smooth chart seam below.
* When a specific sector is required, for $k$ ending at $z=\exp(2\pi i/N)$ impose the calibrated relation between $W(k)$ and the local vector winding implementing the **same** matter action. Their quotient is the prescribed character, with the reference character removed. See [the regulator calculation](regulator.md). Either orientation may be used consistently. For one input without a prescribed sector omit this condition.

For a physical circle input use the full based Hilbert space before constant projection with the physical ensemble represented there. The center commutes with the compactly supported matter fields in the parallel frame and with the electric flows. Restrict the ambient space to the indicated character if needed. Only the local kinematics in [stress](stress.md) are involved. The same formulas hold at positive mass, since the finite-circle change of polarization is implementable and independent of the Gauss law. For a line input the hypotheses are verified in [the chiral comparison](comparison.md).

Take one such arc, or a cyclic list of independent arcs of equal character. At each junction add an independent fixed-size auxiliary CAR interval, called a cap. There is an ordinary physical circle density on the resulting circumference, with the following properties.

1. It agrees on every unchanged core with the input on local gauge-invariant bounded observables, including joint words of electric transports and Wilson–CAR operators. For color-singlet CAR words this includes odd tests with their chosen spin orientation.
2. On the core the expected energies agree with the local scalar conventions matched. All altered regions cost at most a constant per junction, for total energy and for the absolute value of the expectation of each smooth local energy term. This bound is uniform in the lengths for the stated moment bounds.
3. The electric character is the common input character if specified. A single arc with no character specified gives a physical state with all characters allowed.

Independent copies are needed only for the concatenation assertion. For a cyclic list take the graded product of the even input states. This retains each complete marginal, including the zero odd means. Parity averaging is always available for the energy trials here. The one-arc output uses no second long state. All additions and deletions of length are fixed offsets. In particular a long circle can give a block of any sufficiently large fixed circumference $R$ when its length tends to infinity, with unaltered interval of length $R-O(1)$.

## Local estimates used at the junction

We give details to distinguish fixed-workspace estimates from uniform bounds on an entire circle. Write $F$ for free occupation energy on a fixed workspace with polarization of mass $m$ and $\mathcal N$ for its quasiparticle number. At zero mass choose any fixed color-invariant zero-mode convention on the two hands. On this circle
$$
 (\mathcal N+1)^2\le C(1+F)
 \tag{2}
$$
by filling levels, with constants depending on the workspace. Finite-grade local calculations use smooth compactly supported partitions, always in parallel coordinates.

A local workspace is obtained by taking a slightly bigger arc, multiplying its fields by a smooth cutoff equal to one on the tested region, and completing the CAR with orthogonal independent vacuum fields, with squared cutoffs adding to one. All grafts use the same coefficients on both hands. For translation-averaged genuine circle inputs of bounded free occupation density, its expected $F$ is uniformly bounded. In constant Cartan coordinates a cutoff $\chi$ gives matrix elements proportional to $\widehat\chi(k-p)/\sqrt{R L}$ with $R$ the workspace size and covariant momenta $p$ on the input. The occupied contribution has diagonal spatial frequencies after translation and residual averaging, and is bounded by $C\sum_p(1+|p|)n_p/L$. This is bounded also at $m=0$ by Pauli on the low band. The vacuum leakage uses
$$
 \frac1{RL}\sum_{k,p}(1+|k|)|\widehat\chi(k-p)|^2
        \operatorname{tr}\big(P_m(k)(1-P_m(p))\big),
 \tag{3}
$$
where $P_m$ is the positive one-particle projection. At large comparable same-sign frequencies the overlap is $O_m(|k-p|^2/|p|^4)$ from the derivative of the symbol, and vanishes there for $m=0$. Else use Schwartz decay or a bounded low band. The estimates are uniform in bounded twists. The two contributions bound the full occupation by the squared triangle inequality. The same computation works with bounded smooth color matrices and with a finite number of overlapping pieces. For non-diagonal states on fixed workspaces, smooth multiplication and change of local circle size act boundedly in $H^{1/2}$, with the same Hilbert–Schmidt leakage (3). This proves the needed fixed-size input-to-output estimate. Conversely finitely many such local bounds imply finite free energy on each fixed target by a partition of each one-particle test and Cauchy–Schwarz. Normality of the resulting state in the ordinary spin representation follows by truncating high particle modes in the bounded occupation sum. In the amplified representation this also follows from the local CAR representation on the finite union of input arcs. One may restrict to the normal central summand of the target CAR wherever necessary. The chart and compact color actions on the target, as well as the local loops, preserve that summand. More precisely (3) places each vector (12) in it, and the transformations (14) there act by implementable target automorphisms. Identity (13) holds first on the original space. Its right side on the input vector lies in the normal part by its left side. The individual path factors of (12) need not separately preserve an arbitrary target summand.

The expectation of a localized free form is bounded by $C_f(1+\langle F\rangle)$ on the workspace. In the symmetrized kernel $\{h_m,f\}/2$, $h_m$ the one-particle Dirac operator, the mixed creation block has the additional factor $\epsilon_k-\epsilon_p$ multiplying the cross-polarization overlap amplitude. At comparable high same-sign frequencies the entries are bounded by $C_m|k-p|^2|\widehat f(k-p)|/|p|^2$. The rest is summable by decay or a fixed low-band estimate. The number-preserving term has the stated energy bound. The common point-split scalar differs on the fixed workspace by a finite constant. At $m>0$ use that mass also for the vacuum subtraction. This proves locality of the mean free form, with no position-dependent adjustment to any character.

Here is the electric estimate in the same frame. Take smooth $w$ supported on a fixed arc, and a smooth unit-integral mean $\chi$ in the comparison interval. For a real unit-integral mollifier $\rho_{\epsilon,x}$ centered at $x$,
$$
 E^a(\rho_{\epsilon,x})=E^a(\chi)-Q^a(f_{\epsilon,x}),\qquad
 f_{\epsilon,x}(y)=\int_{-\infty}^y(\rho_{\epsilon,x}-\chi)(s)\,ds.
 \tag{4}
$$
The integrated square, multiplied by $g^2/2$ and summed in color, has just the universal subtraction $a\log(1/(g\epsilon))\int w$ plus the mollifier convention of [stress](stress.md). Its finite expectation is bounded in absolute value by
$$
 C_{w,\chi}\Big(1+\langle F\rangle+\sum_a\|E^a(\chi)\xi\|^2\Big).
 \tag{5}
$$
Indeed the mean cross term uses a single smooth averaged primitive. On a fixed circle the nonzero modes in (4) have coefficients proportional to $(\widehat\rho(\epsilon p_n)e^{ip_n x}-\widehat\chi_n)/n$. Treat the smooth parts and zero mode separately. In the zero-mass polarization split the two current columns into creators and annihilators. The integral of the squared annihilating part is bounded by the occupation sum divided by $n^2$ by Parseval, and the squared creating part equals the same occupation with reversed smearing plus the central term. For a smooth weight, the equal-color commutator has only the central term. The mixed pair sum is absolutely bounded after integration by
$$
 C\sum_{n,l>0}\frac{|\widehat w(n-l)|}{nl}
      (\sqrt n+\|J_n\xi\|)\|\bar J_l\xi\|
$$
and the variants with $n+l$ and with hands exchanged. Sugawara controls both annihilating $\ell^2$ columns. The term with $\sqrt n$ is finite by convolution and Cauchy–Schwarz, since the extra $1/l$ makes its large comparable-frequency weight $O(l^{-3/2})$. All these estimates have converging tails for finite free moment. In massive quasiparticle coordinates the difference of a vector mode from the reference massless quasiparticle expression is a normal-ordered quadratic with uniformly bounded Hilbert–Schmidt coefficient, since the change of polarization differs from the identity by a Hilbert–Schmidt operator on the fixed workspace. The one-particle shifts have norm at most one. There is no color scalar. Such a difference is bounded by $C(\mathcal N+1)$ by the exterior-power creation and number estimates. Parseval bounds its own primitive square. For the cross terms use the same smooth convolution with $1/(nl)$, the uniform difference norm on the vector and the bound $\sqrt n+\|J_n\xi\|$ on the ordinary modes. Absolute summability now follows even with both difference legs, since frequencies of comparable size cost at most $O(n^{-3/2})$ per frequency at fixed offset. This proves (5) and convergence at all fixed masses. It also applies to the diagonal actions summed over independent copies for the limited number of collars used below.

One can obtain the input mean bound itself from this calculation. In a translation-invariant physical state of bounded kinetic and total energy densities use $w=\chi\ge0$ of integral one and the mean $\chi*\rho_\epsilon$ in (4). The mean cross term is then zero. Translation invariance bounds the subtracted left side and the centered part is bounded by the workspace calculation. This bounds the mean square. Changing to any other fixed smooth mean uses a single smooth primitive. These arguments also work for an ensemble by summing its quadratic bounds. The resulting dependence on smooth profiles uses only finitely many seminorms.

## A cap with empty slots

The following detail allows exact screening with a uniform first-moment estimate. Work on an ordinary free circle containing the cap, in a chart with no holonomy on the cap. Reserve a proper open patch entirely within its unmixed part on one side of the vertex. Choose $q>0$ sufficiently large and a smooth real $\chi$ compactly supported there with
$$
 \int\chi^2=1,\qquad \widehat{\chi^2}(nq)=0\quad(n\in\mathbb Z\setminus\{0\}).
 \tag{6}
$$
For example normalize a bump whose translates by $2\pi/q$ cover the line by the square root of the sum of squares of those translates, and fix its overall norm. For each color choose the complex slot
$$
 v_n(x)=\chi(x)e^{inqx}u_m(nq),\qquad n\ge n_0 ,
 \tag{7}
$$
where $u_m(p)$ is a unit polarization spinor chosen in the annihilation subspace, with the test-function convention for that subspace. The labels may be restricted to a progression of Fourier frequencies of the fixed circle. By (6) the slots are orthonormal and isotropic for the real CAR pairing, including distinct colors. They and their complex conjugates are smooth. Write $b_{na}$ for the associated annihilators. No other CAR slot has been inserted independent of the physical target.

By (3) the wrong-polarization norm squared of $v_n$ is $O(n^{-4})$ and its energy weighted square is $O(n^{-3})$. At zero mass the estimates improve to arbitrary powers. In the free vacuum the probability that any slot past $n_0$ is occupied is bounded by $C\sum_{n\ge n_0}n^{-4}<1/2$ for sufficiently large fixed $n_0$. Project onto the common empty subspace and normalize. This gives a color-invariant even cap vector of finite free energy. Here is a direct proof of the energy assertion. For a finite product $P$ of the empty projections, commute each free annihilator $b(e_j)$ of energy $\epsilon_j$ past $P$ and use the CAR on the free vacuum. The part from the conjugate overlap with the slots is bounded in summed squared energy norm by a constant times the summed wrong-polarization energy, since a linear combination of projected one-slot creations from the common empty subspace has norm at most the coefficient norm times the input norm. The other part is a sum of the form $\sum_n\langle e_j,v_n\rangle P b_n$ up to the CAR convention. The Gram estimate
$$
 \left\|\sum_{n,a} c_{na}v_{na}\right\|_{H^{1/2}}^2
       \le C\sum_{n,a}(1+n)|c_{na}|^2
 \tag{8}
$$
follows by smooth multiplication of a Fourier series, also with Hilbert-valued coefficients. It bounds the total of these terms by $C\sum(1+n)\|b_{na}\Omega_{\rm free}\|^2<\infty$. For example if the annihilator is $\sum x_{jn}b_n+y_{jn}b_n^*+b_{j,\perp}$ (color included), its action on $P\Omega_{\rm free}$ is $-\sum x_{jn}P b_n\Omega_{\rm free}+\sum y_{jn}b_n^*P\Omega_{\rm free}$. These terms belong to orthogonal slot-number subspaces. The two terms follow by decomposing $b(e_j)$ into the slots, their conjugates and their real orthogonal complement, which graded commutes with the slots. Take the decreasing projection limit by lower semicontinuity.

For every center-trivial irreducible representation $D$ of $SU(N)$ an even product subspace of the first $J$ available slots contains a copy of $D$ with
$$
 J^2\le C_N(1+C_2(D)).
 \tag{9}
$$
To see this, the dominant root-lattice weights form the integral points of a rational polyhedral cone, hence a finitely generated monoid. Each generator occurs in a finite tensor power of the adjoint by faithfulness on $PSU(N)$ and Stone–Weierstrass. The adjoint itself occurs in its square by the bracket, permitting even length for each word. Sum highest weights by taking Cartan products. The number of generator summands is bounded by a constant times the sum of Dynkin labels, by nonnegativity of all labels. The quadratic Casimir controls its square. Assign each tensor factor its own spatial slot. Taking orthonormal coefficient tensors gives a multiplet $B_i$ of creation words with $B_i^*B_j=\delta_{ij}$ **on the common empty subspace**. For $D=1$ one may use the identity.

For vectors $\xi_i$ in the common empty subspace the map $(\xi_i)\mapsto\sum B_i\xi_i$ is isometric, and on a fixed workspace its output has free energy at most
$$
 C\sum_i\big(\langle F\rangle_{\xi_i}+(1+J^2)\|\xi_i\|^2\big).
 \tag{10}
$$
Indeed split the annihilators of the workspace into the first $J$ slots, their conjugates and the orthogonal complement. The complement commutes with these even words and preserves emptiness of the first $J$ slots, giving its input value, and the input complement is bounded by the same split with all slots empty. By (8) either slot contribution is bounded by $C\sum_{n=n_0}^{n_0+J-1}(1+n)$ times the vector norm squared by the CAR. Cauchy–Schwarz between the three parts proves (10) without a factor depending on $\dim D$. The workspace may be a little bigger than the cap since (8) holds with any such fixed circle.


## Pullback of the electric flow

Use one independent Haar variable $U_i$ on each oriented arc between consecutive cap vertices, including just one if there is a single vertex. This is a continuum coordinate change, not a further regulator. Inserting vertices is harmless. Products of adjacent Haar variables with the extra frame integrations have product Haar law, and taking invariants under the extra vertex groups identifies the tree-fixed gauge space with the original one. The path transitions are smooth vector loops with canceling affine levels. Write $p_U$ on a typical arc for a path from $1$ to $U$ changing only in a fixed short strip strictly within the unchanged input core. It can also be taken near a core end. Use smooth group patches, with uniformly bounded derivatives on a finite smaller cover. On the complement of the patches use the actual transition functions. No global contraction of the group is assumed.

In these charts embed the target CAR, independent of the $U_i$, by the identity on each input core and on the interior of the corresponding cap. In the short overlaps use
$$
 \psi_{\rm t}(y)=c(y)\psi_{\rm in}(y)+s(y)\psi_{\rm cap}(y),
 \qquad c^2+s^2=1 ,
 \tag{11}
$$
with flat ends, real scalar coefficients and the same orthogonal rule on both hands. The two cut ends of one input are disjoint, even for the one-arc case, as are the cap pieces. Fix the ordinary periodic spin on the target. The formula is an exact isometric test-function embedding and hence a CAR representation, with independent inputs combined by graded tensor product. The smooth partition and (3) give normality in the ordinary target Fock representation, with finite energy on every fixed target. In particular the target algebra has the form $\mathcal B(\mathcal F_{\rm t})\otimes 1$ on its normal amplification. A priori there need be no global ordinary CAR representation of the **source** outside the tested arcs.

Write $\xi$ now for the product vector including the prepared caps. The proposed section in this fixed amplification is
$$
 \Psi(\mathbf U)=S(\mathbf U)\xi,\qquad
 S(\mathbf U)=\prod_i W_i(p_{U_i}).
 \tag{12}
$$
It is a unit vector in the Haar norm. A chart change $p_U\mapsto p'_U$ multiplies (12) on the left by $\Gamma_{\rm t}(p_U'{}^{-1}p_U)$ by (1), since this is an endpoint-one loop on the unchanged core. Thus (12) is genuinely a section. The target electric flow of a path $k$ varying inside that core with endpoint $v$ is the translation $U\mapsto vU$ with multiplier in the following single-factor identity.
$$
 \Gamma_{\rm t}(p_U^{-1} k^{-1}p_{vU})\,W_{\rm in}(p_{vU})
          = W_{\rm in}(p_U)\,W_{\rm in}(k).
 \tag{13}
$$
Indeed the multiplier is the input $W(p_{vU}^{-1} k p_U)$ and (1) gives (13). This argument is an equality of **unitaries with phase**, not just of the action on the fields. Interior CAR in parallel coordinates also intertwine since $W(p_U)$ acts on smearings by $p_U^{-1}$. The same is true for all products. The local free energy agrees by covariant point splitting and the local subtracted electric form by (13) and common mollification. Smooth fixed-size means at the two ends of each unchanged interval in particular have the same squared norms. For a center path supported in the core the local paired winding also intertwines, either by local normality or by the common Wilson–CAR frame. Therefore (13) gives the same calibrated center character on the target arc whenever the input character was fixed. Explicitly $(C_{\rm t}\Psi)(U)=\Gamma_{\rm t}(p_U^{-1}p_{zU})\Psi(zU)$. The path $p_{zU}^{-1}p_U$ has endpoint $z^{-1}$ and varies only in the core. Thus the multiplier times $W_{\rm in}(p_{zU})$ equals $C_{\rm in}W_{\rm in}(p_{zU}^{-1}p_U)W_{\rm in}(p_{zU})=C_{\rm in}W_{\rm in}(p_U)$. The center commutes with $W(l)$ on the based space as well, since both orders have multiplier $\Gamma(p_U^{-1}l^{-1}p_{zvU})$.

## Residual color and the source moment

Let $g_i$ be the constant gauge frame at vertex $i$ and $U'_i=g_i U_i g_{i+1}^{-1}$. On the incoming spaces use their global rotations $G_i(g_i)$, and at the caps the constant rotations by the corresponding vertex, acting trivially on any purification labels. Write $G(\mathbf g)$ for the product. Between fibers the actual transformation
$$
 D(\mathbf g,\mathbf U)=S(\mathbf U')G(\mathbf g)S(\mathbf U)^*
 \tag{14}
$$
has the transformation-group law by cancellation, and (12) is equivariant. On target CAR it acts on each arc by
$$
 \gamma_i=p_{U'_i}^{-1}g_i p_{U_i}.
$$
This is $g_i$ and $g_{i+1}$ at its two ends, agreeing with the cap rotations on (11). It is a smooth periodic transformation on the whole target. Factoring out its actual paired target implementation gives
$$
 D(\mathbf g,\mathbf U)=\Gamma_{\rm t}(\gamma)\,(1\otimes D_{\rm e}(\mathbf g)).
 \tag{15}
$$
In particular the environment factor is independent of $\mathbf U$. To verify this, at a fixed $\mathbf g$ the quotient of (14) at two choices of $\mathbf U$ is a product of $W_i$ with endpoint one, by (1) and covariance. On each arc it is precisely the local implementer of $\gamma_i(\mathbf U)\gamma_i(\widetilde{\mathbf U})^{-1}$. The product of the target implementers has the same identity with no cocycle. This proves the independence and shows that the $D_{\rm e}$ form a genuine continuous representation of the product of vertex groups. This argument needs no independent actions at the two ends of an open **input**.

The environment is center neutral at each vertex. With one vertex the constant center acts trivially on both sides. With several vertices put $g_i=z$ at one vertex and one elsewhere in (14), taking $\mathbf U=1$ and constant identity reference paths there. The two adjacent factors have opposite center endpoints. Each divided by its target matter implementer in (15) is the calibrated character on its own input or its inverse. Constant center rotations on matter are trivial. The two winding supports are disjoint and the paired windings even. For chiral $u$ of parity $q$ their local expression is $i^{-q}l(u)\Theta(u)$ in (1) of [comparison](comparison.md), acting by $Z\mapsto u\alpha^q(Z)u^*$ on the finite-circle amplitude. The phase of $u$ cancels and the formula also applies to odd zero-mode multiplicities. The reference factors cancel as well. Thus their product is one for equal character. The proof may be made on the ambient character spaces, since the quotient commutes with the local CAR and with $W$. For clarity in using projective group paths, fix the vector winding for a unit positive turn and its inverse for the negative turn by the paired standard implementation. A path supported on two arcs with opposite turns is a liftable loop. The product of these two implementations is its actual paired implementation, by standard implementation of the two automorphisms, or by multiplying a fixed path with its inverse and deforming by endpoint-one loops. This precludes an extra independent root of unity in this calculation.

For each vertex the first moment of the environment Casimir in (12) is bounded by a length-independent constant. To see this, differentiate (14) with respect to one $g_i$ at fixed $\mathbf U$ at the identity and apply it to $\Psi(\mathbf U)$. The derivatives of the incoming global actions annihilate $\xi$. The remaining terms reduce by (1) to the derivatives of paths on the two fixed strips, bounded by the input smooth electric-mean estimates. One may use local charts for the differentiation, since (15) is independent of the charts. The logarithmic derivatives of the paths start at zero, have derivative of compact support in the strips and vary over a bounded smooth family. For the target factor in (15), the generator is a smooth vector current with profile $\dot\gamma$ constant off the strips on each side of the vertex. In the interior parallel frames the profile is piecewise constant, with transitions in the strips. To bound its action without a factor of the core length, separate it by a smooth partition into a profile in each unchanged core, flat except in short endpoint regions and the strip, and bounded smooth collar profiles. Rotate the former back by $p_U$. Its derivative is a sum of a fixed number of bounded smooth profiles of fixed widths. By Gauss on the input the current is the corresponding sum of signed electric means. The collar profiles use the local free estimate (2)–(3) and the current mode bound. The paired vector action contributes no chiral scalar. This bounds the target derivative, hence also the derivative of the environment by (15). Summing the squared norms over a color basis gives
$$
 \sum_{\mathbf D}\Pr(\mathbf D)\, C_2(D_i)\le C
 \tag{16}
$$
at each vertex. This is an unconditional expectation. It requires no uniform bound in an individual source sector.

## Absorption and energy

Dephase the environment in its full isotypic labels $\mathbf D$ and trace only the multiplicities. Since $D_{\rm e}$ is independent of the coordinates, these projections commute with the target CAR, Haar derivatives and target form. The joint state at each vertex is invariant under the target action times the retained representation. Its target lies in the common empty subspace by the unmixed cap and (12). Apply the intertwiner (9)–(10) on this subspace to the corresponding color factor, using the representation or its conjugate according to the index convention. More explicitly send $\sum_i\xi_i\otimes e_i$ to $\sum_i B_i\xi_i$ when the words $B_i$ transform like the basis $e_i$. Since the target gauge action is constant on the slots, this is equivariant at the vertex. The resulting vector satisfies the ordinary invariant constraint, with no exterior representation. The map is an isometry on the relevant subspace and the maps at distinct vertices are even and disjoint. This gives a trace-preserving transformation of the stipulated states. It commutes with interior observables, including (13) because its multiplier is in the unchanged core and the words are independent of the Haar variables. In particular the center test in the core is undisturbed.

For completeness the input to (10) has a uniform unconditional local free moment even after the projections. Near a junction (12) acts on each selected arc by an end rotation constant throughout the overlap. The workspace estimate for (11) therefore applies. After the projections the positive local occupation sums still have exactly their original average. The workspace identification for a proper subarc can use an extra exterior vacuum solely to estimate (10), equal to the target on the whole slot patch. Summing (10) and using (16) proves the uniform local free bound after absorption. The same argument works with other vertex factors present because the even isometries on disjoint patches preserve every local marginal outside their patches.

Now (4)–(5) with a mean just inside the unchanged core bound the remaining electric terms all the way through each cap. For a region meeting a vertex use the ordinary Gauss constraint just established, with the reference path flat on a neighborhood of the vertex. The two arc frames then coincide there. Equivalently insert temporary vertices on either side of the comparison neighborhood and tree-fix the intervening frame so that the mean and the entire cap lie on one seamless arc. Changing the exterior anchor rotates the mean column on invariant sections by a common adjoint matrix. The smearing is away from the rotation path, leaving the contracted norm unchanged. No delta source remains. The mean itself is preserved by (13) and the isometries. Smooth test partitions of bounded derivatives cover all changed regions and their margins at bounded cost per junction. The free mean is bounded by the local free estimate. Equivalently one may first use (4) only within each incident arc, choose the mean on that arc, and then integrate on the open pieces. The absence of a jump at the vertex follows from the same gauge constraint.

These are form-domain bounds. In each Haar chart the weak first derivatives of (12) are locally square integrable by the strip calculation. Fixed isotypic projections and the slot words preserve this property, and averaging their squared derivative norms costs no label factor by isometry on the constant empty subspace. The fixed-circle free estimate and the centered-current calculation give the remaining form conditions in [the regulator calculation](regulator.md). Bounded spectral truncations or finite occupation sums may precede all estimates of positive moments. To see the closure explicitly at each fixed length, approximate first in $H^1_{\mathbf U}\cap\operatorname{Dom}F_m^{1/2}$ by smooth chart sections and finite grades before the vertex projection. The compact vertex actions preserve this norm up to a fixed factor, since a differentiated smooth vector loop inserts a smooth current bounded by $C_L(1+F_m)^{1/2}$, including at positive mass by the Hilbert–Schmidt change of polarization. Average the approximants over the vertices. On these invariant sections the Gauss identities identify the local expressions with (1) of [regulator](regulator.md), including all soft squares. By (4)–(5) and the smooth-mean derivative formula, a finite covering gives a two-sided bound by $C_L(\|\cdot\|_{H^1}^2+\langle F_m\rangle)$ on the invariant core. Thus closure transfers the estimates to the stated sections, without any advance assumption about a Weyl-wall denominator. This verifies the physical output and local energy comparison.


## Stability and the length limit

**Length proposition.** Take the physical continuum forms of [regulator](regulator.md) and the finite electric actions (1). At fixed $N\ge2$, $g>0$ and $m\ge0$, each revised-character spectral bottom divided by length has a finite limit along all positive real lengths tending to infinity. The common local subtraction must be used on every input and output.

These consequences also give a short proof of the extensive estimate. Use free normal ordering by the infinite-line vacuum of the same mass, with the universal local electric subtraction at scale $g$. On a large circle write $F_m$ for the covariant free occupation. The holonomy-dependent finite free vacuum term is bounded by $C_N/L$ by the Fourier formula in [the regulator calculation](regulator.md). Fix a length $r$ with $0<gr\ll1$ and $mr\le1$. Translation average the state. In a workspace of size comparable with $r$, rescale all lengths by $r$ and apply (3). With constants uniform for $mr\le1$ this yields
$$
 \langle F_{\rm ws,unit}\rangle
 \le C_N\left(1+\frac rL\sum n_p+\frac{r^2}L\langle F_m\rangle\right)
 \le C'_N\left(1+\frac{r^2}L\langle F_m\rangle\right).
$$
The first estimate is just (3) in the rescaled momenta, the second uses Pauli below $1/r$. In these units (5) for the centered term has uniform constants since the massive-to-massless Hilbert–Schmidt bound is uniform on the unit circle. Use the exact mean decomposition following (5) and drop its positive mean term. Scaling the subtracted logarithm back gives
$$
 V\ \ge\ -C_Ng^2 L(1+|\log(gr)|)-C_Ng^2r^2F_m
 \tag{17}
$$
as forms. Take $r$ small, absorbing any prescribed fraction of the occupation at bounded $m/g$. Translation averaging is harmless for this total form inequality. The same estimate holds for finitely many independent hands coupled to a common gauge field, using their diagonal current and the summed logarithm. The fixed-$L$ derivation is on smooth finite-energy sections first, then by closure. No thermodynamic upper bound was used in (17).

To obtain a uniform extensive upper bound, first take a circle in a fixed compact range of sufficiently large sizes with a bounded-energy physical input in the desired character. Such states exist uniformly there by smooth regular-alcove packets and projection on disjoint center translates, followed by spatial averaging. Use as many independent copies as needed in the cyclic construction, each contributing a fixed length minus an offset $D$ from removing two end pieces and adding a junction. One can choose $D>0$ by leaving more unused source length. Vary the input size in a compact range to realize every sufficiently large real target length. All local estimates just proved have constants uniform there. Thus the spectral bottom $E_k(L)$ satisfies $|E_k(L)|\le C L$. In particular (17) gives a common free density bound for every translation-averaged ground input and for families of $o(L)$ excess. The corresponding local moments follow by (3)–(5).

Two independent ground inputs now give for all sufficiently large real $L_1,L_2$
$$
 E_k(L_1+L_2-2D)\le E_k(L_1)+E_k(L_2)+C .
 \tag{18}
$$
Indeed the removed and changed regions carry a bounded mean energy by translation invariance and the moment estimates. The function $x\mapsto E_k(x+2D)+C$ is subadditive for large $x$. Dividing an arbitrary large real length into integer copies of any one admissible $x$ and a last piece in a fixed compact interval proves existence of $e_k(m)=\lim E_k(L)/L$. This includes $m=0$. At $m=0$ these limits equal $e_*$ by the finite-circle degeneracy in [the regulator calculation](regulator.md).

## Aligned block

For a translation-invariant ensemble of energy density tending to $e_*$ at zero mass, take just one arc of prescribed length from a much longer input and one cap. The output has
$$
 \limsup_{L\to\infty}\operatorname{Tr} H_R\sigma_{L,R}\le e_*R+C ,
 \tag{19}
$$
where $C$ is independent of $R$ and the input tail with a common density bound. Indeed the unchanged energy mean is its length times the input density, up to the fixed smooth endpoint margins. The ordinary output is exactly the original state on its entire unchanged core of length $R-O(1)$, with no additional spatial averaging. Finite-energy compactness on the fixed target gives a trace-norm convergent subsequence by first truncating its compact-resolvent energy. Apply this simultaneously to increasing fixed targets to get the local normal limit and (19). Different character components may be treated separately or combined with their actual probabilities. This proves the aligned-block input in [vacuum](vacuum.md) and [the packet argument](mass-packet.md). Exact propagation in [stress](stress.md) then gives agreement for bounded evolutions whose swept supports stay inside the core.

The first-moment bound also gives local normality of the **anchored** equal-time CAR marginals. Indeed before residual projection the chosen chart with seam exterior to a protected interval realizes the parallel CAR directly, with the same joint products by (13). A global color average makes this functional determined by the invariant observables. On nested intervals a different anchoring is a common color rotation in the parallel gauge. This gives the stationary line functional used in [the chiral comparison](comparison.md).
