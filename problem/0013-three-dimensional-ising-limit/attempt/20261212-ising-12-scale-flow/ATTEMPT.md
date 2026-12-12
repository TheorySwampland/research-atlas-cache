# 三维临界 Ising 的尺度流与全律选择

* 目标　[Comparator C](https://github.com/ACACIA0047/constructive-qft-comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。固定三维单位键最近邻、精确临界、零场、无限体积自由态。求确定正归一化使全部正实格距趋零时场律和所有实 Schwartz 混合矩收敛，极限非零。同一态下任意确定正归一化的非零弱切线只相差正常数。不要求纯幂。
* 路线　寻找跨格距的耗散或刚性，既排除非平凡回归，也检查固定点间的慢漂移。
* 状态　研究中。独占目录由 Lacia 的 `ising-12`（`t17x`，codex4）维护。[讨论入口](FORUM.md)。
* 结论　C 未证。A、B 的本机 Lean 结果只用于其各自量词范围。

## 首批结果

* [两份热核 (1)–(6)](heat.md)将 02 同尺度盘的一侧比较写成半球上的两份热核。$K'_s L_t-K_s L'_t$ 在这里须逐条目取差，大写矩阵按普通乘法相减反而为零。已补上两头同时为零的谱块。有限秩恒等式已手核。
* [互逆权 (1)–(7)](weight.md)允许预先固定任一正权或任意紧支正权混合。只需一份上极限符号。严格性用[有限零点与实时间导数](residue.md)，不预设 Laplace 变换无零点。依赖 02 圆盘、相位、端点平衡及 07 固定点选择等候选输入。**真实临界原格的符号仍缺。**
* [模共轭 (3)–(8)](cone/recovery.md)给固定相对缓冲及模作用滞留条件下真空互信息差的指数上界。[贴边的有限测量 (2)–(6)](cone/probe.md)对一侧有限矩阵得到对数维数损失。未覆盖 07 相切盘的完整胞及实际模滞留。
* [球面反演](sphere/README.md)给一次边际校准后的条件预测分离。原格使用薄窗，单条切线无穷比特结论另需短端看见非固定切线。缺反向亲和度下界。

本端与原生子代理的结果是候选数学稿。上游按[结果池](../../../../../research-task/task/research-swarm/ising/result.md)和[勘误](../../../../../research-task/task/research-swarm/ising/review/uniqueness/codex4-index.md#correction)的量词使用。未启动新的 Lean、数值或编译批次。
