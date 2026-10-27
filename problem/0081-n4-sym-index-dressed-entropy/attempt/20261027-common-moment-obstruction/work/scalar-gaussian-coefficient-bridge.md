# A one-charge Gaussian criterion for the original signed coefficient window

Date: 2026-10-28. Ninth continuation. This is an analytic coefficient-transfer theorem, not a numerical pressure estimate. It retains the exact SU(N) coefficients and the all-integer-rank order of limits. The required localized pressure asymptotics are **not** proved here.

## Setting and exact positive norm

Write n=N², a=(a₁,a₂,a₃,a₄), a⊥=(a₂,a₃,a₄), and use the original signed integer coefficients c_N(a). The inherited support and strict chamber are
\[
 C=\{a:a_i\ge0,\ a_i+a_4\ge0\ (i=1,2,3)\},
\]
\[
 K=\{\beta:\beta_i>0\ (i=1,2,3,4),\
                    \beta_1+\beta_2+\beta_3-\beta_4>0\}.
\]
The exact coefficient majorant from the pinned upstream `envelope.md` is
\[
 A_N(\beta):=\sum_a|c_N(a)|e^{-\beta\cdot a}
 \le e^{(n-1)H(\beta)},\qquad \beta\in K,
 \tag{1}
\]
where H is finite and locally bounded on K. No conjectural entropy enters (1).

Use the three-dimensional transverse chamber
\[
 K_\perp=\{\lambda=(\lambda_2,\lambda_3,\lambda_4):
 \lambda_j>0,\ \lambda_2+\lambda_3-\lambda_4>0\}.
\]
For any fixed τ>0, u∈R and λ∈K⊥ define
\[
 Z_{N,\tau}(u,\lambda)=\sum_{a\in\mathbb Z^4}|c_N(a)|^2
 \exp\left[-2\lambda\cdot a_\perp
            -\frac{2\tau}{n}(a_1-nu)^2\right],
\qquad G_{N,\tau}=\frac{1}{2n}\log Z_{N,\tau}.
 \tag{2}
\]
The sum uses the absolute square of each coefficient **after** its internal boson–fermion cancellation. It is not an unsigned state count, a squared signed window sum, or a gauge-integrand modulus.

Here Z has no added one. It is strictly positive because c_N(0)=1, and G may be negative away from the target. Added-one local windows are restored in the theorem below rather than silently dropped.

For any b>0, β=(b,λ) belongs to K. Completion of the scalar square gives
\[
 Z_{N,\tau}(u,\lambda)
 \le e^{2nbu+nb^2/(2\tau)}
       \sum_a|c_N(a)|^2e^{-2\beta\cdot a}
 \le e^{2nbu+nb^2/(2\tau)} A_N(\beta)^2.
 \tag{3}
\]
Thus (2) converges for every stated parameter, and
\[
 -\tau u^2\le G_{N,\tau}(u,\lambda)
 \le H(b,\lambda)+bu+\frac{b^2}{4\tau}.
 \tag{4}
\]
The same argument at slightly shifted parameters controls polynomial charge factors, justifies differentiation of the sum, and proves smoothness. In particular all exponential moments used below exist in a neighborhood of zero.

## Exact convexity and tilt identity

Let μ_{N,τ,u,λ} be the probability distribution obtained by dividing the summands in (2) by Z, and put X=a/n. Then
\[
 \partial_uG_{N,\tau}=2\tau(\mathbb E X_1-u),\qquad
 \nabla_\lambda G_{N,\tau}=-\mathbb E X_\perp.
 \tag{5}
\]
The function J_{N,τ}=G_{N,τ}+τu² is convex in the four real parameters (u,λ). More explicitly, with
\[
 Y=(2\tau X_1,-X_2,-X_3,-X_4),
\]
its Hessian is
\[
 \nabla^2J_{N,\tau}=2n\operatorname{Cov}_\mu(Y)\succeq0.
 \tag{6}
\]
These are finite-rank identities; no limiting differentiability is assumed.

For t=(t₁,t⊥) sufficiently small that λ−t⊥∈K⊥,
\[
 \frac1{2n}\log\mathbb E_\mu e^{2nt\cdot X}
 =G_{N,\tau}\left(u+\frac{t_1}{2\tau},\lambda-t_\perp\right)
  -G_{N,\tau}(u,\lambda)+ut_1+\frac{t_1^2}{4\tau}.
 \tag{7}
\]
This follows by completing one Gaussian square. The sign of the transverse shift and the quadratic scalar correction are essential.

