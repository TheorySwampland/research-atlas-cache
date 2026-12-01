# Normalized gluing of source-block connection certificates

**Result.** Independent local connection certificates can be composed without the loss incurred by applying one second-moment bound to their sum. After a conditional moment normalization, the certificate for a union has value \(1-\prod_i(1-p_i)\), while the certificate for an intersection has value \(\prod_i p_i\). This statement applies to the independent affine cycle variables of the blue source-block corridor after the red graph and a permitted independent background have been revealed. Root-touched bond cuts supply explicit local values \(p_i=2^{1-k_i}\).

There are actual source-compatible cubic-lattice FK graph pairs with non-forced odd connection probability \(1/2\). Composing \(m\) such encounter blocks gives the exact odd-connection probability \(1-2^{-m}\), whereas the best nonnegative mixture of the selected one-block witnesses gives only \(m/(m+1)\). These examples contain genuine source-corridor cycle choices, rather than only pendant cycles at an already forced encounter.

No positive critical-scale average is proved. The remaining quantity is an explicit source-weighted distribution of root-covered bond cuts in actual source blocks. All graph-dependent selections below precede the unrevealed blue cycle draw.

## 1. Normalize a witness before combining it

Let \(\mathcal H\) be revealed information. Conditional on \(\mathcal H\), suppose \(z_1,\ldots,z_m\) are independent. A local event \(C_i\) depends only on \((\mathcal H,z_i)\). Let \(Y_i\) be any square-integrable real function of the same data, vanishing outside \(C_i\). Its coefficients or values may have signs. Put

\[
\mu_i=E[Y_i\mid\mathcal H],\qquad
s_i=E[Y_i^2\mid\mathcal H].
\]

For \(s_i>0\), define

\[
g_i=\frac{\mu_i}{s_i}Y_i,
\qquad p_i=\frac{\mu_i^2}{s_i};
\]

if \(s_i=0\), set \(g_i=p_i=0\). Then

\[
E[g_i\mid\mathcal H]
=E[g_i^2\mid\mathcal H]
=p_i,
\qquad 0\le p_i\le P(C_i\mid\mathcal H)\le1.
\tag{1.1}
\]

The last inequality is Cauchy--Schwarz on the original conditional probability space. It imposes no change of measure. When \(Y_i\) is a normalized affine indicator, or a local common-core witness, \(p_i\) is the corresponding finite lower bound.

Suppose that occurrence of any one \(C_i\) suffices for the desired event \(\mathcal C\). Define the combined witness

\[
Z_{\mathrm{any}}=1-\prod_{i=1}^m(1-g_i),
\qquad
P_{\mathrm{any}}=1-\prod_{i=1}^m(1-p_i).
\]

Outside \(\bigcup_i C_i\), every \(g_i\) vanishes, so \(Z_{\mathrm{any}}=0\). Conditional independence and (1.1) imply

\[
E\left[\prod_i(1-g_i)\mid\mathcal H\right]
=\prod_i(1-p_i),
\]

\[
E\left[\prod_i(1-g_i)^2\mid\mathcal H\right]
=\prod_i(1-p_i),
\]

because \(E[(1-g_i)^2\mid\mathcal H]=1-p_i\). Therefore

\[
\boxed{
E[Z_{\mathrm{any}}\mid\mathcal H]
=E[Z_{\mathrm{any}}^2\mid\mathcal H]
=P_{\mathrm{any}},
\qquad
P(\mathcal C\mid\mathcal H)\ge
1-\prod_i(1-p_i).
}
\tag{1.2}
\]

This is a proved composition rule for finite lower certificates. It does not require \(0\le g_i\le1\), and it does not assume that the local certificate equals the exact local-event probability.

If instead all local events must occur before the desired event is certified, use \(Z_{\mathrm{all}}=\prod_i g_i\). It has equal first and second conditional moments \(\prod_i p_i\), giving the corresponding product certificate. The logical implication from the local events to the target must be supplied by the source graph; it cannot be inferred from a drawing of the blocks.

### A shared revealed interface does not cost another normalization

The local values \(p_i\) may depend on \(\mathcal H\). Averaging (1.2) gives

\[
E Z_{\mathrm{any}}=E Z_{\mathrm{any}}^2
=E P_{\mathrm{any}}.
\]

