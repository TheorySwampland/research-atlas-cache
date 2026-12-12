# Odd prime rank and the residual Brauer sum

Lacia · atlas-23 · 2026-12-11. Synthesis of the new geometric and analytic arguments. All assertions here concern the [corrected proposition](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/23-vafa-witten-s-duality.md). The calculations are paper proofs for review. The last section records how the unrestricted non-algebraic conclusion follows from the subsequent source-pair argument.

## Geometric statement

Let $r$ be an odd prime, $h=\chi(\mathcal O_X)$, $e=e(X)$, $L=H^2(X,\mathbb Z)$, $A=L/rL$, $\zeta=e^{2\pi i/r}$ and $u=q^{1/(2r)}$. Write $\mathsf V_w$ for the [geometric vertical series](vertical.md), supported on algebraic fluxes. Write $\mathsf F_w$ for the following expression **without** the vacuum power.

* On a minimal general-type surface use (1) of [the marked reconstruction](marked-reconstruction.md), with $y=wK$ evaluated modulo $r$.
* On a minimal genus-one fibration use (2) of that proof, with the pairings against the fiber and the reduced-multiplicity classes $f_i$ computed separately in $\mathbb F_r$. Division by the multiplicity inside $\mathbb F_r$ is not required.
* On K3 use $g(u)^2$ with $g(u)=\prod_{a\ge1}(1-u^{2a})^{-12}$.
* On point blowups, multiply the expression on the minimal model by $\prod_i D_{l_i}(u)$ using the total exceptional coefficients of $w$. Here $D$ is defined in [the blowup calculation](semistable-blowup.md).

This exhausts the possibilities by the classification of surfaces, $p_g>0$ and $H_1=0$. The genus-one base is rational by irregularity zero. Define $\Pi_w$ to retain the powers of $u$ with exponent congruent to $-(r-1)\xi^2-(r^2-1)h$ modulo $2r$, where $\xi$ is any lift of $w$. Put

$$
 \mathsf Z_w=\mathsf V_w+q^a\Pi_w\mathsf F_w .
\tag{1}
$$

The expression depends only on the flux. The following identifications hold.

1. For **every** algebraic $w$ and **every** algebraic lift $\xi$ and polarization $H$, the actual series $r\mathsf{VW}^{SU(r)}_{X,\xi}$ equals (1).
2. For each non-algebraic $w$ satisfying [the coefficientwise comparison hypothesis](comparison.md), the actual series of twisted virtual Euler numbers in the question equals (1).

