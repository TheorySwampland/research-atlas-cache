# Physical exclusion from five transported Clifford flavors

Date: 2026-11-28. This note proves the exact representation-theoretic
exclusion needed after an actual transported residual-line curve
generates five quaternionic flavors. The Clifford invariant space
is computed completely by an eight-term Weyl calculation. A separate
geometric lemma identifies when a full-span curve supplies the
required real flavor rotations. No numerical rank test or assumed
Howe decomposition is used.

The dynamical input must be the actual first transport, including its
Berry, Cartan, and moving-projector terms. The exact Clifford
description is in [the band transport note](dark-band-transport.md).
This note does not replace the proof that a specified physical curve
has the stated span.

## Exact five-flavor invariant

Let \(K=\operatorname{Spin}(5)\) be the physical stabilizer of the
four-dimensional position-velocity plane. Its real eight-dimensional
spinor is of quaternionic type. Suppose an actual transported
residual plane lies in a fixed forty-dimensional generator space
\[
\mathcal V\cong\mathbb R^5\otimes\mathbb R^8,
\]
and the generated transport constraints contain the real
\(\operatorname{SO}(5)\) acting on the first factor, with the
initial residual plane equal to one coordinate flavor.
The two appearances of \(\operatorname{Spin}(5)\) below are different:
the flavor group acts on \(\mathbb R^5\), while the physical \(K\)
acts on the eight-dimensional generator index.

The complex Clifford spin module of \(\mathcal V\) has dimension
\(2^{20}\). Under a flavor torus with vector weights
\(x,x^{-1},y,y^{-1},1\), its character is
\[
\chi_{\mathcal S_{40}}(x,y)
=16(x^{1/2}+x^{-1/2})^8
       (y^{1/2}+y^{-1/2})^8.
\tag{S.1}
\]
The factor 16 is the spin module of the eight fixed Majorana
directions. Define
\[
a_j=\binom8{4+j},\qquad
a_0=70,\quad a_1=56,\quad a_2=28,\quad a_3=8,
\qquad a_{-j}=a_j.
\]
For the flavor root system \(B_2\), \(\rho=(3/2,1/2)\).
The signed Weyl shifts \(\rho-w\rho\), with signs, are
\[
(0,0)_+,\ (0,1)_-,\ (3,0)_-,\ (3,1)_+,\quad
(1,-1)_-,\ (1,2)_+,\ (2,-1)_+,\ (2,2)_-.
\]
Weyl integration of (S.1) therefore gives exactly
\[
\begin{aligned}
\dim\mathcal S_{40}^{\operatorname{Spin}(5)_{\rm flavor}}
&=16\,[a_0^2-a_0a_1-a_0a_3+a_1a_3
       -a_1^2+2a_1a_2-a_2^2]\\
&=16\,[4900-3920-560+448-3136+3136-784]\\
&=\boxed{1344}.
\end{aligned}
\tag{S.2}
\]

Let \(\Gamma_r\) be the product of the eight Majorana generators
in flavor \(r\), oriented as in the actual residual projection.
The spin lift of a flavor \(\pi\) rotation in the \(r,s\) plane
is \(\Gamma_r\Gamma_s\). It acts as the identity on flavor
invariants. Thus all five \(\Gamma_r\) agree there, and
\[
\Pi_{\rm active}=\Gamma_1\Gamma_2\Gamma_3\Gamma_4\Gamma_5
=\Gamma_1
\quad\hbox{on flavor invariants}.
\tag{S.3}
\]
The full supercharacter under the flavor group is zero: the
eight fixed Majorana directions have equal even and odd dimensions.
Consequently the two residual chiralities each contain
\[
\boxed{672}
\tag{S.4}
\]
flavor invariants.

This determines the invariant representation completely.
The auxiliary \(\operatorname{Spin}(8)\) rotates the generator
index and commutes with flavor rotations. Choose the same four
isotropic annihilators in each of the five flavors. The common
Fock vacuum is killed by every flavor generator
\(\sum_A q_{r,A}q_{s,A}\). Choosing its two possible index
chiralities gives auxiliary highest weights
\[
(5/2,5/2,5/2,5/2),\qquad
(5/2,5/2,5/2,-5/2).
\tag{S.5}
\]
By triality each corresponding irreducible representation is
the harmonic symmetric fifth power of an eight-dimensional
half-spinor; its dimension is
\[
\binom{12}{7}-\binom{10}{7}=792-120=672.
\]
It exhausts the chirality in (S.4). In particular the negative
residual invariant space is exactly the second representation
in (S.5), with chirality convention fixed by the actual
projector. No extra flavor-invariant summand remains.

## Physical stabilizer restriction

