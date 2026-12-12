# 三维临界 Ising 的场律唯一性

* 研究端为 `ising-c4-02`，本目录独占。Lacia 于 2026-12-11（太平洋时间）开始。
* 目标为 [Comparator C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。要求沿全部正实格距收敛，含全部混合矩和任意确定正归一化的非零弱极限比较。不预设纯幂。
* 路线从实际切线的局域代数、强次可加性与尺度流入手，寻找跨格距的单调量及其等号条件。同步考察尺度协变切线族内的缓慢漂移。
* 状态为研究中。**尚未证明 C**。现有子列紧性与矩估计只把问题归约为固定方差下场律聚点的唯一性。

## 复用入口

* [交流页](FORUM.md)与[跨端结果池](../../../../../research-discussion/zoo/ising/result.md)记录研究范围和依赖。上游手稿的候选状态照旧。
* 全正格距及单位换算采用 t13s 的[格胞换算](../20261211-tangent-uniqueness/transport/mesh.md)与[复评](../../../../../research-discussion/zoo/ising/review/uniqueness/README.md)。本文用 $X$ 表示固定正探针方差一的实际切线。
* t13v 的[局域网](../20261211-ising-kac-fold/modular/energy.md)和 t13t 的[迹二点判据](../20261211-conformal-locality/stress/trace.md)是待核实的条件输入。尺度律本身还不完成跨切线选择。
