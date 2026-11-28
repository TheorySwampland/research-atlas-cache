# A complete paired-frame chirality kernel

Date: 2026-11-28. This note evaluates a finite endpoint kernel on an
explicit open set of the actual paired-frame parameter space. It uses
the transported residual frame of [the forbidden transport](forbidden-transport.md),
not an independently chosen radiation source. The geometric nonvanishing
conditions below still have to be checked at the actual first crest.

The conclusion concerns the full positive residual Clifford half
\(P_+=P_{\mathbf1}+P_{\mathbf7}\). It is stronger than needed on the
middle fermion-number layer, where the same-energy and physical
conditions force \(P_+\psi=0\) if \(P_{\mathbf7}\psi=0\).
The remaining scalar coherence between the other two admitted layers
is treated in [the vector endpoint calculation](endpoint-fock-kernel.md).

## Actual domain and paired frame

Use the original bilinearly orthogonal five-flavor frame
\((F_0,F_1,F_2,F_3,W_0)\) and its common complex structure.
The coefficient vectors are generally complex in this frame.
They are recovered from the real seven-dimensional equation by the
fixed basis change already specified in the transport note.

Write the actual residual coefficient vectors as
\[
z=\binom{x}{a},\qquad w=\binom{y}{b},\qquad
x,y\in\mathbb C^4,\qquad w^tz=x^ty+ab=1.
\tag{C.1}
\]
The first four coordinates are the orbit-active flavors and the last
is the old non-charge spectator. Their CAR are
\[
b_A^+=\sum_{i=0}^4z_i c_{iA}^+,\qquad
b_A=\sum_{i=0}^4w_i c_{iA},\qquad
\{b_A,b_B^+\}=\delta_{AB},\quad A=1,\ldots,4.
\tag{C.2}
\]
Here \(+\) is an algebraic dual, not a Hermitian adjoint.
All four physical spinor indices are retained.

Let \(W=\mathbb C^4\) be the fundamental spinor of the physical
\(K=\operatorname{Spin}(5)\simeq\operatorname{Sp}(2)\).
The complete forty-generator module and the domain are
\[
\mathcal F_{40}=\Lambda(\mathbb C^5\otimes W),\qquad
\mathcal A=
\left[\mathcal I_{294}\widehat\otimes\Lambda W
                   \widehat\otimes\mathcal S_Q\right]^K .
\tag{C.3}
\]
The full leading-charge module \(\mathcal S_Q\), of dimension \(256\),
remains in (C.3). Its \(K\)-character is \(W_5^2\), where
\(W_5=3\mathbf1+\mathbf5+2\mathbf4\).
Its first highest-weight coordinate is therefore at most two.

The source \(\mathcal I_{294}\) is the determinant isotypic of
\(\operatorname O(4)\) in the first four flavors. In particular,
\[
\mathfrak{so}(4)\psi=0,\qquad \Gamma_i\psi=-\psi
\quad(i=0,1,2,3).
\tag{C.4}
\]
These are properties of the complete actual orbit source, established
in [the finite Fock reduction](crest-observation-kernel.md), (O.8)--(O.18).
They hold with every fifth-flavor and charge coefficient retained.

## Kernel theorem

Suppose that the actual paired coefficients satisfy
\[
\boxed{a\ne0,\quad b\ne0,\quad x\ne0,\quad y\ne0.}
\tag{C.5}
\]
No nonisotropy, collinearity, reality, or positive Gram assumption is
made on \(x,y\). Then
\[
\boxed{\ker\!\left(P_+(Z)\big|_{\mathcal A}\right)=\{0\}.}
\tag{C.6}
\]
This holds before selecting the internal energy or imposing the
finite Weyl and color-conjugation restrictions. Those restrictions
inherit the injectivity.

The proof evaluates the actual common kernel; it does not infer a
spinor conclusion from the dimension of a generator span.

## Reflection and its exact spin action

The coefficient involution belonging to the transported Clifford
volume is
\[
r=I_5-2zw^t,\qquad r^2=I_5,\qquad \det r=-1.
\tag{C.7}
\]
On \(\mathcal F_{40}\), it is exactly
\(\Gamma_Z=(-1)^{N_b}\). One way to fix the phase is to
conjugate the original \(\Gamma_0\) by the same Clifford
transport. In the Fock realization the lift of a flavor matrix
has the determinant vacuum factor \((\det r)^{-2}=1\), since
there are four physical spinor modes per flavor. Thus there is
no extra minus sign hidden in identifying (C.7) with
\(\Gamma_Z\).

If \(P_+(Z)\psi=0\), then \(\Gamma_Z\psi=-\psi\).
Together with (C.4), this implies that the Lie algebra
\[
\mathfrak h=\operatorname{Lie}
 \langle\mathfrak{so}(4),\,r\mathfrak{so}(4)r\rangle
\subset\mathfrak{sl}(5,\mathbb C)
\tag{C.8}
\]
annihilates \(\psi\). The charge module is untouched.
We now determine this Lie algebra explicitly.

## The two possible Lie algebras

Embed \(A\in\mathfrak{so}(4)\) in the upper-left block, and put
\(c_A=y^tAx\). The two off-diagonal blocks of \(rAr\), written
as a pair of columns, are
\[
u_A=-2b(Ax-2x c_A),\qquad
v_A=2a(Ay+2y c_A).
\tag{C.9}
\]
They belong to \(\mathfrak h\) separately from its diagonal blocks.
To justify this extraction, use the adjoint \(\mathfrak{so}(4)\)
Casimir. In the standard normalization its values on the two
off-diagonal vector copies, the adjoint block, the symmetric
traceless block, and the scalar blocks are respectively
\(3,4,8,0\). The polynomial
\[
\frac{C(C-4)(C-8)}{15}
\tag{C.10}
\]
therefore extracts precisely the off-diagonal module.
\(\mathfrak h\) is stable under each adjoint action, so this
polynomial preserves \(\mathfrak h\).

