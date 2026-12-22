# A finite original-source witness for endpoint failure

**Second-batch update (2026-10-29 UTC).** The complete descendant collision in [source-relation.md](source-relation.md) now reduces every conformal return \(e_{r,m}\), and therefore this note's trace-defect packet, to \(Rq_\omega\) by explicit actual two-chains. A physically graded character kills the whole packet already. The previous conditional witness statements remain logically true, but the packet supplies no surviving channel for the required nonzero selected value; no cycle has been added as an artificial boundary.

Reference snapshot: `TheorySwampland/lin-pei-divisibility@edd7239f8a61783a03d6cfcba003655f43e8bae1`.

This note derives a finite family of explicit **original sphere one-cycles** that must detect any physically graded character with the required nonzero selected value. The cycles are not declared boundaries. Their vanishing under an actual endpoint lift is a separate consequence of the complete endpoint/contact theorem. No physical selected character or degree-two physical cochain is constructed.

## Source and exact trace-cycle representative

Use the complete original sphere complex \(C=C_\bullet^{\mathrm{sp}}(S;S^\vee,S)\), its original Hasse quotient and all actual five-residue boundaries. Put \(H=H_1(C)\). For \(m\ge r\ge2\), choose an original dual frame \(v_i\in S_m,\ \varphi_i\in S_m^\vee\) and define the literal chain
\[
\mathfrak e_{r,m}
=\sum_i Q(v_i,r-1;\varphi_i\circ L_{-r})
=\sum_i[v_i;r-1;\varphi_i\circ L_{-r};\mathbf1].
\tag{1}
\]
Set it to zero if \(m<r\) or \(m<0\). The functional \(\varphi_iL_{-r}\) belongs to the actual restricted dual of \(S_{m-r}\), since \(L_{-r}\) preserves the original integral state lattice with its physical grading. No physical inverse Gram map has been introduced.

Each summand is a cycle. Its right endpoint state is the vacuum, the mode \(r-1\) is nonnegative and annihilates that vacuum, and the precomposition term is a grade-zero functional with the same zero value. The sum is basis-independent because it contracts the literal grade-\(m\) coevaluation with the integral map \(L_{-r}:S_{m-r}\to S_m\). Write \(e_{r,m}=[\mathfrak e_{r,m}]\in H\).

For every genuine character \(\chi:H\to M\), the original normalized extension theorem gives
\[
\chi(e_{r,m})
=\sum_i\varphi_i\!\left(L_{-r}X_r(v_i)\right)
=[q^m]E_r(q),
\quad
X_r(v)=v_{r-1}e,\quad
E_r=\operatorname{Tr}_S(L_{-r}X_rq^{L_0}).
\tag{2}
\]
This is the off-diagonal extension-defect trace. Replacing \(X_r(v)\) by the ordinary state mode on \(\mathbf1\) changes it and is not allowed.

## The selected period in the original \(H\), with stress retained

Let \(d_m=\operatorname{rank}_R S_m\) and retain the actual stress cycle \(q_\omega=Q(\omega,1;\varphi_0)\).

The complete normal-product formula and the integral current-trace lemma in [theta-period-trace-source.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/theta-period-trace-source.md), equations (4), (9)–(10), imply
\[
\boxed{
[\Theta_{m,\omega}]
=d_m q_\omega+\sum_{r=2}^{m}e_{r,m}
\quad\text{in }H.
}
\tag{3}
\]
One precise way to establish the equality in \(H\), without an unproved duality, is to apply those integral identities to the genuine universal extension with coefficient module \(M=H\) and character \(\mathrm{id}_H\). The integral extension comparison applies to every coefficient module and reconstructs this extension from the original complete residue source. Thus this argument assigns no scalar value to any cycle. Equivalently, the same equality follows by the full normal-product residue reductions and the proved current-trace recurrence.

In particular, (3) is not obtained by adjoining a new stress boundary. Its \(m=0\) term is the retained identity \(\Theta_{0,\omega}=q_\omega\).

