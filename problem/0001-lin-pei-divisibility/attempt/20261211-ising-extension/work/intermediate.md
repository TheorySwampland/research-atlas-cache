# An anomalous involution in the intermediate extension

Assume $V$ satisfies the [problem](../../../problem.md) and has an Ising vector with nontrivial Miyamoto involution. Use the $m=4$ construction, functions and notation of [the regular permutation reduction](regular.md). In particular
\[
 F^{\otimes4}\otimes W^{\otimes4}\supset Y,\qquad
 X\supset Y,\qquad
 fw=U(f^{24}),\quad gu=U(-g^{24}),\quad hv=U(-h^{24})=2C.
\]
Here $Y$ is the even subalgebra and $X$ its holomorphic extension by the all-spin module specified there. We use an intermediate orbifold by one involution.

**Result.** There is an intermediate holomorphic VOA $X'$ of charge $24\cdot4n$ with two commuting Heisenberg currents and a type-one involution $J'$ fixing both. Its critical dimension $D'$ and the negative multiplicity $s_{J'}$ satisfy
\[
 D'\equiv 2D\pmod4,\qquad s_{J'}\equiv D\pmod2,\qquad D=\dim V_n.
\]
The agreement with the type-one trace test is exact at this precision. In particular this construction does not prove $D$ even. The calculation locates a term from repeated coefficients which cannot be discarded in a parity argument.

## The action

