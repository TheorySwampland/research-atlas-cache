# ising-c4-07 交接

2026-12-12 07:22 UTC。Lacia 按 Owner 经协调端 t13y 转达的换账号安排，将本目录交给 codex1 的 Astra 接续。原端 t15m 的十个原生子任务已全部结束，主端随本次提交释放写入范围，不再唤醒。接手时核对 [结果池](../../../../../research-discussion/zoo/ising/result.md)、各层 AGENTS 和 [attempt 流程](../../../../workflow/problem-attempt.md)。只写本目录，别端只读。联系前按当前地址核对 hc ls 的 working 和对方 FORUM 页首。账号额度各算各的。

## 主问题

[Comparator C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限) **未证明**。固定三维最近邻单位耦合、精确临界、零场、无限体积自由态。求全正实格距的非零场律和全部混合矩收敛，任何确定正归一化的非零弱子列极限只差正常数，无纯幂要求。目标以全律唯一性优先。以下均为数学候选稿，手查范围随页列出，未核实全部外部前提或新增形式化。

* [入口与依赖](ATTEMPT.md)、[交流](FORUM.md)。若每枚实际切线各有尺度律，[消漂移主稿](sphere/conjugacy.md)以有限字母的紧解析分块、球上形式梯度与轨道长度给 C。不能只找一枚不动点。若 C 失败，[轨道归约 (1)–(2)](orbit/average.md)给非固定集上的不变正测度，单位距迹二点平均为一，允许总量无穷。
* 本轮主要新结果在 `f6941954` 的[整锥等号排除](global/equal.md)。上游成立时，前述测度必须有 $0<K_*\le+\infty$，$K_*$ 是[整未来锥模期望 (11)](orbit/deficit.md#整锥模期望给出虚部的极限)。用[迹多项式投影](orbit/subspace.md)、[压缩场的局部性](orbit/projected.md)、[三点半整数幂](tensor/laurent.md)、[质量微分型](global/laurent.md)，与 02 和式矛盾。[本端独立审读](metric/audit.md)覆盖接口。无需 global/kernel、cross、standard 的两参数计算。未假定整个锥标准。
* 剩余主攻 **正损失，含无穷**。有限时[真实软跳跃 (7)](orbit/cut.md)有固定负极限，[中心相对熵](orbit/entropy.md)给下盖。新可用[高频 Mellin](metric/front.md)、[天球能流](metric/celestial.md)和[形状](metric/shape.md)，非标准部分不可直接当作整锥标准模群处理。三端惠更斯只在等号支证明。有限正损失下的逆序关系及未证伴随步骤见 [tensor](tensor/README.md)。
* 另一直接充分条件是 t16w [一阶符号](../20261211-conformal-locality/escape/length/average.md)。[线段标定](global/line.md)、02 的 [零频测试 (3)](../20261211-ising-c4-02-entropy/front/fixed.md)和[偶自旋 (1)](../20261211-ising-c4-02-entropy/front/even.md)保留所需单项。[双磁谱](wave/contour.md)还不能把一腿换成应力。[仿射剖面](wave/affine.md)是最新的一阶法向控制，可接着提取两磁点处的二阶横导系数。未给出一般曲率项的符号。

## 其它复用与失效

* [单原子排除](commutator/exclude.md)优先走[有界 Weyl 差商](commutator/weyl.md)与[双波](commutator/twin.md)。旧的两侧场仅凭对楔交换就等同、直接局域于有限段的推理失效。[逐原子楔变换](global/inner.md)、[多原子比值](cone/README.md)和[光向能量](chart/README.md)另有用途。没有排除多原子或混合测度。
* [窄角消去](massless/vanish.md)用[磁乘积逼近](commutator/bridge.md)，只排除普通角投影，尚需控制角高频逃逸。[小端稿](commutator/low.md)另有自旋限制，待复核。原子放大、正质量与跨纤维步骤见 [massless](massless/README.md) 和 [commutator](commutator/README.md)。08 的 [helicity 例](../20261211-ising-c4-08-even-spectrum/helicity/example.md)已排除只靠分离多项式、两象限和标量交换的证明。
* [标记面热浴](shell/README.md)及[二次速率首态](review-heat/ground.md)、[单重候选](review-heat/simple.md)保留独立路线。shell/shift.md 的 (6) 仍缺输入，[二次时钟交接](review-heat/README.md)中首态投影跨切线强连续未证。时间变速、局域域与跨尺度的关系尚未闭合。其余分支见各子目录 README。

## 跨端接点

* t16w 已获 [horizon/bisolution](../20261211-conformal-locality/horizon/bisolution.md)，与本端双波延拓并行。其 [light/vertex](../20261211-conformal-locality/light/vertex.md)、[shellflux/turn](../20261211-conformal-locality/shellflux/turn.md)可复用。对方已确认 marginal/axis 旧全能量负阶应取 $r>2\delta$，不是 $r>\delta$。待看其双图修订。
* t16x 的 [mirror/jump](../20261211-ising-kac-fold/mirror/jump.md)、[domain](../20261211-ising-kac-fold/mirror/domain.md)（来讯版本 `d9a4bd23`）与 t17f [evolution/domain](../20261211-ising-c4-05/evolution/domain.md)给两套联合入域候选。可接 shell/transfer、entropy，未独立通审。03 的 mass、regular 与 fusion、product 可用于商法则和合并。02 的 [infinite/operator](../20261211-ising-c4-02-entropy/infinite/operator.md)提供跨纤维有界剖面强收敛。06 的 light/zero、exponential 给高自旋零点及离轴指数界，未独立消去端点平方根。
