# The mass-shell scaling theorem for one charged line

The [Atlas convention](source.md) is used throughout. This lemma works directly with the mass-shell matrix elements at **independent** small injections. It does not take a restriction of an amputated distribution at zero injection. The estimate is for a single charged line with external *soft* currents. It does not say that other processes have only such currents.

## Statement

Let \(T\) satisfy A.1–A.10, with electric charge conservation, and the connected neutral vacuum and two-current normalizations at zero specified in [the neutral estimate](neutral.md). The additional normalization used here is just one mass condition, (L7) below at each order. We show inductively that its value exists when the lower ones hold, that it has the correct reality and that it is adjustable by the mass slot. The construction of a common scheme has to retain these freedoms. The estimate uses just the isotropic part of the neutral estimate.

Write \(C_{n,h}\) for the connected one-electron matrix element of
\[
 i^n T(B_1(x_1),\dots,B_n(x_n)),\qquad
 B_i=J^{\mu_i}\ (i\in H),\quad B_i=\mathcal L\ (i\notin H),
 \qquad h=|H|.
\]
There is one on-shell electron on each side. Its spin indices are retained. Connected means that the two external half-edges and all \(n\) labels belong to one component, with no spectator delta. Equivalently divide the single-particle matrix element generating function by its vacuum functional, and omit the identity. All inputs are neutral, so the charged ends must belong to the same component. The same definition is used for a positron. Write \(q=1\) for an electron and \(q=-1\) for a positron.

Use \(p(P)=(E_P,P)\), \(E_P=(m^2+|P|^2)^{1/2}\), and let
\[
 p_\pm=p(P\pm t b/2),\quad
 w=w(P)=p(P)/E_P=(1,\beta),\quad
 X=\frac1n\sum x_i,\qquad z_i=x_i-x_n\quad (i<n).
\]
In these variables \(d^{4n}x=d^4X\,d^{4(n-1)}z\). Remove the common exponential and the external normalizations by setting
\[
 C_{n,h}(p_+,p_-;x)
 =\sqrt{2E_+\,2E_-}\ e^{i(p_+-p_-)\cdot X}
                 c_{n,h}(P,tb;z).
 \tag{L1}
\]
This is an identity of distributions with smooth momentum parameters. Indeed there are finitely many Wick terms with spinors and external plane waves multiplying numerical tempered distributions, and extracting \(X\) uses translation invariance. In a connected two-ended term only the two external charged fields have to be removed, including the possibility that both occur at the same vertex. At every fixed nonzero scale all parameter derivatives have at most polynomial losses in the parameters and in the scale and its inverse.

For \(0<t\le1\), let \(d=4(n-1)\) and
\[
 F^t_{n,h}(P,b;y)=t^{h-1-d}c_{n,h}(P,tb;y/t).
 \tag{L2}
\]
In particular this is an ordinary distributional dilation. On using the full scaled coordinates \(Y_i=t x_i\) the factor in front of the full \(x\) integral, divided by \(\sqrt{2E_+\,2E_-}\), is \(t^{3+h}\). The common exponential in these coordinates tends to
\(\exp(i(\beta\cdot b,b)\cdot\overline Y)\), where \(\overline Y=\sum Y_i/n\). The exponent uses the Minkowski product. This plane wave has frequency orthogonal to \(w\).

