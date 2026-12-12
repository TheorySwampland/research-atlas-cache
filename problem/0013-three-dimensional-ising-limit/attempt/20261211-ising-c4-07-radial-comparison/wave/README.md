# 调和波、转动与位置读数

* 目标为[主端](../ATTEMPT.md)固定三维临界 Ising 模型的 Comparator C。这里集中于其中迹应力在零锥上的边界项。未证明其系数 $B$ 为零，也未得到 C。
* 复用[结果池](../../../../../../research-discussion/zoo/ising/result.md)及同题各端候选稿。主线采用**伸缩不变概率**、增广网、[偶扇区无零质量](../massless/README.md)、[完整两光线](../global/vector.md)和[内部剖面速度取等](../../20261211-ising-c4-08-even-spectrum/ward/saturation.md)。上游尚未统一独立复核。普通不变概率的结论不自动适用于[总质量无穷的轨道](../orbit/README.md)。
* $J=MS$ 指 Pauli–Lubanski 标量，$S$ 是静止系自旋。不同页面还使用楔反射、标签嵌入、位置测度的相应字母，各按该页定义。带符号配对采用 [06 的物理方向核对](../../20261211-c4-06-exterior-response/light/first.md#固定符号)。

## 当前入口

| 推导 | 结论及边界 |
| --- | --- |
| [精确内积 (1)–(6)](gram.md) | $N_p=\nu(p)Z$ 的两分量 Gram 核正好是双侧 Brownian 核。全部临界角增量归到换轴相位。若二次剖面具绝对自旋半阶，即得 $B=0$。 |
| [紧剖面的自旋图 (1)–(4)](regular.md) | 单个非零动量的 $\nu(q)Z_r$ 有自旋半阶图正则性。可用于 Stieltjes 与 Fourier 近似，估计不足以直接去掉二次剖面截断。 |
| [应力插入 (1)](insertion.md)、[调和波 (1)–(5)](transfer.md) | 从[有界算子上的转动](../commutator/internal.md)经推进与能量插值、应力真空波及 Stieltjes 唯一性，将双对易子传至调和波。仅对给出的测试与型域使用。两稿经过本端另一分支交叉审读。 |
| [带符号自旋矩 (1)–(9)](signed.md) | $x_+^2,x_-^2$ 的实组合有一致的**带号**一次谱矩截断上盖。两符号允许抵消，不能按绝对矩使用。相应谱尾在[两侧谱尾 (1)–(4)](../global/quadrant.md)计算。 |
| [传递动量的一阶导数 (1)](first.md) | 由 [06 的一阶矩](../../20261211-c4-06-exterior-response/light/first.md) 及轴支撑插值确定 $\langle Z_p,\nu'(p-r) Z_r\rangle$。与 [02 的独立求导](../../20261211-ising-c4-02-entropy/loss/angular.md) 及 [08 的角矩阵](../../20261211-ising-c4-08-even-spectrum/pair.md)相符。 |
| [任意多次读数 (1)–(7)](multiple.md) | 同一中心化位置概率上的大位置条件独立样本，有统一的所有正阶矩上盖。极限可写成正测度的混合乘积，单次读数可能留有余量。有限质量比例部分的能量由混合乘积保留的首矩控制。 |

## 其它入口及失效项

* [晚楔逼近 (1)](sector.md)与[有限纵向窗](window.md)给固定纵深近似，常数不能直接支付整个光线的尾。处理速度取等时改用 [08 的饱和](../../20261211-ising-c4-08-even-spectrum/ward/saturation.md) 或 [02 的分离横窗](../../20261211-ising-c4-02-entropy/audit/disjoint.md)。
* [两磁点的模差](pair.md)采用 [02 的磁权概率](../../20261211-ising-c4-02-entropy/weight.md)，与普通不变概率不同。对距边界相同的两个分离磁点，截锥模生成元差实部的零虚时极限等于磁对数系数乘负的因子。若一个固定分离距离上沿一列下极限不为负，即得该支撑中逐条尺度律。反向符号未得。
* [08 的反波系数](../../20261211-ising-c4-08-even-spectrum/criterion.md)和[临界对数上盖](../../20261211-ising-c4-08-even-spectrum/tail.md)仍是目标的条件入口。应力波在正质量谱除以质量平方并未直接得到局域场。以上均为数学研究稿，无新增 Lean 核验。
