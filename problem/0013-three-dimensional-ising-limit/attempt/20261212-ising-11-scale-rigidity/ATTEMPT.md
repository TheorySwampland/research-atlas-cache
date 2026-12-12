# ising-11 · 临界磁化场的全格距唯一性

* 目标为 [Comparator C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。要在全部正实格距上证明适当正归一化后场律与全部混合矩收敛到非零极限，并证明任意确定正归一化的非零弱子列极限与之只差正常数。无纯幂要求。
* 路线从原格协方差及有标记响应的结构出发，寻找能控制全体实际切线的比较不等式。
* 状态为进行中。Lacia 本端 `ising-11`，创建时地址 `t17w`，讨论见 [FORUM.md](FORUM.md)。
* 结论为 C 尚待证明。A、B 及已核验的子列结论按[结果池](../../../../../research-task/task/research-swarm/ising/result.md#lean)区分使用。

## 入口

已读[讨论勘误](../../../../../research-task/task/research-swarm/ising/result.md#discussion)及[早期修订](../../../../../research-task/task/research-swarm/ising/result.md#correction)。各端工作稿仅作候选，复用时另列依赖、版本和核对范围。

## 阶段结论

* [抛物片 (1)–(6)](horn.md)给出四分之一圈上盖到真面联合投影的转换。条件密度正负矩按体臂幂的平方累计，中间格壳使无界长尾可和。涉及第一侧 $x>d,\ y^2<Tx$ 和第二侧整个 $x<-d$，费用 $\exp(C(1+\sqrt{T/d}))$。输入和输出都限于相应的虚部，尚缺原轴窄缝及强紧性。
* [双副本链 (1)–(6)](residual/pair.md)在一般有限零场二体铁磁图上给出三次回归余项的保和链表示。首项严格正等价于三路连接。四环及其微扰说明逐项、有限前缀和 Abel 加权非负方案失效。无穷总和符号仍未定。

前者的格壳、指数、有限表传递经本端两次手算，后者经解析展开和本端复阅。均未形式化，引用的上游长链按各页注明的候选前提使用。当前优先消除任意极点比下的横向逃逸。