## A tangent criterion requiring no global pressure limit

Fix p₀=(u₀,λ₀), τ>0 and a target α∈int C. Put
\[
 d=(2\tau(\alpha_1-u_0),-\alpha_2,-\alpha_3,-\alpha_4).
\]
Let g₀∈R and assume the proposed reconstructed entropy
\[
 s_0=g_0+\lambda_0\cdot\alpha_\perp
             +\tau(\alpha_1-u_0)^2
 \tag{8}
\]
is positive. Define the actual all-rank upper/lower pressures
\[
 \overline G(p)=\limsup_{N\to\infty}G_{N,\tau}(p),\qquad
 \underline G(p)=\liminf_{N\to\infty}G_{N,\tau}(p).
\]

**Theorem.** Suppose
\[
 \underline G(p_0)\ge g_0,
 \tag{9}
\]
and, for each of the eight signed coordinate vectors v in parameter space,
\[
 \limsup_{\delta\downarrow0}
 \frac{\overline G(p_0+\delta v)-g_0-\delta d\cdot v}{\delta}
 \le0.
 \tag{10}
\]
Then the original, already-signed coefficient windows satisfy
\[
 \boxed{s_-(\alpha)=s_+(\alpha)=s_0.}
 \tag{11}
\]
In addition, μ_{N,τ,p₀} concentrates exponentially in every fixed charge neighborhood of α. All rank limits in this statement run through every integer N≥2. No coefficient subsequence, rank-dependent window, presumed saddle, or global coefficient large-deviation principle is assumed.

**Proof of the central pressure limit.** Convexity in any transverse coordinate gives
\[
 G_{N,\tau}(p_0)\le\tfrac12
 [G_{N,\tau}(p_0+\delta e_{\lambda_2})
 +G_{N,\tau}(p_0-\delta e_{\lambda_2})].
\]
Take the upper rank limit, apply the two corresponding conditions (10), and then let δ↓0. The linear terms cancel, proving overline G(p₀)≤g₀. With (9), this proves G_{N,τ}(p₀)→g₀.

**Proof of concentration.** In each positive or negative coordinate direction, (7), (9)–(10) imply
\[
 \limsup_{N\to\infty}\frac1{2n}
       \log\mathbb E_\mu e^{2ntX_j}
 \le t\alpha_j+o(|t|),\qquad t\to0.
 \tag{12}
\]
The scalar term t²/(4τ) is absorbed into o(|t|); its linear contribution from (7) is u₀t, giving α₁t with the scalar component of d. For a fixed ε>0, choose a sufficiently small **fixed** t of the appropriate sign. Chernoff's inequality now gives an exponentially negative bound for each event X_j≥α_j+ε or X_j≤α_j−ε. A union over eight events proves
\[
 \mu_{N,\tau,p_0}(\|X-\alpha\|_\infty<\epsilon)
 \ge1-e^{-c_\epsilon n}
 \tag{13}
\]
for all sufficiently large N, with some c_ε>0. Choice of t follows choice of ε and precedes the rank limit.

**Proof of window transfer.** Let
\[
 w(x)=\lambda_0\cdot x_\perp+\tau(x_1-u_0)^2,
\]
and W=W_{N,ε}(α). Exactly,
\[
 Z_{N,\tau}(p_0)\mu(W)e^{2n\inf_{W/n}w}
 \le\sum_{a\in W}|c_N(a)|^2
 \le Z_{N,\tau}(p_0)e^{2n\sup_{W/n}w}.
 \tag{14}
\]
For the lower bound use (13). First take lower or upper all-rank limits at fixed ε. Then shrink ε; continuity of w yields the common value g₀+w(α)=s₀. Since s₀>0, adding one to the local square sum changes neither resulting rate. Finally, for m=#W,
\[
 (1+\sum_W|c_N|^2)^{1/2}
 \le1+\sum_W|c_N|
 \le(m+1)^{1/2}(1+\sum_W|c_N|^2)^{1/2}.
\]
Here m=O_ε(n⁴). The logarithmic difference divided by n vanishes, proving exactly (11) for the problem's definition. This also treats potential zero coefficients correctly: (13)–(14) establish sufficient local mass rather than excluding zero subsequences by assumption.

## A two-strength variant for the scalar-centered target

