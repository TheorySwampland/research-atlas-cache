# Finite certificate protocol

The [localization theorem](selected-source-localization.md) turns the existence of an integral formal witness for a **supplied** finite presentation into a finite exact identity. This note specifies what is verified by [check-certificate.py](../script/check-certificate.py), and adds two independently checkable kinds of negative certificate. The verifier specializes the coefficient DVR to \(R=\mathbb Z_{(p)}\). It uses exact rational arithmetic and polynomial coefficients, with no floating-point evaluation.

All state and source rows of the specified presentation must be retained. The code checks the supplied matrix; it cannot establish that omitted physical rows were irrelevant or that a matrix came from a VOA. The examples are finite algebraic interfaces, not VOA realizations.

## Positive identity

Supply

\[
C(t)\in R[t]^{r\times m},\quad h(t)\in R[t]^r,
\quad u(t)\in R[t]^m,\quad g(t)\in R[t],\quad a\ge0.
\]

The certificate is

\[
\boxed{C(t)u(t)=p^a g(t)h(t),\qquad v_p(g(0))=0.}
\tag{1}
\]

Every polynomial coefficient in every retained row is checked. Since \(g(0)\) is a unit, \(u/g\in R[[t]]^m\), proving the desired relation at every order. This is stronger than checking the identity to a chosen Taylor cutoff. Input localized-polynomial denominators may be cleared from the **whole equation** first, provided their constant coefficients are units.

A true polynomial identity with \(g(0)\) nonunit is rejected. For example, \((3+t)\cdot1=(3+t)\cdot1\) does not give an integral formal witness for the source \(1\) under the map \(C=3+t\).

## Finite jet witness

To certify only a truncation, the input explicitly supplies the boundary:

\[
\boxed{C(t)u(t)=p^a h(t)+t^N b(t),\qquad u,b\text{ integral}.}
\tag{2}
\]

This proves a witness modulo \(t^N\). The result is labelled `jet_witness`; it is never reported as an all-order identity for the original presentation.

## Finite jet obstruction

Write \(C(t)=\sum_{j\ge0}C_jt^j\), and let \(T_N(C)\) be its lower block-Toeplitz matrix, acting on the first \(N\) coefficients of an unknown witness. The \((i,j)\) block is \(C_{i-j}\) for \(i\ge j\), and zero otherwise. Let \(h_{<N}\) be the corresponding degree-major target vector.

Supply an integral row \(\ell\) and an integer \(e\ge1\) such that

\[
\boxed{
\ell T_N(C)\equiv0\pmod{p^e},\qquad
\ell(p^a h_{<N})\not\equiv0\pmod{p^e}.
}
\tag{3}
\]

If an integral witness existed, applying \(\ell\) to its truncated equation would contradict (3). Thus this certificate rules out the particular exponent \(a\), already at a finite jet. It also rules out every smaller nonnegative exponent, since multiplying a solution by a further power of \(p\) would give one at \(a\).

For each fixed exponent that fails, the localization theorem implies that some finite jet fails. This implementation verifies supplied modular separating rows; it does not search for all such rows or replace a complete ideal-saturation calculation.

## Local root obstruction

A different finite certificate excludes **every** scalar exponent at once. Supply a rational point \(\alpha\in pR\) and an integral row \(\ell\) with

\[
\boxed{\ell C(\alpha)=0,\qquad \ell h(\alpha)\ne0.}
\tag{4}
\]

An integral formal series can be evaluated at \(\alpha\) in the completion \(\mathbb Z_p\). The terms converge because \(v_p(\alpha)>0\). Therefore a putative \(Cw=p^a h\) would imply

\[
0=\ell C(\alpha)w(\alpha)=p^a\ell h(\alpha),
\]

contradicting the torsionfreeness of \(\mathbb Z_p\) and the nonzero rational value in (4). The case \(\alpha=0\) is also valid by constant-term evaluation. This proof uses completion only for evaluation of the algebraic interface, not to discard or complete a VOA source relation.

Such a rational root need not exist for every failed presentation. The general negative criterion remains the complete saturated annihilator in the localization theorem.

## Sharp fixed-source example

For \(C=p+t\) and \(h=1\), the point \(\alpha=-p\), with \(\ell=1\), satisfies (4), so no uniform scalar exists.

At finite jet length \(N\), set

\[
u_N(t)=\sum_{j=0}^{N-1}(-1)^j p^{N-1-j}t^j.
\]

Then

\[
(p+t)u_N=p^N+(-1)^{N-1}t^N,
\tag{5}
\]

which proves \(\kappa_N\le N\). The integral detector

\[
\ell_N=(1,-p,p^2,\ldots,(-p)^{N-1})
\]

kills \(T_N(p+t)\) modulo \(p^N\), but evaluates \(p^{N-1}h_{<N}\) to \(p^{N-1}\). Thus (3) proves \(\kappa_N\ge N\), and consequently

\[
\boxed{\kappa_N=N,\qquad \kappa=\infty.}
\tag{6}
\]

Every finite cutoff is feasible after some clearing. The original source has no uniform clearing. The code checks (5) and the independent detector identity for \(p=2,3\) and \(1\le N\le8\); the displayed derivation proves the statement for every \(N\).

## Retained source example

The matrix

\[
C=\begin{pmatrix}1&0\\1&3\end{pmatrix},\qquad h=\binom10
\]

records a state row together with an original source row modulo three. The exact witness is \(C(3,-1)^T=3h\). The detector \((-1,1)\) kills every relation column modulo three and evaluates \(h\) to \(-1\), so exponent zero is impossible. Dropping the second row would change the minimum from one to zero. This example checks that the formal protocol can retain the arithmetic distinction which the source research needs.

## Recorded verification

The input [certificate.json](../input/certificate.json) contains:

| Type | Count | What it proves |
| --- | ---: | --- |
| `all_order` | 5 | Exact polynomial identity with a unit formal denominator |
| `jet_witness` | 16 | Exact finite jet witness with its nonzero boundary retained |
| `jet_obstruction` | 19 | Exact modular row separating the target from the finite jet image |
| `local_root_obstruction` | 2 | No uniform scalar for the two specified fixed presentations |

All 42 certificates passed. The self-check rejected four deliberately invalid inputs: a lowered scalar, a changed source row, a nonunit denominator despite a true polynomial identity, and a root detector with zero target value. The [machine-readable result](../output/certificate-check.json) records every claim separately. These are checks of finite certificate identities, not a formal verification of all research proofs or of the Lin–Pei proposition.
