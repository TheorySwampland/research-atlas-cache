# Connected-shore cuts give an exact quotient rank and automatic compatibility

## Result

After revealing the red graph, a blue source-separating cut with two connected shores has a particularly simple law. If its physical marks use \(k\) revealed connected classes, its projected source trace is uniform on all odd vectors on those classes. Its cycle trace has rank exactly \(k-1\). If the red source class occurs among the marks, the root-unit matching event is automatically compatible and has probability exactly \(2^{1-k}\).

This replaces an affine feasibility test by a concrete graph certificate. It can be much cheaper than fixing every blue cycle variable, and is sharp on a serial ladder. No critical-scale probability for obtaining such a small-class cut is proved here.

## 1. Fixed data and physical meaning

Let \(K\) be the connected blue FK source graph with sources \(c\ne d\). Conditional on the fixed data, the remaining blue odd graph has law
\[
\eta=\gamma+\xi,
\qquad \xi\sim\operatorname{Unif} Z(K),
\qquad \partial\gamma=e_c+e_d,
\]
with arithmetic modulo two. Let \(\mathcal C\) be the components of a known background graph, with distinguished component \(S\) containing both red sources. Isolated vertices are retained as singleton classes. The revealed red odd graph supplies such a background. Any larger background is also allowed if its revealed data leave the conditional blue cycle law uniform; in particular the result only uses the stated conditional law, not a parity condition on the background edges.

Choose a blue cut \(A\), with \(c\in A\), \(d\notin A\), before drawing \(\xi\). Mark each crossing edge \(e\in\delta_K A\) at one of its actual endpoints \(m(e)\). Let \(\ell(e)\in\mathcal C\) be its background class. The aggregated trace is
\[
Y(\eta)=\sum_{e\in\delta_K A}\eta_e e_{\ell(e)}.
\]
If \(o\) denotes the class \(S\), then
\[
Y(\eta)=e_o
\quad\Longrightarrow\quad
\text{the two blue sources join the red sources in the physical union}.
                                                               \tag{QR1}
\]
Indeed, the union component containing \(S\) is a union of whole background classes. Summing the trace over those classes gives one. Every occupied crossing edge and its mark lie in that union component together. Handshaking for the blue cut therefore says this component contains \(c\); it then also contains \(d\), since the blue odd graph has exactly these two sources. This proof permits marks on either shore and permits neutral red components to mediate joining.

## 2. An arbitrary cut: reduce the rank to a marked graph

Delete all crossing edges and contract each connected component of \(K\setminus\delta_K A\) to one vertex. The remaining crossing edges form a connected bipartite multigraph \(H\). Let \(s,t\) be its vertices containing \(c,d\). They are distinct and lie on opposite sides of its bipartition. Let \(J\) be the set of used background labels, and define
\[
\partial_H:\mathbb F_2^{E(H)}\to\mathbb F_2^{V(H)},
\qquad
M:\mathbb F_2^{E(H)}\to\mathbb F_2^J,
\quad Me_e=e_{\ell(e)}.
\]
The crossing restriction of \(Z(K)\) is exactly \(Z(H)=\ker\partial_H\). To lift a vector in this kernel, pair its odd incident vertices inside each deleted-edge component using a spanning tree there. The even incidence at the contracted vertex is precisely the condition for that extension to exist. The kernel of the crossing restriction consists of the cycle spaces internal to those components, so every fiber has the same size. The same argument with source boundary gives a uniform affine crossing law
\[
x\sim\operatorname{Unif}
\{x:\partial_Hx=e_s+e_t\},
\qquad Y=Mx.                                                   \tag{QR2}
\]
In particular the exact trace rank can be computed without constructing the full cycle space of \(K\):
\[
\boxed{
r=\dim MZ(H)
=\operatorname{rank}\begin{pmatrix}\partial_H\\M\end{pmatrix}
 -( |V(H)|-1).
}                                                               \tag{QR3}
\]
This follows by restricting the stacked map to the kernel of its first component. If a root label is unused, the root-unit event is impossible. Otherwise its affine compatibility has the following source-path-independent test.

