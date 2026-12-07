# 上磁端与四次漂移近邻重合时的严格负贡献

取[穿源公式 (2)–(8)](source-crossing-drift.md)的两枚固定非负光滑磁窗。上窗在 $q=e_1$ 的右方，下窗在左方。两窗也分居固定法向切面的两侧，均有正的宏观缓冲。记上端为 $y$、下端为 $z$，上半空间内的漂移锚点为 $x$。取
$$
 A_x=\{x\pm e_2,x\pm e_3\},\quad W=\sum_{i\in A_x}\sigma_i,
 \quad P=\sum_{i<j\in A_x}\sigma_i\sigma_j,\quad Q=\prod_{i\in A_x}\sigma_i,
 \quad d_x=\sigma_{x-e_1}-\sigma_{x+e_1}.
$$
写 $o=G(2e_2)$，$b=G(e_2+e_3)$，$g_3=o+2b$，$G_4=\langle Q\rangle$。原两点 Wick 排序后的四次算符在每个自旋配置上都是
$$
 V_x^{(4)}=d_x(e_3(A_x)-g_3W)=d_x(Q-g_3)W .
$$
其真空均值在切向反射下为零。以下把上磁端恰在 $A_x$ 内的读数记为 $\mathcal V_{4,R}$，再加入 $y=x$ 的五点读数记为 $\mathcal V_{5,R}$。均沿用完整半空间漂移的 $R A_R^{-2}g(ay)f(az)$ 原权。每对 $(x,y)$ 只计一次。定义
$$
 \varepsilon_\beta=
 \begin{cases}
   4(g_3^2-G_4),&g_3\le1,\\
   4(g_3-G_4),&g_3>1 .
 \end{cases}                                                       \tag{1}
$$
则 $\varepsilon_\beta>0$，且对原接触 $\mathcal C_R$ 有
$$
 \begin{split}
 \mathcal V_{4,R}&\le-2\varepsilon_\beta\mathcal C_R+O(R^{-1}),\\
 \mathcal V_{5,R}&\le-2\left(1+\tfrac14\tanh(4\beta_c)\right)
                       \varepsilon_\beta\mathcal C_R+O(R^{-1}).
 \end{split}                                                       \tag{2}
$$
两项绝对值亦为 $O(1)$。因此在原来 $\mathcal C_R\ge c_0$ 的尺度上，这五种放置在实际半空间四次和里给出负的阶一读数。

## 固定面的三个矩

先将四个邻端的权都取成 $g(ax)$。对切向垂直镜面 $x_1=\mathrm{const}$ 作过站折叠，记 $J$ 为异号点集。$d_x$ 与左侧下端 $\sigma_z$ 的差侧成分给条件权 $T_J\ge0$，$\mathbb E T_J=\langle d_x\sigma_z\rangle$。只有 $x-e_1,x+e_1$ 互为异号才贡献。$T_J$ 是异号诱导图的二点核乘固定正系数，随 $J$ 增大而非减。固定面四点均属于同号子图，其偶自旋矩随 $J$ 增大而非增。两子图自旋给定 $J$ 条件独立，而 $J$ 正关联。故
$$
 \mathbb E[T_J\langle P\rangle_{J^c}]\le 2g_3\,\mathbb E T_J,
 \qquad
 \mathbb E[T_J\langle Q\rangle_{J^c}]\le G_4\,\mathbb E T_J .
$$
两条上界右边用的是无条件、原耦合矩。$\langle P\rangle=2o+4b$。同时 $\langle P\rangle_{J^c}\ge0$。这些比较可先在以镜面对称、以 $x$ 为中心的自由立方盒中作，四个固定面自旋的边缘矩再自由耗尽。[固定面上的条件铁磁模型与异号点集的 FKG](folded-bulk.md)

四枚横邻求和后，固定面插入恰为
$$
                 F=(Q-g_3)W^2=4Q+2(1-g_3)P-4g_3 .
$$
当 $g_3\le1$，以上两个 FKG 上界给 $\mathbb E[T_J\langle F\rangle_{J^c}]\le4(G_4-g_3^2)\mathbb E T_J$。由四点 Lebowitz 界，$G_4\le o^2+2b^2<g_3^2$，严格不等式用到 $b,o>0$。当 $g_3>1$，舍去非正的 $P$ 项得 $4(G_4-g_3)\mathbb E T_J$。四点矩至多一。即得 (1) 的严格系数。证明亦可直接用无限格 $g_3$ 作盒中的 Wick 系数，耗尽后两条边缘矩给同一结论。

上磁端恰为 $x$ 时，给定 $J$ 及其余同号自旋，因切向邻点异号，中心自旋的条件均值正好为 $\tanh(\beta_cW)$。新插入为 $(Q-g_3)W\tanh(\beta_c W)$。逐配置有
$$
 (Q-g_3)W\tanh(\beta_c W)
             \le \tfrac14\tanh(4\beta_c)(Q-g_3)W^2 .
