# 本轮结果：完整 G_L 与所有深度的 b=2 小影层闭合

日期：2026-10-29。状态：下述实际 raw second-compound 定理已证明，
适用所有奇数 \(q\ge5\)，因此包含当前目标的全部 \(q\ge11\)。
完整二阶 \(\eta\)-cohomology 单射、第一壁及原始全参数 RC 仍未证明。

## 1. 主定理：整个 b=2 投影的统一排除

设 \(q=2h+1\ge5\)，\(\dim U=q\)，\(r=h+1\)，
\(Z=E\otimes H\)，其中 \(\dim E=2r=q+1\)，\(\dim H=2\)。
令 \(S=\mathbb C[x,y,z]\) 通过实际 body 的三个二形式作用。
对同一个实际 ternary alternating net \(\Omega\)，保留完整 raw 核

\[
X_\Omega=
\ker\!\left[
\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{q-1}Z
\longrightarrow
\Lambda^2U^*\otimes\Lambda^{q+3}Z
\right].
\tag{1.1}
\]

对 \(a\in\Lambda^2U\otimes\Lambda^{q-1}Z\)，记

\[
\mathcal S(a)=
\operatorname{im}\!\left[(\Lambda^2U)^*
\xrightarrow{a}\Lambda^{q-1}Z\right],
\qquad
\sigma_2(a)=\dim S_2\mathcal S(a).
\tag{1.2}
\]

这里 \(\sigma_2\) 是实际 body 二次乘法的影维数；它不是 eta 的
第四、第三 exterior shadow 评估秩。

**主定理。** 对每个奇数 \(q\ge5\)，存在一个非空实际-net Zariski
开集，使得其中每个 \(\Omega\) 同时满足

\[
\boxed{
a\in X_\Omega,\quad \sigma_2(a)\le5
\quad\Longrightarrow\quad
\operatorname{pr}_{b=2}(a)=0.}
\tag{1.3}
\]

投影保留完整 body 分解中的全部 \(b=2\) 成分：

\[
\Lambda Z=
\bigoplus_{a_0+b\le r}
V_{\operatorname{Sp}(E)}(2^{a_0},1^b)\otimes M_{a_0,b},
\qquad
s=r-a_0-b.
\tag{1.4}
\]

在 (1.3) 中，\(b=2\) 的深度 \(0\le s\le h-1\) 全部包括；
所有 symplectic multiplicities、任意系数秩、不同深度和其它 body
labels 之间的系数关联全部保留。

更强的正深度见证是一个明确的实际等变 net。对每个 \(s\ge1\)，令
\(M^{(s)}\) 为完整 \(b=2\) 模，临界源为
\(M^{(s)}_s=S_s\otimes\operatorname{Sym}^2H\)。在固定
\(U=\operatorname{Sym}^{2h}\mathbb C^2\) 上取

\[
E=u\partial_v,\qquad F=v\partial_u,\qquad
H=u\partial_u-v\partial_v,\qquad
\boxed{\Omega_*=xF-yH-zE.}
\tag{1.5}
\]

偶次 symmetric power 的不变对称形式将这三个算子识别为实际 skew
maps \(U\to U^*\)。同一个 \(\Omega_*\) 对每个正深度、每个
系数秩都满足

\[
K_{\Omega_*}^{(s)}a=0,\quad
\dim S_2\mathcal S(a)\le5
\quad\Longrightarrow\quad a=0,
\tag{1.6}
\]

其中 \(K^{(s)}\) 是字面的 \(\Lambda^2\Omega_*\) 后接完整 body
乘法。深度零则与原始 adjacent-primitive 单射的非空开集相交；
不要求 (1.5) 自身同时见证深度零。

完整证明见 [all-depth-five-shadow.md](../work/all-depth-five-shadow.md)。

## 2. 原交接首项：完整三维 G_L 已经排除

前次交接留下的完整深度一三空间为

\[
G_x=\langle\alpha,\beta,\delta\rangle,\qquad
\alpha=xe^2,\quad
\beta=2ye^2+3xef,\quad
\delta=\tfrac13ze^2+2yef+xf^2,
\tag{2.1}
\]

以及沿 null conic 变换所得的 \(G_L\)。
其二次影维数为五。此前 rank-two normal form 中的
\(A=\epsilon C\) 不适用于一般三系数源。

