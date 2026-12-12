# The nine-dimensional form and its forced branch residue

Supplementary conditional argument, atlas-6. This is independent of the disproof by [real interior](real-interior.md), which already shows that the full-dimensionality hypothesis below fails. This gives an obstruction even under a relaxation of normality that retains a **single** rational residue on each original irreducible boundary divisor, agreeing under pullback with ordinary branch residues. It uses a direct divisor calculation on the nine-dimensional source. It does not presume a formula for the amplitude, a positive geometry theorem for any tile, or a pushforward conjecture. The [actual descent](divisor.md) and the [positive ramification calculation](corank-fold.md) supply the geometric inputs for every positive external matrix of size $10\times8$.

## 1. Model and hypothesis

Let $E=\mathbb C^8$, $U=\langle z_1,z_2\rangle$, $H=E/U$ and $L_i=\langle z_{2i+1},z_{2i+2}\rangle\bmod U\subset H$ for $1\le i\le4$. Use any real data with positive ordered maximal minors. In particular the $L_i$ have dimension two and any three sum directly to $H$.

Take the base $T=(\mathbb P^1)^4$. The $i$-th factor chooses a line in the coordinate pair $2i+1,2i+2$. Write $\mathcal L_i$ for its tautological bundle, $v_i$ for a chosen nonzero vector on it mapped to $H$, and $\hat v_i$ for the corresponding lift in $E/\langle z_1\rangle$. Put
$$
\mathcal F=\mathcal O e_2\oplus\bigoplus_{i=1}^4\mathcal L_i,\qquad
G=\operatorname{Gr}_T(3,\mathcal F).
$$
Number the coordinate summands by $0,1,2,3,4$, with $0$ indexing $e_2$. The source $P\subset G$ is the relative Schubert divisor
$$
V\cap\langle e_2,\mathcal L_1\rangle\ne0,\qquad
\text{equivalently }\quad \Delta_{234}(V)=0 .
$$
Here $\Delta$ refers to the five summands. Thus $\dim P=9$. Over trivializing charts it is a product with the irreducible Schubert hypersurface of three-planes meeting a fixed two-plane in dimension at least one. The singular fibers of the defining equation within each Grassmannian occur where $V$ contains that two-plane, a locus of dimension two in the five-dimensional hypersurface, by the usual rank-three determinant differential. In particular $P$ is integral, normal and Gorenstein by the hypersurface criterion and Serre's criterion.

Map $P$ rationally to $\operatorname{Gr}(4,E)$ by adjoining $z_1$ to the image of $V$ in $E/\langle z_1\rangle$, sending the $0$-th coordinate to $z_2\bmod z_1$ and the other summands to the corresponding row combinations $\hat v_i$. Write $f$ for this map, $W$ for its irreducible image closure, and
$$
F=\{e_2\in V\}\subset P,\qquad D=\{Y\supset U\}\simeq\operatorname{Gr}(2,H).
$$
Then $F$ is an irreducible divisor, a relative $\operatorname{Gr}(2,4)$ over $T$. Its map to $D$ sends a two-plane in four coordinates to its image under the four columns $v_i$. In particular $F\dashrightarrow D$ is generically the four-line transversal cover of degree two. Only this last cover and its simple ramification are needed from the four-line calculation.

Let $P_+$ be the compact locus of nonnegative leaf directions and the nonnegative part of the five-coordinate Schubert divisor, in the coordinates given by nonnegative representatives of the lines. This definition is invariant under positive rescalings. The map $f$ is regular at every point of $P_+$ by positivity, also clear by adjoining $z_1$ and expanding a nonnegative Grassmannian matrix. Let $P_{\rm str}$ be the strict positive cell described in Section 3.