For every pair of potentials \(\lambda\in\mathbb F_2^J\) and \(f\in\mathbb F_2^{V(H)}\) satisfying
\[
\lambda_{\ell(uv)}=f(u)+f(v)
\quad\text{for every edge }uv\in E(H),                         \tag{QR4}
\]
require
\[
\lambda_o=f(s)+f(t).                                          \tag{QR5}
\]
Then \(e_o\) is in the affine trace support if and only if (QR5) holds for all pairs satisfying (QR4). To prove this, a label functional \(\lambda\) annihilates \(MZ(H)\) exactly when its edge pullback \(M^T\lambda\) is a cut coboundary \(\partial_H^Tf\). On any crossing chain of boundary \(e_s+e_t\), its value is then \(f(s)+f(t)\). Orthogonality characterizes membership in the affine trace image. When compatible, the root-unit probability is exactly \(2^{-r}\).

Thus disconnected shores can impose extra parity-potential constraints. A small rank alone does not remove those constraints.

## 3. Two connected shores: the complete quantitative certificate

Assume now that both induced graphs \(K[A]\) and \(K[A^c]\) are connected. Such a cut is a bond. Write \(m=|\delta_K A|\) and \(k=|J|\). The contracted graph \(H\) has two vertices and \(m\) parallel edges, so
\[
Z(H)=\{x\in\mathbb F_2^m:\textstyle\sum_e x_e=0\}.
\]
For any pair of distinct used labels, choose one cut edge bearing each. Their sum is a two-edge cycle in \(H\), whose label trace is the corresponding pair of unit vectors. These vectors span the whole even-parity subspace on \(J\). Since every cycle already has even crossing parity,
\[
\boxed{
MZ(H)=\{y\in\mathbb F_2^J:\textstyle\sum_jy_j=0\},
\qquad r=k-1.
}                                                               \tag{QR6}
\]
The sourced crossing vectors have odd total parity. Their image is therefore the entire odd-parity coset. In particular, if a cut edge has been marked in \(S\),
\[
\boxed{
P(Y=e_o\mid\text{the revealed data})=2^{1-k}.
}                                                               \tag{QR7}
\]
No further affine compatibility hypothesis is needed. Equivalently, (QR4) forces every used \(\lambda_j\) to equal the single value \(f(s)+f(t)\), making (QR5) automatic.

One can read \(k\) directly from a physical cover of the cut: select background classes covering every crossing edge at at least one endpoint, require one crossing edge to be marked in \(S\), and mark the other edges using that cover. A cover of size \(k\) gives a probability at least \(2^{1-k}\); the exact exponent uses the number of classes actually marked. Classes are allowed to have many physical vertices, because their internal connection is already known.

The improvement over fixing an entire cycle state is quantified by
\[
\dim Z(K)
=\dim Z(K[A])+\dim Z(K[A^c])+m-1,
\qquad k\le m.
\]
Thus \(2^{1-k}\ge 2^{-\dim Z(K)}\). All internal-shore cycle variables have been marginalized, and multiple crossing locations in one known component cost only one label. No selected internal cycle value is imposed.

## 4. When a root-touched bond exists

Such a bond exists if and only if \(S\) intersects the two-terminal core \(B(K;c,d)\), the union of simple \(c\)-to-\(d\) paths. For the forward implication, a crossing edge in a bond extends to a simple source path using a path from \(c\) in the first connected shore and a path to \(d\) in the second. Its marked endpoint therefore lies in the two-terminal core.

Conversely, take a simple source path through a vertex of \(S\), select one of its incident path edges at that vertex, extend the whole path to a spanning tree of \(K\), and delete that tree edge. The two tree components are connected shores in \(K\), the sources lie on opposite shores, and the selected edge may be marked in \(S\).

This is a feasibility statement for this connected-shore certificate. A source odd component can also visit a neutral pendant cycle outside the core, so failure to meet the core does not assert zero original connection probability. The earlier core reduction deliberately discards that possible help when forming a lower bound.

## 5. A sharp serial example and a parallel gain

Take a blue ladder with columns \(0,\ldots,n\), sources at the two vertices of column zero, and uniform plaquette bits \(x_1,\ldots,x_n\). Let the revealed root class contain the two rightmost vertices; let all other blue vertices be separate background classes. Choose the top rail as \(A\), the bottom rail as \(A^c\). Both shores are paths. Mark each of the \(n+1\) rungs at its top endpoint, so the last mark has root label and the other \(n\) labels are distinct. Therefore \(k=n+1\) and (QR7) gives \(2^{-n}\).