Thus the same global Cauchy--Schwarz argument gives

\[
P(\mathcal C)\ge E\left[1-\prod_i(1-p_i)\right].
\tag{1.3}
\]

No second outer Jensen estimate or favorable-record renormalization is needed. If the construction is available only on a revealed event \(F\in\mathcal H\), replace \(Z_{\mathrm{any}}\) by \(\mathbf1_FZ_{\mathrm{any}}\); the lower bound is then exactly \(E[\mathbf1_FP_{\mathrm{any}}]\), retaining the original mass of \(F\).

## 2. The normalized tensor and Gram interpretation

The probability law in (1.2) is a product of normalized local probability tensors after the interface is fixed. Contraction with the all-ones covector on a discarded local factor gives one. Contraction with a local failure covector gives \(1-p_i\) when the local witness is an exact indicator. Tensoring the failure contractions gives \(\prod_i(1-p_i)\), and subtracting from one gives the union probability.

Equivalently, each local exact success test has a two-state transfer matrix, with states “no certificate yet” and “certificate obtained”:

\[
K_i=\begin{pmatrix}1-p_i&p_i\\0&1\end{pmatrix}.
\]

The product of these normalized matrices has upper-right entry \(1-\prod_i(1-p_i)\). The matrix is a representation of the selected sufficient events; extra physical connections may increase the actual probability.

For a collection of local affine indicators, one may first use its conditional Gram matrix to choose the best local linear witness. If \(\mathscr S_i\) is their real span in the conditional \(L^2\) space, then

\[
g_i=P_{\mathscr S_i}1,
\qquad p_i=\|P_{\mathscr S_i}1\|_2^2
\]

satisfies (1.1). Common-core subtraction is one explicit way of improving this projection. Conditional independence makes Gram matrices of product features tensor products. Formula (1.2) shows how their constant component can be preserved when the target is a union. This retains the actual probability normalization and the distinguished source event; it is not a consequence of the homogeneous spectral price alone.

To insert the full common-core bound, rather than just its residual part, let \(C\) have probability \(q\), and let the residual witness \(Y\) vanish on \(C\), with \(\mu=EY\), \(s=EY^2\). The single local function
\[
 g=\mathbf1_C+\frac{\mu}{s}Y
\]
has \(Eg=Eg^2=q+\mu^2/s\), since the two summands have disjoint support. If \(s=0\), take \(g=\mathbf1_C\). It can therefore be used directly as one local factor in (1.2), retaining both the common event and the residual certificate. An exact blockwise cover can likewise be collapsed to the constant one before composing other factors.

Spatially disjoint drawings do not by themselves imply conditional independence. The following application uses the actual direct-sum factorization of cycle spaces over graph blocks. Within a single two-connected block, further spatial gluing needs its own separator law and normalizer. The continuation [within-block-composition.md](within-block-composition.md) supplies such a law for two-terminal network substitution, retaining the coarse sourced parity and the source anchoring of every local factor. It also shows how independent neutral factors may be revealed into the background instead of discarded.

## 3. Apply the rule to the actual blue source corridor

Fix the source vertices and the source-compatible FK graphs. Reveal the complete red odd graph. More generally, reveal a permitted background graph \(B_0\) that contains the red odd graph and is conditionally independent of the unrevealed blue cycle variable. Let \(S\) be its component containing the two red sources, and let \(Q\) label all of its connected components; vertices not joined by the background are singletons.

The basic application takes \(B_0=\eta_r\). The exact native-support coupling in [contact-activation.md](contact-activation.md) also allows

\[
B_0=\eta_r\cup\zeta,
\qquad \zeta\sim\operatorname{Ber}(\tanh^2\beta)
\]

on the original physical edges, independent of the native parities and their auxiliary FK supplements. Conditional on both auxiliary FK graphs, the red parity, and \(\zeta\), the blue parity is still uniform in its original affine cycle class. This is the auxiliary-FK construction described in that note; its FK graph is not asserted to contain the complete integer current.

Retain the blue two-terminal block corridor from [source-block-reduction.md](source-block-reduction.md). In each block \(B\), its corridor entry and exit are denoted \(s_B,t_B\). The restriction of the blue odd graph to \(B\) has boundary exactly \(\{s_B,t_B\}\), and the local cycle variables of different blocks are independent and uniform. Every local \(s_B\)-to-\(t_B\) source component belongs to the global blue source component, because these components concatenate along the block-cut corridor.