**Theorem.** There is \(\alpha>0\) at every finite order such that
\[
 F^t_{n,h}(P,b)=F^0_{n,h}(P)+O_{\mathcal S'}(t^\alpha).
 \tag{L3}
\]
The exponent may be fixed independently of the derivative orders. For example take \(\alpha_1=1/2\) and \(\alpha_n=2^{-n}\). The same assertion holds after any fixed number of \(P,b\) derivatives, with polynomial constants in \(P,b\) and a finite Schwartz seminorm on the relative test. Thus for every multi-index pair \(\gamma,\delta\) there are finite \(C,J,M\) for which
\[
 |\langle\partial_P^\gamma\partial_b^\delta(F^t_{n,h}-F^0_{n,h}),\phi\rangle|
 \le C t^{2^{-n}}\langle P,b\rangle^M
       \max_{|\ell|\le J}\sup_y\langle y\rangle^J|\partial^\ell\phi(y)|.
\]
The exponent is fixed at that vertex count, while \(J,M\) may increase with the requested derivatives. The explicit limiting distribution is
\[
\begin{split}
 F^0_{n,h}={}&{\bf1}_{\rm spin}(iq)^n
 \left(\prod_{j\in H}w^{\mu_j}\right)
 \prod_{i<n}\delta^3(\vec y_i-\beta y_i^0)\\
 &{}\times
 \sum_{\pi}\ \prod_{\{i,j\}\in\pi}
      (-w^2)\, W_{\rm sym}\big(w(y_i^0-y_j^0)\big),
       \qquad y_n=0 ,
\end{split}
\tag{L4}
\]
where \(\pi\) runs through perfect matchings of the unmarked labels. Use the empty product for the empty matching. Here \(W(x)=\int e^{-ik\cdot x}d\mu_0(k)\), and \(W_{\rm sym}(wu)\) is the half sum of the one-dimensional distributions \(W(wu)\) and \(W(-wu)\). Each is directly defined by the shell integral against a Schwartz test in \(u\), since \(k\cdot w\gtrsim_m \langle P\rangle^{-2}|k|\). This defines a homogeneous distribution of degree \(-2\). For different pairs the difference coordinates are independent even after overall translation is removed. Equation (L4) thus uses tensor products only. In particular there is no product of two singular functions of the same time difference.

The leading kernel is the Wick expansion on a straight classical trajectory with the symmetric self contraction. The factor \(-w^2\) is the photon metric contraction. At nonzero timelike separation the positive-frequency function agrees with its reversal. The even homogeneous extension in (L4) fixes the contact convention without assigning a value at coincidence. No physical-polarization restriction occurs.

## Induction off the total diagonal

At \(n=1\) the charge-current matrix element divided by the two energy square roots is \(q w^\mu{\bf1}\) at equal momenta. This follows from the Dirac equation and the specified spinor normalization, with the CAR sign on positrons. Its smooth variation gives (L3). The vertex with no current has zero single-charge matrix element.

Induct on \(n\), permitting all choices of marked set at smaller orders. We give details of the cut estimate. On a compact relative annulus \(1/2\le |y|\le2\), with a compact bump of integral one in \(\overline Y\) to recover (L2) and the common exponential divided out, cover by finitely many regions of strict causal factorization. One construction chooses a timelike future covector separating the maximal projection of the finite set of distinct events from the rest, grouping coincident events. The separated groups obey the required causal order on an open patch. Compactness gives a fixed smooth partition. On each patch, use A.4 and Wick expansion of the product, keeping connected terms. Split each factor into its connected components and contract across the cut. Equivalently insert free-particle completeness between the two factors. The cross momenta are all positive-energy momenta from the earlier to the later part. The algebraic rule follows by expanding the two vacuum moments and the single-particle matrix elements in cumulants. Any product of components disconnected from the external path cancels upon division by the vacuum functional. Identical photon cut permutations cancel their completeness factorials. With a single intermediate charged particle the spin sum is the ordinary composition of the two spin matrices.

Here and in the proof one can first impose a smooth bound on the **independent** scaled switching momenta at every vertex. For a joint test use its Fourier transform in all the \(Y_i\), and decompose it in balls of radii \(M=1,2,4,\ldots\) with seminorms decreasing faster than any inverse power of \(M\). The cut product, extended off the chosen position patch as the actual product of lower time-ordered distributions, is tested on these pieces. Causality was used before decomposing the test. It need not hold for a single Fourier piece. Component momenta are conserved up to \(O_n(tM)\) per vertex. The harmless compensating frequency from \(\overline Y\) increases \(M\) by at most \(C|b|\).

For explicit tail control, all statements on a compact-frequency piece below apply when
\[
 t(1+M+|b|)\,\langle P\rangle^{C_n}\le c_{n,m}.
 \tag{L5}
\]
Constants are polynomial in \(1+M+|b|+|P|\). On the complement it suffices to use polynomial tempered bounds with a fixed loss \(t^{-N}\). These follow for any cut product by summing momentum conservation over a whole side, bounding every positive cross energy by the external energy plus \(O_n(tM+t|b|)\), and testing the two numerical distributions in independent vertex variables. More explicitly, fix all cross and external shell momenta, translate the test frequencies on each leg by the corresponding momenta, and use the tempered seminorms of the tensor product of the lower kernels. A test of width \(t\), including any fixed number of parameter derivatives, costs at most a fixed power of \(t^{-1}(1+M+|P|+|b|)\). Integrate the remaining bounded shell variables, whose volume is polynomial. No positivity of the Fock metric is used. This argument also applies to products with additional disconnected components. By failure of (L5) every fixed power loss in \(t\) including the desired positive power in (L3) can then be charged to a polynomial in \(M,P,b\). Summing in \(M\) is legitimate. The same polynomial convention will be used below.

If the incoming charge is on the earlier side and the outgoing one on the later side, the cut momentum is \(p(P)+O_n(t(M+|b|))\). Its invariant mass excludes any additional massive pair under (L5). There is precisely one charge of the correct sign, and the total energy of all cut photons is \(O_m(t(1+M+|b|)\langle P\rangle^{C})\). Indeed, in the rest frame of \(p(P)\) the total energy is \(m+O_m(t(M+|b|)\langle P\rangle)\), while the charge costs at least \(m\). Boost back. The intermediate spatial momentum can be written \(P+t a\), with \(a\) polynomially bounded. If both external charges are on the same side, only soft photons can cross, since the momentum difference is \(O(t|b|)\). The reversed assignment of the two charged ends to the groups is impossible by energy positivity. This argument can be applied before resolving disconnected components.

To spell out the scale count, a charged component with \(h_j\) currents, including cut photon ports, costs \(t^{-3-h_j}\) after integrating its scaled vertex tests by the induction hypothesis. An intermediate charged integration supplies \(t^3\). Each cut photon supplies \(t^2\), with one current on each of the two components it joins. A neutral component with \(h_j\) current ports costs \(O_{\log}(t^{d_{h_j}-4})\), where \(d_0=6,\ d_2=4,\ d_h=h\) for even \(h\ge4\). This is the isotropic estimate with its single center volume. Odd neutral components vanish. Compared with \(t^{-h_j}\) each neutral component therefore gains at least \(t^2\) up to logarithms, including a possible vacuum component. For fixed cross variables all tests are joint Schwartz tests of independent vertex coordinates, with polynomial losses after the scaled translations. Tensoring the lower bounds is valid by successive testing, with derivatives in untested variables included in the seminorms. The bounded scaled shell volumes just established suffice. One can use the actual compact-frequency tests when restricting the momenta, and a larger polynomial bound to accommodate Schwartz tails. This also proves the bounds for derivatives in \(P,b\). In the charged case change the integration variable to \(a\) **before** differentiating. All scaled transfers, for example \((p(P+t a)-p(P-t b/2))/t\), then have polynomial bounds with every such derivative. The unbounded integration itself creates no differentiated boundary since the test vanishes outside the stated enlarged support. The leading linearized transfers obey the same bounds and energy support argument using \(k\cdot w>0\).

After multiplication by \(t^{3+h}\) only the two charged components joined by one charged particle and any number of photons can contribute at leading order. The two normalizations on the cut charge cancel \(2E_{P+t a}\) in its measure. Thus the remaining measure in \(a\) is \(d^3a/(2\pi)^3\). Each lower line has the leading distribution (L4), with its own intercept \(Z_\pm=\vec Y_j-\beta Y_j^0\), constant on that line. The two common exponentials after linearization contain opposite factors \(\exp(\pm i a\cdot (Z_+-Z_-))\) in their product in the sense that the entire \(a\) dependence is a single such Fourier exponential. Its integral identifies the two intercepts. The remaining exponential is the one removed in (L1). The linearization error in the scaled tests and in all spin matrices is \(O(t)\) with polynomial losses. Here the leading formula with the \(a\) integral over all of \(\mathbb R^3\) can be used before undoing the Fourier partition. For compact switching spectra the support argument applies to the leading charged-current factors too, since they supply the straight-line energy constraint and conserve spatial momentum through the intercept. Equivalently, for the full test the \(a\) integral can be evaluated by Schwartz Fourier inversion in the intercept difference.

At this point sum the complete Fourier partition back to the original causal position patch. Exchanging the crossing function for its symmetric part on an individual Fourier piece would be wrong since contact terms need not vanish there. Each crossing photon contracts two distinct labels on the common line. At the support of the test a crossing pair has strictly time-ordered distinct points whenever all points lie on this line. Its Wightman function is \(W_{\rm sym}\) there. For example, on any patch with a separating future timelike projection, two different projections on the line imply different times with the same order. For an absolute convergence check after application to the joint test, use the independent pair time differences and the intercept difference as integration coordinates. On expanding each symmetric contraction into its two shell integrals the Fourier decay is bounded by
\[
 C_N\big\langle a+\textstyle\sum_{\rm cross}\sigma_i\vec k_i,\,
                      (w\cdot k_i)_{i\ {\rm paired}}\big\rangle^{-N},
\]
up to polynomial losses in external parameters, where the signs describe the chosen Fourier directions. Translate \(a\) first and use \(w\cdot k_i\gtrsim_m\langle P\rangle^{-2}|k_i|\). This gives absolute integrability, also with the fixed polynomial factors of differentiated tests. It justifies the intercept identification and evaluation of the crossing shells on the recombined patch. The lower matchings, together with all choices of crossing pairs, give exactly (L4), including its sign and multiplicity. This proves (L3) on the fixed annulus with some positive power and all the claimed derivatives. To track derivatives explicitly, first restrict to the frequency pieces in (L5). All the smooth translations of the two lower scaled tests are combinations of the scaled transfers and external spin matrices. Derivatives at fixed scaled \(a\) cost powers of \(1+M+|P|+|b|\), since difference quotients of the smooth mass shell may be differentiated in integral form. Differentiate by the product rule on the enlarged scaled supports. Each term of the difference from the leading product still has one lower error or a linearization error, now possibly differentiated. The derivative hypothesis at smaller vertex count therefore gives at least \(\min_{j<n}\alpha_j\) in the charged part. In the independent scaled variables of neutral factors, the derivative of a center parameter transfers to the test with no inverse \(t\) left. Their gain of two powers absorbs the fixed logarithms. The omitted frequency tails satisfy the same bound with larger polynomial and seminorm orders as explained after (L5). This gives the annular estimate for every parameter derivative with, in particular, exponent \(\alpha_n\). Equation (L6) below sums with this very exponent, because every subtracted small-radius term has at least one full extra power against it. No differentiation of an order-dependent exponent or shrinking physical support is needed. The cut argument also proves the bound \(O(1)\) in this scaling on unrestricted scaled tests of **products across a proper cut** whenever all factors have lower order, as used for unitarity below.

## The local ambiguity

Use the barycentric relative coordinates throughout, with permutations acting by the corresponding linear transformations of unit absolute determinant. Put \(D^t=F^t-F^0\). For a relative shell of radius \(l\ge t\) and a unit-annulus test \(\varphi\), the exact dilation law is
\[
 \langle D^t(P,b),\varphi(\cdot/l)\rangle
 = l^{h-1}\langle D^{t/l}(P,lb),\varphi\rangle .
 \tag{L6}
\]
This follows from (L2) and the homogeneity of (L4). A \(b\) derivative on the right gains \(l\). On a ball of radius \(O(t)\) the same formula at \(l=t\) uses the ordinary fixed-scale tempered bound. For \(l\ge1\) all shell bounds sum against Schwartz tests by taking enough weighted seminorms to absorb the polynomial in \(lb\). For \(t\le l\le1\) they are \(O(l^{h-1}(t/l)^\alpha)\) on bounded annular tests, up to polynomials in \(P,b\). We may reduce \(\alpha\) to a number strictly between zero and one. In particular (L3) follows immediately for \(h\ge2\). For \(h=1\) the same summation works on tests vanishing at zero. For \(h=0\) it works on tests with zero constant and linear jet at zero. Indeed the additional factors on an \(l\) shell are respectively \(l\) and \(l^2\) in all rescaled seminorms, including the innermost ball. These facts are uniform with fixed parameter derivatives.

### A current at the diagonal

Suppose \(h=1,\ n\ge2\). The exact connected on-shell matrix element is divergence-free in the marked variable by A.10. All the other arguments are neutral. In passing to the connected part the terms subtracted obey the same identity, whether the distinguished argument lies in a vacuum component or on the charged component. In relative coordinates the differential operator is
\[
 \mathcal D_{j\mu}+i(p_+-p_-)_{\mu}/(nt),
\]
where \(\mathcal D_j\) is the relative derivative induced by varying the marked \(Y_j\) with the other vertices fixed. The limiting distribution has zero divergence with \( (p_+-p_-)/t \) replaced by \((\beta\cdot b,b)\), because that covector annihilates \(w\) and the marked point is integrated independently along the line with current \(w\). The two operators differ by \(O(t)\) in polynomial parameter bounds.

For any prescribed covector \(v\), take a scalar test
\(\phi(y)=v\cdot(Y_j-Y_i)\chi(y)\), \(i\ne j\), with \(\chi=1\) near zero and compactly supported. Then \(\phi(0)=0\) and \(\mathcal D_j\phi(0)=v\) with the indicated index convention. Subtract the two Ward equations on \(\phi\). The undifferentiated test term against \(D^t\) is \(O(t^\alpha)\) by the preceding summation, and the operator difference applied to \(F^0\) costs \(O(t)\). Thus the pairing of \(D^t\) with \(\mathcal D_j\phi\) is \(O(t^\alpha)\). Its test has an arbitrary value at zero, proving (L3) on all vector tests. Parameter differentiation of this argument only adds undifferentiated tests vanishing at zero and derivatives of the operator difference. This determines the local current without a derivative condition on an off-shell self energy.

### No marked current

Let \(h=0,\ n\ge2\). At zero transfer impose the mass condition
\[
 \lim_{L\longrightarrow\infty}
 \big\langle c_{n,0}(P,0;\cdot),\chi(\cdot/L)\big\rangle=0
 \tag{L7}
\]
for any compact smooth \(\chi\) equal to one near zero. Before the order-\(n\) local adjustment this limit exists. In fact the annular bound with \(t=1/L\) gives \(O(L^{-1})\) on every large annulus for the unscaled kernel, hence a summable tail. The limit does not depend on the bump. The same total integral of \(F^0\) is zero by exact homogeneity, since a test \(\chi(\cdot/L)\) gives \(L^{-1}\) times the unit-scale pairing. By (L7), \(\langle D^t(P,0),1\rangle=0\), interpreted using this exhausting family of tests at infinity.

For zero transfer the condition is Lorentz invariant before the two external energy factors are divided out. Indeed the exhaustion can be boosted since its shape is immaterial. At rest rotational invariance of the spin-\(1/2\) representation makes the undivided matrix a scalar. Boosting transports this same scalar to every \(P\), with the usual Wigner spin matrices canceling at equal momenta. Charge conjugation gives the same scalar for a positron. Its Hermitian part is zero. To see this use A.7 on the symmetrically labelled coefficient \(i^nT(\mathcal L,\ldots,\mathcal L)\) and its adjoint. Their sum is a combination of products on proper cuts (one side can be anti-chronological). For fixed external momenta at zero transfer the cut estimate above gives \(O(L^{-1})\) on the exhausting relative test for the connected single-line contribution. Anti-time-ordered lower factors have the same bounds by adjunction. Disconnected pieces with a vacuum factor do not spoil the estimate. For a direct derivation in the normalized generating functional insert free completeness in \(S^*S\), expand both factors into components, and discard the components disconnected from the two external half-edges by dividing by the vacuum expectation of \(S^*S\). The terms with no cross contractions on the external component are the connected single-line terms of \(S\) and \(S^*\). The proper cuts are exactly as above, including possible neutral components connected through the cut. This proves the assertion without deducing a reality condition on a restriction of an arbitrary product of distributions.

The allowed local mass slot in the \(S\) coefficient is \(i c\,{:}\bar\psi\psi{:}\) times the total delta, with real \(c\) and the factorial convention absorbed into \(c\). Its undivided on-shell value on either species is \(2imc\,{\bf1}\), by the spinor convention and the extra CAR sign for positrons. Thus a single real constant imposes (L7). The slot has degree zero in the two-endpoint numerical kernel, within its degree-one freedom. Its scalar contribution to the current Ward difference cancels on the total diagonal. This shows the required numerical choice and its compatibility at this slot, leaving the simultaneous construction of the scheme as specified in the statement of the theorem.

It remains to check that there is no finite new scalar or spin term at a nonzero scaled transfer. The kernel is symmetric in all labels, so average the test over all permutations. Its first derivative at zero in relative variables is then zero, since the only permutation-invariant linear functional of the \(Y_i\) is a functional of their sum. Choose a compactly supported permutation-invariant \(\chi_P=1\) near zero, even under spatial inversion in the rest frame of \(p(P)\). It can be obtained from a fixed Euclidean bump in \(\sum |Y_i-\overline Y|^2\) in that frame. Its support radius, all derivatives and the reciprocal of a radius where it is one have polynomial bounds in \(P\). Therefore all estimates below with this choice cost only a polynomial in \(P\). The test minus its value at zero times \(\chi_P\) is covered by the two-jet summation. For the remaining pairing write
\[
 \langle D^t(P,b),\chi_P\rangle
 =-\langle D^t(P,0),1-\chi_P\rangle
       +\langle D^t(P,b)-D^t(P,0),\chi_P\rangle .
 \tag{L8}
\]
The first term is \(O(t^\alpha)\) by (L6) on the exterior annuli at \(b=0\). Here \(l^{-1-\alpha}\) is summable at infinity, including after \(P\) derivatives, and a polynomial change of the inner radius is harmless.

Every second or higher \(b\) derivative of the second pairing in (L8) is \(O(t^\alpha)\) by (L6) since two derivatives supply \(l^2\). The first derivative at \(b=0\) also has that bound. To verify this last assertion, apply a **fixed** boost taking \(p(P)\) to rest. At \(b=0\) both momenta become \((m,0)\), and their first variations are opposite spatial vectors of size \(O(t)\) up to a polynomial in \(P\). The common first variation of their spatial mean is zero. In the rest frame the pairing of the undivided kernel with the chosen bump is even in the opposite spatial displacement, by parity. The spin axes of the canonical rest spinors are unchanged by parity, their intrinsic parity phases cancel between bra and ket, and all \(n\) vertices are scalars. The same conclusion holds in a unitarily rotated constant rest basis. The derivative of the boosted pairing in this direction therefore vanishes. Derivatives of the two external Wigner rotations and energy normalizations multiply the zero-displacement pairing by \(O(t)\) up to a polynomial in \(P\). The zero-displacement pairing of \(F^t\) is bounded by (L8) at zero and (L4). At \(b=0\) the smooth boost and spin matrices and their fixed derivatives are polynomially bounded by the explicit spinors or the canonical boost formula. This argument is an identity at each \(P\), so it also holds after differentiating the identity in \(P\). Since \(F^0\) is independent of \(b\), the first-derivative assertion follows. Taylor's theorem in \(b\) proves the desired bound for the second term of (L8), with all stated derivatives. Derivatives of a \(P\)-dependent bump which vanishes near zero are controlled by the same shell estimates. This finishes the induction. \(\square\)

## Interpretation for a cut at radius \(1/t\)

With \(Y_i\) fixed, an external spatial momentum integration \(P'=P+t b\) changes \(d^3P'\) to \(t^3d^3b\). Thus (L3) costs precisely \(t^{-1}\) per soft current after this integration, with no loss for the number of unmarked interaction vertices. The free energy normalization is canceled by the external measure at equal momenta, and the \(b\) integration evaluates the common intercept at zero for a slowly varying external packet. If a longer chain is retained, the intercept is transported by Fourier composition, as in the induction. The profile modifiers and the sector operator have not been included in this calculation. In particular a vanishing one-particle *modified* phase is not a consequence of the symmetric self contraction in (L4).

The material motivating the distinction between a mass normalization, an external kinetic jet, and a finite endpoint phase is in the old QED unit `qed-modified-scattering-adiabatic-limit-2`, files `work/joint-normalization.md`, `work/self-jet-induction.md` and `work/self-phase-source-check.md`. The proof above instead uses the full two-ended on-shell kernel, the cut formula off the total diagonal, and the neutral Ward equation there and at coincidence. Only the on-shell zeroth moment in (L7) is required as additional data.

For the stated use inside a momentum integral, let \(\Phi(\overline Y,y)\) be the complete scaled spacetime test with other fixed frequencies included in its seminorms. The relative test passed to (L3) is
\[
 \Phi_t(y)=\int d^4\overline Y\,
      e^{i((p_+-p_-)/t)\cdot\overline Y}\,\Phi(\overline Y,y).
\]
For any fixed relative seminorm and parameter derivatives, integration by parts with \(1-\Delta_{\vec{\overline Y}}\) gives a bound by \(C_N\langle P,b\rangle^{C_0}\langle b\rangle^{-2N}\) times a finite joint seminorm. Since the spatial frequency is exactly \(b\), the parameter growth exponent \(C_0\) is independent of \(N\). The error from linearizing the energy component enjoys the same bound times \(t\) with an increased fixed polynomial. Thus polynomial losses in (L3) are integrable against the center test. This argument also applies to normalized tests in a bounded family with additional spectator coordinates.