Here $W=F_9$, $D=F_8$ and $S=F_{9,+}$ in [the descent](divisor.md). **For the rest of this note assume for contradiction that the ABL full-dimensional manifold-interior and closure conditions hold throughout the descent, including at $F_{12,+}$ and $F_{9,+}$.** If an isolated lower-dimensional real part is interior in the relative topology, those hypotheses have already failed. No unconditional global identification of the closed region with a sparse source image is used. For the forcing theorem it suffices that
$$
f(P_{\rm str})\subset S\subset f(P_+).
$$
The first inclusion is the last row of the table there. For the second, each region under the stated hypotheses has a dense subset avoiding any fixed proper complex algebraic subset of its ambient irreducible variety. This follows by the real dimension bound and density of the interior.

First consider $F_{12,+}$. A dense subset has $Y\cap U=0$ and satisfies the general recovery conditions in [the four-wall proof](../proof.md). Every such point has a nonnegative source. The four supported source rows supplied by the four vanishing brackets are independent, since each has a nonzero part on its own leaf and zero on the other leaves. Therefore each adjacent pair of source columns is proportional of rank one. Its direction is nonnegative up to rescaling, since replacing a nonzero member of the pair in a nonzero maximal minor by its neighbor introduces no ordering sign. Retaining a nonzero column in each pair produces a nonnegative four-plane in the ordered six-coordinate space. Consequently the point comes from four nonnegative leaf directions and a nonnegative $\operatorname{Gr}(4,6)$ core. The image of that family is compact, using representatives of the leaf directions with coefficients summing to one. Hence the same lift exists for all $F_{12,+}$.

Now take a general real point of $S\subset F_{12,+}$ with the inverse in (3) of [the descent](divisor.md). The recovered four-plane $B$ in $H$ must agree with the completion from that nonnegative lift. In fact every completion with the four incidences lies in both recovered five-spaces and thus equals their intersection. The leaf lines and the six-coordinate core are then unique. The condition $z_1\in Y$ gives a coloop on the first coordinate, and after removing it the remaining three-plane is nonnegative. Its projection to $H$ contains $v_1$ and has dimension three, by the generic chart of $W$. This is precisely the indicated Schubert condition on the three-plane. Thus the point belongs to $f(P_+)$. Compactness and density prove the second inclusion.

## 2. A divisor calculation for the map

**Lemma.** The map $f$ is birational and is a local algebraic isomorphism at the general point of every prime divisor of $P$ except $F$. The target is smooth at these general images.

**Proof.** Write $B=\langle v_1,v_2,v_3,v_4\rangle\subset H$. For the summation map $\bigoplus_i L_i\to H$, the kernel $K$ has dimension two and its four coordinate projections $K\to L_i$ are isomorphisms. Transport $\langle v_i\rangle$ back to a line $\ell_i\subset K$ using these isomorphisms. A linear dependence among the chosen vectors is a nonzero kernel element whose projections lie on all four chosen lines. Thus $\dim B<4$ occurs exactly when all $\ell_i$ coincide, of codimension three in $T$.

Suppose henceforth that $\dim B=4$. Choose a complementary vector $w_i$ in each $L_i$, and write $\alpha_i=w_i\bmod B$ in the two-dimensional space $H/B$. Including $w_i$ among the generating vectors removes the constraint on the $i$-th projection of the kernel element. Thus $\alpha_i=0$ (equivalently $L_i\subset B$) occurs precisely when the other three $\ell$'s coincide, of codimension two. Including $w_j,w_l$ removes two constraints, so $\alpha_j,\alpha_l$ are dependent precisely when the two complementary $\ell$'s coincide.

Work away from $F$ and these exceptional subsets. Projection modulo $U$ yields a three-plane
$$
A=\pi_H(Y)\subset B,\qquad v_1\in A .
$$
Here $V$ is the graph over $A$ of a map to the $0$-th summand. For fixed leaf parameters, $A$ varies through all hyperplanes of $B$ containing $v_1$, and the graph functionals vary freely. If $v_j\notin A$ for $j\in\{2,3,4\}$ then the image of $L_j$ in $H/A$ is a two-plane containing the line $B/A$, and its image in $H/B$ is $\langle\alpha_j\rangle$. When two such indices $j,l$ have independent $\alpha_j,\alpha_l$, intersecting the two projected planes in $H/A$ recovers $B/A$, hence $B$. Then $B\cap L_i$ recovers every leaf parameter. The map $\mathcal F_t\to E/\langle z_1\rangle$ is injective, so $Y/\langle z_1\rangle$ recovers $V$.

