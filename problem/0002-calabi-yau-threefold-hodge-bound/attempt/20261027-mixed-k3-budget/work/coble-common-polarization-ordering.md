# Actual cap polarizations order the contracted Coble curves

Date: 2026-10-28, Asia/Shanghai. Status: an eighth-batch obstruction from actual ample restrictions, including every smooth boundary-curve repair allowed by normal matching. The proof is symbolic. It excludes the distinct marked endpoint curves of the seventh-batch optimized-pencil construction from the indicated projective normally matched paths. It does not prove a general bound for the exceptional fiber degree. The pinned source link-transport and normal-defect statements retain their pending independent mathematical review status.

## 1. Main result and its precise scope

Use the smooth canonical K3 cover of the seventh-batch Coble construction:
\[
\pi:S\longrightarrow Y,\qquad
\mathcal B\in|-2K_Y|,\qquad
\operatorname{Fix}(\sigma)=R,\qquad R=-\pi^*K_Y,\quad R^2=-2.
\tag{PO1}
\]
Here \(Y\) is the fixed smooth rational Coble surface and \(\mathcal B\) its smooth rational branch curve. Let \(E\subset Y\) be a smooth \((-1)\)-curve meeting \(\mathcal B\) transversely at two distinct points. Blow it down by \(b_E:Y\to B_E\). The construction in [the nontrivial-base note, §6](common-pencil-nontrivial-base-exceptional-bound.md) gives an actual smooth rationally connected cap \((V_E,S)\), with boundary map
\[
h_E=b_E\pi,\qquad C_E=\pi^*E=\operatorname{Exc}(h_E),
\qquad N_{S/V_E}=2R.
\tag{PO2}
\]
The cap is the blowup of the unique nodal point of its anticanonical double-cover surface inside
\(\mathbb P_{B_E}(\mathcal O\oplus\mathcal O(-K_{B_E}))\).

**Theorem.** Prescribe two such marked endpoint caps on the common \(S\), corresponding to \(E_-\) and \(E_+\). Permit an arbitrary finite sequence of blowups of smooth curves in their K3 boundaries, and arbitrary internal links satisfying the actual source normal-defect and polarization-transport identities. If the resulting normally matched path carries one ample rational divisor restricting to the endpoint polarizations, then
\[
\boxed{E_-=E_+,\qquad C_{E_-}=C_{E_+}.}
\tag{PO3}
\]

The chosen endpoint identifications are part of the hypothesis. Replacing them by unrelated gluing maps changes the marked problem. The theorem concerns the caps (PO2) and the specified boundary-curve repairs, not arbitrary birational modifications of arbitrary conic caps.

In particular the seventh-batch pair \((h_{-n},h_n)\), \(n\ge1\), in [the optimized-pencil obstruction](common-pencil-optimized-degree-obstruction.md) cannot be the transported marked endpoints of such a projective path, even after all allowable smooth boundary-curve repairs. Its two exceptional curves are distinct by (OP22). Their individual realizability and their unbounded optimized pencil degree remain valid; the obstruction here uses the additional common ample polarization.

## 2. Three actual ambient tests on an ample divisor

For one endpoint suppress the subscript \(E\), and write
\[
b:Y\to B,\qquad L=-K_B,\qquad
f:W=\mathbb P_B(\mathcal O_B\oplus L)\to B,\qquad
\xi=\mathcal O_W(1).
\tag{PO4}
\]
The projective bundle parametrizes one-dimensional quotients. Its boundary is
\[
T=\{u^2=s v^2\}\in|2\xi|=|-K_W|,
\tag{PO5}
\]
where \(s\) cuts out \(b(\mathcal B)\). Let \(p\) be the ordinary double point over \(b(E)\), let \(\beta:V\to W\) blow it up, and let \(Q\simeq\mathbb P^2\) be the exceptional divisor. The strict transform is the smooth anticanonical \(S\), and \(Q|_S=C_E\).

