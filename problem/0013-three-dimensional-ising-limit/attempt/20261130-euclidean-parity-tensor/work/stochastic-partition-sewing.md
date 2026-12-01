# Stochastic partition sewing and binary-color obstruction

**Status.** Exact finite-graph results. The equality-color representation of a normalized connectivity kernel is not an event-preserving tensor representation: ordinary sewing weights closed components by the color number, and binary colors can identify two different uniform parity laws. A second example survives normalization to an actual color probability law and loses a connection probability after future wiring. These are obstructions to the proposed positive crossing implementation, not an upper bound on the original critical Ising connection probability.

## 1. Which boundary information is retained

Let \(H\) be a finite connected graph, \(T\subseteq V(H)\) its retained terminals, and
\[
 \eta\sim\operatorname{Unif}\{\omega:\partial\omega=b\}.
\]
All sources are retained. Every vertex shared with another piece, every distinguished root/source class, and every background class that can connect this piece to its exterior must also be retained. Vertices truly private to the piece may be forgotten after their effect on terminal connectivity has been counted.

Write \(\mu_H^b(\pi)\) for the resulting probability distribution on \(\operatorname{Part}(T)\). A connected component containing no retained terminal has weight one in this distribution. This is a marginal of the partition kernel in [multi-terminal-partition-tensor.md](multi-terminal-partition-tensor.md), not a claim that differently sized graphs have identical tensors indexed by all their private vertices.

For an integer \(q\ge2\), put
\[
 P_\pi(q)(c)=\prod_{D\in\pi}
       \mathbf1_{\{c\text{ is constant on }D\}},
 \qquad c\in\{1,\ldots,q\}^{T}.
\]
Two embeddings need to be distinguished:
\[
 R_q(\mu)=\sum_\pi\mu(\pi)P_\pi(q),\qquad
 C_q(\mu)=\sum_\pi\mu(\pi)q^{-|\pi|}P_\pi(q).                 \tag{1.1}
\]
The coefficients \(\mu(\pi)\) are probabilities in both formulas. But \(R_q(\mu)\) itself has total color mass
\[
 \sum_c R_q(\mu)(c)=\mathbb E_\mu q^{|\pi|},
\]
whereas \(C_q(\mu)\) is a probability distribution: independently give each partition block one uniform color. The four-port seed in the earlier note uses \(R_q\).

## 2. Ordinary sewing introduces a loop weight

Fix partitions \(\pi_i\) on terminal sets \(T_i\), identify shared terminal variables, and leave only \(U\subseteq\bigcup_iT_i\) unsummed. Let
\[
 \Pi=\bigvee_i\pi_i
\]
on the common terminal universe, extending each local partition by singleton blocks where needed. Let \(k_0(\Pi,U)\) be the number of blocks of \(\Pi\) disjoint from \(U\). Directly summing the shared color variables gives
\[
 \boxed{\quad
 \sum_{c|_{(\cup_iT_i)\setminus U}}
       \prod_i P_{\pi_i}(q)(c|_{T_i})
  =q^{k_0(\Pi,U)}P_{\Pi|_U}(q).
 \quad}                                                     \tag{2.1}
\]
Each block meeting \(U\) has its color prescribed by an external color. Each block missing \(U\) has \(q\) choices. This proves (2.1).

Consequently, ordinary tensor contraction of independent local raw color kernels computes a sum weighted by \(q^{k_0}\). The probability contraction of local partitions instead joins the partitions and forgets closed blocks with weight one. Division by one global partition function generally changes the probability law; it does not remove this configuration-dependent tilt.

This cannot be fixed for all sewings by multiplying each partition tensor by a local scalar. Already for two terminals, let \(D=\{1\}|\{2\}\) and \(F=\{1,2\}\). Fully gluing two such boundaries gives the matrix
\[
 M_{\pi,\sigma}=\langle P_\pi(q),P_\sigma(q)\rangle
   =\begin{pmatrix}q^2&q\\q&q\end{pmatrix}_{\pi,\sigma\in\{D,F\}}.
\]
Its determinant is \(q^2(q-1)>0\). Nonzero diagonal scalings on either side preserve rank two. The stochastic target, which gives every completely forgotten partition weight one, is the rank-one all-ones matrix. Therefore no such local scalar normalization implements stochastic sewing on every pair of inputs.

This statement allows more elaborate constructions with additional partition state. It rules out the direct identification of ordinary equality-color contraction with the probability join operation.

## 3. Equal raw binary tensors, different physical connections

