# Free scalar crossing benchmark

This note is an independent derivation for the parent attempt. It does not assert a new classification theorem or any construction of the Ising scaling limit.

## Model and normalization

Take the unitary free real scalar in three dimensions, with

\[
\langle\phi(x)\phi(y)\rangle=|x-y|^{-1},\qquad
\epsilon=\frac{: \phi^2 :}{\sqrt2},\qquad
\Delta_\phi=\frac12,\quad\Delta_\epsilon=1.
\]

For an antipodal configuration \(i=(r_i,n_i)\), \(0<r_i<1\), \(|n_i|=1\), define radial states

\[
v_\phi(i)=2r_i\phi(r_i n_i)\phi(-r_i n_i)\Omega-\Omega,
\]

\[
v_\epsilon(i)=4r_i^2\epsilon(r_i n_i)\epsilon(-r_i n_i)\Omega-\Omega.
\]

The radial reflection is inversion in the unit sphere. The one-particle overlap is

\[
W(x,y)=\bigl(1-2x\cdot y+|x|^2|y|^2\bigr)^{-1/2}.
\]

Wick normal ordering here removes the flat-vacuum contractions. Applied to the radial vacuum, a completely normal-ordered product of \(k\) free fields is a pure \(k\)-particle vector. Particle number is preserved by the free conformal representation.

## Exact mixed Gram decomposition

Wick multiplication gives

\[
\epsilon(x)\epsilon(y)
=\frac12:\phi(x)^2\phi(y)^2:
+2C(x,y):\phi(x)\phi(y):+C(x,y)^2,
\quad C(x,y)=|x-y|^{-1}.
\]

Consequently

\[
v_\epsilon(i)=2v_\phi(i)+w_4(i),\qquad
w_4(i)=2r_i^2:\phi(r_i n_i)^2\phi(-r_i n_i)^2:\Omega.
\]

The vectors \(v_\phi(i)\) and \(w_4(j)\) are orthogonal for every pair of configurations, not just for \(i=j\). Thus for any finite configuration set,

\[
K=\begin{pmatrix}A&2A\\2A&4A+B\end{pmatrix},\qquad
A_{ij}=\langle v_\phi(i),v_\phi(j)\rangle,\quad
B_{ij}=\langle w_4(i),w_4(j)\rangle,
\]

with \(A,B\succeq0\). The species change \((v_\phi,v_\epsilon)\mapsto(v_\phi,v_\epsilon-2v_\phi)\) diagonalizes the particle-sector Gram form to \(A\oplus B\). This is a congruence, not an orthogonal change of a preselected Euclidean species metric.

The same identity holds in a generalized free scalar theory of any allowed dimension \(\Delta\), with \(C(x,y)=|x-y|^{-2\Delta}\), \(\epsilon=: \phi^2 :/\sqrt2\), and the analogous pair normalization. Thus this identity by itself does not isolate the ordinary free scalar.

## Noncollinear closed form

Put \(q=r_i r_j\), \(c=n_i\cdot n_j\), and

\[
s=\frac{4q}{1+q^2-2qc},\qquad
t=\frac{4q}{1+q^2+2qc}.
\]

Then exactly

\[
A(q,c)=s+t,\qquad B(q,c)=s^2+t^2+4st.
\]

For the ordering \((n_i/r_i,-n_i/r_i,r_j n_j,-r_j n_j)\),

\[
u=\frac{16q^2}{(1+q^2-2qc)^2},\qquad
v=\left(\frac{1+q^2+2qc}{1+q^2-2qc}\right)^2,
\]

so \(s=\sqrt u\), \(t=\sqrt{u/v}\). The reduced correlators in the identical-pair channel are

\[
\mathcal G_{\phi\phi\phi\phi}=1+s+t,
\]

\[
\mathcal G_{\phi\phi\epsilon\epsilon}=1+2s+2t,
\]

\[
\mathcal G_{\epsilon\epsilon\epsilon\epsilon}
=1+s^2+t^2+4(s+t+st).
\]

They are best verified by the original coordinate Wick expressions, so that crossed external-dimension prefactors are not accidentally omitted:

\[
\langle\phi_1\phi_2\epsilon_3\epsilon_4\rangle
=C_{12}C_{34}^2+2C_{13}C_{24}C_{34}+2C_{14}C_{23}C_{34},
\]