First allow additional blowups along components of the fixed divisor \(R\); their necessity in the matched situation will be proved below. Let
\[
\alpha:V'\longrightarrow V
\]
be any such sequence, with the strict K3 boundary identified with the same \(S\), and let \(P'\) be ample on \(V'\). Its pushforward class on \(V\) can be uniquely written
\[
P_0\equiv a\,\beta^*\xi+(f\beta)^*D-\varepsilon Q,
\qquad D\in N^1(B)_{\mathbb Q}.
\tag{PO6}
\]
We do **not** assume that \(P_0\) is ample. The following three objects avoid every additional blowup center, so the ampleness of the original \(P'\) nevertheless gives
\[
\boxed{D\text{ is ample},\qquad \varepsilon>0,\qquad a-\varepsilon>0.}
\tag{PO7}
\]

**The section.** The section \(T_\infty=\{v=0\}\simeq B\) is disjoint from \(T\): equation (PO5) would require \(u=v=0\) at a common point. It avoids \(p\), so it survives in \(V\) and is disjoint from \(S\). It therefore avoids all further boundary centers. On it, \(\xi\) is trivial and \(Q\) has zero restriction. Thus
\[
P'|_{T_\infty}=D,
\]
and \(D\) is ample.

**An exceptional line.** The curve \(R\) meets \(Q\) at the two points \(R\cap C_E\). Choose a line \(\ell\subset Q\) avoiding those points. The line avoids the boundary blowup centers and all their successive transforms. Hence
\[
P'\ell=P_0\ell=\varepsilon>0.
\tag{PO8}
\]

**The strict transform of the fiber through the node.** Let \(\ell_p\) be the strict transform in \(V\) of \(f^{-1}(b(E))\). This curve is disjoint from the entire \(S\). Indeed the original fiber meets \(T\) only at \(p\), with total intersection multiplicity two, and
\[
S\ell_p=(\beta^*T-2Q)\ell_p=2-2=0.
\]
The curve is not contained in \(S\), so this zero intersection with the effective Cartier divisor implies disjointness. One can also see it in the local equation \(z^2=xy\): the fiber direction \([z:x:y]=[1:0:0]\) is not on the exceptional conic. Thus every further boundary blowup avoids \(\ell_p\), and
\[
P'\ell_p=P_0\ell_p=a-\varepsilon>0.
\tag{PO9}
\]

These tests concern actual curves and a section on the cap. They avoid the invalid implication that pushing an ample divisor through a blowdown preserves ampleness.

## 3. A strict minimum in the restriction cone

Put \(k=K_Y\). The restriction identities in the node-cap construction are
\[
\xi|_S=h_E^*L=\pi^*(E-k)=R+C_E,
\qquad Q|_S=C_E.
\tag{PO10}
\]
Since blowing up a boundary curve subtracts a scalar multiple of that curve from the restricted polarization, there is some \(\delta\in\mathbb Q\) such that
\[
H:=P'|_S
\equiv a(R+C_E)+\pi^*b^*D-\varepsilon C_E-\delta R.
\tag{PO11}
\]
No sign assertion about \(\delta\) is needed. This formula follows by writing \(P'\) as the pullback of \(P_0\) plus its exceptional-divisor terms, and restricting each total transform to \(S\).

For every smooth \((-1)\)-curve \(E'\subset Y\), write \(C_{E'}=\pi^*E'\) for its effective pullback divisor. Adjunction and finite pullback give
\[
kE'=-1,\qquad RC_{E'}=2.
\tag{PO12}
\]
The pullback need not be irreducible for an arbitrary \(E'\); irreducibility is required only for the selected node-cap curve. The following intersection argument applies to the full effective pullback divisor in either case.

For \(E'\ne E\), set \(I=EE'\ge0\). Since \(b\) contracts only \(E\), ampleness of \(D\) gives
\[
(b^*D)E'>0.
\]
Using \((E-k)E=0\), \(E^2=-1\), and (PO11)–(PO12), one obtains the exact difference
\[
\boxed{
HC_{E'}-HC_E
=2\bigl((a-\varepsilon)(I+1)+(b^*D)E'\bigr)>0.
}
\tag{PO13}
\]
The \(-\delta R\) contribution cancels because every class in the comparison family has the same intersection with \(R\).

Thus **the curve selected by the marked endpoint contraction is the unique minimum of the actual ample restriction on the family of pulled-back \((-1)\)-curve classes**. This is a strict ordering, with no normalization of \(H\), no bound for \(H^2\), and no denominator bound for its coefficients.

For the unmodified Coble cap, this also describes the actual scaling walls. Here \(L=-K_B\) is nef, since twice \(L\) is the Halphen pencil. Thus \(\xi\) is nef, and \(c\xi+f^*D\) is ample for \(c>0\) and ample \(D\). The ample divisor \(P_0\) has first reciprocal wall
\[
\tau=\varepsilon/2,\qquad
P_0-\tau S=\beta^*((a-\varepsilon)\xi+f^*D),
\]
which contracts precisely \(Q\), followed by the conic wall
\[
t=a/2,\qquad P_W-tT=f^*D,\qquad t-\tau>0.
\tag{PO14}
\]
With the actual terminal base class \(B_S=\pi^*b^*D\), (PO13) can equivalently be written
\[
HC_{E'}-HC_E
=2(t-\tau)(C_EC_{E'}+2)+B_SC_{E'}.
\tag{PO15}
\]
The boundary increment of the point contraction is \(2C_E\), so these are exactly the actual \(\tau,t,B_S\) in [the pinned cap-scaling identities, (KPM4) and (KPM11)–(KPM18)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-cap-polarized-mmp.md). After additional boundary blowups, the proof uses (PO7) and (PO13) directly and does not claim that the pushforward \(P_0\) is an ample starting divisor for that same MMP.

## 4. Normal matching preserves the ordering

Now begin with both marked node caps and allow arbitrary smooth boundary-curve blowups on them. Let \(Z_-\) and \(Z_+\) be their total effective center divisors on the transported \(S\), counting repetitions. Their resulting normals are
\[
N_-=2R-Z_-,\qquad N_+=2R-Z_+.
\tag{PO16}
\]
The actual internal links have effective total normal defect \(F_{\rm link}\). Normal matching gives
\[
Z_-+Z_++F_{\rm link}\equiv4R.
\tag{PO17}
\]
An effective divisor numerically equivalent to a positive multiple of a single negative curve has that unique effective representative. In this case, write any such divisor as \(cR+D\) with \(R\) absent from \(D\). Intersecting with \(R\) gives \(c\ge4\), since \(DR\ge0\). Intersecting the difference from \(4R\) with an ample class then forces \(c=4\) and \(D=0\). Hence
\[
\boxed{Z_-+Z_++F_{\rm link}=4R\quad\text{as effective divisors}.}
\tag{PO18}
\]
In particular all permitted extra cap centers are actually \(R\), so the ample tests of §2 apply to every normal-matching repair, not merely to repairs that were assumed in advance to use \(R\). This is also the one-root case of [the negative-support normal-matching budget](negative-support-normal-matching-budget.md).

Let \(H_-\) and \(H_+\) be the restrictions of one global ample rational divisor to the endpoint boundaries. The pinned [link-transport theorem, (20)–(22)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-link-polarization-transport.md) supplies
\[
H_+\equiv H_-+L N_- -Z_{\rm pol},
\qquad
0\le Z_{\rm pol}\le L F_{\rm link}.
\tag{PO19}
\]
Both \(N_-\) and \(Z_{\rm pol}\) are supported in \(\mathbb Q R\), so
\[
H_+-H_-\in\mathbb Q R.
\tag{PO20}
\]
This does not replace the two actual endpoint restrictions by an equal class. Instead (PO12) gives the particular equality of differences that is needed:
\[
H_+(C_{E'}-C_E)=H_-(C_{E'}-C_E)
\quad\text{for all }E,E'.
\tag{PO21}
\]

If \(E_-\ne E_+\), the minus cap forces
\(H_-(C_{E_+}-C_{E_-})>0\) by (PO13), while the plus cap forces
\(H_+(C_{E_+}-C_{E_-})<0\). Equation (PO21) contradicts these inequalities. This proves (PO3).

The obstruction occurs already at projectivity with normal matching; no smoothing theorem is used. Conversely, equality of the selected curves is only a necessary condition. The proof does not construct a projective path or smoothing in that case.

## 5. The ordering criterion and a larger rational-ramification subclass

The linear-algebra principle behind the proof is useful beyond one root. Suppose actual transport gives
\[
H_+-H_-\in U\subset N^1(S)_{\mathbb R},
\]
and a common comparison family \(\{C_\alpha\}\) satisfies
\[
u(C_\alpha-C_\beta)=0
\quad\text{for every }u\in U.
\tag{PO22}
\]
Then all pairwise degree orderings in that family agree at the two ends. If the two actual ambient restriction cones force different members to be the unique minimum, the pair is impossible. For a general source path, the always-valid transport space is
\[
U=\mathbb R N_-+
\operatorname{span}_{\mathbb R}\operatorname{Supp}F_{\rm link}.
\tag{PO23}
\]
Knowing only that \(N_-+N_+\) belongs to a negative root span does not remove the first summand in (PO23).

Here is a direct geometric extension. Let \(\pi:S\to Y\) be any smooth canonical K3 double cover of a smooth rational surface whose ramification is a disjoint union of smooth rational curves
\[
R=R_1+\cdots+R_s.
\tag{PO24}
\]
For a \((-1)\)-curve \(E\subset Y\) meeting the branch divisor transversely at two distinct points, form the same node cap by blowing down \(E\), taking \(\mathbb P(\mathcal O\oplus\mathcal O(-K))\), and resolving its anticanonical ordinary double point. The arguments of the preceding cap construction apply without irreducibility of the total branch divisor: locally at the node its equation is still \(z^2=xy\), and the boundary is the given \(S\). Its initial normal is again \(2R\).

Define the ramification intersection profile
\[
\mathbf p(E)=\bigl(R_1\pi^*E,\ldots,R_s\pi^*E\bigr).
\tag{PO25}
\]
Its entries are nonnegative integers and sum to two, by \(R=-\pi^*K_Y\). Normal matching after boundary-curve repairs forces
\[
Z_-+Z_++F_{\rm link}=4\sum_{j=1}^s R_j.
\tag{PO26}
\]
The uniqueness proof is componentwise because the \(R_j\) are disjoint negative curves; alternatively apply the negative-support theorem. Thus all new centers and transport corrections lie in their span.

The ambient section and the fiber \(\ell_p\) remain disjoint from all these centers. A line in \(Q\) can avoid the finite intersection \(Q\cap R\), which consists of the two branch points on \(C_E\). Therefore (PO7) still holds. The polarization now has the form
\[
H\equiv a(R+C_E)+\pi^*b^*D-\varepsilon C_E
-\sum_j\delta_jR_j.
\tag{PO27}
\]
Within the subfamily having profile \(\mathbf p(E)\), the last sum cancels from every degree difference, and exactly (PO13) gives the strict minimum. Transport also preserves these differences by (PO26). We obtain the following extension:
\[
\boxed{
\mathbf p(E_-)=\mathbf p(E_+)
\quad\Longrightarrow\quad E_-=E_+
}
\tag{PO28}
\]
for any projective normally matched path built from these marked node caps and the specified repairs.

In particular, distinct marked curves in an orbit of quotient automorphisms fixing each branch component cannot be paired this way. In the Coble case there is one branch component and the profile is automatically \((2)\), recovering (PO3). Different profiles in the larger subclass are not excluded by this argument.

## 6. Consequences for the common-pencil approach

The preceding optimized-pencil construction showed that individual actual cap realizability does not control the minimum of \(F(C_{E_-}+C_{E_+})\) over common pencils. The current theorem proves that its distinct markings violate a necessary condition from the actual ambient ample cones and link transport. It therefore supplies a concrete additional constraint absent from the individual trace and degree estimates.

There is a direct pencil consequence for the surviving equal-curve case. The class
\[
F_E=R+C_E
\]
is the primitive common genus-one class of the nontrivial-base note, (NB11)–(NB13), and \(F_EC_E=2-2=0\). Thus the two prescribed equal node-boundary maps have
\[
\boxed{m=0,\qquad F_E(C_{E_-}+C_{E_+})=0.}
\tag{PO29}
\]
Whenever these are also the two actual endpoints selected by the global scaling polarization, the vertical common-pencil budget applies. After extra boundary blowups, equality of the initial marked node curves alone is not a proof that every global scaling MMP still selects the original maps; (PO29) is a statement about the specified boundary maps. The ordering theorem itself did not require that extra MMP assertion.

The mechanism does not require a uniformly bounded central polarization, equal endpoint restrictions, a bound on the relative automorphism itself, or any computation of examples. The ambient curves force a strict ordering, and the allowed transport preserves that ordering.

This does not yield a universal bound for \(H=F(E_1+E_2)\) for all conic endpoint pairs. General caps can have larger exceptional configurations, other ambient restriction cones, and normal transport outside the span of a rigid ramification cycle. Nor does the theorem control a marked curve merely from an arbitrary ample class on its K3; it uses the class as the restriction of an actual ample divisor on the particular cap.

All source inputs remain pinned to
[8fd695b4692cba500887221f9a827c61d0c0cb93](https://github.com/TheorySwampland/calabi-yau-threefold/tree/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds), with their existing review status. No unrestricted Calabi–Yau Hodge bound or degeneration construction is claimed.
