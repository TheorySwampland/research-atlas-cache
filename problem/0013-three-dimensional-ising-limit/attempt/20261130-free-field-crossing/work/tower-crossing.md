# Signed crossing on the full three-dimensional scalar Fock space

The scalar oscillator spectrum admits an ordered-field construction
with the two energy shifts of the
[tensor-paper appendix](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/crossing-appendix.tex).
It uses the original scalar Hilbert space and its full state count.
The formal-variable fields depend on an energy-preserving choice of
one-particle basis on the sphere. These algebraic fields have no
assumed spacetime locality or rotation covariance in three dimensions.

Let \(d(h)\) count the exact shell, \(D(E)\) the cumulative physical
space, and \(\Gamma\) transpose the external labels. For an exact
external shell \(h>0\), an integer \(s\), and physical cutoff \(E\),
the construction gives real matrices satisfying
\[
 I_{d(h)D(E)}=A-\Gamma B,\quad
 \operatorname{rank}A\le {\rm poly}(1+h)D(E+h+s),\quad
 \operatorname{rank}B\le {\rm poly}(1+h)D(E+h-1-s).
 \tag{1}
\]
One can take both matrices Hermitian, at most doubling these bounds.
There is also a construction on the whole nonvacuum external cutoff
\(0<h\le H\), replacing \(h\) by \(H\) on the right, if mixing those
external energies during normalization is allowed. Negative energy
cutoffs have dimension zero.

On the exact shell, external whitening has operator norm at most
one in the original occupation metric. On \(h=E=L,s=0\) both
logarithmic ranks are bounded by \(2^{2/3}c_3 L^{2/3}+o(L^{2/3})\),
where the central logarithmic dimension is \(2c_3 L^{2/3}+o(L^{2/3})\).
Here \(c_3=3(\zeta(3)/2)^{1/3}\). Native positivity fails already
at \(h=2\), as the minor below shows.

## Decomposition into towers

Introduce one tower with starting energy \(\lambda=1/2\), and two
towers at each starting energy \(r+1/2,\ r=1,2,\dots\). Label a
tower \(c\), set \(a_c=2\lambda_c\), and give its oscillator numbered
\(n\ge0\) energy \(\lambda_c+n\). Exactly \(1+2\ell\) modes occur at
\(\ell+1/2\). Identify them with any orthonormal basis of the physical
spin-\(\ell\) one-particle space. Second quantization preserves the
Hamiltonian, the Hilbert metric and every occupation count. In
particular there are no extra copies of the physical Fock space.

Write \(b_{cn},b_{cn}^\dagger\) for these oscillators,
\(f_{cn}^2=\binom{a_c+n-1}{n}\). Use two real formal fields
\[
 F_c(z)=\sum_{n\ge0} f_{cn}(b_{cn}^\dagger z^n+b_{cn}z^{-n-a_c}),
 \qquad
 G_c(z)=\sum_{n\ge0} f_{cn}(b_{cn}^\dagger z^n-b_{cn}z^{-n-a_c}).
 \tag{2}
\]
A term shifts energy by its exponent plus \(\lambda_c\).
In \(F_c(z)G_d(w)\) the contraction for \(c=d\) is the \(w/z\)
expansion of \((z-w)^{-a_c}\). In \(G_d(w)F_c(z)\) it is the other
expansion of the same rational function since
\(- (w-z)^{-a_c}=(z-w)^{-a_c}\). Distinct towers have zero
contraction. This use of odd \(a_c\) and of the dual field's minus
sign is essential. The two fields act on the same oscillators.

In fact \(G_c=[\mathcal N,F_c]\) for the free total particle number
\(\mathcal N=\sum b^\dagger b\). Equivalently
\(G_c=-i U F_c U^\dagger\), \(U=\exp(i\pi\mathcal N/2)\).
Conjugation by \(U\) commutes with the Hamiltonian. It multiplies
each creation by \(i\) and each annihilation by \(-i\). The second
ordered field thus uses the positive/negative frequency splitting
of this Fock representation. A transfer to an interacting theory
would need an operator construction supplying the corresponding
central contraction.

