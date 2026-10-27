# Joint inertia source, regular operator core, and a spatial kinetic barrier

**Goal.** Continue problem 0070: determine whether the canonical relative BFSS operators have exact positive point eigenvalues with a finite positive accumulation value of $2N\epsilon_N$ along increasing ranks.

**Route.** Pay the missing cross-child radius in the simultaneous inertia gate, transfer the actual leading current through noncommuting compact projections, remove the singular reducible cone in the original operator graph, and test the previous negative comparison fiber by its actual spatial kinetic cost.

**Status.** Four new proof notes have passed independent cross-review and exact algebraic checks. The original existence/exclusion problem remains unresolved.

**One-sentence conclusion.** A jointly good-inertia coefficient now retains the original leading current and first-order source scale; the reducible cone is removable for the original Hamiltonian graph, and the entire fixed-width family neighborhood of the preceding negative well has a positive actual Dirichlet gap.

## Result

The original operators, complete color inertia, all Spin(9) sectors, both fermion parities, actual pattern measures and full source residuals are retained. A leading-current conclusion is conditional on the existing canonical reduction of an exact massive-window witness. No witness is assumed to exist.

### 1. The leading-current transfer gap is closed

The previous product gate had a small unweighted norm error and a paid first-order commutator. That did not control the radius of one child on the bad set of another child. The [coupled gate](work/coupled-inertia-gate.md) uses

$$
\mathscr R_\pi^2=1+\sum_{a:n_a\ge2}|X_a|^2,
\qquad X_a=s_{n_a}y_a,
$$

and adds $\mathscr R_\pi^{-2/\beta_{n_a}}$ to each child's outer inertia threshold. Conditioning on the other coordinates makes their radius factor cancel exactly in the original child tail estimate.

For every physical form vector, the resulting product multiplier $\Phi_\pi$ satisfies

$$
\boxed{
\int\mathscr R_\pi^2(1-\Phi_\pi^2)|v|^2
\le a^2\left(32q_{H_{\rm tot}}[v]+2C_{\rm M}N\|v\|^2\right).
}
$$

Pattern sums and continuous labels are included. No upper position moment is assumed. The complete product IMS identity still holds when the angles depend on several children, because its mixed derivatives cancel.

The [compact-current transfer](work/compact-current-transfer.md) derives the further actual response moment

$$
\||X|^2P_{n,\tau}\|\le c_2R_n^2.
$$

It follows from the source's proved $p<9/4$ position moment, with $p=2$. Consequently every soft curvature leg
$P_a w_aM_a+w_aM_aP_a-P_aw_aM_aP_a$ is a bounded operator. The full noncommuting projection algebra can therefore be retained.

If $\mathfrak S_N$ bounds the sum of those soft operators and $\mathfrak D_N$ is the already paid soft Ward constant, choose

$$
a_N=\frac{N^{-4}}{1+\mathfrak S_N+\mathfrak D_N}.
$$

The actual product coefficient $\eta^\Phi=\Phi_N\eta$ then has simultaneous inner-good support and

$$
\boxed{
\mathcal J_{\rm hard}(\eta^\Phi)=q/3+o(q),\qquad
\frac{|\mathcal J_{\rm hard}(\eta)-\mathcal J_{\rm hard}(\eta^\Phi)|}{q}
=O(N^{-3}).
}
$$

Its exact first-order equation retains the source scale:

$$
T_\alpha\eta^\Phi=q\eta^\Phi\Gamma_\alpha+e_\alpha^\Phi,
\qquad
\|e_\alpha^\Phi\|\le r_N+O(N^{-7/2})=O(N^{-13/4}).
$$

The intrinsic compact-response constants are paid by the smaller gate parameter; they are not silently treated as polynomial in rank. The external forest floor is unchanged. The original signed weak current is used throughout. Only the deleted multiplier is asserted to be absolutely integrable.

There is a separate simultaneous restriction of the observed hard outputs:

$$
u^\Phi_{\pi,a}=\Phi_\pi C_a\eta_\pi.
$$

Every such output has joint good-inertia support, and the purely polynomial choice $a=N^{-4}$ already gives