For the next calculation use $J$ for a transformation, distinct from the simple-current label of [the first extension](regular.md#the-first-extension). On the four fermion and four commutant factors define

| Transformation | Fermion action | Commutant action |
| --- | --- | --- |
| $b$ | Change signs at $2,4$ | Swap $(12)(34)$ |
| $J$ | Signed $(13)(24)$ | Signed $(13)(24)$ |

The signed swap on an ordered pair $(i,j)$ takes $i$ to $j$ with positive sign and $j$ to $i$ with negative sign. Signs on superalgebras are parity actions, and tensor permutations include the super sign. The total square of $J$ is total parity, so $J$ acts on $Y$ as an involution. The two transformations commute. The lift of $b$ to $X$ and its type zero for either sign are covered by the [regular construction](regular.md#twisted-trace).

On $D_0^{\otimes4}$ the signed $J$ acts by a pure permutation, since signs are total parities on individual even factors. It preserves the set of all-spin summands of $X/Y$ and hence lifts to $X$. On the summand $P^{\otimes4}$ a lift acts by the pure permutation up to a sign. Indeed $D_0^{\otimes4}\oplus P^{\otimes4}$ is also a subalgebra of $V^{\otimes4}$ and the two structures agree after an isomorphism over the base by uniqueness of simple-current extension. The permutation there squares to one, so either lift has square one on this summand. This suffices since the kernel on $Y$ is the sign of the entire $X/Y$.

The element $Jb$ is conjugate to a simultaneous signed double swap. Its fermion action has the sign on the second ordered pair $(24)$ reversed, and its commutant action consists of the signed swaps $(14)(23)$ with the usual orientation. Conjugating the fermion action by $(34)$ and a single sign change at $2$ aligns the two actions. This conjugating transformation on the fermions has determinant one and lifts to $X$ since the connected fermion rotation group acts through current zero modes on $Y$ and these exponentiate on $X$. Thus $Jb$ also has lifts of order two. The lifts of $J,b$ therefore commute.

## Choosing the sign

For a lift of $J$ the twining trace is
\[
 (fw)(2\tau)^2+k C(2\tau)^2
\]
where the square applies to the value of the function. Indeed the super sign in the paired trace cancels the sign on one end of each pair. This gives the first term on $Y$, since the trace with and without the even projector agrees. Among the eight spin summands exactly four are fixed, the ones indexed by unions of the two exchanged pairs. On each, a lift acts by a scalar times the corresponding permutation of identical modules. The scalar is a sign by the order-two relation. Thus $k$ is a sum of four signs.

After $S$ this becomes
\[
 (fw)(\tau/2)^2+\frac{k}{4}(gu)(\tau/2)^2 .
\]
The two terms without the factor $k/4$ agree in half-integral powers of $q$ and are opposite in odd quarter powers. Both parts are nonzero because $fw$ has a vacuum and a weight-$1/2$ fermion. A single twisted module for an involution has only one residue class modulo $1/2$. Hence $k=\pm4$ and changing the lift switches the two choices. The same argument applies to $Jb$. Choose the lift of $J$ and then that of $b$ so that both $J$ and $Jb$ have $k=-4$, hence type one.

Let $X'=X^{\langle b\rangle}\oplus X(b)_{\mathbb Z}$ be the cyclic orbifold. The action of $J$ lifts to $J'$ on $X'$ since it preserves the integral twisted constituent. Such a lift has order dividing four and the twining trace splits as the half-sum of the two untwisted traces with $J,Jb$ plus the half-sum of traces in $X(b)$ with operators of $J,Jb$, using the phases from the lift. To justify the second half-sum, choose a projective operator of $J$ on $X(b)$ and rescale to agree with the lift on its integral subspace by irreducibility. The integral projector is $(1+\exp(2\pi i L_0))/2$ and the exponential implements $b$.

Under $S$ each of the four traces is carried to a trace in the $J$ or $Jb$ sector by [twisted modularity](https://arxiv.org/pdf/q-alg/9703016#page=50), so every exponent is an odd quarter. Thus $J'$ has order two by the faithfulness argument of [the regular construction](regular.md#twisted-trace), and has type one.

Put $a=U(16)=2P(0)/3$ and $y=U(256)\equiv a\bmod16$, as in [the elliptic point calculation](regular.md#the-elliptic-point). The cyclic rather than full plane orbifold gives
\[
 Z_{X'}(\rho)=3a^4/4+3y^2/2,\qquad
 D'\equiv 2D\pmod4.
\]
Since $8\mid\operatorname{Tr}_{X'_{4n}}J'$ by [the cyclic type obstruction](regular.md#an-obstruction-from-cyclic-type), this already implies $s_{J'}\equiv D\bmod2$. We check the parity independently from the charge-zero subspace.

## The neutral subspace

Consider the two currents $i\psi_1\psi_3,i\psi_2\psi_4$, normalized to have squared current norm one. Both are fixed by $b,J$. Their zero modes are skew-adjoint on each homogeneous subspace for the invariant symmetric form. Thus the nonzero joint charges, including generalized charges, occur in opposite pairs with equal negative multiplicities for $J'$. Only joint charge zero matters modulo two.

For a fermion pair its stress tensor is the Heisenberg stress tensor of the current, by the free fermion OPE. Any spin-spin space has energy $1/8+\mathbb Z$ for this pair and cannot have charge zero. Indeed, on a joint generalized zero-charge space of lowest pair energy the positive current modes vanish, and Sugawara energy there is half the square of its zero mode. This would have only eigenvalue zero. The pair energies are bounded below by the Ising decomposition, also in the twisted module. Therefore $X/Y$ gives no contribution, and neither does $X(b)$ since its spin set is one of the two pairs by the spin-set rule in [the twisted trace calculation](regular.md#twisted-trace).

On the fermion part of $Y$, the neutral space of each pair has character $1/\eta$ and even parity. This follows for example by the Jacobi triple product, extracting charge zero in
\[
 q^{-1/24}\prod_{j\ge1}(1+tq^{j-1/2})(1+t^{-1}q^{j-1/2}).
\]
Both $b$ and $J$ act trivially on the two neutral factors because they act there by plane rotations. On the remaining $(W^{\otimes4})_{\rm even}$ the trace of $b$ is $u(2\tau)^2$ and those of $J,Jb$ are $w(2\tau)^2$. Projecting to the $b$-fixed and $J$-negative part gives
\[
 s_{J'}\equiv
 \operatorname{CT}\frac{w^4+u^4+2u(2\tau)^2-4w(2\tau)^2}
 {8\eta^2}\pmod2 . \tag{1}
\]

## The repeated coefficient

Let $w=A+B$, $u=A-B$ and set
\[
 \ell=\frac{w^2+u^2-2w(2\tau)}4
 =\frac{A^2-A(2\tau)}2+\frac{B^2-B(2\tau)}2.
\]
These are exterior-square characters. Substitution of $A^2=A(2\tau)+2\ell_A$ and the corresponding identity for $B$, with $\ell=\ell_A+\ell_B$, shows that the numerator of (1) divided by eight reduces to $\ell^2+w(2\tau)\ell$.

Write $H=f(2\tau)$, $X_0=f^{24}$ and $Y_0=-g^{24}$. The product formulas give $H\equiv1/\eta\bmod2$, since the product over odd integers of $1+q^j$ equals the reciprocal of the product over all $j$ of $1-q^j$ modulo two. Therefore
\[
 s_{J'}\equiv\operatorname{CT}\big((H\ell)^2+U(H^{24})H\ell\big)\pmod2 . \tag{2}
\]

Set $U(x)=\sum c_i x^i$. We have $c_i\equiv0\bmod 4$ for $i<0$ and $c_0$ even from the cusp calculation. The two unit series $p=H/f^2$, $p'=H/g^2$ satisfy
\[
 p\equiv p'\equiv1\pmod2,\qquad p+p'\equiv2\pmod8 .
\]
Indeed, writing $r=q^{j-1/2}$, the respective factors are $1-2r/(1+r)^2$ and $1+2r/(1-r)^2$. Their sum is $2$ modulo eight. In the products, the degree-two terms in the deviations from one add to zero modulo eight as well.

We have $X_0^2\equiv Y_0^2\equiv H^{24}\bmod8$ by $p^{24}\equiv(p')^{24}\equiv1\bmod8$, and $Y_0\equiv-X_0\bmod 4$ by the same product expansions. In
\[
 H\ell=\frac{p\,U(X_0)^2+p'\,U(Y_0)^2-2U(H^{24})}4
\]
the contribution from one index $i$ is therefore $\binom{c_i}{2}H^{24i}$ modulo two. For $i<j$ the mixed term is zero modulo two if $i+j$ is odd, and $c_i c_j X_0^{i+j}$ if $i+j$ is even. Here $p-p'$ is divisible by four since $f^2\equiv g^2\bmod4$. Thus $H\ell$ reduces to a polynomial in $H^{24}$ with constant $\binom{c_0}2$. The series $U(H^{24})$ reduces to a polynomial with zero constant. Finally $H^{24}\equiv\Delta^{-1}\equiv j\bmod2$, so positive powers have even Fourier constant. Equation (2) gives
\[
 s_{J'}\equiv \binom{c_0}2\equiv c_0/2\equiv a/2\equiv D\pmod2 .
\]
This explains why the type-one congruence does not rule out an odd seed via this neutral determinant.
