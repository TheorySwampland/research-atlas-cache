# Kummer regular lift with the original boundary contact

Research continuation, 2026-10-27 (UTC). The source unit remains pinned at `adaae4f7dae63e75d0921576afbdae399a83a47b`, in `TheorySwampland/lin-pei-divisibility/research/lin-pei-divisibility-2/`. The universal Lin–Pei assertion remains unresolved. This note resolves a presentation issue for the actual fractional source: regularity modulo a relation module does not by itself identify the original regular source or authorize division of a relation witness by the sewing parameter.

## Result

A finite boundary jet records exactly the relation contribution removed from the apparent pole. Once that original contact is fixed, an explicit finite augmented matrix is equivalent to the desired all-order integral source witness. No relation witness is divided by the sewing parameter. The possible changes of regular lift are measured by an exact finite module, namely the sewing-parameter torsion of the complete state/source quotient.

The result has three parts:

1. A finite jet obstruction decides whether the specified boundary contact permits regularization of the complete numerator.
2. The exact ambiguity between compatible contacts is \(Q[x^K]\), computed from the actual integral relation matrix, without replacing its image by a saturation.
3. A block presentation retains the original contact, every source-modulus column, and the original two-dual normalization while applying the branch-local selected-source criterion.

These are statements about a supplied actual finite source presentation. They do not supply new VOA relations or choose a convenient contact in place of the original one.

## Actual Kummer carrier and fixed normalization

Use the actual lower-deck carrier from the pinned [charged fractional source](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-contracted-fractional-carrier.md) and [joint source](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/joint-fractional-source-carrier.md). Thus

\[
m>\max(2n,3)\text{ is prime},\quad d=-(n-s),\quad 0\le s<n,
\]
\[
E=R[x,(1+x)^{-1},y]/(y^m-(1+x)^d),\quad
\mathfrak p=(\pi,x,y-1),\quad A=E_{\mathfrak p}.
\tag{1}
\]

Here \(R\) is a DVR of residue characteristic two or three. The chosen branch is \(y=f(x)=(1+x)^{d/m}\), and

\[
A/x^K A\cong J_K:=R[x]/x^K,\qquad \widehat A_{(x)}\cong R[[x]].
\tag{2}
\]

The preceding branch compiler proves (2) without assuming \(R\) complete. In particular, the reduction of a Kummer scalar is obtained by substituting the fixed Taylor root \(f_K\) and truncating at order \(K\). A branch denominator remains a unit precisely when its value at \((x,y)=(0,1)\) is an \(R\)-unit.

Let

\[
C:A^q\longrightarrow A^r
\tag{3}
\]

be the supplied matrix of actual coupled state/source relations. Original source records modulo \(\pi^{e_i}\) are represented by their explicit modulus columns. Exact free source records have no modulus columns. No source row is omitted.

The given raw source has the form

\[
h_{\mathrm{raw}}=\pi^{-b}x^{-K}u^{-1}N,
\qquad N\in A^r,\qquad u=(1+x)y^2\in A^\times.
\tag{4}
\]

The vector \(N\) is the complete original numerator, including all original inverse-Gram coefficients after its stated common clearing \(\pi^b\), the rational Taylor-subtraction row, physical-placement rows and secondary record. It is not a separate list of independently normalized phase coefficients. The appended constant rows have numerator \(x^KuT\), as in the joint source note.

Put

\[
\boxed{B=\pi^b uC,\qquad Q=\operatorname{coker}_A B.}
\tag{5}
\]

All source-modulus columns are multiplied by \(\pi^bu\) together. This multiplication fixes the desired original equation; it is not a choice to normalize away the original clearing. The desired extra scalar will be denoted by \(\pi^a\), including a prescribed \(a=2\delta\) when the original two-dual scalar is \(c^2=\pi^{2\delta}\).

Branch-unit denominators in (3)–(5) may be cleared by multiplying the entire affected equation, including its target, by the same unit. This is an invertible row transformation over \(A\). The boundary-contact row introduced below is unchanged unless the same specified transformation acts on it.

## The boundary jet and its finite obstruction

Let \(F_1=A^q\), \(F_0=A^r\). The original contact is a specified jet

\[
\beta\in F_1/x^KF_1\cong J_K^q.
\tag{6}
\]