For three terminals \(a,b,c\), abbreviate
\[
 D=a|b|c,\quad A=ab|c,\quad B=ac|b,\quad C=bc|a,\quad F=abc.
\]
For two colors one has the pointwise identity
\[
 \boxed{P_A(2)+P_B(2)+P_C(2)=P_D(2)+2P_F(2).}                \tag{3.1}
\]
If all three colors agree, both sides equal three. Otherwise exactly one pair agrees, and both sides equal one.

The following two laws are realizable by uniform **zero-source parity** on connected graphs:

* A simple cycle containing the three distinct terminals has
  \[
  \mu_{\rm cyc}=\tfrac12\delta_D+\tfrac12\delta_F.
  \]
  Its only even subgraphs are the empty graph and the whole cycle.
* A theta graph consists of three internally vertex-disjoint paths from \(u\) to \(v\), with \(a,b,c\) respectively in the interiors of the three paths. Its even subgraphs are empty, or the union of exactly two paths. Thus
  \[
  \mu_\theta=\tfrac14\delta_D+
              \tfrac14(\delta_A+\delta_B+\delta_C).
  \]

Equation (3.1) gives an exact tensor equality
\[
 \boxed{R_2(\mu_{\rm cyc})=R_2(\mu_\theta),}                  \tag{3.2}
\]
but
\[
 \mathbb P_{\mu_{\rm cyc}}(a\leftrightarrow b)=\tfrac12,
 \qquad
 \mathbb P_{\mu_\theta}(a\leftrightarrow b)=\tfrac14.          \tag{3.3}
\]
The equality holds before any rank or Euclidean-price invariant is taken. In particular, such an invariant cannot restore the marked event lost in (3.2).

These are genuine parity-kernel rows, not invented probability tables. To place either local row in a sourced experiment, attach a forced path between two blue sources at terminal \(a\), and let a fixed independent red background meet the piece only at \(b\). The path is forced because each of its edges is a bridge separating the two blue sources; the cycle variables in the attached piece retain their uniform zero-source law. The blue-to-red odd connection is exactly the event in (3.3). This is a conditional finite-graph construction; it makes no statement about the mass of these records under the critical four-source law.

### 3.1 A constant-versus-vanishing amplification

The information loss can be amplified without changing the probability coefficients or conditioning on a favorable local event.

Join \(L\) independent blocks in series by identifying the \(b\) terminal of one with the \(a\) terminal of the next. Distinct blocks meet only at articulation vertices. Keep every articulation vertex and each third terminal \(c\) as an external tensor coordinate. Cycle-space factorization is then exact, and the two end vertices are connected with probabilities
\[
 2^{-L}\quad\hbox{for cycle blocks},\qquad
 4^{-L}\quad\hbox{for theta blocks}.                         \tag{3.4}
\]

Take \(N=2^L\) disjoint such branches. Attach their initial vertices to distinct vertices of one forced blue source path. A fixed red background path joins their final vertices and meets no other blue vertices. The local cycle factors remain independent. Connection of the blue source component to the red component occurs precisely when at least one branch crosses. Hence
\[
 p_{\rm cyc}(L)=1-(1-2^{-L})^{2^L}\longrightarrow1-e^{-1},
 \qquad
 p_\theta(L)=1-(1-4^{-L})^{2^L}\le2^{-L}\longrightarrow0.
                                                               \tag{3.5}
\]
On the common set of retained terminals, the raw binary color tensor is obtained by multiplying the local raw tensors and the identical deterministic path/background equality factors. There are no summed private colors in this assertion: the private vertices were already forgotten with weight one when each local partition kernel was formed. Independence and (3.2) make the resulting full retained-terminal tensors exactly equal for the two graph families.

The graphs have uniformly bounded degree. Subdivision of edges does not change a zero-source parity choice or terminal connectivity, since every new internal degree-two vertex forces the two neighboring edge parities to agree. This allows finite lattice realizations with sufficiently generous geometry, but does not give comparable Euclidean scales or source-weighted mass in the prescribed critical experiment.

Thus even knowledge of the **entire raw binary terminal tensor** does not universally distinguish a positive marked-connection probability from a vanishing one. This obstruction concerns the proposed representation. It is not a counterexample to critical Ising non-Gaussianity, nor an upper bound after restoring arbitrary full-current completion and infinite exterior.

## 4. Normalizing the component colors fixes pair readout, but not sewing

For the probability color law \(C_q(\mu)\), a final pair connection can be recovered:
\[
 \mathbb P_{C_q(\mu)}(c_a=c_b)
  =\mathbb P_\mu(a\leftrightarrow b)
      +\frac1q\mathbb P_\mu(a\not\leftrightarrow b).
\]
Therefore
\[
 \boxed{\mathbb P_\mu(a\leftrightarrow b)
   =\frac{q\,\mathbb P_{C_q(\mu)}(c_a=c_b)-1}{q-1}.}          \tag{4.1}
\]
This is a valid final readout. It does not show that \(C_q(\mu)\) retains enough information for later joining with another partition.

