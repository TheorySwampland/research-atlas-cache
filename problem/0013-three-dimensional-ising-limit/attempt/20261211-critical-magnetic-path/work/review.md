# 核验说明

2026-12-11。主张范围和证明次序见[入口](../ATTEMPT.md)。这是一份可独立审读的研究证明稿。四个分段审读和一次从头到尾的内部复核没有找到尚未处理的实质缺口。有限图计算单独检查了若干容易写错的等式。本稿尚未经过外部同行评议，也没有本次结论的 Lean 形式化证明。

## 对旧稿的取舍

[旧轴向弦差稿](../../20261209-axial-chord-error/ATTEMPT.md)把目标放在 $p_*=3/2$ 时许多接触分量是否集中在少数样本。本稿从另一条必要条件入手，排除了整个边际衰减情形。没有把旧稿的接触数一致可积性当作输入，也没有证明那个一般的尾部命题。

| 先前材料 | 本轮所做的工作 |
| --- | --- |
| [平面删键和尺度比较][plane] | 第 2 节用最小线性残差的导数直接给删点不等式，重证尺度比较。 |
| [折叠无源电流和穿孔域][fold] | 沿用附面集的一点概率和余图二点均值。第 3 节把同一标点集的附面条件避让转为普通有源加无源避让，并在真正的单侧记录上移动远端。 |
| [逐壳删簇和磁荷][shell] | 第 4 节以每个半径自己的 $\chi_r$ 为单位，对固定镜像端估计存活率。第 5 节通过前缀新低与首次达标的分解，处理未知振幅振荡。 |
| [反泡图原稿][bubble] | 第 7 节保留 $1/9$ 常数，逐步重证，包括端点可相等时的可逆改色。第 8 节直接作原格紧窗极限。 |

[中文容量工作稿](current/capacity.md) 的附面集记作 $B$，正文记作 $A$，以免与平方和 $B_R$ 混淆。该工作稿采用可比较的 Markov 核及 $J_R=R^{o(1)}$。正文直接使用原磁核的平衡荷，记录列只要求 $J_R\le R^{\delta_R}$ 和 (2.9) 的回看界。正文不依赖另一个 Markov 核在格点上的逐点逼近。

## 外部输入

