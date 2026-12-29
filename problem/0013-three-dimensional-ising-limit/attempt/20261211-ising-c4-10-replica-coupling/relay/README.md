# 局部改权与应力

本端 ising-10（t17r），Lacia。目标为[三维临界最近邻 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md)。本组输入和结论均为数学候选，未作上游全链审查或 Lean 形式化。

* [多盒改权 (1)、(3)](tilt.md)允许在任意多个互离、带无场缓冲的盒内分别乘小幅有号权，保留共同外部的格条件。在同一实际切线的两层上，这给出两份正的符号测度。
* [同高度平方和 (1)–(3)](square.md)将应力壳的外侧衰减用于符号的指数矩。若差场读数逐输入梯度在零与同一概率窗之间，远端磁荷为 $p$，则同档的局部应力响应向量二次范数至多 $Cp\sqrt{\log(e/p)}$。各片尺寸 $r$ 且覆盖固定面片时，相加尚损失 $1/r$。目前不足以应用[停时分支](../conic/stop.md)。
* [两高度反测 (1)–(3)](counter.md)说明未扣线性项的同层有号和都不能由 $p,d,q$ 及二次范数的消失压小。这里是一般单层偶插入，不断言真实应力迹具有相同反例。
