# Review record

Working, 2026-12-12 UTC. The review is mathematical and internal to the attempt. A search for a counterexample and a consistency check have weaker force than proof verification. No formal verification has been performed.

## Version and convention

* The [version ledger](source.md) separates the merged official entry from two superseded statements. The counterexample in the previous local unit depends on a support condition the merged entry excludes.
* The explicit fermionic convention is (S1) and its extraction exponent in [scheme.md](scheme.md). The prescription immediately following (2.3) in Duch v2 identifies the signs by ordinary Wick expansion. The sentence on even arguments at that point cannot in general be used to drop extraction signs after taking separate left derivatives. The separated-point test at the end of the scheme proof documents the distinction. The main result uses the graded product compatible with A.1, A.4 and ordinary contraction.
* The algebraic sign checks use the Krein commutator, both positive cutoff Coulomb signs, opposite intertwiner Coulomb signs, the positive scalar Weyl exponent and the corrected Dirac and ghost conventions. The Ward coefficient in the question is used rather than the prefactor of N.W in Duch v2.

## First review pass

The draft at `2e21a08` covered all four clauses. The first pass assigned separate readers to the normalization and single line, photon bounds, large-position estimates and final comparison. The points below identify the requested checks and the subsequent changes.

| Interface | Review finding and response |
| --- | --- |
| A.5, A.9 and A.10 | Expanded the Grassmann translation formula into an explicit sign for ordered left derivatives. Recorded the scalar contact cancellation in the next Ward step. No new mass-shell derivative is used. |
| (L3) and (L7) | Fixed the positive exponent independently of the finite derivative orders, recorded center-frequency decay, and placed the symmetric replacement of the cross contraction **after** recombination on the causal patch. Parity at fixed rest momentum and two transfer derivatives control the apparent finite local term in (L8). |
| (N1) | [The joint-test proof](photon.md#joint-tests-and-positivity-of-the-envelope) specifies a positive envelope after contraction, the order of taking suprema, choice of centers and dimensions of the windows. Fixed-total Schur is applied to that envelope. A family of bounds on signed operators alone would be insufficient. The optional stronger angular estimates in neutral.md after (13) are not dependencies. |
| (P1)–(P3) | The charged endpoints within a cell must remain a summed two-ended kernel. Isolated fermion contractions were excluded from the assertion. In the detection refinement the first edge uses the full coarse cell's lower depth, since this cell can be much wider than the auxiliary boxes. |
| (P4)–(P6) | Gave a second argument fixing the internal positions of each final group and dilating only centers. It keeps the numerical distribution order \(N_0\) independent of the number of integrations by parts. The large massive terms in this proof retain their true phases and never see Schur spectator replacements. |
| (T2) | Ordinary coarse derivative bounds are stipulated for full Schwartz rapid tails. On the main terms all time parameters are independent and give simultaneous Fourier decay, permitting absolute integration in the exposed transfers and removal of the energy windows. The proof records the inverse-product order, the finite receiving seminorms and the slack between producing and receiving momentum cutoffs. A point-ray Coulomb multiplier never acts on a bad packet. |
| (T4)–(T6), (V2)–(V7) | Separate sign recomputation gives \(W-W^{\rm op}=-2i\,\mathrm{sgn}(x^0)D\). The logarithmic derivatives involve the future and past halves, respectively. The two commutators with the sector pulse cancel the two classical insertions in (V6). The free BRST commutator gives the plus \(e\) in (V7). |

These checks have not supplied external validation. The interfaces most sensitive to an error are the uniformity of the photon induction in all of the relative apertures, the retention of the actual massive terms in the dilation argument, and propagation of packet errors on the one-sided timelike comparison. A final check should track the same kernels through all three steps.

## Check against the isolated charge at second order

The earlier unit's [phase check](https://github.com/TheorySwampland/qed-infrared-scattering/blob/fbf2c72ebd604f17b6dd6ee32be5486558c9fa1a/research/qed-modified-scattering-adiabatic-limit-2/work/self-phase-source-check.md) retains a nonzero finite contribution even though the Coulomb quadratic on one particle has no self term. The present argument must allow it. Here is the comparison, on a compact massive chart.

For an unmodified single charge with no exterior photons, put \(g_w(u)=g(wu)\). The \(n=2,h=0\) term of (L4), after the center integration and division by \(2!\), has coefficient
\[
 \frac{w^2}{2}\int d\mu_0(K)\,
           |\widetilde g_w(w\cdot K)|^2
 =\frac{1}{8\pi^2}\int_0^\infty u|\widetilde g_w(u)|^2\,du .
\]
Here the transform of the one-variable function is one dimensional. The angular integral of \(w^2/(1-\beta\cdot\omega)^2\) is \(4\pi\). The vacuum term vanishes by the neutral bound. The positive sign is the product of \(i^2\) and the photon metric sign. The value depends on \(g\), as allowed before the modifiers.

For the two half currents let \(O=A_+(g_R)\), \(I=A_-(g_R)\). Their *sum* has the full-line wave to leading order in the norm relevant here. Indeed in coordinate time the sum has Fourier integral
\(R w^\mu\int dz\,\eta(z)e^{ik\cdot z}\int du\,g(wu+z/R)e^{iRk\cdot w u}\).
The full \(u\)-integral has no endpoint. Taylor expansion in \(z/R\) and in \(K\cdot z/R\), \(K=R k\), with integrations by parts in \(u\) gives error \(O_N(\langle K\rangle^{-N})\) in the wave, hence \(O(R^{-1})\) in shell norm. The first microscopic photon insertion at this order also has that leading wave by the single vertex and the small spatial transfer integral. The same bound follows by setting \(\vec p'=\vec p+\vec b/R\) in the single vertex. The total-energy mismatch outside bounded \(K,b\) gives arbitrary Fourier decay in \((K,b)\) on a compact massive chart since \(1-|\beta|\) is bounded below there. Taylor subtraction then gives \(O(R^{-1})\) in the integrated shell norm. Each separate half costs at most a square root of a logarithm, so these errors disappear in the second-order product.

Thus the second-order expression on this channel retains the term \([O,I]/2\) from the ordered product of the three linear exponentials. The sector commutator with their leading sum vanishes. In the rest frame the integral for \([O,I]\) at unit switching has weight
\[
       \frac{i}{2\pi}\frac{(r-a)_+-(-r-a)_+}{2r},
 \qquad a=z^0-z'^0,\quad r=|\vec z-\vec z'|
\]
against the product of the two boosted profiles. It follows by integrating the two nonnegative proper times at fixed sum. The absolute weight at finite switching is bounded by \(C(1+|a|/r)\), which is integrable against the absolute profile product. Exchange of \(z,z'\) averages the fraction to \(1/2\). Hence \([O,I]/2\) tends to \(i/(8\pi)\) as in the earlier result. The derivative comparison (T5)–(T6) takes place at separated times and never sets this constant to zero. This check is independent of any claim of vanishing of this channel in a source discussion. It is not an input to the all-order proof.

## Synthesis and independent reading

The internal checks above were followed by a fresh end-to-end reading of the proof in reverse dependency order, starting at [the limit argument](limit.md). It found no surviving counterconfiguration for the ordinary graded convention. In particular the use of A.4 on the enlarged packets was checked again. The [finite-product argument](timelike.md#finite-products) now records the density proof in positive polynomially weighted \(L^2\) norms. The point of this choice is that removing a ball at the massless origin need not converge in the full angular Schwartz topology.

I also checked the separate review notes under `research-task/task/research-swarm/lean/review/`, without changing them. The versions read on 12 December 2026 UTC were working files, with Git blob identifiers as follows.

| File | Blob | Scope used |
| --- | --- | --- |
| `qed-input.md` | `102b3020940176ffbbc251a092a6a29c04eaf829` | Discusses (L3) and (N1) at `80413b9` under their hypotheses. Its (N1) check uses the fixed-total formulas. |
| `qed-estimate.md` | `474467c7d15682bce6b3edf54457d65f3ef86a42` | Conditional check of (P) through (T), including the revision on derivative order, absolute convergence and angular assumptions. |
| `qed-limit.md` | `89f32b801376929e02e726431fad4007043dff9e` | Checks the passage to (V1) and (0)–(3) conditional on local inputs. It separates the two photon cap estimates and the producing and receiving localizations. |

The numerical support margin is now explicit at the end of [the comparison](timelike.md#quantitative-passage-through-products). On the positive two-port estimate the varied position is summed before invoking the symmetric jet cancellation. The proof retains the original massive branch until after the common dilation. The companion notes are not inputs to the argument. They check overlapping portions with different assumptions and should not be counted as three certifications of the entire theorem.

No mathematical gap is being intentionally left as a hypothesis of the main assertion. In particular the only normalization inputs to the local estimates are constructed in the simultaneous induction. The principal points for further adversarial review are the estimates identified above. A paper proof of a new claim in this setting needs scrutiny beyond project-internal review. There is no claim of a Lean theorem, a verified solution in the published literature, or a result on the superseded test spaces.

## Reading edition check

The main mathematical sources of the reading edition are at `eb0b23c2d347fc30f3fe00a6657e44ee85980795`. The edition omits the optional finite-moment and higher collinear refinements. Its selection of source sections is explicit in `render.py`. In particular the joint-test proof of the relative-volume count, the fixed internal coordinates for (P6), both charged endpoint slots, (T2) with the simultaneous Fourier estimate, and the support margin in the receiving estimate are included. The PDF edition identifier is `15d0bddeb2`. The file has 75 pages and SHA-256 `6e4b6c67533fdf250a536ee022565f369545d65a0da4c10cc9c8e91dbcec14a3`.

I checked the TeX log, page renderings, internal PDF destinations, local Markdown links, main tagged equations and extracted text. The compiled document contains 73 tagged displays. The 95 internal PDF links resolve. These checks concern the reading edition only. They supply no mathematical premise.
