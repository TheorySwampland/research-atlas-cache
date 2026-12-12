# 从真面热浴到伸缩

**目标**　固定三维立方格点最近邻单位耦合、精确临界、零场、无限体积自由态的 [Comparator C](../../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md)。要求某一正单位下沿全正格距有非零弱极限和全部混合矩收敛，任意正单位下每个非零弱切线与它仅差场单位。研究范围限 [本端](../ATTEMPT.md) 的 `generator/`。

**状态**　条件数学推导，C 待证。固定任一实际归一磁切线。各页沿用所引数学稿的全部前提，未独立审核上游。起点版本为本机 `11b1ed2c`，其中 03 为 `77da2ecc`，05 为 `84884e8e`，10 为 `5eafd92a`，t13s 为 `53550e63`，t13t 为 `5f3ffffc`。查重入口见[结果池](../../../../../../research-discussion/zoo/ising/result.md)、[十端复评](../../../../../../research-discussion/zoo/ising/review/uniqueness/codex4-index.md)、[本端局部算子](../modular/INDEX.md)及各稿正文。

## 证明

* [两种梯度的闭包](closure.md)　依 03 的混合分部积分和两类标记互奇异，05 的真面能量及 t13t 的通量。原始面窗用一次标记，正高度预测用二次标记。联合梯度可闭。原始面窗多项式按一次标记梯度闭合得到的域，与物理时间生成元的型域相交只含常数。两种梯度单独放在联合代数上都不可闭。

## 适用边界

法向梯度的可闭性不蕴涵 t13t 的[切向伸缩算子可闭](../../20261211-conformal-locality/choice/comparison/generator.md)。尤其不能通过在一个型域内逼近另一个型域的非平凡读数，直接把 05 的[原格一步标定](../../20261211-ising-c4-05/evolution/calibration.md)换成面磁读数的任意精度标定。当前无撤回项。
