# 跳长与格距同时变时的窗口预测

用[逐圈估计](relay.md)、[长跳比较](jump.md)及其候选输入，另用 04 [有限报告插值 (6)–(12)][S]和[白报告的格距传递 (3)–(5)][W]。符号同长跳比较。取整数 $R$，
$$
    X_R(f)=\frac1{R^3g_R}\sum_i f(i/R)\sigma_i,\qquad
    k/R\to0,\qquad \tau=u^3\mathcal C_k^2\mathcal C_R\asymp1 .
$$
若 $X_R\Rightarrow X$ 且 $t=\tau J_k\to t_0>0$，则全格长跳报告 $\mathcal U$ 下有限组窗口柱函数的预测，联合原场在固定窗口的读数，依分布趋向 $X$ 在给定
$$
                      \sqrt{t_0}\,X+W
$$
时的对应预测和读数，$W$ 为独立标准白噪声。目标可为有界 Lipschitz 柱函数或固定多项式，窗口为光滑紧支，所有固定阶矩同时传递。

## 跳长以内的碰撞

先给一个局部事实。对边长 $O(k)$ 的格盒 $B$，固定真盒外自旋，并读[长跳比较 (1)](jump.md)中任意一部分报告。给定报告后的盒内系统仍铁磁，内部跳至多增加强度 $u=w^2/\mathcal C_k$ 的键，另加实场。对任一 $i\in B$，
$$
            \sum_{j\in B}\operatorname{Cov}(\sigma_i,\sigma_j
                               \mid \text{报告及盒外})\le C\mathcal C_k .
                                                                      \tag{1}
$$
用[实场比较][real]去掉所有场。由 Lebowitz 四点不等式，零场上把所加跳键从零线性调到其值时，二点对参数的导数逐项不超过 $G_s U G_s$。$G_s$ 是当前二点矩阵，$U$ 是对称非负的附加键阵，行和至多 $2u$。故最大行和 $D_s$ 的上右导数至多 $2uD_s^2$，初值由原无限自由态上盖 $C\mathcal C_k$。因 $u\mathcal C_k=w^2\to0$ 得 (1)。与盒外相连的跳在条件化后只加实场。

若目标 $\Psi$ 对每个盒内站的单独翻号振幅至多 $L$，则与 $\sigma_i$ 的条件协方差绝对值至多 $CL\mathcal C_k$。确实 $\frac12 L\sum_{j\in B}\sigma_j\pm\Psi$ 关于盒内各站递增，用 FKG 和 (1)。这是点状两端不能直接用定阶矩统一上盖时需补的一步。

## 删去近目标

在 $D=Q_{\lfloor L R\rfloor}$ 内读站，读触及 $D$ 的跳，采用精度插值 (1) 如[长跳稿](jump.md)。$\mathcal Z$ 是平凡资料或全部真外部，$M,C_M$ 是给定报告及 $\mathcal Z$ 后的预测及协方差。$F$ 是固定有界 Lipschitz 柱函数，窗口支撑在缩放后盒的严格内部。记
$$
              P_i=C_M(F,S_i),\qquad Q_i=C_M(F,Z_i).
