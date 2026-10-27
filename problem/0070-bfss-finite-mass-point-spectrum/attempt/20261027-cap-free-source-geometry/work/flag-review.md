# Targeted check: cap-free flag cover

Checked by the spectral-route agent against the specific proof supplied by the root. **Verdict: valid.** No broad proof audit or additional numerical test was performed. The sole terminology correction is that $q=N^2-\sum_jn_j^2$ is the **real** flag dimension; its complex dimension is $q/2$.

## Horizontal logarithm

Let $K=\prod_jU(n_j)$. Choose $u=gk\in gK$ minimizing the bi-invariant Hilbert--Schmidt distance from $I$. Compactness of $K$ supplies the minimizer. A minimizing Hermitian logarithm $u=e^{iH}$ has $\|H\|_{\rm op}\le\pi$ and $\|H\|_{\rm HS}=d(I,gK)$.

For every block-diagonal Hermitian $B$ and real $t$, the path

$$
c_t(s)=e^{isH}e^{istB},\qquad s\in[0,1],
$$

starts at $I$ and ends in $gK$. Its squared speed is the constant

$$
\|H\|_{\rm HS}^2+2t\operatorname{Tr}(HB)+t^2\|B\|_{\rm HS}^2.
$$

Its length squared is therefore this expression and is bounded below by $d(I,gK)^2=\|H\|_{\rm HS}^2$. Both signs of $t$ force $\operatorname{Tr}(HB)=0$, so $H$ has zero diagonal blocks. This proof never differentiates the distance or a logarithm branch and remains valid at the cut locus.

The off-block Hermitian radius-$\pi$ operator-norm ball is a real $q$-dimensional norm ball. A maximal $\kappa$-separated subset has at most $(1+2\pi/\kappa)^q$ points by disjoint-ball volume comparison. Duhamel's formula gives $\|e^{iH}-e^{iH'}\|_{\rm op}\le\|H-H'\|_{\rm op}$, so this provides the asserted unitary-representative cover of the entire quotient.

## Actual tuple transfer and Euclidean exponent

If $|y|\le R$, $e_P(y)\le\delta$ and $P=UP^0U^*$, set $z=\mathsf E_Py$. Then $|z|\le R$. For $\|U-V\|_{\rm op}\le\kappa$, the tuple $w=VU^*zUV^*$ is block diagonal for $Q=VP^0V^*$ and satisfies $|w-z|\le2R\kappa$. Hence

$$
e_Q(y)\le\delta+2R\kappa.
$$

No matrix cap or number-of-block factor is used. Taking $\delta=\eta\sqrt q/N$, $\kappa=v\delta/(2R)$ and the fixed-flag $9q$-normal-dimensional volume estimate gives, for $\eta\le R$,

$$
\frac{|\{y\in B_{9d}(R):e_{\boldsymbol n}(y)\le\eta\sqrt q/N\}|}
{|B_{9d}(R)|}
\le\min\left\{1,
\left[C_v\frac N{\sqrt q}(\eta/R)^8\right]^q\right\},
$$

where $d=N^2-1$ and $C_v=(1+4\pi/v)(1+v)^9e^{9/2}$. At $v=1/8$, $C=(1+32\pi)(9/8)^9e^{9/2}$ is valid. For $q\ge\theta N^2$, this replaces the cap-substitution loss by $\theta^{-1/2}$; if the resulting base is below one, summing all profiles costs at most $2^{N-1}$ and preserves the exponent $\theta N^2$.

## Gaussian caveat and exact radial factor

The ball proof alone does not justify substituting a Gaussian rms radius for $R$. The Gaussian radius is unbounded. A correct extension first runs the same cover on the sphere $|y|=r$; the fixed-flag beta-distribution bound has the same normal factor. For an isotropic Gaussian in dimension $9d$ with mean squared radius $R^2$, integration then introduces the explicit factor

$$
F_{d,q}=(9d/2)^{4q}
\frac{\Gamma(9d/2-4q)}{\Gamma(9d/2)},
\qquad
\mathbb E|y|^{-8q}=R^{-8q}F_{d,q}.
$$

Thus the Gaussian tube probability is at most

$$
\min\left\{1,
F_{d,q}\left[C\frac N{\sqrt q}(\eta/R)^8\right]^q\right\}.
$$

The moment is finite because $8q<9d$. The gamma recurrence and a right-Riemann-sum bound for $-\log(1-t)$ give

$$
\log F_{d,q}\le(4-\tfrac12\log9)q+\log9\le4q,
$$

using the even integer $q\ge2$. Hence replacing $C$ by $e^4C$ is a simpler valid Gaussian version. The exact radial debit should be retained or explicitly paid.

## Scope of the Sobolev alternative

Sobolev/Hölder supplies $\|\mathbf1_\Omega\psi\|^2\le S_{9d}|\Omega|^{2/(9d)}\|\nabla(\chi_R\psi)\|^2$. With an actual local kinetic bound, the new tube fraction therefore gives a rank-uniform width factor $[C\theta^{-1/2}(\eta/R)^8]^{2q/(9d)}$. This is useful for general controlled form vectors but is weaker than the exponential-in-$d$ occupation from a separated local Dirichlet gap plus a buffered exact equation. It should not be described as a stronger large-rank exclusion.
