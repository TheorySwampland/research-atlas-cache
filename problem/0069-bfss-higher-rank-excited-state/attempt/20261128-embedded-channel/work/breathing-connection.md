# Breathing connection

Date: 2026-11-28. This note proves a nonvanishing result for the
actual, analytically normalized anisotropic response in
[breathing response](breathing-response.md). It uses that same
Jacobi variation and complete charge-free four-state equation;
no freely chosen source or homogeneous well datum is substituted.

## Statement

Keep the ordered normalization \(a<0\) and
\(\lim_{\lambda\downarrow0}(-2\lambda a)=1\). In the notation
of (B.20)--(B.24), let
\[
 W'=(J_4-\alpha I)W+F e_1,\qquad y=W_2,\qquad F>0.
\tag{N.1}
\]
The actual boundary condition is the analytic well germ, including
the signed leading vector (B.24). There are well-defined real
corner coefficients
\[
 C_0=\lim_{\lambda\downarrow0}y,\qquad
 C_1=\lim_{\lambda\downarrow0}\frac{y-C_0}{\lambda},
 \qquad
 d_i=\lim_{\lambda\downarrow0}\frac{W_i}{\sqrt\lambda}
 \quad(i=1,4).
\tag{N.2}
\]
They satisfy
\[
 \boxed{(C_0,C_1)\ne(0,0).}
\tag{N.3}
\]
More precisely,
\[
 \boxed{C_0=0\quad\Longrightarrow\quad
           C_1>0,\quad d_1>0,\quad d_4<0.}
\tag{N.4}
\]
This determines a nonzero actual outer response coefficient.
It does not yet identify the full fixed-ratio crest observation:
the two side coefficients \(d_1,d_4\), their angular propagation,
and their coherent contribution must still be retained there.

## Corner equation

The actual Jacobi equation has the convergent corner expansion
\[
 a=-\frac1{2\lambda}
       \left(1-\frac32\lambda^2+\frac56\lambda^3
                         +c_4\lambda^4+O(\lambda^5)\right).
\tag{N.5}
\]
Here \(c_4\) is the remaining global Jacobi connection coefficient;
it is not set to zero. To check both the coefficients and absence
of a resonant logarithm, substitute
\(a=-(2\lambda)^{-1}\sum_{n\ge0}c_n\lambda^n\), \(c_0=1\),
into the exact equation. The recurrence is
\[
 n(n-4)c_n-3(n-3)(n-4)c_{n-2}
       +(2n^2-17n+71/2)c_{n-3}=0,
\tag{N.6}
\]
with negative-index coefficients zero. It gives
\(c_1=0,c_2=-3/2,c_3=5/6\); the \(n=4\) compatibility
condition is identically satisfied. Thus the smaller indicial
solution has no logarithm and \(c_4\) parametrizes the other
solution. The recurrence, with quadratic denominators after
\(n=4\), gives the usual convergent power series for this regular
singular equation.

Use \(h=-\omega f/\lambda\),
\(f=1-\frac32\lambda^2+\lambda^3+O(\lambda^4)\). The exact
scalar source in (B.21), together with (N.5), gives
\[
 a'-Ra=\frac\omega4+O(\lambda),\qquad
 \frac Fh=-k\sqrt\lambda+O(\lambda^{3/2}),\qquad
 k=\frac{9\sqrt2}{32}>0.
\tag{N.7}
\]
In particular the sign of the corner particular solution is fixed
by the actual shape equation.

In the variable \(\lambda\), (N.1) is
\[
 \frac{dW}{d\lambda}=\frac{J_4-\alpha I}{h}W+\frac Fh e_1.
\tag{N.8}
\]
Its singular matrix is
\[
 \frac1\lambda A_0,\qquad
 A_0=\frac12
 \begin{pmatrix}
 1&0&0&0\\0&1&-1&0\\0&-1&1&0\\0&0&0&1
 \end{pmatrix}.
\tag{N.9}
\]
The two adjacent side bonds have the precise first terms
\[
 \frac{b_1}{h}=-\frac{\sqrt\lambda}{\sqrt2}
                                      +O(\lambda^{5/2}),\qquad
 \frac{b_3}{h}=-\frac{3\sqrt6}{2}\lambda^{3/2}
                                      +O(\lambda^{7/2}).
\tag{N.10}
\]
The diagonal and central-bond corrections to \(A_0/\lambda\)
are \(O(\lambda)\).

