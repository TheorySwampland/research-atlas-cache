# Direct radial tail on the crossing preparation space

## Result

The previous radius restriction $r<1/3$ comes from controlling Gaussian
multiplication on the **whole** external Hilbert tensor product. It is
not an obstruction to the actual local pair states used by crossing.
Dilation gives their weighted Gram matrix exactly at every $r<1$.
Consequently the same primary-moment completion works at the
crossing-symmetric radius $r_*=\sqrt2-1$, at the earlier $r=1/2$ Ward
configuration, and for any finite list of strictly interior preparations.

The correct norm input for a finite crossing relaxation is a bound on
its prepared subspace. A global Hilbert–Schmidt multiplication theorem
is one sufficient source of such a bound; it is stronger than necessary.
For the free field the required subspace bound is explicit. For unknown
interacting data, its value must be bounded from crossing or otherwise
certified; the free value is not an assumption on the interacting theory.

## Exact dilation identity

For unit-normalized scalar primaries, define

\[
\Psi_{ab}(r,n)
=(2r)^{\Delta_a+\Delta_b}O_a(rn)O_b(-rn)\Omega
-\delta_{ab}\Omega.
\tag{1}
\]

The fields are taken in an orthonormal two-point basis. The subtraction
is absent for distinct fields. In radial quantization,

\[
e^{sD}O_a(x)O_b(y)\Omega
=e^{s(\Delta_a+\Delta_b)}O_a(e^sx)O_b(e^sy)\Omega.
\]

Therefore the normalization in (1) gives the exact identity

\[
\boxed{e^{sD}\Psi_{ab}(r,n)=\Psi_{ab}(e^sr,n).}
\tag{2}
\]

For a finite column map $V$ made from such states at configurations
$i=(r_i,n_i)$, let $M$ be its matrix-valued joint spectral measure for
$(D,Q,J^2)$. Whenever all dilated insertions remain strictly inside the
unit ball,

\[
\boxed{M_\beta:=\int e^{\beta E}\,dM(E,q,j)
=V^\dagger e^{\beta D}V
=K\bigl(\{e^{\beta/2}r_i,n_i\}\bigr),}
\tag{3}
\]

where $K$ is the ordinary exact Gram kernel at the enlarged
configurations. For antipodal preparations the common domain is

\[
0<\beta<-2\log r_{\max},\qquad r_{\max}=\max_i r_i<1.
\tag{4}
\]

For the free pairs below this domain is sharp: at equality the largest
radius reaches one and a diagonal Wick kernel diverges. A finite
preparation list introduces no additional global Gaussian-mode trace.

The same statement holds off the antipodal slice: scale the midpoint
and half-separation together, and replace $r_{\max}$ by the largest norm
of any insertion. Distinctness is preserved by dilation. This supplies
an interior neighborhood for the midpoint Ward derivatives as well.

Equation (2) is a general radial covariance identity. Equation (3) is an
exact free-field evaluation here, and is a statement about specified
actual CFT states when used more generally. It does not by itself provide
a numerical upper bound uniform over unknown CFTs.

## The exact even mixed matrix

For the ordinary free scalar and $\epsilon=:\phi^2:/\sqrt2$, the
already established kernel is

\[
K(q,c)=\begin{pmatrix}A&2A\\2A&4A+B\end{pmatrix},
\quad A=s+t,\quad B=s^2+t^2+4st,
\]

\[
s=\frac{4q}{1+q^2-2qc},\qquad
t=\frac{4q}{1+q^2+2qc},\qquad q=r_ir_j,
\quad c=n_i\cdot n_j.
\tag{5}
\]

Thus the full finite-configuration weighted matrix is obtained simply
by replacing every $q_{ij}$ by $e^\beta q_{ij}$ in (5). These are blocks
of one positive Gram matrix; they are not separately chosen entrywise
bounds.

At a single direction and radius, write $q=r^2$. For $r<1/\sqrt2$,
choose

\[
\beta_r=\log\frac1{2r^2}.
\]

Then the enlarged radius is $1/\sqrt2$, and the weighted matrix is the
same fixed rational matrix for every such initial radius:

\[
\boxed{M_{\beta_r}=K_*=
\begin{pmatrix}
80/9&160/9\\160/9&10432/81
\end{pmatrix}.}
\tag{6}
\]

For the crossing-symmetric radius,

\[
r_*=\sqrt2-1,\qquad q_*=3-2\sqrt2,
\qquad \beta_*=
\log\frac{3+2\sqrt2}{2}>0.
\tag{7}
\]

The unweighted exact matrix there is

\[
K(q_*,1)=\begin{pmatrix}3/2&3\\3&37/4\end{pmatrix}.
\tag{8}
\]

At the earlier $r=1/2$ configuration, the choice in (6) has
$\beta_r=\log2$. Thus its already computed four-jet Gram now also has
a certified energy-cutoff tail. No change to that Gram calculation is
required.

## Basis-invariant preparation norm

Let $S=V^\dagger V$ be the physical Gram matrix of a finite preparation
map. A linear dependence of its columns is preserved by the defined
operator $e^{\beta D/2}$, so

\[
\ker S=\ker M_\beta.
\]

On the quotient by this common kernel, the exact prepared-subspace norm
is

\[
\boxed{C_\beta(V)=
\lambda_{\max}((S^+)^{1/2}M_\beta(S^+)^{1/2}),\qquad
M_\beta\preceq C_\beta(V)S.}
\tag{9}
\]

This is the squared operator norm of $e^{\beta D/2}$ restricted to
$\operatorname{ran}V$, with its actual Hilbert metric. It is invariant
under invertible changes of preparation coordinates. It is finite for a
finite list in the domain (4), even though the full operator
$e^{\beta D/2}$ is unbounded.

For one even mixed pair the two orthogonal particle sectors diagonalize
the generalized eigenvalue problem, giving exactly

\[
C_\beta(V)=\max\left\{
\frac{A(e^\beta q,1)}{A(q,1)},
\frac{B(e^\beta q,1)}{B(q,1)}\right\}.
\tag{10}
\]

This explains precisely how one may retain the metric-sensitive tensor
idea while restricting its norm requirement to the actual states probed
by crossing. The global Gaussian sewing theorem remains a useful
many-input result, but its threshold does not restrict (9).

## General primary-moment completion

Keep $p=(1,D,Q,J^2)$, with $Q=\sum P_\mu K_\mu\ge0$, and let $H$ be
the Gram matrix of $p_iV$. Let $H_L$ project the intermediate states to
$D\le L$. The three spectral observables commute. On a unitary bosonic
three-dimensional conformal module,

\[
J^2\le E(E+1),\qquad
Q\le2E^2-2E+9/4,
\]

because $C_2\ge-9/4$. The simpler bound used previously gives
$\|p(E,Q,J^2)\|^2\le12(1+E)^4$. Cauchy–Schwarz in the positive
matrix-valued spectral measure implies

\[
0\preceq H-H_L\preceq
12\sup_{E>L}\bigl[(1+E)^4e^{-\beta E}\bigr]
(I_4\otimes M_\beta).
\tag{11}
\]

In particular, for $L\ge4/\beta-1$,

\[
\boxed{0\preceq H-H_L\preceq
12(L+1)^4e^{-\beta L}(I_4\otimes M_\beta).}
\tag{12}
\]

At the choice (6), this becomes

\[
0\preceq H-H_L\preceq
12(L+1)^4(2r^2)^L(I_4\otimes K_*).
\tag{13}
\]

For $r=r_*$ the geometric factor is $(6-4\sqrt2)^L$; for $r=1/2$ it
is $2^{-L}$. At either configuration, $L\ge5$ is a sufficient simple
integer condition: both $\beta_r\ge\log2>2/3$. The sharper individual
condition in (12) can be used instead.

For a general finite configuration block, use the full $M_\beta$ in
(3). For different crossing channels, apply this result in each selected
radial frame and retain the exact finite conformal covariance map
between their four-point jets. The generators associated with distinct
radial frames should not be identified without that map.