\[
\langle\epsilon_1\epsilon_2\epsilon_3\epsilon_4\rangle
=C_{12}^2C_{34}^2+C_{13}^2C_{24}^2+C_{14}^2C_{23}^2
+4(C_{12}C_{23}C_{34}C_{14}+C_{12}C_{24}C_{34}C_{13}
+C_{13}C_{23}C_{24}C_{14}).
\]

The corresponding generalized-free formula replaces \(s,t\) by \(u^\Delta,(u/v)^\Delta\).

For the alternate ordering \(\phi\epsilon\phi\epsilon\), use the conventional scalar prefactor

\[
H_{1234}=(x_{12}^2)^{-(\Delta_1+\Delta_2)/2}
(x_{34}^2)^{-(\Delta_3+\Delta_4)/2}
\left(\frac{x_{24}^2}{x_{14}^2}\right)^{(\Delta_1-\Delta_2)/2}
\left(\frac{x_{14}^2}{x_{13}^2}\right)^{(\Delta_3-\Delta_4)/2},
\quad \langle O_1O_2O_3O_4\rangle=H_{1234}\mathcal G_{1234}.
\]

The fourth reduced correlator is then

\[
\mathcal G_{\phi\epsilon\phi\epsilon}(u,v)
=u^{3/4}+2u^{1/4}+2u^{3/4}v^{-1/2}.
\]

The mixed crossing test, including its required dimension prefactor, is

\[
u^{3/4}\mathcal G_{\phi\epsilon\phi\epsilon}(1/u,v/u)
=\mathcal G_{\phi\phi\epsilon\epsilon}(u,v).
\]

For a generalized free scalar of dimension \(\delta\), replace the alternate correlator by
\(u^{3\delta/2}+2u^{\delta/2}+2u^{3\delta/2}v^{-\delta}\), and replace the crossing prefactor by \(u^{3\delta/2}\). The formula follows from
\(\langle\phi_1\epsilon_2\phi_3\epsilon_4\rangle=C_{13}C_{24}^2+2C_{12}C_{24}C_{34}+2C_{14}C_{24}C_{23}\).

## Primary resolution at the first spin-two energy

Expand with the Legendre convention \(P_j(1)=1\):

\[
A(q,c)=8q+q^3\left(\frac83P_0(c)+\frac{64}3P_2(c)\right)+O(q^5),
\]

\[
B(q,c)=96q^2+q^4\left(\frac{64}3P_0(c)+\frac{1280}3P_2(c)\right)+O(q^6).
\]

Here \(q^E P_j(c)\) resolves cylinder energy \(E\) and rotation spin \(j\), but not conformal primaries. Already in the free theory, \(E=3,j=2\) contains both the stress primary and a level-two descendant of \(\epsilon\).

Let \(a_\ell^\dagger(n)\) denote one-particle creation operators normalized by
\(\langle\Omega,a_\ell(n)a_\ell^\dagger(m)\Omega\rangle=P_\ell(n\cdot m)\). In the state monomials below, suppress the daggers and the final vacuum; for example, \(a_0a_2(n)\) denotes \(a_0^\dagger a_2^\dagger(n)\Omega\), not a product of annihilation operators. At \(E=3,j=2\) use

\[
X=a_0a_2(n),\qquad Y=(a_1(n)^2)_{j=2},
\]

with Gram coefficients \(\|X\|^2=1\), \(\|Y\|^2=4/3\), \(\langle X,Y\rangle=0\). The scalar descendant is proportional to \(d=2X+Y\); the stress primary is proportional to \(t_2=2X-3Y\). They are orthogonal. The pair probe at this level is

\[
2r^3(2X-Y)=r^3 d+r^3t_2.
\]

Hence the total coefficient \(64/3\) splits exactly as

\[
\underbrace{\frac{16}3}_{\epsilon\text{ descendant}}
+\underbrace{16}_{T\text{ primary}}.
\]

The primary stress residue in the mixed species matrix is therefore

\[
M_T=16\begin{pmatrix}1&2\\2&4\end{pmatrix}.
\]

These numerical factors refer to the explicitly normalized radial pair states and to Legendre harmonics. They are not OPE coefficients in an unspecified conformal-block normalization.

