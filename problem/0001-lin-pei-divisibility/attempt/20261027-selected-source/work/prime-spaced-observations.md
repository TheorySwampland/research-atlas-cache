# From complete source congruences to actual prime-spaced observations

Research date: 2026-10-28 (Asia/Shanghai), continuation batch 7. The original source remains fixed at `adaae4f7dae63e75d0921576afbdae399a83a47b`. This note continues [complete-source carry filtration](complete-source-carry-filtration.md) and the actual [contracted pair reconstruction](contracted-neutral-return.md). It preserves the whole original \(F_h-X_h\) source and its original \(c^2\), including the primitive square, every singular and raised row, and the highest diagonal vacuum correction.

The result has two parts. First, the complete coefficient templates give an **exact actual-source decomposition** into words whose two outer offsets and middle offset are multiples of \(p\), plus a retained \(p\)-multiple remainder. The exceptional ternary compiler requires one explicit top-locality row; its added grade is accounted for. Second, those actual paired mode maps admit an exact integral reconstruction from fewer operator-valued polynomial coefficients. These new coefficients generate precisely the same lattice of maps as all the selected \(p\)-spaced modes. This is a smaller actual observation/cost problem, rather than a claim that a coefficient congruence makes an observation integral.

Native Ward and divided-coordinate identities explain the remaining limit. The first Ward difference acquires a factor \(p\) on these grades, but the \(p\)-th divided translation can have a unit coefficient. The actual weight-two central return exhibits the same limitation. No universal valuation gain or proof of \(12\mid n\dim V_n\) is asserted.

## 1. The actual word and the full primitive factor

Retain

\[
h=nm,\quad\beta=n/m,\quad\alpha=1-\beta,\quad
m>\max(2n,3),\quad\kappa\in\{1,2\},\quad N=2h.
\]

Use \(p=2\) with \(h\) odd, or \(p=3\) with \(h\equiv1\pmod3\). In either case \(h\equiv\beta\equiv1\pmod p\). All scalar coefficients lie in \(A_m=\mathbb Z[1/m]\). Let \(R\) be the original valuation ring, \(\delta=v_\pi(c)\), and \(\rho_p=v_\pi(p)\).

The actual paired maps are

\[
T_k^{lj}=P_l\sum_i
(\widehat v^i)_{\alpha+k}
(u_i)_{2h+j-l-2-\alpha-k}P_j,
\qquad \widehat v^i=cv^i.
\tag{1}
\]

Each contains exactly one original \(c\). The four-field observation is

