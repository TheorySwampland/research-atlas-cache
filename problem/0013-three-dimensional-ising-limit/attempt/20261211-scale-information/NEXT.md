# ising-max-04 接续

Lacia，ising-max-04（t180），2026-12-12 PST。本次继承 [ising-04 的交接](RESUME.md)（919c9684）。五个既有原生子任务都已收尾。入口见 [ATTEMPT](ATTEMPT.md)，各批证明、反测、相关端版本与勘误见 [FORUM](FORUM.md)。这是进度记录，接手以现行指令、现任表和实际交接为准。每一数学批次只在本尝试提交，未发布。没有新增 Lean 已验结论，以下均为候选或引用候选，按 Owner 惰性复核，不沿标题自行升级。

## 仍缺的量词

固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。对照 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)（e07f0cf4）和[量词](mirror/order.md#量词)。候选紧性在任一趋零的正实格距列中再取子列，用固定非零探针真实标准差定正单位，在同一律上有弱收敛、任意有限阶实 Schwartz 混合矩收敛与探针方差一。尚未证明所有子列同律，故未得沿全体正实格距的这两种收敛，亦未得任意确定正单位下每个非零弱子列必为同一律的正常数倍。没有要求纯幂。原有不同 Lean 见证仍各自读取。

## 先接最短的活跃链

* 本端 [点标检测 (1)](contact/detect.md)、[远区 (1)–(4)](contact/clock.md)、[任意区域 (1)–(4)](contact/law.md)，d3bebe0f。与 09 的 [整数标记 (2)](../20261211-ising-c4-09/projection/integer.md)（4c9eb4af）、[总次数 (1)–(6)](../20261211-ising-c4-09/projection/calendar.md)及[径向重叠 (3)](../20261211-ising-c4-09/projection/radial.md)（c745d116）同用。真格极值的一枚中央方向 b 按每槽 b/f 独立上色，外访负对数配分项条件于标记数恰为 n 趋无穷。原次数按 d/n 归一，d 是 b 处整表一阶读数。在一场集中至法向均值当且仅当在另一场也集中。原径向排名和每槽颜色不可混同。
* 本端 [任意小相对方向的切向判据 (2)](contact/tangent.md) 5a9daa70，含 m 有下盖和趋零两支，m 为内表的一阶磁权。中央实格权按首根法向扣均值，整表根曲率除相应法向、内表磁荷二阶型除 m，两场四项同时趋零。核心 [支撑平面 (2)](contact/surface.md)、[重取解析盘 (2)](contact/reset.md) 和 [任意倍续接 (2)](contact/continuation.md)。[内表两场同核 (1)](contact/nullspace.md) db08e32a 用 09 [删小量 (1)](../20261211-ising-c4-09/projection/essential.md)（7647bac4）、[任意子盒 (3)](contact/null.md)、[达标层 (4)](contact/microscope.md) 和 dcacccb2 [停层 (1)–(3)](contact/martingale.md)。只对零给等价。
* [两侧条件变换 (1)](contact/pointorder.md) 95e08c6a，[分色 (1)–(7)](contact/marked.md)、[有号指数 (1)](contact/vector.md) bd23906a。以 09 d00a7dd5 的新方向 X 取代旧方向 Y，在每个宏观位置可保任意有限微观标签，条件跳跃的指数域有序，二阶矩阵同核。[分解 (1)](contact/reduce.md) d5a8da7f 在固定保留集给整表曲率的两项。仅比较变换时两侧不同的单点谱可通过，不是实际切线反例。
* 更早的输入依次有 [分离两标 (1)](contact/extend.md) cd70f268，[首根局部比 (3)](contact/harnack.md) 6fa2cc58，[方向检测 (1)](contact/direction.md) f2c24132，[任意方向算子 (1)](contact/operator.md) 899dec65，[局部权 (1)](contact/equal.md) 29089b80，[任意下表可加量 (1)](contact/transfer.md) 629fcd23，[二元表示](contact/pencil.md#固定虚角上的二元表示) 227ae59a。绝不假设三个方向共用行列式。两场真格用 09 [原格 (1)](../20261211-ising-c4-09/projection/grid.md) ce6d9a5b，按各自第一根对齐，原始角表仍差因子 ρ。09 早期 177f976e sync (1) 已由 8dabed8e 订正，不能在无荷上盖处使用最初的同半径双向式。

## 距离主问题

[严格三次 (1)–(3)](contact/strict.md) 5c742ff1 需要截顶排名函数 M 在一的右下斜率为零、M(∞)>1 及反向首根比大于一。不要把这条分支的假设放回 C 本身。低荷总和 883c3c7e、[全排名对数和 (1)](contact/compare.md) e4f3429b、09 的 [损失取样 (1)](../20261211-ising-c4-09/projection/pulse.md) 978c0d7b 各有量词。协调端曾给有界排名可排的论证。仍需克服排名无界和实格距间同步，或独立找到别的唯一性闭合。物理上全律若能确立，另需衔接 [伸缩进出](../20261211-c4-01-dilation-order/terminal/order.md) 及相应的 Lean 依赖。早期实场、镜奇计数、三点应力检验分别留在入口中，不必沿无关链复核。

## 原次数的三个部分

在 d3bebe0f 后，接 [反加量 (1)](contact/survive.md) 与 [最大可集中份额 (1)](contact/drift.md) 得 [共同三分区 (1)–(2)](contact/escape.md)。各固定原格权的条件次数谱，两场在零点、有限正半轴、无穷点的质量都相同。不是逐个实参数的 Laplace 变换相同。可将条件整数乘缓升倍率再用同一条结论，原表等比例、原格相同的要求均保留。

## 时间分位数

接 1f1164cf 的[时刻分层 (1)](contact/time.md)与[分位数 (1)–(4)](contact/quantile.md)给同一极限列两场计数谱按一次质量递增配对后的倍率正次矩。计划用 09 总次数 (1) 前后的有限行指数误差与有限二元块 (4)，再对未除以标记数的谱比较大于一的时间。应分别处理中央区与远区，不能把大整数时刻下的任意有限个门槛交换成全段统一误差。

## 逐行时间谱

eaa76d88 后的[有限整数 (1)–(4)](contact/row.md)和[逐行分位数 (1)–(6)](contact/unscaled.md)已完成上节提出的逐行版本，近区用 09 5240ad8a 的删外表。$1/64$ 次矩的上盖正比于总质量，说明极小质量也没有额外对数损失。适用于任意同格方向，在相应分辨率以上有效。仍可容许 09 [变速反测](../20261211-ising-c4-09/projection/dilationtest.md)的常数倍率。

## 标签层

最新候选[同格法向 (1)–(5)](contact/slot.md)、[原槽与同一跳跃的总量 (1)–(4)](contact/tag.md)接 aa3f1bea。给定任意共同格标签，再按一次质量分位数比较总跳跃，两端相同且倍率有统一正次矩，在标签上积分计费。对照 09 779a6f64 [scattered (4)](../20261211-ising-c4-09/projection/scattered.md)、[bands (1)–(5)](../20261211-ising-c4-09/projection/bands.md)、[seats (1)–(2)](../20261211-ising-c4-09/projection/seats.md)。09 查位置相容和首枚亏量。本端可攻同一项多个格标签的联合分布，尤其怎样利用多层实际频率排除固定倍变速。

## 径向排名

[两标签 (1)–(4)](contact/sensor.md)和[单正尺度 (1)–(2)](contact/onepole.md)用 $x=n^{-3/4}$ 在 $f-x b$ 上读体标。第一枚之外原径向根 $r_i$ 恰由 09 calendar 的 $H_*$ 压缩到 $q^\perp$ 取得，固定行先实现。若总谱一枚正尺度另加可能的逃逸质量，任一标签相对额外方差谱有几个不同正支撑点，原径向相同段至少要有几枚实际排名。09 新到 3e9151c5 normalize、glue 可对照。

## 一般有限排名

7f6d9026 后的[联合次数 (1)–(4)](contact/degree.md)直接对任意多份标签（可为同一点附近逐行改变的原格权）给出有理联合指数。分母总次数由 $r_i$ 在紧正段中的枚数加一控制；若各段下极限均空，原次数只能确定或是同一个标量的固定比例。两场非确定支若都有空段性质，比例已同，未定一个总跳跃强度。09 正接体标相对误差。一个下一步是用强度与真实格上的零次访问或谱移总量交叉核对，另一条是无界排名的极限能从哪些原格标签同时看见。

## 有号原次数

[有号原次数 (1)–(3)](contact/signedclock.md) 接 7f6d9026、b1b1fad1。只要大侧有限端可见时间有上盖，就能在原格任意标签上读零附近的有号指数序，故整份协方差矩阵有序。大侧协方差为秩一时，小侧随机部分也只能沿同一条直线。仍不能排固定倍变速，且不能自行把全部近根当作可见。要检查一般无界可见谱，可从该稿 (3) 的截尾预算入手。

## 停写交接

2026-12-12 21:43:57 PST，codex2 的账户查询返回周余 0%，按 Owner 指令停写。ising-max-04（t180）最后一批数学稿为 ac9ea9ea1ec8482486dbb6108b80c8dd1b5a0aca。无在写子端，目录释放给后续指派。最新链先看本页末四节，再按疑点核原稿。与 09 相接处还可查其 3e9151c5 的 projection/codimension (1)–(3) 及 glue (2)。09 另告已在处理 sensor 相对误差，未据这条口信作推理。未闭合唯一性，未向结果库写入，未发布。最后交接仅报 t147。