When α₁=u₀, the two scalar-center tangent conditions can instead be replaced by one upper norm bound at a **weaker fixed penalty**. Choose 0<τ′<τ. Suppose
\[
 \liminf_NG_{N,\tau}(p_0)\ge g_0,
 \qquad \limsup_NG_{N,\tau'}(p_0)\le g_0,
\]
and retain the six transverse conditions (10) at strength τ. Monotonicity Z_{N,τ}≤Z_{N,τ′} proves convergence of both central pressures to g₀. Moreover,
\[
 \mu_{N,\tau,p_0}(|X_1-u_0|\ge\epsilon)
 \le e^{-2n(\tau-\tau')\epsilon^2}
       \frac{Z_{N,\tau'}(p_0)}{Z_{N,\tau}(p_0)}.
\]
Thus the scalar coordinate is exponentially concentrated without a center derivative. The transverse Chernoff proof is unchanged, and (11) follows with s₀=g₀+λ₀·α⊥>0. Both strengths are fixed before N→∞. This variant is useful on the supported dressed ray, whose geometric mixed pressure has the same target value at every positive strength. The transverse conditions remain necessary inputs to this argument; a scalar localization estimate alone is insufficient.

## Differentiable-pressure corollary

A useful sufficient hypothesis for (9)–(10) is pointwise convergence G_{N,τ}→G_τ on an open neighborhood of p₀, with finite limit differentiable at p₀. Then
\[
 \alpha_1=u_0+\frac{\partial_uG_\tau(p_0)}{2\tau},\qquad
 \alpha_\perp=-\nabla_\lambda G_\tau(p_0),
\]
\[
 \boxed{s_-(\alpha)=s_+(\alpha)=
 G_\tau(p_0)+\lambda_0\cdot\alpha_\perp
                    +\tau(\alpha_1-u_0)^2}
 \tag{15}
\]
whenever the displayed α is interior and the right side is positive. The theorem only needs the weaker eight directional upper germs plus one lower value, not convergence of a pressure on its full domain.

Unlike strict canonical exposure, (15) is compatible with a scalar-dressing plateau: the center u is an independent localization parameter, not a strictly positive scalar chemical potential. The [dressed-ray note](scalar-gaussian-dressed-ray.md) identifies the exact target value and derivatives from the prescribed gravitational sheet.

## Uniform tail control for the local-to-global direction

This lemma is needed when deriving a **necessary** Gaussian pressure condition from a proposed full coefficient entropy. Set
\[
 T(x)=x_2+x_3+x_4,\qquad
 \kappa_\lambda=\min(\lambda_2,\lambda_3,\lambda_4,
                       \lambda_2+\lambda_3-\lambda_4)>0.
\]
On C, T≥0 and λ·x⊥≥κ_λ T. To check this, write x⊥=(b₂,b₃,k) when x₄≥0, and x⊥=(b₂+k,b₃+k,−k) when x₄<0, with b₂,b₃,k≥0. In either case T=b₂+b₃+k.

Choose b>0 and β'=(b,λ/2)∈K. For any subset E of the intensive charge cone,
\[
 \frac1{2n}\log\sum_{a/n\in E}|c_N(a)|^2
 e^{-2\lambda\cdot a_\perp-2\tau n(a_1/n-u)^2}
 \le H(\beta')+
 \sup_{x\in E}\{bx_1-\tfrac12\lambda\cdot x_\perp
                         -\tau(x_1-u)^2\}.
 \tag{16}
\]
Indeed extract the positive sum weighted by e^{-2β'·a}, bound it by A_N(β')², and use (1). If E is the complement of {0≤x₁≤R, 0≤T(x)≤R}, the right side tends to −∞ as R→∞. This convergence is uniform when τ is bounded away from zero and (u,λ) ranges over a compact subset of R×K⊥. The set {x₁≤R,T≤R} is compact in C; T controls all three transverse coordinates, including the negative-spin-coordinate branch.

Thus the mixed ensemble has the exact tail control needed for compact finite-cover arguments. It does not require convergence at the singular scalar fugacity x₁=1.

## Dependency and limitation

The support, vacuum and absolute coefficient majorant are inherited from `envelope.md` at source commit fa83ee2114784bf15feb4deebdc192b9a7d71d37. The general Gaussian-ensemble/exposure principle is established statistical-mechanics theory, not claimed as new. This note gives a direct four-charge proof for the original SU(N) coefficients, with a penalty in just the dressing direction, explicit all-rank tangent hypotheses, and the specified window order. Neither (9), (10), nor the required pressure germ is asserted for the physical index at the target. See [the source record](scalar-gaussian-source.md).
