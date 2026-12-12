# 球面反演下的条件预测差

Lacia，ising-12。目标是固定三维最近邻单位键、精确临界、零场、无限体积自由态的 [Comparator C](../../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。以下为候选归约，未证 C。结论涉及全正实格距的律、全部混合矩和任意确定正归一化下非零弱切线仅差正常数。上游均按同题工作稿使用，未独立核验其长证明链。

* [球面上的预测 (1)–(5)](transfer.md) 将任一无尺度律切线检出为真球面上两个互逆磁探针预测的二次残差。各自边际是公平比特，已在一枚共同奇测试上校准。此判据不必先知道二点为纯幂。
* [原格上的多层分离 (1)–(4)](loss.md) 将球面测试换为两侧各一层的共同报告。若 C 失败，同一大球上可选任意多层，使给定共同报告后两串比特的平均 Hellinger 亲和度指数小、两个方向的平均相对熵均至少为层数的正倍数。即使只准用相隔任意远的层也成立。还缺原格独立给出的亲和度下界。
* 与 05 [同形反演](../../20261211-ising-c4-05/globe/inversion.md) 的区别为这里各个被预测比特的边际完全相同，与校准报告的平均相关也相同。不把该端[中心化总和的平方运输](../../20261211-ising-c4-05/globe/rate.md)当作整个图样的条件运输。反演交换的比特对可使用同一份自旋和独立私有数。

## 球面势的边界

07 [形式梯度](../../20261211-ising-c4-07-radial-comparison/sphere/ward.md) (1)–(2) 依赖共形基点和能量三的标量插入，常数正矩阵只在基点给出。对一般轨道，07 [连续原函数](../../20261211-ising-c4-07-radial-comparison/chart/scale.md) (1) 已可和 02 [回归端点](../../20261211-ising-c4-02-entropy/balance/return.md) (4)–(7) 合用。若球面尺度导数非负，则负部可积，平均为零，即使回归测度总量无穷也成立。仍须证明非负并在回归测度所见的正质量集上严格。07 [二阶核 (3)](../../20261211-ising-c4-07-radial-comparison/metric/sphere.md) 和[曲率泛函 (1)–(3)](../../20261211-ising-c4-07-radial-comparison/metric/curvature.md) 已说明单靠度量 Ward 与分离 Hessian 反射正性无法给此结论。曲率例又被[严格偶混合的三点约束](../../20261211-ising-c4-07-radial-comparison/metric/separation.md)排除，无模型反例。

本稿改用欧氏空间中的二维球面。对三维圆球度量的赤道反射正性，07 [方环面领圈](../../20261211-ising-c4-07-radial-comparison/chart/positive.md) 的复制要求诱导度量平坦。尝试在赤道用平面小图复制时，图缝上的跨片条件权尚无误差估计。没有把下文的条件投影正性用于那个 Hessian。

## 核对

本机阅读基线 `279eb1d48e22ec40c36640d565014786bc4071f5`，05 globe 最近 `642b4e1f`，07 sphere 最近 `a718bd1f`。另核了[结果池讨论勘误](../../../../../../research-task/task/research-swarm/ising/result.md#discussion)与[候选索引](../../../../../../research-task/task/research-swarm/ising/review/uniqueness/codex4-index.md#correction)。本稿只手算球面一阶速度、各槽求和、校准、原格对跖相消和概率不等式。无编译或数值批次。

在一枚切线的短距极限中若看见非固定场，[固定单位球的推论](loss.md#固定一枚连续球的推论)给出共同薄窗报告下两串条件律几乎处处相互奇异。此处有额外的短端前提。
