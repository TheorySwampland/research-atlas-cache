# Kink、support change 与 decoupling

## 1. 有限支持的局部解析性引理

考虑一个有限截断的 crossing extremal problem。令外部维数参数为 \(\theta=\Delta_\sigma\)，活跃谱数据为
\[
y=(p_1,\ldots,p_N,\Delta_1,\ldots,\Delta_N,\ldots),
\qquad p_i\ge0,
\]
并把 crossing 方程、归一化与活跃约束写成有限维解析系统
\[
F(\theta,y)=0.
\]

若在 \((\theta_*,y_*)\)：
1. \(D_yF(\theta_*,y_*)\) 可逆；
2. 所有活跃权重严格正；
3. 所有活跃维数严格位于 unitarity/gap 边界内部；
4. 没有谱点碰撞、逃向无穷或活跃约束切换；

则解析隐函数定理给出唯一局部解析分支 \(y(\theta)\)。任何沿该分支解析的 extremal objective 都不能在 \(\theta_*\) 出现真正 kink。

因此有限支持、非退化的 extremal family 若出现 kink，至少有一种机制发生：某个 OPE weight 到零；谱点碰撞或逃逸；某个维数触及约束边界；crossing Jacobian 退化；或活跃集切换。只有在后面几种机制被独立排除后，才能从 kink 推出 decoupling。

这条引理是有限维 IFT 结论，不自动推广到无限谱。无限维版本需要适当的 Banach/Fredholm 设置、紧性和高能尾控制。

## 2. 与 Ising spin-2 branch 的关系

Cappelli–Maffi–Okuda 的数值分析指出：二维 Ising 中，\(\epsilon=\phi_{1,3}\simeq\phi_{2,1}\) 的 level-2 Virasoro null vector 导致 \((\Delta,\ell)=(3,2)\) channel 从 \(\sigma\times\sigma\) OPE 消失；沿维数延拓，该 spin-2 structure constant 的消失在数值上延续到 \(d=3\)。这是一个有动机的候选 support-change 机制，但三维结论仍是 EFM 数值证据。

三维没有二维 Virasoro 代数。不能把二维的 level-2 Virasoro null vector直接称为三维 \(SO(3,2)\) conformal descendant null state。三维候选现象应先表述为：某个 spin-2 primary 的 \(\sigma\sigma\) OPE spectral atom 在 Ising kink 处消失。它可能仍耦合于 \(\epsilon\epsilon\) channel；mixed Gram matrix 可以区分 channel-specific decoupling 与整个 pair-sector 的消失。

## 3. 结构性目标

希望建立的链条是

\[
\text{crossing extremality}
\Longrightarrow
\text{active spectral support change}
\Longrightarrow
\text{vanishing primary atom}
\Longrightarrow
\text{mixed Gram-kernel null direction}.
\]

当前只有：
- 有限支持、非退化情形下的 IFT 机制；
- primary spectral atom 的投影表述；
- 文献中对候选 spin-2 branch 的数值证据。

缺少的是 Ising crossing extremal family 的精确存在/唯一性、无限谱的 transversality，以及候选 branch 的 exact zero 证明。故目前不能宣称 Ising kink 已被证明具有此种刚性。

## 4. 可执行的下一步

1. 先在 mixed Gram kernel 中实现 stress tensor 的 Ward-identity subtraction；再构造 spin-2 primary spectral window，追踪 \(\sigma\sigma\) 与 \(\epsilon\epsilon\) 两个 coupling components。
2. 将有限维 IFT 引理升级到带谱尾控制的无限维矩问题；明确需要何种 Fredholm/nondegeneracy 假设。
3. 与 Reehorst mixed \(\sigma-\epsilon\) crossing system 对照：目标优先是去掉 \(\Delta_{T'}\ge11/2\) 的先验假设，而不是把该假设写进新的 localizer 后宣称解决。
4. 只有当 exact/interval-certified Gram data 显示稳定的 projected null direction 时，才继续尝试把它提升为 exact decoupling theorem。