Define $\overline H_L$ by adding the right side of (12) to $H_L$.
Every actual even spin-two primary atom $W\succeq0$ still obeys

\[
\overline H_L-(v_*\otimes I)W(v_*\otimes I)^\dagger\succeq0,
\qquad v_*=(1,\Delta_*,0,6)^{\mathsf T}.
\tag{14}
\]

This is the needed upper completion. No hard angular or primary
projector is approximated.

## A sharper exact free tail

The single-direction free energy measure has an especially simple
positive decomposition. Let $u=(1,2)^{\mathsf T}$ and
$v=(0,1)^{\mathsf T}$. Expanding (5) at $c=1$ gives exactly

\[
dM_D(E)=
\begin{cases}
8E q^E uu^{\mathsf T},& E=1,3,5,\ldots,\\[2pt]
\frac{16}{3}E(E^2+5)q^E vv^{\mathsf T},& E=2,4,6,\ldots.
\end{cases}
\tag{15}
\]

For example, this follows directly from

\[
A(q,1)=\frac{8q(1+q^2)}{(1-q^2)^2},\qquad
B(q,1)=\frac{32q^2(3+2q^2+3q^4)}{(1-q^2)^4}.
\]

The even free Fock sector has integer primary dimensions at least one,
so $C_2\ge-2$ on these states. Consequently

\[
\|p\|^2\le P(E),\qquad
P(E)=1+E^2+(2E^2-2E+2)^2+[E(E+1)]^2
=5E^4-6E^3+14E^2-8E+5.
\tag{16}
\]

For integer $L\ge0$, let $k_o$ and $k_e$ be the smallest odd and even
integers strictly greater than $L$, respectively. Define

\[
T_o(q,L)=8\sum_{\substack{E>L\\E\ \mathrm{odd}}}E P(E)q^E,
\qquad
T_e(q,L)=\frac{16}{3}
\sum_{\substack{E>L\\E\ \mathrm{even}}}E(E^2+5)P(E)q^E.
\]

These positive quantities are exact rational functions of $q$ and $L$.
With $\mathscr D=q\partial_q$, a direct evaluable formula is

\[
T_o=8P(\mathscr D)\mathscr D\frac{q^{k_o}}{1-q^2},
\qquad
T_e=\frac{16}{3}P(\mathscr D)(\mathscr D^3+5\mathscr D)
\frac{q^{k_e}}{1-q^2}.
\tag{17}
\]

Using (16) before integrating, rather than replacing the tail by one
exponential moment, gives

\[
\boxed{0\preceq H-H_L\preceq
I_4\otimes\bigl[T_o uu^{\mathsf T}+T_e vv^{\mathsf T}\bigr].}
\tag{18}
\]

This is valid for every $r<1$ and every integer $L\ge0$. At fixed $q$,
$T_o=O_q(L^5q^L)$ and $T_e=O_q(L^7q^L)$. It approaches the sharp radial
exponential rate $q^L=r^{2L}$ without choosing a fixed damping loss.
The simple scalar operator bound is $5T_o+T_e$, since
$\|u\|^2=5$ and $\|v\|^2=1$.

An entirely rational crossing-point check uses
$q_*=3-2\sqrt2<7/40$. All spectral summands in (17) are positive, so
substituting $7/40$ is an upper bound. Exact rational arithmetic yields

\[
\|H-H_{32}\|_{\mathrm{op}}<3\times10^{-14}
\quad\text{at }r=r_*.
\tag{19}
\]

At the earlier $r=1/2$ configuration the analogous exact bound is

\[
\|H-H_{32}\|_{\mathrm{op}}<6\times10^{-9}.
\tag{20}
\]

These are cutoff error certificates for the stated normalization, not
new bounds on any interacting atom. They require no sampling of large
finite tensors.

## The crossed odd pair

Full mixed crossing also needs the $\phi\epsilon$ and
$\epsilon\phi$ pair sector. Its vacuum expectation is zero. The free
Fock-to-Gaussian map gives

\[
\Psi_{\phi\epsilon}(r,n)
=2r^{3/2}:f_r(n)f_r(-n)^2:+2\sqrt r\,f_r(-n),
\]