$$
内点距外壁至少 $\delta R$，$d=\lfloor\epsilon R\rfloor$，$\epsilon\ll\delta$。令 $F'$ 是柱函数的各窗均删去 $Q_d(i)$ 后的目标。则对 $p=2,4,8$，
$$
 \begin{aligned}
    \limsup_{R/k\to\infty}
       \frac{\|C_M(F-F',S_i)\|_p}{w^2 z_R}&\le C\epsilon^{3-2b},\\
    \limsup_{R/k\to\infty}
       \frac{\|C_M(F-F',Z_i)\|_p}{z_R}&\le C\epsilon^{3-2b}.
 \end{aligned}                                                       \tag{2}
$$
按二幂加回各环。半径 $s\gg k$ 的目标增量不碰 $Q_{s/4}(i)$，定阶范数由 Wick 及 Lipschitz 至多 $C s^3g_s/(R^3g_R)$。在协方差中把被测信号换成[逐圈稿 (2)](relay.md)于 $s/4$ 的 $H$，两者相差只读共同报告的基线和条件均值为零的余项。由条件 Hölder，各环代价分别为该目标上盖乘
$$
      C[(k/s)z_s+w z_s^2+w^2 z_s],\qquad C z_s .
$$
这些项向最大档的和有统一几何界，因为 $2-2b>0,\ 3-3b>0$。除以指定单位后，最大档前两项对固定 $\epsilon$ 都趋零，其余至多 $C\epsilon^{3-2b}$。

最内半径 $C_0 k$ 的删去增量 $\Psi$，先额外给一个固定更大倍 $k$ 盒外的真自旋，用全协方差分解。盒内条件协方差按 (1) 至多 $C\mathcal C_k/(R^3g_R g_k)$，因单站翻号振幅至多 $C/(R^3g_R)$。两条件均值的协方差中，$\Psi$ 用 $C k^3 g_k/(R^3g_R)$ 的定阶矩，信号用同一盒的 $H$，其定阶范数至多常数。两项的上盖相同。除以 $w^2 z_R$ 后为 $O((k/R)^3/(w^2 z_R^2))=O(w^4)$，站目标更小。故有 (2)。同一证明允许删盒稍偏离中心。

## 插值与传递

依[有限报告插值 (6)][S]，$E M(F)^2$ 的导数等于
$$
     E\left[\frac{w^2}{k^3}\sum_{i} P_i^2-
            \frac{3v^2 t g_k^2}{\mathcal C_R}\sum_{i} Q_i^2\right].  \tag{3}
$$
在内部按[长跳比较 (4)](jump.md)的同一三步估计，将其中的远端预测差换为 $C_M(F',\cdot)$。确实 $F'$ 不读删盒，故对两个协方差可代入完全相同的 $H$，有界目标不改变各上盖。使用 (2) 把 $F'$ 换回 $F$。具体先取固定小比例的删盒得 $\|P_i\|_4\le C_\delta w^2 z_R,\ \|Q_i\|_8\le C_\delta z_R$，再让比例变小，得到
$$
 \begin{aligned}
    \lim_{A\to\infty}\limsup_{R/k\to\infty}\,
       \sup_{v,i}\frac{\|P_i-v w^2 T_i(\xi)Q_i\|_2}{w^2 z_R}&=0,\\
     \sup_{v,|i-i'|\le mk}\frac{\|Q_i-Q_{i'}\|_4}{z_R}&\to0
                                                  \qquad(m\text{ 固定}).
 \end{aligned}
$$
第二行删去同一盒，使用偏心版本。$T_i$ 为长跳比较中只含局部倍率 $A$ 内跳的二次型。其分块及 (3) 的两和比较直接沿用该稿。靠壁取固定 $d_0\ll R$，使邻域避开全部目标支撑，则无需 (2)，由长跳比较的壁层计数即可。故 (3) 方括号在 $L^1$ 一致趋零。

对有限目标组极化，应用[有限报告插值][S]中对预测向量的 Itô 公式，给定 $\mathcal Z$ 时也可先乘对应的有界 Hessian。于是两端预测向量对有界连续测试的期望差趋零。原场窗口可另取有界柱函数作为一个目标，先取条件平均。高阶矩及多项式用 Wick 截断。对 $v=0$ 用[白报告稿][W]，其高斯窗标准差单位换为 $R^3g_R$ 即得本文精度，有限盒以后令 $L\to\infty$。全格预测的二次增益夹在只读盒报告与再给真外部两者之间。后者多出的增益按白报告完整壳界随 $L$ 趋零。预测的二次距离恰是增益差，故全格也有开头的联合结论。

[S]: ../../20261211-scale-information/colored/swap.md
[W]: ../../20261211-scale-information/posterior.md
[real]: ../../20261211-tangent-uniqueness/box/posterior.md