Set \(M_0=n-2\), \(c_D=D/6\), and use the canonical weighted period fixed by the complete original incoming trace adjoint:
\[
W_n=c_D\sum_{m=0}^{M_0}(M_0-m+1)\Theta_{m,\omega}.
\]
On the requested dyadic branch \(D=2d\), \(d\) odd, \(c_D=d/3\) is a unit of the original dyadic DVR. Equation (3) gives
\[
\boxed{
W_n=A_nq_\omega+
c_D\sum_{m=2}^{M_0}(M_0-m+1)\sum_{r=2}^{m}e_{r,m},
\qquad
A_n=c_D\sum_{m=0}^{M_0}(M_0-m+1)d_m.
}
\tag{4}
\]
All original grade coevaluations are retained. The full incoming relation \([z_\Phi]=-[W_n]\) keeps its given reflection sign and lower dual conductor; nothing here changes that relation or its two creator endpoints.

## An explicit original-source trace-defect cycle

For \(r\ge2,\ j\ge1,\ m\in\mathbb Z\), define
\[
\begin{aligned}
\mathfrak D_{r,j,m}
={}&(-1)^j\binom{r+j-1}{j}\mathfrak e_{r,m-j}\\
&-\sum_{\ell=0}^{j}(-1)^{j-\ell}
\binom{r+\ell-2}{\ell}
\binom{r+j-1}{j-\ell}\mathfrak e_{r+\ell,m}.
\end{aligned}
\tag{5}
\]
This is an actual finite linear combination of the original cycles (1), hence an original cycle. Put \(\Delta_{r,j,m}=[\mathfrak D_{r,j,m}]\).

Under a genuine character, its value is exactly the coefficient of the full all-Hasse trace defect
\[
\chi(\Delta_{r,j,m})
=[q^m]\left\{
(-1)^j\binom{r+j-1}{j}q^jE_r
-\sum_{\ell=0}^{j}(-1)^{j-\ell}
\binom{r+\ell-2}{\ell}\binom{r+j-1}{j-\ell}E_{r+\ell}
\right\}.
\tag{6}
\]
Equation (5) defines a cycle from the given original source. It does **not** define a new Hasse relation or presume an endpoint action.

The original first-order trace relation is already valid, with all current contacts evaluated by the actual integral current lemma:
\[
(r-1)E_{r+1}=r(1-q)E_r.
\]
Applying it to the universal extension proves
\[
\boxed{\Delta_{r,1,m}=0\quad\text{in }H.}
\tag{7}
\]
This is a source equality justified by the existing original first-order identity. The higher \(\Delta\)'s are not declared zero.

## Local-unit triangular reduction

Let the residue characteristic be \(p\). For each \(r\ge2\), set
\[
j_r=p^{v_p(r)},\qquad
\kappa_r=\binom{r+j_r-1}{j_r},\qquad
a_{r,\ell}=
\binom{r+\ell-2}{\ell}
\binom{r+j_r-1}{j_r-\ell}.
\tag{8}
\]
Write \(r=j_ru\) with \(p\nmid u\). The base-\(p\) digit formula gives
\[
\kappa_r\equiv u\pmod p.
\tag{9}
\]
Indeed \(r+j_r-1=uj_r+(j_r-1)\), and the digit selected by \(j_r\) is \(u\bmod p\). Thus \(\kappa_r\in R^\times\), also for a ramified DVR. Only this local unit is inverted.

Separating the \(\ell=0\) term in (5) gives the exact equality in the original \(H\):
\[
\boxed{
e_{r,m}
=e_{r,m-j_r}
-\sum_{\ell=1}^{\min(j_r,m-r)}
(-1)^\ell\frac{a_{r,\ell}}{\kappa_r}\,e_{r+\ell,m}
-\frac{(-1)^{j_r}}{\kappa_r}\,\Delta_{r,j_r,m}.
}
\tag{10}
\]
This is an identity of actual source classes, not a statement valid only after a lift exists.

Order the finite set \(2\le r\le m\le M_0\) by increasing \(m\), and for each \(m\) by decreasing \(r\). Every \(e\)-term on the right of (10) is earlier in this order or is zero by its literal grade. Thus (10) recursively expresses every \(e_{r,m}\), and then the selected period (4), as an \(R\)-linear combination of the actual \(\Delta_{r,j_r,m}\), with the stress term retained.