本轮保留 \(A,B,C\in\Lambda^2U\) 独立，直接证明对所有奇数
\(q\ge5\)，一个非空实际-net 开集上同时有

\[
\boxed{
\ker\!\left[
\Lambda^2\Omega\big|_{\Lambda^2U\otimes G_L}
\right]=0
\quad\text{对每个 null }[L].}
\tag{2.2}
\]

在 (1.5) 的实际见证处，用 \(EE=E_1E_2\)、
\(HH=H_1H_2\)、\(FE=F_1E_2+E_1F_2\) 等记号，
完整五方程为

\[
\begin{aligned}
HH A+4FH B+8FF C&=0,\\
HE A+(4FE-\tfrac32HH)B-\tfrac43FH C&=0,\\
EE A+\tfrac53FE C&=0,\\
HE B+2FE C-\tfrac13HH C&=0,\\
EE B-\tfrac13HE C&=0.
\end{aligned}
\tag{2.3}
\]

\(\Omega_*\) 对 body 和 auxiliary 的对角 \(\operatorname{SL}_2\)
作用不变，而 \(G_x\) 是 Borel-stable。因此非零受限核必有最高权向量。
辅助最高向量精确为

\[
v_J=\mathfrak d^{\,n}(u_1u_2)^J,\qquad
\mathfrak d=u_1v_2-v_1u_2,\qquad
n=2h-J,\qquad J=1,3,\ldots,2h-1.
\tag{2.4}
\]

每个奇数 spin 出现一次，不存在偶数 spin。三个情形分别得到：

| 最高权源的最后非零系数 | 实际方程中的非零障碍 |
| --- | --- |
| \(C\ne0\) | \(\frac23[J(J+1)-6h(h+1)]v_J\) |
| \(C=0,\ B\ne0\) | \(EEB=0\) 先强制 \(n=1\)，再得 \(6h(h+2)(t_1+t_2)(t_2-t_1)\) |
| \(B=C=0,\ A\ne0\) | \(EEA=0\) 先强制 \(n=1\)，再得 \(4h(h-1)A\) |

这些量在全部 \(h\ge2\) 均非零。等变性使同一见证覆盖每个 \(L\)；
projective kernel incidence 的 proper projection 给出一个同时开集，
不交换无限多个逐点 generic 条件的量词。

另有一个独立的固定 \(G_x\) 二元退化证明：在 canonical binary
pencil 上令第三矩阵为 \(tY_0\)，保留完整一阶 repairs，二阶 cokernel
方程排除整个初始核。它单独只给固定方向见证；所有方向的同时性由
上述等变证明承担。

详见：

- [完整三空间等变证明](../work/depth-one-representation.md)；
- [独立二元退化证明](../work/binary-degeneration.md)；
- [另一 monomial basis 的独立核验](../work/three-space-review.md)。

## 3. 更高深度的完整 body 结论

对 \(s\ge1\)，实际关系由

\[
(x+2ty+t^2z)^{s+1}(e+tf)^2
=\sum_{j=0}^{2s+4}t^jR_j
\tag{3.1}
\]

给出。临界源无关系，目标取全部 degree-\(s+2\) relation image；
第一 syzygy 在 degree \(s+4\)，因而本轮使用的 relation image
确实为完整的
\(S_1\otimes V_{2s+4}=V_{2s+6}\oplus V_{2s+4}\oplus V_{2s+2}\)。

本轮统一证明了以下四项。

**不变二次式同构。** 对所有 \(s\ge1\)，

\[
\boxed{
\Delta=xz-y^2:
M^{(s)}_s\xrightarrow{\sim}M^{(s)}_{s+2}.}
\tag{3.2}
\]

证明在完整 presentation 中比较最高权；唯一可能的 kernel 最高线
为 \(x^se^2\)，而其 \(\Delta\) 像非零。源、目标维数相同。

**低影最高线和唯一 Borel-fixed 平面。** 对所有 \(s\ge2\)，
影至多五的 Borel-fixed 个体线只有

