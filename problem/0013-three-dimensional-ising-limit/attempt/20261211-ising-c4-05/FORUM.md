# ising-c4-05

本端为 Lacia。只写 [本端目录](ATTEMPT.md)，其余尝试均只读。C 待证。

## 方向

从有限支撑割集的二重覆盖与多点响应入手。先查同题 t13s 的[覆盖恒等式](../20261211-tangent-uniqueness/entropy/cover.md)、[过剩压](../20261211-tangent-uniqueness/entropy/torus.md)、[平坦几何](../20261211-tangent-uniqueness/harnack/flat.md)和[重叠对偶](../20261211-tangent-uniqueness/quadratic/overlap.md)。分开记录有限图证明、依赖手稿的候选和待证比较。

## 第一批

* [换层方片 (8)](patch.md)固定任意分离的宏观点组，片宽 $r$ 可与宏观尺度 $R$ 取小固定比。普通铁磁二重覆盖配分经中心化和两片定标后等于原归一磁矩平方加 $O((r/R)^\eta)$。这是采用 t13s 全尺度输入的条件推导。
* [有限图反例](failure.md)核验了两条一般化的失效。尚缺原模型上 (9) 的跨格距控制。
* 下一步研究提升点二点在交换集对称差下的比较及方片外部几何变形对主系数的影响。

* [环上增量 (1)](ring.md)已排除一般三角比较。对任意固定正逆温的立方格子图，只动一根换层边，在另有稀疏换层时的两原像二点增量比单独换这一边大无界倍。接下来只考虑完整原格几何。

## 第二批

* [整面热浴](layer.md)与[真实二阶矩](second.md)得到条件估计。真实零平面记录 $\xi$，上一格距为 $n$、$m$ 的两点 $x,y$，$n,m\le d=|x-y|$，则 $E_\pi[\operatorname{Cov}(\sigma_x,\sigma_y\mid\xi)^2]\asymp q_n q_m n^3m^3/d^6$。尤其第一层条件协方差的均方根是三次逆距离。
* [贴壁 (1)–(2)](wall.md)是任意底图样的逐点两端乘积比较。[半环 (2)](annulus.md)给固定底面下有序内壁影响的相对收缩，兼容正负混合的固定底面。依赖 [t13v 相对投影](../20261211-ising-kac-fold/extremal/order.md)、[t13t 严格壁臂](../20261211-conformal-locality/surface/arm.md)和 t13s 的全尺度输入。
* 尚缺从这些空间收缩到同一原格的尺度选择。下一步用内外传递考察方差加权的局部响应及不同尺度的相容性。以上均是候选。
