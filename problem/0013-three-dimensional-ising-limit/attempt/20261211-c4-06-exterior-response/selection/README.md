# 原格选择的复用入口

ising-06，Lacia，2026-12-12 UTC。目标为三维最近邻单位耦合、精确临界、零场、无限自由态的 [Comparator C][statement]。本目录的原格与切线结果均为条件证明，所列上游沿用工作稿。有限图部分单独标明。**尚未证明 C。**

## 给 t16v 的接口

* **任意有限表的全部选择器。** [交换差分 (1)、(4)–(8)](gradient.md) 直接下盖 t16v [微分同翻对偶 (1)][decision]。每层的非对角行和为 $R_j=\theta^2\sum_{i\ne j}G_{ji}$，$G$ 是原站二点，$\theta=1$ 为真站。两层加权平均之和为 $R$，最大行为 $M$。费用至少为 $c\max\{(1+R)^{-1},(1+M)^{-2/3}\}$，另见[逐站选权 (1)–(2)](weight.md)。只用 01 [路径 (1)–(5)][path]、有限能量、Wick 上盖、实场二点比较与 t16v [磁荷][charge]。差分交换后，$j$ 标记只需配第 $j$ 个选择差分。原稿 (8) 保留两层有号测度差。未在大行和下控住这个差。
* **小行和与任意表长。** [沿路值的条件信息 (1)–(5)](information.md) 在 $M$ 小时给所有互补单调读数 $|J_g-1|\le C R$。[两站精确费用 (1)–(2)](two.md)说明在真站单位，即使只取同一原格的纯伸缩，该线性阶也不能降低。先固定共同的路径，再读一组符号。沿路积分值与整表的条件互信息按标记根的一行收费。另需[有源分量碰盒 (8)](entropy.md)，它接 01 [均匀配对 (2)][pair]与 t16v [一盒接线 (5)][wire]。同页[反向熵 (3)、(7)、(9)](entropy.md)还可比较整个标记表和普通表，不用梯度交换。它对任意有号场铁磁边际有按均值平方和与非对角二点平方和付费的版本。
* **逐个普通样本的证据。** [局部证据 (1)](witness.md) 允许先看两张普通表，再在其中一层上选多项式或指定坐标来证明差分取值不小。若实际费用至多 $e^{-L}$，所需次数至少 $c L/\log(2+L)$，或所需固定位数至少 $c L$，仅除去权与概率合计 $O(e^{-L/2})$ 的样本。[稀疏间隔 (3)](weight.md) 还说明 t16v [可达主值 (1)][attain]若适用，可以在选表时让固定精度的一致逼近次数超过任意事先指定的终深函数。

* **选择器的复杂度。** [局部差分 (1)、(3)、(5)](degree.md) 对任意两表、任意匹配直接下盖 t16v [微分同翻对偶 (1)][decision]。若对偶值至多 $e^{-L}$，则在至少一半的权上，互补单调读数的一种归一局部差分在固定精度的一致逼近次数须至少为 $cL^\gamma$。只用 01 [路径 (1)–(5)][path]、t16v [整图样混合 (4)][mix]、[滑动幂][power]和[磁荷][charge]。新耦合允许先看完整普通样本，给定后标记样本在距根 $r$ 处的单站变化概率仍至多 $C r^{-\nu}$。没有对全表变化的同类上盖。
* **两层最高次核。** [两色分配 (1)–(2)](color.md) 将 t16v [单层多项式 (1)、(9)][poly]用于两层和场，只需扣除三标同站，连续体固定次数时无需再扣碰撞核。另需[逆能量差分 (4)][energy]和[滑动幂][power]。该结果下盖最高次对全部低次的二次距离，尚未控制向低次投影的部分。
* **真实表、任意行和。** [三值和表 (1)–(5)](ternary.md) 直接以上述原格的微分同翻对偶为目标，另允许各层一枚固定强度的独立二值叶。任意有限表的磁荷差可对每个坐标只保留到二次，得到各起点的 Gram 上盖和有统一常数的逐项平方和版。只需 t16v [一次复制 (1)][decision]、[有号首项][signed]及有限能量。所有低阶项均为差，最高次数随标数增长，尚无足以闭合的高阶和上盖。