Failure of this recovery has codimension at least two in $P\setminus F$. If $A$ contains two of $v_2,v_3,v_4$, this already imposes two independent linear conditions on the hyperplane parameters. If it contains exactly one, failure imposes the further independent condition of proportionality of the other two $\alpha$'s, of codimension one in $T$. If it contains none, failure requires all three $\alpha_2,\alpha_3,\alpha_4$ to be proportional, forcing equality of all four $\ell$'s, excluded above.

The recovery operations are regular on the stated rank opens in $W$. All identifications used in the inverse hold on a dense open and hence wherever these regular inverse maps are defined, by separatedness. Thus these points have isomorphic source and target neighborhoods. Normality of $P$ supplies smoothness at the general points of its prime divisors. $\square$

For positive leaf directions the four $v_i$ are independent, and the $\alpha_i$ are pairwise independent in $H/B$. For instance in the affine chart $v_i=z_{2i+1}+t_i z_{2i+2}\bmod U$ one can use $w_i=z_{2i+2}\bmod U$ and expand $\det(v_1,v_2,v_3,v_4,w_i,w_j)$ using the positive external minors. Every nonzero term has the same sign. The same conclusion at endpoints follows by changing the complementary vector. In particular this inverse applies on the whole strict source cell described below.

## 3. Allowed poles and the canonical class

Let $P^\partial$ be the reduced union of the eight vertical divisors at the endpoints of the four leaf parameters and the horizontal components cut on $P$ by
$$
\Delta_{012},\quad \Delta_{123},\quad \Delta_{340},\quad \Delta_{401}.
$$
These four restrictions have no common divisorial components and each has multiplicity one on every one of its components. To see this, take the complementary two-plane in the five coordinates with alternating column signs, so its ordered minors are the complementary three-minors up to a common factor. Write its columns as $c_0,\ldots,c_4$. The equation of $P$ is $p_{01}=0$, and the four displayed minors become $p_{34},p_{04},p_{12},p_{23}$. On the open part where $c_0,c_1$ are nonzero, they are proportional. There $p_{04},p_{12}$ impose collinearity with $c_4,c_2$ respectively, and $p_{34},p_{23}$ impose their own ordinary rank-one conditions. These are distinct reduced irreducible codimension-one conditions, by choosing a nonzero representative of the shared column and working on the full-rank matrix space. The remaining possible components come from $c_0=0$ and $c_1=0$. At the former the local coordinate $c_0=\lambda c_1$ gives a simple factor $\lambda$ in $p_{04}$ only, and at the latter the symmetric calculation gives a simple factor in $p_{12}$ only. Simultaneous vanishing of $c_0,c_1$ has codimension three. In particular $c_0=0$ is exactly $F$.

The strict positive cell has all leaf coordinates positive and all ordered dual minors other than $p_{01}$ positive. Its complement in the nonnegative region is contained in $P^\partial$. Indeed, if the four indicated minors are nonzero on the nonnegative locus, the column vectors $c_0,c_1$ are nonzero positive multiples and the distinct successive directions of $c_1,c_2,c_3,c_4$ occur in order in an angular interval shorter than $\pi$, since $p_{04}>0$. Thus all other required minors are positive. This also proves openness in the smooth real source at those points.

Write $h_i=c_1(\mathcal L_i^*)$, $h_0=0$, and $A_G=c_1(\det\mathcal S^*)$ for the universal three-plane bundle on $G$. In divisor class notation, $\Delta_{abc}$ is a section of class $A_G-h_a-h_b-h_c$. The relative tangent bundle $\mathcal S^*\otimes(\mathcal F/\mathcal S)$ yields
$$
K_G=-5A_G+\sum_{i=1}^4 h_i,\qquad
K_P=(-4A_G+h_1)|_P .
$$
The horizontal sum has class $(4A_G-h_1-2\sum_i h_i)|_P$ and the vertical sum has class $2\sum_i h_i$. Consequently
$$
K_P+P^\partial\sim 0 .
$$

