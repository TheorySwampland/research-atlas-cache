# Uniform low-energy spectral compression

## Result

The occupation barrier now holds in operator norm on the entire low-energy spectral subspace, not just on individual eigenvectors. It gives an almost-identity isometry into the occupation bulk, an explicit Hamiltonian-intertwining error, and eigenvalue comparison with multiplicity. These results require no extensive thermal upper bound, dilute-block lower bound, or assumption that a planar limit exists.

Keep the exact Hamiltonian and full physical singlet space. Put
\[
d=N^2-1,\quad g=\frac{27}{16}e^{-6},\quad a=gN^2,\quad
K=\left\lfloor\frac{gm^2N^2}{4096}\right\rfloor,\quad
\delta=2^{-K},\qquad0<m\le1.
\tag{1}
\]
Use the same eight balanced complex spin pairs as in [occupation barrier](occupation-barrier.md). If \(n_j\) is the occupation of species \(j\), define
\[
Q=\prod_{j=1}^8\mathbf1_{\{K<n_j<d-K\}},\quad P=1-Q,\quad
S=\mathbf1_{[0,a/2]}(H),\quad A=H|_{S\mathcal H},\quad
C=H|_{Q\mathcal H}^{\rm form}.
\tag{2}
\]
The projection \(S\) has finite rank at positive mass. All estimates below are trivial when \(S=0\). For \(K\ge3\), there is an isometry \(U:S\mathcal H\to Q\mathcal H\), interpreted in the original Hilbert space, such that
\[
\boxed{
\|U-\iota_S\|\le8\delta,\qquad
\|CU-UA\|\le\eta_{N,m},
}
\tag{3}
\]
where \(\iota_S\) is inclusion and
\[
\boxed{
\eta_{N,m}=\frac{16\sqrt{6g}}mN^2\delta
+32gN^2\delta^2.
}
\tag{4}
\]
Consequently, for ordered eigenvalues including multiplicities,
\[
\boxed{
\lambda_j(H)\le a/2
\quad\Longrightarrow\quad
0\le\lambda_j(C)-\lambda_j(H)\le\eta_{N,m}.
}
\tag{5}
\]
At every fixed positive mass, the error per \(N^2\) is exponentially small. The theorem is finite-rank and therefore also applies to mass schedules satisfying its explicit hypotheses and error bound. It does not assert any thermal or ordered-limit equivalence along an arbitrary mass schedule.

## Source and boundary

