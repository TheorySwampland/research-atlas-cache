# A compact family for one real analytic scalar source

On a compact Kähler surface one can have two smooth positive solutions of the product scalar equation at every sufficiently large prescribed mean, with one fixed real analytic source. The extra solutions constructed here are themselves real analytic. The closed coefficient of both solutions is positive. The examples use the Fubini–Study metric on \(\mathbb P^2\) and its restriction to a smooth K3 quartic in \(\mathbb P^3\), with freely prescribed sources. The construction leaves [#99](../../../problem.md) open. In particular no Ricci-flat K3 curvature source is identified here.

The calculation uses the [product reduction](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/work/elliptic-k3.md) and develops the isolated resonant switch of the earlier [smooth scalar construction](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/work/radial-matching.md) into a global analytic family.

## Scalar equation and hypothesis

Let \((S,\kappa)\) be a connected compact Kähler surface, \(D=i\partial\bar\partial\), \(dV=\kappa^2/2\), and \(\langle v\rangle=\int v\,dV/\int dV\). We consider

\[
\mathcal F(v)=Dv\wedge\kappa+2(D\log v)^2
            =Dv\wedge(\kappa-2D(v^{-1}))=\psi,\qquad v>0.
\tag{1}
\]

The last equality of operators follows by expanding \(D(v^{-1})\) and \(D\log v\). We call \(B=\kappa-2D(v^{-1})\) the closed coefficient. Ellipticity in \(\log v\) instead involves \(v\kappa+4D\log v\).

Suppose there is a real analytic function \(r:S\to[0,1]\) taking both endpoint values such that

* \(s=-\log r\) satisfies \(Ds=\kappa/2\) on \(\{r>0\}\).
* The maximum set \(L=\{r=1\}\) is a compact real surface and \(s\) has a Morse–Bott minimum there, with positive definite normal Hessian.

We will construct one nonzero real analytic \(\psi\), of integral zero, for which (1) has two solutions with \(B>0\) at every sufficiently large prescribed \(\langle v\rangle\). These hypotheses do not require \(\lvert\partial s\rvert_\kappa^2\) to be a function of \(s\).

## Reduction to an ordinary equation

Write \(P_s=i\partial s\wedge\bar\partial s\), \(v=V(s)=1/W(s)\), \(u=\log V\). Directly,

\[
Dv=V'\kappa/2+V''P_s,\qquad
D\log v=u'\kappa/2+u''P_s.
\]

Since \(P_s^2=0\), putting \(h=V'+(u')^2\) gives

\[
\mathcal F(v)=h(s)\,\kappa^2/2+h'(s)P_s\wedge\kappa
             =D(H(s))\wedge\kappa,\qquad H'=h.
\tag{2}
\]

Thus a single function \(h\) fixes the source for every member of a family solving