The physical \(K\) embedding is the restriction of the actual
residual-spinor embedding. The negative module in (S.5)
restricts first to the unique \(\operatorname{Spin}(7)\)
type
\((5/2,5/2,5/2)\). Interlacing through
\(\operatorname{Spin}(6)\) then gives the exact physical
\(\operatorname{Spin}(5)\) restriction
\[
\boxed{
\mathbf{672}|_K
=2V_{(5/2,1/2)}
 \oplus4V_{(5/2,3/2)}
 \oplus6V_{(5/2,5/2)}.
}
\tag{S.6}
\]
Indeed the intermediate weights are
\((5/2,5/2,t)\), with
\(t=-5/2,-3/2,-1/2,1/2,3/2,5/2\).
A final weight \((5/2,b)\) occurs once for each
\(|t|\le b\), giving multiplicity \(2b+1\).
The three dimensions are respectively \(40,64,56\),
and \(2\cdot40+4\cdot64+6\cdot56=672\).

The complete original module has 56 generators. The remaining
sixteen-generator Clifford spectator has \(K\)-character
\[
U_K^2,\qquad
U_K=(3\mathbf1+\mathbf5)_{\rm even}
       +(2\mathbf4)_{\rm odd}.
\tag{S.7}
\]
Every irreducible constituent of \(U_K\) has first highest
coordinate at most one, and every constituent of \(U_K^2\)
has first highest coordinate at most two. Each constituent
in (S.6) has first coordinate \(5/2\). Since a singlet in
the tensor product would require a dual matching
irreducible type, it follows that
\[
\boxed{
\bigl(\mathbf{672}\otimes U_K^2\bigr)^K=0.
}
\tag{S.8}
\]
This excludes even and odd total parity together; a subsequent
physical parity or Weyl projection cannot restore a singlet.
The complete Cartan and leading-charge spectator is retained.

Any orthogonal change of the five quaternionic multiplicities
belongs to the commutant \(\operatorname{Sp}(5)\) of physical
\(K\). It conjugates the Clifford action without altering
(S.6)--(S.8). Thus the argument applies to an anchored
standard real flavor subgroup after an actual
\(\operatorname{Sp}(5)\) change of frame.

## From the actual line curve to real flavor rotations

Here is the precise geometric criterion needed to apply (S.8).
Let \(\ell(t)\subset\mathbb H^5\) be a continuous smooth
curve of quaternionic lines, based at \(\ell_0\), whose
quaternionic span on every sufficiently small interval is
all of \(\mathbb H^5\). These are the pulled-back residual
eight-planes of the actual transport. Set
\[
s_t=I-2P_{\ell(t)}.
\]
The associated residual chirality \(\Gamma_{\ell(t)}\)
is the spin lift of \(s_t\), with its sign continuously
fixed by \(\Gamma_{\ell_0}\).

If a spinor lies in the negative residual space for every
\(t\), the products
\(\Gamma_{\ell(t)}\Gamma_{\ell_0}\) fix it. Let \(G\)
be the closed connected group generated by these
near-identity products at the fundamental
\(\operatorname{Sp}(5)\) level. The involution
\(\vartheta=\operatorname{Ad}_{s_0}\) preserves \(G\),
since
\[
\vartheta(s_ts_0)=(s_ts_0)^{-1}.
\tag{S.9}
\]
The Lie algebra therefore has the corresponding Cartan
decomposition. Its tangent \(\mathfrak g\cap\mathfrak p\)
is a Lie triple system. The compact orbit
\[
N=G\ell_0\subset\mathbb H P^4
\]
is connected and totally geodesic.

Locally, the principal logarithm of \(s_ts_0\) belongs
to \(\mathfrak g\cap\mathfrak p\); its half exponential
takes \(\ell_0\) to \(\ell(t)\). Hence the local curve
is contained in \(N\).

The needed classification is the primary theorem of
J. A. Wolf, *Elliptic spaces in Grassmann manifolds*
(1963), Lemma 1 on page 449 and Theorem 1 on page 451.
The theorem classifies compact connected totally
geodesic submanifolds of quaternionic projective space
up to a connected ambient isometry. Its sphere case
is contained in a quaternionic projective line.
The remaining cases are standard real, complex,
or quaternionic projective subspaces.

The full quaternionic span excludes the sphere case
and every projective dimension below four.
Consequently \(N\) is conjugate under
\(\operatorname{Sp}(5)\) to
\[
\mathbb R P^4,\qquad\mathbb C P^4,
\qquad\hbox{or}\qquad\mathbb H P^4.
\tag{S.10}
\]
The conjugacy can be chosen to send \(\ell_0\) to the
first coordinate line. Each space in (S.10) contains
the standard real projective subspace through that
line. Its tangent transvections generate
\(\mathfrak{so}(5)\), and these transvections belong
to \(\mathfrak g\). Thus the group fixing the
candidate spinor contains precisely the anchored
real flavor rotations required in (S.1)--(S.8).

It follows that an actual curve with this full span
has no nonzero physical \(K\)-singlet that stays
inside the compulsory residual dark space under
first transport. This conclusion concerns the
common transported kernel on that curve. It does
not prove that the matched core amplitude reaches
the curve, control its higher-order continuation,
or determine all physical outgoing channels.

Source: [Wolf's original paper](https://math.berkeley.edu/~jawolf/publications.pdf/paper_015.pdf).
