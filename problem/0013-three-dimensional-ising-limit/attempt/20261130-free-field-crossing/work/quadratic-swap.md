# Classification of groups of quadratic signs in the Pauli Bell basis

On two legs of \(n\) qubits let \(V=\mathbb F_2^{2n}\) with coordinates
\((a_i,b_i)\), \(q(x)=\sum_i a_i b_i\) and polar symplectic form
\(\omega(x,y)=q(x+y)+q(x)+q(y)\). Let \(|x\rangle\) be the orthonormal
Bell basis obtained by applying the Pauli with label \(x\) on the
second leg of the normalized maximally entangled vector. Phases of these
basis vectors do not affect any operator below. For a Boolean polynomial
\(f\) of degree at most two, including affine and constant terms, put
\[
 D_f=\sum_x(-1)^{f(x)}|x\rangle\langle x| .
\]

**Theorem.** Suppose \(\mathcal L\) is a linear space of such functions
over \(\mathbb F_2\), and \(\Gamma D_f\succeq0\) for **every**
\(f\in\mathcal L\). A single unitary change of basis on each whole
leg turns the group \(\{D_f:f\in\mathcal L\}\) into a subgroup of
the products of ordinary one-qubit-pair swaps. These changes of basis
can be taken Clifford, including a Pauli translation of the Bell labels.

Thus averaging these quadratics with any nonnegative coefficients,
with identity coefficient one and a positive resulting creation Gram,
falls under the [weighted compressed swap converse](compressed-swap-converse.md).
The group-average case has a positive creation Gram automatically.
The termwise positivity assumption also includes products of generators.
The theorem allows arbitrary quadratic interactions between Bell labels
on different qubits before the basis change.

## The partial-transpose transform

The product of the one-qubit swap operators is the full-register swap.
Its eigenvalue on \(|y\rangle\) is \((-1)^{q(y)}\), as a single Bell
pair has one antisymmetric label \((1,1)\). The partial transpose of
the zero Bell projector is this swap divided by \(2^n\). Each translated
Bell projector uses a Pauli on the second leg, commuting with taking
the first-leg transpose. Thus \(\Gamma D_f\) is also Bell diagonal, with
eigenvalues
\[
 h_f(y)=2^{-n}\sum_x (-1)^{f(x)+q(x+y)}
       =2^{-n}(-1)^{q(y)}\widehat G(y),\qquad
 \widehat G(y)=\sum_x(-1)^{g(x)+\omega(x,y)},\quad g=f+q.           \tag{1}
\]
The full-register sign, normalization and translation in (1) use
ordinary partial transpose in the computational basis.

For any quadratic \(g\), define its symplectic polar operator \(M\) by
\[
 g(x+u)+g(x)+g(u)+g(0)=\omega(x,Mu).
\]
This linear operator is self-adjoint for \(\omega\). Changing variables in
the finite Fourier sum yields
\[
 \widehat G(y+Mu)=(-1)^{g(u)+g(0)+\omega(u,y)}\widehat G(y).          \tag{2}
\]
In particular the support contains a translate of \(\operatorname{im}M\).
It is exactly one translate: for \(u\in\ker M\), (2) imposes
\(\omega(u,y)=g(u)+g(0)\) at every supported \(y\). Those solutions,
when nonempty, form one coset of \((\ker M)^\perp=\operatorname{im}M\).
The Fourier transform has nonempty support by invertibility.

If \(h_f\ge0\), at every supported \(y\) the sign of \(\widehat G(y)\)
equals \((-1)^{q(y)}\). Apply (2) at \(y\) and at \(y+Mv\), also
supported. Taking the difference of the sign identities gives
\(\omega(Mu,Mv)=\omega(u,Mv)\) for every \(u,v\). Self-adjointness
and nondegeneracy imply \(M^2=M\). It follows that the symplectic
polar operator of \(f\), namely \(P_f=I+M\), is an idempotent too.
This is a necessary condition for an individual quadratic; the affine
part and constant will be fixed by positivity below.

## A simultaneous symplectic splitting

Linearity of the polarization gives \(P_{f+g}=P_f+P_g\). Since all three
are idempotents, \(P_fP_g=P_gP_f\). Commuting idempotents split the binary
space into their common zero/one eigenspaces. Two different simultaneous
eigenspaces are \(\omega\)-orthogonal by self-adjointness of a separating
idempotent. Each summand is therefore symplectically nondegenerate.
Choose a symplectic basis of pairs in each summand. In these new
coordinates all \(P_f\)'s select whole qubit pairs. Write their
selectors as \(s_i(f)\in\{0,1\}\); each is a linear function of \(f\).

