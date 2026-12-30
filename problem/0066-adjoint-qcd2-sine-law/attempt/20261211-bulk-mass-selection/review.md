# Atlas 66 · 复核边界

2026-12-12 UTC。研究端 `atlas-66`。结论为**覆盖修订命题全部量词的候选证明**。本稿已给出下列接口的数学论证。分项查错未发现尚未填补的阻断步骤，外部联合复审和形式核验尚未完成。三份查错记录均有限定前提，不能合并解释为已经独立认证的定理。这里不以检索、数值吻合或查错者数量替代证明。

## 版本

* 题面、旧工作和公开结果见 [题面与证据](source.md)。交付前复查官方 HEAD 仍为 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`。主稿使用裸 $s_N+k$ 减去裸 $s_N$。旧缓存偶数 $N$ 的参考是裸零。若将新结论换回旧标签，斜率是 $c_N(|\cos(\pi p/N)|-1)$，不能把新命题的正号套到旧题上。
* 协调端的三项查错以总稿 [bdbe4564][base] 为合核基准，另核对其较早的分项版本。下表使用读取时的 SHA-256 定位本地临时交流文件，文件路径相对 `research-task/task/research-swarm/lean/review/`。本端没有改动这些记录。

| 记录 | 覆盖的推导 | 本次读取的 SHA-256 |
| --- | --- | --- |
| [qcd-history.md][history] | 调节器、拼接、质量响应、手征电能、共同热迹与质量包下界 | `fcbf5f05ffe4a9f7712f3e175a093030de7df60275f87138b7a8161e087edfa2` |
| [qcd-spectrum.md][spectrum] | 应力、谱锥、光锥比较、无界流归约与非零性推论 | `e5128a50ab1d4d50c8ab137eeb832dad6aa226ef7dcfebb0d0bd4c740db3c3ee` |
| [qcd-algebra.md][algebra] | 局域化、操作穷尽、绕行与带电响应的双向界 | `51f16e50c4887088f73fca1378ec5f8016e3b32778c9331b4de01d4a69422a4a` |

## 修正

* `33c1dc4` 的多弧拼接若容许任意非偶输入，同时保留每条弧的奇期望，会与分级交换矛盾。两个反对易的奇自伴酉不能在同一态下同时有期望一。`140694e7` 起明确要求偶态。[总证明](proof.md) 第 4 步和 [变分原理](comparison.md) 现已明写先在每个固定角色内按宇称和空间平移平均，再取局域与固定带宽的共同子列。能量与带权质量期望不变，仍保留两种物理宇称。
* 手征配对还要求共同颜色不变、空间平稳、局域正规及固定小圆上的自由能一阶矩。对齐分块导出这些条件。对于从直线反向构造的试探态，还需 [comparison.md](comparison.md) 式 (5) 的流测度条件。单靠局域正规不保证远端电输运存在。
* 在有限格点上，交错质量只保留两格平移，因此排除带边电荷标量改用偶奇子格非对角性。固定周长的极限沿所有偶数 $M$。有质量与零质量之间的比较采用同一直线减法，保留零模质量算子。
* 规范历史采用平滑、有限、实对称的空间窗，保留软根和水平转子，一份和两份物质共享相同驱动和一次剩余 Haar 积分。重置只固定行底传输。两份物质的电场平方是总流平方。
* 小圆应力的弱括号需共同图域，单格正平方的谱演算另需共同形式芯。仅在先行电场作用于随后不变算子时使用有序交换。谱矩核对得到 $\int d\rho=C$ 及 $\int s\,d\rho=2a$，其中 $a=g^2(N/2)(N^2-1)/(4\pi^2)$，$C=(N^2-1)/(24\pi)$。一阶矩为正本身不推出谱隙。
* `bdbe4564` 之后补入独立命题、自由传播的半密度测试、频带乘子的局域升速导数、先作两种平均的准确次序和合订稿。查错记录未针对排版完成后的每一行重新签署。

## 合核顺序

| 可单独核对的结果 | 使用的前提和位置 | 不能单独推出的结论 |
| --- | --- | --- |
| [固定周长谱底差](regulator.md) (8)、(10) | 有限格 Gauss、二聚体相位、统一带边估计、墙的形式闭包 | 体积极限或在有限圆周严格选真空 |
| [全实周长体能量极限](arc.md) (17)–(19) | 同一局域减法、顶点真规范群、共同空模式与 Casimir 一阶矩 | 小质量导数 |
| [切线变分](response.md) (7)–(13) | 上两项、同一角色上的质量坐标、先长度后带宽的误差 | 非零斜率或高秩相对权重 |
| [手征能量比较](comparison.md) (9)–(16) | 双手局域一阶矩、有限逆平方流测度、单弧物理闭合 | 无界流的有界函数演算固定 |
| [角度斜率](mixing.md) 与 [支持归约](support.md) | 电能取等、角度局部有界的混合代价、标准形式与连续核 | 单靠固定向量无法预设流群已固定 |
| [带电响应](charged-bound.md) | 上列结果、[局域化](localization.md) 和 [局域乘子界](local-operation.md) | $A_N>0$ |
| [应力谱隙](null-current.md) (32) | [精确传播](stress.md)、[谱锥和应力](vacuum.md)、同一全基态投影序列、光锥图域修正 | 全物理谱的质量隙、唯一真空 |
| [普通热迹的有界包下界](mass-packet.md) (2) | [规范历史](gauge.md)、两副本能量下界、CKM 定理 2.24、6.1 和手征逆核零点计数 | 任意单一角色、单个距离或未平滑点的下界 |
| [严格非零](mass-packet.md) | 上两项用于同一个有界算子和同一个极限态，另用有限极分解和对齐块的有界扰动 | $N=2$ 的精确系数数值 |

上述推导没有借用未分类的红外真空，也不要求质量算子在固定时间去掉一切点裂后仍有有限真空范数。[备用角平均](angular.md) 的点场延拓需要另证，未用于原题。Lean 实施由协调端另行安排，本次只提交数学稿和可复现的阅读版。

[base]: https://github.com/TheorySwampland/research-atlas-cache/tree/bdbe4564448d9a989accac6939a988b2258df441/problem/0066-adjoint-qcd2-sine-law/attempt/20261211-bulk-mass-selection
[history]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/lean/review/qcd-history.md
[spectrum]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/lean/review/qcd-spectrum.md
[algebra]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/lean/review/qcd-algebra.md