Neither projection of the module generated by (C.9) is zero.
For example, \(u_A=0\) for every \(A\) would force every
\(Ax\) to lie on the line through \(x\). For a nonzero
\(v\in\mathbb C^4\), however,
\[
\{Av:A^t=-A\}=v^\perp,\qquad \dim v^\perp=3.
\tag{C.11}
\]
For any \(t\perp v\), choose \(s\) with \(s^tv=1\);
then \((ts^t-st^t)v=t\). This also proves (C.11) for
isotropic \(v\).

The vector representation of \(\mathfrak{so}(4)\) is irreducible.
A proper submodule of its two copies that projects nontrivially
onto both must therefore be a graph \(v_A=t u_A\).
By (C.9), that would give
\[
A(ay+tbx)+2c_A(ay-tbx)=0
\quad\hbox{for every }A\in\mathfrak{so}(4).
\tag{C.12}
\]
If \(ay+tbx\ne0\), its image under all \(A\) has dimension
three by (C.11), whereas (C.12) confines it to one line.
Hence \(ay+tbx=0\).

If \(x,y\) are linearly independent, this is impossible.
The off-diagonal module is consequently all of
\(\mathbb C^4\oplus\mathbb C^4\). Its root matrices
\(E_{i5},E_{5i}\), and their brackets, generate
\[
\boxed{\mathfrak h=\mathfrak{sl}(5,\mathbb C)
       \quad\text{when }x,y\text{ are independent}.}
\tag{C.13}
\]

If instead \(y=kx\), then \(k\ne0\), \(c_A=0\), and
\[
v_A=-\frac{ak}{b}u_A.
\]
This is the off-diagonal vector module of the nondegenerate
orthogonal form
\[
Q=\operatorname{diag}(I_4,b/(ak)).
\tag{C.14}
\]
The actual reflection \(r\) preserves \(Q\):
\(w=kQz\) and \(w^tz=1\) make (C.7) its normalized
orthogonal reflection. Thus \(\mathfrak h\subset\mathfrak{so}(Q)\).
The old six generators and the full four-dimensional
off-diagonal module give the opposite inclusion, proving
\[
\boxed{\mathfrak h=\mathfrak{so}(Q)\simeq\mathfrak{so}(5,\mathbb C)
       \quad\text{when }y=kx.}
\tag{C.15}
\]
The conclusion remains valid if \(x\) is isotropic for the
old four-dimensional form. It is the full five-dimensional
form \(Q\) and the normalization \(w^tz=1\) that are used.

## Physical kernel in each case

In case (C.15), a constant complex rescaling of the fifth flavor
identifies \(Q\) with the standard form while commuting with
physical \(K\). It fixes the first four flavor volumes.
The negative-volume flavor-\(\mathfrak{so}(5)\) invariant is
therefore exactly the complete \(672\)-dimensional module already
computed in [the physical five-flavor calculation](shape-kernel-representation.md).
Every \(K\)-constituent has first highest-weight coordinate \(5/2\).
It cannot pair to a \(K\)-singlet with the complete
\(\mathcal S_Q\), whose first coordinate is at most two.

In case (C.13), exterior Cauchy gives
\[
\Lambda(\mathbb C^5\otimes W)
=\bigoplus_{\lambda\subset4^5}
 S_\lambda(\mathbb C^5)\otimes S_{\lambda^t}(W).
\tag{C.16}
\]
The only \(\mathfrak{sl}(5)\) invariants have
\(\lambda=(k^5)\), \(0\le k\le4\), and are the determinant
powers on the flavor side. The original \(\Gamma_0\) acts on
them by \((-1)^k\). Equation (C.4) keeps only \(k=1,3\).
Their remaining modules are
\[
S_{(5)}W\ \oplus\ S_{(5,5,5)}W.
\tag{C.17}
\]
The latter is \(\operatorname{Sym}^5W^*\) up to a determinant
power, which is trivial on \(K=\operatorname{Sp}(2)\).
Both are the irreducible \(K\)-type with highest weight
\((5/2,5/2)\). Once again, the full charge module cannot
form a singlet. Both possibilities for \(\mathfrak h\)
therefore force \(\psi=0\), proving (C.6).

## Exact use and remaining gate

The same-energy audit in
[the endpoint energy kernel](endpoint-energy-kernel.md)
shows that the physical source has only the active layers
\(p=1,2,3\). For each fixed charge occupation, the fifth
occupation is fixed. The vacuum/top equation in \(P_7=0\)
can then pair \(p=1\) only with \(p=3\); the middle \(p=2\)
has no physical partner and must satisfy \(P_+\psi_2=0\).
Thus (C.5) already excludes that complete middle layer,
including all its coherent physical coefficients.

This is a paid kernel result for the actual coefficient map
whenever its four stated endpoint quantities are nonzero.
It does not prove that the actual crest satisfies (C.5).
The pure-breathing line has \(a=b=0\), and a nonzero
near-well anisotropy jet does not exclude a later zero.
Neither (C.6) nor the subsequent vector criterion is an
all-channel outgoing theorem. Exact reconstruction of the
same BFSS field and the complete coherent channel match
remain required.