\[
(W')^2-W'=h(s)W^2.
\tag{3}
\]

We need analytic dependence on \(r=e^{-s}\) at \(s=\infty\) and a smooth passage from \(W'>1/2\) to \(W'<1/2\). We choose \(h\) from a limiting member, tuning the turning point so that all nearby members can pass through that very same point.

## Construction of the limiting member

Fix an integer \(n\geq3\). With \(A=1/(2n)\), set

\[
p(x)=\tfrac12-A(x-\tfrac12)-4(1-A)(x-\tfrac12)^3,
\qquad c=-2p'(1)>0.
\]

Then \(p(0)=1\), \(p(1)=0\), \(p'(x)<0\), \(p(1/2)=1/2\), and \(p'(1/2)=-1/(2n)\). Let \(W_0\) solve

\[
W_0'=p(W_0^2/c^2),\qquad W_0(0)=0.
\tag{4}
\]

It increases to \(c\) and \(W_0''<0\) on \(0<s<\infty\). Set

\[
h(s)=\frac{p(x)^2-p(x)}{c^2x},\qquad x=W_0(s)^2/c^2.
\tag{5}
\]

The singularity at \(x=0\) is removable, \(h(0)=p'(0)/c^2<0\), and \(h(s)<0\) for every finite \(s\geq0\). The function \(W_0\) solves (3).

The vector field in (4) has derivative \(2p'(1)/c=-1\) at \(c\). Consequently, with \(y=c-W_0\), one has \(ds/dy=-1/y+\) an analytic function near zero. Integrating and inverting shows that \(W_0=c-Cr+O(r^2)\) analytically in \(r=e^{-s}\), with \(C>0\). Equation (3) then gives \(h=-Cr/c^2+O(r^2)\) analytically in \(r\). Taking \(H(s)=-\int_s^\infty h(b)\,db\), the derivative \(H_r=-h/r\) is analytic at \(r=0\). Hence (2) defines one global analytic source \(\psi=D(H(s))\wedge\kappa\) with zero integral. At \(L\) its density is \(h(0)<0\).

There is one \(s_*>0\) with \(W_0(s_*)=W_*=c/\sqrt2\). There \(W_0'=1/2\), \(h=-1/(4W_*^2)\), and

\[
W_0''(s_*)=-\frac{1}{4nW_*},\qquad
\frac{2h(s_*)W_*}{2W_0''(s_*)}=n.
\tag{6}
\]

The integer value of the ratio is the resonance used below.

## Analytic family through the same switch

Put \(t=s-s_*\), \(b(t)=(2W_0'-1)/t\). Seek \(W=W_0+t^n a(t)\), with \(Y=na+ta'\). Subtract (3) for \(W_0\) and divide by \(t^n\) to obtain

\[
b(t)Y+t^{n-2}Y^2-h(2W_0a+t^na^2)=0.
\tag{7}
\]

Here \(b(0)=2W_0''(s_*)\ne0\). The analytic implicit function theorem solves (7) for \(Y=Y(t,a)\) near \((t,a)=(0,0)\). Since \(n\geq3\), (6) gives \(Y(0,a)=na\) for every small \(a\). Thus

\[
a'=\frac{Y(t,a)-na}{t}
\]

has analytic right hand side even at \(t=0\). Prescribe \(a(0)=\lambda\) for any small real \(\lambda\). This gives jointly analytic solutions on a common interval about \(s_*\), with \(W=W_0\) when \(\lambda=0\). All have \(W'=1/2\) and \(W''=W_0''<0\) at the switch. No separate choice of a root on the two sides is needed there.

Away from this interval the chosen roots of (3) are ordinary analytic vector fields near the reference graph, with the plus sign before the switch and the minus sign after it. On the final tail the latter equation becomes

\[
\frac{dW}{dr}
=\frac{2(h/r)W^2}{1+\sqrt{1+4hW^2}}.
\tag{8}
\]

This is analytic at \(r=0\) near \(W=c\). Compactness of the resulting parameter interval in \(r\) and ordinary continuous dependence on the initial data extend the family to \(0\leq r\leq1\) for all small \(\lambda\).

One may reparametrize by \(e=W(0)\), where the argument here is \(s=0\). Indeed \(\partial_\lambda W=t^n(1+O(t))\) at \(\lambda=0\) near the switch, so it is nonzero just to the left. Its continuation to \(s=0\) solves a homogeneous scalar linear equation with continuous coefficient and cannot vanish. Hence the parameter change has nonzero derivative. Denote the resulting functions by \(W_e\).

For \(e>0\) small, \(W_e>0\), \(0<W_e'<1\) and \(W_e''<0\) at all finite \(s\geq0\). These inequalities persist on compact interior intervals from (4). Near zero, use the plus root, for which \(W_e'\) is close to 1 and strictly below 1 when \(W_e>0\), and use

\[
(2W_e'-1)W_e''=h'W_e^2+2hW_eW_e'
\]

with \(h(0)<0\). At infinity (8) gives \(W_e=c_e-C_e r+O(r^2)\) with \(c_e,C_e>0\) uniformly for small parameters, proving the inequalities there.

Consequently the positive analytic functions \(v_e=1/W_e(s)\) satisfy (1) on all of \(S\), by (2) and continuity. On \(\{r>0\}\) they have

\[
B_e=(1-W_e')\kappa-2W_e''P_s>0.
\]

At \(r=0\), \(dr=0\), \(Dr\geq0\), and \(\partial_r W_e=-C_e<0\), so \(B_e\geq\kappa\). There is no uniform lower bound near \(L\). Indeed at \(s=0\), \(1-W_e'=-h(0)e^2+O(e^4)\).

## Two branches

Near \(s=0\) the estimates give \(W_e\asymp e+s\) uniformly. Outside a fixed neighborhood of \(L\) these functions are bounded below uniformly. The Morse–Bott hypothesis and integration in the two real normal coordinates give

\[
\langle v_e\rangle\asymp\log(1/e)\longrightarrow\infty,\qquad
\min v_e\longrightarrow1/c.
\]

Continuity in \(e>0\) therefore gives a solution for every sufficiently large prescribed mean \(M\). On \(L\) its principal form is \(v_e(1-2W_e')\kappa<0\), even though \(B_e>0\).

For the second solution set \(v=M+b\), \(t=1/M\), \(\langle b\rangle=0\). Solve

\[
Db\wedge\kappa+2(D\log(1+tb))^2=\psi.
\]

At \(t=0\) this is the scalar Poisson equation with zero-mean source and its derivative on mean-zero functions is invertible. In \(C^{2,\beta}\to C^{0,\beta}\) the implicit function theorem gives \(b=O(1)\) as \(t\to0\), with smoothness by elliptic regularity since the principal tensor remains close to the background one. This branch has \(B>0\) and minimum \(M+O(1)\), which separates the two solutions for large \(M\).

## Example and remaining geometric condition

On \(\mathbb P^2\) take

\[
r([z])=\frac{|z_0^2+z_1^2+z_2^2|^2}{(\sum |z_j|^2)^2},
\qquad
\kappa=4\omega_{\rm FS},\qquad
\omega_{\rm FS}=D\log\sum |z_j|^2
\]

in local homogeneous lifts. The triangle inequality gives \(r\leq1\), with equality precisely on \(\mathbb{RP}^2\). The zero divisor is a conic, and \(Ds=2\omega_{\rm FS}\) on its complement. Real orthogonal symmetry is transitive on the maximum set. In coordinates \([1:z_1:z_2]\) at \([1:0:0]\),

\[
s=4\big((\operatorname{Im} z_1)^2+(\operatorname{Im} z_2)^2\big)+O(|z|^4),
\]

which verifies the normal Hessian condition. This proves the assertion for a concrete compact analytic datum of the scalar equation.

For a direct application to #99 one would need such an \(r\) for a Ricci-flat K3 metric \(\kappa\), and a stable determinant-trivial holomorphic bundle \(V\) with \(c_2(V)=24\) and normalized HYM metric giving

\[
\operatorname{Tr}R_\kappa^2-\operatorname{Tr}F_{h_\kappa}^2
=D(H(s))\wedge\kappa.
\]

Under those two extra conditions the reference base could be fixed at \(\kappa\). Taking \(a=v_e/\langle v_e\rangle\), \(\alpha'=1/\langle v_e\rangle\) would give exactly the required mean-one product normalization, with the second branch distinguished by its minimum. Neither geometric condition has been established. The explicit surface above has nonzero first Chern class and its scalar source was constructed freely.

## The same mechanism on a projective K3 surface

The scalar example also works on the smooth real quartic

\[
S=\{z_0^4+z_1^4+z_2^4-z_3^4=0\}\subset\mathbb P^3.
\]

Use \(r=|\sum_{j=0}^3 z_j^2|^2/(\sum_{j=0}^3 |z_j|^2)^2\) restricted to \(S\) and \(\kappa=4\omega_{\rm FS}|_S\). The real locus \(L\) is nonempty and smooth of real dimension two. Its tangent space is the real part of \(TS\) there, so the positive normal quadratic term of the projective example restricts to a positive normal quadratic term on \(S\). The logarithmic potential formula for \(Ds\) uses only the homogeneous degrees and remains true. The zero set of \(r\) is nonempty. The point \([1:0:0:i]\) lies on the quartic and in this zero set.

The induced Kähler metric fails the Ricci-flat requirement. In the chart \(z_3=1\), let \(f=z_0^4+z_1^4+z_2^4-1\). Where \(f_2\ne0\) a residue form is \(\Omega=dz_0\wedge dz_1/f_2\). Restricting the Fubini–Study matrix to \(\ker df\), its induced determinant times \(|f_2|^2\) is the ambient determinant times the inverse-metric norm squared of \(df\). The resulting volume ratio to \(\Omega\wedge\bar\Omega\), up to a constant factor, is

\[
Q([z])=\frac{\sum_{j=0}^3 |z_j|^6}{(\sum_{j=0}^3 |z_j|^2)^3}.
\]

Here the ambient inverse contributes \((1+\sum_{j<3}|z_j|^2)(\sum_{j<3}|f_j|^2+|\sum_{j<3}z_j f_j|^2)\), with \(\sum_{j<3}z_j f_j=4\). The expression extends globally. It differs at \([1:0:0:1]\) and \([1:1:0:2^{1/4}]\), so \(\log Q\) cannot be pluriharmonic on the compact surface. Thus changing the base metric to the Ricci-flat representative would require a new argument even on this explicit K3.

See [the geometric tests](geometric-test.md) for a criterion on the Poisson potential of a proposed bundle source and for the corresponding smooth free-source construction on Ricci-flat K3.
