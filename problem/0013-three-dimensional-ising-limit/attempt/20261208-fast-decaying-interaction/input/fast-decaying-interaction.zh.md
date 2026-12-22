# 三维临界 Ising 长尾近似重整化的尝试顺序

**先试单质量格林函数尾，用单指数乘积尾作对照。** 两者都允许自旋直接作用到远处，耦合随距离迅速衰减。格林函数尾的优势是每条远键都能由最近邻传播生成，已有控制对称性和磁观测量的证明。乘积尾的优势是跨面作用有精确的拼接公式，可以直接看见粗粒化丢掉了哪部分信息。如果一条尾在近处和远处需要不同修正，再试第二个长度。三种选择都用原自旋的两点倍尺比衡量。

Owner 提出这种调节，是为了让临界磁场的估计能逐层证明。起点是三维立方格上零外场、临界温度的最近邻铁磁 Ising 模型，取自由边界盒的无限体积态。每站自旋 $\sigma_x=\pm1$。记 $G(r)=\langle\sigma_0\sigma_{r e_1}\rangle$，即沿第一条坐标轴相距 $r$ 个格距的两枚原自旋的相关。当前要证明其下衰减指数 $p_*=\liminf_{r\to\infty}[-\log G(r)]/\log r$ 严格小于 $3/2$。仓内已有结果能由此推出非高斯磁化场子列。长期目标是在所有方向得到同一个指数和固定的正振幅。[原零场四点的反泡图下界](https://github.com/TheorySwampland/ising-model-cache/blob/a92e34a0acf63343db8cb62051646ca0ad3ea34a/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md) · [短程性的跨尺度传递](https://github.com/ACACIA0047/research-discussion/blob/48635fc7a2c0ff234e3374008383b6339b62786a/topic/approximate-renormalization/short-range-transport.zh.md)

物理上的依据是，在自身临界温度，带固定、快速衰减弱尾的三维铁磁模型预期仍属短程 Ising 普适类。证明中可以利用这份选模型的自由。每一步先调节手上已有的作用，再消去部分自旋，把所得权重和原自旋的观测量一起带到下一步。两条路线放在同一个原磁观测量上比较，先看能导出什么估计，再看沿途调节消耗了多少增益。[长程与短程 Ising 的交叉](https://arxiv.org/abs/1703.05325) · [受控近似重整化](https://github.com/ACACIA0047/research-discussion/blob/48635fc7a2c0ff234e3374008383b6339b62786a/topic/approximate-renormalization/approximate-renormalization.zh.md)

## 尝试顺序

### 1. 单质量格林函数尾，先攻远键的局域表示

在格点上添一个只沿最近邻传播的高斯辅助场，让它在每站耦合当地自旋。积分掉辅助场，任意两枚自旋间就有一条有效键。可选归一化核 $K_m=m^2(m^2-\Delta_{\rm lat})^{-1}$，其中 $\Delta_{\rm lat}$ 是格点拉普拉斯算子，每站取六个最近邻的值之和减去本站值的六倍。正参数 $m$ 称为质量，减小 $m$ 会拉长作用距离。核的总和为一，另乘一个正系数便可独立调节总强度。

这条路线优先有两个理由。其一，消元时原磁源有精确公式。在只由这个核耦合自旋的模型中，给定辅助场后，各站自旋条件独立。若 $h_x$ 为站点 $x$ 受到的辅助场，则自旋的条件均值为 $\tanh h_x$。两枚不同原自旋的相关便能从两个局部量 $\tanh h_x$、$\tanh h_y$ 的乘积期望读出。若另留自旋间的直接局部键，给定辅助场后还须处理这部分局部耦合。其二，辅助模型保留平移、立方对称和全局自旋翻转。对坐标面与对角面，旧稿还证明了反射正性，即一侧观测量与自身镜像的乘积期望非负。这是重建幺正量子理论所用的正性条件。此前一次有限程截断虽保留铁磁性，却产生了负的反射型，正是改用完整格林函数尾的原因。[截断的反例](https://github.com/TheorySwampland/ising-model-cache/blob/a92e34a0acf63343db8cb62051646ca0ad3ea34a/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/pair-truncation-reflection.md) · [完整长尾的反射正性，第 3 节](https://github.com/TheorySwampland/ising-model-cache/blob/d9dd2eee910681a7718927fe10ebfd9f68554f35/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/reflection-positive-pair-family.md)

**本轮要争取的估计**是让作用跨过多个当前格距后，仍能控制一次调节对远处原自旋相关的影响。Phase 2 session 7 已把一种长尾模型与软自旋模型的临界逆温差控制到 $O(g^{-2})$，其中 $g$ 是把软自旋振幅压向一的硬度。两者较小的盒磁化率为 $o(g^2)$ 时，两模型的窗磁化方差之比趋于一；直接和最近邻模型比较时，已证的充分窗口是 $o(g)$。盒磁化率是从原点到盒内各点的两点函数之和。这项改进依赖远键随 $g$ 增大而迅速变弱。现在要保住的是**宽尾**区的磁响应用同一原格单位衡量时的精度。[Session 7 的耦合与临界温度，RP6–RP20](https://github.com/TheorySwampland/ising-model-cache/blob/d9dd2eee910681a7718927fe10ebfd9f68554f35/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/reflection-positive-pair-family.md) · [磁化率窗口，SW13–SW19](https://github.com/TheorySwampland/ising-model-cache/blob/a92e34a0acf63343db8cb62051646ca0ad3ea34a/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/susceptibility-adaptive-window.md) · [Session 8 的一致场比较，UP40](https://github.com/TheorySwampland/ising-model-cache/blob/50b67e305585cae5550b7b66f0e0ae0fdc65c13c/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/uniform-resolvent-projection.md)

### 2. 单指数乘积尾，用精确拼接对照第一方案

取 $K_q(x-y)=q^{\|x-y\|_1}$，其中 $\|x-y\|_1$ 是沿格边至少要走的步数，$q=e^{-1/\ell}$，$\ell$ 是以当前格距计的衰减长度。沿坐标面把盒子分开。若左右两点分别位于横向位置 $u,v$，离紧贴切面的那层各有 $i,j$ 步，则过面键权重分解为 $q^i\,q^{1+\|u-v\|_1}\,q^j$。因此，每列只通过朝向切面的加权磁化 $M=\sum_i q^i\sigma_i$ 与另一侧耦合。接起两段列，其加权磁化恰为 $M_1+q^{L_1}M_2$，其中 $L_1$ 是靠近切面的那段长度。[Hilgert 与 Mayer 的 Kac–Baker 转移算子](https://arxiv.org/abs/math/0111063) · [乘积核的傅里叶公式，LK12–LK13](https://github.com/TheorySwampland/ising-model/blob/838bf2522e1695c77efdb9f81b54dd37334822e6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/positive-lattice-covariance-boundary.md)

这给出一个数学对照。对同一组原自旋，试着用上式估计把列的**联合分布**换成简单边界权重时丢掉的磁相关，再与格林函数尾的误差界比较。如果能利用精确拼接使这个误差在重复消元后仍然可控，乘积尾就有理由升为主线。它对方向的分辨有一个具体限制。从原点到 $(2r,0,0)$ 和 $(r,r,0)$ 的格路步数都是 $2r$，这个核给两条直接键相同的强度。格林函数核对各条最近邻路径求和，能区分这两种几何。旧稿的乘积核混合也有满足坐标面反射正性、却在对角面失去该性质的协方差例子。需要对角面估计时，须核对所用自旋模型的反射正性。[Ising 3.3.2，LK9–LK14 及尺度振荡](https://github.com/TheorySwampland/ising-model/blob/838bf2522e1695c77efdb9f81b54dd37334822e6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/positive-lattice-covariance-boundary.md) · [Session 1，SC29–SC31](https://github.com/TheorySwampland/ising-model-cache/blob/a92e34a0acf63343db8cb62051646ca0ad3ea34a/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/signal-collapse-13.md) · [3.3.2，对角面检验](https://github.com/TheorySwampland/ising-model/blob/838bf2522e1695c77efdb9f81b54dd37334822e6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/positive-lattice-covariance-boundary.md)

### 3. 两个传播长度，只在误差来自不同距离时加入

若一条尾能控制近层的响应，却在更远的层上系统性地高估或低估原两点，先试两条不同长度的尾，以非负系数相加。主线相应地加入第二个不同质量的独立辅助场，两个场都只在本站与自旋耦合，镜面上的正性论证可以逐场沿用。乘积尾对照则为每列保留两个不同权重的磁化和。

增加一个长度的理由应来自余项的空间分布。若误差主要区分轴向和斜向、且两点的格路步数相同，增添乘积尾仍给它们相同的直接键强，应优先试格林函数尾。若剩余多体作用在按连通范围加权求和后已经足够小，Phase 2 session 6 给出了直接处理余项的方法。在局部铁磁键构成连通骨架、键强有正下界时，可以用两侧铁磁模型夹住自旋矩，直接估计余项。[弱偶相互作用的 FK 比较，WE1–WE6](https://github.com/TheorySwampland/ising-model-cache/blob/a92e34a0acf63343db8cb62051646ca0ad3ea34a/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/weak-even-fk-comparison.md)

## 首次尝试后的取舍

t11q 在相邻活动面之间加入沿横向指数衰减的铁磁键，并沿轴向隔层消元。它实际试到了第 2 项的一种平面构造。保留面内原键时，第二次消元确实接收第一次生成的完整权重和原磁源，归结为三张内部平面的条件配分和。弱尾时已有对端面构形和尾长一致的磁源截断误差。第三次要处理七张内部面，即使尾强为零，原来只禁止路径立即折返的计数上界也失去收缩。[两步推导及七面障碍](https://github.com/TheorySwampland/research-atlas-cache/blob/340bf0b65d9150ea151c67bee76d61d6c236fbb1/problem/0013-three-dimensional-ising-limit/attempt/20261208-fast-decaying-interaction/three-plane.md)

一条可以无限续用的构造把修改放在两枚原自旋的同一侧。第 $j$ 层可逐枚消去半宽约 $2^{j/8}$ 的方窗，窗到观察半空间的距离为 $M2^j$，$M$ 是预先选定的大常数。尾强在窗中心保持固定非零。从第 $J$ 层起，原轴两点的逐次对数改动绝对值之和至多为 $C2^{-J/8}$，常数 $C$ 与观察距离无关。这笔误差已经足够小。它之所以能被控制，正是因为方窗远离磁源，源之间的临界体相仍由原相互作用承担。该构造还失去了轴向反射和全格平移，只证明保留两张横向坐标格点面的反射正性。[背侧窗口及原磁误差，式（29）–（31）](https://github.com/TheorySwampland/research-atlas-cache/blob/340bf0b65d9150ea151c67bee76d61d6c236fbb1/problem/0013-three-dimensional-ising-limit/attempt/20261208-fast-decaying-interaction/one-sided-flow.md)

在体相中均匀调节，热偏移成为首要问题。若保留原温度和全部原键，在每对相邻平面上均匀叠加固定的正尾，首层即进入有序相。同一物理距离上的两点因而可以虚高，后续只加正键的累计对数误差至少为 $\log R-O(1)$，其中 $R$ 是最终原格距。补偿方案已能估计同列键带来的阈值移动，错列远键造成的总偏移和调温后原倍尺比的误差仍待控制。[均匀正尾的热漂移](https://github.com/TheorySwampland/research-atlas-cache/blob/340bf0b65d9150ea151c67bee76d61d6c236fbb1/problem/0013-three-dimensional-ising-limit/attempt/20261208-fast-decaying-interaction/thermal-drift.md) · [临界补偿与原距换算](https://github.com/TheorySwampland/research-atlas-cache/blob/340bf0b65d9150ea151c67bee76d61d6c236fbb1/problem/0013-three-dimensional-ising-limit/attempt/20261208-fast-decaying-interaction/compensation.md)

因此，背侧轨迹作为回传对照保留。下一次主试验仍选单质量格林函数尾，把调节放在两源之间的体相，同时削弱局部键或调温。先争取在不以目标倍尺比定参的条件下夹住热偏移，再在同一原格距上界定两点倍尺比的损失。若补偿后仍只能由原临界两点本身给出调后模型的下界，就还没有得到指数增益的来源。

## 第一轮怎样接上原模型

Ising 3.3.9 提供了精确起点。它在原临界格上周期性保留七分之一的格点，对其余自旋求和。所得作用含多体项，按作用范围加上指数权重后仍可和。原磁化也可以传给保留层。在线性尺度 $N$，用半径为 $O(\log N)$ 的局部观测量便能在原稿的候选纯幂归一下重建窗磁化。特别地，对任意正整数 $R$，原点、轴上距离 $7R$ 和 $14R$ 的点本来就在保留层里。它们给出一个可以直接比较的原自旋倍尺比。该保留层按自身的周期和几何使用，每一步需要的镜面须在具体构造上核对。[周期消元，PD34–PD44](https://github.com/TheorySwampland/ising-model/blob/d90ad0b5e398312870dc36ba1bd21c15818af628/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/periodic-decimation.md)

固定同一个自由边界盒，取 $r=7R$。以只保留局部铁磁键的作用作基准，先试第一项，再用第二项对照。尾长给定时，可用近距离两点和小窗磁化方差选局部键强与尾强，把 $G(2r)/G(r)$ 留作独立检验。为估计误差，令 $V$ 为精确保留层的对数权重减去候选作用的对数权重。给候选权重乘以 $e^{tV}$ 再归一化，$t=0$ 是候选模型，$t=1$ 是精确边缘模型。记 $O_r=\sigma_0\sigma_{r e_1}$，$G_t(r)$ 为该模型下 $O_r$ 的期望。两点为正时，倍尺比的对数误差等于

$$
\log\frac{G_1(2r)/G_1(r)}{G_0(2r)/G_0(r)}
=\int_0^1\left[
\frac{\operatorname{Cov}_t(O_{2r},V)}{G_t(2r)}
-\frac{\operatorname{Cov}_t(O_r,V)}{G_t(r)}
\right]\,dt .
$$

这里 $\operatorname{Cov}_t$ 是同一插值模型中的协方差。两个距离若仅受同一乘性振幅影响，该效应在左边消掉。**第一笔要算的是右边两项之差的单侧界。** 第二次粗粒化须从上一步实际调节后生成的边界权重和原磁源出发，再选当层合适的作用。只有同类不等式能接到这一层，才有依据讨论无界层数。

## 哪个结果足以推进主目标

在距离依次加倍时，原两点的倍尺比相乘，各步对数误差相加。纯幂指数 $3/2$ 对应倍尺比 $2^{-3/2}$。若在一列无界尺度上，近似轨迹相对这一端点的累计对数增益，扣掉调节和有限盒回传的损失后，仍至少是某个正常数乘倍尺次数，就能得到 $p_*<3/2$。固定振幅纯幂还需要控制倍尺区间内的形状、方向依赖以及跨尺度的振幅漂移。

裂点柱的旧结果解释了为何要用同一原观测量择优。让每个局部接缝分量最多连接三个端口时，消元后的接线确实容易分析，但中央轴两点至多为 $C(0.988)^n$，其中 $n$ 是原格间距，$C$ 与 $n$ 无关。这样就丢掉了要传递的临界长程相关。长尾方案的第一轮应直接估计远处原自旋的损失。[端点下的缝强窗口](https://github.com/TheorySwampland/ising-model-cache/blob/a92e34a0acf63343db8cb62051646ca0ad3ea34a/research/critical-3d-ising-two-point-renormalization/work/seam-scale.md) · [任意三端口缝的排除](https://github.com/TheorySwampland/ising-model-cache/blob/30dd5825a94eeac73c44252c4e086f690484ce83/research/critical-3d-ising-two-point-seam-scale/work/three-port-exclusion.md)

Atlas 的逐层调键和簇增长给出了在无界层数上跟踪原磁观测量的先例。对这次长尾尝试，应把同样的回传要求落实在原轴两点上。只要某个固定 $\epsilon>0$ 和一列整数距离 $r_j\to\infty$ 满足 $G(r_j)\ge r_j^{-3/2+\epsilon}$，就有 $p_*\le3/2-\epsilon$，开头引用的反泡图下界随即给出非高斯磁化场子列。[块磁化调键](https://github.com/TheorySwampland/research-atlas-cache/blob/8dfee44ee7a3a5994f0b6da055345c66673ccb4d/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/native-block-amplification.md) · [薄壳回传](https://github.com/TheorySwampland/research-atlas-cache/blob/8dfee44ee7a3a5994f0b6da055345c66673ccb4d/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/native-weak-core.md) · [原格四窗下界](https://github.com/TheorySwampland/research-atlas-cache/blob/0446c2bcb063f0971d60c70d51b8ff2c192dd7ee/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/four-point.md) · [逐层删键与方差回传](https://github.com/TheorySwampland/research-atlas-cache/blob/ea87e5894fdf92880b3734d9a4eeb98c83259b8d/problem/0013-three-dimensional-ising-limit/attempt/20261206-retained-cluster-growth/work/locality-review.md) · [远窗份额](https://github.com/TheorySwampland/research-atlas-cache/blob/ea87e5894fdf92880b3734d9a4eeb98c83259b8d/problem/0013-three-dimensional-ising-limit/attempt/20261206-retained-cluster-growth/work/overlap-window.md)