An external label \(\alpha=(\alpha_{ci})\) is any nonempty physical
occupation. Its energy and particle number are
\(h_\alpha=\sum_{ci}(\lambda_c+i)\alpha_{ci}\) and
\(m_\alpha=\sum_{ci}\alpha_{ci}\). Define the two blocks
\[
 Y^F_\alpha(z)=\frac{1}{\sqrt{\alpha!}}
 :\prod_{c,i}\bigl(f_{ci}^{-1}\partial_z^{(i)}F_c(z)\bigr)^{\alpha_{ci}}:,
 \qquad
 Y^G_\alpha(w)=\frac{1}{\sqrt{\alpha!}}
 :\prod_{c,i}\bigl(f_{ci}^{-1}\partial_w^{(i)}G_c(w)\bigr)^{\alpha_{ci}}: .
\]
Here \(\partial^{(i)} z^b=\binom bi z^{b-i}\). Colons move all
creations left without commuting a contraction into the block.
In particular the constant term of either block on the vacuum is
exactly the normalized Fock vector \(|\alpha\rangle\).

## Full contraction and its pairing

Take \(\alpha,\beta\) with the same \(m\ge1\), energies \(h,h'\),
and put \(P=h+h'-1\). This is a nonnegative integer, since each
one-particle energy is half an odd integer. An \(i,j\) contraction
has pole order \(a_c+i+j\) and numerator
\[
 (-1)^i K^{(c)}_{ij},\qquad
 K^{(c)}_{ij}=\frac{(a_c)_{i+j}}{i!j! f_{ci}f_{cj}},
\]
where \((a)_j\) is the rising factorial. Each missing pair leaves
one unmatched field on each side, of total energy at least one.
Every incomplete matching consequently has pole order at most \(P\).
The rational factors and the normal product of its unmatched fields
are identical in the two expansion orders. Multiplication by
\((z-w)^P\) cancels all such differences. A full contraction has
pole order \(P+1\), and the difference of the two simple-pole
expansions is the formal delta. Thus
\[
 (z-w)^P[Y^F_\alpha(z),Y^G_\beta(w)]
 =\epsilon_\alpha K_{\alpha\beta}
       \sum_{s\in\mathbb Z} z^{-s-1}w^s\, I,\qquad
 \epsilon_\alpha=(-1)^{\sum_{ci}i\alpha_{ci}}.                \tag{3}
\]
For \(K=\bigoplus_c K^{(c)}\), \(K_{\alpha\beta}\) is the matrix
element of \({\rm Sym}^m K\) in normalized occupation bases. Indeed
it is the permanent of the repeated-index pairing matrix divided by
\(\sqrt{\alpha!\beta!}\). Distinct tower multiplicities across the
two labels give zero automatically. Different particle-number blocks
are filled with zero by construction.

All formal coefficient extractions are well-defined. For a fixed
Laurent monomial in an ordered product, the intermediate energy is
fixed and has finite multiplicity. Between two specified Fock states,
each normal product has finitely many choices of input deletions
and output creations. With a fixed partial matching the uncontracted
normal block has finitely many Laurent monomials in such a matrix
element. In a contraction expanded in \(w/z\), every nonzero creation
derivative on the \(w\)-side has nonnegative \(w\)-power. Thus fixing
the combined \(w\)-power bounds all contracted oscillator indices.
The opposite expansion uses the same argument with \(z\).
The finite Laurent multiplier preserves coefficientwise stabilization.

There is a direct triangular proof of positivity of the pairing.
Put \(b_n=\binom{a+n-1}{n}\) on one tower and define
\[
 Q_{nk}=\mathbf1_{k\le n}\binom nk\sqrt{b_n/b_k}.
\]
Then \(K^{(c)}=QQ^\mathsf T\). Indeed
\(\sum_k\binom ik\binom jk/b_k=(a+i)_j/(a)_j\), by
Vandermonde convolution (equivalently expand
\(\binom{a+i+j-1}{j}\) over the two summands \(i,a+j-1\)).
This gives the entries above. \(Q\) is unit lower triangular and
each strictly lower term lowers the oscillator index within its
tower. Put \(\mathcal Q={\rm Sym}^m(\bigoplus_c Q^{(c)})\).
In each output row its nonzero columns have energy no greater than
that row, with only the identical occupation at equal energy, of
coefficient one. This follows by multiplying its one-particle
entries, retaining the normalized symmetric basis. Hence
\[
 K|_{h,m}=I+\mathcal Q_{h,<h}\mathcal Q_{h,<h}^{\mathsf T}\succeq I.
 \tag{4}
\]
The same notation \(K|_{h,m}\) denotes the principal many-particle
pairing. On the full downset the triangular matrix is still
invertible. Inequality (4) uses the exact shell. A norm bound for
the inverse on the entire downset would require separate control.

## The two ordered cuts

Take the coefficient \([z^{-s-1}w^s]\) in (3).
For \(0\le u\le P\) the weight is \((-1)^u\binom Pu\).
Write \(F_{\alpha,u}=[z^{-s-1-P+u}]Y^F_\alpha\) and
\(G_{\beta,u}=[w^{s-u}]Y^G_\beta\).
On physical input of energy \(e\le E\), \(F_{\alpha,u}G_{\beta,u}\)
passes through energy \(e+h'+s-u\), and
\(G_{\beta,u}F_{\alpha,u}\) through energy \(e-h'-s+u\).
Both end at energy \(e\). The latter intermediate energy is at
most \(E+h-1-s\). For fixed \(h,h',m\), sum over \(u\) and an
intermediate occupation. The first product factors with the row
labels \((\alpha,\text{output})\) through at most
\((P+1)D(E+h'+s)\) entries. The reverse product uses the transposed
external cut and at most \((P+1)D(E+h-1-s)\) entries. An absent
intermediate shell contributes zero.

Summing the blocks over \(m,h,h'\) costs polynomial overhead.
There is no split over the many possible lists of occupied towers.
Multiply external rows by \(\epsilon_\alpha\); on an exact shell
whiten with \(K|_{h,m}^{-1/2}\) on both external indices. These
real invertible maps preserve the two rank bounds. By (4) both
whitening maps are contractions. On the full downset one can
instead invert the full block pairing after summing the energy
blocks. This proves (1). If desired take Hermitian parts of
both native matrices; partial transpose commutes with adjoint,
and the rank of each Hermitian part is at most twice the original
rank. Every Hermitian cut is then a difference of two positive
spectral parts. Equation (1) has no requirement that either
Hermitian cut be positive.

## A sign failure on the balanced cut

Use \(s=0,h=2,m=2,e=3/2\).
Let \(g\) denote the mode of energy \(1/2\), \(p\) the first
excitation of its tower, and \(t\) the lowest mode in one of
the two towers starting at \(3/2\). Consider the two inputs
\((gp,t)\) and \((gt,g^3)\) to the forward cut. To display integer
entries, use unnormalized external products and the physical
polynomial states \(x_{cn}=f_{cn}b_{cn}^\dagger\) on the vacuum.
Their squared norms are \(\prod_{cn}\alpha_{cn}!\,f_{cn}^{2\alpha_{cn}}\).
Include this physical metric in the matrix elements and absorb
the row sign in (3). Twice the Hermitian part of the forward cut
on this pair is
\[
 \begin{pmatrix}6&18\\18&48\end{pmatrix},\qquad
 \det=-36 .
\]
Input normalization and symmetric whitening are invertible
congruences on the full Hermitian cut. It therefore retains a
negative direction. This witness tests the specific ordered
factorization, including the balanced shift, while leaving open
other choices of cut or fields. A positive pair of physical Grams
would require additional structure.

The [shift-average obstruction](shift-positivity.md) extends this
finite example to every normalized scalar average supported on
\(|s|\le\theta L\), \(\theta<1/3\), on large balanced shells.
The [native norm calculation](tower-norm.md) gives matching linear
order for the logarithm of both norms at \(s=0\).

The [verifier](../script/verify_tower_crossing.py) expands the two
orders by actual oscillator action with divided derivatives, comparing
each complete output column against the independent permanent formula.
It covers repeated jets, different towers, shifts \(-1,0,1\),
intermediate energy bounds, the pairing floor and the sign witness.
The [record](../output/tower-crossing-verification.json) gives the exact
checks. This construction realizes the state-counting tradeoff in
[the source audit](shifted-crossing-audit.md) for unrestricted signed
linear cuts on the scalar Hilbert space.
