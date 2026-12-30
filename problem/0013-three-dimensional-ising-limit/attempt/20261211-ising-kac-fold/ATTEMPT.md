# 三维临界 Ising 的单面比较与有限程迁移

* **目标**　[完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。三维立方最近邻单位耦合、精确临界、零场无限体积自由态。全正格距下得到非零弱极限及全部混合矩，任意确定正单位下的非零弱切线只差正常数。
* **冻结交接**　2026-12-12 05:46 PST，按 Owner 指示收束，主端和子任务已停研。只读先看 [FORUM.md 首节](FORUM.md)和[可复用索引](INDEX.md)。旧时点的下一步均属历史记录。
* **原格路线**　硬钉的磁响应、原格膨胀和尺度流的单向比较。另用 t13s [单面重建](../20261211-tangent-uniqueness/fk/single.md)和本端[薄盒插入](single.md)将整场比较压到一张平面的全部磁迹联合律。
* **状态**　2026-12-11 16:12 PST 起独立 Kac 支线暂停，本文以下保留已完成的探索。最近邻 C 仍开放。
* **一句话结论**　[四相位传递 (1)–(7)](mellin/advance.md)把单轴偏移投影推到最大方向唯一的共同谱带。完全并列时只有[调制后的投影和耗散式](mellin/flow.md)。采用所引增广网、模理论与单轴传播的候选前提，尚未证明完整 C 或无条件 Ising CFT。

## 最近邻全律比较

本轮于 2026-12-11 20:54 PST 在 `t16x` 恢复。复用[结果池](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)和[十端候选与勘误](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/codex4-index.md)。

[同源交叉 (1)–(4)](crossing.md)给出新候选判据。不同切线必在同一枚任意弱的光滑非负源下出现两处相反的远端响应差，两个观测点可事先固定为 $0,e_1$ 且都在支撑外。尚缺排除交叉的格上比较。

[线源研究](filament/INDEX.md)直接引用 t16v 的扣方差整函数，在同一原格上分出无限长直线的压强和端部费用。

[平行线 (1)–(6)](filament/pair.md)处理同号、异号和全钉。并行稿见[面报告桥](plane/INDEX.md)、[面伸缩导子](generator/INDEX.md)、[有限图逆二点](response/INDEX.md)。

[单面正钉范数 (1)](filament/stack.md)给另一种无外场判据，每次只比同数同长的两个水平段表的全正概率或周期复制率。[单边方向 (1)–(6)](bond.md)进一步只改原点一站。

[镜面与热浴](mirror/INDEX.md)含[跳跃耗散 (1)–(6)](mirror/jump.md)。采用 05、07 的普通热浴校正，从原格分离跳跃核得到已标定的真面位置能量。

[联合入域 (1)–(9)](mirror/domain.md)在 05、07 等端的原格标定下补足了真面标记传递的前件。与 05 端的入域稿并行，采用不同的偏导消去。

[位置奇差 (1)–(6)](mirror/current.md)取得负范数极限，恢复一份伸缩修正。[一次标记迹与薄片桥](path/INDEX.md)给真正磁场端点与标记半群的配对。

[大推进的二阶能量分布](mirror/boost.md)依赖[能带代价](mirror/weight.md)和 05 端的归一算子强极限。标记位置的奇差、真实磁端的接触项分别从[镜面索引](mirror/INDEX.md)、[路径索引](path/INDEX.md)进入。

[光面两窗的仿射速度](mirror/tilt.md)允许各自独立的斜率和截距。反向零旋转的一般光滑窗直接用 t16w [局部推进](../20261211-conformal-locality/shellflux/widen.md)。[大推进有序乘积](path/product.md)给四次位置矩，[伸缩修正](generator/scalar.md)的二次范数对任意有号窗与原磁方差可比。

[对数剂量代价](charge/escape.md)迫使分盒损失在细端逃逸，不能沿用 09 未加该项时的联合选权。此处只排除本端提出的一种加强。

本轮单磁入口为[两楔差 (1)](mirror/gap.md)和 t16w [点型的类空交换 (4)](../20261211-conformal-locality/light/spacelike.md)。无纵向消矩即可对每个固定磁词作检验。还要处理随序列变的外部测试。关于自由壁、楔实域与跨胞比较的边界见[讨论摘要](FORUM.md)。

**本轮恢复入口，2026-12-12 00:38 PST。** 优先读[高阶极点](mirror/apex.md)、t16w [一次光向导数](../20261211-conformal-locality/light/power.md)、07 [残差记录](../20261211-ising-c4-07-radial-comparison/pole/record.md)和 08 [单镜识别](../20261211-ising-c4-08-even-spectrum/screen/record.md)。[进展索引](INDEX.md)列出独立支线。各组已按共享额度协调收束，证明细节分别见[标记](path/INDEX.md)、[伸缩](generator/INDEX.md)、[输运](plane/INDEX.md)、[饱和响应](response/INDEX.md)。

**12 日 01:24 PST 更新。** [变宽角缝的秩估计](modular/rank.md)将 08 [相反锥乘积](../20261211-ising-c4-08-even-spectrum/screen/pair.md)提升为整张单位球上盖，拟接 07 [去缝](../20261211-ising-c4-07-radial-comparison/pole/gap.md)与[分组](../20261211-ising-c4-07-radial-comparison/pole/group.md)。[增长阶实截断](mirror/gevrey.md)接 06 [线段](../20261211-c4-06-exterior-response/jet/segment.md)，[单侧窗](mirror/window.md)给接近对数平方长度。任意正虚度比仍缺角向或实域紧性，不以半线代替定长菱形。

[两次角平均](modular/fan.md)以各图原轴的两侧估计及异图单侧估计处理所有有界角权，依赖[变宽缝的联合态](modular/rank.md)和 07 的[分组去缝](../20261211-ising-c4-07-radial-comparison/pole/erase.md)。若按单频归一使整波无界，仍缺一致估计。

**此前续接入口，2026-12-12 01:52 PST。** [多对数截断 (1)–(8)](modular/radius.md)是任意实局域对称算子的候选估计，接 06 [不等虚度](../20261211-c4-06-exterior-response/jetcheck/chart.md)。下一步将较短远缝的误差接到 07 条件投影，跟进 t16w [固定宽带的探测器](../20261211-conformal-locality/light/grid.md)。

[两根光向坐标的逐槽核](mirror/kernel.md)给多对数条带上磁词消去点波的一种途径。单磁槽已可不限制法向零矩。一般核的后缀归纳、真面缝的拼接和 C 仍须分别核定。

**最近续接点，2026-12-12 02:07 PST。** 依次用[逐槽核](mirror/kernel.md)、06 [后缀降频](../20261211-c4-06-exterior-response/jet/scan.md)、08 [后缀归纳](../20261211-ising-c4-08-even-spectrum/screen/suffix.md)及本端[定宽带 (1)–(5)](mirror/lift.md)。另一侧有[多对数半径](modular/radius.md)。待证对所有中间宽度的一次性控制。原代理各组均已收束，见[索引](INDEX.md)。

**续接于 2026-12-12 02:23 PST。** 中间宽度采用 11 的[接合](../20261212-ising-11-scale-rigidity/glue.md)、07 的[固定带极限](../20261211-ising-c4-07-radial-comparison/pole/slit.md)和 t16w 的[外部实性](../20261211-conformal-locality/light/exterior.md)。只需实性，毋须插一个内侧因子。06 [强紧 (1)–(6)](../20261211-c4-06-exterior-response/jet/compact.md)用[固定角紧性](modular/fan.md)和[带平方和](path/packing.md)排走质量。接下来使用[复参数估计 (1)–(3)](generator/lens.md)攻击所有磁系数均为一的情形，另考察相异标记的近碰。

**续接于 2026-12-12 02:46 PST。** 等虚度以上采用 07 [实比率 (1)](../20261211-ising-c4-07-radial-comparison/pole/ratio.md)。等虚度以下，正切口的有侧磁场会越过原零面，不能把剖面荷共轭后的楔当成还留法向余量。[两片导数](mirror/column.md)、[正图](mirror/bank.md)、[截尾](mirror/tail.md)及 07 [菱形](../20261211-ising-c4-07-radial-comparison/pole/diamond.md)合用给出两片的实部比较。尚需合并 08 [单楔交换](../20261211-ising-c4-08-even-spectrum/screen/cross.md)的磨光和长带、扇形的其余环节。另见[严格角判据](path/return.md)与[正频率严格隙](path/gap.md)。

**12 日 03:01 PST。** [两条缝同伦 (1)–(4)](mirror/homotopy.md)取得 07 [剖面 (2)](../20261211-ising-c4-07-radial-comparison/pole/profile.md)所需的局域结论。假定 07 的比率估计完整延至所有正紧段，[质心窗 (1)–(9)](generator/central.md)是全一系数的必要条件。若从[平均距离 (1)](path/distance.md)获得所需的高质量带上盖，可直接走 t16w 的整场选择。

**继续入口，12 日 03:31 PST。** 合用 07 [固定正虚度比 (1)–(4)](../20261211-ising-c4-07-radial-comparison/pole/sector.md)与 t16w [全质量对照](../20261211-conformal-locality/midpoint/column.md)。本端[最小磁权](mellin/weight.md)给恰好所需的逐切线滑动下盖。[正长度消失的点源](mellin/source.md)和[核分类 (1)–(7)](mellin/kernel.md)处理纯零自旋，02 [有限自旋](../20261211-ising-c4-02-entropy/front/source.md)接 t16y [真空张量](../20261211-scale-rigidity/mirror/vacuum.md)。一般角度和近似零向量待证。另见[短长度的必要增长](generator/logarithm.md)、[小比率费用](generator/dual.md)和[分位阻抗](path/resistance.md)。

[剪切薄层 (1)–(8)](mellin/shear.md)给全一假设下的有理矩和窄频检验。另见[近核的角能量](generator/cone.md)、[外部正规性](generator/normal.md)、[有限型](generator/tensor.md)、[窄片](generator/strip.md)及[双薄窗](path/seam.md)。

[角零图](mellin/ball.md)和[全部总角 (1)–(7)](mellin/whole.md)是当前主入口。反向波在高能量的增长按静止质量保留，未假定它自身是普通向量。另见 02 [共同谱带的低能磁首项](../20261211-ising-c4-02-entropy/front/infrared.md)和 t16y [增长指示](../20261211-scale-rigidity/sphere/indicator.md)。

[共同谱带的推进与自旋 (1)–(2)](mellin/boost.md)给出磁切线上的速度必要条件。[混合有限自旋近核 (1)–(5)](generator/lower.md)在全长度重数范数下把近核压到含中心标签的磁子空间。两项均待上游核验。

[移动带的正型 (5)](mellin/jump.md)把第一支常数列的部分损失写成另一支的奇部配对。[质量切口 (1)](mellin/sheet.md)给出第二支的绝对连续性与对数积分下盖。此处是 t16v、02 移动带候选体系内的必要条件。

先看[可调用结论、前件和缺口](INDEX.md)。专题索引分为[磁荷与硬钉](extremal/INDEX.md)、[加噪输运](transport/INDEX.md)和[单面局域性](modular/INDEX.md)。这里的“已得”均指依赖所引手稿的候选论证，未作独立审查。

* [粗表平衡与整胞细化 (1)](balance.md)给当前直接缺口。正负同数的等边立方硬钉在粗表上将净磁荷调到两枚单站以内。若填满细胞后它与全正磁荷之比对任意整数倍率都趋零，便有 C。反例将造成固定幂的放大。另有[有号场的几何间隔公式](signed.md)。
* [磁荷梯度 (1)–(3)](derivative.md)在任意共同有号背景下用扰动的绝对磁荷控制远端响应变化的加权平方和，零背景另有平方势下的 $3/2$ 次幂估计。
* [典型整球面 (1)–(3)](exception.md)把有号场的径向响应恢复为按整数半径平均、每张球面任取一站的真实二点比。只要逐环带归一绝对磁荷趋零，例外半径密度即可取零。
* [逐站顺序 (1)](permutation.md)给出任意枚举的收敛判据和振荡时能取得的全部聚点。若一对固定倍率切线不同，则原表可按一次枚举使响应在几乎整个单位区间上振荡，膨胀表的所有枚举却都趋零。
* [有号场的径向截断 (1)–(9)](cutoff.md)在各环带绝对场磁荷乘 $g_r$ 趋零时给径向响应极限和全场两端分解。扰动估计 (3)–(4) 允许已有背景任意有号。未得有号屏蔽类型的一般判据。
* [硬钉屏蔽 (1)](wall.md)给非负场包括硬钉的正响应充要条件，需同时满足环带级数收敛和根在无钉图无穷分量。[全场两端分解 (1)](endpoint.md)允许远端落在任意强场中，给固定一端时的绝对误差趋零。
* [正场容量 (1)、(5)](packing.md)将任意有限非负源的磁荷双边比较到二点函数的非线性容量。[环带级数 (1)](series.md)给任意非负实场的屏蔽判据，两个结果合用得到正零类型的倍率稳定性。[外缘的振幅界](amplitude.md)与[两盒合并](merge.md)是这两项的直接输入。
* [二值共同变化 (1)–(3)](binary.md)把确定性流的正幂增益移到任意倍率的同权二值观测，适用于固定正负平滑源。[分段升精度 (2)–(7)](precision.md)追踪当前最优计划在下一段还能保留多少共同位移。两者都未得次幂下盖。
* [确定性观测流 (3)–(9)](ode.md)给带噪单点输运的实际下盖 $c\min(t,\chi_R)^\zeta/\sqrt t$，对任意整数格宽倍率一致，其中 $t$ 是观测精度。另有[磁响应正鞅](martingale.md)和[差路径的漂移](drift.md)。仍缺足够强的高精度下盖。[单层梯度反例](extremal/gradient.md)排除只靠每层典型梯度的方法。
* [弱平方可和下盖 (1)–(4)](weak.md)由零场四阶量控制任意实场的截断二点对数损失。[给定场强的界限](arrange.md)给出精确条件。场强降序 $b_n=O(n^{-1/2})$ 当且仅当放到任何二点行和有界的稀疏位置、任意赋号都能一致保留正比例的二点响应。
* [固定倍率的两种屏蔽类型](extremal/dichotomy.md)用同一有号钉点表和它的逐站膨胀，[有偏自旋表](coin.md)和[随机硬钉](random.md)允许把指派换成独立有偏币，偏置可处在平方可和界限以外任意近处。仍缺阻止屏蔽类型随倍率改变的估计。
* [固定全正稀疏钉值](extremal/screen.md)给跨半径累积屏蔽的等价判据，即使每枚钉点的其余二点行和任意小仍适用。
* [同一差报告的后验](transport/posterior.md)给任意固定正精度的一枚非负窗判据。[法向斜率](modular/normal.md)及[斜率比](modular/slope.md)把单站预测路线压到原格深度一剩余磁荷倒数的近似次可加性。
* [单面有限屏](modular/screen.md)只需比较一枚原格自旋的预测平方与整面上的同一量。另见[最大相关](modular/rho.md)与[反向标记链](modular/path.md)。
* [单点外读数](pivot.md)用一枚公共自旋和四条正键给出递增函数 $z\pm\sin z$ 的协方差负平方恒等式，归一符号等价于 C。[弱键](contact.md)把公共点拆成两个，关联所能承受的中间键强度受两网格此前所有分离尺度的指数压制。两档下盖尚缺。
* [同时互换](swap.md)和[高斯观测的双向转换](experiment.md)将高分辨率的整张稀疏表，在任意远端记录下按小区等价为一次加噪磁场测量，精度矩阵只用单位置后验磁荷的二阶矩。[直方图输运](histogram.md)另将 t13s 的[割费用](../20261211-tangent-uniqueness/transport/cut.md)本身接回高斯差测量，不要求两端的输运计划逐点局部。
* [稀疏观测整表替换](channel.md)用[有号边界上的相对投影](extremal/order.md)和逐位置条件中心化，允许总信号强度按小正幂发散。只要单点输出律和各层的远端磁响应一致，就能在总变差下同时换掉全部仪器。缺跨格宽的匹配。
* [平面观测完整密度](report.md)将原来三维的白化密度估计迁到普通平面，使用任意实背景下的四阶累积量估计。接[输运矩阵估计](transport/score.md)、[单半球](transport/hemisphere.md)和[单直径](transport/disk.md)，只需对圆盘上两半的报告证明一个单向条件互信息趋零。
* [周期重复](extremal/amplify.md)将全律唯一性失败放大成一个零积分光滑磁窗产生全正和全负两种极端外部条件。[同尺寸硬钉](extremal/capacity.md)和[固定有限个单站](extremal/point.md)进一步去掉幅度单位。后一稿只读一枚远自旋的符号，使用两个幂次间距。
* [桥的 Fisher 信息](transport/fisher.md)、[弱信号首项](transport/response.md)和[完整条件高斯化](transport/limit.md)把切口的条件互信息精确联系到两律的第一个不同矩阶。[角向平均](transport/angle.md)和[半环面固定切口](transport/torus.md)给有限格定量判据。
* [联合预测](modular/predict.md)和[局部算子](modular/local.md)只要求单张面上存在一个实有界线性算子，它和伴随均保持局部资料的二次可积子空间，且有一份非零磁配对。[局部算子的扇区](modular/sector.md)进一步去掉指定磁窗配对的要求。构造在去常数空间非零的算子仍开放。
* [楔代数](modular/wedge.md)、[有限能量](modular/energy.md)、[真空选择](modular/selection.md)、[光向平移](modular/null.md)和[有界窗口](modular/bounded.md)给出酉等价判据，降至真空、两枚平行楔及一个有界圆盘。
* [平面 Cantor 观测](dust.md)只用一份固定强度的报告。条件 Fisher 不等式使每个小块的输运位移很小。缩放势若不给出负的线性贡献，则可把位移局部化，原格小块的最大相关界随即将总位移压到零。当前还缺这个符号或次线性界。
* [空间熵](transport/section.md)及[二次输运](transport/resolvent.md)给两种切割恒等式。它们控制两份报告间的雅可比，方向有别于所需的反向相对熵。
* [首根接触](extremal/remote.md)及[单个首根的法向](extremal/normal.md)研究 Lee–Yang 正窗的射影比较。后者在特选的一个 Schwartz 窗上从一张导数表恢复整场。
* [局域代数](modular/split.md)、[远距离互信息](modular/decay.md)及[中间因子](modular/factor.md)利用单面的局部重采样与薄盒分隔。互信息估计旨在支持跨尺度比较，仍未给出不同格距共同的值。

## 固定有限程三维 Ising–Kac 的临界磁化场

* **目标**　每个固定有限程、立方对称、连通的铁磁核，在自己的临界逆温和零场自由态中，取得方差归一非高斯场子列、分离四窗见证，并研究 QFT 与共形提升。
* **路线**　非负补偿控制厚壳容量，折叠电流和随机树标点控制普通附板集，双无源逐簇删除在反设切线上迫使平面线性 Markov 性，三方向的谱相容性排除该切线。
* **状态**　2026-12-11 已给出严格幂和非高斯子列的无额外假设候选证明，待独立核验。没有开展 Lean。在核满足镜像序时，进一步给出了非高斯 QFT 切线候选证明。径向非增核另有从尺度协变到共形的条件提升。均匀核等的整场比较已降到一张平面迹的联合律。一般核的完整 OS、实际尺度协变切线和全网格唯一性仍在探索。
* **一句话结论**　[严格幂与四窗](power.md)推出 $G(x)\ge c(1+|x|)^{-3/2+\epsilon}$，且同一方差归一子列的极限场对任意四个非零非负 Schwartz 窗均有严格负的混合四阶累积量，包括支撑两两分离的情形。

## 模型和范围

[模型说明](model.md)给出格边距离球、欧氏球、立方盒三种均匀核的判定，区分同核唯一性、跨核同律和纯幂振幅。

$R$ 表观测半径，$m$ 是固定的核跨度。允许任意有限支撑的非负二体核，正键位移生成 $\mathbb Z^3$，坐标置换和独立变号保持核不变，不要求径向非增。所有常数可依赖核。这里不取 Kac 双重极限，不要求以纯幂代替实际标准差。原[题面](../../problem.md)针对最近邻，以下旧稿研究有限程推广。

起点为 [Kac 迁移讨论](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/discussion/kac-result-transfer.zh.md) 与 [模型讨论](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/discussion/ising-kac.zh.md)。前者给出 $r^{-2}$ 轴下界、弱 MMS、反泡与非零场子列，也给出反射正性的反例。最近邻输入主要来自 [t13d 的原证明](../20261211-critical-magnetic-path/ATTEMPT.md)（版本 b70dac2）和 [t13h 的全尺度手稿](../20261211-tangent-uniqueness/ATTEMPT.md)，用到的有限图步骤在各处注明。

## 推导顺序

| 文件 | 作用 |
| --- | --- |
| [尺度](scale.md) | 正锥删点与厚壳能量给出 $\chi_r/\chi_s\lesssim(r/s)^{1+\gamma}$、$G(x)\asymp q(\|x\|_\infty)$、$q(r)\asymp\chi_r/r^3$ |
| [厚板](fold.md) | 首触板补路，三配分任意标点比较，树渗流转移期望容量，普通双无源删簇的半正定损失 |
| [选壳](annulus.md) | 以 $q$ 的高度选稀疏壳，远端完整区内一次 Harnack 取代谱梯度，证明带附板事件的指数下尾 |
| [平面投影](projection.md) | 跨板精确性和正锥上界夹出线性投影，迹空间、条件 Cauchy 谱与三方向矛盾 |
| [严格幂与四窗](power.md) | 记录列的平衡荷、二次选尺度、正下密度与所有非负测试共同的分离四窗见证 |

## QFT 提升

若对坐标和面对角站镜均有 $J(x-y)\ge J(x-\theta y)$（$x,y$ 同侧且不同）时，以下推导覆盖任意收敛子列，包括欧氏径向非增核。原格本身可违反反射正性。

* [厚板预测](reflection.md)以平移连续性和条件期望嵌套得到极限多项式反射正性，允许变温子列。[负差耦合补偿](bridge.md)将这一结论及后续 QFT 推导扩展到部分非单调核，包括仅在轴向第一、第二邻居取正值且第二邻居足够弱的模型。
* [连续谱](spectrum.md)与[亚临界选择](upper.md)给出 $\chi_s/\chi_r\lesssim_\eta(s/r)^{2+\eta}$ 及严格的 $B_s/B_r\lesssim(s/r)^{1-\delta}$。
* [全尺度泡](bubble.md)把 t13h 的全尺度证明接到厚板上。结合上式得 $B_r\asymp J_r$、双向严格滑动幂及全正臂。
* [场与重构](field.md)推出每条切线非高斯、非零、全阶分离实解析及标量 OS 性质，沿用已有连续场旋转和增长引理。

[稀疏揭示](reveal.md)探索一般核的反射正性。已将固定厚板的低密度读数移至真镜面，尚欠从稀疏读数恢复完整厚板的远端预测。

## 单平面重建

[锐面迹](plane.md)把 t13s 的自由表面臂与含噪单面方法移到[镜像奇稿](vector.md)适用的有限程核。真实单层负责报告，另取厚板分隔。用连续两点估计代替格点的导数上盖，得到任意切线在给定一张面上全部线性磁迹后的两侧条件独立。

[单面重建](single.md)对这些核在极限场中构造薄盒投影，接到 t13s 的半面模平移证明。两条切线单面律若只差一个正倍数，整场也只差该倍数。尚未证明不同切线的单面律一致。

## 条件共形提升

[镜像奇观测](vector.md)以先求和一次差分、再取连续二阶估计的方法，给出固定比例上的反射增益和任意外场下条件均值的物理差商估计。对坐标键中镜也满足差耦合非负的上述核（包括欧氏径向非增核），[共形接口](conformal.md)把另一端的 Ward 推导接到本模型上。若一条实际切线满足全部实倍率的尺度协变，则其全阶矩满足 Möbius 协变。尚未取得满足这一假设的实际切线，也未识别和最近邻相同的场律。

[应力与迹判据](stress.md)接到共形端的新结果。沿用其应力构造及 t13h 的长环带推导，只须在任一实际切线上证明 $\inf_{s>0}s^6 b_X(s)=0$ 就能取出一条 CFT 切线。这里 $b_X$ 是两个分离的应力迹的配对。尚未证明这个下确界为零。

[本端交流记录](FORUM.md)供其它端按需读取。结论状态以本入口和专题正文为准。
