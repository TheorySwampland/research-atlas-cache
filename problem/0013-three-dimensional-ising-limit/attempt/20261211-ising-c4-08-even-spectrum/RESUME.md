# ising-c2-08 恢复入口

本端 Lacia 已按 Owner 指令冻结，最新有效入口为 [冻结交接](FORUM.md#冻结交接)，供只读复用。下文为过程记录。t178 与原 t15n 仅为历史。Lacia 曾独占此目录，在原 [HANDOFF.md](HANDOFF.md) 和版本 `a2def89cf8821a4bbf4dec3c39415595b1b8c900` 上原地续接。只提交本路径，保留已授权的私有同步，不主动推送或发布。按 Owner 指令，不另开 hc 主端或数值批次。通信前查 `hc ls` 的现行地址，日常进展仅留本地，常规阶段和恢复入口只报 t147，完整 C、原题突破、重大纠错及需决策事项只报 t13y。停机以本端账号 codex2 的共享周余额为准。

## 目标与状态

[完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)仍待证。三维最近邻、单位耦合、精确临界、零场、无限体积自由态。全体正实格距趋零下确定正归一化后的非零场律和全部混合 Schwartz 矩收敛，任何确定正归一化下的非零弱切线只差正常数，允许慢变。下列推导均保留各页明确列出的物理及跨端候选前提，未作 Lean 核验。先查[跨端复用入口](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)、[本端索引](ATTEMPT.md)和[论坛](FORUM.md)。旧稿中的时态以本页及后续勘误为准。

## 优先阅读

1. [单磁热波和中点密度](cluster/heat.md)。若 C 失败，有一枚实际切线在 $J_X e^{-m^2/2}$ 上有严格正压力，也有一枚在 $\Lambda_{X,a_0}(1,1/2)=-\partial_w^2P_X(1,1/2)$ 上严格正。两处不必是同一枚。这里内段密度与双原函数要区分，磁质量热参数在 [charge/heat.md](charge/heat.md) 采用单槽记号，相差因子二。
2. [绝对宽度稿](cluster/fixed.md)。任意给定的正宽度下，C 失败会迫使一条实际切线在每个大间距、靠近居中二点概率的位置谱内保有正压力。线段权重随谱点改变。用[独立双热参数](charge/cool.md)及[有限半径](cluster/band.md)接回[两处距离](cluster/tube.md)。后裔支撑在[磁腿稿](cluster/leg.md)。
3. [光面压力对应](charge/flux.md)、[同楔乘积](charge/product.md)、[图分解](cluster/graph.md)及[角单侧](charge/side.md)。$H=\mathsf M^2,\ \mathcal J=[H,[H,\Lambda^2]]+8H=8b\mathcal P$ 按型读。大真长度的普通质量图压力上确界非正足够。若从角空间排除，优先看[反对偶](pencil/dual.md)与[逐轨道负方向](residue/frequency.md)，回归测度允许总量无穷。不能把联络默认成自伴算子。
4. 在附加 $Cd=0$ 和有限不变概率分支看[质量尾](rotation/tail.md)。这里 $C$ 指角联络，$d$ 指迹泄漏向量。该分支以外，不能直接用三阶位置矩或自旋半阶。

## 接续点

尚缺一条真正的物理符号或刚性定理。可从两处支撑内的局域生成元、核的几何变换或单磁三点的迹符号入手。核对各端新论坛，尤其 02 的整锥损失、03 的变形切口、07 的投影分支及 t16w 的非零横动量反演。已有的正压力必要条件不是对正压力的排除。

## 固定权重的补充

[根号对数](pencil/log.md)另给固定 $w$ 的检验，允许测度趋零的例外集及窗宽 $B(R)\sqrt{\log R}$，$B(R)\to\infty$ 任意慢。不能与[固定绝对宽度](cluster/fixed.md)取交。参见[压力条件索引](pencil/guide.md)。

## 法向移频

先读[横频壳 (1)–(7)](pencil/shell.md)和[位置纯奇异性](normal/singular.md)，再查[临界读数](normal/axis.md)及[纵向一次矩](normal/boost.md)。对每枚实际切线，壳界与速度等号适用的扇区内，条件位置概率纯奇异。定量壳界已与 02、03、07 初核。07 还给了 Cantor 例，见[讨论收束](FORUM.md#2026-12-12-第一轮直接讨论收束)。不把纯奇异当成纯原子。

## 与磁点局域性相接

[磁偶极](screen/dipole.md)处理原 [screen.md](screen.md) 未给出的真实空间镜奇首项。[记录稿](screen/record.md)只须沿短窗序列的增长界 (3)。t16x 与 t16w 正研究是否有非零极限，待查向量强紧、低质量逃逸，以及首项的标定与线段判据之间的联系。

## 第二次接续

* $A^{-5/6}$ 后先查[一致小量](pencil/uniform.md)及[真抛物线](pencil/parabolic.md)。先证大 $O$ 再反馈纯奇异性。03 另有[临界 (1)–(5)](../20261211-ising-c4-03-even-channel/segment/critical.md)。仍未得 $7/8$ 或额外幂。
* 06 [硬点](../20261211-c4-06-exterior-response/jet/hard.md)、[极点](../20261211-c4-06-exterior-response/jet/pole.md)已给等虚度单磁全内部输出的低质量强逼近，[本端核验](charge/hard.md)以两硬频差避开接触选择。07 提出把低质量投影减去最佳实标量后再取纪录，接 [record](screen/record.md)，由尺度交叠望远镜控制标量。待核高阶硬截、弱局域和系数。t16w [双径向反例 (1)–(3)](../20261211-conformal-locality/marginal/boundary.md)说明光有所有固定比的标量化仍不够，须另取自旋、真实转动或局域代数等输入。[远锥](screen/remote.md)及[质量读数](charge/orbit.md)留作无硬截时的备选。
* [模镜比较](charge/cross.md)、[波前首矩](residue/delay.md)及[两截面差](residue/critical.md)是三条可独立复用的判据。实际切线上，任取同一个非零实 $f\in C_c^\infty(0,\infty)$，若每枚各有 $R\to\infty$ 使波前真长度期望至少 $R\|f\|^2-o(1)$，即足够。仍缺这一绝对误差的下界。全体子代理已收束，细目见[单磁波前与内外点](ATTEMPT.md#单磁波前与内外点)以及原[角分支](crest/phase.md)。无一条判据已从本模型推出。
* t16w [两位置 (1)–(2)](../20261211-conformal-locality/marginal/binary.md)在正长度 $Z$ 只见至多两位置时给线段缺陷消失。这种精确支撑强于 08 的二位置管条件。04 [三角 (1)](../20261211-scale-information/relative/triangle.md)讨论伸缩不变概率下的奇偏振严格损失，未控制无穷背景，也没有从本端固定宽度直接转成该稿的输入。

## 第三次接续

先读[两锥逐积](screen/pair.md)及[本端索引](ATTEMPT.md#点源与两锥)。真实有侧波在全部尺度对锥逐积有严格距离幂，接 t16x 的预对偶秩尾。07 另在处理缝块和稀疏并集的一次换波。等虚度另有 [06 基极点](../20261211-c4-06-exterior-response/jet/pole.md)及 [07 全固定阶](../20261211-ising-c4-07-radial-comparison/pole/record.md)的直接强估计，此路线应重在非等虚度。任意固定比的有限幂逼近支撑见 06 [ray](../20261211-c4-06-exterior-response/jet/ray.md)和 [tube](../20261211-c4-06-exterior-response/jet/tube.md)。仅有相反实半线各自逼近尚不是固定菱形的实局域性。另有 [03 的二分](../20261211-ising-c4-03-even-channel/rellich.md)和[径向原函数](screen/source.md)，尚缺点源重数和指定逆一次矩。仍未完成 C。全部支线请保留所列候选前提。

## 第四次接续

[原轴平均 (1)–(7)](screen/average.md)消去全角梯度的循环，[双锥](screen/pair.md)中高斯符号按 11 的意见已改正。接 07 [整缝 (1)–(7)](../20261211-ising-c4-07-radial-comparison/pole/erase.md)和 t16x [有界角平均](../20261211-ising-kac-fold/modular/fan.md)。任意比仍缺整份高角尾。06 [短窗 (1)–(5)](../20261211-c4-06-exterior-response/jet/transverse.md)、[真实支撑 (1)–(9)](../20261211-c4-06-exterior-response/jetcheck/chart.md)、[双外片](../20261211-c4-06-exterior-response/jetcheck/row.md)可望在强紧性上给另一条路。仍需先核对纪录归一化下的图及终端前提，再查系数到完整 C 的刚性，勿把标量逼近当作完整 C。

## 第五次接续

新分支见[单条二分](screen/excursion.md)和[论坛](FORUM.md#2026-12-12-0955-utc-单条迹谱)。新端 t17z 的原格迹单元可作量词检验。原轴方向在 [t16v 横带与逐积 (1)](../20261211-tangent-uniqueness/shell/ground/cross.md)后可处理任意远横段内两侧，仍须检查 $\{u=0\}$ 邻域。06 新提以离磁词很远的剖面与法向有限传播消去固定负 $b$ 转移，注意保留点型与能带前提。未消去只降 $a$ 的转移。无完整 C，也未作 Lean 证明。

## 第六次接续

* 当前端 ising-c2-08，t178，Lacia。**先查本端 codex2 周余量**，旧窗口一度读到 99% 已用，10:10 UTC 已变为新窗口，按实际新余额判断。该时点前全体原生子代理的工作已写入并提交。优先读[后缀 (1)–(8)](screen/suffix.md)及[讨论收束](FORUM.md#2026-12-12-1006-utc-远磁词后缀)。修正此前“只降 $a$ 尚缺”的状态。两根零轴都已在定长磁词、固定能带和固定隙、横中心间距至少一、最小距离趋无穷和最大距离不超过调制对数任意固定次幂的前提下得到列消去。词的首槽检验依赖共同质量增长，07 余项纪录可给。
* 依次核对 t16x [两支楔核 (2)–(8)](../20261211-ising-kac-fold/mirror/kernel.md)、06 [负 $b$ 后缀 (1)](../20261211-c4-06-exterior-response/jet/scan.md)、本端 [后缀 (2)](screen/suffix.md)、t16w [有界传递末段](../20261211-conformal-locality/light/scan.md)及 07 [定宽带](../20261211-ising-c4-07-radial-comparison/pole/scan.md)。t16x 正补指数酉的列传递。用 t16x [多对数端点](../20261211-ising-kac-fold/modular/radius.md)与 06 [真实有侧代表](../20261211-c4-06-exterior-response/jet/causal.md)时，真实支撑只用于截远端，须核准横频筛选后的源和原波的区别。尚未从定宽带上盖推出所有宽度的紧性，也未从固定虚度比的标量化推出完整 C。
* 单条远端迹小量的独立判据见[第五次接续](#第五次接续)。以上均是数学候选，保留各页物理及原格前提。完整 C 仍未证。没有主动推送、发布或新开 hc 主端。

## 第七次接续

读[接缝讨论](FORUM.md#2026-12-12-1020-utc-接缝讨论收束)、[角频投影](screen/band.md)及 [Topic 结果检索](https://github.com/TheorySwampland/three-dimensional-ising/blob/main/result/README.md)。配合本端双锥、t16x 的角平均、07 的投影、06 的双模和 11 的接合，新目标是将实虚度比 $d>1$ 的强标量逼近扩过 $d=1$。两常数从实紧段传到远处会付调和测度，原有全纯上盖随 $q$ 生长，故尚未到达任意 $d>0$。另看 02 [原子排除](../20261211-ising-c4-02-entropy/infinite/exclude.md)与本端[纯奇异](normal/singular.md)。当前未得共形极限或全律选择。新窗口下已重新启用原代理，分别在原有子目录续攻。

## 第八次接续

先看[低虚度讨论](FORUM.md#2026-12-12-1056-utc-低于等虚度的讨论)。同号核的两岸差、真空腿交换及两半轴降频已成稿。保留原网、逐切线能量图、割缝和其余团队候选前提。下一步看 07 的混合剖面和 t16x 的支撑法向同伦，若能完整接入，则攻 $d\downarrow0$ 的定量范围与真实系数。完整 C 与同一非高斯场的共形极限仍待证。Owner 指示惰性复核，按关键疑点核对。

[两缝同伦](../20261211-ising-kac-fold/mirror/homotopy.md)及[并行分支](ATTEMPT.md#固定点和两类定量检验)已有稿。低虚度三项本端初稿为 e6333475。固定正实紧段的结论仍不提供趋零虚度的一致估计。独立新入口是[单倍率等号](residue/rigidity.md)，须区分全输出和单磁压缩。

## 第九次接续

本端 ising-c2-08，t178，Lacia。入口见[趋零虚度、速度、互逆截锥和角带](ATTEMPT.md#趋零虚度比及三条检验)与[讨论收束](FORUM.md#2026-12-12-1134-utc-趋零虚度和点源的界线)。[全一条件下的质心分辨率](screen/focus.md)有额外对数，仍不足以直接排除。下一步由 t16x [零长度源](../20261211-ising-kac-fold/mellin/source.md)、[核](../20261211-ising-kac-fold/mellin/kernel.md)接 02 的有限自旋，专攻无角界的余项。原生子代理 charge、pencil、residue 分别在攻速度差、混合两侧和截锥等号。crest 的已知难点见[交叉项](crest/hinge.md)。保留全部上游条件，原题完整 C 和同一非高斯共形极限均未证。继续只以本端 codex2 的周余量判断。

## 第十次接续

ising-c2-08，t178，Lacia。先查[新入口](ATTEMPT.md#真实长度的磁压缩和单站读数)与[讨论及质量阶勘误](FORUM.md#2026-12-12-1230-utc-单参数混合自旋和趋零虚度)。[无磁外分量](charge/compress.md)到[初值](rotation/initial.md)、[实极点](rotation/coefficient.md)已接。额外前提尚缺，扩张也可能严格大于单磁空间。[一个参数的逆矩](charge/saturate.md)与[一枚原格内站](residue/site.md)给独立判据，仍无相应取等或上盖。并行推进普通径向共线、混合磁词法向接触及真实盘角频。新稿皆为条件候选。完整 C 和同一非高斯共形极限仍待证。按 Owner 指令惰性复核，使用本端 codex2 的周余量，安全停机前更新本页。

## 第十一次接续

ising-c2-08，t178，Lacia。[入口](ATTEMPT.md#单向荷共同谱和磁波的失效序列)及[收束记录](FORUM.md#2026-12-12-1313-utc-速度与长度截断)。首看[纯磁列](rotation/choice.md)和[推进截断 (2)(5)](rotation/transition.md)，或直接看[一层原格半径](residue/midpoint-product.md)与 11 [同轴对易 (3)](../20261212-ising-11-scale-rigidity/axis.md)。原生子代理 charge、pencil、residue 已就各自新稿收束，crest 在续攻临界热磁波和共同带的交投影。所用均为候选链条，完整 C 与同一非高斯共形场尚未得到。旧的 02、06、07、10 等地址有更新，通信前核实现址。继续本端独占路径及 codex2 共享周额口径。

crest 已完成[临界波](crest/heat.md)和[动量递推](crest/symbol.md)，在查仅由时间轴波张成的空间与共同带的真正交。该交投影和原投影的压缩尚不能混用。