\[
\begin{aligned}
\alpha_s&=x^se^2,\\
\theta_s&=x^{s-1}(ye^2-xef),\\
\zeta_s&=x^{s-1}(ze^2-2yef+xf^2)
+2(s+1)(s+3)\Delta x^{s-2}e^2.
\end{aligned}
\tag{3.3}
\]

其二次 annihilators 分别为 \(xS_1,\mathbb Cx^2,\mathbb Cx^2\)。
所有五影平面的闭 determinantal locus 只有一个 Borel-fixed point：

\[
\boxed{
\Pi_s=\langle\alpha_s,\beta_s\rangle,\qquad
\beta_s=2s x^{s-1}ye^2+3x^sef.}
\tag{3.4}
\]

这不是声称全部五影平面都等于 \(\Pi_s\) 的 orbit。
证明保留完整 null-square kernel；\(s=2\) 的 weight-zero 例外已单独
精确排除。

**完整二次逆像。** 令 \(T_s=S_2\Pi_s\)，则对所有 \(s\ge2\)，

\[
\boxed{
\{\gamma\in M^{(s)}_s:S_2\gamma\subset T_s\}=\Pi_s.}
\tag{3.5}
\]

所以高深度不存在维数至少三、二次影至多五的系数空间。
这一结论通过 Grassmannian 上的闭 incidence 和 Borel fixed point
推出；不需要假设平面 locus 光滑、reduced，或已完成其几何分类。

**全部 multiplicities 的三空间刚性。** 在正深度完整 \(b=2\)
和式中，若 \(\dim\mathcal S\ge3\) 且
\(\dim S_2\mathcal S\le5\)，则必有

\[
\mathcal S=v\otimes G_L
\tag{3.6}
\]

位于深度一，且 \(\dim\mathcal S=3\)。不同 multiplicity 的
系数关联由实际 annihilator 和目标恒等式强制为同一标量，
不能把不同 multiplicity 分别自由选择。

完整证明见 [higher-depth-shadow.md](../work/higher-depth-shadow.md)。

## 4. 从 Borel-fixed 点到所有实际小影源

关键进展是无需分类每个高深度平面，也能证明实际 raw 排除。

首先，同一个 (1.5) 在每个 canonical plane \(\Pi_s\) 上单射。
源 \(P\alpha_s+Q\beta_s\) 的五个实际方程为

\[
\begin{aligned}
HH P+(s+3)FH Q&=0,\\
HE P+\bigl((s+3)FE-\tfrac32HH\bigr)Q&=0,\\
EE P&=0,\\
HE Q&=0,\\
EE Q&=0.
\end{aligned}
\tag{4.1}
\]

若 \(Q\ne0\) 为最高向量，则最后方程强制 \(n=1,J=2h-1\)；
第一方程变为

\[
\boxed{
6h(h+s+1)(t_1+t_2)(t_2-t_1)\ne0.}
\tag{4.2}
\]

若 \(Q=0\)，障碍仍是 \(4h(h-1)P\ne0\)。
另外，\(\theta_s,\zeta_s\) 的 annihilator 恰为 \(\mathbb Cx^2\)，
故其实际受限核的最高向量必须同时满足 \(EE P=HH P=0\)，
上述最高权计算再次排除它。
这里没有断言这两个算子在整个辅助空间上的公共核为零。

最后，对完整张量定义

\[
\Phi_a:S_2\otimes(\Lambda^2U)^*\to M^{(s)}_{s+2},
\qquad
\Phi_a(Q\otimes\lambda)=Q(\lambda\otimes1)a.
\tag{4.3}
\]

它满足 \(\operatorname{rank}\Phi_a=\dim S_2\mathcal S(a)\)，
且矩阵项对 \(a\) 线性。因此

\[
\{[a]:K_{\Omega_*}^{(s)}a=0,\ 
\operatorname{rank}\Phi_a\le5\}
\tag{4.4}
\]

是 projective、closed、Borel-stable 的完整张量 locus。
若非空，其 Borel-fixed 张量线的系数空间也是 Borel-stable：

- 一维情形由上述最高线排除；
- 二维情形只能为 \(\Pi_s\)，由 (4.1) 排除；
- 三维以上在 \(s\ge2\) 不存在；在 \(s=1\) 只能是 \(G_x\)，
  由完整三空间定理排除。