* [Aizenman、Duminil-Copin、Sidoravicius，临界磁化连续性](https://arxiv.org/pdf/1311.1937v3#page=9)用于无限体积及任意诱导图的远边界控制。
* [Aizenman、Duminil-Copin，第 5 节](https://arxiv.org/html/1912.07973v4#S5)提供位置单调性、红外上界、轴转移谱及临界粗下界。正文另给低动量角向比较的推导。没有使用该文的全阶 Wick 误差估计。
* [Ding、Song、Sun，推论 1.3](https://arxiv.org/html/2107.09243v3#S1)允许任意真实外场，故可沿带号源在原点取二阶导数。只用逐对协方差在零场取最大值。
* [Duminil-Copin、Panis，引理 2.2 和 2.3](https://arxiv.org/html/2404.05700v2#S2)给出普通和反射换源。正文说明应用于格点镜面时的可辨单位和源奇偶。
* [Fernández、Fröhlich、Sokal，式 (14.76)](https://webspace.science.uu.nl/~ferna107/papers/root.pdf#page=328)用于说明有限图下界的背景。正文没有以该书提出的猜想作前提。

## 最值得复查的地方

1. **删点方向。** 固定删点集 $F$，恢复所有与 $F$ 相接的键。对每个中间图重新选择线性残差 $a$，满足 $(Q_ta)|_F=0$。最小值导数中涉及 $a'$ 的项消失。余下导数为非正的混合第四累积量。只在这些变分方向上得到所需比较，未要求 $Q-Q'$ 半正定。
2. **三种配分。** $h_U$ 只含一份全图，删除 $U$ 和镜像。$v_U$ 含两份全图，各只删 $U$。$w_U$ 含两份半图。先核对 (3.7) 的方向，再核对给定 $x\in A$ 的归一化。$h_U-v_U$ 上的余图二点不大于 $\Pr(x\in A)$，因此条件化后该项不会放大。
3. **位移和历次条件。** 端点移动用带限制的 $L_W^+$，其中标点分量不准接到镜面。只有这个限制能把被检验事件放在一侧。删去限制时的代价由 (3.5) 控制。取 $m=\lceil k/2\rceil$，(4.10) 在 $D\ge a^{-2}$ 时至多为 $2C/(a^2D)+C/(aD-1)$。常数 $a$ 先于 $D$ 确定，$D$ 先于 $R,k$ 确定。长腿和短腿共用一张图，(4.11) 没有作独立化。
4. **随机容量。** (5.4) 对每张图成立。先转移整笔平衡荷，再用单站附面条件下的下尾。先固定 $n$ 让 $R$ 发散，最后让 $n$ 发散。对所有 $i$ 同时使用 $D^{i\delta_R}$ 时，由几何级数整体支配，未把它统一替成一。
5. **能量常数。** Stieltjes 比较只为控制修正势。式 (6.7) 到 (6.9) 使用原格精确逆谱，极限中奇偶两边的系数同为一。有限频率先取极限，再看极限谱的高频增长。式 (6.10) 中的负号来自恒等算子减去正的 resolvent，恒等项在分离支撑间为零。
6. **真实四点。** (7.3) 的注入先固定伙伴、四端标签及另两臂。第一次到达对面路径时立即停下，偶边的查询也记入已查集合。最多只有一个严格最先碰到的伙伴可能失败。对三种伙伴分别在等重的可辨单位分配间计数，不从输出反推伙伴。式 (7.2) 的两个补图权分别为一次和二次幂。
7. **同一子列。** 正下密度针对二幂序号中满足 $B_{2R}/B_R\ge2^\epsilon$ 的集合。紧性抽出的收敛子列本身没有密度声明。任意非零非负 Schwartz 窗有非零光滑紧支下界，故同列四阶严格性仍成立。分离窗由紧支窗重新切分取得。

## 可复现的有限图检查

运行方式见[入口](../ATTEMPT.md#维护与复现)。[枚举器](../script/oracle.py)取 $e^{J_e}=a/b$，直接自旋枚举给出配分和二点。另在电流侧把单键拆成零、正偶、奇三类，除去共同分母 $2ab$ 后的整数权分别为 $2ab,(a-b)^2,a^2-b^2$。枚举奇偶支撑，用子集求和和反演求两色并图权，分组时保留孤立站。所有断言使用整数或有理数。

[测试](../script/check.py)用 $3\times2$、$5\times2$ 非齐次梯图和删键变体作反射比较，另取含三角形、桥和不相交分量的图作删点和四点检验。覆盖重复端点、零权、互相独立的分量以及同一站被两次标记。逐图核对的分类计数见[检查输出](../output/check.json)。这些有限计算不验证无限尺度下尾或谱极限。

## 与完整 OS 条件的关系

正文的子列只需实际方差归一的场律和矩。若另采用 [旧旋转复核][rotation]、[共同 Schwinger 增长][regularity]和[聚类][cluster]，同一极限可以接到原有方差规范的 OS 论证。对应关系如下。

旧稿使用 $\Gamma_R^2=\operatorname{Var}(\sum_{x\in\{0,\ldots,R-1\}^3}\sigma_x)$。由 (2.7) 和 (8.1)，$\sqrt{\operatorname{Var} M_R(\psi)}/\Gamma_R$ 有固定正的上下界。在已取得的非高斯场子列上再抽一次，使这个数趋于 $a\in(0,\infty)$。旧稿规范的场于是趋于 $aX$，其全部矩也在同一列收敛。乘正标量保持反射正性、Euclidean 不变性、聚类和定阶矩增长条件。正文最后的正跨镜二点保证反射空间中确有非零向量。这个附带推论保留旧旋转论证的核验状态，不参与定理 1.1、1.2 的证明。

[plane]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md
[fold]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/folded-vacuum-dirichlet.md
[shell]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/ordered-shell-magnetic-charge.md
[bubble]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md
[rotation]: https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/rotation-audit.md
[regularity]: https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/regularity-transfer.md
[cluster]: https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/clustering.md