For the quadratic Casimir convention
\(C_2(\Delta,\ell)=\Delta(\Delta-3)+\ell(\ell+1)\), the scalar family has \(C_2=-2\), while the stress family has \(C_2=6\). Therefore, restricted to this energy and spin,

\[
P_T=\frac{C_2+2}{8}=1-\frac Q8,
\quad Q=D(D-3)+J^2-C_2=\sum_\mu K_\mu^\dagger K_\mu.
\]

The filter is only claimed to be a projector on the indicated two-dimensional multiplicity space. Globally it is a polynomial, not a bounded projector.

## First quadrilinear spin-two primary

The four-particle sector begins with \(:\phi^4:\) at \(\Delta=2\). At \(E=4,j=2\), its multiplicity space has basis

\[
X_4=a_0^3a_2(n),\qquad Y_4=a_0^2(a_1(n)^2)_{j=2},
\]

with Gram coefficients \(\|X_4\|^2=6\), \(\|Y_4\|^2=8/3\). There are only these two possibilities: one one-particle \(\ell=2\) excitation or two \(\ell=1\) excitations. The scalar descendant and its orthogonal primary are

\[
d_4=2X_4+3Y_4,\qquad t_4=2X_4-3Y_4,
\quad \|d_4\|^2=\|t_4\|^2=48.
\]

The only lower four-particle state to which \(K_\mu\) can map a spin-two state is the spin-one descendant of \(:\phi^4:\). Orthogonality to that descendant image proves that \(t_4\) is primary. This is the unique four-particle spin-two primary at this lowest energy. In local operator notation it is proportional to the completely normal-ordered \(:\phi^2T_{\mu\nu}:\).

The probe component is

\[
w_4\big|_{E=4,j=2}=4r^4(2X_4-Y_4)
=\frac43r^4d_4+\frac83r^4t_4.
\]

Thus

\[
\frac{1280}3
=\underbrace{\frac{256}3}_{:\phi^4:\text{ descendant}}
+\underbrace{\frac{1024}3}_{\Delta=4\text{ spin-two primary}}.
\]

The primary matrix residue is

\[
M_{4,2}=\frac{1024}3\begin{pmatrix}0&0\\0&1\end{pmatrix}.
\]

At this level in the four-particle sector, the scalar Casimir is again \(-2\), whereas the primary Casimir is \(10\), giving the restricted projector

\[
P_{4,2}=\frac{C_2+2}{12}=1-\frac Q{12}.
\]

This is not a projector on the entire \(E=4,j=2\) Hilbert space. Two-particle descendants may also exist there but have zero overlap with these antipodal pair probes; the equation is restricted to the specified four-particle multiplicity space.

The ordinary free scalar has no two-particle spin-two primary other than \(T\). Its \(\phi\times\phi\) primaries are the scalar \(:\phi^2:\) and the conserved even-spin currents. The interval \((3,4)\) is therefore empty in the spin-two primary spectrum seen by either pair probe. This is a calibration fact, not an Ising gap theorem.

The channel restriction matters. The full free theory has the odd primary
\(:\phi T_{\mu\nu}:\) at dimension \(7/2\), visible in
\(\phi\times\epsilon\). Indeed, in the three-particle spin-two space,
\(X_3=a_0^2a_2\) and \(Y_3=a_0(a_1^2)_{j=2}\) have Gram coefficients
\(2\) and \(4/3\). The scalar \(:\phi^3:\) descendant is proportional
to \(X_3+Y_3\); \(2X_3-3Y_3\) is orthogonal to it, has norm squared
\(20\), and is primary. Consequently no gap of the full free CFT is
being inferred from the even pair-probe kernel.

## A nonzero control at exactly seven halves

A stronger calibration than an empty interval is a generalized free scalar with \(\Delta_\phi=\delta=3/4\). Its ordinary scalar crossing equations and radial reflection positivity hold, but no local stress tensor is presumed. The bilinear spin-two primary has dimension \(2\delta+2=7/2\). It is degenerate in energy and rotation spin with a level-two descendant of \(\epsilon\), so this control tests primary resolution as well as nonzero detection.

For a general \(\delta\ge1/2\), the spin-two norms in the level-two one-particle expansion are