故 (4.4) 为空。这个论证自然包含系数秩下降，始终使用同一实际矩阵的
所有系数。再对 \(\Omega\) 作 proper projective incidence，
得到所有 physical 正深度同时成立的非空开集。
投影到任意深度并对全部 symplectic 因子取任意线性泛函，即得到完整
正深度投影排除。与原始深度零单射的开集相交，完成 (1.3)。

## 5. 已知结果范围的重新核查

| 输入或本轮结论 | 已证明的范围及限制 |
| --- | --- |
| 既有 \(k=1\) 实际 eta 单射 | 奇数 \(q\ge7\)，body degree 至多 \(q\)，保留完整 incoming image |
| 既有 cubic-primitive elimination | 奇数 \(q\ge9\)，须先使用它再进入 literal raw equation |
| 既有一般 rank-one raw 排除 | 奇数 \(q\ge9\)；原 \(q=7\) 例外未被一般地关闭 |
| 既有完整 depth-zero adjacent \(b=2\) 单射 | 实际独立范围为 \(h\ge2\)，即奇数 \(q\ge5\) |
| 本轮完整 \(G_L\) 单射 | 奇数 \(q\ge5\)，对所有 null \(L\) 同时成立，无系数秩限制 |
| 本轮完整 \(b=2\) 投影排除 | 奇数 \(q\ge5\)，所有深度、所有 multiplicities；假设全局二次影至多五 |

原始 adjacent 证明中的 \(h\ge3\) 出现在与 bare scalar channel
组合的进一步结论，不应误当成 adjacent 本身的范围。
本轮 \(b=2\) 的小影 rank-one 证明是新的直接证明，故 (1.3) 不必
继承一般 rank-one 定理的 \(q\ge9\) 下界。

在此前 \(c(K)=7\) 的 rank-two 层，已有
\(\dim S_2\mathcal S(a)=5\)，所以本轮将它的整个 \(b=2\) 投影清除，
不再仅是深度一。该 response-seven 条件不是主定理的假设。

## 6. 到原题仍有的缺口与下一步

本轮关闭了前次交接中的完整 \(G_L\) 和所有深度的 \(b=2\) 小影层。
以下部分仍需继续：

1. **二次影至少六的实际源。** 包括 \(b=2\) 在内，本轮不证明完整
   multiplicity module 的单射；一般系数秩和不同 labels 的混合仍在。
2. **小影层的其它 labels。** Scalar 分支与 \(b\ge4\) 的正 labels
   未由 (1.3) 排除；原 response-seven 层的 constant individual
   quadratic-rank-five 约束仍可使用。
3. **完整 eta incidence。** 必须对实际 coefficient-span image
   \(\Sigma_{t,r}(\Omega)\) 建立相应维数不等式，或者给出等价的完整
   raw-cycle 排除。正确评估秩仍为
   \[
   R(\mathcal S)=
   \dim(\mathcal S\wedge\Lambda^4Z)
   +\dim(\mathcal S\wedge\Lambda^3Z).
   \tag{6.1}
   \]
   本轮的 body 二次影 incidence 不能替代它。
4. **完整 corrected differential。** 二阶整体闭合后，仍须检查
   同一实际矩阵的高阶 compounds 或完整 Schur residual，保留
   eta-boundaries、全部 incoming image、primitive repairs 和 spectator。
5. **第一壁及更大 N。** 当前尚未得到
   \[
   \ker(C\wedge:\Lambda^{q+1}V\to\Lambda^{2q+1}V)=C\wedge V
   \quad(\dim V=3q+3),
   \tag{6.2}
   \]
   更大 \(N\) 的统一归纳也没有因此自动成立。

下一轮应从 scalar / higher-positive-label 小影层或大影实际
coefficient-span incidence 继续，不应重新处理已完成的 \(G_L\)
或 \(b=2\) 五影层。等变见证与闭张量 incidence 提供了一个可复用的
证明方式，但更高 labels 的固定点分类和实际最高权方程仍须重新证明。

全部结果为统一符号证明，未使用有限 \(q,N\) 参数验秩作结论。
详细来源、独立审核和当前交接分别见
[source-audit.md](../source-audit.md)、
[three-space-review.md](../work/three-space-review.md) 和
[HANDOFF.md](../work/HANDOFF.md)。

