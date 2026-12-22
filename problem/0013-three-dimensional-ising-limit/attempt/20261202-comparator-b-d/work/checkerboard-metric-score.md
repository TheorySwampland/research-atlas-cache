# Exact checkerboard transport of a trace-free metric perturbation

This is one actual interaction step for the
[closed translation Ward route](iterated-metric-source-transport.md).
It identifies both a piece that no pair-only action can reproduce in
variance and the part of that piece which can enter separated Ward
readouts. These are two different questions.

## Inherited metric score

Use the original zero-field nearest-neighbor Ising law at \(\beta_c\) on
the cubic lattice. First work in a finite free box in which the
perturbation centers and their neighbors are interior. Let \(O,E\)
denote the odd and even sublattices. Perturb the six bonds incident to
each of finitely many \(x\in O\) by \(t e_{x,j}\), where \(j\) ranges
over its six distinct even neighbors \(x+j\), and require
\(\sum_j e_{x,j}=0\) at each center. These are genuine signed changes
of the pair couplings near \(t=0\), with no change to the original
source. This includes axial diagonal anisotropy and permits a
macroscopically varying compact profile. It does not by itself
implement a coordinate rewire.

Integrate out \(O\). For the unperturbed retained spins \(s\) on \(E\),
the full interacting action is the sum over odd centers of
\(\log[2\cosh(\beta_c\sum_j s_{x+j})]\), with the corresponding
smaller stars at the box boundary. Its exact derivative in the
perturbed stars is
\[
 A(s)=\sum_{x\in O}
       \Big(\sum_j e_{x,j}s_{x+j}\Big)
                      \tanh\Big(\beta_c\sum_j s_{x+j}\Big).      \tag{1}
\]
No pair truncation is made. Spin-flip and permutation symmetry write
the odd function \(\tanh(\beta\sum_j s_j)\) in degrees \(1,3,5\), with
coefficients \(c_1,c_3,c_5\) common within each degree. Set
\(T_k=\tanh(k\beta)\). Direct summation over the six spins gives
\[
 64c_1=10T_2+8T_4+2T_6,\quad
 64c_3=-6T_2+2T_6,\quad
 64c_5=10T_2-8T_4+2T_6.
\]
The coefficient at any two-set \(P\) in the \(x\) star is
\((c_1-c_3)\sum_{j\in P} e_{x,j}\); at any four-set \(Q\) it is
\[
 a_{x,Q}=\gamma_\beta\sum_{j\in Q}e_{x,j},\qquad
 \gamma_\beta=c_3-c_5=(T_4-2T_2)/8<0.                        \tag{2}
\]
The constant coefficient and the six-spin coefficient vanish by
\(\sum_j e_{x,j}=0\). Here \(T_4=2T_2/(1+T_2^2)\) makes the strict
inequality explicit at any \(\beta>0\). Thus a nontrivial local trace-free
variation creates a four-spin derivative even in this exact first step.

## No cancellation of the degree-four noise by even pairs

For a fixed four-set \(Q\) in a six-neighbor star, some two of its
vertices are opposite neighbors. Their only common lattice neighbor
is the center of the star. Therefore the four-set never occurs at
another center. In particular sign changes of the profile at
different stars cannot remove these coefficients. At a single center,
counting four-sets containing one or two specified neighbors gives
\[
 \sum_{|Q|=4}\Big(\sum_{j\in Q} e_{x,j}\Big)^2
 =(10-6)\sum_j e_{x,j}^2=4\sum_j e_{x,j}^2.                 \tag{3}
\]

View (1) in the **original joint law**, and condition instead on all
odd spins \(\tau\). The even spins are independent, with
\(m_i=\mathbb E[s_i|\tau]=\tanh(\beta_c\sum_{y\sim i}\tau_y)\).
Let \(\xi_i=s_i-m_i\); its conditional variance is at least
\(v_*=\operatorname{sech}^2(6\beta_c)>0\). The monomials on distinct
subsets in \(\xi_i\) are orthogonal given \(\tau\). Translating the
multiaffine polynomial (1) from \(s\) to \(m+\xi\) does not change
its fourth-degree coefficients. For every degree-at-most-two
polynomial \(B\) on the even spins, including arbitrary long pairs
and even coefficients measurable in \(\tau\), equations (2)–(3) give
\[
 \mathbb E\big[(A-B)^2\mid\tau\big]
   \ \ge\ 4v_*^4\gamma_{\beta_c}^2\sum_{x,j}e_{x,j}^2.        \tag{4}
\]
Any constant calibration or centering can be included in \(B\).
The exact projected metric score therefore cannot be approximated
in \(L^2\) just by changing even pair couplings with a vanishing error
per unit squared profile. For a fixed nonzero smooth volume profile
the root-mean-square lower bound is of order \(R^{3/2}\) on the
unscaled score. That bound measures local fluctuations, not stress
in a scaling limit.

