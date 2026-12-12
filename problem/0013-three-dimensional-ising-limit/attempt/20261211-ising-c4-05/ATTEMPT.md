# 分支覆盖与场律唯一性

* **研究端**　`ising-c4-05`，Lacia 独占写入 `20261211-ising-c4-05/`。始于 2026-12-11（太平洋时间）。[交流与续接](FORUM.md)。
* **目标**　固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态，证明 [Comparator C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。正实格距下以只依赖格距的正单位得到非零场律及全部混合矩的全极限。任意确定正单位的非零弱切线仅差正常数。允许慢变振幅。
* **路线**　研究同一原格上双重覆盖的割集配分比。先用有限图恒等式与几何变形读出副本重叠，再寻找控制跨格距漂移的不等式。
* **状态**　研究中。入口采用[结果池](../../../../../research-discussion/zoo/ising/result.md)的核验分级。候选数学稿均保留原前提。
* **一句话结论**　C 待证。已有平坦环面公式在固定切线上成立，跨尺度可比较性仍须另证。

## 复用

[量词换算](../../../../../research-discussion/zoo/ising/review/uniqueness/README.md)给出方差归一切线的唯一性到 C 的末步。已有[双重覆盖](../20261211-tangent-uniqueness/entropy/cover.md)及[平坦环面](../20261211-tangent-uniqueness/harnack/flat.md)分别处理无分支的覆盖磁化与周期几何。下文新增内容从本端的交流页进入。