\[
\Psi_{\epsilon\phi}(r,n)
=2r^{3/2}:f_r(n)^2f_r(-n):+2\sqrt r\,f_r(n).
\tag{21}
\]

The one- and three-particle terms are orthogonal. Their Wick contractions
give the exact odd Gram block

\[
\boxed{K_{\mathrm{odd}}(q,c)=
\begin{pmatrix}d&o\\o&d\end{pmatrix},\qquad
 d=\sqrt s(2+s+2t),\quad o=\sqrt t(2+t+2s),}
\tag{22}
\]

with $s,t$ from (5). Even and odd blocks are orthogonal by $\mathbb Z_2$
parity. At the crossing point,

\[
K_{\mathrm{odd}}(q_*,1)
=\begin{pmatrix}4&9\sqrt2/4\\9\sqrt2/4&4\end{pmatrix}.
\tag{23}
\]

At the enlarged radius in (6),

\[
\boxed{K_{\mathrm{odd},*}
=\frac{\sqrt2}{27}
\begin{pmatrix}636&340\\340&636\end{pmatrix}.}
\tag{24}
\]

Thus (3), (11), and (12) also give explicit odd-channel completion.
One can use the direct sum of (6) and (24) for the full free preparation
set needed by mixed crossing.

### Crossed spin-two control

At energy $7/2$ and spin two, the three-particle multiplicity basis from
the initial free-field calculation is

\[
X_3=a_0^2a_2(n),\qquad Y_3=a_0(a_1(n)^2)_{j=2},
\quad \|X_3\|^2=2,\quad \|Y_3\|^2=4/3,\quad X_3\perp Y_3.
\]

The scalar $:\phi^3:$ descendant is $d_3=X_3+Y_3$ and the orthogonal
primary is $t_3=2X_3-3Y_3$. Their squared norms are $10/3$ and $20$.
Expansion of (21) gives the same spin-two component for both pair
orientations:

\[
\Psi_{\phi\epsilon}\big|_{7/2,2}
=\Psi_{\epsilon\phi}\big|_{7/2,2}
=2r^{7/2}(3X_3-Y_3)
=r^{7/2}\left(\frac{14}{5}d_3+\frac85t_3\right).
\]

The one-particle part has spin three at this energy and therefore makes
no contribution to this spin-two projection. The exact radial/Legendre
residues split as

\[
\frac{232}{3}=\underbrace{\frac{392}{15}}_{\text{scalar descendant}}
+\underbrace{\frac{256}{5}}_{\text{odd spin-two primary}}.
\]

Thus the primary matrix in the odd crossed sector is

\[
\boxed{M_{7/2,2}^{\mathrm{odd}}
=\frac{256}{5}
\begin{pmatrix}1&1\\1&1\end{pmatrix},}
\]

with the prepared-state mass multiplied by $q^{7/2}=r^7$ at equal
configurations. The descendant's $Q$ eigenvalue is ten, while the
primary's is zero. This yields a positive crossed-channel control at
exactly the energy where the even pair-probe primary is absent. A
mixed crossing implementation must retain that distinction.

### Unequal external Ward action

For a general normalized pair

\[
\Psi_{ab}(x,y)=(2|y|)^{\Delta_a+\Delta_b}
O_a(x+y)O_b(x-y)\Omega-\delta_{ab}\Omega,
\]

write $\delta_{ab}^{\mathrm{dim}}=\Delta_a-\Delta_b$ to distinguish
the dimension difference from the Kronecker symbol. The normalized
special conformal action is

\[
\boxed{\mathcal K_{ab,\mu}
=A_{\mu\nu}\partial_{x_\nu}
+B_{\mu\nu}\partial_{y_\nu}
+2\delta_{ab}^{\mathrm{dim}}y_\mu.}
\tag{25}
\]

Here $A,B$ are the same coordinate matrices as in the equal-pair Ward
note. Before normalization the scalar term is
$2(\Delta_a+\Delta_b)x_\mu+2(\Delta_a-\Delta_b)y_\mu$.
Conjugation by the pair normalization cancels its first term, leaving
exactly the term displayed in (25). $\mathcal D$ and the rotation
operator are unchanged.