For completeness, \(x=\sqrt\lambda\) puts (N.8) into the
analytic Fuchs form
\[
 xW_x=\left(2A_0+\sum_{n\ge3}A_nx^n\right)W
          -2kx^3 e_1+O(x^5).
\tag{N.11}
\]
The residue \(2A_0\) is diagonalizable, with eigenvalues
\(0,1,1,2\). No coefficient of order \(x\) or \(x^2\) is
present. In a fundamental matrix \(H(x)x^{2A_0}\), choose
\(H(0)=I\), \(H_1=H_2=0\). For \(n\ge3\) the recurrence
operator \(nI-\operatorname{ad}(2A_0)\) is invertible, since
all eigenvalue differences have absolute value at most two.
Its inverse is bounded by a constant times \(1/(n-2)\);
an ordinary power-series majorant proves convergence.
The inhomogeneous series beginning at \(x^3\) is likewise
nonresonant because \(nI-2A_0\) is invertible for every \(n\ge3\).
Thus no homogeneous or forced logarithm is hidden in the
expansions used below.

The residue eigenvectors for eigenvalues zero and two are
\((0,1,1,0)^t\) and \((0,1,-1,0)^t\); the two eigenvalue-one
vectors are \(e_1,e_4\). The first \(x^3\) matrix correction
only joins coordinates one and two, and the leading particular
term lies in coordinate one. Hence
\[
 y=C_0+C_1\lambda+O(\lambda^2),
\tag{N.12}
\]
and the four limits (N.2) exist with exactly the displayed
normalization.

## A sign constraint for the actual solution

Augment the system by a constant coordinate:
\[
 \widetilde W=(1,W_1,W_2,W_3,W_4)^t.
\tag{N.13}
\]
Its coefficient matrix, in this order, is tridiagonal. All its
off-diagonal entries are nonnegative: the first directed bond is
\(F>0\), its reverse is zero, and the remaining bonds are
\(b_1,b_2,b_3>0\). No symmetry of the augmented matrix is needed.

Here is a direct proof of the required sign property. On every
finite time interval its propagator \(T\) has nonnegative entries.
Its second compound propagator has as entries the ordered
two-by-two minors of \(T\). The corresponding additive compound
matrix again has nonnegative off-diagonal entries: a nonzero
off-diagonal transition replaces one of two ordered indices by
an adjacent unoccupied index. Such a replacement does not cross
the other index, so its exterior-algebra sign is positive.
Positivity for this linear system therefore gives
\[
 T_{ik}T_{jl}-T_{il}T_{jk}\ge0
       \quad(i<j,\ k<l).
\tag{N.14}
\]
This argument applies unchanged to the one-direction first bond.

Suppose an input vector has a nonnegative prefix followed by a
nonpositive suffix. Write its propagated value as \(A-B\), where
\(A,B\ge0\) are the propagated positive and negative parts. The
supports of these parts are separated by that prefix cut.
Equation (N.14) then implies, for \(i<j\),
\[
 A_iB_j-A_jB_i
 =\sum_{k\ \mathrm{in\ prefix}}\sum_{l\ \mathrm{in\ suffix}}
   v_k^+v_l^-\bigl(T_{ik}T_{jl}-T_{il}T_{jk}\bigr)\ge0.
\tag{N.15}
\]
An output with \((A-B)_i<0<(A-B)_j\) would make the left
side strictly negative. Such a negative-before-positive pair
is therefore impossible.

For every sufficiently early finite time the actual analytic
well expansion (B.24), with \(a<0\), has
\[
 \operatorname{sgn}\widetilde W=(+,+,-,-,-).
\tag{N.16}
\]
Apply the finite-interval argument from such a time to any later
point. It proves the exact constraint
\[
 \boxed{\text{No negative component of }\widetilde W
        \text{ can occur before a positive component.}}
\tag{N.17}
\]
There is no divergent Volterra integral, no free choice of a
faster-vanishing well mode, and no replacement of the signed
boundary by a positive one in this proof.