Its entries are coefficients of the actual relation columns. They record which original relation contribution was used at each negative Laurent order. They are not chosen later to minimize the answer. For a supplied \(\beta\), choose its unique polynomial representative \(\widetilde\beta\in R[x]^q\) of degree less than \(K\), using (2).

**Finite contact condition.** A regular lift with this contact exists precisely when

\[
\boxed{\overline N=\overline B\,\beta\quad\text{in }J_K^r.}
\tag{7}
\]

When (7) holds, define

\[
\boxed{V_\beta=\frac{N-B\widetilde\beta}{x^K}\in A^r,\qquad
h_\beta=\pi^{-b}u^{-1}V_\beta.}
\tag{8}
\]

Only the known vanishing numerator is divided in (8). No relation coefficient is divided. The precise identity before passing to a quotient is

\[
\boxed{h_{\mathrm{raw}}=h_\beta+x^{-K}C\widetilde\beta.}
\tag{9}
\]

The second term in (9) is the retained pole contact. It is not an integral formal relation witness and must not be deleted. A physical construction identifying its original regular source with \(h_\beta\) must supply exactly this contact comparison, including the source rows. If it supplies a different contact, the difference is measured below.

For a fixed contact the obstruction is the explicit finite vector

\[
\Delta_\beta=\overline N-\overline B\beta\in J_K^r.
\tag{10}
\]

If it is nonzero, the stated regular lift does not exist. Since \(J_K^r\) is \(R\)-torsion-free, multiplying this same complete contact equation by a finite power of \(\pi\) cannot kill a nonzero \(\Delta_\beta\).

If no contact has yet been supplied, the obstruction to the existence of *some* contact is instead

\[
\boxed{\operatorname{obs}_K(N)=[\overline N]\in\operatorname{coker}_{J_K}\overline B
=Q/x^KQ.}
\tag{11}
\]

Equation (11) is finite but does not select the original contact. Testing only its vanishing would hide the ambiguity described next.

### Finite jet matrix

Substitute the selected root \(f_K\) into \(B\), invert its branch units modulo \(x^K\), and write the resulting matrix over \(J_K\) in the basis \(1,x,\ldots,x^{K-1}\). This gives a literal finite \(R\)-matrix of size \(Kr\) by \(Kq\). Its image, cokernel and compatible contact jets can be calculated by exact DVR linear algebra. The original source-modulus columns yield their actual blocks in this same matrix. No rational-image saturation occurs.

An integral source conversion, such as a literal primary or Hasse-translation \((-2)\)-witness, can provide an actual column or an actual component of \(\beta\). Its stated coefficient and original source record must remain. Such a conversion alone does not authorize division of its witness by \(x^K\).

## Exact ambiguity of a regular lift

Let \(Z=\ker_A B\) be the actual integral syzygy module. Then there is a canonical exact sequence

\[
\boxed{
0\longrightarrow Z/x^KZ
\longrightarrow\ker_{J_K}\overline B
\xrightarrow{\theta_K}Q[x^K]
\longrightarrow0,
}
\tag{12}
\]

where

\[
Q[x^K]=\{q\in Q:x^Kq=0\},\qquad
\theta_K(\delta)=\left[\frac{B\widetilde\delta}{x^K}\right].
\tag{13}
\]

The numerator in (13) is divisible by \(x^K\) because \(\delta\in\ker\overline B\). Changing its representative by \(x^Kw\) changes (13) by \([Bw]=0\), so the map is well defined.

**Proof of exactness.** The first map is injective: if an actual syzygy has the form \(z=x^Kw\) in \(F_1\), then \(0=Bz=x^KBw\); the free module \(F_0\) has no \(x\)-torsion, so \(w\in Z\). If (13) vanishes, write \(B\widetilde\delta=x^KBw\); then \(\widetilde\delta-x^Kw\in Z\), so \(\delta\) comes from the first map. Finally, every class \([v]\in Q[x^K]\) satisfies \(x^Kv=Bz\) for some \(z\in F_1\), and \(\bar z\) maps to \([v]\). \(\square\)

Equivalently, this is the actual finite colon module

\[
\boxed{Q[x^K]\cong (\operatorname{im}B:x^K)/\operatorname{im}B.}
\tag{14}
\]

Formula (14) computes an obstruction. It does not replace the allowed relation image by its colon or by its \(x\)-saturation.

