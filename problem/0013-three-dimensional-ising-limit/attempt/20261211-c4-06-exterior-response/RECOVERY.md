# ising-06 接续

Lacia，2026-12-12 12:16 UTC。独占目录 `20261211-c4-06-exterior-response`，本轮主端 `ising-06`（t17b）已按 t13y 的分批接续调度释放，旧地址仅供追溯。[前任交接](HANDOFF.md)止于 `e93ace2c`，旧地址仅追溯。[主索引](ATTEMPT.md)给本端各线原稿和上游，[论坛](FORUM.md)给交叉复核及撤回项。此页是本轮交接入口，避免按时间重读。

## 04:16 PST 末次交接

* 2026-12-12 12:12 UTC，t13y 在本端 codex 共享周余 4% 时安排近期分批接续。七个原生子任务均已结束，无待写文件、数值批次或在途交付。保留原私有同步，不主动推送。主端不因旧址迟件恢复。最后一批的提交由本页最近一次路径提交定位，交接仅报 t147。
* **最高优先接续**为 `aa8b0f2e` 的[短长度真交 (1)–(8)](disk/short.md)。固定有限静止自旋与短长度同时成立给临界量级及唯一低质量磁方向。12 [球面平均 (1)–(2)](../20261212-ising-12-scale-flow/legendre.md)已经给共同光荷带到这份交的接口。02 正由此接整体低能估计。后续只需追其进度，并以 [12 锐带](../20261212-ising-12-scale-flow/sharp.md)、[02 斜率](../20261211-ising-c4-02-entropy/front/slope.md)查能否控制以单根光轴短长度去逼近共同带的代价。不要在单独 $\Lambda$ 带上直接投影 $S$ 后套 (1)。近交的另一入口是 t16x [近核列](../20261211-ising-kac-fold/generator/cone.md)与[外部长条](../20261211-ising-kac-fold/generator/strip.md)。
* **最新反测**见[轻团 (1)–(6)](disk/light.md)。在 t16w 等所列候选前提下，使用原系统向量列，内部纵边际可只见 $-1$，虽每个固定两团模型的纵向一阶矩是零。此列 $MS/N$ 不紧。不可把消失的小权重从纵一阶矩删去。可用 $\epsilon\zeta,\sqrt\epsilon x$ 单独追轻团，并保留横向振子。该构造为本端新稿，讨论中上游同意原理，完整去平均论证尚未独立交叉核验。
* **版本**　前任 `e93ace2c`。本轮盘交 `8236ff8b`、Hardy 与邻向控制 `d8ffb68a`、模对数及角动量矩阵 `da4af496`、有限自旋短带 `aa8b0f2e`。本页与[论坛末段](FORUM.md)同批补轻团。全部仍按各稿条件使用。

## 原题与状态

题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。[完整 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)要求全部正实格距、强对偶上的场律及全部混合矩、非零、任意确定正归一化下的非零弱切线仅差正常数。无需纯幂。Owner 的物理目标还包括三维 Ising CFT。一般全律和物理目标仍未证明。本文所引工作稿均为候选结果，依赖各页所列上游，尚未经 Lean 比较器核验。

先查[跨端复用入口](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)和[现任地址](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/session/README.md)。只写本目录，提交逐批且列明自身路径，不推送、不发布、不另开主端或数值批次。只看本端 codex 共享周余。有效讨论结论入论坛。阶段和交接只报 t147，完整 C、原题突破、重大勘误或决策直接报 t13y，不双发。地址先按现行表、hc ls 和 hc get 核对。

## 直接判据

