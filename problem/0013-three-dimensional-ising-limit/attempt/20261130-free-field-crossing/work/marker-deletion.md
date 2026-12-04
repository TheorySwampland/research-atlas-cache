# Exact rank deletion on the balanced physical shell

Use integer energy units. The ordinary three-dimensional scalar has \(w\) modes of each odd weight \(w\), including a unique ground mode \(0\) of weight one. Write \(d(N)\) for the dimension of its exact weight-\(N\) Fock shell. Both the external weight and the physical cutoff are \(H\), so \(L=H/2\) in physical units. The creation map \(C\) is normalized oscillator multiplication, \(\Gamma\) is external partial transpose, and \(G=\Gamma(C^\dagger C)-I\) is the original positive crossed Gram.

For every integer \(H\ge6\), an explicit, strictly positive occupation-diagonal output weight \(W\le I\) preserves the exact crossed identity and all creation ranks. It reduces the rank of the positive crossed Gram by exactly

\[
J_H=2m\,d(H-1)-m^2-\mathbf 1_{\{H\ {\rm even}\}},\qquad
m=H-s,\qquad
s=\begin{cases}1,&H\text{ even},\\2,&H\text{ odd}.\end{cases}
\]

Every deleted direction has physical weight \(H\). In particular
\(\log J_H=c_3 L^{2/3}+o(L^{2/3})\) with \(c_3=3(\zeta(3)/2)^{1/3}\), by the scalar shell asymptotic in [energy-shell-rank.md](energy-shell-rank.md). The [shifted-shell lower bound](shifted-rank.md) implies that the remaining rank divided by the full central dimension tends to one.

## Output weight

Designate all \(m\) one-particle modes of weight \(H-s\) as markers. Each such mode \(M\) occurs in exactly one occupation of external weight \(H\),
\[
x_M=s e_0+e_M.
\]
Indeed \(H-s>H/2\), and weight \(s\le2\) has a unique occupation. Let \(S\) be these \(m\) occupations and let \(B\) be the weight-\(H\) occupations with positive ground count. There are \(n=d(H-1)\) elements of \(B\), by removing one ground quantum.

Set \(b(t)=\binom{s+t}{s}\). At output weight \(2H\), if an occupation \(\gamma\) contains a marker and at least \(s\) ground quanta, set \(W_\gamma=1/\binom{\gamma_0}{s}\). Use weight one everywhere else, including other energies. This filter depends only on the two shell occupation numbers and the output energy, so it commutes with every unitary rotation within a one-particle energy shell. Its nonzero entries are bounded below by \(1/\binom{2H}{2}\) for \(H\ge6\).

An accessible output \(x+u\) forces whichever input contains the specified marker to equal \(x\). Its only ordered splits of weights \((H,H)\) are therefore \((x,u)\) and \((u,x)\), with weight \(1/b(u_0)\). Two distinct markers give the same prescription since both occupations have \(s\) ground quanta. The only split of \(2x\) is \((x,x)\), with weight \(1/b(s)\).

Set
\[
A'=C^\dagger W C,\qquad Z=\Gamma A'-I .
\]
The map \(W^{1/2}C\) preserves energy transport and gives the same rank as \(C\) at each input energy. Positivity of \(A'\) and \(A'\le C^\dagger C\) follow from \(0<W\le I\). It remains to establish positivity and rank on the crossed side.

## Charge block

The occupation-diagonal filter preserves the decomposition of \(Z\) by the modewise charge \(u-a\) of \(|a,u\rangle\). For \(x\in S\), \(u\ne x\), the componentwise overlap of \(x\) and \(u\) is \(j e_0\), \(j=\min(s,u_0)\). All occupation pairs of this charge are obtained by adding the same occupation to both disjoint minimal parts. Its weight must equal \(j\le2\), so the original pair is the unique element of its input charge block. The reversed pair likewise has a one-dimensional block.

On either singleton the original Gram equals \(b(u_0)-1\), by the squared multiplication coefficient. The filter makes this scalar zero. Thus one positive direction disappears for each ordered pair with distinct entries, at least one entry in \(S\) and the other in \(B\). Their number is
\[
2m(n-m)+m(m-1)=2mn-m^2-m .
\]

For each distinct unordered pair above the untransposed creation row is supported on its two swapped splits. Its off-diagonal entries become matrix elements between \(|x,x\rangle\) and \(|u,u\rangle\) after external partial transpose. The singleton entries and the zero-charge block exhaust every matrix element changed by the filter.

## Zero-charge Gram

On the basis \(|a,a\rangle\) the original factor consists of rows indexed by residual occupations \(t\) of weight below \(H\). The row entries are \(f_t(a)=\prod_i\binom{a_i}{t_i}\), with value zero when \(t\) exceeds \(a\) in any mode. Indeed the proper shared contractions from \((a,a)\) leave the same residual \(t\) on each leg. Thus this block is \(\sum_t f_t f_t^\dagger\).

Replace every marked column by the unit vector on the residual vacuum row. For \(x\in S,\ u\ne x\), the only common nonvacuum residuals are pure ground occupations. The decrease in the \((x,u)\) entry equals
\[
\sum_{j=1}^s\binom{s}{j}\binom{u_0}{j}=b(u_0)-1 .
\]
This is exactly the decrease from the weighted creation row, whose old and new swapped entries are \(b(u_0)\) and one. At \((x,x)\) the weighted creation entry is \(2 b(s)/b(s)=2\), hence the new native diagonal is one. The remaining zero-charge entries stay fixed. The altered columns therefore explicitly factor \(Z\) on this entire block.

For each marker \(M\), the original residual occupation \(e_M\) has coefficient one on \(x_M\) and vanishes on every other input. Thus the \(m\) original marked columns are independent modulo the span of unmarked columns. After filtering they have the common value \(v_{\rm vac}\). For odd \(H\), any unmarked single particle of weight \(H\) already has this column. For even \(H\), every occupation \(a\) at weight \(H\) has at least two particles. The vacuum and singleton entries of each unmarked column then satisfy \(H f_0(a)=\sum_{i:w_i<H} w_i f_{e_i}(a)\), by the fixed energy. The vector \(v_{\rm vac}\) violates this relation, so it is independent modulo the unmarked span. The zero-charge rank therefore drops by \(m-\mathbf1_{\{H\ {\rm even}\}}\). Together with the singletons, this proves \(Z\ge0\) and \(\operatorname{rank}G-\operatorname{rank}Z=J_H\).

The construction permits an increase of the crossed Gram in some quadratic forms. For \(x\in S\) and \(u=H e_0\), the principal minor of \(G-Z\) on \(|x,x\rangle,|u,u\rangle\) has determinant \(-[b(H)-1]^2<0\). Thus native positivity coexists here with an indefinite difference \(G-Z\).

The [exact verifier](../script/verify_marker_deletion.py) enumerates all occupations and accessible output splits for \(H=6,7\), reconstructs both partially transposed Grams by charge, and checks positivity, rank and the complete zero-charge factorization. The [verification record](../output/marker-deletion-verification.json) gives the two exact balanced-shell savings.