If \(\beta'\) and \(\beta\) are compatible contacts, their difference lies in \(\ker\overline B\), and

\[
\boxed{[V_{\beta'}]-[V_\beta]=-\theta_K(\beta'-\beta).}
\tag{15}
\]

Thus the affine set of compatible jets modulo reduced actual syzygies is naturally identified with

\[
\{v\in Q:x^Kv=[N]\},
\tag{16}
\]

and the latter is a torsor for \(Q[x^K]\) whenever nonempty. The entire module \(Q[x^K]\) is finite over \(R\): it is finite over \(A/x^K\cong J_K\), and \(J_K\) has finite rank over \(R\). It may have an \(R\)-free part as well as \(\pi\)-torsion. A free part can change a finite scalar conductor into an infinite one.

To compute (12) exactly, the reduced *actual* syzygies are essential. The kernel of a truncated or residue matrix can contain nonliftable relations. Given a complete finite set of generators of \(Z\), its image in the finite jet module is generated over \(R\) by their reductions multiplied by \(1,x,\ldots,x^{K-1}\). A Smith calculation of the quotient in (12) then gives the actual free and torsion ambiguity. This is not obtainable by merely discarding every reduced kernel vector.

If only part of the contact is specified by a genuine linear condition \(L\beta=\sigma\), the remaining regular-lift ambiguity is explicitly

\[
\theta_K\bigl(\ker\overline B\cap\ker L\bigr)\subseteq Q[x^K].
\tag{17}
\]

A prescribed partial record determines the regular quotient class only if this image is zero, or if further original data select one of its classes. No arbitrary new contact relation is added by (17).

### Constant actual relation module

If the complete relation matrix is defined over \(R\), with only the common scalar branch unit \(u\) as in (5), then \(Q\) has no \(x\)-torsion. Indeed, after the invertible row multiplication by \(u^{-1}\), it is obtained from a fixed \(R\)-module by adjoining \(x\) and then by the flat étale/local extension to \(A\). Multiplication by \(x\) is injective on a polynomial module with arbitrary coefficient torsion, and remains injective after these flat extensions.

In this case all compatible contacts give the same regular class in the *complete* quotient. This does not make a pole witness integral or change an original free source representative. It does show that constant \(\pi\)-torsion alone does not produce the lift ambiguity; the quotient must retain the original source records before this conclusion is used. For the inherited constant relation module, its existing finite coefficient-extraction theorem remains available. No new finite-span assertion is made here.

## Finite presentation preserving the contact

The desired selected statement is

\[
Cw=\pi^a h_\beta,\qquad w\in R[[x]]^q.
\tag{18}
\]

At the fixed normalization (5), it is \(Bw=\pi^aV_\beta\). Define the finite augmented matrix and original target

\[
\boxed{
\mathcal B_K=
\begin{pmatrix}
B&0\\
I_q&-x^K I_q
\end{pmatrix},\qquad
t_\beta=\binom N{\widetilde\beta}.
}
\tag{19}
\]

**Contact-preserving certificate theorem.** Assuming compatibility (7), the following are equivalent:

1. The original all-order equation (18) has an integral formal witness.
2. \(\pi^a[t_\beta]=0\) in \(\operatorname{coker}_A\mathcal B_K\).
3. After clearing only branch-unit denominators, there are finite vectors \(H,W\) and an element \(g\in E\) with \(g(0,1)\in R^\times\) such that
   \[
   \boxed{
   BH=g\pi^aN,\qquad
   H-x^KW=g\pi^a\widetilde\beta.
   }
   \tag{20}
   \]

The witness in (18) is \(w=\iota(W/g)\). Every original source-modulus column is still present in \(B\), and its original contact coefficient is still present in the second row of (20).

**Proof.** If \(BW=g\pi^aV_\beta\), set

\[
H=g\pi^a\widetilde\beta+x^KW.
\tag{21}
\]

Then both equations (20) follow from (8). Conversely, substitute the second equation of (20) into the first:

\[
x^KBW=g\pi^a(N-B\widetilde\beta)
=g\pi^ax^KV_\beta.
\]

Cancel \(x^K\) in the free target module. This gives the actual regular relation witness, without dividing any source coefficient by \(x^K\). Finite local solutions and integral formal solutions are equivalent by (2) and Krull intersection on the finite cokernel, as in the preceding selected-source theorem. The standard input is [Stacks Project, Lemma 10.51.4, tag 00IP](https://stacks.math.columbia.edu/tag/00IP). Clearing the finitely many local denominators yields the branch unit \(g\). \(\square\)

Changing \(\widetilde\beta\) by \(x^Kz\) changes \(t_\beta\) by \((0,x^Kz)=\mathcal B_K(0,-z)\), so its class is independent of the representative of the *same* contact. Changing contact by the reduction of an actual syzygy also leaves that class unchanged. A general compatible change has the nonzero ambiguity (15) and is not silently allowed.

If the original contact itself has a prescribed nonunit clearing, it must be incorporated by scaling the entire relevant contact row on both sides. Scaling its target alone would change (20). No nonintegral contact is declared integral by this theorem.

### Compact equivalent presentation

The invertible row transformation \((a,z)\mapsto(a-Bz,z)\) identifies

\[
\operatorname{coker}\mathcal B_K\cong F_0/(x^K\operatorname{im}B),
\quad [t_\beta]\longmapsto[N-B\widetilde\beta].
\tag{22}
\]

There is a canonical exact sequence

\[
\boxed{
0\longrightarrow Q\xrightarrow{\ [v]\mapsto[x^Kv]\ }
F_0/(x^K\operatorname{im}B)
\longrightarrow F_0/x^KF_0\longrightarrow0.
}
\tag{23}
\]

The final image of the target is exactly the fixed-contact defect (10). Under compatibility it lies in the first term and corresponds to \([V_\beta]\). Thus one finite presentation keeps both the regularity obstruction and the desired regular source class. It does not invert \(x\), so it keeps the torsion in (12).

The exact conductor is consequently

\[
\boxed{
\kappa_\beta=
\min\{a\ge0:(I_{t_\beta}:\pi^a)\not\subseteq\mathfrak p\},\qquad
I_{t_\beta}=\operatorname{Ann}_E[t_\beta],
}
\tag{24}
\]

using the finite \(E\)-presentation (19) after branch-unit clearing. The stable saturation contained in \(\mathfrak p\) certifies infinite conductor. Restriction of scalars uses the same Kummer companion matrix as the preceding compiler, now on (19), and checks the branch denominator by \(g(0,1)\), not by its norm. Multiplying complete equations by powers of \(1+x\) gives a finite polynomial verification problem.

## Boundary example

All examples below are exact presentation tests, not asserted VOA realizations.

### A quotient-zero pole is not a zero-contact witness

Let \(B=(\pi)\), \(N=\pi\), \(K=1\). The class of \(N\) vanishes in \(Q=A/(\pi)\), but the zero contact has defect \(\Delta_0=\pi\ne0\) in \(A/xA\cong R\). The pole \(\pi/x\) has no integral witness \(\pi w=\pi/x\), even after multiplying both original sides by any finite power of \(\pi\).

The block target \((\pi,0)\) corresponds under (22) to \(\pi\) in \(A/(\pi x)\); its annihilator is \((x)\), whose \(\pi\)-saturation remains \((x)\). This is a finite negative certificate.

The different contact \(\beta=1\) is compatible and gives \(V_1=0\). It has the certificate \(H=1,W=0,g=1\). This records the pole contact explicitly. It is not a proof for the original zero-contact source.

### Changing contact can change zero into infinite conductor

Let \(B=(x)\), \(N=0\), \(K=1\). Every contact is compatible. Contact zero gives \(V_0=0\), while contact one gives

\[
V_1=-1\quad\text{in }Q=A/(x)\cong R.
\tag{25}
\]

The former has conductor zero and the latter has infinite conductor. Both have the same punctured class, since \(Q[1/x]=0\). This is precisely the nonzero \(Q[x]\) in (12).

More strongly, with the same \(B\) but \(N=1\), the punctured class is still zero, yet the jet obstruction (11) is the unit class in \(R\), so no strict contact regularization exists. Replacing the allowed image by its \(x\)-saturation would erase this original data.

### Original modulus changes the exact obstruction

Let \(B=(x,\pi)\), \(N=0\), \(K=1\), and fix \(\beta=(1,0)\). The regular class is \(-1\) in \(Q=A/(x,\pi)\), so its exact conductor is one. A finite certificate at exponent one is

\[
W=(0,-1)^T,\qquad H=(\pi,-x)^T,\qquad g=1.
\tag{26}
\]

The compact target is \(-x\) in \(A/(x^2,\pi x)\), with annihilator \((x,\pi)\). Removing the original modulus column would change the answer to the infinite conductor in (25). Adding it when it is not part of the original source would be equally invalid.

## Finite certificate in the actual scalar phase

Take the allowed scalar phase \(m=5\), \(d=-1\), \(K=2\), and keep

\[
f_2=1-x/5,\qquad
S_2=\sum_{i=0}^{4}y^{4-i}f_2^i,\qquad
r_2=\frac{(1+x)^{-1}-f_2^5}{x^2},\qquad u=(1+x)y^2.
\]

The preceding compiler gives

\[
(y-f_2)S_2=x^2r_2,\qquad S_2(0,1)=5,
\]
\[
r_2=\frac{\frac35-\frac8{25}x+\frac9{125}x^2-\frac{24}{3125}x^3+\frac1{3125}x^4}{1+x}.
\tag{27}
\]

Use the literal modulus relation \(C=(\pi)\), original clearing \(b=0\), and numerator

\[
N=\pi u+y-f_2.
\tag{28}
\]

This has the same degree-three-or-less Kummer numerator format as the actual source. It is an algebraic certificate example, not a claim about the VOA coefficient vectors. Its negative Laurent part vanishes only modulo the original modulus relation. The specified contact \(\beta=1\) is compatible, and

\[
V_\beta=(y-f_2)/x^2=r_2/S_2,
\qquad h_\beta=r_2/(uS_2).
\tag{29}
\]

At exponent one, the branch-preserving finite certificate (20) is

\[
\boxed{g=uS_2,\qquad H=S_2N,\qquad W=r_2.}
\tag{30}
\]

Indeed \(B=\pi u\), so \(BH=g\pi N\), and
\(H-x^2W=\pi uS_2=g\pi\). Every equation is finite in the original Kummer algebra. The branch denominator has value five, a unit at both relevant primes.

The exact formal beginning is

\[
h_\beta=\frac3{25}-\frac4{25}x+O(x^2).
\tag{31}
\]

Thus the exponent is exactly one at both two and three: at two the constant coefficient is a unit; at three the linear coefficient is a unit. The unit constant alone would miss the ternary obstruction. The chosen contact and the original modulus column have not been removed to obtain this finite witness.

## Remaining application

The fourth continuation batch checks the prescribed Taylor row of the actual compiled lower-deck source and proves its free-row regularity, with original relation contact exactly \(\beta=0\); see [Actual contact and native circles](native-circle-contact.md). Thus this particular complete source no longer has an undetermined regular lift. The general theorem above still applies to other representatives and to presentations in which regularity is known only modulo actual relations.

For the actual complete fractional tuple, this supplies a finite procedure: retain the original relation/source matrix, reduce it on the selected Kummer jet, verify the specified contact, and apply (19)–(24). If the contact is only partially known, retain the explicit module (17) instead of silently picking a favorable lift. If no contact is supplied, report (11) and the ambiguity (12) as remaining inputs.

The new primary integral conversion witnesses can enter this procedure as actual columns with their original labels and coefficients. Their uniform translation bounds do not by themselves select a boundary contact or prove the desired critical source relation. The known appended constant rows \(x^KuT\) remain exactly regular with zero pole contact; the earlier compiler already preserves them as \(T\).

The theorem therefore closes the formal regular-lift presentation issue once the actual boundary data are supplied. It does not remove the original inverse-Gram cost, produce a universal coupled VOA relation, or prove Lin–Pei divisibility.

## Reproducible verification

The [batch verifier](../script/check-contact-circle-casimir.py) checks the actual scalar phase (27) in six cases: residue primes two and three and original clearing exponents `b=0,1,2`. It retains the literal modulus column and contact, verifies the finite block identity, and checks the exact extra exponent `b+1` by a unit coefficient of the independent formal expansion. A zero-contact substitution is rejected in every case. The [record](../output/contact-circle-casimir-check.json) also checks the compact annihilators distinguishing infinite conductor from the conductor-one original-modulus example. These finite algebraic fixtures are not asserted VOA realizations.