This is exact for physical joining to that root in this background. The blue source component follows the initial run of occupied plaquette bits. Its first zero closes it by the preceding rung and disconnects it from all later columns. It reaches the root if and only if \(x_1=\cdots=x_n=1\), of probability \(2^{-n}\). The root-unit trace condition says the same thing: all earlier rung parities vanish and the final rung parity is one. A linear geometric span alone does not control the number of distinct labels needed along this serial cut.

The connected-shore condition cannot be replaced by an ordinary small cut with pinned root endpoints. For \(n\ge3\), take \(A\) to consist only of the top-left and top-right vertices. It separates the blue sources, touches the root, and has just four crossing edges. Its first shore is disconnected. The two edges incident to the top-left source always have odd total parity. Whichever physical endpoints mark them, their labels are disjoint from all labels available to the two right-hand crossing edges and from the root class. Their odd trace cannot cancel. Thus the root-unit event is incompatible for every marking of this four-edge cut. A cut cardinality bound or endpoint pinning alone would miss precisely this obstruction; (QR4)–(QR5) detects it.

In the parallel-port graph of [source-quotient.md](source-quotient.md), the two blue trees are connected shores and every cut edge can be marked on the known red source path. There \(k=1\), and (QR7) gives one, independent of the number of ports or the cycle rank. The physical class cover distinguishes these two cases before any affine calculation.

## 6. What the Euclidean price sees in this physical output tensor

For a connected-shore cut, the actual normalized trace probability tensor over real or complex coefficients is
\[
P_k=2^{1-k}C_k,
\qquad
C_k=\sum_{x\in\mathbb F_2^k:\,\sum_i x_i=1}
             e_{x_1}\otimes\cdots\otimes e_{x_k}.
\]
Apply the invertible local Hadamard map \(F e_0=e_0+e_1\), \(F e_1=e_0-e_1\). Direct character summation gives
\[
F^{\otimes k}C_k
=2^{k-1}\left(e_0^{\otimes k}-e_1^{\otimes k}\right).
\]
For \(k\ge2\), a sign change at one leg makes this a binary diagonal tensor. Consequently, at any compatible placement of the \(k\) output parties,
\[
\boxed{
H(P_k)=H(C_k)=W(\{x_1,\ldots,x_k\}),
\qquad
P_k(Y=e_o)=2^{1-k}.
}                                                               \tag{QR8}
\]
For \(k=1\), the output is a local vector, its price is zero, and its root-unit probability is one. This is a genuine physical-cut output: its \(k-1\) random trace bits coexist with one shared Fourier parity label. The bare spectral price evaluates the latter and does not recover the distinguished-event probability. The physical event covector and probability normalization must be retained if this tensor is used in a probabilistic estimate. A relation tensor that also retains the input register is a different tensor; (QR9) does not assert that its price has the same value.

## 7. The original source average and the remaining question

After a red reveal, minimize the marked-class count over admissible source-separating bonds touched by \(S\), and write the result as \(\kappa\), with \(\kappa=\infty\) if no such bond exists. All choices use only the FK graphs and revealed background. With \(2^{1-\infty}=0\),
\[
P(\text{four sources joined}\mid\text{revealed data})
\ge 2^{1-\kappa}.                                             \tag{QR9}
\]
Taking the tower expectation preserves all original red and source weights. In particular, under the original normalized four-source FK/parity law, a positive probability \(\rho\) of obtaining \(\kappa\le k_0\) would give the actual connection lower bound \(\rho 2^{1-k_0}\). Neither the probability \(\rho\) nor a scale-uniform \(k_0\) is established here.

The same local certificate applies in each blue block of its source corridor, using that block's entry and exit as its two sources. Conditional on the red/background reveal, each selected local event uses only that block's independent cycle variable. Their independent success probabilities can therefore be combined as \(1-\prod_B(1-2^{1-k_B})\), as detailed in the companion block-gluing analysis. This can improve a single-cut certificate without imposing a globally small matching rank. It still requires quantitative information about the actual source-weighted distribution of the touched blocks and their marked-class covers.

The improvement proved here is the explicit geometric probability (QR7), with exact rank and constructive compatibility. It is not a critical-scale lower bound or a restatement that an unspecified affine offset should be feasible.