This note continues [9df9425](https://github.com/TheorySwampland/research-atlas-cache/commit/9df94255a8bd736242d0dd2c61dc19ba066ade07). The following operator inputs have explicit arguments in the preceding batch:
\[
H=G_j+D_j,\quad [G_j,P_{j,k}^{\pm}]=0,\quad
G_j\succeq a+m^2W,\quad G_j\succeq\tfrac18H_{\rm bos}+m^2W,
\tag{6}
\]
\[
P_{j,k}^{\pm}D_j=P_{j,k}^{\pm}D_jP_{j,k+2}^{\pm},\quad
\|D_jP_{j,k}^{\pm}G_j^{-1/2}\|\le\frac{8\sqrt{k+2}}m,
\qquad W=\frac N2|X|^2.
\tag{7}
\]
Here \(P_{j,k}^-\) and \(P_{j,k}^+\) are respectively the at-most-\(k\)-particle and at-most-\(k\)-hole projections. The retained operator in (6) acts on the ambient retained module before taking full singlets; no separate retained-singlet assumption is inserted. The original complete Yukawa operator also obeys
\[
F(X)^2\preceq64dW(X)I.
\tag{8}
\]
Sources are [occupation barrier](occupation-barrier.md), [bosonic compression gap](bosonic-compression-gap.md), and equation (6) of [occupation bulk transfer](occupation-bulk-transfer.md). The Hamiltonian conventions agree with Lin and Zheng, [arXiv:2410.14647v2, equations (3)–(5)](https://arxiv.org/html/2410.14647v2#S1.SS1); their infinite-rank bootstrap assumptions are not used.

A bound for every vector in one energy eigenbasis is not automatically a spectral-subspace operator-norm bound. For example, a rank-one projection onto the equal superposition of \(r\) basis vectors has diagonal entries \(1/r\), but norm one on their span. Summing the preceding eigenstate bound could therefore lose a factor equal to the number of low-energy states. The argument below avoids that factor by a Sylvester-equation contraction. The general operator method is standard; the new content is its quantitative application here.

## Domain

Let \(L=H_{\rm bos}+m^2W\), with the full fermion identity and physical constraint retained. At fixed \(N,m>0\), (8) makes \(F\) infinitesimally operator-bounded relative to \(L\):
\[
\|Fv\|\le\frac{8\sqrt d}{m}\|L^{1/2}v\|.
\]
The retained Yukawa term has the same type of finite-rank bound. Hence the standard relatively bounded perturbation realization has
\(D(H)=D(G_j)=D(L)\), and agrees with the prescribed closed form realization. Constant fermion number projections commute with \(L\) and preserve this domain. The same observation identifies \(C\) on \(QD(L)\). Thus all expressions in (3) are genuine bounded operators on the finite-dimensional space \(S\mathcal H\), not merely formal compressions. The argument could alternatively be made with weak forms and the bounded inverses in (6).

## Spectral-subspace recurrence

Fix a species and one sign, suppress those labels, and set
\[
X_k=P_k\iota_S,\qquad Y_k=G^{-1/2}P_kD.
\]
The latter is the bounded adjoint extension of \(DP_kG^{-1/2}\). Since \(0\le A\le a/2\), projecting the original equation \(H\iota_S=\iota_S A\) and using (7) gives
\[
X_k=G^{-1}X_kA-G^{-1/2}Y_kX_{k+2}.
\tag{9}
\]
Its first term has norm at most \(\|X_k\|/2\). Therefore
\[
\boxed{
\|P_kS\|^2\le\frac{256(k+2)}{gm^2N^2}\|P_{k+2}S\|^2.
}
\tag{10}
\]
This is the same numerical recurrence as the eigenvector estimate, now for all coherent superpositions of low-energy eigenvectors at once.

For \(k=K\), iterate (10) \(K\) times. Every coefficient is at most \(3/16<1/4\), since the last numerator index is \(3K\), and \(3K\le d\). Thus
\[
\|P_KS\|\le\delta.
\tag{11}
\]
Iterating from \(k=K+2\) for \(K-1\) steps also gives
\[
\|P_{K+2}S\|\le2\delta.
\tag{12}
\]
For form control put \(Z_k=G^{1/2}X_k\). Equation (9) becomes
\[
Z_k=G^{-1}Z_kA-Y_kX_{k+2},
\]
so
\[
\|G^{1/2}P_kS\|\le\frac{16\sqrt{k+2}}m\|P_{k+2}S\|.
\]
Together with (12), \(K+2\le3K\), and \(4096K\le am^2\), this yields
\[
\boxed{
\|G^{1/2}P_KS\|^2\le\frac{1024(K+2)}{m^2}\delta^2
\le\frac34a\delta^2.
}
\tag{13}
\]
No trace, eigenvalue count, or entropy estimate has been used.

## Union of the sixteen edge bands

All sixteen edge projections commute with one another, \(W\), and \(L\). Their union is \(P\), and \(P\le\sum_{j,\pm}P_{j,K}^{\pm}\). Applying (11) and (13) to arbitrary unit vectors in \(S\mathcal H\) gives
\[
\boxed{
\|PS\|^2\le16\delta^2,\qquad
\|W^{1/2}PS\|^2\le\frac{12a}{m^2}\delta^2,\qquad
\|L^{1/2}PS\|^2\le96a\delta^2.
}
\tag{14}
\]
For the last bound use \(L\preceq8G_j\) separately for each species before summing. There is no assertion that the different \(G_j\) commute with one another or with every number projection. Only the scalar operator \(L\) and \(W\) need commute with the union.

This also controls the form norm of the discarded component. For example (8) and scalar square completion give
\(H\preceq2L+16d/m^2\), which can be combined with (14). Small Hilbert-space norm alone would not give this conclusion.

## Intertwining and polar normalization

View \(J=Q\iota_S\) as a map into \(Q\mathcal H\). The bosonic operator commutes with \(P\), so the exact defect is
\[
R:=CJ-JA=-QHPS=-QFPS.
\tag{15}
\]
By (8) and (14),
\[
\boxed{
\|R\|\le\frac{16\sqrt{3g}}mN\sqrt d\,\delta
\le\frac{16\sqrt{3g}}mN^2\delta=:r_{N,m}.
}
\tag{16}
\]
Let \(T=J^*J=I_{S\mathcal H}-\iota_S^*P\iota_S\). With \(\epsilon=16\delta^2\),
\[
(1-\epsilon)I\preceq T\preceq I.
\]
For \(K\ge3\), \(\epsilon\le1/4\). Hence
\[
U=JT^{-1/2},\qquad U^*U=I,
\]
\[
\|T^{-1/2}\|\le\sqrt2,\qquad
\|T^{-1/2}-I\|\le2\epsilon.
\]
Since \(\|J-\iota_S\|\le4\delta\), this proves the first part of (3). Moreover
\[
CU-UA=RT^{-1/2}+J[A,T^{-1/2}].
\tag{17}
\]
The commutator is not dropped: its norm is at most
\(2\|A\|\|T^{-1/2}-I\|\le2a\epsilon\). Thus
\[
\|CU-UA\|\le\sqrt2 r_{N,m}+2a\epsilon\le\eta_{N,m},
\]
which proves (3)–(4). This is an approximate intertwiner on the original low-energy space; it does not claim that its image is exactly invariant under \(C\).

## Spectral and dynamical consequence

Compression min–max gives \(\lambda_j(H)\le\lambda_j(C)\). For the upper inequality in (5), apply the isometry \(U\) to the span of the first \(j\) eigenvectors of \(H\). Equation (3) bounds the compressed Rayleigh quotient there by \(\lambda_j(H)+\eta_{N,m}\). This proves (5) with multiplicities and without a spectral-gap assumption between adjacent low levels.

Writing \(\mathcal N_H(E)\) and \(\mathcal N_C(E)\) for cumulative eigenvalue counts, one obtains, for \(0\le E\le a/2\),
\[
\mathcal N_H(E-\eta_{N,m})\le\mathcal N_C(E)\le\mathcal N_H(E),
\tag{18}
\]
with negative-threshold counts zero. Equality of limiting entropy at a fixed discontinuity of a counting function is not inferred. A limiting microcanonical entropy still requires existence and the appropriate continuity or one-sided convention.

If \(r=\operatorname{rank}S\), the first \(r\) compressed levels satisfy the exact partial-heat comparison
\[
e^{-\beta\eta_{N,m}}\operatorname{Tr}(Se^{-\beta H})
\le\sum_{j=1}^r e^{-\beta\lambda_j(C)}
\le\operatorname{Tr}(Se^{-\beta H}).
\tag{19}
\]
The middle sum is indexed by level number; it is not silently replaced by a sharp compressed energy cutoff at \(a/2\).

Finally Duhamel's identity on the bounded low-energy source gives, for real time \(t\),
\[
\|e^{-itC}U-Ue^{-itA}\|\le |t|\eta_{N,m},\qquad
\|e^{-itC}U-e^{-itH}\iota_S\|\le8\delta+|t|\eta_{N,m}.
\tag{20}
\]
This has content only on the displayed time/error range. No whole-Hilbert-space norm-resolvent convergence is claimed.

## Remaining task

The result upgrades a thermal deletion to a multiplicity-preserving low-energy spectral reduction using operator estimates alone. It does not compare ranks \(N\) and \(N-1\). In particular the algebraic restriction map is still noninjective on the occupation bulk, as quantified independently in [middle-occupation kernel](middle-occupation-kernel.md). A successful rank comparison must address those surviving tensor relations and the Hamiltonian after normalization. Neither (18) nor (19) supplies a low-energy density-of-states asymptotic or the prescribed coefficient.