The binary identity corresponding to (3.1) is
\[
 C_2(\delta_A)+C_2(\delta_B)+C_2(\delta_C)
       =2C_2(\delta_D)+C_2(\delta_F).                        \tag{4.2}
\]
There is another pair of realizable parity laws exhibiting its consequence. Take three simple cycles meeting only at a common center \(u\); put one terminal \(a,b,c\) on each cycle away from \(u\). The three cycle bits are independent fair bits. Two terminals join precisely when both corresponding cycles are present. The partition law is
\[
 \mu_\star=\tfrac12\delta_D+
          \tfrac18(\delta_A+\delta_B+\delta_C)+
          \tfrac18\delta_F.                                \tag{4.3}
\]
The theta law from §3 and (4.2) give
\[
 \boxed{C_2(\mu_\star)=C_2(\mu_\theta).}                     \tag{4.4}
\]
Both laws have pair connection probability \(1/4\) for each terminal pair, as required by (4.1).

Now impose the deterministic future wiring
\[
 \sigma=\{a,c\}|\{b\}.
\]
The event that \(b\) joins the wired class \(\{a,c\}\) is true for \(A,C,F\) and false for \(D,B\). Hence
\[
 \mathbb P_{\mu_\star}\bigl(b\leftrightarrow\{a,c\}
                 \text{ in }\pi\vee\sigma\bigr)=\tfrac38,
 \qquad
 \mathbb P_{\mu_\theta}\bigl(b\leftrightarrow\{a,c\}
                 \text{ in }\pi\vee\sigma\bigr)=\tfrac12.   \tag{4.5}
\]
No operation on the color probability tensor alone can reproduce both answers, because its inputs in (4.4) are identical.

The future wiring can be a fixed independently revealed background connection. If that background is contracted **before** encoding, the kernels have only the contracted terminals and their color encodings need not be equal. The conclusion is exactly that the three-port encoding is not faithful under arbitrary later joins; it is not a failure of the final two-port formula (4.1).

This matters for local crossing identities: a tensor replacement must remain valid inside every admissible surrounding connection pattern, not merely reproduce its isolated pair marginals.

## 5. A faithful stochastic sewing object

Retain a basis vector \(e_\pi\) for each relevant partition, its source syndrome, and distinguished root/source labels. The join map
\[
 e_\pi\otimes e_\sigma\longmapsto e_{\pi\vee\sigma}           \tag{5.1}
\]
has nonnegative \(0/1\) coefficients and maps every input pair to exactly one output. Forgetting a genuinely internal class restricts the partition and gives every vanished block weight one. These are stochastic maps and do not introduce a color fugacity.

Equation (5.1) is already the physical operation in the exact partition-kernel theorem. The new obstruction is that one cannot replace these states by the raw or component-normalized binary color tensors while preserving every marked connection context. The examples above use valid uniform parity rows, so imposing the affine parity origin does not remove the obstruction.

For comparison, the raw map \(R_q\) is injective on all partitions of \(n\) terminals when \(q\ge n\). Evaluate it on a coloring with equality partition \(\rho\). The value of \(P_\pi(q)\) is then \(\mathbf1_{\{\pi\le\rho\}}\), where \(\le\) denotes refinement. Since every \(\rho\) has at most \(n\) blocks, all such evaluations exist, and the partition-lattice zeta matrix is triangular with diagonal one. It is invertible. This sufficient color number does not give positive inversion or eliminate the sewing loop weights; for example (3.1) expresses the failure of injectivity at \(q=2,n=3\).

## 6. Consequence for the tensor-inspired route

The \(C_4\) formula remains a correct identity for one local partition law and its raw equality-color embedding. Its Euclidean price is a property of that embedded algebraic tensor. It supplies no probability-preserving crossing move for larger Ising pieces until two independent issues are resolved:

1. the replacement must retain the marked connection functional in all permitted future joins;
2. its sewing and forgetting operations must retain stochastic weight one per physical record, with the original source normalizer outside the conditional calculation.

The finite obstructions above rule out the most direct binary-color implementation. They leave open compressions that retain extra partition/marked-event state, or approximations controlled in an event-sensitive norm. No new scale-uniform critical lower bound follows here.

## Verification

All claims are proved by exact cycle-space factorization, pointwise binary-color identities, or direct partition joins. No numerical experiment or Monte Carlo estimate is used. Root/source interpretation is conditional on the stated finite background; full-current completion and exterior connections can increase a connection probability and are not removed in any proposed critical upper bound.
