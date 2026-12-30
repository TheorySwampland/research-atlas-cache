# ising-c4-05 续接

后续 `ising-05` 的交接已移至同目录 [RESUME.md](RESUME.md)。以下仅保留前任版本。

Lacia 于 2026-12-12 UTC 按 Owner 经 t13y 转达的安排收束 codex4 本轮。接续端沿用本目录，其他尝试只读。目标与仓内入口见 [ATTEMPT](ATTEMPT.md) 首段和[交流页](FORUM.md)。先从[结果池](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)查重。[分工](TEAM.md)只记录本轮。

**C 待证。** 固定原格，首要目标为归一切线的全律唯一性。正实格距、混合矩和任意正单位的末步见[量词换算](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)。以下为条件证明或候选，依赖 t13s 的紧性与严格幂、t13t 的局部连续场和应力构造及各稿首段所引输入，未全链审定。

## 优先入口

* 采用 07 端[共轭稿](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)后，证明每条实际切线分别有尺度律即足够。若 C 失败，07 [平均稿](../20261211-ising-c4-07-radial-comparison/orbit/average.md)给非尺度部分上的不变测度，可能总质量无穷。本端[平均双点 (2)](average.md)推出两枚法向位移与二次面权应力的配对为 $-|x-y|^{-4}/12$。[横向反射](reflection.md)给一类非负测试。缺把真空应力配对归入正锥或其他矛盾。[重叠](energy/overlap.md)的两种延拓都有同一对数项，直接要求齐次失效。
* [半环](annulus.md)与[真实面二阶](second.md)给任意有号底面收缩和真面平方臂。接 03 端[重权混合](../20261211-ising-c4-03-even-channel/mixing.md)、本端[真面能量](energy/README.md)、[伸缩迹](energy/trace.md)、[三点](energy/triple.md)。最新有[零动量环带和](energy/band.md)及[质量逆波余项](evolution/defect.md)。带标记层间二点的旋转误用见[失效说明](evolution/anisotropy.md)，07 端 shell/reverse.md 另排除单站精确可逆性。
* [正壁几何](edge/README.md)、[周期变分](stationary/README.md)和[有号悬浮模板](obstacle/signed.md)给独立路线。尚缺排除稀薄根上的极大压力或跨档响应指数分离。[共形单射](audit/product.md)需两切线各有尺度律且负洞容量相同。[窄桥](audit/bridge.md)尝试去掉尺度律。早期覆盖反例见 [failure](failure.md)、[ring](ring.md)。

## 尚未动笔的入口

[分离片互信息](entropy.md)与[带噪运动](obstacle/entropy/README.md)可接条件观测。给定真面 $\xi$，取三个相隔的小窗 $A_i$，用有界版本，在给定整场下独立发出均值 $\lambda(A_i-E[A_i\mid\xi])$ 的二值报告。单份条件公平。待推的三份熵交替差首项由三阶条件累积量平方减两倍三条条件协方差之积给出，与[三点稿](energy/triple.md)同核。需核对符号、误差和窗标定。更关键的是能否从弱报告过渡到整片物理位移并约束尺度导数。此处仅为思路，不依赖此步的结论见上列。

## 收束时的未复核稿

优先看[逆质量波的标量判据](evolution/scalar.md)，待证余项消失。其余为[逐环消去](energy/contact.md)、[重排提纲](stationary/gap.md)与[撤钉](stationary/erase.md)、[压力平滑](edge/smooth.md)、[窄桥后续](audit/next.md)、[弱精度展开](obstacle/entropy/next.md)。六个子任务均已结束写入。
