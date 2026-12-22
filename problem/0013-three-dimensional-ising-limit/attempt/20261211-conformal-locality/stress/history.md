# 三维最近邻 Ising 应力构造的本机路线对照

本页对照 2026-12-11 可见的旧稿，按数学用途合并同源副本。范围为 [Ising 缓存的三个专门单元][guide]、它们引用的两期原稿、同题 Atlas 尝试及本机讨论。以各单元的最新状态和下列关键原稿为据，未逐篇复核历史证明。这里的“已得”指原稿自述的推导范围。

## 共同目标

三份 [局部应力子题][target] 的正文相同。对同一条实际磁场矩子列、同一个与磁源无关的局部对称插入，要求
$$
 \partial_{z^\mu}\langle T_{\mu\nu}(z)\prod_i X(x_i)\rangle
   =-\sum_i\delta(z-x_i)\partial_{x_i^\nu}
                                   \langle\prod_i X(x_i)\rangle .
$$
约定 $X$ 作标量拉回。右端作用于 $v(z)\prod_i f_i(x_i)$ 时，先将 $v$ 限制到 $x_i$，然后按 $x_i$ 作分布导数。允许重叠源与任意固定磁阶，允许重整化的 Schwinger 插入或反射分离的 OS 构造。题面也要求说明局部性、尺度族、混合及改进项。此子题本身不要求迹消失，且强于只验证一次特殊共形 Ward 公式。它和 [Atlas 母题](../../../problem.md)不是同一句命题。

## 直接相关的旧稿

| 路线 | 已得的范围 | 对一般磁场切线的余项 |
| --- | --- | --- |
| 原态星形与格点谱 | [3.3.10 的星形 virial][star] 是条件代数归约。[对角 OS 界][os] 和 [Gram 余项][gram] 分离若干低谱方向。[第二期全源降阶][linear]、[色分解][color] 控制若干高次项 | 低阶带符号响应、局部通量与同一候选的反射范数仍须相容 |
| 原生剪切与平面转移 | [逐站条件分部积分](../../20261202-comparator-b-d/work/exact-spin-ward-contact.md)在所有磁阶精确给出接触。[紧支对称剪切](../../20261202-comparator-b-d/work/compact-symmetric-shear.md)及[平面转移电流](../../20261202-comparator-b-d/work/flat-shear-transfer-current.md)分别处理散度与荷 | [12 月 7 日的专门尝试](../../20261207-stress-ward-astra-pro/ATTEMPT.md)仍差四、六次体项之和的阶一精度。局部逐项取绝对值损失严重 |
| [原生算符重整化][native] | 三次条件得分、层间正谱、逐键面响应及多个受限分支。假设原磁场有正白接触且余核平方可积时，[全阶小盒得分][box]、[带外磁场形变][deform]和[标量接触][scalar]可用 | 真实无白接触的磁场需另行构造可传递的局部算符。正白接触分支的盒内联合得分可读大块资料 |
| [带几何源的尺度路径][path] | 方片置换给出无散度方向的力，闭帽给出端点。在[加噪双磁源][noise]中有 Hermite 降阶。[带噪接缝][seam]甚至写出把观测投影送回原自旋时的精确差额 | 得分的局域化、噪声与磁源相交时的收缩以及从力恢复同一张量。锐面原概率范数有发散下界 |
| [区域重建][rebuild] | 已有单位接触的点局域对称格点张量，适用于共同星形区域的[径向准解析源][quasi]，允许重叠和任意磁阶。另有[跨球体源与反射范数][cross]、[有权保体积速度][weighted]、无源夹层刚体荷等结果 | 对任意独立的光滑磁源及任意速度同时成立的同一张量。稠密受限源类在缺少分布界时不能直接延拓 |
| 已知谱或共形条件下的构造 | [高斯 Coulomb 原格接触](../../20261202-comparator-b-d/work/coulomb-lattice-stress-contact.md)、[无限谱截断][spectrum]及[自由分支交叉](../../20261130-free-field-crossing/ATTEMPT.md)给出校准或进一步的有条件检验 | 高斯、特定质量谱或共形径向输入需单独提供，不能用来建立一般相互作用切线的共形性 |

[短程结构讨论][short]还强调另一层问题。分离处二点有有限非零系数、对磁场产生平移荷和完整的共形应力世系是不同要求。仅有全局形变恒等式不会自动给出一个具有限反射范数的局部应力。

## 本轮的选择与差额

* 加噪、局部似然微分、用 Hermite 展开处理各阶磁源、单站插入补偿接触，以及用反射分离的范数替代普通概率方差，都已有明确先例。
* 本轮在每个观测长度给实际切线**另加**白噪声，借[错配下任意幂的后验屏蔽](../../20261211-tangent-uniqueness/box/mismatch.md)把似然导数写成[逐格替换](cell.md)。这一步要求在计算模型与实际报告不同的情况下，改动远端对局部**导数**的影响也小。[局部微分](local.md)和[碰撞估计](../field/collision.md)专门处理此处。
* [两次替换的行列和](exchange.md)把换精度、换铺砌的代价放在测试矩阵之差上。常数项按列消失，一次矩有[镜面奇增益](../fold/vector.md)，二次余项只需翻号偶增益。这给出[任意光滑矩阵的插入极限](limit.md)候选。对照上述原稿，尚未找到采用这一组合的同题旧证。
* 从报告投影回原自旋必须单独支付接触。隔开的检验可直接积分白噪声；有重叠时需保留与测试噪声的一次收缩，并借原格单站条件分部积分实现。若舍去该项，不能从带噪 Ward 公式断言完成共同题面。
* 本轮构造允许格点支撑随格距增长而物理半径缩小。它不判断原生固定模板的四、六次余项是否相消，也不声称所有张量的普通 $L^2$ 范数有界。

[guide]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/sidecar/stress-tensor.md
[target]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-stress-reconstruction/input/problem.md
[star]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/virial-transfer.md
[os]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/diagonal-os-response.md
[gram]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/gram-stress-response.md
[linear]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/stress-linear-reduction.md
[color]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/stress-vector-color-reduction.md
[native]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-stress-renormalization/STATUS.md
[box]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-stress-renormalization/work/all-order-shear-score.md
[deform]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-stress-renormalization/work/exterior-magnetic-deformation.md
[scalar]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-stress-renormalization/work/half-density-translation.md
[path]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-stress-scale-path/STATUS.md
[noise]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-stress-scale-path/work/noise-response.md
[seam]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-stress-scale-path/work/observed-seam.md
[rebuild]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-stress-reconstruction/STATUS.md
[quasi]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-stress-reconstruction/work/quasianalytic-bulk-ward.md
[cross]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-stress-reconstruction/work/crossing-laboratory-flux.md
[weighted]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-stress-reconstruction/work/weighted-volume-ward.md
[spectrum]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-stress-renormalization/work/spectral-contact.md
[short]: https://github.com/ACACIA0047/research-discussion/blob/48635fc7a2c0ff234e3374008383b6339b62786a/topic/approximate-renormalization/short-range-transport.zh.md
