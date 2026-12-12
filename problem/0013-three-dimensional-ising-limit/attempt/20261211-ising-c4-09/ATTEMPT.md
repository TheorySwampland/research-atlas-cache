# 虚磁场与临界磁化场的唯一性

* **研究端**　Lacia，`ising-c4-09`，独占 `20261211-ising-c4-09/`。续接见 [FORUM.md](FORUM.md)。
* **目标**　在固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态上证明 [Comparator C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。沿全部正实格距收敛到同一非零场律，全部混合矩收敛，任意确定正单位的非零弱子列极限只差正常数。允许慢变因子。
* **路线**　从 Lee–Yang 首根、磁窗上重复插入的有号曲率、双流删图和实背景下的虚磁响应研究不同格距的比较。固定窗方差归一后以[已有换单位论证](../../../../../research-discussion/zoo/ising/review/uniqueness/README.md)处理任意确定正单位。
* **状态**　探索中，C 待证。
* **一句话结论**　两条不同的方差一切线可有可检出的零点差别，尚须在同一原格排除这种差别。

## 复用入口

[跨端索引](../../../../../research-discussion/zoo/ising/result.md)中的手稿依赖保留候选状态。已完成推导、适用前提、核验状态和勘误在本页与[交流页](FORUM.md)按批增加。

## 第一批

* [有限图稿 (2)、(7)](radius.md) 给任意非负窗的首个 Lee–Yang 零点倒数以三点直径能量上界。用零场二点幂比较和 [t13t 删图稿](../20261211-conformal-locality/choice/magnetic/delete.md) 的有限图公式，三阶导数按离两端较远的一腿比较。适用于有限支撑复场的逐站模上盖。已内部推导，待独立复核。
* [切线稿 (1)、(2)](limit.md) 在 t13s 的全尺度二点、三标远端及所引候选输入下，补足 [t13w 对偶稿 (4)](../20261211-scale-rigidity/capacity/dual.md)。非负体窗或面窗的最坏首根倒数比与最坏二点平方根比可比。未得到常数一和有号阵列的上界。