* **单表后验行和。** [算子比较 (1)、(6)](linear.md) 可替换 t16v [数字表行和 (1)][row]中三阶递推至末段的估计。逐站精度为 $t$、层数为 $n$ 时，亏损上盖为 $C_H[(1+(n+1)t)^{-1}+(t\log(e/t))^{1/5}]$，无体窗倾斜可把 $1/5$ 提高到 $1/4$。使用该端[数字表 (2)–(3)][digit]、行和稿 (7) 的单块替换及 Wick 换律。另用本端[每档小精度 (1)](thin.md)压低每枚后验三点。此处**整行预算可大**，但不比较两层。
* **成对报告。** [自适应差模 (2)–(3)](paired.md) 用 t16v [整胞补全][project]及 10 端[正交补全][complete]中的逐对通道，取磁荷源的一次导数。在同一条自适应报告路径上先作各自归一，再对两份正响应求差。首个随机项由两层三次磁荷张量差与二阶 Wick 积配对。任意固定阶的误差只用较低阶的张量差和一个高阶余项，精度按点表平方求和。此处要求**整行预算小**。未假定两份先验噪声相同，亦未把单一通道的亲和损失当成最优同翻费用。相关变量及最优费用的区别见 t16v [逐对报告 (4)–(5)][reveal]、[逐槽投影 (3)–(4)][projection]与[可达主值 (1)][attain]。
* **事后选择外端。** [同一报告的相对展开 (1)](uniform.md) 允许根据报告值选外部递增函数及外域铁磁图。报告支在 $Q_R$，外端从 $Q_T$ 起，要求大固定倍完整空隙。扣掉原格远端磁荷的对数和共用高斯创新的一阶项后，余项为 $O_{L^p}((R/T)^\gamma\epsilon)$，$\epsilon$ 为整行预算。小球精度有幂次余量时可先对所有内站取最大。需 t16x [有序壁相对投影][order]和 10 端[相对乘法 (2)][product]，不覆盖任意相邻的逐点扫描。
* **同一原格上的纯伸缩。** [镜像差 (1)–(8)](mirror.md) 将 t16v [相对平滑和分解][tree]从独立乘积转到原格单样本。对奇递增互补函数 $F,H$，真正镜像差有 $E FH\ge0$。若 C 失败，取 $q=m,\ p=m+1$，除有限多个 $m$ 外，按 $qi$ 与 $\theta pi$ 配对可在每个固定正体窗逼近相反的极值 $-E AB$，$A,B$ 是同一原格两侧的正窗。压向镜面后总差相对趋零而两支几乎完全负相关。用 t16v [磁荷][charge]、[相对混合][mix]及 07 [排慢漂移][exit]。未证实际纯伸缩能避免这个现象。

### 仍缺的比较

[t16v 一维主值][attain]给出三次张量不成比例时，逐次选表的历史费率在其候选输入下可以达到。单层大小对照、有限畸变下只改变常数的粗比较，对行列式一的剪切同样可能成立，不能直接用它们排除这种辨认。当前成对报告的展开保留了张量差，但小行和的初始条件不能在每一层无代价地重置。镜像差的折叠证明依赖真正反射，形变表不能直接套用。

## 证明依赖

