# The five-span and common-triple ridges have a real codimension-three contact

On the nine-point five-span ridge, the cyclic quotient minor \(15\) gives an actual boundary where the two real branches of the outer intersection meet. The two physical bracket normals become dependent there. The correct transverse coordinate Jacobian supplies a pole that is invisible in the stripped six-term scalar. At a rational wall fixture the latter is regular and nonzero. This establishes a local contact and a compatibility test; it is not a global proof of either branch's canonical form.

## Real boundary and local ambient equation

Use the moment-curve fixture and replace
\[
 c_5=-c_1+100(2c_6-c_7).
\]
Exact arithmetic gives 99 positive source four-minors. The only zeros are the rank-locus identities and the six minors with labels \(1,5\) and two exterior labels. Set \(T(Y)=Y\cap S\), where \(S=\operatorname{span}(Z_1,\ldots,Z_5)\), on the smooth five-span ridge. This is a two-plane. For every rank-two source lift, \(T\) corresponds to the two-plane of rows supported on labels \(1,\ldots,5\) via the external isomorphism on that coordinate span. The determinant \(H_{15}=[c_1,c_5,u_0,v_0]\) in a fixed exterior basis represents the Plücker minor \(15\) of \(T\), with the overall convention fixed by \(12\). As for \(H_{45}\), each minor \([1,5,i,j]\) equals \(H_{15}L_{ij}(t)\); comparison with \([1,2,i,j]\) forces \(H_{15}\ge0\) for any nonnegative lift. All nonstructural inequalities are strict at the fixture, and the surviving exterior pair minors stay positive locally. Hence a smooth section through the fixture fills this half-neighborhood, even on \(H_{15}=0\). The argument is the same local section and fixed-sign determinant factorization as in the [45 wall](projected-exterior-quotient-wall.md).

There is an ambient graph chart with row pivots on \(Z_1,Z_2\) and two exterior coordinate vectors; the remaining exterior direction has coordinates \(x,y\) in the first two rows \(u,v\). In the five inside coordinates the first two row vectors have \((u_1,v_1)=(1,0)\), \((u_2,v_2)=(0,1)\). Set \(h=v_5\). Then, up to nonvanishing smooth factors, the equations for the three physical brackets are
\[
 p=y,\qquad q=u_5 y-hx,\qquad \ell=u_3y-v_3x
\]
for omitted labels \(1,5,3\), respectively. This is the determinant in the omitted inside coordinate and the unpivoted exterior coordinate. In particular \(h=0\) is the \(15\) quotient wall on the five-span branch \(x=y=0\). At the fixture \(u_5=-1\) and \(v_3>0\). The only physical supports vanishing there are \(1234,2345,1245\): each other support's complement contains a strictly positive source basis, giving a strict Cauchy–Binet term. The exact replay verifies this over the full cyclic adjacent-pair list.

The outer intersection is locally \(y=0,\ hx=0\). Its branches are \(x=y=0\) (five-span) and \(h=y=0\) (common-triple): in the latter the second pivot row lies in \(\operatorname{span}(Z_2,Z_3,Z_4)\). They meet transversely inside the smooth first outer divisor at \(h=x=y=0\). This is their contact in the positive image, not merely a complex solution, since the fixture has a nonnegative lift and the reached common-triple region is the closure proved in the [common-triple description](common-triple-ridge.md).

## Transverse Jacobian and compatibility test

On the open five-span branch with \(h\ne0\), the reduced scalar multiplies the smooth ambient target volume divided by \(p q\), with the bracket scaling in the fiber formula. At fixed tangential coordinates on that branch, \(dp\wedge dq\) is a unit times \(h\,dx\wedge dy\). Thus the twofold **differential-form** residue includes the inverse \(h\); inspecting just the stripped scalar misses it. The exact replay at the wall checks that all six reduced affine root determinants and nonactive factors (including \(Q\)) are nonzero and that their sum with common sign stripped is nonzero. The stripped scalar extends across \(h=0\) from the interior, with the orientation continued from \(h>0\). This gives a nonzero candidate coefficient on the contact, after the explicit transverse Jacobian.

There is also a useful local constraint on the common-triple calculation. Suppose a candidate ambient top form has only simple poles on \(p,q,\ell\) in this chart, and its first \(p\)-residue is logarithmic along the generic five-span branch. Write the top form as \(F\,dy\wedge dx\wedge dh\wedge dV/(y q \ell)\) with \(F\) regular. On \(y=0\), the denominator becomes \(h v_3 x^2\). Logarithmic behavior at generic \(x=0,\ h\ne0\) forces \(F(0,x,h,V)\) to be divisible by \(x\) on the entire patch. Consequently the first residue is a regular coefficient times \(dx\wedge dh\wedge dV/(xh)\). Its two possible orders of further residue at the contact are opposite. This does not assume the canonical recursion, but is conditional on the stated pole control; it specifies a test for any independent common-triple candidate at this contact. The triangle-collapse arguments for the \(23\) and \(34\) walls do not address this crossed pair of branches.

## Full contact residue checked independently on both branches

On the same rational contact fixture now vary three source coordinates:
\[
 c_5\longmapsto c_5+h c_2,\qquad
 c_9\longmapsto c_9-x c_1+y c_2 .
\]
Here \(y=0\) is the first outer cut. The other outer bracket is a nonzero constant times \(hx-y\) or \(hx+y\), according to the signed transverse convention, as follows by the augmented determinant (in this choice the expression is proportional to \(hx-y\)). Consequently on \(y=0\), \(x=0\) is the five-span branch and \(h=0\) is the common-triple branch. The corresponding transverse section is real: the exact check along \(x=2h^2,\ y=h^3,\ h\downarrow0\) verifies the sign of the first nonzero coefficient of every source four-minor.

Recompute the **full four-dimensional fiber** sum on this three-variable slice. For each of the nine pulling fans, compute every affine coefficient by sparse integer determinants, fix its orientation sign on that positive approach, and take the \(y\) residue first. Each contributing denominator on this first cut is a monomial in \(x,h\) times a unit at the contact, verified by comparing the componentwise minimum exponent with the actual support of the leading \(y\)-coefficient. Each of the remaining two branch poles is at most simple term by term. Then take \(x\) followed by \(h\), and separately \(h\) followed by \(x\); selecting the first branch is done in the full fiber formula, not by using the reduced two-dimensional five-span formula for both. There are six nonzero contributions in each order for each fan, with common unsigned-coordinate coefficient
\[
 \frac{4085404189355221764127496248423231}
 {131103428275186025361601549628709339004553743319040000000000000000}.
\]
The ordered differential residues therefore cancel on this slice. The coefficient uses the same suppressed smooth target volume as before. This gives an exact test of the predicted contact compatibility, including both branches at the **same** point. It is not an independent canonical form on the entire common-triple region, or proof of equality at all its contacts.