Consequently, a local event that joins \(s_B,t_B\) to \(S\) using the fixed background and the blue edges in just that block suffices for global four-source connection. Other blue blocks can be left completely unrevealed. Events of this kind in different blocks depend on independent variables, even if the fixed background components intersect several blocks.

Deleting off-corridor blocks is used only for a lower certificate. Their original cycle variables are marginalized at their original weights, and they may supply additional physical relays that this bound does not count.

## 4. A local bond gives an explicit normalized factor

Choose a source-separating bond cut inside \(B\): a vertex set \(A\) with \(s_B\in A\), \(t_B\notin A\), and both induced shores \(B[A]\) and \(B[A^c]\) connected. Mark every cut edge at one of its actual endpoints. Suppose the chosen marks use \(k_B\) distinct background-component labels, including the root label \(S\).

The bond theorem in [quotient-rank.md](quotient-rank.md) gives the exact projected trace law:

\[
P_B(y)=2^{1-k_B}\mathbf1_{\{\sum_{j=1}^{k_B}y_j=1\}},
\qquad y\in\mathbb F_2^{k_B}.
\tag{4.1}
\]

Indeed, every even assignment to the cut edges extends to a cycle by completing its boundary separately in the connected shores. Aggregating edges at their chosen labels maps the even code onto the full even code on the used labels. The source trace is the corresponding odd coset. Thus the target unit vector \(e_S\) is automatically compatible, and

\[
\boxed{
P_B(y=e_S)=2^{1-k_B}=:q_B.
}
\tag{4.2}
\]

The component-parity argument proves that this event joins the local blue source component to the root through the known background. It therefore supplies a valid local event for Section 3. The local event need not mean direct intersection with \(S\) before the other fixed background components are included; either form of joining is sufficient.

The cut and its marking may be optimized after the reveal but before the blue draw. Let \(k_B^*\) be the minimum number of used labels among permitted root-touched bonds. Set

\[
q_B=2^{1-k_B^*}
\]

when such a bond exists, and \(q_B=0\) otherwise. The set of candidates is finite on each finite graph, so one may choose a fixed tie-breaking rule. No observed blue success is used to choose the bond.

### Relation to the block cycle rank

Let \(b_B=\dim Z(B)\) and \(d_B\) be the number of edges in a chosen bond. The two connected shores give

\[
b_B=b_{B[A]}+b_{B[A^c]}+d_B-1,
\]

so

\[
k_B\le d_B\le b_B+1,
\qquad q_B\ge2^{-b_B}.
\tag{4.3}
\]

If the root meets an interior vertex \(v\) of a two-connected corridor block, a root-touched source bond exists. Choose a simple \(s_B\)-to-\(t_B\) path through \(v\), extend it to a spanning tree, and delete a path edge incident to \(v\). The two tree components give connected shores, the edge lies in their bond, and it can be marked at \(v\). If the root meets a source-mandatory articulation or bridge vertex, global connection is already forced and the certificate is one.

The estimate (4.3) is only a fallback. The optimized class count \(k_B^*\) can be much smaller than the block cycle rank because many cut marks may already belong to the same actual background component.

## 5. The block product bound

Use one chosen bond per blue block. Conditional on the entire revealed record, its target events are independent because each uses only that block's independent cycle variable. Formula (1.2) gives

\[
\boxed{
P(\text{four sources joined}\mid\text{revealed record})
\ge 1-\prod_B(1-q_B).
}
\tag{5.1}
\]

When the background is only \(\eta_r\), this is an odd-union lower bound. With the exact independent activation background it is a lower bound for the full native-current union under the coupling of the activation note.

The same formula holds if \(q_B\) is replaced by any stronger valid local Gram or common-core certificate depending only on that block's cycle variable and the revealed record. The dependence of the local coefficients on the background creates no extra cost; all block independence is conditional on that same background.

For the explicit bond values, define

\[
\Lambda=\sum_B q_B.
\]

Then

\[
1-\prod_B(1-q_B)\ge1-e^{-\Lambda}
\ge(1-e^{-1})\min\{\Lambda,1\}.
\tag{5.2}
\]