$$
\mathcal J_{\rm joint}=q/3+o(q),\qquad
|\mathcal J_{\rm hard}(\eta)-\mathcal J_{\rm joint}|/q
=O(N^{-11/2}).
$$

These outputs differ from $C_a\Phi_\pi\eta_\pi$. The current effect of the different ordering is bounded explicitly. Their outgoing direct-sum residual retains the compact-projection commutator and is generally $O(N^{-1})$; only the newly added gate part is $O(N^{-3})$. It is not confused with the smaller residual of the single coefficient.

### 2. A smooth regular-locus operator core is available

The [smooth graph-core theorem](work/smooth-graph-core.md) avoids differentiating the nonsmooth minimum inertia eigenvalue. On the irreducible locus it uses

$$
b(y)=\left(\operatorname{Tr}I_y^{-1}\right)^{-1},
\qquad g_n/(n^2-1)\le b\le g_n.
$$

This scalar is smooth even when positive inertia eigenvalues cross. An exact adjoint-Casimir calculation proves

$$
|\nabla\log b|\le4\sqrt{n/g_n},\qquad
|\Delta\log b|\le80n^2/g_n.
$$

Combining this with the preceding Hardy, Rellich and original graph bounds gives globally smooth invariant cutoffs. With

$$
\mathcal R_n[u]=6\|L_nu\|^2+48h_n^2q_{L_n}[u]+400\|u\|^2,
$$

one explicit choice, for $0<\epsilon\le1$, satisfies

$$
\boxed{
\|[L_n,\chi_\epsilon]u\|
\le\frac{59}{128}\epsilon\,\mathcal R_n[u]^{1/2},
\qquad
\|\sigma(1-\chi_\epsilon)u\|
\le t h_n\,\mathcal R_n[u]^{1/2},
}
$$

where $t=2^{-31}\epsilon^2n^{-3/2}$ and $\sigma=\sqrt{1+|y|^2}$.
The cutoff preserves the entire original operator domain. For each fixed graph vector it converges to the identity in graph norm. Thus

$$
\overline{
L_n\big|_{[C_c^\infty(\mathbb R^{9(n^2-1)}\setminus\{g_n=0\})
\otimes F_n]^{SU(n)}}}=L_n.
$$

The full reducible cone therefore adds no operator-domain boundary condition. The proof also gives explicit uniform graph approximation on whole bounded spectral subspaces, a Duhamel commutator estimate for the actual dynamics, and smooth observed regularizations of the native mechanical connection.

These statements concern Hamiltonian graph vectors. They do not promote a general first-order forced coefficient to that domain. Uniform convergence on the entire graph unit ball is false; the note gives the dilation obstruction. A regular-locus core also does not provide a global gauge section or remove the curvature of the regular bundle.

### 3. The preceding negative-well family has a positive spatial gap

The previous batch constructed full-nine noncentral fibers with a strictly negative optimized gauge-comparison potential and a small balance-multiplier residual. The [spatial-exclusion theorem](work/nine-field-spatial-exclusion.md) now pays the actual kinetic cost of their complete family neighborhood.

The compact family includes arbitrary four-unitary parameters, the entire color orbit of the ninth fixed-spectrum matrix, all spatial rotations and an interval of both amplitudes. Its orbit cover uses the true three-eigenvalue stabilizer dimension

$$
q_n=n^2-\left(2m^2+(n-2m)^2\right)\le\frac58n^2,
\qquad m=\lfloor n/4\rfloor.
$$

A shortest geodesic to the stabilizer coset gives a global off-block exponential cover. Combining that cover with the four unitary parameters costs at most $(37/8)n^2$ matrix parameters. No choice of a global gauge chart is needed.

For every integer $n\ge400$, the complete Euclidean tubes satisfy

$$
\boxed{
L^D_{\{\operatorname{dist}(y,\mathcal F_n)<10^{-3}\}}>140,
\qquad
L^D_{\{\operatorname{dist}(y,\mathcal F_n)<2\cdot10^{-3}\}}>60.
}
$$

These are inequalities for the original spatial kinetic and fermion operator, with all Fock directions retained. The entire previous native operator-cap neighborhood of width $10^{-3}$ is contained in the first tube.