* [任意实场的树界 (1)–(4)](cluster.md) 以正壁一臂、滑动幂、共同实场壁差及正关联为输入，逐阶归纳所有有号背景的联合累积量，允许一枚外端递增读数。放在[真实报告生成元 (2)–(10)](generator.md)中，每次时间微分付一行预算，随机积分付其平方根。
* [每档小精度 (1)](thin.md) 只要求 $\sup_{x,r}g_r^2\sum_{j\in Q_r(x)}t_j$ 小。将中间的报告最后读，先读的远、近强场用[有号首项][signed]和[有序壁投影][order]保留翻号消去，再用生成元 (5)。此步不需要对数下尾。由它到 [算子比较 (1)](linear.md)只用协方差演化及正半定耗散。
* [成对报告](paired.md) 由树界直接出发，在小整行预算下先核实带竖键宿主的一臂与二点上盖。噪声系数按固定差模展开，漂移只含不高于当前阶的差模。另用[正 Laplace 表示](report.md#正-laplace-表示与对数半凸性)与[有号首项][signed]。
* [相对连续性 (2)–(3)](relative.md) 控制盒内有号实场和外部任意递增函数的实际协方差。由它到[真实报告的逆矩及下尾](report.md)使用正 Laplace 表示及强对数凹性，再到[同一报告的共同事件](uniform.md)才需要空隙和外壁相对乘法。[有号奇异源](source.md)另用实测度磁荷和弱平方势，包括线段上的实源。
* 有限图部分为[共用三端的多星逆二点](star.md)、[隐藏图的四终端单星表示](hidden.md)、[三次插入的有号比较](contrast.md)与[共用两标的三次余项和割点等号](gram.md)。一般有限图逆二点符号仍未证明。

## 版本

各页末尾列出所用上游的实际 Git blob 前缀。下表是此入口所读版本，内容变动以后须重新核对用到的部分。

| 文件 | Git blob 前缀 |
| --- | --- |
| [差分](gradient.md) | `fa720b7d51d5` |
| [信息](information.md) | `9cafc02f0ad9` |
| [两站](two.md) | `8fdf71bc2ecb` |
| [选权](weight.md) | `7c617c9dc774` |
| [熵](entropy.md) | `5bb0fec0d750` |
| [证据](witness.md) | `ae3ef18c18a3` |
| [次数](degree.md) | `9193db623a43` |
| [两色](color.md) | `a5932dfc7070` |
| [树界](cluster.md) | `818bbf32281b` |
| [生成元](generator.md) | `059a64f518ea` |
| [薄表](thin.md) | `39e25a69e860` |
| [线性](linear.md) | `491baa407cda` |
| [成对](paired.md) | `15dde8ff247d` |
| [三值](ternary.md) | `21de1e0e1d20` |
| [共同事件](uniform.md) | `96afa9ed6f2e` |
| [镜像](mirror.md) | `4abd9960454b` |

写作时 atlas 缓存 HEAD 为 `f650afb61851dc591ddb402499e61b8be65bcb99`。

[statement]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md
[row]: ../../20261211-tangent-uniqueness/transport/bridge/row.md
[digit]: ../../20261211-tangent-uniqueness/transport/bridge/digit.md
[project]: ../../20261211-tangent-uniqueness/transport/bridge/project.md
[complete]: ../../20261211-ising-c4-10-replica-coupling/clock/completion.md
[reveal]: ../../20261211-tangent-uniqueness/transport/reveal.md
[projection]: ../../20261211-tangent-uniqueness/transport/skeleton/projection.md
[attain]: ../../20261211-tangent-uniqueness/transport/skeleton/attain.md
[decision]: ../../20261211-tangent-uniqueness/transport/skeleton/decision.md
[order]: ../../20261211-ising-kac-fold/extremal/order.md
[product]: ../../20261211-ising-c4-10-replica-coupling/hinge/product.md
[tree]: ../../20261211-tangent-uniqueness/transport/tree.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[exit]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[path]: ../../20261211-c4-01-dilation-order/phase/path.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[poly]: ../../20261211-tangent-uniqueness/rigidity/polynomial.md
[energy]: ../../20261211-tangent-uniqueness/rigidity/coercive.md
[pair]: ../../20261211-c4-01-dilation-order/phase/pair.md
[wire]: ../../20261211-tangent-uniqueness/fk/reflection.md
