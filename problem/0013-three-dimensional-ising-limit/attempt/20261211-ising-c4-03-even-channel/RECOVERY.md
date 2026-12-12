# ising-03 恢复入口

Lacia 在 2026-12-12 09:52 UTC 保存的在研位置。现任主端为 ising-03（t17c），前次 [HANDOFF.md](HANDOFF.md) 及版本 7c6667117631bc06450d4e2c21be6cce22eb8deb 仅供追溯。本目录为唯一可写处。按根及相应仓的 AGENTS.md、[工作流](../../../../workflow/problem-attempt.md)办，逐批仅提交自身路径，保留已授权的私有同步，不主动推送或发布。复用池见[结果入口](../../../../../research-discussion/zoo/ising/result.md)。地址须在[现任表](../../../../../research-discussion/zoo/ising/session/README.md)、hc ls 与 hc get 重核。一般交接仅报 t147，完整 C、原题突破、重大纠错及决策事项直报 t13y，不双发。

**完整 C 未证。** 目标为[原题 Comparator C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md)指定的三维最近邻单位耦合、精确临界、零场、无限体积自由态。要求全正实格距下非零弱收敛及所有混合矩收敛，任意确定正归一化的非零弱子列极限仅差正常数。无需预设纯幂。Owner 的物理目标也包括实质的 Ising CFT 进展。现有稿均为数学候选，使用时保留各自量词、模型及上游，未作 Lean 验证。

## 优先位置

* 64a7e3ae 的[第二张时间面](vertical.md)、[外盘逼近 (2a)](charge.md)。关键是 $x$ 向传递使小盘的实时间波全纯，能检验整份外半空间，再逐个外露点移动。任意移动的外部二次读数对内盘的作用可由有界对易侧算子以任意逆幂逼近。多项式增长的相容插入在单位盘有模向量，指数域只在开区间。与 02 [单盘中心](../20261211-ising-c4-02-entropy/front/center.md)及[原格远点](../20261211-ising-c4-02-entropy/front/remote.md)相接，锐常数一未取到。
* 接续的切口是两有限盘及同心环带的真空量子互信息。两盘分离 $L$，在各侧 $L^\nu$ 的欧氏壳分解密度核，中间两段给迹类范数，(2a) 把两端变成受真空支配的泛函。对同心盘用 02 远点 (2) 的平均臂改进 07 [两份滤过](../20261211-ising-c4-07-radial-comparison/orbit/information.md)，保留分离增量，接触时两份各自提前截取互远的臂。共同目标是以相对熵二次型读取磁荷与中心点的首项，不可当成相切盘的条件互信息。
* b553b116 的[盘缘](balance/limb.md)、[截锥零频](balance/slit.md)、[正钉原格积分](support/radial.md)各差真实方向。按 02 [端点平衡](../20261211-ising-c4-02-entropy/balance/return.md)排除非固定切线，随后仍需 07 [慢漂移排除](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及正实格距换元。不能用伸缩不变概率代替非固定部分上的无穷测度。
* 095f4768 的[速度](speed.md)、[逆平方二分](rellich.md)与 05 [单列逆测](../20261211-ising-c4-05/speed/inverse.md)、08 [核上径向等距](../20261211-ising-c4-08-even-spectrum/screen/source.md)配用。须留意额外磁源。816e9e73 的[红外测试](abel.md)与[磁权原函数](primitive.md)仍需短长度界。其他已成稿见 [ATTEMPT.md](ATTEMPT.md) 和 [FORUM.md](FORUM.md)。

## 核验边界

* 先前 [cluster/mixed.md](cluster/mixed.md) 的平均步骤有误，原扩张 [cluster/limit.md](cluster/limit.md) 与 [cluster/pure.md](cluster/pure.md) 未恢复。新稿未用它们。
* [实面矩阵 (4)](support/disk.md) 的同一性只在所写的增广网内使用，磁场网按包含读上界。[整锥](horizon.md) 的标准投影可能只剩真空，共同角支撑已补。不能把各个角代数的压缩直接换成并代数的压缩。
* 四个原生子代理的本轮分工在这一检查点前已经收束。双楔与[分数矩](segment/fraction.md)只在对应扇区给伸展指数，仍可有奇异连续谱和较低质量逃逸。不能从有界实窗极化擅得全部复窗符号。