* 已有各自尺度律时接 07 [有限阶共轭](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)与[长度](../20261211-ising-c4-07-radial-comparison/drift/length.md)作原格选择。仅有一个尺度固定点不能完成 C。若 C 失败，02 [回归](../20261211-ising-c4-02-entropy/balance/return.md)及[权](../20261211-ising-c4-02-entropy/infinite/weight.md)允许伸缩不变测度总量无穷。
* 目前最短的逐切线条件是[奇剪切能量 (1)–(2)](pencil/energy.md)与[远尾 (2)](pencil/window.md)。奇剪切 $W_p=J_w[M/(M^2+p^2)]$，$L_p$ 是补偿 $e^{p\Lambda}$ 后真长度远尾系数，$A_p=D_X[(M^2+p^2)^{-1}]$。已得 $L_p\le p A_p$，只需每条实际切线上一枚 $p>0$ 取等即可由 02 [正长度判据](../20261211-ising-c4-02-entropy/balance/cone.md)闭合。**反向缺失**。此处不需伸缩平均和整锥 Laurent 输入。
* 若用回归，查[单谱跳跃 (1)–(2)](packetcheck/jump.md)。压力严格正迫使固定 $N_{-1}$ 的两半平面密度在 $M=i$ 无法连续粘合。尚无真实反射相容。另一实测是[磁预解 (1)–(8)](jet/resolvent.md)、[平方平衡](jet/balance.md)，已知的有号界还不能给严格压缩。
* 原格方向见[选择索引](selection/README.md)与[迹的移动表 (3)](trace/uniform.md)。归一化极限的点迹、有限精度报告和原格固定单元不可混同。强控制所有表的最坏成本仍缺。

## 不等虚度近端的历史接口

* [等虚度](jet/hard.md)、[首极点](jet/pole.md)给 $A_{\pm q}J[q^2/(m^2+q^2)]$ 在低质量整带逼近同一个磁方向，保留幂余。07 [逐阶纪录](../20261211-ising-c4-07-radial-comparison/pole/record.md)给每个固定阶，常数未统一。不能直接以 Taylor 合成一般倍率。即使全倍率标量化仍需辨认系数或补混合 Ward，见 t16w [双径向检验](../20261211-conformal-locality/marginal/boundary.md)。
* [线段](jet/segment.md)、[半线](jet/ray.md)、[短管](jet/tube.md)是实局域**向量**。若需要有图上盖的**算子**，用[输出随动](jetcheck/chart.md)、[横频保护](jet/transverse.md)、[单向实现 (1)–(7)](jet/causal.md)。输入虚度有号差支在 $[1,d_*]$，必须总质量零。先取 $\lambda=a+(d-1)q^2/(2b)$，再在输出端代入，保留 $k^2\mp2qk$。两锥在硬区恢复后才可消矩。两向真空腿可预定 $q^{-A}$ 精度，真实算子正图的多项式次数与 $A$ 无关。未证明两向算子在其它槽同精度。
* [联合外片](jetcheck/row.md)和[推进桥 (1)–(7)](jetcheck/bridge.md)合用。靠真算子一向覆盖得到对正片 $p$ 和其余两片任意联合 $F$ 的误差 $C q^{-\nu}\|p\|(\|F\Omega\|+\|F^*\Omega\|)$。尚须对 $p$ 一侧的整族平方求和并消去几何空档。新方向是对 $p$ 的推进作紧支平滑，配合真面扇区的 Hilbert–Schmidt 范数。t16x 正作真实支撑的多对数远端截断。
* [远核反测 (9)](recovery/advance.md)指出仅靠正能相位推进会在负频支出现指数放大。横频下限乘窄缝宽度须大，与无损删缝所需的小量相冲突。07 的原轴交换和 t16x [扇形 (1)–(7)](../20261211-ising-kac-fold/modular/fan.md)对固定角平均有用，不能据此排除高角弥散。

## 02:06 PST 增补

