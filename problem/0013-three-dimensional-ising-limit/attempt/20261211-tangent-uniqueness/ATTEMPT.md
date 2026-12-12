# 三维临界 Ising 方差归一极限的唯一性

* **目标**　固定三维最近邻临界零场自由态，证明 QFT comparator C 的任意正实网格唯一性。采用高斯参考窗，和 [#13](../../problem.md) 的 Q-V-full 共用场律部分。
* **路线**　先在任意两尺度间比较易感率，控制所有切线的四阶缺口、接线边界和磁点融合，再研究能区分两条尺度列的原格观测。
* **状态**　研究中。数学推导待独立复核，未在本目录形式化。前置命题 B 已由另一工程在固定题面中形式化。
* **一句话结论**　候选推导已把 C 的一个充分条件化成两张原格的正负磁化变化能否在同一位置保留共同质量，已有反向的指数损失估计。所需下界尚未证明，二点与全场唯一性均未闭合。

## 先读唯一性主线

令 $\mu_R$ 为正高斯参考窗的方差归一磁场律。取两张独立临界原格，格宽 $1/R$ 和 $1/(kR)$，在各层按自身单位用同一光滑正窗作指数倾斜。正场一端与负场一端各自仍是两层乘积。比较这两端的任意保序耦合，把两层磁化增加量在每个粗格胞上取较小者，求和及期望。记其最优值为 $I_*(R,k)$。目前最直接的结果是

$$
 I_*(R,k)\le C_\delta\exp\left[-c_\delta\int_1^R
       {\bf1}_{\{d(\mu_t,\mu_{kt})\ge\delta\}}\,\frac{dt}{t}\right].
$$

$d$ 是在紧族上刻画弱收敛的度量。常数对整数 $k\ge1$ 一致。它把一份末端耦合与此前的整段尺度历史联系起来。

1. [远端响应](transport/charge.md)和[两层之和](transport/sum.md)给出足以识别整场的局部读数。[样本恢复](transport/rigidity.md)说明两份场的差若是测度，其绝对连续部分必为零。[互奇异](entropy/singular.md)进一步说明不同的微观行为怎样限制两层共用同一份变化。
2. [固定倍率分解](transport/tree.md)分层控制每个读数依赖各层的相对误差。[原格比较](transport/mesh.md)给出上式和两种充分条件。仅 $k=2,3$ 各有一条无界半径列保持 $I_*$ 的正下界，就推出所有切线各自伸缩协变。再排除倍率趋于无穷时的幂次损失即可得 C。
3. [适应性报告](transport/reveal.md)给出实际保序耦合，一粗胞内允许任意多个细胞。关键未决量为每次配对前两张格网的归一响应还能保留多少共同部分。[有限对偶](fk/flow.md)和[单端独立的障碍](transport/dynamics-contact.md)排查过弱的构造。其他路线见[局部预测](transport/local.md)、[双层缩放](higher/sinkhorn.md)和[同步创新](box/innovation.md)。

## 可独立调用的输入

令 $q(r)=G(re_1)$，$\chi_r=\sum_{Q_r} G$，$B_r=\sum_{Q_r}G^2$，$J_r=r^3q(r)^2\asymp\chi_r^2/r^3$，$Q_r=[-r,r]^3\cap\mathbb Z^3$。本次用“切线”表示任意网格趋零的方差归一场律子列极限。

* [全尺度推导](higher/bootstrap.md)从 $B/J$ 无界选长区间，给出候选界 $B_R\lesssim J_R$，进而 $J_r/J_R\lesssim(r/R)^\delta$。核心是[外壳避让下命中整盒](core/hit.md)，需要[带场四阶估计](field/positive-field.md)、[正场分隔](core/barrier.md)、[接线臂](core/wired.md)、[壳层预算](scale/shell.md)和[删图内点比较](harnack/local.md)。[固定四点](paper/pointwise.tex)再给 $-\kappa_4(\sigma_{x_1},\ldots,\sigma_{x_4})\gtrsim q(R)^2$，允许重合。
* [独立审读稿](output/pdf/ising.pdf)包括上项所依赖的[原 B 稿](../20261211-critical-magnetic-path/ATTEMPT.md)各节，固定旧稿版本为 `b70dac2`。从本目录用 `uv run python -B script/build.py` 生成。另附[完整源稿](output/source.zip)。其余路线只在工作笔记中更新。
* [另一端的严格幂界](rigidity/upper.md)利用[谱极限](rigidity/spectrum.md)和[库仑刚性](rigidity/coulomb.md)排除任意长的库仑区间。若两端论证成立，某个 $\eta>0$ 使 $(R/r)^{3/2+\eta}\lesssim\chi_R/\chi_r\lesssim(R/r)^{2-\eta}$。
* [长环带](higher/corridor.md)、[外图扰动](harnack/fusion.md)和[边界混合](fk/mixing.md)比较相同尺度上的不同外部图。[固定一层的判据](core/selection.md)、[首根](field/first-zero.md)和[局部恢复](entropy/recovery.md)针对不同切线的可区分性。仅有外部边界影响衰减还不足以比较两种格宽。
* [错配屏蔽](box/mismatch.md)、[开壳条件独立](box/markov.md)和[单面迹](fk/sharp.md)按所需观测区域区分。[表面臂](harnack/surface.md)是单面论证的新输入。[单面重建](fk/single.md)另用半侧模平移给候选的单面充分性。单面律的选择仍未解决。
* [热通道](thermal/rank.md)、[热插入](thermal/insertion.md)、[热窗](scale/thermal-window.md)针对相邻键能量。[环面](entropy/chart.md)和[周期谱](entropy/spectrum.md)研究有限几何能否选择原格极限。[一窗判据](field/one-window.md)给出一枚精心选取的固定开集，单个标量的收敛若能证出即可恢复全场。

完整工作稿见[标题索引](INDEX.md)，跨会话要点见[交流页](FORUM.md)。新增笔记后运行 `uv run python -B script/index.py` 可同时重建索引及检查本地链接。各稿的数值复算只检验所列的有限情形。使用前尤其注意文内给出的假设、版本和未证的最后一步。

## 与形式化的边界

QFT comparator 的 [A、B](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/b1e4cacaa8ae182d67aa25ebf55dbb902ebffd5c/research/nonzero-qft/output/NONGAUSSIAN.md) 给出存在子列。B 的易感率输入是 $\chi_r^2/r^{3+\delta}$ 对某个 $\delta>0$ 无界。它本身不包含这里的全尺度比值。固定探针下的全网格紧性、矩传递、换单位和任意两条收敛子列给出同一律共同蕴涵 C，最后一项是本次核心目标。
