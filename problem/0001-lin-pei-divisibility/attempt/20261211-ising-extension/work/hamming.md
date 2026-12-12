# The Hamming frame distinguished by the regular extension

Use [the regular construction](regular.md) with $m=8$, starting with an Ising vector with nontrivial Miyamoto involution in a VOA $V$ of the [problem](../../../problem.md). Write $Z=Z_8$, $D=\dim V_n$ and $Z_V=P(j)$. All choices of splitting and of complementary totally singular subspace in that construction are allowed.

**Result.** Inside the Hamming code VOA in $Z$ consider the original eight Ising vectors and their images in the other two frames under $D_4$ triality. For any original axis $e$ and any axis $e'$ of either other frame, put
\[
 T_e=\operatorname{Tr}_Z \tau_e q^{L_0-8n},\qquad
 s_e=\dim (Z_{8n})^{\tau_e=-1}.
\]
Then
\[
 T_e-T_{e'}=\frac{h^8}{16}(w^8-u^8-v^8),\qquad
 \boxed{s_e-s_{e'}\equiv 8(D/3)^8\pmod {64}}. \tag{1}
\]
In particular odd $D$ is equivalent to exact valuation three for the difference of the two negative multiplicities. On every grade this difference is divisible by eight.

Independently of parity the two traces first differ at a weight
\[
 1\le m\le 4n+2r+1\le 6n-1,\qquad
 r=-\operatorname{ord}_{x=0}U(x),\qquad fw=U(f^{24}). \tag{2}
\]
Here $r$ can be negative. Thus the two involutions are never conjugate in $\operatorname{Aut}Z$, even allowing conjugacies that do not preserve the code VOA. In particular a triality moving the original frame cannot lift. This is an obstruction to using that symmetry to prove $4\mid\dim Z_{8n}$. It does not prove evenness of $D$.

The [centralizer test](#a-restriction-on-the-centralizer-and-normalizer) and [the fixed-complement condition](#a-necessary-fixed-complement-for-the-linear-group) use actual group actions to constrain Ramond parity. The [affine symmetry calculation](#choice-of-extension-and-affine-symmetry) establishes independence of the choices in the construction and exhibits a finite group of order $43008$. The polynomial and ramification calculations following the twisted trace formula use only functions.

## The frame and the central sign

Write $U_F=(F^{\otimes 8})^{\rm even}=V_{D_4}$, using [boson–fermion correspondence and the coset description](https://arxiv.org/pdf/1704.03678#page=6). Its four modules are the vacuum, vector and two half-spin modules. The currents of $U_F$ act through $\operatorname{Spin}(8)$ on $X$ by exponentiating their zero modes on each grade. The kernel element $z=-1$ of the vector representation acts by the sign on $X/Y$. Indeed the integral charges of the four pairs of fermions occur on $Y$ and the half-integral charges on the all-spin summands. Equivalently a $2\pi$ rotation in one plane acts as $z$. The other two nonidentity central elements $y,zy$ cover the negative identity in the vector representation. Both act by fermion parity on $Y$.

On $X$, the eight original Miyamoto involutions are all $z$. The corresponding involutions from the other two frames are respectively $y,zy$. To justify the triality description, the $H$ action on $U_F$ is conjugation by the vector signs indexed by $H^\vee$. These signs have an elementary abelian lift to $\operatorname{Spin}(8)$. Products of four Clifford generators for the negative positions square to one and lifts commute since the supports intersect evenly. Lift a basis and use its products. In each of the three eight-dimensional representations this subgroup acts by the regular representation. For the two spin representations this follows because a nonidentity product of four generators is conjugate to its negative by a product with one index inside and one outside its support.

Diagram triality of $D_4$ acts on the level-one affine VOA and permutes the three nonvacuum modules. After applying any diagram symmetry to the lifted subgroup, its vector action is therefore again the regular representation. A change of orthonormal eigenbasis, with determinant adjusted by one sign if necessary, restores the original action of $H$ on $U_F$. Thus the adjusted symmetry preserves $U_F^H=M_{H_8}$. This also gives the usual [triality construction of the Hamming frames](https://www.sciencedirect.com/science/article/pii/S0021869399982546). The Ising sign on each simple $U_F$-module for the transformed frame follows by transporting that for the original frame, hence by permuting $z,y,zy$. The two extra frames are distinct from one another and from the original one already by the signs on these modules. This step only acts on $U_F$ and its modules.

## The twisted trace

For $b\ne0$ in $H$ we prove that all 24 Ising signs have trace zero on every grade of each selected $X^H$-constituent of $X(b)$.

For an axis $d$ in these frames the operator defined by its Ising sign on $X(b)$ implements the automorphism $\tau_d$ of $X$ there up to the usual freedom of a scalar. Here $b$ fixes $d$ and the sign is defined by ordinary Ising modules. For detail, the twisted Jacobi identity against $\operatorname{Vir}(d)$ has no twist. Project a twisted field between fixed Ising copies with fixed complementary weights $a_2,a_3$, taking its input states from a copy of complementary weight $a_1$. Multiplication by $x^{a_1+a_2-a_3}$ in the field variable $x$ gives an ordinary Ising intertwiner. The Jacobi identity is unchanged. The derivative property follows by comparing the total degree formula with
\[
 [L_0^d,Y(v,x)]=Y(L_0^d v,x)+xY(L_{-1}^d v,x).
\]
In particular Ising fusion multiplies the signs. This reasoning also shows that the sign commutes with all the $U_F$ fields, since $\tau_d$ fixes $U_F$ pointwise. Operators implementing $c\in H$ on $X(b)$ preserve the Ising energies.

By [the spin-set calculation](regular.md#twisted-trace), in the original frame every summand of $X(b)$ has spin set one of the two hyperplanes $i(b)=0,1$. For $c$ independent of $b$, choose $i,j$ in that spin set on which $c$ takes opposite signs. The compression of the fermion bilinear zero mode preserving all individual Ising energies is invertible there and anticommutes with $c$, as in that calculation. It commutes with the sign of $d$, which commutes with $U_F$. Thus inserting $c$ alongside the sign gives zero trace. The operator of $b$ itself is scalar on every ambient grade. It remains to treat the sign alone on the full $X(b)$.

### Original frame

Choose $t\in H^\vee$ with $t(b)=1$. Translate the fermion indices by $t$ and change $W$ parity on one index of each pair transposed by $b$. This gives an automorphism of $Y$ commuting with $b$, since its commutator on the superalgebra is total parity. The translation is a product of four swaps in $\operatorname{SO}(8)$, hence lifts to $X$. The four $W$ signs lift as well. They are a product of four fermion signs with four simultaneous $F,W$ parity changes in the original paired factors. The latter are characters of the simple-current extension over $D_0^{\otimes8}$, acting by $(-1)^{x_i}$ at position $i$ on the summand indexed by the even word $x$ in $L$, with value one on the generator $P^{\otimes 8}$.

On $X$ the commutator of a lift with $b$ is either one or $z$. A fermion rotation by $\pi$ in a plane spanned by two original indices of opposite $b$ signs has commutator $z$ with $b$, since $b$ inverts the rotation and its square is $z$. It fixes the axes. Thus the lift can be chosen, after this correction, to commute with $b$ while still translating the axes. Its operator on $X(b)$ interchanges the two spin sets and preserves the total grade. Each original axis consequently has zero sign trace there.

### The two other frames

Let $\epsilon$ be either $y$ or $zy$. We show that the trace of $b$ on $X(\epsilon)$ vanishes. [Twisted modularity under $S$](https://arxiv.org/pdf/q-alg/9703016#page=50) then gives the same for the trace of $\epsilon$ on $X(b)$. The actions commute on $X$ since $b$ acts on the fermion currents by an inner automorphism and $\epsilon$ is central in $\operatorname{Spin}(8)$.

For this calculation conjugate $b$ by a fermion rotation so that its fermion action is the same permutation of four pairs as on the $W$ factors. This is possible since both orthogonal involutions have two four-dimensional eigenspaces. Such conjugation fixes $\epsilon$. On $Y$ we now have the simultaneous permutation of the original paired factors. In particular it permutes the summands over $D_0^{\otimes8}$ by permuting the words $x$, both in $Y$ and on the translate by $P^{\otimes8}$.

Choose four orthogonal coordinate planes inside the two $b$ eigenspaces and let $J_1,\ldots,J_4$ be the corresponding currents normalized to have norm one and vector charges $\pm1$ on their planes. Pick signs so that
\[
 K=\tfrac12\sum_{\ell=1}^4 \pm J_\ell,\qquad
 \exp(-2\pi i K_0)=\epsilon .
\]
Changing a single sign toggles the two possible lifts. By [Li's shift, Proposition 3.1 and (3.1)–(3.2)](https://arxiv.org/pdf/1501.05094#page=8), $X(\epsilon)$ is realized on $X$ with shifted energy $L_0+K_0+1/2$ and shifted Cartan charges $J_{\ell,0}\pm1/2$. This is an ordinary twisted module since on each of the four lattice modules the shift completes the square in its momentum and the complementary multiplicities are bounded below. The original $b$ implements its action unchanged since it fixes $K$. The two original $z$-eigenspaces are preserved by $b$ and by the shifted grading.

* On the original $z=+1$ space, all shifted charges are half-integral. The shifted zero modes of the fermion currents give a representation of $\mathfrak{so}_8$ on each shifted grade, since $\epsilon$ acts trivially on these currents. A $2\pi$ rotation acts by $-1$ in each coordinate plane and hence in any plane by conjugacy. Rotation by $\pi$ in a plane joining a positive and a negative eigenvector of $b$ is inverted by $b$. Thus it anticommutes with $b$ and proves vanishing on this space.
* On the original $z=-1$ space, take two indices $i,j$ exchanged by the simultaneous permutation. Let $a$ be the original rotation by $\pi$ in their plane, and $\delta$ the character $(-1)^{x_i+x_j}$ on both sets of summands over $D_0^{\otimes8}$. Then $b\delta b^{-1}=\delta$, whereas $bab^{-1}=a^{-1}=za$. The product $a\delta$ fixes every fermion current, so preserves the shifted grading. It anticommutes with $b$ on this space.

These two vanishings complete the twisted trace calculation, including the projection to a constituent.

## The untwisted contribution

For $\epsilon=y,zy$ the trace on $X/Y$ is zero because the simultaneous $F,W$ parity change at a single paired index conjugates $\epsilon$ to $z\epsilon$. It acts on the currents by a reflection, reversing one rotation in a plane decomposition of $\epsilon$. With any $b\ne0$ inserted, each of $z,y,zy$ also has zero trace on $X/Y$ by the bilinear compression for two different $b$ signs. On $Y$ the twining trace with $b\ne0$ is unchanged by fermion parity, since there are four positive and four negative signs.

Thus with $L_b$ as in [equation (9)](regular.md#twisted-trace), independent of nonzero $b$, we have
\[
 \begin{aligned}
 16T_e&=(fw)^8+(gu)^8-(hv)^8+14L_b,\\
 16T_{e'}&=g^8w^8+f^8u^8+14L_b .
 \end{aligned}
\]
The Jacobi identity $f^8-g^8=h^8$ gives the first formula of (1).

## The critical congruence

Let $\xi=j^{1/3}=E_4/\eta^8$ with leading term $q^{-1/3}$. The numbers $t_i=f^8,-g^8,-h^8$ are the three roots of
\[
 t^3-\xi t-16=0 .
\]
Indeed they sum to zero, have product $16$ since $fgh=\sqrt2$, and $\xi=(f^{24}-16)/f^8$. By [the Laurent polynomial calculation](regular.md#the-elliptic-point),
\[
 Q=w^8-u^8-v^8=\sum_i\frac{U(t_i^3)^8}{t_i}.
\]
This is a polynomial in $\xi$, since the root product is a nonzero constant. Multiplying $\xi$ by a cube root of unity multiplies all roots by its inverse up to permutation, so $Q=16\xi P_*(j)$. In fact $P_*\in\mathbb Z[j]$. With $w=A+B$, $u=A-B$, $v=\sqrt2 R$, the coefficients of $Q$ are divisible by $16$. Comparing successive leading powers in $Q/(16\xi)$ proves integrality.

At $\xi=0$ the derivative of each root is $1/(3t_i)$. With $a=U(16)=2P(0)/3$ and $a_0=a/2\in\mathbb Z$ this gives
\[
 16P_*(0)=24a^7 U'(16)-a^8/16,\qquad
 P_*(0)=a_0^7(192U'(16)-a_0).
\]
The derivative $U'(16)$ is integral because $[x^{-j}]U$ is divisible by $2^{12j+1}$ for $j>0$. Moreover
\[
 \frac{T_e-T_{e'}}{16}
 =\frac{h^8\xi}{16}P_*(j),\qquad
 \frac{h^8\xi}{16}
 =E_4\prod_{\ell\ge1}\left(\frac{1+q^\ell}{1-q^\ell}\right)^8
 \equiv 1\pmod{16}.
\]
This already proves the eight-divisibility on every grade. Taking constants modulo eight and using [the full-level constant-term identity](reduction.md#两个常数项恒等式) gives
\[
 \frac{s_e-s_{e'}}{8}
 =-\operatorname{CT}\frac{T_e-T_{e'}}{16}
 \equiv -P_*(0)\equiv a_0^8\equiv (D/3)^8\pmod8.
\]
Here $P(0)\equiv D\bmod24$ and $3\mid D$ by the Ising trace.

## A bound on the first different grade

Write $x=h^8/f^8=16q^{1/2}+\cdots$. The three arguments $t_i^3$ are now
\[
 a(x)=\frac{16}{x(1-x)},\qquad
 b(x)=-\frac{16(1-x)^2}{x},\qquad
 c(x)=-\frac{16x^2}{1-x}.
\]
Consider three rational functions
\[
 A_1=U(a(x))^8,\qquad
 A_2=-\frac{U(b(x))^8}{1-x},\qquad
 A_3=-\frac{U(c(x))^8}{x}.
\]
Their sum is $f^8Q$. The highest exponent of $U$ is $2n$, by its vacuum term. Its lowest exponent is $-r$ with $r\le n-1$ by $U(-h^{24})=2C$ and positivity of the first spin weight in $V$.

First we show that the sum is nonzero. Otherwise $R_0=-A_3/A_1$ and $1-R_0=-A_2/A_1$ would have the form
\[
 R_0=x^{-1}F_0(x)^8,\qquad 1-R_0=(1-x)^{-1}F_1(x)^8
\]
with rational $F_i$. At $x=0$ the order of $R_0$ is $-1\bmod 8$, so $R_0$ is nonconstant. Let $l$ be its degree. Among the preimages of $0,1,\infty$ all local degrees outside $0,1,\infty$ are divisible by eight. Consequently at most $3+(3l-3)/8$ distinct points lie above the three values. Riemann–Hurwitz gives at least $3l-(2l-2)=l+2$, hence $l=1$. Then $R_0$ has a simple pole at zero, whereas the order of $1-R_0$ there is divisible by eight. This is impossible.

The three $A_i$ are linearly independent. The first and third have different orders at zero. A unique relation line would be stable under all permutations, since $x\mapsto1-x$ exchanges the last two entries and $x\mapsto1/x$ exchanges the first and third with common factor $-x$. The only stable line in the three-coordinate permutation representation is the constant line. This would give the excluded vanishing sum.

Put
\[
 L=48n-1,\qquad d=16(n-r)-1,\qquad
 B_i=x^{16n}(1-x)^{16n}A_i,\qquad B_0=B_1+B_2+B_3 .
\]
The $B_i$ are polynomials viewed as sections of $\mathcal O(L)$ on $\mathbb P^1$. At $0,1,\infty$, respectively, $B_3,B_2,B_1$ vanish to order $d$ and the other two are nonvanishing. This follows by substitution, counting order at infinity as $L$ minus the polynomial degree. Away from these three points each zero of $B_1,B_2,B_3$ has multiplicity divisible by eight.

If $m$ is the first ambient weight where the traces differ, $B_0$ vanishes to order $k=2m-1$ at each of $0,1,\infty$. At zero this follows from $A_1+A_2+A_3=16(T_e-T_{e'})/x$ and the order $1/2$ of $x$ in $q$. At the other two points use the same substitutions $1-x,1/x$, which preserve the sum of the sections up to an invertible factor in the corresponding local frames.

The Wronskian of $B_1,B_2,B_3$ is a nonzero section of $\mathcal O(3L-6)$. In local coordinates it is the determinant of the three columns and their derivatives of order one and two. Coordinate changes give the cube of a differential, and changes of frame give the cube of the section factor by triangularity. Nonvanishing follows from linear independence over $\mathbb C$, for instance by choosing a basis with distinct degrees.

At each of $0,1,\infty$ use a basis consisting of $B_0$, the section vanishing to order $d$ and one nonvanishing $B_i$. The Wronskian order is at least $k+d-3$. Elsewhere each zero of multiplicity $u$ in an original column contributes at least $u-2\ge 3u/4$ to the order, with these bounds additive also for coincident zeros. Thus
\[
 3L-6\ \ge\ 3(k+d-3)+\frac94(L-d),\qquad
 k\le \frac{L-d}{4}+1=8n+4r+1 .
\]
This proves (2). In particular there can be no equality of the two sign representations through weight $6n-1$.

## A restriction on the centralizer and normalizer

The trace computation also gives a group-theoretic test. Let $J\le\operatorname{Aut}Z$ be generated by the 24 Miyamoto involutions, using $J$ here for a group rather than the single module label in the construction. Let $B\cong H^\vee$ denote the quantum symmetry group, which acts on the summand from $X(b)$ by evaluation at $b$. Write
\[
 N=N_{\operatorname{Aut}Z}(J),\qquad G=C_{\operatorname{Aut}Z}(J).
\]
The group $J$ is elementary abelian of rank five. For odd $D$ the following are necessary.

* On the critical representation, exactly the 28 characters of $J$ nontrivial on $B$ have odd multiplicity. The representation identifies $B$ and the original frame coset in $J/B$ intrinsically. In particular $N$ preserves them.
* The full centralizer $G$ is a direct product of $J$ with a subgroup. In particular $J\cap [G,G]G^2=1$.
* Every involution of $N/J$ has a lift of order two in $N$. More strongly, if $g\in N$ has $g^2\in J$ and induces $\alpha$ on $J$, then $g^2\in(1+\alpha)J$, in additive notation on $J$.
* For any subgroup $L$ of $N$, if a character $\chi$ of $J$ nontrivial on $B$ is fixed by $L$, then $\chi$ is trivial on $J\cap [L,L]L^2$. Thus even one violation for one character suffices for even $D$.

Here the powers of a group denote the subgroup generated by the indicated powers. There is no finiteness assumption on $N$ or $G$.

To prove the claims, the signs commute because they fix the code algebra pointwise. Pairwise products in the original frame give precisely $B$ by the spin-set rule. These are all automorphisms fixing $X^H$ pointwise, since the extension is a direct sum of eight distinct simple currents and such automorphisms act by characters. On $X^H$ the restrictions of the 24 signs are just $z,y,zy$. The three nontrivial joint characters of these restrictions give
\[
 \begin{array}{c|c}
 \text{kernel in }\langle z,y\rangle&\text{character of the space in }X^H\\ \hline
 \langle z\rangle & h^8(w^8-u^8)/32\\
 \langle y\rangle & 8C^8\\
 \langle zy\rangle& 8C^8 .
 \end{array} \tag{3}
\]
Indeed the first space is the projected fermion-odd part of $Y$, with zero trace before projection at every nonidentity element of $H$. The other two result by dividing the all-spin character $128C^8$ by eight for the projection and then by two by vanishing of the $y$ trace. All three are nonzero. This gives the rank of $J$. Within each transformed frame the same spin-set rule applies to the transformed bilinears because the adjusted triality fixes the $H$ action on $U_F$. Thus the three frames give the three complete nonidentity cosets modulo $B$.

For $b\ne0$ all three nonidentity signs modulo $B$ have zero trace on the corresponding summand of $Z$ by the twisted calculation. Thus the four characters with restriction $b$ to $B$ have **equal** graded multiplicity. At weight $8n$ each multiplicity is
\[
 \frac{1}{32}\operatorname{CT}\big(M_b(\tau)+M_b(\tau+1)\big)
 =\operatorname{CT}(C^4)
 \equiv \operatorname{CT}C\equiv D/3\pmod2 . \tag{4}
\]
Here $M_b(\tau)=16C(\tau/2)^4$. Frobenius gives the first congruence and the last is [the partial energy identity](ising.md#reduction-to-the-spin-sector).

At $b=0$ the last two spaces of (3) have critical dimensions $8\operatorname{CT}C^8\equiv8D/3\bmod16$. The first has dimension zero modulo $16$, by (1) since $s_e-s_{e'}$ is the difference of one spin dimension and the first dimension. The remaining trivial multiplicity is even since $\dim Z_{8n}\equiv 2D\bmod4$. For odd $D$ the even characters are therefore precisely the annihilator of $B$. Its unique nonzero member with multiplicity divisible by $16$ cuts out the original frame coset together with $B$ in $J$. This proves intrinsic recognition.

Distinct $J$-character spaces in $Z_{8n}$ are orthogonal for the invariant symmetric form and each is nondegenerate. For any of the 28 odd characters $\chi$, determinant on the $\chi$-space gives a sign homomorphism on its stabilizer in $N$ which restricts to $\chi$ on $J$. This proves the last assertion. The 28 characters span $J^\vee$, so five independent ones give a retraction $G\to J$. As $J$ is central in $G$, this proves the direct product assertion.

Finally, if $g^2\in J$ the fixed subspace of $\alpha$ on $J^\vee$ has dimension at least three since $(1+\alpha)^2=0$. It is spanned by its elements outside the two-dimensional annihilator of $B$. Each such fixed character vanishes additively on $g^2$ by the determinant assertion. Taking annihilators gives $g^2\in(1+\alpha)J$. Multiplying $g$ by an element of $J$ therefore gives an involutory lift whenever its coset has order two.

## A criterion for every Ramond grade

Put $\nu(R)=\min_m v_2(\dim R_m)$, over the Ramond multiplicities in [the Ising commutant](ising.md). For any one of the 28 characters $\chi$ in (4),
\[
 \boxed{\min_j v_2\!\left(\dim (Z_j)_\chi\right)=4\nu(R).} \tag{5}
\]
Indeed the complete series of that character space is the integer-power part of $C(q^{1/2})^4$, by the calculation of (4). The minimum valuation among coefficients of $C=\chi_\sigma R$ is $\nu(R)$ because the Ising factor has unit leading coefficient. Divide $C$ by $2^{\nu(R)}$ and reduce modulo two. The fourth power after substitution of $q^{1/2}$ is the reduced series with argument $q^2$, which is nonzero and has only integer powers. This proves (5).

Consequently an odd multiplicity in **any** Ramond grade gives the centralizer splitting and the involutory lift property above, by applying the determinant argument at a suitable ambient grade. For a stronger conditional test, suppose a subgroup of the stabilizer in $N$ of some such $\chi$, containing $J$, has the property that every finite-dimensional orthogonal representation with $J$ acting by $\chi$ has dimension divisible by $32$. Then (5) gives $\nu(R)\ge2$, hence $12\mid D$ by the Ising trace. These criteria require actual information about symmetry groups.

The same test costs only a divisor of eight in the length-four construction. More precisely, in $Z_4$ take $J_4$ generated by the four original axes' signs and $B_4$ its rank-two quantum subgroup. The sign on the untwisted all-spin space is nontrivial, since that space has projected character $2C^4$. Thus $J_4$ has rank three. In the original-frame argument above the translation and the pairwise choice of $W$ signs now each involve an even permutation or an even number of signs, so the same construction works. For each nonzero $b$, the two spin sets again have equal character, including after projection by the vanishing with independent $c$. Consequently for each of the six characters nontrivial on $B_4$ its series is the integer-power part of $C(q^{1/2})^2$, and its minimum valuation is $2\nu(R)$. The centralizer and involutory lift conclusions again follow from one odd Ramond grade, since the fixed subspace on $J_4^\vee$ for an involution has dimension at least two and the annihilator of $B_4$ has dimension one. If the analogous orthogonal representations for even one of these six characters have dimensions divisible by eight, then $\nu(R)\ge2$ as before.

## A central sign that fails to lift in length four

In the length-four construction the fermion current group is $\operatorname{Spin}(4)$. Either lift $y$ of $-I$ in its vector representation commutes with $H$ on $X$, since the two-sign changes defining $H$ on the fermions act on the current algebra by inner automorphisms. Thus $y$ acts on $X^H$. This action has **no lift to $Z_4$**, for either choice of complementary totally singular subspace.

Indeed, fix $0\ne b\in H$. The two positive and two negative fermion indices for $b$ give two planes with normalized currents $J_+,J_-$. On $X(b)$ the operator
\[
 A=\exp\big(\pi i(J_{+,0}\pm J_{-,0})\big)
\]
implements $y$, choosing the relative sign appropriately. This follows from the zero-mode commutator for the two $b$-fixed currents, exponentiated grade by grade. Each plane contains its even two-fermion algebra $V_{2\mathbb Z}$ as a $b$-fixed algebra. The charges in its modules are in $\tfrac12\mathbb Z$, and their energy is half the charge squared modulo $\mathbb Z$. The spin-set rule makes one plane spin-spin with energy $1/8\bmod1$ and the other plane free of spin labels with energy $0$ or $1/2\bmod1$. Thus exactly one charge is strictly half-integral, and $A^2=-1$.

An element $c$ independent of $b$ reverses orientation on each plane. Its operator on $X(b)$ conjugates $A$ to $A^{-1}=-A$. In particular $A$ sends the selected joint $H$-character space to one with opposite $c$-eigenvalue. Conjugation preserves the other labels up to characters, since $y$ commutes with $H$ on $X$ and the implementing operators are unique up to scalars. The distinct joint character spaces are inequivalent $X^H$-modules, and precisely one from this $b$ is selected. Any lift to the extension must preserve its module support, proving the claim.

There are exactly two complementary totally singular subspaces in this rank-two situation. Relative to one complement they are graphs of the two alternating maps from $H$ to $H^\vee$. The induced action of $y$ fixes the untwisted labels because $y$ commutes with $H$ on $X$. It must therefore interchange the two complements. By uniqueness of the simple-current extension, the two resulting length-four VOAs are isomorphic via an isomorphism restricting to $y$ on $X^H$.

## Choice of extension and affine symmetry

All choices in the two finite extension steps of the length-eight construction give isomorphic $Z$ with the original eight axes preserved. More precisely, there is an actual finite subgroup
\[
 1\longrightarrow J\longrightarrow \Gamma
 \longrightarrow \operatorname{AGL}(H^\vee)\longrightarrow 1,\qquad
 \Gamma\le\operatorname{Aut} Z, \tag{6}
\]
where the last map is the permutation action on the original eight axes. The order of $\Gamma$ is $43008$. No splitting of (6) is asserted.

### Action on the two choices

The first choice is a lift of $H$ from $Y$ to $X$. Two choices differ by a character into $\langle z\rangle$. A sign change of an even set $d$ of the eight fermions lifts through $\operatorname{Spin}(8)$. Its commutator with $b\in H$ on $X$ is
\[
 z^{\sum_{i\in d}i(b)} .
\]
Indeed a product of Clifford generators for $d$ is conjugated by the fermion sign action of $b$ by exactly this sign. Equivalently decompose $d$ into pairs and use inversion of the rotation by $\pi$ in a pair of opposite signs. Any linear functional on $H$ is obtained this way using two indices or the empty set. Thus all splittings are conjugate, and the remaining even sign changes are the codewords. Since $H_8$ consists of the affine functions on $H^\vee$, these are $d(i)=i(u)+\epsilon$ for $u\in H$, $\epsilon\in\mathbb F_2$.

Fix the splitting. The second choice is a totally singular complement to the electric labels $H^\vee$ in the quadratic module of $X^H$. The quotient by the electric labels is naturally $H$. Indeed tensoring a constituent from $X(b)$ by an electric label $\ell$ shifts its $H$-character by $\ell$. Its conformal spin changes by the factor $(-1)^{\ell(b)}$, since $b$ acts up to scalar by $\exp(2\pi i L_0)$. Thus the polar pairing identifies this coset with $b$. Once one complement is fixed the others are graphs of alternating maps $H\to H^\vee$, that is, maps $D$ for which $(Db)(b)=0$ for all $b$.

For the pure fermion code sign at $d(i)=i(u)$, either lift $a_u$ centralizes $H$. Its induced action translates this set of complements by
\[
 (D_u b)(c)=\det(u,b,c)\quad\text{over }\mathbb F_2 . \tag{7}
\]
To see this, $a_u$ fixes the electric labels since it commutes with $H$ on $X$. We compute its action on the $H$-characters in $X(b)$ by commuting the implementing operators of $a_u$ and $c$. Suppose $u,b$ are independent. Of the four selected fermions two have positive and two negative $b$ signs. Pair them inside each of these two sets and take rotation by $\pi$ on both planes. The plane currents are $b$-fixed, so their zero modes exponentiate on $X(b)$ to an implementing operator. Changing the direction of one rotation toggles the lift on $X$. Exactly one of these planes has spin-spin labels by the spin-set rule. As in the length-four calculation the product of rotations squares to $-1$ on $X(b)$. If $c$ is independent of $u,b$, it reverses both planes, sending this operator to its inverse. If $c$ lies in their span, it preserves both plane orientations. This gives the sign in (7). For $u=b\ne0$, pair the four selected indices in the one negative $b$ block. Any $c$ preserves both orientations or reverses both, and here the square of the product is $+1$ since both planes have the same spin status. For $b=0$ the characters are fixed. The central signs $z,y,zy$ do not translate the complements, since the respective Ising signs implement them on $X(b)$ and commute with all $H$ operators. This also handles $u=0$ and the constant part of a codeword.

The eight maps $D_u$ are distinct and exhaust the alternating maps. Thus the pure fermion code signs modulo the central signs act simply transitively on the eight complements. Every nonconstant code sign fails to lift to the extension for a fixed complement, even though it fixes the code VOA pointwise. On the other hand it identifies two different extensions by uniqueness of simple-current extensions over the base. Together with the initial splitting correction this proves the asserted independence of choices.

### Realizing the affine permutation

Use $L\in\operatorname{GL}(H)$ and $t\in H^\vee$. For an even set $d$ of extra fermion signs, let the signed permutation of the tensor superalgebra act by
\[
 F_i\longmapsto (-1)^{d(i)} F_{i\circ L^{-1}+t},\qquad
 W_j\longmapsto (-1)^{t(Lj)} W_{Lj}.
\]
A sign here denotes parity on the factor, and the tensor permutation includes its super sign. These transformations form a group and normalize the $H$ action on $Y$. Conjugation sends $b$ to $Lb$ up to total parity on the superalgebra, the same extra bit $t(Lb)$ occurring in both factors.

They all lift from $Y$ to $X$. The fermion permutations are even, since translations are products of four transpositions and linear transvections are products of two. These and the even fermion sign changes lift by rotations. The $W$ permutations here are also even. A simultaneous permutation on the paired factors preserves the labels of the simple-current extension, and to lift a $W$ permutation alone one can then undo the fermion permutation by a rotation. Finally the even $W$ signs lift as in the original-frame calculation.

For any desired affine permutation correct the lift first by an even fermion sign change so that it normalizes the specified splitting of $H$. Then correct the action on the selected complement by one of the code signs (7). Both corrections fix the original axes individually. The resulting automorphism on $X^H$ preserves the extension support and therefore lifts to $Z$. Here the lifting implication follows by transporting the extension and applying its uniqueness over the base.

Take all lifts to $Z$ of the restrictions of the transformations just described that preserve both choices. They form a group $\Gamma$. In the kernel of the frame action we must have $L=1,t=0$, leaving a pure even fermion sign. To preserve the splitting its support must be a codeword, and to preserve the complement it must be constant by (7). Thus on $X^H$ the kernel consists of central signs, all of which occur there by the Ising involutions. The pointwise stabilizer of $X^H$ in $\operatorname{Aut}Z$ is $B$. This gives exactly $J$ in (6).

### Commuting lifts of the translations

The restriction of (6) to the translation group $H^\vee$ **does split**. The preimage of the translations is isomorphic to
\[
 \left((C_2^3\times C_2^3)\rtimes C_2\right)\times C_2, \tag{8}
\]
where the indicated $C_2$ swaps the two copies of $C_2^3$.

To prove this, conjugate by a fermion rotation taking the character basis to the Fourier basis so that the action of $H$ on $Y$ is simultaneous translation of the original pairs $(F_j,W_j)$ indexed by $H$. The matrix has entries $2^{-3/2}(-1)^{i(j)}$ for $i\in H^\vee$ and $j\in H$. Adjusting one eigenvector sign if necessary makes this an element of $\operatorname{SO}(8)$. On $X$ choose the lifts acting by the ordinary simultaneous permutation on $P^{\otimes8}$. This choice exists because the subextension by this single label over $D_0^{\otimes8}$ is isomorphic over the base to the one inside $V^{\otimes8}$. The two lifts differ by a sign there, and the ordinary permutation determines one since the ratio of two actions on this irreducible summand is scalar and must preserve the nonzero product into the base. It gives a group action by uniqueness. This choice suffices by the conjugacy of splittings proved above.

For $t\in H^\vee$ let $k_t$ be the extension character acting by $(-1)^{\sum_j t(j)x_j}$ on the label $x\in L$ and by $+1$ on $P^{\otimes8}$. They form a group $K_0$ commuting with $H$ because the words $x$ have even weight. On $Y$ these are the simultaneous paired parity changes at the positions $t(j)=1$. Back in the character basis their fermion permutations are translations by $t$, possibly with extra signs of even support from the determinant adjustment. Their $W$ action is the required linear parity. Thus $H\times K_0$ is elementary abelian of order $64$.

Every nonidentity element of this group has type zero on $X$ and positive twisted lowest weight. We verify this on $bk_t$.

* If $b\ne0$ and $t(b)=0$, choose a function $s$ on $H$ with $s(j+b)+s(j)=t(j)$. Conjugation of $b$ by the extension character defined as above with $s$ in place of $t$ gives $bk_t$. Apply [the ordinary translation calculation](regular.md#twisted-trace).
* If $b=0$ and $t\ne0$, the trace of $k_t$ is $(fw)^4(gu)^4$. The all-spin summands cancel in pairs by the nontrivial extension character and the remaining product comes from the four positive and four negative signs. Its $S$ transform is $(fw)^4(hv)^4$, with half-integral exponents and ordinary lowest weight at least four.
* If $t(b)=1$, the trace is
\[
 (fw)(2\tau)^4 + a C(2\tau)^4 .
\]
Here $(fw)(2\tau)$ means evaluation before taking the fourth power. The paired parity cancels the super permutation sign on every pair exchanged by $b$, giving the first term on $Y$. There are sixteen invariant all-spin summands, indexed by unions of the four exchanged pairs. Each contributes a sign times $C(2\tau)^4$ by irreducibility over $D_0^{\otimes8}$ and the order-two relation. The sign on $P^{\otimes8}$ is positive. Thus $a$ is the sum of sixteen signs and is greater than $-16$. The $S$ transform is
\[
 (fw)(\tau/2)^4+\frac a{16}(gu)(\tau/2)^4 .
\]
The two series agree in half-integral exponents and are opposite in odd quarters. Both parts occur by the vacuum and the free fermion of weight $1/2$. Since the transform is proportional to one involution-twisted character, only one residue modulo $1/2$ can survive. Thus $a=16$, giving type zero and ordinary lowest weight $6n$.

By [the indicator argument for the second extension](regular.md#the-second-extension), $X^{H\times K_0}$ therefore has elementary abelian simple-current group. Its extension to $X^H$ corresponds to the subspace $K_0^\vee$ of untwisted characters trivial on $H$. The support of $Z$ over $X^{H\times K_0}$ is a subspace containing $K_0^\vee$. Indeed the simple modules of the intermediate extension restrict to the orbit sums for this subspace, and the support of the second extension is their inverse image in its orthogonal space. Thus the entire group $K_0$ of characters of $K_0^\vee$ lifts at once to $Z$, by choosing a linear extension of characters from $K_0^\vee$ to the support. This proves the splitting over translations.

For clarity, write $B_t$ for the quantum symmetry corresponding to $t$, and choose signs $z_0,y_0$ in $J$ restricting to $z,y$ on $X^H$. Let $\widetilde k_t$ be the commuting lifts. They centralize $B$ and satisfy
\[
 [\widetilde k_t,z_0]=B_t,\qquad
 [\widetilde k_t,y_0]=B_{\lambda(t)} .
\]
The first identity follows from the permutation of the original axes. For the second, every element of (6) fixes $J/B$ under conjugation, since its fermion transformation is in $\operatorname{SO}(8)$ and so fixes the three central signs on $X$. The map $\lambda$ is linear and equivariant for $\operatorname{GL}(H)$, by conjugating these identities in $\Gamma$. Changes of lifts by elements of $J$ or changes of $y_0$ by elements of $B$ have no effect. The linear group acts on $B$ in its action on differences of original axes, the same as on the translation parameters. Hence $\lambda$ is zero or the identity, since the common fixed space of the stabilizer of $t\ne0$ is its line. Replacing $y_0$ by $y_0z_0$ if needed makes the second commutator trivial. The commuting groups generated respectively by the $\widetilde k_t$ and by the $\widetilde k_tB_t$ are then interchanged by $z_0$, and $y_0$ contributes the direct factor of order two. This proves (8).

## A necessary fixed complement for the linear group

Keep the Fourier basis and the simultaneous splitting used to prove (8). Use the same prescription on $P^{\otimes8}$ to lift simultaneous permutations by $L\in\operatorname{GL}(H)$ to $p_L$ on $X$. These lifts form a group and normalize $H$, so they act on the eight complements used in forming $Z$.

**Conditional result.** If just one Ramond grade of the seed has odd dimension, the action of the $p_L$ has a unique fixed complement. Thus failure to have a fixed complement for this specific action implies $2\mid\dim R_m$ for all $m$. Fixing the complement supplies lifts of the individual $p_L$ to its VOA. A group splitting over the linear group would require an additional argument.

Choose any origin in the torsor of complements. Identify its translations with $H$ by (7). Conjugation by $p_L$ acts on those translations by $L$, since the determinant is invariant over $\mathbb F_2$. Thus the induced permutations are
\[
 x\longmapsto Lx+u(L),\qquad u(LM)=u(L)+L u(M).
\]
In the Fourier basis the code sign of (7) at $v\in H$ becomes a pure fermion translation $T_v$ of the paired indices. Choose its lift $a_v$ through $\operatorname{Spin}(8)$.

Suppose $L$ is a transvection. Put $v=u(L)$, which belongs to $\ker(1+L)$ by the cocycle identity. The corrected transformation $a_v p_L$ preserves the chosen origin. Any lift $g$ to $Z$ belongs to $\Gamma$ and has $g^2\in J$. Suppose $v\notin\operatorname{im}(1+L)$. In the vector action the commuting involutions $T_v,L$ have negative dimensions $4,2$ respectively. Their product has no fixed index, since $Li+v=i$ has no solution, so has negative dimension $4$. Their common negative dimension is therefore one. In the spin group the lifts anticommute up to $z$, by the Clifford sign rule on simultaneous orthogonal eigenvectors. This computes the conjugation by $p_L$ as well, since its action on the fermion currents is the one induced by $L$. We have $a_v^2=p_L^2=1$, so
\[
 (a_v p_L)^2=z .
\]
Every element of $gJ$ then has square restricting to $z$ on $X^H$, since the restrictions of $J$ there are central signs fixed under conjugation by $a_v p_L$. This contradicts the involutory lifting criterion following (5). Thus $u(L)\in\operatorname{im}(1+L)$ for every transvection.

For the elementary matrices $L_{ij}=1+E_{ij}$ this says $u(L_{ij})=c_{ij}e_i$. For $i,k$ distinct and different from $j$, the product $L_{ij}L_{kj}$ is a transvection with image line of $1+L_{ij}L_{kj}$ generated by $e_i+e_k$. The cocycle identity forces $c_{ij}=c_{kj}$. Hence $u(L_{ij})=(1+L_{ij})x_0$ for the vector $x_0$ whose $j$th coordinate is that common coefficient. The elementary matrices generate the full linear group, so $x_0$ is a fixed complement. The difference of two fixed complements would be an invariant vector, proving uniqueness.

## Rigidity of a possible exchange of the spin frames

Every automorphism of $X^H$ lifts to $X$. Indeed the seven nonidentity electric labels all have weight-one states, the bilinears with the specified nonzero difference of indices. Every constituent from a nontrivial twist has lowest weight at least $8n+2(1-n)>1$. Thus the support of $X$ over $X^H$ is intrinsic, and extension uniqueness gives the lift.

**Conditional result.** Suppose an automorphism of $Z$ preserves the code VOA and exchanges the two spin frames, preserving the original frame as a set. Then $W^{\otimes8}$ has an automorphism outside the subgroup generated by permutations and separate automorphisms of the eight factors. This is a necessary condition. No factorization hypothesis on $\operatorname{Aut}(W^{\otimes8})$ is automatic here.

Indeed the frame action normalizes $B$, hence preserves $X^H$. Lift its restriction to an automorphism $p$ of $X$. It normalizes $H$, which is the group fixing $X^H$ pointwise. It preserves $z$ since the original axes on $X$ all give this involution. Therefore it preserves $Y$. It conjugates the involutions $y,zy$ on $X$ to one another by the assumed exchange of the axes.

The action on $Y$ lifts to the tensor superalgebra $F^{\otimes8}\otimes W^{\otimes8}$. Its odd part is the unique nonintegral simple module in the hyperbolic plane for $Y$ in [the first extension](regular.md#the-first-extension). Thus the intertwiner can be rescaled to preserve the odd-odd product, exactly as for the order-two bosonic extension. The two lifts differ by total parity. The lift preserves the sum of the frame stress tensors, so preserves each tensor factor $F^{\otimes8}$ and $W^{\otimes8}$, as the zero-energy spaces for the complementary and frame stress tensors respectively. The action on $F^{\otimes8}$ is orthogonal on the generating fermions. Its determinant must be $-1$, since a proper rotation would centralize $y,zy$ on $X$ under conjugation of the fermionic current zero modes.

Assume the action on $W^{\otimes8}$ is a permutation $\pi$ together with separate automorphisms $\phi_j$. Since $p$ normalizes $H$, conjugation by the lift sends a translation of $W$ indices by $b$ to translation by $Lb$, possibly times global $W$ parity, for some $L\in\operatorname{GL}(H)$. Thus $\pi(j+b)=\pi(j)+Lb$, and $\phi_{j+b}$ differs from $\phi_j$ by the parity raised to a bit depending only on $b$. This bit is linear in $b$. Consequently the $W$ action is a product of an even affine permutation, an even number of parity changes and a diagonal automorphism.

Each of these $W$ operations alone lifts to $X$. Only the diagonal operation requires more explanation. Acting by one automorphism on $W$ preserves $D_0$ in $F\otimes W$ and fixes its unique nonintegral label. It can interchange the two remaining nonzero integral labels. In eight paired copies the all-spin generator is then either unchanged or shifted by the all-ones word, which is even. Thus the support over $D_0^{\otimes8}$ is preserved, giving a lift. To match its restriction on $Y$ exactly, any character discrepancy on the subgroup $L$ of even words in the first extension can be extended to a character of the full extension support.

It remains to see why a pure improper fermion rotation cannot lift to $X$. The fixed algebra for $\langle z,y\rangle$ is $U_F\otimes (W^{\otimes8})^{\rm even}$. Its module group is pointed by the same indicator argument as for $H$. In detail, each nonidentity central sign is implemented by a norm-one shift of the fermionic Cartan lattice, one vector or one of two spin weights. The twist has half-integral weights by Li's formula, with positive lowest weight. The vacuum fermion module shifts to a nonzero coset, and every other term has strictly positive complementary energy. This follows directly on $Y$ from the odd $W$ weights for the vector term and on $X/Y$ from the strictly positive Ramond weights for all eight $W$ factors.

The two simultaneous eigenspaces in $X/Y$ are distinct self-dual simple currents over this tensor algebra, paired with the two half-spin labels of $U_F$. Their complementary simple modules must differ. Otherwise their fusion would pair the vector module with the complementary vacuum, whereas the product is the vector module paired with $(W^{\otimes8})^{\rm odd}$. Here tensor product fusion applies since both factors of the regular tensor algebra are regular. A pure improper fermion rotation exchanges the half-spin labels while acting trivially on the complementary algebra. It therefore cannot preserve the extension support. Factoring out the preceding $W$ operations from $p$ would supply exactly such a lift, a contradiction.

## Formal check and scope

On the formal input $U=2$, one has $w=2/f$, $u=2/g$, $v=2/h$ and $P_*(j)=-1$ by the elementary symmetric functions of the roots. The trace formulas give constant coefficients $30$ and $46$, respectively, and $s_e-s_{e'}=8$ for the formal critical dimension $90$. This checks the normalization of (1). This input has no VOA vacuum of the required pole order, so (2) is not being applied to it.

In the regular family, equality of just the critical sign multiplicities modulo $16$ would suffice for even $D$ and hence $4\mid\dim Z_{8n}$ by [the regular reduction](regular.md). The nonconjugacy proved here prevents obtaining that equality from an ambient exchange with the original frame. Even an exchange of the two spin frames with one another would preserve both multiplicities in (1).