\[
\|X\|^2=\frac{4\delta(\delta+1)}3,
\qquad \|Y\|^2=\frac{16\delta^2}3,
\quad X=a_0a_{2,j=2},\quad Y=(a_1^2)_{j=2}.
\]

The descendant is \(d=2X+Y\), while the orthogonal primary is proportional to
\(t_\delta=2\delta X-(\delta+1)Y\). The pair component is
\(2^{2\delta}r^{2\delta+2}(2X-Y)\). Its exact descendant and primary Gram coefficients are

\[
b_{\mathrm{desc}}(\delta)
=4^{2\delta}\frac{16\delta}{3(2\delta+1)},
\qquad
b_{\mathrm{prim}}(\delta)
=4^{2\delta}\frac{64\delta^2(\delta+1)}{3(2\delta+1)}.
\]

At \(\delta=3/4\),

\[
b_{\mathrm{desc}}=\frac{64}5,
\qquad b_{\mathrm{prim}}=\frac{336}5,
\qquad b_{\mathrm{total}}=80.
\]

Thus the detector must return the strictly positive target residue

\[
M_{7/2,2}^{\mathrm{GFF}}
=\frac{336}5\begin{pmatrix}1&2\\2&4\end{pmatrix}.
\]

The Casimir eigenvalues are \(-9/4\) for the scalar family and \(31/4\) for the spin-two primary, so

\[
P_{7/2,2}=\frac{C_2+9/4}{10}=1-\frac Q{10}
\]

on this two-particle energy/spin multiplicity space. In the general formula their Casimir separation is \(4(2\delta+1)\). A detector that returns zero for this control has inadvertently encoded the desired gap or discarded the primary along with the descendant.

## What the tensor test distinguishes

For one fixed configuration, \(A>0\) and \(B>0\). The full mixed Gram matrix has determinant \(AB>0\), despite the exact rank-one stress residue. In particular, \((-2,1)\) is a null direction for every bilinear conformal-family residue, while

\[
\|v_\epsilon-2v_\phi\|^2=B>0
\]

in the full Hilbert space. This prevents confusing a channel-sector null with an operator identity.

At equal configurations, \(q=r^2,c=1\), the normalized overlap is

\[
\chi(r)=\frac{\langle v_\phi,v_\epsilon\rangle}
{\|v_\phi\|\,\|v_\epsilon\|}
=\frac{2\sqrt A}{\sqrt{4A+B}}.
\]

As \(r\to0\), \(A=8r^2+O(r^6)\), \(B=96r^4+O(r^8)\), and

\[
1-\chi(r)=\frac32r^2+O(r^4).
\]

Thus arbitrarily small normalized Gram eigenvalues can be generated by moving the probes deeper into the radial OPE regime even in a fixed free theory with no new null operator. A proposed rigidity diagnostic must hold its probe normalization and geometry fixed or explicitly remove this kinematic effect.

After a species Euclidean metric has been fixed, a probe map \(V:\mathbb C^2\to\mathcal H\) has singular values squared equal to the two Gram eigenvalues. For independent copies, Gram matrices tensor-multiply, so \(\operatorname{Tr}(K^\alpha)\) is multiplicative. But arbitrary invertible species changes alter these values while preserving rank. This benchmark therefore separates an amplitude-sensitive Hilbert/Schatten construction from an algebraic tensor invariant under general linear maps.

## Minimal verification target

1. Reconstruct the four reduced correlators by an independent Wick-pairing enumerator; retain full external prefactors in the mixed crossing test.
2. On several noncollinear configurations, compare their radial-reflection Gram matrix with \(\bigl(\begin{smallmatrix}A&2A\\2A&4A+B\end{smallmatrix}\bigr)\), and check \(A,B\succeq0\).
3. Check the four exact spectral coefficients \(16/3,16,256/3,1024/3\) by Fock inner products rather than fitting a small numerical eigenvalue.
4. Include a generalized-free control. The same species decomposition persists, but for \(\Delta_\phi>1/2\) a bilinear spin-two primary occurs at \(2\Delta_\phi+2\); at \(\Delta_\phi=3/4\) it lies exactly at \(7/2\). This avoids building an intended missing branch into the diagnostic.