If at least \(m\) blocks admit root-touched bonds with at most \(k\) labels each, this gives

\[
P(\text{join}\mid\text{record})
\ge1-(1-2^{1-k})^m.
\tag{5.3}
\]

Thus a constant total success budget \(m2^{1-k}\) suffices even when the individual ranks grow. The gain uses independent source-corridor opportunities and automatic affine compatibility. It does not follow from the number of geometrical contacts without these conditions.

## 6. A non-forced physical encounter

Take a red two-terminal cycle with source terminals \(a,b\) and two internally disjoint arcs \(R_0,R_1\). Take a blue two-terminal cycle with terminals \(c,d\) and arcs \(B_0,B_1\). Arrange the two colors so that \(R_0\) meets \(B_0\) at one interior vertex \(v_0\), \(R_1\) meets \(B_1\) at one interior vertex \(v_1\), and there are no other shared vertices. After subdivisions, this is a cubic-lattice graph pair with union degree at most four.

In a source-affine odd graph on a simple cycle, precisely one of the two source-to-source arcs is occupied. Conditional on each FK graph the two choices are equally likely. Write \(r,b\in\{0,1\}\) for the independent chosen arc labels. The odd source components meet if and only if \(r=b\). Therefore

\[
P(\text{odd-union join}\mid K_r,K_b)=\tfrac12.
\tag{6.1}
\]

This connection is not source-mandatory before sampling the two cycle variables. After revealing red, the blue source bond crossing its two arcs can be marked at \(v_0,v_1\). One mark lies in the root and the other is a singleton background class, so \(k_B=2\) and (4.2) gives the exact value \(1/2\).

Now concatenate \(m\) such cycle blocks in each color along its own source corridor. Corresponding red and blue blocks have the same two matching contacts, and different blocks share no cross-color vertices. The articulation connectors within a color are source-mandatory, while its independent block choices remain fair. The odd union joins the two source components if and only if at least one corresponding block chooses the same arc in the two colors. Hence

\[
\boxed{
P(\text{odd-union join}\mid K_r,K_b)=1-2^{-m}.
}
\tag{6.2}
\]

For the selected one-block matching events, every event has probability \(1/2\) and distinct events are independent. Their normalized Gram matrix has diagonal two and off-diagonal one. A nonnegative prior \(\nu\) gives

\[
D_\nu=1+\sum_{i=1}^m\nu_i^2\ge1+1/m.
\]

The best old sum-witness lower bound for that family is therefore \(m/(m+1)\), while normalized product gluing yields the exact \(1-2^{-m}\). For \(m=2\), this improves \(2/3\) to \(3/4\); as \(m\) grows, the remaining deficit becomes exponentially small instead of order \(1/m\).

This comparison is with the selected one-block affine family. Adding all its intersections and using their exact signed union expansion can recover the same probability; the gluing theorem is a compact construction of that stronger witness. No claim is made that the old best certificate over all conceivable cut families is bounded by \(m/(m+1)\).

The fixed graph records have positive weight at the actual finite critical coupling. Their prevalence under the original source-weighted critical law is not controlled. Optional even-current activation may increase the full-current connection probability, so (6.1)--(6.2) are stated exactly for the odd union and as lower bounds for full joining.

## 7. A source-corridor contact bound for cactus graphs

If every non-bridge block of a retained source corridor is a simple cycle, its only local choice is one fair bit. A vertex internal to such a block belongs to the sampled source path with probability \(1/2\); source-mandatory vertices are visited with probability one.

Suppose both retained source corridors have this form. Choose a common vertex internal to a red cycle block and a blue cycle block. Both source paths visit it with probability \(1/4\), since the colors are independent. More generally, choose \(m\) pairs of contacting red and blue cycle blocks such that no block is used twice. The corresponding contact events depend on disjoint cycle bits, so

\[
P(\text{odd-union join}\mid K_r,K_b)
\ge1-(3/4)^m.
\tag{7.1}
\]

Bridge or articulation contacts can only improve the individual probabilities. The matching condition on block pairs is essential: many contact vertices involving the same random red or blue block do not supply independent opportunities. On arbitrary source blocks, fixing a selected simple entry-to-exit path through a contact vertex supplies the weaker local probability \(2^{-b_B}\); the bond-cut optimization can improve it as in (4.3).