$$
在 $|W|=4$ 取等号。在 $|W|=2$ 有 $Q=-1$，且 $\tanh(2\beta_c)/2\ge\tanh(4\beta_c)/4$。$W=0$ 时两边都消失。因此中心读数也有同方向的严格贡献。

## 恢复实际磁窗

对每个 $i=x+s\in A_x$，$|g(a(x+s))-g(ax)|\le C R^{-1}\psi(ax)$，其中 $\psi$ 是固定非负光滑包络，支撑仍在上窗缓冲区。相应固定面插入 $(Q-g_3)W\sigma_i$ 有一致上界，故其带 $d_x\sigma_z$ 期望的绝对值至多 $C\langle d_x\sigma_z\rangle$。于是恢复四个实际磁权的总代价是 $O(R^{-1})$ 乘以 $\psi,f$ 两窗的接触读数。后一接触为 $O(1)$，因为可把中心差移至 $\psi$，再用 $A_R^2=R^3\chi_R$ 及 $\chi_{CR}\le C'\chi_R$。同一论证给两种完整局部读数的绝对上界 $O(1)$。固定 $R$ 时这些锚点和磁端都有限，充分大的 $R$ 时全部锚点在上半空间内部。由接触定义 $R A_R^{-2}\sum g(ax) f(az)\langle d_x\sigma_z\rangle=2\mathcal C_R$，得到 (2)。

## 沿平移方向的两枚相邻端点

另两种放置 $y=x\pm e_1$ 可化为一个原模型常数。令 $L=\sigma_{x-e_1},\ H=\sigma_{x+e_1}$ 并写 $O_x=(1-LH)(Q-g_3)W$。由 $d_x L=1-LH=-d_x H$，这部分精确为
$$
 \mathcal V_{\parallel,R}=\frac{R}{A_R^2}\sum_{x,z}
  [g(a(x-e_1))-g(a(x+e_1))] f(az)\langle O_x\sigma_z\rangle .
$$
存在与两窗无关的有限实数 $\lambda_O$ 使
$$
                       \mathcal V_{\parallel,R}=-2\lambda_O\mathcal C_R+o(1).
                                                                        \tag{3}
$$
为证，对 $O_0$ 的每个奇 Walsh 单项式 $\sigma_B$，固定一组局部边 $E$ 使其奇边界为 $B\triangle\{0\}$。在高温奇偶边展开中翻转 $E$，即得
$$
 \frac{\langle\sigma_B\sigma_z\rangle}{G(z)}
      =\mathbb E^{0z}\!\prod_{e\in E}t^{1-2(n_e\bmod 2)},\qquad t=\tanh\beta_c .
$$
随机电流的奇偶边际正是此高温奇偶图分布。有限边乘积为有界局部函数。故单源电流的局部 IIC 极限给出比值的极限，无关 $z$ 趋远方式。按原系数组合即定义 $\lambda_O$。两窗的宏观缓冲使比值误差对求和点为 $o(1)$。平移测试的格差为 $O(R^{-1})$ 乘固定包络，整个误差因而为 $o(1)$。求和换元给 (3) 的负号。[Panis，定理 3.1](https://arxiv.org/html/2406.15243v2#S3.SS1)

立方对称还把这个局部常数化为两种矩。令 $\lambda_3$ 为一对相反邻点加一枚横邻的奇单项式比值极限，$\lambda_5$ 为六邻中的任意五点单项式比值极限。单邻比值为一。事实上，极限为正（路径 GKS 给有限平移的双侧界），相反方向的极限由反射相等，而相反平移的两个比值相乘为一。于是
$$
                 \lambda_O=4[(1+g_3)\lambda_3-\lambda_5-g_3] .
$$
对此常数还有一侧估计。$1-LH$ 在差侧活跃时为二，否则为零。给定 $J$，外端取同号成分，$W$ 与外端给非负两点和，故 $1-\lambda_3\ge0$。令 $b_2$ 为耦合 $\beta_c(\mathbb Z^3)$ 时二维方格的斜邻二点。固定面完整保留，所以同号条件模型内任一固定面斜邻对的相关至少为 $b_2$。给每个三元组选择一对斜邻，其余单点可各不相同（在四点的循环次序中，若第 $i$ 个点缺失，留下第 $i+1$ 个）。用条件 GKS 下界三元积与远端的四点函数，再对四组求和即得 $\lambda_3-\lambda_5\ge b_2(1-\lambda_3)$。因此
$$
                    \lambda_O\ge -4(g_3-b_2)(1-\lambda_3).
$$

式 (2) 证明了完整 Wick 四次漂移中一部分已经以所需符号贡献阶一幅度。式 (3) 使另两枚近端的份额可由一个固定的有限边奇偶记录测量。其系数的符号，以及更远上端在整个半空间内的合计，仍影响最终的接触匹配。