Every binary symplectic basis change of Pauli labels is induced by
a Clifford unitary \(U\). Applying \(\bar U\otimes U\) on the two legs
implements it on Bell projectors because this unitary fixes the zero
Bell state. The eigenvalue function in the new coordinates is the
original one composed with the inverse symplectic change of labels.
Its polarization is the conjugate of \(P_f\). Partial-transpose
positivity is invariant under such local conjugation. For the
symplectic realization see Dehaene and De Moor, *Clifford group,
stabilizer states, and linear and quadratic operations over GF(2)*.
[Phys. Rev. A 68, 042318 (2003)](https://doi.org/10.1103/PhysRevA.68.042318)

## Affine terms use a single Pauli translation

In the splitting coordinates each function has the form
\[
 f(x)=c_f+\omega(v_f,x)+\sum_i s_i(f)q(x_i),\qquad
 q(x_i)=a_ib_i .                                                      \tag{3}
\]
Here \(v_f\) and \(c_f\) depend linearly on \(f\).
For a single site, (1) takes the sign of \(\omega(v,x)\) to
\((-1)^{\omega(v,y)+q(v)}\), and the sign of \(q(x)+\omega(v,x)\)
to \(2(-1)^{q(v)}\mathbf1_{y=v}\). The transform tensorizes.
If \(s_i(f)=0\) and \(v_{f,i}\ne0\), the first local sign takes
both signs while the other factors have some nonzero product.
Thus positivity requires \(v_{f,i}=0\) wherever \(s_i(f)=0\).
On the active sites the constant is consequently forced to be
\(c_f=\sum_{i:s_i(f)=1}q(v_{f,i})\).
For any fixed site the linear map \(f\mapsto v_{f,i}\) vanishes
on the kernel of the linear bit \(s_i(f)\). Hence
\(v_{f,i}=s_i(f)w_i\) with \(w_i\) independent of \(f\), also
when the bit is identically zero. Substitution into (3) gives
\[
 f(x)=\sum_i s_i(f)q(x_i+w_i).
\]
One physical-leg Pauli translates all Bell labels by \(w=(w_i)\).
After this conjugation \(D_f\) is precisely the partial swap specified
by the mask \(s(f)\). This completes the classification.

## All sign groups on two Bell pairs

There are 233 admissible sign functions of arbitrary degree on two
Bell pairs, compared with 97 admissible quadratics. Exact enumeration
gives 232, 1080 and 80 subgroups of orders two, four and eight,
respectively, with positive partial transpose on every element.
Larger groups do not occur. Thus the termwise condition allows
genuine nonquadratic groups on this small space.

For a unitary sign group \(G\), define the two one-site parameters
\[
 a(G)=\dim\bigcap_{U\in G}\ker(I-U),\qquad
 b(G)=\frac{1}{16|G|}\sum_{U\in G}\operatorname{rank}(\Gamma U).
\]
On tensor powers of this site, the all-trivial character sector
always contributes \(a(G)^k\) dimensions to the first cut of a
subgroup average. If a random outer binary code in \(G^k\) has
dimension \(K\), the union estimate for its crossed support gives
\(\mathbb E\operatorname{rank}Z\le 16^k 2^K b(G)^k\), by summing
the nonidentity terms with their membership probabilities.
The empty codeword may be included in this upper bound.
The dimension of the whole two-leg site is 16.

Across all the enumerated groups, \(a(G)\ge9\) and
\(b(G)\ge25/64\). The two independent single-pair swaps attain
both minima simultaneously: the common invariant dimension is
\(3^2\), and the four crossed ranks, including the identity, are
\(16,4,4,1\). Thus searching over nonquadratic two-pair sign groups
does not improve either of these two parameters. This is an exact
finite-site statement about these costs, not a lower bound on the
actual error of every outer code. In the enumeration each Boolean
function is a 16-bit truth table. Equation (1) tests the sign of
each transform entry by a Hamming distance, and adjoining every
admissible generator whose entire coset remains admissible exhausts
the subgroup lattice starting from the identity.

The [verifier](../script/verify_quadratic_swap.py) enumerates every
Boolean quadratic on one and two Bell pairs. It tests the Fourier form
against partial transpose, the idempotence criterion and a common
change of labels for every admissible pair of generators whose product
is also admissible. See its [record](../output/quadratic-swap-verification.json).