This bound explains a concrete class of graph geometry where contact is quantitatively useful. The ladder from [ladder-obstruction.md](ladder-obstruction.md) is one growing-rank two-connected block, so this cactus argument does not apply. Within that ladder, successive local choices can be required simultaneously for long-range joining; the correct normalized composition then retains the serial probability loss.

## 8. The original source-weighted average

Let \(\mathbb P_R^{\rm src}\) be the original source-weighted law of the two source-compatible FK graphs, the revealed red parity, and any permitted independent activation background. Its two-point source factors and their original normalizer are unchanged. The remaining blue parity is sampled from its original conditional affine law.

Write \(p_R\) for the original full-current four-source connection probability in that pairing. Averaging (5.1) gives

\[
\boxed{
p_R\ge E_{\mathbb P_R^{\rm src}}
\left[1-\prod_B(1-q_B)\right]
\ge(1-e^{-1})E_{\mathbb P_R^{\rm src}}
\left[\min\{\Lambda,1\}\right].
}
\tag{8.1}
\]

If the bonds are supplied only on a record event \(F_R\), retain \(\mathbf1_{F_R}\) inside the expectations. For example, if on an unbounded sequence of exact-critical scales

\[
\mathbb P_R^{\rm src}(F_R)\ge\delta>0,
\qquad \Lambda\ge\lambda_0>0\text{ on }F_R,
\]

then

\[
\limsup_R p_R\ge\delta(1-e^{-\lambda_0})>0.
\tag{8.2}
\]

This includes the original fraction \(\delta\); the law is not replaced by one conditioned on successful bonds or matches. For four separated fixed nonnegative profiles, the original switching identity converts \(p_R\) to their normalized fourth deficit. Transfer to the common-envelope Binder quantity must retain the already established source-profile comparison constant, as in [affine-core-subtraction.md](affine-core-subtraction.md).

All conditional claims are finite-graph statements. Free-volume limits are taken at fixed lattice scale and fixed source profiles before the unbounded critical scale sequence. The background and block selections are made at their stated reveal stage. An arbitrary separator chosen after observing the blue cycle sample does not satisfy the hypotheses.

### A necessary geometric condition on a vanishing-deficit branch

Let \(N_k\) count the blue corridor blocks for which the optimized root-touched bond has at most \(k\) marked background classes. For integers \(k,m\ge1\), (5.3) implies
\[
 \mathbb P_R^{\rm src}(N_k\ge m)
 \le
 \frac{p_R}{1-(1-2^{1-k})^m}.
 \tag{8.3}
\]
In particular, \(\mathbb P_R^{\rm src}(N_k\ge1)\le2^{k-1}p_R\). Thus a branch with \(p_R\to0\) must avoid every fixed-cost root-touched bond with probability tending to one. Equation (8.1) also forces \(\Lambda\to0\) in probability under the original revealed-record law. If the common-probe Binder deficit tends to zero and the prescribed source-normalizer fraction stays positive, the original switching comparison supplies this vanishing \(p_R\) premise.

This gives a concrete necessary geometry for the Gaussian alternative: any useful contacts must lie in source blocks with increasingly costly background-class covers, or the background must avoid the source corridor. It is not a proof that either alternative is impossible in the critical model. A large number of internal cycles alone does not imply a large cover cost, and absence of a small cover does not follow merely from high block rank.

## 9. What remains for the critical model

The constructive advance is the normalized composition theorem and its application to actual source blocks. It provides automatic affine feasibility for a root-touched bond, combines independent opportunities without the old sum-witness loss, and retains the original source law through the final average.

The missing estimate is the last expectation in (8.1): enough actual blue source-block bonds must be covered by sufficiently few components of the revealed background. The current work does not lower-bound this quantity on an unbounded critical sequence. A single enormous two-connected source block may contribute only an exponentially small certified value; a large number of geometrical contacts can depend on the same cycle degrees of freedom; and the finite encounter constructions do not establish their own critical probability.

The next physical estimate should therefore concern the distribution of these actual root-touched bond class counts, or a stronger local normalized witness inside a large source block. An upper bound on the homogeneous cycle-tensor price, or a relabeling of the target connection probability, does not supply that estimate.
