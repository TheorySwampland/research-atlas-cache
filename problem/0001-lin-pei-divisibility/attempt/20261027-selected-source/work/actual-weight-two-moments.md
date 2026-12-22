# Actual weight-two coefficient moments and their presentation dependence

Research date: 2026-10-27 (UTC), continuation batch 4. The source repository remains read-only at commit adaae4f7dae63e75d0921576afbdae399a83a47b. This note computes explicit coefficient moments for the **actual full** \(F_h-X_h\) physical-vacuum source, with its endpoint paths, entire common singular kernel, and all raised-state coefficients retained. A specified legal Borcherds compiler followed by the preceding finite collision reconstruction gives three moments, multiplying \(\ell_0(C_2)^2\), \(A\), and \(\mathcal B\).

The isolated moments are not intrinsic invariants of the source. Two legal compiler choices, both within the existing \(22h+1\) module window and \(24h-\kappa\) neutral cutoff, give different exact moments. An actual locality relation explains this dependence. Consequently the calculation supplies an explicit source-preserving presentation and a reproducible coefficient algorithm; it does not authorize discarding the other neutral rows.

## 1. Actual source and fixed conventions

Use the pinned source notes:

- [charged-vacuum-complete-source.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-vacuum-complete-source.md), equations (5)–(13), including its complete common singular kernel.
- [charged-vacuum-mode-carrier.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-vacuum-mode-carrier.md), equations (4)–(7a), including the alternating original field order.
- [charged-contracted-fractional-star-return.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-contracted-fractional-star-return.md), equations (14), (19a)–(23), for the full raised inputs and the actual endpoint simplification.
- [charged-neutral-source-reconstruction.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-neutral-source-reconstruction.md), equations (4)–(7), for the literal homogeneous star coefficients.

The finite adjacent-pair reconstruction is [contracted-neutral-return.md](contracted-neutral-return.md); the complete weight-two scalars are [casimir-vacuum-arithmetic.md](casimir-vacuum-arithmetic.md) and [current-fusion-return.md](current-fusion-return.md).

Put

\[
h=nm,\qquad n\ge1,\qquad m>\max(2n,3)\text{ prime},\qquad
\beta=n/m,\qquad \alpha=1-\beta,\qquad
\lambda=h-\beta,
\tag{1}
\]

\[
\kappa=
\begin{cases}1,&V_1\ne0,\\2,&V_1=0,\end{cases}
\qquad
\mu=h+1-2\beta.
\tag{2}
\]

The sector-one grades are \(\lambda+j\), \(j\ge0\), and sector-two grades are \(\mu+q\), \(q\ge0\). The original cleared negative fields are \(\widehat v^i=cv^i\); every adjacent paired block contains one original \(c\).

Retain

\[
C_d=\sum_i(\widehat v^i)_{2h-d-1}u_i,\qquad
\mathcal L=\ell_0(C_2),\qquad
A=\ell_0((C_2)_1C_2),\qquad
\mathcal B=B_U(C_2,C_2).
\tag{3}
\]

For a positive middle grade \(j\), the entire \(C_2\) excursion is

\[
\left.(C_2)_{j+1}(C_2)_{1-j}\right|_{\rm vac}
=jA+\binom{j+1}{3}\mathcal B.
\tag{4}
\]

For \(j=0\), the corresponding product is instead \(\mathcal L^2\). The positive-mode annihilation used to prove (4) does not apply to the zero mode. A complete weight-two block therefore generally requires all three observables in (3).

## 2. Fixed collision section for one adjacent pair

For a nonnegative middle grade \(j\), set

\[
D_j=3h+j-\kappa-1,\qquad
a_j=2h+j-\kappa-\beta.
\tag{5}
\]

Define the explicit coefficient

\[
E(a,D,q)=
\sum_{r=\max(2,D-q)}^{D}
(-1)^{r-D+q}
\binom{r-2h}{r-D+q}\binom a{r-2}.
\tag{6}
\]

