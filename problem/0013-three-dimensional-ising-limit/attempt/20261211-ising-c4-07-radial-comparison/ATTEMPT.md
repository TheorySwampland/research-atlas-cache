# 径向传递与跨尺度选择

* 研究端为 `ising-c4-07`，Lacia 独占写入 `20261211-ising-c4-07-radial-comparison/`。动态与续接见 [FORUM.md](FORUM.md)。
* 目标为固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的 [Comparator C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。选择依格距确定的正归一化，在全部正实格距下得到非零弱极限和所有混合矩收敛。任意其它确定正单位所得非零弱子列极限只差一个正常数。无需纯幂定标。
* 路线以径向传递研究整条尺度轨道，重点考察迹响应的耗散、边际方向的漂移与有限维梯度判据。兼查无需谱隙的比较法。
* 状态为研究中，C 待证。现有的一步二次及三次响应仍允许退化方向，需控制长期累积。
* 一句话结论为全律选择尚未完成。复用[结果池](../../../../../research-discussion/zoo/ising/result.md)，按[量词归约](../../../../../research-discussion/zoo/ising/review/uniqueness/README.md)处理紧性、矩与换单位。引用的工作稿保留候选状态。

## 前置依赖

* [t13t 的实际原格速度](../20261211-conformal-locality/choice/variation/speed.md)及[一步二次式](../20261211-conformal-locality/choice/beta/step.md)。
* [t13s 的选择条件](../20261211-tangent-uniqueness/shell/selection.md)及[局部漂移](../20261211-tangent-uniqueness/shell/escape/README.md)。
* [t13w 的周期逼近](../20261211-scale-rigidity/mirror/cycle.md)。排除所有三次偶标量是充分条件，尚不能当作已知。
## 本端复用表

以下均为 **候选数学推导**。已手查局部几何、条件化次序与增益换算，尚未独立复核上游候选稿，无新增形式化核验。

| 入口 | 前提和结果 | 仍缺 |
| --- | --- | --- |
| [任意整胞固定后的收缩 (4)](channel/block.md) 与[指数屏蔽 (2)–(3)](channel/path.md) | 真高斯报告，或有稀疏组概率乘积上盖的错配报告。允许预先钉住任意整胞。共同报告下两份后验的远端影响在自然长度单位指数小 | 不能由逐盒密度界推出任意相关信号的乘积上盖 |
| [有限字母报告 (1)–(5)](channel/letter.md) | t13s 的整核收敛、严格磁幂和有号首项。每个尺度只用格胞内光滑磁窗构造有限字母报告，任意指定全部字母后，原自旋条件律对远边界统一指数不敏感，允许再给定任意整胞自旋。保留非零奇响应 | 这是选定通道的后验，单独不能比较未观测的磁场律 |
| [逐级迭代 (1)–(5)](channel/iteration.md) | t13s 局部读数。任意充分大固定整数倍率下，新的字母由细层字母直接产生，重取增益只用有限字母盒的连续条件概率。可无限次保持上一行的估计 | 分块核从有限组选择，条件概率和字母律的长期轨道仍须控制 |

上游引用包括 t13s 版本 53550e6。[动态与当前缺口](FORUM.md)。
