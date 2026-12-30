# Ising III 与 Ising IV 的分题

## 数学边界

| 主题 | 要回答的问题 | 结论 |
| --- | --- | --- |
| Ising II，磁场的唯一共形极限 | 原模型选出了哪个磁场 | 同一归一化、磁场律、重建和 $\Delta_\sigma$ |
| Ising III，应力张量 | 哪个格点张量生成连续平移 | 同一局部模板、Ward 作用、分离混合核及其 $C_T>0$ |
| Ising IV，格点上的 CFT 数据 | 有限个原格自旋的期望怎样测量连续数据 | 磁维数、应力二点系数和三点结构的原格极限式 |

$C_T$ 在两篇中的作用不同。III 证明应力的二点具有指定张量结构并固定正系数的物理单位。IV 用原格二、四自旋测量消去所有未知定标，识别出同一个数。$\Delta_\sigma$ 在 II 已经作为标度维数出现，IV 只用原格二点识别它。

## 原有两条定理

表内保留 [v2 核验记录][state]中的原名。链接指向现行题面，其中第一条已改名为 `exists_stress_tensor`。

| 原声明 | 建议归属 | 保留的内容 |
| --- | --- | --- |
| [`exists_stress_energy_tensor`][exist] | III | 对每个归一化磁场见证，唯一一对正模板常数同时实现全部应力性质。这里的唯一性只量化这对常数 |
| [`tendsto_lattice_stress_coefficient`][read] | IV | 对每个同一磁场见证及每个满足 III 定义的正定标、插入与系数，读数最终有定义，且磁维数和 $C_T$ 同时收敛 |

[旧解答入口][joint] 已把第二条写成三个证明的组合。建议把物理陈述分开，同时保留原来的联合结论供既有核验使用。

1. **磁场标度维数。** 任取 II 的磁场见证，得到 $q_n,q_{2n}$ 最终为正及 $d_n\to\Delta_\sigma$。见 [`axial_eventually_pos` 和 `dimension_limit`][dimension]。该声明不量化应力、$C_T$ 或两个模板常数。
2. **应力二点系数。** 在同一磁场见证下，任取 III 定义中的应力实现，得到 $A_n>0,M_n\ne0$ 最终成立及 $\tfrac{1}{2}g_n^2 A_n\to C_T$。原证用 [`reading_limit`][coefficient] 和 [`eventually_defined`][defined]。带符号定标还用到 [`eventually_shear_spin_pos`][positive] 的 $M_n>0$。
3. **应力三点结构。** 同一应力实现下，分离的 $\langle TTT\rangle$ 具有唯一的两个结构系数，且 [主公式第三行](ATTEMPT.md#共同结论) 同时给出它们。证明中从协变、守恒和反射求出两维结构空间，不能把待求系数或三点比值的非零分母作为额外的 Ising 假设。

以上是命题组织建议。当前第二条的量词和结论照旧。对新第一条，直接用 [轴向证明][dimension] 可以省去全部应力前提。对新第二条，代入 $g_n$ 与 [原有限距离定义][definition] 逐项一致。把两条的性质合并，便恢复原有的最终可定义性和两项收敛。实际解答的本机状态见 [v2 核验记录][state]，本目录没有变更原声明、解答或其输入。

## 证明依赖

* [二自旋](measurement.md#磁场标度维数) 用磁场极限及轴向格点二点的识别。它不要求平移 Ward。
* [四自旋](measurement.md#应力二点系数) 只需在上一步之外使用 $TT$ 与 $T\sigma\sigma$ 的指定构形和同一个 $\ell_D$。单位二点下的 $\sigma\sigma T$ 系数是推论。
* [六自旋](../20261216-stress-observable/three-point.md) 用 $T\sigma\sigma$ 确定同一剪切的符号与倍数，再用 III 的三处联合极限和 [两种极化](../20261216-stress-observable/structure.md) 做线性反解。不用先知道 $C_T$ 的测量值。
* [只用剪切的另一套定标](shear.md) 还用应力对自身的伸缩荷。这里调用了 III 构造里的 [磁点对投影](../20261216-stress-observable/fusion.md#固定外区的极限) 和 [局部共形荷推导](../20261216-stress-observable/charge.md)。
* [任意混合核](kernel.md) 只在四自旋定标的基础上多测一种非对角极化。它不依赖六自旋反解或应力的自作用。

为了使单独的磁维数题面不引入应力实现，后续若迁移 Lean 定义，格点自旋二点和磁场极限条件宜由磁场与测量共用。固定张量和 Ward 条件仍属于应力定义。论文编号只用于本文的研究分工。

[exist]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/main/QFTModel/Ising3D/QuantumFieldTheory/StressTensor/Challenge.lean#L19
[read]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/main/QFTModel/Ising3D/QuantumFieldTheory/StressTensor/Challenge.lean#L30
[joint]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/stress-tensor-lean/output/StressTensor/Comparator/Measurement.lean#L16
[dimension]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/stress-tensor-lean/output/StressTensor/Measurement/Axis.lean#L47
[coefficient]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/stress-tensor-lean/output/StressTensor/Measurement/Formula.lean#L36
[defined]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/stress-tensor-lean/output/StressTensor/Measurement/Formula.lean#L53
[positive]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/stress-tensor-lean/output/StressTensor/Measurement/Triple.lean#L95
[definition]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/main/QFTModel/Ising3D/QuantumFieldTheory/StressTensor/Definition/Measurement.lean#L32-L40
[state]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/stress-tensor-lean/work/STATE.md