Generalized binomial coefficients have their ordinary convention, and a negative lower index means zero. The coefficient of the literal \(C_2\) mode in the fixed finite collision reconstruction of the left and right paired blocks is, respectively,

\[
e_j^L(q)=E(a_j,D_j,q),\qquad
e_j^R(q)=E(a_0,D_j,q).
\tag{7}
\]

Indeed the left negative mode is \(\alpha+h-1+q\), while the right negative mode is \(\alpha+h-1+q-j\). Substituting these in the preceding reconstruction formula (13) makes its infinity-expansion index \(r-D_j+q\). The two actual neutral mode maps retained in this row are \((C_2)_{j+1}\) and \((C_2)_{1-j}\). Thus (6)–(7) include the polynomial reconstruction's full regular correction; they are not obtained by replacing a paired charged product with its singular OPE term alone.

This section fixes the collision coordinates \(R_0,\ldots,R_{D_j}\) used by that theorem. The later non-invariance result concerns changing the valid source presentation before applying this same fixed section.

## 3. The complete singular kernel as a finite Taylor calculation

The literal homogeneous star coefficients are

\[
B_h(z)=\sum_{s=0}^h(-1)^s\binom{h+s}{s}z^s,\qquad
p_{a,k}=[z^k](1+z)^{a+h}B_h(z).
\tag{8}
\]

In particular the original \(K_{ij}\) weight-\(a\) coefficient is

\[
\gamma_a=\binom{h-1}{a-h},\qquad h\le a\le2h-1.
\tag{9}
\]

Write the nonnegative Laurent part of the common source kernel as

\[
G_+(z)=\sum_{u\ge0}g_u z^u,\qquad
g_u=\sum_{s=0}^h(-1)^s\binom{h+s}{s}
\binom{\kappa+\beta}{h+s+1+u}.
\tag{10}
\]

Thus the **complete** singular series in the pinned source is

\[
\sigma(z)=(1+z)^{2h-\kappa-\beta}G_+(z).
\tag{11}
\]

No negative-Laurent-part subtraction is omitted in (10). For compiling the singular state \((v^i)_rT_{i,e}\), use the source's first-mode parameter \(p_{\rm out}=2h+\alpha\). Define

\[
d_u=[z^u](1+z)^{-p_{\rm out}}\sigma(z)
=[z^u](1+z)^{-\kappa-1}G_+(z)
=\sum_{v=0}^u\binom{-\kappa-1}{u-v}g_v.
\tag{12}
\]

The exact outer singular compiler coefficient is

\[
\boxed{
\tau_e(t)=
\begin{cases}
\displaystyle\sum_{u=t}^{h+e-1}
(-1)^{u-t}\binom ut\,d_u,&0\le t\le h+e-1,\\
0,&\text{otherwise}.
\end{cases}}
\tag{13}
\]

Here \(\tau_e\) denotes this Taylor coefficient only; it is distinct from the neutral-first star coefficient denoted \(\tau_h(r)\) in the pinned source.

To derive (13), compile each singular mode with formula (5) in the source carrier. If its state-mode index is \(r\ge0\) and the inversion index is \(k\), put \(u=r+k\). State truncation gives \(u\le h+e-1\). The left charged mode has index \(p_{\rm out}+t\), and its coefficient is

\[
(-1)^{u-t}\binom ut
\sum_{r=0}^u\sigma_r\binom{-p_{\rm out}}{u-r}.
\tag{14}
\]

The inner sum is exactly (12). The left sector-two grade is consequently \(\mu+h+1+t\). This is the rational Taylor subtraction and the complete singular correction, compiled together at their actual raised weight.

## 4. Explicit coefficients for the original nested term

Fix an integer compiler input cutoff

\[
C\in\{12h,\ 12h+1\}.
\tag{15}
\]

This \(C\) is a Borcherds cutoff, unrelated to the original scalar \(c\) or the Casimir labels \(C_d\). Both choices are legal for the original \(K_{ij}\) field, whose actual input grades below are less than \(12h\).

### Inner raised state