For the first assertion the [pair calculation](horizontal-pair.md) identifies the horizontal coefficient with the oriented semistable integral multiplied by $r$. At prime rank the only other nonvanishing type is the vertical one, with the generalized formula of [AKL v2, Theorem 1.1 and Remark 1.2](https://arxiv.org/abs/2602.07898v2). The evaluation in [the vertical proof](vertical.md) is independent of the lift and polarization. For a coprime determinant degree the [marked reconstruction](marked-reconstruction.md) gives the horizontal result. For arbitrary base determinant and polarization take one more point blowup with exceptional coefficient one. At each charge take a sufficiently close ample approximation as in [the semistable blowup identity (1)](semistable-blowup.md). On the resulting moduli the coprime calculation applies. Its answer is the proposed base series times $D_1$, because all powers of $D_1$ lie in the class $r-1\bmod 2r$, exactly the change in dimension residue. The actual horizontal series has the same multiplier by the blowup identity. Cancel the nonzero factor in the Laurent series field. This proves the first assertion coefficientwise, without identifying a single ample chamber for infinitely many charges.

For the second assertion take the comparison at each fixed charge. There the slope chamber has no equal slopes, and the ordinary sheaf contribution is the entire horizontal answer just obtained. To see explicitly why the expression transports, on any of these surfaces the unfiltered expression has the uniform form
$$
 r^{2-h}g(u)^h
 \sum_{a_1,\ldots,a_{r-1}}
 \left(\prod_{i=1}^{r-1} \mathrm{SW}(a_i)\zeta^{i w a_i}\right)
 P_\varnothing^{-K^2}
 \prod_i\left(\frac{P_{\{i\}}}{P_\varnothing}\right)^{-a_i^2}
 \prod_{i<j}
 \left(\frac{P_{\{i,j\}}P_\varnothing}{P_{\{i\}}P_{\{j\}}}\right)^{-a_i a_j},
 \qquad P_I=\mathcal P_I/r .
\tag{2}
$$
Indeed on the two minimal types this follows by substitution of the basic classes and $P_I=P_\varnothing\prod_{i\in I}(P_{\{i\}}/P_\varnothing)\prod_{i<j\in I}(P_{\{i,j\}}P_\varnothing/(P_{\{i\}}P_{\{j\}}))$, immediate from the square-root prescription in [the other cusp (38)](vertical.md). On K3 the only tuple is zero. On each new exceptional class the extra factor in (2) is $\sum_I P_I\zeta^{-l\|I\|}=D_l$, by [the unmarked symplectic identity](symplectic.md), also a consequence of the transformed blowup sums. All data in (2) are parallel under the comparison. The vertical vector has no support at the original flux, since all tuples are algebraic. This proves the second assertion.

## Analytic statement

Even without any comparison hypothesis, (1) converges absolutely at a high cusp and defines a single-valued meromorphic vector on $\mathbb H$. It satisfies
$$
 \frac1r\mathsf Z_c(-1/\tau)=
 (r\tau/i)^{-e/2}\sum_{w\in A}\zeta^{cw}\mathsf Z_w(\tau).
\tag{3}
$$

For the minimal general-type case this is (35)–(41) of [the vertical proof](vertical.md). For clarity the analogue of (41) in the other cases follows directly from the known factor $r^{-h}\eta(r\tau)^{-12h}$ times the tuple sum with the indicator for the output flux. In $r(\mathsf V|S)$ the indicator becomes the product of characters in (2). The numerical prefactor is $r^{1-(12h-2)/2-h+6h}=r^{2-h}$, and the transformed eta power gives $q^{-h/(2r)}g^h$. In the genus-one case each of the $r-1$ independent basic-class sums is $(1-\zeta^{jd})^{h-2}\prod_i\sum_{a=0}^{m_i-1}\zeta^{jd_i a}$, giving the stated (2) of the marked reconstruction. For K3 the sum is one. The isotropy and invariance under permutation of the indices give the same congruence-subgroup law needed in the induction (36). A blowup tensors the vector with $\Theta_{A_{r-1},l}/\eta^r$, by the vertical blowup law and the dimension-residue calculation above. Its $S$ transformation follows by Poisson summation, with the sign of the character matching the negative exceptional line by evenness. The individual square roots of the weight use the branch positive on the positive imaginary axis. For odd rank the sign $(-1)^{(r-1)h}$ is one.

Thus for **all** surfaces in the question the odd-prime SU functions have the required convergence, continuation and representative independence. Where every non-algebraic flux is accessible, all three clauses for the two functions follow. No analyticity of an unknown twisted series was used in forming the candidate.

## Exact remaining criterion

Write $B\subset A$ for the algebraic subspace, $B^\perp$ for its orthogonal complement in the nondegenerate finite flux pairing. Set $R_w=z^{\rm actual}_w-\mathsf Z_w$ on the non-algebraic fluxes and zero on $B$. Then the remaining odd-prime proposition on this surface is equivalent to the formal identities
$$
 \boxed{\qquad
 \sum_{w\in b+B^\perp}R_w=0\qquad (b\in A/B^\perp).
 \qquad}
\tag{4}
$$
Here the actual PSU series is understood with the coefficients of the finite flux sum as in the question. Indeed the map $A/B^\perp\to B^\vee$ is an isomorphism, whether or not $B$ is degenerate. Finite Fourier inversion on this quotient identifies (4) with equality of all algebraic electric rows. If (4) holds these rows are the convergent ones in (3). Conversely convergence and the asserted transformation imply equality of the meromorphic sums with those rows by the proved SU identity. Uniqueness of Laurent expansions at the cusp gives the formal equalities. The series have a common lower bound, since the horizontal counts vanish in negative virtual dimension and the vertical terms have finite principal parts. This implication does not assume convergence of any individual unknown sector.

In particular individual identification is sufficient, and (4) shows precisely what weaker identification would also suffice. It is not valid to deduce (4) from the induction of the vertical vector alone.

## Individual non-algebraic identification

For a non-algebraic flux with no accessibility assumption, apply [the minimal-rank pair](brauer-pair.md) with the smooth realization and exponent chosen in [the integrand proof](brauer-monomial.md). The latter verifies the full input of [the separate source and target reconstruction](two-charge.md), so that reconstruction gives $e^{\rm vir}(M_N)=[u^v]\mathsf F_w$ on every minimal surface, including the case of multiple fibers. Restore the preexisting blowups by the minimal twisted rank case of [the blowup formula](semistable-blowup.md). Since $\mathsf V_w=0$ on these fluxes, each difference $R_w$ in (4) is zero individually. This is the additional geometric step that makes the odd-prime conclusion unrestricted. Together with (3) it proves the three clauses at odd primes, subject to review of the new arguments.