**Forcing theorem.** Suppose $\eta$ is a nonzero rational nine-form on $W$. Assume it has at most simple poles on the smooth locus along the actual boundary divisors of $S$ and none elsewhere on the smooth locus. Impose **no** order condition over the singular locus. Then
$$
\operatorname{div}_P(f^*\eta)=-P^\partial .
$$
In particular any such form is forced up to one nonzero scalar.

**Proof.** A prime divisor other than $F$ maps by a general local isomorphism by Section 2. If its image is an actual boundary divisor, take the Zariski dense real part of that divisor carrying the boundary and restrict to the general inverse open. The inverse of any such boundary point is the unique lift in $P_+$, by the inverse formulas. More explicitly, the rational inverse composed with $f$ is the identity wherever both are regular, including all positive preimages over that open. A lift in the strict positive cell would give an entire real neighborhood in $S$, a contradiction. Thus the source divisor has a dense subset in $P^\partial$ and is a component of it. This gives the required order bounds away from $F$.

Choose a rational nine-form $\theta$ on $P$ with $\operatorname{div}\theta=-P^\partial$, using the linear equivalence above. Then $h=f^*\eta/\theta$ has no divisorial poles on $P\setminus F$. It is regular there by normality. We show that **every** regular function on this open set is constant.

Write $\mathcal B=\bigoplus_i\mathcal L_i$ and let $p:C\to T$ parametrize hyperplanes $\mathcal A\subset\mathcal B$ containing $\mathcal L_1$. In detail, $C=\operatorname{Gr}_T(2,\mathcal B/\mathcal L_1)$ and $\mathcal A\subset p^*\mathcal B$ is the universal rank-three inverse image. The graph description identifies $P\setminus F$ with the total space of the vector bundle $\mathcal A^*$ over $C$. This description is in the abstract five-coordinate source and works even when the images of the four leaf vectors in $H$ become dependent. Hence
$$
H^0(P\setminus F,\mathcal O)=
\bigoplus_{m\ge0}H^0(C,\operatorname{Sym}^m\mathcal A)
\ \subseteq\
\bigoplus_{m\ge0}H^0(T,\operatorname{Sym}^m\mathcal B)
=\mathbb C .
$$
The inclusion uses the bundle injection and $p_*\mathcal O_C=\mathcal O_T$. Each summand in $\operatorname{Sym}^m\mathcal B$ for $m>0$ has strictly negative degree in at least one $\mathbb P^1$ factor and no positive degree in any factor. Thus $h$ is a nonzero constant, which proves the assertion. $\square$

The valuation of $F$ has center above the generic point of $D$ on the normalization of $W$, since the map to $D$ is dominant and normalization is finite. That center has codimension one. The two discrete valuation rings agree inside the common function field, as one dominates the other. Consequently the determined order and residue along $F$ really are those of the normalized branch divisor.

In particular one can see the residue explicitly. Use finite leaf coordinates $t_i$ as in Section 2 and the chart $\Delta_{023}\ne0$ on $P$. In the abstract leaf coordinates write $V=\langle e_2+xv_1,I\rangle$ and represent the two-plane $I$ by columns $I_i$ with
$$
(I_2,I_3,I_4,-I_1)=
\begin{pmatrix}1&0&-a&-c\\0&1&b&d\end{pmatrix}.
$$
These are affine nine-space coordinates, since the echelon row with $0$-th pivot has zero coefficient on the fourth leaf by the Schubert equation. The four horizontal minors above become $d,x,a,bc-ad$. Thus for a nonzero constant $C$ the forced form is
$$
f^*\eta=C\left(\bigwedge_{i=1}^4\frac{dt_i}{t_i}\right)
\wedge\frac{da\wedge db\wedge dc\wedge dd}{a d(bc-ad)}
\wedge\frac{dx}{x}.
$$
Indeed the quotient by the displayed product has zero divisor on this affine space, hence is constant. Taking the right-hand residue at $x=0$ gives precisely the product of the four interval forms and the usual $\operatorname{Gr}(2,4)$ form up to that scalar. Its value is immaterial for the obstruction.