For \(h\le a\le2h-1\), \(h\le e\le a+3h\), and \(\Delta=q'-q\), define the integer

\[
\boxed{
I_{a,e}(\Delta)=
\sum_{\substack{0\le k\le e\\ b+k\ge0}}
\binom{-a-h}{k}(-1)^{b+k}
\binom{a+h-e-1+k}{b+k},
\qquad b=a+2h-e-\Delta.}
\tag{16}
\]

It is the actual compiler for
\(\bigl((u_i)_{2h-a-1}v^j\bigr)_{a+h-e-1}u_j\), between the sector-two grades \(\mu+q'\) and \(\mu+q\), after its rightmost charged field acts on the vacuum. The first input is the neutral weight-\(a\) state, its mode parameter is \(p=a+h\), and its state weight is \(e\); the source inversion therefore ends at \(k=e\). Its homogeneous star coefficient remains \(p_{a,e-h}\) from (8).

The entire combined endpoint and singular coefficient is

\[
\boxed{
\begin{aligned}
H_a(q,q')={}&
\mathbf1_{\substack{0\le q\le h-\kappa-1\\q'=q}}\,
W_h(q+1-\beta)\\
&+\sum_{e=h}^{a+3h}
p_{a,e-h}\,\tau_e(q-h-1)\,
I_{a,e}(q'-q),\\
W_h(x)={}&\binom{h+x}{h}\binom{h-x}{h}.
\end{aligned}}
\tag{17}
\]

The first line is precisely the actual surviving nested endpoint path; its shifted neutral-star terms have already vanished by the actual bottom test in the pinned source. The second line contains every raised component and every singular coefficient. It is zero for \(q<h+1\), by (13). In particular the gap between the endpoint and compiled singular ranges is a property of this presentation, not the removal of an uncontrolled term.

### The two fields inside the original \(K_{ij}\)

Put \(s_a=2h-a-1\). The last compiler, with first field \(u_i\), mode parameter \(p=h+C+\beta\), and neutral output weight \(a\), has the finite coefficient

\[
\boxed{
k_{a,t}^{(C)}=
\sum_{\substack{0\le k\le a\\s_a+k\ge t}}
\binom{-h-C-\beta}{k}
(-1)^{s_a+k-t}\binom{s_a+k}{t},
\qquad0\le t\le2h-1.}
\tag{18}
\]

Only these \(2h\) left-mode offsets occur, since \(s_a\ge0\) and \(s_a+a=2h-1\). The actual four-field order remains
\((\widehat v^i)(u_i)(\widehat v^j)(u_j)\).
If the left and right sector-two offsets are \(q,q'\), the intervening sector-one offset is exactly

\[
\boxed{j=C+2+q+t.}
\tag{19}
\]

Its left pair uses \(e_j^L(q)\) and its right pair uses \(e_j^R(q')\).

The complete finite ranges are

\[
0\le q\le7h-1,\qquad
0\le q'\le11h-1,\qquad
0\le t\le2h-1.
\tag{20}
\]

All other coefficients are zero or correspond to a forbidden actual grade. The two sector-two weights are below \(8h\) and \(12h\). Equations (19)–(20) give

\[
C+2\le j\le C+9h.
\tag{21}
\]

For both choices (15), the middle sector-one weight is at most \(22h+1-\beta\), hence below the original \(22h+1\) bound. Its required neutral degree is at most \(24h-\kappa\). Thus the two compilations compared here do not enlarge the supplied physical carrier or its neutral cutoff.

## 5. The three actual coefficient moments

For the primitive one-dual factor define

\[
\boxed{
g_2=
\sum_{q=0}^{h-\kappa-1}
W_h(q+1-\beta)\,e_0^L(q)
+\sigma_{2h-3}.}
\tag{22}
\]

The last coefficient comes from the literal state \(cZ_0\); it is essential. The neutral higher star factors on the actual vacuum bottom, so the \(C_2,C_2\) row of \(F_h\) is \(g_2^2\mathcal L^2\).

For the complete nested term define, with the actual grade constraint (19),

\[
\boxed{
Z_j^{(C)}=
\sum_{\substack{h\le a\le2h-1\\
0\le q\le7h-1,\ 0\le q'\le11h-1\\
0\le t\le2h-1\\j=C+2+q+t}}
\gamma_a\,H_a(q,q')\,k_{a,t}^{(C)}
e_j^L(q)e_j^R(q').}
\tag{23}
\]

This is an explicit finite sum of the original source coefficients, rather than an independently chosen weight on an excursion family. Every symbol on its right is given by (5)–(18). There is no unspecified four-field coefficient matrix.

The resulting moments are

\[
\boxed{
M_0=g_2^2,\qquad
M_A^{(C)}=-\sum_j jZ_j^{(C)},\qquad
M_B^{(C)}=-\sum_j\binom{j+1}{3}Z_j^{(C)}.}
\tag{24}
\]

Therefore this specified complete-source presentation has the exact decomposition

\[
\boxed{
c^2\ell_0(F_h-X_h)
=M_0\mathcal L^2+
M_A^{(C)}A+
M_B^{(C)}\mathcal B+
\mathcal R_{\ne(2,2)}^{(C)}.}
\tag{25}
\]

The remainder is the sum of **all other rows** of the same finite pair reconstruction, including mixed weights, the vacuum rows, and all required regular neutral coefficients. It is obtained by using \(\binom a{r-d}\) instead of \(\binom a{r-2}\) in (6) for each retained label \(d\), with the corresponding lower bound \(r\ge d\). It is not claimed to be integral or to vanish.

There is no zero-grade nested contribution in this compiler, by (21), so the entire displayed zero-grade moment is (22). Equation (4) gives the other two moments without any further denominator. Every scalar coefficient lies in \(\mathbb Z[1/m]\). Each \(C_d\) already contains exactly one original \(c\), so (25) has precisely the prescribed two-dual normalization.

## 6. A finite-window non-invariance witness

Take the admissible coefficient parameters

\[
h=m=5,\qquad n=1,\qquad\beta=1/5,\qquad\kappa=1.
\tag{26}
\]

The exact retained algorithm gives

\[
g_2=-\frac{202520993312}{5^{21}},
\qquad M_0=g_2^2.
\tag{27}
\]

For the two legal compiler cutoffs, the actual coefficient moments have the following residues:

| Cutoff | \(M_0\bmod27\) | \(M_A\bmod9\) | \(M_A\bmod27\) | \(M_B\bmod27\) |
| --- | ---: | ---: | ---: | ---: |
| \(C=60\) | 13 | 0 | 0 | 6 |
| \(C=61\) | 13 | 3 | 3 | 15 |

Both computations include the entire singular series and all raised components. Their denominators are powers of five, so these residues are well-defined. For \(C=60\), the nonzero nested middle grades run from 62 through 105; increasing the cutoff shifts its permitted window by one and remains within the original bound.

Thus the exact moment triple depends on a legal choice of compiler **within the already supplied finite source window**. This is a coefficient computation for the actual source formulas, not a VOA-family scan. It does not assert that the isolated three-term values differ for some chosen VOA: additional identities among its evaluated scalars can occur. What is proved is that these literal coefficient moments are not an invariant block extraction. The whole right side of (25) is unchanged, with the retained other rows compensating as necessary.

The comparison also supplies a concrete coupled relation. Subtract the two complete presentations:

\[
(M_A^{(61)}-M_A^{(60)})A+
(M_B^{(61)}-M_B^{(60)})\mathcal B
=\mathcal R_{\ne(2,2)}^{(60)}
-\mathcal R_{\ne(2,2)}^{(61)}.
\tag{27a}
\]

The displayed residues prove that its two coefficients have exact ternary valuations 1 and 2. Thus (27a) has the form \(3uA+9v\mathcal B\) on the left, with \(u,v\) ternary units. Its right side is an explicit finite combination of the other actual neutral rows in the same window. This is an integral relation coupling the low and high rows; it is not permission to cancel either displayed factor of three or to declare its right side integral.

## 7. The actual locality relation behind the limitation

For any endpoints \((l,j)\), the preceding finite rationality theorem gives

\[
P_{lj}(1+w)
=\sum_{r=0}^{D_{lj}}
\left(\sum_{d=0}^r
\binom{\alpha+L_j}{r-d}R_d^{lj}\right)w^r,
\qquad
D_{lj}=3h+j+l-\kappa-1.
\tag{28}
\]

Every coefficient above the polynomial degree therefore gives the actual operator identity

\[
\boxed{
\sum_{d=0}^r
\binom{\alpha+L_j}{r-d}R_d^{lj}=0,
\qquad r>D_{lj}.}
\tag{29}
\]

For \(r=D_{lj}+1\), its \(R_2\) coefficient is
\(\binom{\alpha+L_j}{D_{lj}-1}\), which is nonzero over the fraction field because \(\alpha+L_j\) has genuine denominator \(m\). Thus deleting all rows except \(d=2\) does not preserve actual locality relations.

For off-diagonal endpoints, \(R_0=0\); also the actual contracted \(C_1\) vanishes. Equation (29) then expresses a nonzero multiple of \(R_2\) as a combination of higher neutral rows. The field-valued quotient of the actual row span by **all** higher rows therefore kills the very \(C_2\) return it was meant to retain.

There is an integral version, with an explicit extra-label warning. At a prime \(p=2\) or 3, choose an index \(s\) such that

\[
p^s>D_{lj}-2,\qquad
\text{the }s\text{-th base-}p\text{ digit of }\alpha+L_j
\text{ is nonzero}.
\tag{30}
\]

Such indices exist arbitrarily far out: this rational \(p\)-adic integer is not an ordinary nonnegative integer, so its base-\(p\) expansion is not eventually zero. Set

\[
r=p^s+2.
\tag{31}
\]

The \(R_2\) coefficient in (29) is a unit by the binomial digit congruence. Hence \(R_2\) is an **integral** linear combination of the rows \(R_3,\ldots,R_r\).

This witness requires neutral labels through the exact weight \(r\) in (31). It need not lie within the previous fixed cutoff \(24h-\kappa\), and is not being inserted into that finite source matrix at zero cost. Within a specified cutoff one retains only the available relations (29), together with their actual, possibly nonunit coefficients. The finite-window witness in Section 6 does not use (30)–(31) or any additional labels.

### What an invariant low-neutral question can mean

Collision-jet truncation is an invariant operation on the actual two-point formal function: it records \(R_0,R_1,R_2\). It does not by itself make the selected four-field source a functional of those three jets. For a fixed polynomial carrier, descent to that jet quotient requires the **complete** source bilinear functional to annihilate the kernel of each jet map. Equivalently its collected finite coefficient matrix must have no contribution involving a discarded jet, after all relations being used have been retained.

The moment extraction (25) alone does not establish that descent. Quotienting the operator row module by every higher row instead gives the trivial off-diagonal \(C_2\) image just proved. The substantive surviving object is therefore the full source class, or the coupled image of its low rows together with the necessary higher-row relations. No canonical nonzero weight-two-only quotient has been supplied by the present hypotheses.

## 8. Reproducible exact coefficient algorithm

The retained standalone Python implementation uses only the standard library. It implements (8)–(24), computes both legal presentations, and asserts the finite-window witness. Its fixtures concern the prescribed coefficient algebra; they do not instantiate or scan VOAs.

The complete runnable implementation is [check-actual-moments.py](../script/check-actual-moments.py). It records the full exact moments, their distinguishing residues, and both actual grade bounds in [actual-moments-check.json](../output/actual-moments-check.json).


The retained routine was run with exact rational arithmetic. The full moments themselves have large numerators; the residue assertions exhibit their difference without presenting hundreds of irrelevant digits. The result does not depend on floating-point approximations, randomly selected coefficients, or a changed original source.