\[
\mathcal P_j(q,q')=
\langle\mathbf1^*,T_{h-1+q}^{0j}
T_{h-1+q'-j}^{j0}\mathbf1\rangle.
\tag{2}
\]

Keep the actual third-sector parameter \(\varepsilon_3\), the legal first middle offset
\(J_0=q+q'+3-\varepsilon_3\), and the complete coefficients \(B_r(q,q')\) from the preceding note. Define the finite word polynomial

\[
W_{q,q'}(z)=z^{J_0}\sum_{r=0}^{N-1}B_r(q,q')(z-1)^r.
\tag{3}
\]

Pairing \(z^j\) with (2) is denoted by \(W[\mathcal P]\). The exact full source is

\[
\mathcal S:=c^2\ell_0(F_h-X_h)
=\mathcal S_0^2-\sum_{q,q'}W_{q,q'}[\mathcal P].
\tag{4}
\]

This unextracted presentation retains the highest row through the exact identity

\[
\mathcal D_{N-1}(q,q')
=(-1)^h c\,\mathbf1_{q=q'}T_{h-1+q}^{00},
\qquad
\mathcal D_N(q,q')=0,
\tag{5}
\]

where \(\mathcal D_r=\Delta^r\mathcal P_{J_0}\). The second equality is the actual top-locality row, proved at the legal compiler cutoff. The first equality is an original vacuum contraction, not an additional coevaluation.

The primitive factor also has a complete paired-mode expansion. Use the unchanged \(d_u\) and \(\tau_e\) from the preceding note, and put

\[
A_q=\mathbf1_{0\le q<h-\kappa}W_h(q+1-\beta)
+\tau_h(q-h-1),\qquad 0\le q\le3h.
\tag{6}
\]

Then

\[
\boxed{\mathcal S_0=\sum_{q=0}^{3h}A_qT_{h-1+q}^{00}.}
\tag{7}
\]

To verify the singular part, start with the original
\(cZ_0=\sum_{i,r=0}^{2h-1}\sigma_r(\widehat v^i)_ru_i\).
Apply the same original outer compiler with first parameter \(2h+\alpha\). Its inverse index ends at \(2h-r-1\). Putting \(u=r+k\) gives exactly

\[
\sum_{u=t}^{2h-1}(-1)^{u-t}\binom ut
\sum_{r=0}^u\sigma_r\binom{-2h-\alpha}{u-r}
=\tau_h(t).
\]

Its negative-field mode is \(2h+\alpha+t\), corresponding to \(q=h+1+t\) in (7). Thus (7) compiles the entire original \(Z_0\); it does not replace it by an endpoint sum.

The complete parity/ternary proof in the preceding note applies to \(e=h\), so

\[
\boxed{A_q\in pA_m\quad\text{when }q\not\equiv0\pmod p.}
\tag{8}
\]

Define the actual one-dual scalars

\[
\mathcal A_p=\sum_{q\equiv0\ (p)}A_qT_{h-1+q}^{00},
\qquad
\mathcal U_p=\sum_{q\not\equiv0\ (p)}\frac{A_q}{p}T_{h-1+q}^{00}.
\]

Their coefficients are in \(A_m\), and

\[
\mathcal S_0=\mathcal A_p+p\mathcal U_p,
\quad
\mathcal S_0^2=\mathcal A_p^2+p\mathcal E_p,
\quad
\mathcal E_p=2\mathcal A_p\mathcal U_p+p\mathcal U_p^2.
\tag{9}
\]

These are scalars on the actual vacuum line, so the displayed products commute. At two the primitive square remainder has the stronger explicit factor four:
\(\mathcal S_0^2-\mathcal A_2^2=4(\mathcal A_2\mathcal U_2+\mathcal U_2^2)\).

## 2. The word polynomial is sparse modulo \(p\)

First suppose \(q,q'\equiv0\pmod p\). Write \(x=z-1\). The complete templates give the following polynomial forms over \(A_m/pA_m\):

| Prime and actual bottom | Complete polynomial in \(x\) | Middle shift |
| --- | --- | --- |
| \(p=2,\ \varepsilon_3=1\) | \(\sum B_rx^r=F(x^2)\) | \(J_0\equiv0\pmod2\) |
| \(p=2,\ \varepsilon_3=2\) | \(\sum B_rx^r=(1+x)F(x^2)\) | \(J_0+1\equiv0\pmod2\) |
| \(p=3,\ \varepsilon_3=1\) | \(\sum B_rx^r=(1+x)F(x^3)\) | \(J_0+1\equiv0\pmod3\) |

Thus (3) has only powers \(z^j\) with \(p\mid j\) modulo \(p\): use \((z-1)^p=z^p-1\) in characteristic \(p\). All coefficient rows with \(q\) or \(q'\) not divisible by \(p\) are already multiples of \(p\).

### The exceptional ternary bottom

For \(p=3,\varepsilon_3=2\), the original final template group has only \(r=N-2,N-1\). One may not pretend that its third entry exists. Instead set

\[
\lambda_{q,q'}=B_{N-2}(q,q'),
\qquad
\widetilde W_{q,q'}(z)
=W_{q,q'}(z)+\lambda_{q,q'}z^{J_0}(z-1)^N.
\tag{10}
\]

The added term pairs with the literal zero \(\lambda\mathcal D_N\) in (5), so this is an exact actual-source certificate. It uses the same legal cutoff \(C_0=q'-1\); the reverse-ordered mode is still below the actual third-sector bottom. No new surviving third-sector path is introduced.

The appended coefficient completes the last group to the actual \((1,2,1)\) template. Hence

\[
\widetilde W\equiv z^{J_0}(1+x)^2F(x^3)
=z^{J_0+2}F(z^3-1)\pmod3,
\qquad J_0+2\equiv0\pmod3.
\tag{11}
\]

It adds one middle grade relative to the original unextracted word window, or two relative to the previously vacuum-extracted window. For all other cases put \(\widetilde W=W\) and \(\lambda=0\).

### The exact coefficient projection

Let \(Q\) be the smallest power of two greater than \(h\), and let
\(L=L_{3,1}(h)\) be the closed ternary carry degree from the preceding note. Retain the already proved coefficient-unit outer windows

\[
\Omega_2=\{(q,q'):q,q'\equiv0\pmod2,\ q+q'\le8h+5Q-2\},
\]

\[
\Omega_3=\{(q,q'):q,q'\equiv0\pmod3,
\ q\le6h+L-1,\ q'\le10h+L-2\},
\tag{12}
\]

intersected with the original finite source ranges. Outside these windows all complete \(B_r\) are multiples of the relevant prime. Define

\[
W^{\mathrm{sp}}_{q,q'}(z)
=\mathbf1_{(q,q')\in\Omega_p}
\sum_{j\equiv0\ (p)}[z^j]\widetilde W_{q,q'}(z)\,z^j.
\tag{13}
\]

This is selection of coefficients of already collected **whole actual mode words**. It is not an internal projector inside a charged field or an average involving \(1/p\). Equations (10)–(12) prove coefficientwise that

\[
\boxed{\widetilde W=W^{\mathrm{sp}}+pR^{\mathrm{word}},
\qquad R^{\mathrm{word}}\in A_m[z].}
\tag{14}
\]

Every omitted coefficient is retained in \(R^{\mathrm{word}}\). Division by \(p\) in (14) is only division of its proved multiple in the coefficient ring, not cancellation of a scalar in an unknown observation lattice.

## 3. Exact source decomposition and the original diagonal correction

Expand the two polynomials at the same actual initial offset:

\[
W^{\mathrm{sp}}=z^{J_0}\sum_{r=0}^{N}b_r^{\mathrm{sp}}(z-1)^r,
\quad
R^{\mathrm{word}}=z^{J_0}\sum_{r=0}^{N}R_r(z-1)^r.
\]

The conversion between ordinary powers and these finite differences is integral and unit triangular. In particular all \(b_r^{\mathrm{sp}},R_r\) lie in \(A_m\). Define the actual sparse source

\[
\boxed{\mathcal S_p^{\mathrm{sp}}
=\mathcal A_p^2-\sum_{q,q'}W^{\mathrm{sp}}_{q,q'}[\mathcal P].}
\tag{15}
\]

Use (5) on the remainder, retaining its highest vacuum row. The full original source is exactly

\[
\boxed{
\begin{aligned}
\mathcal S=\mathcal S_p^{\mathrm{sp}}+p\Bigl(&\mathcal E_p
-\sum_{q,q'}\sum_{r=0}^{N-2}R_r(q,q')\mathcal D_r(q,q')\\
&-(-1)^hc\sum_qR_{N-1}(q,q)T_{h-1+q}^{00}\Bigr).
\end{aligned}}
\tag{16}
\]

The \(R_N\) term is the explicit actual zero from (5). Nothing else is suppressed. In particular, the diagonal coefficient is tracked by the exact equation

\[
\boxed{B_{N-1}=b_{N-1}^{\mathrm{sp}}+pR_{N-1}.}
\tag{17}
\]

For an allowed outer row in \(\Omega_p\), its sparse coefficient is

| Case | \(b_{N-1}^{\mathrm{sp}}\) |
| --- | --- |
| \(p=2,\varepsilon_3=1\) | \(0\) |
| \(p=2,\varepsilon_3=2\) | \(B_{N-1}\) |
| \(p=3,\varepsilon_3=1\) | \(B_{N-1}\) |
| \(p=3,\varepsilon_3=2\) | \(N B_{N-2}\) |

It is zero outside \(\Omega_p\). The last entry follows because the largest sparse ordinary power has coefficient \(\lambda=B_{N-2}\) and degree \(N\) relative to \(J_0\); the next available sparse degree is at most \(N-3\). Its \((z-1)^{N-1}\) coefficient is therefore \(N\lambda\). Thus even in the exceptional case the original diagonal is recovered as
\(B_{N-1}=NB_{N-2}+3R_{N-1}\) on allowed rows. It has not been replaced by an invented top coefficient.

Each term of (15) is still a product of two original one-dual paired maps. The explicit remainder diagonal in (16) instead consists of one paired map and the other original scalar \(c\). The normalization is exactly \(c^2\) throughout.

## 4. An actual sparse carrier, with its grade costs

Every surviving word of (15) has

\[
q,q',j\equiv0\pmod p.
\tag{18}
\]

The primitive square has \(j=0\), so it is part of the same statement. The four original charged mode indices in (2) are, in their original order,

\[
h+q-\beta,\quad h+j-q-2+\beta,\quad
h+q'-j-\beta,\quad h+\beta-q'-2.
\tag{19}
\]

All belong to \(pA_m\) under (18). The actual canonical grades retained in the two sectors are

\[
\mathcal M_{1,p}(B)=\bigoplus_{\substack{j\ge0, p\mid j\\h-\beta+j\le B}}S_{mj},
\quad
\mathcal M_{2,p}(B)=\bigoplus_{\substack{q\ge0, p\mid q\\h+1-2\beta+q\le B}}
S_{m-n+mq}.
\tag{20}
\]

Both seed indices are multiples of \(p\): \(n\equiv m\pmod p\) follows from \(\beta\equiv1\). These are actual direct sums of the original canonical graded lattices. No new \(p\)-cyclic symmetry, integral charged action, or new top coevaluation is presumed.

The ordinary sparse word windows, including the necessary highest grade, are

| Prime | Maximal middle offset \(J_p\) | Integer module cutoff \(B_p^{\mathrm{sp}}\) | Pair neutral cutoff \(D_p^{\mathrm{sp}}\) |
| --- | --- | --- | --- |
| \(2\) | \(10h+5Q-2\) | \(11h+5Q-2\) | \(13h+5Q-3-\kappa\) |
| \(3\) | \(18h+2L-2\) | \(19h+2L-2\) | \(21h+2L-3-\kappa\) |

These bounds are independent of \(\varepsilon_3\), precisely because the exceptional case pays the necessary added grade. Relative to the preceding **vacuum-extracted** coefficient-layer cutoff, the actual sparse-word cutoff increases by \(\varepsilon_3-1\) at two and by \(\varepsilon_3\) at three. It is not legitimate to use that smaller extracted cutoff for each individual sparse paired map.

By contrast, the nonvacuum remainder in (16) only has \(r\le N-2\) and the unchanged full outer support. It still fits

\[
D_{\rm rat}=23h-3-\varepsilon_3-\kappa.
\tag{21}
\]

Its explicit diagonal uses only \(D_0=3h-\kappa-1\), uniformly in \(q\). The locality and vacuum extractions are why the added sparse word grade does not silently enlarge the remainder's neutral cost.

## 5. Exact reconstruction of the actual \(p\)-spaced paired maps

There is a further actual operator reduction. For arbitrary fixed endpoint offsets \(l,j\equiv0\pmod p\), retain the proved pair polynomial

\[
F_{lj}(t)=\sum_{k\in\mathbb Z}T_k^{lj}t^{-\alpha-k-1}
=t^{-\alpha-L_j}(t-1)^{-N}P_{lj}(t),
\]

\[
L_j=2h+j-\kappa-1,
\qquad D_{lj}=3h+j+l-\kappa-1,
\qquad\deg P_{lj}\le D_{lj}.
\tag{22}
\]

All singular and regular neutral collision rows through \(D_{lj}\) remain in

\[
P_{lj}(1+w)=\sum_{r=0}^{D_{lj}}\mathsf B_r^{lj}w^r,
\quad
\mathsf B_r^{lj}=\sum_{d=0}^r\binom{\alpha+L_j}{r-d}R_d^{lj},
\quad
R_d^{lj}=P_l(C_d)_{d+j-l-1}P_j.
\tag{23}
\]

Each \(C_d\), and hence each map in (23), contains one original \(c\).

Put \(S_p(t)=1+t+\cdots+t^{p-1}\). The exact integer identity

\[
(t-1)^{-N}=\frac{S_p(t)^N}{(t^p-1)^N}
\tag{24}
\]

allows a residue-class selection without a root-of-unity average. Define

\[
\mathsf Q^{lj}(t)=S_p(t)^NP_{lj}(t),
\qquad b_0=\langle L_j-1\rangle_p=p-\kappa,
\qquad a_j=\frac{L_j-1-b_0}{p}=\frac{2h+j-p-2}{p},
\]

\[
\mathsf Q_p^{lj}(y)=\sum_{s=0}^{M_{p,lj}}\mathsf Q_s^{lj}y^s,
\qquad
\mathsf Q_s^{lj}=[t^{b_0+ps}]\mathsf Q^{lj}(t),
\]

\[
\boxed{M_{p,lj}+1=\frac{(2p+1)h+j+l-1}{p}.}
\tag{25}
\]

These are actual finite operator maps, not scalar placeholders. Their explicit collision formula is

\[
\mathsf Q_s^{lj}=
\sum_{r=0}^{D_{lj}}\sum_{d=0}^r
[t^{b_0+ps}]S_p(t)^N(t-1)^r
\binom{\alpha+L_j}{r-d}\,R_d^{lj}.
\tag{26}
\]

Every coefficient in (26) is tame integral. No regular neutral tail has been deleted, and (25) is a count of operator combinations, **not a new upper bound on the neutral weights \(d\)**.

Multiply (22) by \(t^\alpha\), select exponents \(-k-1\) with \(p\mid k\), and set \(y=t^p\). Equation (24) gives the exact formal identity at infinity

\[
\boxed{\sum_{k\in\mathbb Z}T_{pk}^{lj}y^{-k}
=y^{-a_j}(y-1)^{-N}\mathsf Q_p^{lj}(y).}
\tag{27}
\]

The fractional prefactor has been removed before the selection; no change of branch or new field coordinate is used. Expanding at infinity gives

\[
\boxed{T_{pk}^{lj}=
\sum_{\substack{0\le s\le M_{p,lj}\\v=k+s-a_j-N\ge0}}
\binom{N+v-1}{v}\,\mathsf Q_s^{lj}.}
\tag{28}
\]

Conversely, multiply (27) by \(y^{a_j}(y-1)^N\) and take a coefficient:

\[
\boxed{\mathsf Q_s^{lj}=
\sum_{i=0}^{N}(-1)^{N-i}\binom Ni
T_{p(a_j+i-s)}^{lj}.}
\tag{29}
\]

Both directions use integer coefficients. Therefore

\[
\boxed{\operatorname{span}_R\{T_{pk}^{lj}:k\in\mathbb Z\}
=\operatorname{span}_R\{\mathsf Q_s^{lj}:0\le s\le M_{p,lj}\}.}
\tag{30}
\]

The inverse formula refers only to actual paired maps. One need not append those auxiliary mode words to the original source: (26) constructs the finite maps directly from its established ordinary neutral reconstruction. Equation (30) proves that this finite map lattice gives the **exact best uniform conductor** for all \(p\)-spaced paired modes at these endpoints.

The number of required maps drops from \(D_{lj}+1=3h+j+l-\kappa\) in the general collision reconstruction to (25). For example, the symbolic counts are \((5h+j+l-1)/2\) at two and \((7h+j+l-1)/3\) at three. The reduction preserves all original cancellations inside these operator combinations.

## 6. The reduced actual cost theorem

For an actual map \(M:S_{mj}\otimes K\to S_{ml}\otimes K\), let its signed cost be the least integer \(d(M)\) such that
\(M(S_{mj})\subseteq\pi^{-d(M)}S_{ml}\). Zero maps have cost \(-\infty\). Define

\[
d_{p,lj}=\max_s d(\mathsf Q_s^{lj}).
\]

By (28)–(30),

\[
\boxed{d_{p,lj}=\sup_{k\in\mathbb Z}d(T_{pk}^{lj}),
\qquad d_{p,lj}\le\Gamma(D_{lj}),}
\tag{31}
\]

where \(\Gamma(D)=\gamma_D\) is the original signed finite neutral Gram/trace exponent. The inequality follows from (26) and the integral ordinary neutral action. The equality is an exact map-lattice statement; it is stronger than merely assigning a new name to the bound \(\Gamma(D)\).

Let

\[
r_p(J)=\max_{\substack{0\le j\le J\\p\mid j}}
\bigl(d_{p,0j}+d_{p,j0}\bigr),
\tag{32}
\]

with the \(j=0\) entry accounting for the primitive square. All mode indices in (15) are multiples of \(p\), so

\[
v_\pi(\mathcal S_p^{\mathrm{sp}})\ge-r_p(J_p).
\]

Combine this with the exact retained remainder (16). Its two-pair part, including \(\mathcal E_p\), has cost at most \(2\Gamma(D_{\rm rat})\); its diagonal part has the separate original scalar \(c\). Thus

\[
\boxed{
v_\pi\bigl(c^2\ell_0(F_h-X_h)\bigr)\ge
\min\left\{
-r_p(J_p),\quad
\rho_p-2\Gamma(D_{\rm rat}),\quad
\rho_p+\delta-\Gamma(D_0)
\right\}.}
\tag{33}
\]

This holds in both actual \(\varepsilon_3\) cases, with the grade costs stated in Section 4. The unextracted sparse part is a genuine two-pair expression in its displayed larger word window, so the first term is valid even for negative signed costs. The explicit remainder diagonal is charged only once as a paired map and once as the original scalar \(c\), which explains the third term.

There is a coefficient-sensitive refinement of the first term. Substitute (28) into (15) and collect the actual maps. This gives an explicit finite matrix \(\mathsf C^{(j)}\) for every retained \(j\):

\[
\mathcal S_p^{\mathrm{sp}}=
\sum_{\substack{0\le j\le J_p\\p\mid j}}
\sum_{s,t}\mathsf C_{st}^{(j)}
\langle\mathbf1^*,\mathsf Q_s^{0j}\mathsf Q_t^{j0}\mathbf1\rangle,
\qquad \mathsf C_{st}^{(j)}\in A_m.
\tag{34}
\]

For \(j>0\), the matrix is obtained by multiplying each actual sparse word coefficient by the two binomial conversion coefficients in (28), and summing over its original \(q,q'\). For \(j=0\), use the two factors of (7) restricted to \(p\mid q\). This is a deterministic transformation of the whole original source tensor, with no independently chosen quadratic expression.

The actual reachable/observable pairing construction from the pair theorem can now be applied to the maps in (34). Its Smith numerator retains the complete \(\mathsf C^{(j)}\) and can improve \(-r_p(J_p)\). No new coevaluation or inverse Gram is introduced by this observation-lattice calculation. The remaining arithmetic problem is the actual valuation of these finite combined maps or their complete observed tensor; no universal nonpositive bound for their costs has been proved.

## 7. What native and cyclic identities do not yet remove

### The native vacuum Ward row

For a homogeneous actual neutral state \(x\) of weight \(d\), put
\(R_x^{lj}=P_lx_{d+j-l-1}P_j\). Its native vacuum-circle state is
\(Z(x)=Tx+dx\), with each homogeneous component evaluated at its dictated mode. The translation identity gives the exact map relation

\[
\boxed{R_{Z(x)}^{lj}=(l-j)R_x^{lj}.}
\tag{35}
\]

It has a coefficient factor \(p\) on the retained endpoint grades. This is an actual useful Ward gain, with the original cost of \(R_x\) still present.

It does not extend without qualification to all supplied divided-coordinate operations. The exact divided translation is

\[
R_{T^{[s]}x}^{lj}
=(-1)^s\binom{d+s+j-l-1}{s}R_x^{lj}.
\tag{36}
\]

Write \(j-l=pt\). For \(s<p\), the coefficient differs from its bottom coefficient by a multiple of \(p\). At the first problematic divided order, Vandermonde gives instead

\[
\boxed{
\binom{d+p-1+pt}{p}-\binom{d+p-1}{p}
\equiv t\pmod p.}
\tag{37}
\]

All terms with binomial lower index between 1 and \(p-1\) contain a factor \(p\); the term \(\binom{pt}{p}\) has residue \(t\). Thus when \(t\) is a unit, the \(p\)-th divided translation retains a unit coefficient. These are coefficient congruences in the lattice generated by the actual map \(R_x\), not an assumption that \(R_x\) itself is integral. Since (23), (26) retain the full regular and divided-coordinate range, the first Ward gain cannot delete that whole range.

The [actual weight-two return](actual-weight-two-moments.md#1-actual-source-and-fixed-conventions) gives a related direct check. With the original \(C_2\), its full positive-height observation is

\[
\left.(C_2)_{j+1}(C_2)_{1-j}\right|_{\rm vac}
=j\mathcal A+\binom{j+1}{3}\mathcal B,
\quad
\mathcal A=\ell_0((C_2)_1C_2),\quad
\mathcal B=B_U(C_2,C_2).
\tag{38}
\]

For both \(p=2,3\),

\[
\binom{pt+1}{3}\equiv t\pmod p.
\tag{39}
\]

Thus spacing the middle grade by \(p\) supplies a factor \(p\) to the first coefficient in (38), but not universally to its central coefficient. This is an actual mode identity already present in the source analysis. It does not claim that an independently isolated \(C_2\) block equals the full source or that the complete source cannot have further cancellations.

### Why sampling does not give integral descent by itself

The locality sequence has \(N\) consecutive Newton coordinates. Sampling it at multiples of \(p\) gives the matrix
\(\bigl(\binom{pi}{r}\bigr)_{0\le i,r<N}\). Its determinant is

\[
\boxed{\det\bigl(\binom{pi}{r}\bigr)=p^{N(N-1)/2}.}
\tag{40}
\]

This follows from the Vandermonde determinant and the leading coefficient \(1/r!\) of the \(r\)-th binomial polynomial. It shows why locality alone supplies no unit inverse from sparse samples to arbitrary dense locality coordinates. This calculation concerns the specified locality presentation before further actual relations; it does not assert that the observation map is faithful on that presentation. The highest vacuum identity (5) and other VOA relations may give further quotients. Equations (14) and (16) keep the missing directions as a \(p\)-multiple remainder, rather than saturating them away.

The exact paired-mode section (24)–(30) avoids that inversion: it identifies the lattice generated by the selected modes themselves, using two integer transformations. The available cyclic permutation has order \(m\), a unit at \(p\); the grade selection in (20) does not create an order-\(p\) trace symmetry or authorize an average divided by \(p\). Ordinary trace cyclicity still retains the same actual pairing values. A further universal improvement needs an actual relation or trace numerator for the maps in (26), not only their mode congruences.

## 8. Retained verification

The [checker](../script/check-prime-spaced-observations.py) and [record](../output/prime-spaced-observations-check.json) verify the following finite identities:

- Exact polynomial projection, explicit locality augmentation, and highest diagonal bookkeeping on generators of the whole integral template module, for both primes and both \(\varepsilon_3\) branches.
- The complete original rational \(h=m=5\) source: all 1,109 outer groups are compared with the original word compiler before projection, and all 33 original top diagonal groups are retained. The sparse-word maximum is 88.
- The already established full actual \(h=7\) and exceptional \(h=10\) sources modulo three. Their complete modular rows verify the sparse support; integer residue lifts are used only to check the universal exact polynomial certificate, and are not called the original rational coefficients.
- Four full primitive compilers, including both exceptional parameter choices. The direct original singular inverse compiler is compared with (6); the collected vacuum-line square checks retain the extra dyadic factor four.
- The exact paired-mode section on the **entire monomial basis** of each tested original polynomial carrier, not on arbitrary assigned VOA observations. There are 25,715 independent infinity-expansion comparisons and 8,560 checks of the integral inverse span formula.
- The exact sampling determinant and the retained divided-translation coefficients in (37)–(39).

The proofs above apply to the original actual states and mode maps. The verification checks the algebraic indices, boundaries, costs, and exact coefficient conversions; it is not a scan of holomorphic VOA families or a claim that the remaining operator valuations are known.