The parameter action is still an anti-representation, so

\[
\mathcal Q_{ab}=\sum_\mu\mathcal K_{ab,\mu}\partial_{x_\mu},
\]

and on the antipodal slice a single action is

\[
\boxed{\mathcal Q_{ab,0}
=2(y\cdot\partial_x)^2-|y|^2\Delta_x
+2(\Delta_a-\Delta_b)y\cdot\partial_x.}
\tag{26}
\]

The final term cannot be discarded for the crossed odd pair. For
$\phi\epsilon$, it is $-y\cdot\partial_x$; for
$\epsilon\phi$, it is $+y\cdot\partial_x$.
As before, compose the full off-slice operator for repeated actions, or
apply (26) once independently in the bra and ket for $Q^2$.

A direct analytic check is the one-particle part of
$\langle\Psi_{\phi\epsilon},Q\Psi_{\phi\epsilon}\rangle$ at $c=1$:

\[
4\sqrt q\left[\frac{4q^2}{(1-q)^3}
+\frac{q}{(1-q)^2}\right]
=4\sqrt q\,\frac{q(1+3q)}{(1-q)^3}
=4\sqrt q\sum_{n\ge0}n(2n-1)q^n.
\tag{27}
\]

The coefficient $n(2n-1)$ is precisely
$E(E-3)+j(j+1)-C_2$ in the free $\phi$ module with
$E=n+1/2$, $j=n$, $C_2=-5/4$.
The second fraction in brackets is contributed by the unequal-dimension
term. Dropping it would erase the first descendant's nonzero $Q$ moment.

At $r=1/2$, exact midpoint derivatives of the complete odd Wick kernel
give the following two-species matrices, each with equal diagonals and
equal off-diagonals:

\[
K_{\mathrm{odd}}=\operatorname{Circ}
\left(\frac{4552}{675},\frac{5576}{1125}\right),
\]

\[
\langle\Psi,Q\Psi\rangle=\operatorname{Circ}
\left(\frac{1098808}{151875},\frac{30728}{16875}\right),
\]

\[
\langle Q\Psi,Q\Psi\rangle=\operatorname{Circ}
\left(\frac{4156027624}{34171875},
      \frac{2406901288}{56953125}\right),
\tag{28}
\]

where $\operatorname{Circ}(a,b)=\bigl(\begin{smallmatrix}a&b\\b&a\end{smallmatrix}\bigr)$.
The $4\times4$ Gram in the $(1,Q)$ basis is positive definite, with

\[
\det H_{\mathrm{odd},(1,Q)}=
\frac{7630864712449292427272912896}
     {36947297000885009765625}>0.
\tag{29}
\]

This verifies the unequal-external correction against both a
representation-theoretic spectral identity and a nontrivial independent
bra/ket derivative calculation.

## Crossing interface

The geometric companion note gives the exact channel maps and their
finite covariance identities. In particular, equal-pair off-diagonal
mixed data cross to the odd pair block, explaining why (22) belongs in
the actual relaxation. The four-point derivative order of the first
$(1,D,Q,J^2)$ basis remains four: the extra unequal-dimension term is only
first order.

The free identities above establish finite, controllable prepared maps
in all retained crossing frames. For unknown correlators one may keep
the enlarged-radius $M_\beta$ as additional finite four-point data, link
it to the smaller crossed configuration, and prove a uniform upper bound
from support and positivity. The scalar gap-coercivity estimate in the
geometry note is one concrete sufficient condition. There is no need
to postulate a globally Hilbert–Schmidt CFT multiplication operation.

The companion exact verifier is [verify_radial_tail.py](../script/verify_radial_tail.py).
It checks the dilation constants, energy coefficients, rational cutoff
bounds, odd Wick combinatorics, unequal Ward term, and the matrices in
(28)–(29). No interacting numerical optimization is performed here.

The recorded result is [radial-tail-verification.json](../output/radial-tail-verification.json).
