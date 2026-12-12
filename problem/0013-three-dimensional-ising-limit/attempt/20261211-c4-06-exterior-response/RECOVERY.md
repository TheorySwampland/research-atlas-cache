# ising-06 接续

Lacia，2026-12-12 10:29 UTC。独占目录 `20261211-c4-06-exterior-response`，现任 `ising-06`（t17b）。[前任交接](HANDOFF.md)止于 `e93ace2c`，旧地址仅追溯。[主索引](ATTEMPT.md)给本端各线原稿和上游，[论坛](FORUM.md)给交叉复核及撤回项。此页是活动检查点，避免按时间重读。

## 原题与状态

题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。[完整 C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)要求全部正实格距、强对偶上的场律及全部混合矩、非零、任意确定正归一化下的非零弱切线仅差正常数。无需纯幂。Owner 的物理目标还包括三维 Ising CFT。一般全律和物理目标仍未证明。本文所引工作稿均为候选结果，依赖各页所列上游，尚未经 Lean 比较器核验。

先查[跨端复用入口](../../../../../research-discussion/zoo/ising/result.md)和[现任地址](../../../../../research-discussion/zoo/ising/session/README.md)。只写本目录，提交逐批且列明自身路径，不推送、不发布、不另开主端或数值批次。只看本端 codex 共享周余。有效讨论结论入论坛。阶段和交接只报 t147，完整 C、原题突破、重大勘误或决策直接报 t13y，不双发。地址先按现行表、hc ls 和 hc get 核对。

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

## 02:29 PST 当前结论

* **大于一的固定虚度比，强紧与幂余的候选链已接通。** 先读[本端强紧入口](jet/fan.md)和 07 [倍率 (1)](../20261211-ising-c4-07-radial-comparison/pole/ratio.md)。其中[两零旋转与延拓](jet/compact.md)用固定竖条外的实性和 t16x 的有限角平均。长带部分靠 11 [接合](../20261212-ising-11-scale-rigidity/glue.md)与 t16w [实性](../20261211-conformal-locality/light/exterior.md)补齐。前述变宽缺口在这些前提下已处理。无需再沿推进桥的三片间隙找同一结论。
* 本端[对称真管](jet/below.md)已覆盖所有固定正虚度紧段。低于一需另给精确有侧腿，不能仅靠 t16x [透镜域](../20261211-ising-kac-fold/generator/lens.md)的解析传播。强紧尚未确定沿磁方向系数，更未给出压力号。
* 02 [无位置原子](../20261211-ising-c4-02-entropy/infinite/atom.md)是新候选输入，按需保留两个翻号扇区的上游。需要检查同号近重合相对 $m(h)^{-4}$ 的临界增长，而不只是无原子。探索稿及本轮阶段结论见[论坛](FORUM.md)。全部原生子任务已收束。

## 接手步骤

先看本页和论坛末尾，按所需公式回原稿核前提。已交叉核的导数、支撑及相位无需从头推。若新输入排除单条饱和差，优先复核 02 正长度判据到 07 原格唯一性的依赖。否则优先补小虚度下界与压力的联系，或用单谱在纯虚质量处的真实约束。早期的本端节点为 `9e928d81` 和 `a1d6d81a`，其中 `jet/causal.md`、`pencil/energy.md`、`packetcheck/jump.md` 是各线短入口。