## Nonvanishing of the two observed coefficients

Assume for contradiction that \(C_0=C_1=0\). The first corner
terms forced by (N.8)--(N.11) are
\[
 W_1=d_1\lambda^{1/2}-k\lambda^{3/2}+O(\lambda^{5/2}),
 \qquad W_4=d_4\lambda^{1/2}+O(\lambda^{5/2}),
\tag{N.18}
\]
\[
 W_2=-\frac{3d_1}{4\sqrt2}\lambda^2+O(\lambda^3),
 \qquad
 W_3=\frac{d_1}{4\sqrt2}\lambda^2+O(\lambda^3).
\tag{N.19}
\]
The latter follows by applying \(2I\) minus the central block of
\(A_0\) to the \(\lambda^2\) coefficient:
\[
 \begin{pmatrix}3/2&1/2\\1/2&3/2\end{pmatrix}
 \binom{[W_2]_{\lambda^2}}{[W_3]_{\lambda^2}}
       =\binom{-d_1/\sqrt2}{0}.
\tag{N.20}
\]
If \(d_1>0\), then \(W_2<0<W_3\). If \(d_1<0\), then
\(W_1<0<W_2\). Both contradict (N.17). Thus \(d_1=0\).

It now follows that \(W_1=-k\lambda^{3/2}+O(\lambda^{5/2})<0\).
Constraint (N.17) forces \(W_2,W_3,W_4\le0\) for all
sufficiently small positive \(\lambda\). Write
\[
 W_2=m_2\lambda^3+O(\lambda^4),\qquad
 W_3=m_3\lambda^3+O(\lambda^4).
\]
The next central coefficient equation is
\[
 \begin{pmatrix}5/2&1/2\\1/2&5/2\end{pmatrix}
 \binom{m_2}{m_3}
   =\binom{k/\sqrt2}{-(3\sqrt6/2)d_4}.
\tag{N.21}
\]
In particular
\[
 \frac52m_2+\frac12m_3=\frac{k}{\sqrt2}=\frac9{32}>0.
\tag{N.22}
\]
But \(W_2,W_3\le0\) requires \(m_2,m_3\le0\), a contradiction.
This proves (N.3) while retaining both side-mode coefficients.

If \(C_0=0\), the theorem gives \(C_1\ne0\), and
\[
 W_2=C_1\lambda+O(\lambda^2),\qquad
 W_3=-C_1\lambda+O(\lambda^2).
\tag{N.23}
\]
A negative \(C_1\) would violate (N.17), so \(C_1>0\).
A negative \(d_1\) would put \(W_1<0<W_2\). If \(d_1=0\),
the actual source still gives
\(W_1=-k\lambda^{3/2}+O(\lambda^{5/2})<0\), with the same
contradiction. Hence \(d_1>0\).
Similarly \(d_4>0\) would give \(W_3<0<W_4\). If \(d_4=0\),
the last bond in (N.10) and (N.23) give instead
\[
 W_4=\frac{\sqrt6}{2}C_1\lambda^{7/2}
                              +O(\lambda^{9/2})>0.
\tag{N.24}
\]
That is also forbidden, so \(d_4<0\). This proves (N.4).

## What this pays

The actual linear response cannot have both of its observed
integer corner coefficients zero. The conclusion follows from
the same Jacobi field, the same full transport, its prescribed
well normalization, and a sign constraint that tolerates that
normalization's negative Frobenius divisor.

The passage from these outer coefficients to the full mixed
first-crest trace is a separate matching step. In particular the
two half-power modes in (N.18) remain present, and their signs
in (N.4) must be used together with their actual angular and
Cartan propagation rather than discarded. This note alone does
not assert the endpoint condition \(\beta\notin\{0,1/2,1\}\),
an exponentially accurate BFSS matching theorem, or nonzero
outgoing amplitudes.
