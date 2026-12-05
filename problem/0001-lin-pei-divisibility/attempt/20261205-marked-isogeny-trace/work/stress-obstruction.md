# Order of a scalar stress formula

Use the [marked trace rings](trace-ideal.md) \(A=\mathbb Z_{(p)}[j]\), \(B=\mathbb Z_{(p)}[t,t^{-1}]\), \(d=\ell+1\). Write \(\partial_j^{[i]}j^k=\binom{k}{i}j^{k-i}\) for the Hasse derivative. A linear differential expression in the unmarked character, after scalar modular normalization, has the form

\[
T(P)=\sum_{i=0}^r A_i\,\partial_j^{[i]}P,\qquad A_i\in\operatorname{Frac}(B).
\]

The coefficients may depend on \(n\), the isogeny level and its parameter. They are common to all VOAs tested at that charge. Rational coefficients allow arbitrary ordinary derivatives as well. The target is \(T(P)\in B\) and \(\operatorname{Tr}_\ell T(P)=nP\) for every actual \(P\). One vacuum stress insertion on the unmarked torus gives \(\theta P=(\theta j)P'\), \(\theta=q\,d/dq\). A change of projective connection adds a character multiple. The theorem applies whenever the resulting weight-zero formula factors through the displayed scalar jets. A separate marked field or a charge moment can give additional data.

## Sharp lower bound

**Theorem.** If \(d\nmid n\), then \(r\ge n\). In particular, when \(n\) is odd, every order \(r<n\) fails the four-sheeted trace test. This includes central charges with arbitrarily large \(n\).

By the [fixed-charge character-span theorem](virtual-character.md), \(j,\ldots,j^n,d_n\) are integral linear combinations of actual characters at this charge. Linearity extends both the integrality and the trace identity to those inputs. In particular \(d_nA_0\in B\) and \(\operatorname{Tr}_\ell A_0=n\) in characteristic zero.

Suppose \(r<n\). Over \(\operatorname{Frac}(B)\) the expression

\[
S(k)=j^{-k}T(j^k)=\sum_{i=0}^r\binom{k}{i}A_i j^{-i}
\]

is a polynomial in \(k\) of degree at most \(r\). Its \((r+1)\)-st finite difference vanishes. Therefore

\[
A_0=S(0)=\sum_{k=1}^{r+1}(-1)^{k-1}\binom{r+1}{k}j^{-k}T(j^k)\ \in B[1/j].
\]

We also have \(A_0\in B[1/p]\) from the virtual constant. The image of \(j(t)\) in the domain \(B/pB\) is nonzero for both covers. It follows that \(B[1/p]\cap B[1/j]=B\) inside \(\operatorname{Frac}(B)\), since multiplication by a power of \(j\) cannot clear a reduced denominator divisible by \(p\). This forces \(n=\operatorname{Tr}_\ell A_0\in(d,j)\), contradicting \(d\nmid n\).

At order \(n\), Taylor extraction gives \(P(0)=\sum_{i=0}^n(-j)^i\partial_j^{[i]}P(j)\). Substitution into the scalar reconstruction of the [trace-ideal calculation](trace-ideal.md) gives an order-\(n\) rational rule integral on precisely the expected single-prime domain \(d\mid nP(0)\). Thus the bound is sharp on that domain. This upper bound supplies no proof that an arbitrary physical character belongs to it. If \(d\mid n\), the order-zero expression \(nP/d\) works directly.

## Three lattice witnesses at charge 48

The first-order failure at charge 48 also has a proof using only three positive even unimodular lattice VOAs. Their characters are

\[
P_0=j^2,\qquad P_1=j^2-958j,\qquad P_2=(j-720)^2.
\]

Use \(E_8^6\), \(M_1\oplus E_8^2\) from the [rank-32 construction](virtual-character.md), and two Leech lattices. These three polynomials span \(\mathbb Q[j]_{\le2}\). Suppose \(T(P)=aP+bP'\) works on all three. Then \(a=T(1)\in B[1/p]\) and \(\operatorname{Tr}_\ell a=2\). Since \(P_0-P_1=958j\), \(2T(j)\in B\) at both primes (479 is a unit). Thus

\[
j^2a=2jT(j)-T(j^2)\in B.
\]

The same saturation argument gives \(a\in B\), while the trace ideal excludes the constant 2 at **both** levels. All three lattice VOAs satisfy Lin–Pei. What fails is the common first-order formula, even if its coefficients were allowed poles before testing.

## Tensor derivation

There is a related obstruction that does not posit a differential order. Suppose a marked prescription respects integer linear relations among characters **at fixed charge** and obeys the strict tensor law \(G(V\otimes W)=Z_WG(V)+Z_VG(W)\). After rationalization it is a derivation of the graded character algebra into \(\operatorname{Frac}(B)\), with module action given by forgetting the grading. Write \(x\) for the charge-\(24\) grading variable and \(y=xj\). The graded rational algebra is \(\mathbb Q[x,y]\) because every character gives a homogeneous polynomial, and \(x,y\) are generated rationally by \(xj,x(j-720)\). The module action sends \(x\mapsto1,\ y\mapsto j\).

If \(a=G(x)\) and \(b=G(y)-ja\), the product rule on \(x^{n-k}y^k\) forces

\[
G(x^nP(j))=naP(j)+bP'(j).
\]

The three-witness obstruction excludes this rule already at \(n=2\). Thus an additive prescription with strict tensor compatibility needs more input than the graded ordinary character. Additivity on all virtual character relations is a substantive hypothesis. Natural operations on actual VOAs may distinguish presentations or give compatible lifts only modulo the trace kernel. The [marked charge and component-stress constructions](marked-source.md) exhibit that distinction explicitly.
