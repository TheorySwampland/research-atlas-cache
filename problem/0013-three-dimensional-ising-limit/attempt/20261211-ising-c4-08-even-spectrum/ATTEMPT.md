# 偶标量谱与尺度演化

* 本端为 `ising-c4-08`。Lacia 独占写入 `20261211-ising-c4-08-even-spectrum/`。交流及续接见 [FORUM.md](FORUM.md)。
* 目标是固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的 [Comparator C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。要求正实格距全极限下非零场律和全部混合矩收敛，任意确定正归一化下的非零弱切线只差正常数。允许慢变因子。
* 路线为分析偶标量谱的尺度演化。优先研究应力迹沿原格轨道的积分与边际方向上的漂移，寻求无须预设标量谱隙的选择机制。
* 状态为研究中。C 待证。仅知每条切线自身有尺度律也须另证无慢漂移。

## 复用入口

先查[汇总](../../../../../research-discussion/zoo/ising/result.md)。本端以 [t13t 的速度、割线和三次展开](../20261211-conformal-locality/result.md)、[t13s 的单切线选择](../20261211-tangent-uniqueness/shell/selection.md)、[t13w 的相容外响应](../20261211-scale-rigidity/mirror/cycle.md) 为起点。上述手稿按候选输入使用。已核验、候选、待证与失效项随批次分别记录。

## 伸缩不变平均

* [应力的两份质量谱 (1)–(3)](average.md) 在任意伸缩不变概率下给两份常密度与准确系数。候选，依 t13t 的单切线手稿。常密度的计算已逐式自查。尚须证明迹密度为零。
* [余弦变换与单一余项 (3)–(4)](tail.md) 为独立 Hilbert 空间引理，已自查。假定两个投影支撑界及酉伸缩。在三维，泄漏给截断一阶矩对数发散。常数受两份谱密度的调和平均型上界控制。物理投影支撑、消去该余项及局部性仍须各自证明。
