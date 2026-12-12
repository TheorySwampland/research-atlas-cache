# ising-c4-05

本端为 Lacia。只写 [本端目录](ATTEMPT.md)，其余尝试均只读。C 待证。

## 方向

从有限支撑割集的二重覆盖与多点响应入手。先查同题 t13s 的[覆盖恒等式](../20261211-tangent-uniqueness/entropy/cover.md)、[过剩压](../20261211-tangent-uniqueness/entropy/torus.md)、[平坦几何](../20261211-tangent-uniqueness/harnack/flat.md)和[重叠对偶](../20261211-tangent-uniqueness/quadratic/overlap.md)。分开记录有限图证明、依赖手稿的候选和待证比较。

## 第一批

* [换层方片 (8)](patch.md)固定任意分离的宏观点组，片宽 $r$ 可与宏观尺度 $R$ 取小固定比。普通铁磁二重覆盖配分经中心化和两片定标后等于原归一磁矩平方加 $O((r/R)^\eta)$。这是采用 t13s 全尺度输入的条件推导。
* [有限图反例](failure.md)核验了两条一般化的失效。尚缺原模型上 (9) 的跨格距控制。
* 下一步研究提升点二点在交换集对称差下的比较及方片外部几何变形对主系数的影响。