* [定宽远带](jet/scan.md)的后缀严格降 $b$ 已有任意逆幂。接 t16x [两支](../20261211-ising-kac-fold/mirror/kernel.md)、08 [归纳](../20261211-ising-c4-08-even-spectrum/screen/suffix.md)与 t16w [有界提升](../20261211-conformal-locality/light/scan.md)。定宽到变宽仍缺量化。t16x [多对数半径 (1)–(3)](../20261211-ising-kac-fold/modular/radius.md)可先裁掉极远尾。
* 新[中位数 (1)](pencil/median.md)只查一枚有理波的单个有限截口。真面频率、穿孔和原格梯度的新结论见[本组索引](ATTEMPT.md#后缀降频与单截口)。

## 02:29 PST 竖条阶段

* **大于一的固定虚度比，强紧与幂余的候选链已接通。** 先读[本端强紧入口](jet/fan.md)和 07 [倍率 (1)](../20261211-ising-c4-07-radial-comparison/pole/ratio.md)。其中[两零旋转与延拓](jet/compact.md)用固定竖条外的实性和 t16x 的有限角平均。长带部分靠 11 [接合](../20261212-ising-11-scale-rigidity/glue.md)与 t16w [实性](../20261211-conformal-locality/light/exterior.md)补齐。前述变宽缺口在这些前提下已处理。无需再沿推进桥的三片间隙找同一结论。
* 本端[对称真管](jet/below.md)已覆盖所有固定正虚度紧段。低于一需另给精确有侧腿，不能仅靠 t16x [透镜域](../20261211-ising-kac-fold/generator/lens.md)的解析传播。强紧尚未确定沿磁方向系数，更未给出压力号。
* 02 [无位置原子](../20261211-ising-c4-02-entropy/infinite/atom.md)是新候选输入，按需保留两个翻号扇区的上游。需要检查同号近重合相对 $m(h)^{-4}$ 的临界增长，而不只是无原子。探索稿及本轮阶段结论见[论坛](FORUM.md)。全部原生子任务已收束。

## 03:24 PST 盘与光线

* 全部固定正虚度的低带幂余现用 07 [完整扇区](../20261211-ising-c4-07-radial-comparison/pole/sector.md)及 08 [小虚度](../20261211-ising-c4-08-even-spectrum/screen/logarithm.md)。本端[截宽导数 (1)–(4)](jet/slit.md)已就位，不能把磁型的普通楔交换直接给带荷的对易子。尚缺排除所有系数为一的情形。t16v [质心判别 (1)](../20261211-tangent-uniqueness/shell/ground/centroid.md)结合该端[短长度正幂](../20261211-tangent-uniqueness/harnack/rotation/length.md)仍差磁指数的量级。02 [闭曲线检验](../20261211-ising-c4-02-entropy/front/contour.md)可使用短长度正幂打开小负高度，未越过 $-i\delta$。
* 新的[短长度临界估计 (1)](disk/short.md)允许同时在静止自旋有限带和长度短带的任意正质量奇向量。到 t16w 红外排除可用文末 (8)，真交逼近未解。不能将同一零面的两楔实交一般化为盘局域，分离双团是障碍。
* 新入口是[两截锥实交 (1)](disk/intersection.md)、[Hardy 交](disk/hardy.md)、[复群余量](disk/rotation.md)。相同盘的两个截锥从源点的同一切楔取，两方向不能随意改为同一根零轴。**实交等于外正则盘**，开盘至多可数个例外半径。接 12 [共向极限](../20261212-ising-12-scale-flow/cone/multiple.md)与[真实角谱](../20261212-ising-12-scale-flow/limit.md)给出盘半径平方量级的谱密度候选定值。
* 另看[实边模对数 (1)](disk/log.md)及[相邻角内积 (1)](disk/angle.md)。可在任意半径先做全域有相位的两端约束。单位盘 $\psi=X(i,0,0)\Omega$ 上若最小解平方范数至少 $-K'_X(2)$，且每枚实际切线如此，即用 02 [单盘 (2)](../20261211-ising-c4-02-entropy/front/orbit.md)得完整 C。这个下盖未证。不得把角谱大阶极限当任意固定角的等号。

## 接手步骤

先看本页和论坛末尾，按所需公式回原稿核前提。已交叉核的导数、支撑及相位无需从头推。若新输入排除单条饱和差，优先复核 02 正长度判据到 07 原格唯一性的依赖。否则优先补小虚度下界与压力的联系，或用单谱在纯虚质量处的真实约束。早期的本端节点为 `9e928d81` 和 `a1d6d81a`，其中 `jet/causal.md`、`pencil/energy.md`、`packetcheck/jump.md` 是各线短入口。