For a fully explicit universal coefficient algorithm, introduce formal symbols \(d_{r,m}\) and recursively set
\[
P_{r,m}=P_{r,m-j_r}
-\sum_{\ell=1}^{\min(j_r,m-r)}
(-1)^\ell\frac{a_{r,\ell}}{\kappa_r}P_{r+\ell,m}
-\frac{(-1)^{j_r}}{\kappa_r}d_{r,m},
\tag{11}
\]
with \(P_{r,m}=0\) when \(m<r\). Put \(d_{r,m}=0\) for \(p\nmid r\), using the already proved (7), and
\[
\mathcal P_n
=c_D\sum_{m=2}^{M_0}(M_0-m+1)\sum_{r=2}^{m}P_{r,m}.
\]
Then
\[
\boxed{
W_n=A_nq_\omega+
\mathcal P_n\!\left(
\{\Delta_{r,p^{v_p(r)},m}:2\le r\le m\le M_0,\ p\mid r\}
\right)
\quad\text{in }H.
}
\tag{12}
\]
No integral strong-generating-set cutoff is needed for this selected finite packet: each row uses the complete original grade-\(m\) frame with \(m\le n-2\). There is no claim that the packet presents all of \(H\).

At two, the packet contains only even \(r\), and at most
\[
\sum_{m=2}^{M_0}\lfloor m/2\rfloor
=\lfloor M_0^2/4\rfloor
\]
original cycles. Its largest endpoint order is
\[
J_*=2^{\lfloor\log_2 M_0\rfloor}
\qquad(M_0\ge2).
\tag{13}
\]
These are explicit finite bounds for this selected obstruction packet; they are not numerical bounds for the complete relation matrix \(A\).

## Necessary detection by any proposed physical Bockstein

Suppose an actual integral two-cochain and rational primitive are supplied:
\[
c_{\mathrm{phys}}:C_2\to R,\qquad
f:C_1\to K,\qquad
fd_2=c_{\mathrm{phys}},
\]
with the full original unit and Hasse relations respected. Let \(\chi=f\bmod R\) on cycles, and suppose the physically required value \(\chi(q_\omega)=0\) has actually been proved.

If \(f(\mathfrak D_{r,p^{v_p(r)},m})\in R\) for every row of the finite packet, (12) forces \(\chi(W_n)=0\). Consequently, on odd \(n\), \(D=2d\) with odd \(d\), the target physical equality
\[
\chi(W_n)=\frac{n^2D^2}{24}
=\frac{n^2d^2}{6}\pmod R\ne0
\]
requires
\[
\boxed{
f(\mathfrak D_{r,2^{v_2(r)},m})\notin R
\quad\text{for at least one }2\le r\le m\le n-2,\quad r\text{ even}.
}
\tag{14}
\]
This is a concrete necessary original-source witness. It identifies a finite packet in which the missing nonzero character must be visible. It does not assume that the entire character has order two; only the requested selected value has that order.

For \(n\le3\), the packet is empty and (4) already puts \(W_n\) in \(Rq_\omega\). Hence a physically graded character cannot have the required nonzero selected value on that branch. This is a limitation of the proposed character route in that range, not a new VOA counterexample or a proof of the universal arithmetic target.

## Why an actual endpoint lift kills the packet

If the same actual extension admits a physically graded, full-state endpoint Hasse action through \(J_*\), the original all-Hasse trace theorem in [divided-translation-period.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/divided-translation-period.md) applies for every \(j_r\le J_*\). Its proof retains \(t_h=D_he\), all state-mode contacts, and their original physical trace cancellation. It gives (6) equal to zero for every row in the packet.

Then (12), together with \(\chi(q_\omega)=0\), forces \(\chi(W_n)=0\). This gives a source-level proof of the improved finite-order endpoint vanishing bound. It uses no torsion annihilator exponent and no cancellation of a factorial.

Conversely, a genuine character with the required half-value must fail this endpoint lift, with at least one explicit nonzero trace-defect witness from (14). This conclusion should guide the search: a purported Bockstein/endpoint construction cannot silently impose these trace rows before calculating the actual physical character.

Nothing here supplies the degree-two physical datum, proves that a particular packet row survives all full holomorphic relations, repairs the complete wedge/exchange cap defect, or proves universal \(\mathcal T_2\)-integrality. The fixed \(\alpha\) relation still contains its full descendant sum. All original physical normalizations and dual conductors remain.

The stronger low-window identity θ∈q⁴ for every physically graded character gives the same obstruction through n≤5; see [endpoint-window.md](endpoint-window.md). This refinement uses the actual first-order relation and does not add an endpoint lift.