## 4. Failure of descent and of a single induced orientation

At any smooth point of $F$ off all other components of $P^\partial$, the divisor assertion makes $\rho=\operatorname{Res}_F f^*\eta$ regular and nowhere zero. In particular it has order zero at the generic point of any ramification divisor there. Suppose $g=f|_F:F\dashrightarrow D$ has a simple ramification divisor $R$ meeting that open, mapping onto a divisor $J$ of $D$. For every nonzero rational eight-form $\tau$ on $D$,
$$
\operatorname{ord}_{R}g^*\tau=2\operatorname{ord}_{J}\tau+1 .
$$
Indeed local uniformizers are related by $s=u r^2$ for a unit $u$, and seven independent residue coordinates remain separable. Differentiation contributes one order. Hence $\rho$ cannot equal $g^*\tau$ for **any** $\tau$. This refutes the common-residue prescription even if one allows arbitrary nonzero constant rescalings. It is independent of all choices of sign. At positive ramification points in the strict part of $F$ the hypothesis of avoidance of the other components holds, since $c_1,c_2,c_3,c_4$ have all their ordered minors positive and the leaves are positive.

There is also an orientation obstruction if one attempts to identify both collars with the same oriented boundary in $D$. Write the open real source away from $F$ as
$$
V=\langle e_2+xv_1, I\rangle,\qquad x>0,\qquad I\in\operatorname{Gr}_{>0}(2,4)
$$
in the abstract five coordinates, with positive leaf parameters. Indeed $\Delta_{0ij}=\Delta_{ij}(I)$ and $\Delta_{1ij}=x\Delta_{ij}(I)$ for $2\le i<j\le4$, while $\Delta_{234}=0$. Conversely these coordinates follow by intersecting with the four leaf summands and using the Schubert condition. This is connected and extends in smooth coordinates to the strict part of $F$ by $x=0$. For $x>0$ its projected three-plane $A$ is $\langle v_1,I\rangle$ and contains none of $v_2,v_3,v_4$, by strict positivity of the complementary two-minors. The inverse in Section 2 therefore applies throughout this cell. Any orientation on the actual interior of $S$ induces one fixed choice on this connected open cell. The two collars approaching a real simple fold of $g$ from its two positive preimages thus carry the **same** source orientation convention, including the same choice of inward coordinate $x$. The two local maps on $F$ to the reached side of the fold have opposite orientation signs, by the local form $(r,b)\mapsto(r^2,b)$. Their induced orientations on the same real open subset in $D$ are opposite. They cannot both be that of a single oriented boundary pair in $D$.

For the application, [the fold calculation](corank-fold.md) gives the required ramification meeting the strict part of $F$. It also identifies the regularized real region of $D$ locally near this point. Indeed $S$ contains the strict image and is closed, and every preimage in $P_+$ near the central point is in the chart $x\ge0$ with the four leaf parameters and $I$ strict, by the unique central lifting and compactness. This proves the local real-region hypothesis of that calculation. Thus the branch locus $s=0$ there is a genuine divisor of the next real boundary. Even a trace convention for the residue would fail here. The forced residue $\rho$ is regular at the fold and therefore its trace has no pole at $s=0$, by the explicit two-sheet formula in that calculation. ABL requires a nonzero residue on that next divisor.

The default [ABL assumptions of §2.1 and Appendix A](https://arxiv.org/pdf/1703.04541v2) already include normality. Even dropping normality while requiring ordinary branch residues to agree with a single rational form on the original divisor fails by the parity calculation. If one instead replaces the original boundary variety by the separate divisor over it on a blowup, as contemplated in [Lam, *An invitation to positive geometries*, Definition 1 and Remark 3](https://www.samuelfhopkins.com/OPAC/files/proceedings/lam.pdf), the required child has changed. The argument here does not disprove positive geometry in that modified convention.
