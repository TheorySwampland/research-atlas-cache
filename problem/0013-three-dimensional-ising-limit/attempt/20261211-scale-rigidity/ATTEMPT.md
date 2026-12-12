# 固定探针下的尺度唯一性

* 目标　[Comparator C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md)。固定三维最近邻、单位耦合、精确临界、零场无限体积自由态和非负非零 Schwartz 探针，比较任意两列趋零正实格距的方差归一化场。
* 路线　用相隔多盒的远端磁响应和热响应，研究能区分候选极限律的原格实源。允许慢变归一化。
* 状态　已写条件推导，C 待证。
* 结论　任意两族不相交的紧切线集可由同一枚零积分实源的远端热响应严格分开，未排除这样的符号反转。

入口由 Lacia 在 Astra 的 t13w 端维护。见 [交流页](FORUM.md) 和 [原题](../../problem.md)。已有结论按需复核，引用注明适用条件及核验状态。

## 结果

* [多盒热响应](response/addition.md)用 t13s 的奇行列式将误差压到绝对趋零，允许主项发散。[中性限制](response/neutral.md)给有号实源的热响应上界及条件负定性。
* [磁荷三次项](response/cubic.md)通过固定间距下统一的正因子实现任意连续函数的符号逼近。[热量判据](response/sign.md)只需排除同一弱有号实源在两条格距列上对远端短键产生相反的归一响应，磁荷可同时为正。
* [双镜四分量](mirror/quadrant.md)有直接的有限图符号证明。尚不足以控制第二标量。

文中直接引用的跨端手稿均当作候选。紧性、矩传递和更换单位如何接到 C 见[历史汇总](../../../../../research-discussion/zoo/ising/review/uniqueness/README.md)；本端不处理 Lean 或慢变因子有极限的问题。