## Exact removal of this local noise for separated sources

Despite (4), the conditional terms of degree at least two are
entirely invisible to products of separated magnetic probes. The
reason applies to any number of linear probes \(X_1,\ldots,X_k\),
with pairwise support distances greater than two lattice steps,
including probes on both colors. Condition on \(\tau\); write
\(X_l=p_l(\tau)+\sum_{i\in E}f_{li}\xi_i\), where \(f_{li}\) includes
the original normalization. Expanding their product chooses at most
one even spin from each support, and no site can repeat. A
conditional \(\xi\)-monomial of degree at least two in the score
requires at least two of those sites in the *same* star, which the
fixed separation excludes.

More explicitly, for the score \(A\) and the original linear
probes, its mixed response in the original joint law is exactly
\[
 \operatorname{Cov}(A,\prod_l X_l)
 =\operatorname{Cov}_{O}\big(A(m),\prod_l p_l\big)
 +\sum_{i\in E,l} f_{li}
       \mathbb E_O\!\left[
          (1-m_i^2)\,\partial_i A(m)\prod_{j\ne l}p_j
       \right],                                             \tag{5}
\]
where the derivative is of the multiaffine polynomial in its site
variables. Each term on the second line is supported on direct
contact with an original neighbor of a perturbed center. The
covariance on the first line is under the exact odd effective law.
If all probe supports avoid these neighbors the second line is
zero. Formula (5) uses the score \(A\); for the **original**
perturbing bond weight \(S=\sum_{x,j}e_{x,j}\tau_x s_{x+j}\),
\(A=\mathbb E[S\mid E]\) by (1). Consequently
\(\operatorname{Cov}(S,\prod_l X_l)=\operatorname{Cov}(A,\prod_l X_l)\)
for probes on \(E\). For probes on both colors, a probe containing
an original perturbed odd center can contribute an additional
contact from eliminating that center. If all original probes
avoid those centers, the equality still holds by conditional
independence on \(O\) given \(E\); for general probes it is (5)
only for the projected score \(A\). The missing term can be written explicitly. Conditional on \(E\), put
\(n_x=\tanh(\beta_c\sum_j s_{x+j})\), \(b_x(s)=\sum_j e_{x,j}s_{x+j}\)
and \(q_l=\mathbb E[X_l\mid E]\). Then
\[
 \operatorname{Cov}(S-A,\prod_l X_l)
   =\sum_{x\in O,l} f_{lx}\,
          \mathbb E_E[b_x(s)(1-n_x^2)\prod_{j\ne l}q_j].
                                                               \tag{6}
\]
This is the one-spin conditional variance term, because \(S-A\) is
linear in the eliminated centered odd spins. No contact term is
implicitly discarded.

There is a second exact reduction of the same original score: condition
directly on \(O\), giving mean
\(L(\tau)=\sum_{x,j}e_{x,j}\tau_x m_{x+j}\) and a conditional linear
coefficient \(\sum_{x:x\sim i}e_{x,i-x}\tau_x\) at even site \(i\).
Thus, when all probes avoid both types of contact, the two
different inherited local scores \(A(m)\) and \(L(\tau)\) have identical
covariance with \(\prod_l p_l\). Their difference is an exact
null subtraction for these original buffered readouts. Both are
built on the same odd effective action; neither is posited as the
new pair Hamiltonian.

All identities pass from finite free boxes to the prescribed
critical free state at fixed \(R\), since the ingredients are
finite-support observables. They use the actual inherited action,
including four- and six-spin coefficients at zero perturbation.
In particular (4) and (5) are compatible: the part obstructing a
pair-only approximation cannot contribute directly to separated
products, but the surviving \(A(m)\) and \(\partial_i A(m)\) still
retain its coefficients through the full nonlinear conditional
means. The next estimate is their signed original response under
the physical closed-surface strain, including the necessary
contact. This step neither matches the translation Ward
normalization nor proves tightness of the separated response.

The unperturbed checkerboard action and magnetic contact
observations are already in the
[read-only Ising notes](https://github.com/TheorySwampland/ising-model-cache/blob/c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/checkerboard-noise.md).
The calculation here is for its original trace-free metric
derivative and the comparison of conditional noise with its
separated magnetic visibility.