The whole global low spectral space has the observations

$$
\|\mathbf1_{\ell_n\le10^{-3}}\Pi_{[0,1]}(L_n)\|^2
\le4e^{-221(n^2-1)/40},
$$

$$
\|\mathbf1_{\ell_n\le2\cdot10^{-3}}\Pi_{[0,1]}(L_n)\|^2
\le4e^{-101(n^2-1)/40}.
$$

The outer tube gives enough margin to delete the entire original neighborhood from a bounded $o(h_n)$ form source with $o(h_n)$ Gram and squared-charge cost. The exact compact-response observer and a buffered Caccioppoli estimate transfer the same exponential gain to the actual stopped hard current and its local Lipschitz Ward flux.

For child ranks at least
$m_N=\max\{400,\lceil2\sqrt{\log N}\rceil\}$, their relative current debit is

$$
O_{A,B}\!\left(N^{-43/5}(1+\log N)^{1/3}\right)
+O_{A,B}(N^{-10/3}).
$$

The complete original source is retained. This resolves the spatial-packet question for the specified family neighborhood. It does not exclude complementary good-inertia configurations, claim that the family fills the remaining core, or produce a positive point eigenvalue.

## File and verification

| File | Role |
| --- | --- |
| [coupled-inertia-gate.md](work/coupled-inertia-gate.md) | Cross-child radius observation, coupled product IMS, source and joint-current transfer |
| [compact-current-transfer.md](work/compact-current-transfer.md) | Bounded soft curvature, original weak-current domain, noncommuting projection and outgoing-row budget |
| [smooth-graph-core.md](work/smooth-graph-core.md) | Smooth inverse-trace gap, actual Hamiltonian commutator, regular-locus core and spectral dynamics |
| [nine-field-spatial-exclusion.md](work/nine-field-spatial-exclusion.md) | Complete orbit cover, all-rank tube gap and actual source/current exclusion |
| [source.md](source.md) | Pinned dependency, review and claim boundary |
| [coupled_gate_certificate.py](check/coupled_gate_certificate.py) | Exact coupled-gradient, IMS, noncommutative soft-leg and source algebra |
| [smooth_graph_gate_certificate.py](check/smooth_graph_gate_certificate.py) | Exact Casimir, graph-cutoff and rank coefficient checks |
| [nine_field_spatial_certificate.py](check/nine_field_spatial_certificate.py) | Rational exponential certificates for the two all-rank volume rates and physical gaps |
| [coupled-gate-certificate.json](output/coupled-gate-certificate.json) | Reproducible coupled-gate output |
| [smooth-graph-gate-certificate.json](output/smooth-graph-gate-certificate.json) | Reproducible smooth graph-core output |
| [nine-field-spatial-certificate.json](output/nine-field-spatial-certificate.json) | Reproducible spatial-exclusion output |

The three certificates pass **77 named check groups**, including **11,253 additional exact rational rank inequalities** in the coupled-gate script. The latter count is incremented by the actual assertion helper. Universal product induction and noncommuting projection identities are checked symbolically; the all-rank mathematical statements do not rely on extrapolating sampled ranks.

From this attempt directory:

~~~bash
uv run --offline --no-project check/coupled_gate_certificate.py --output output/coupled-gate-certificate.json
uv run --offline --no-project check/smooth_graph_gate_certificate.py --output output/smooth-graph-gate-certificate.json
uv run --offline --no-project check/nine_field_spatial_certificate.py --output output/nine-field-spatial-certificate.json
~~~

The analytic arguments, physical domains, orbit cover and source interfaces were reviewed separately. These exact checks are not formal verification of the analytic theorems and are not numerical evidence for BFSS point spectrum.

## Frontier

There is now an actual joint-good coefficient carrying the inherited current, together with a regular-locus operator core and a concrete spatial deletion of the previous negative-well family. The unresolved task is to control the current on the complementary interacting geometry.

The coupled gate's full total-Hamiltonian Ward form still has spectator derivatives that the old child-coordinate Ward estimate alone does not pay. The transfer proved here does not use that unproved identity. Neither a positive finite-mass point atom nor eventual massive-window exclusion has been established.
