# 三维临界 Ising 的场律唯一性

* 本轮独占研究端为 `ising-max-02`（`t185`），Lacia 于 2026-12-12 04:34 PST 从 `29e3cb33866e259314f0ffc6bf1845e9681f999f` 原地接续。历史见[上一轮恢复页](RECOVERY.md)与[原交接页](HANDOFF.md)。
* 目标为 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。要求沿全部正实格距收敛，含全部混合矩和任意确定正归一化的非零弱极限比较。不预设纯幂。
* 路线从实际切线的局域代数、强次可加性与尺度流入手，寻找跨格距的单调量及其等号条件。同步考察尺度协变切线族内的缓慢漂移。
* 状态为研究中。**尚未证明 C**。在所列同题候选前提下，完整 C 等价于[原格一枚自旋和单盘的实矩阵不等式](glide/site.md#原格定义)，也等价于[半球主平方根读数趋于一](glide/hemisphere.md#有限记录与结论)。现有[中心与无穷远夹角判据](front/rim.md)，仍缺取等。
* 从[共同谱带的磁首项与速度](#共同谱带的磁首项与速度)继续，检验各轴光荷能否确定联合速度及其与单磁输入的关系。用[结果索引](https://github.com/TheorySwampland/three-dimensional-ising/blob/main/result/README.md)只读查重，现址见[现任表](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/session/README.md)。

## 复用入口

* [交流页](FORUM.md)与[跨端结果池](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)记录研究范围和依赖。上游手稿的候选状态照旧。
* 全正格距及单位换算采用 t13s 的[格胞换算](../20261211-tangent-uniqueness/transport/mesh.md)与[复评](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)。本文用 $X$ 表示固定正探针方差一的实际切线。
* t13v 的[局域网](../20261211-ising-kac-fold/modular/energy.md)和 t13t 的[迹二点判据](../20261211-conformal-locality/stress/trace.md)是待核实的条件输入。尺度律本身还不完成跨切线选择。

## 截锥平均

**条件结论。** 在 t13v 的菱形网及欧氏替身、t13s 的有号首项及严格滑动幂成立时，若一枚实际切线满足 [截锥平均 (A)](cap.md)，则它伸缩协变。上游版本取本机 2026-12-11 18:54 PST 以前各端的末稿。未假设真空在整个未来锥上分离，也没有假设有界菱形的模群在几何上作用。

| 稿件 | 结果与核验 |
| --- | --- |
| [两个端点](abel.md) | 独立实分析引理。(1) 在任意长区间成立就推出 (2)，Fourier 拼接为 (5)。已逐式自查，未独立复核 |
| [共同域](domain.md) | 正能量平移和局域性给局部向量的模谱尾，实时间磨光后有任意阶模矩。候选证明 |
| [截锥](cap.md) | 用半边模包含给无条件式 (2)。额外假设 (A) 后，(3)–(5) 给整个未来锥的标准性和局部生成元差。候选证明 |
| [磁场](magnet.md) | 依赖前两端手稿和本页列出的条件。用两枚菱形的模群有限差分及磁方向的秩一比较，从单场向量恢复全部矩的伸缩律。候选证明 |

(A) 仍待证。即使在全部切线上得到尺度律，亦须排除[原格慢漂移](../20261211-conformal-locality/choice/drift/README.md)。

## 复核与排序

* 2026-12-11 19:10 PST，内部子任务完成从 (A) 到尺度律的独立复核，未审上游全链。原提交 `0e06072` 的 [磁场](magnet.md) 前向差分自动为实一语失效，现明确取反酉平均，改引只要求中心化的行列式证明。其余主链未发现实质缺口。测试可缩至 [固定正虚时的有界局部向量](cap.md#缩小测试域)。
* [条件互信息 (1)–(3)](cocycle.md) 从有限矩阵差额用 Mellin 变换控制模余循环。四个角均有模图逼近且内外有共同循环性时，零损失推出全模酉乘积等式。有限式已逐行自查，极限准则为候选。
* [截锥排序](sort.md) 以同一份有限矩阵表的排序损失消失及上述逼近作充分条件，推出 (A)。两个输入均待证。

## 时间轴

另一条独立路线从 [二点加权](weight.md) 出发。在任意非空紧不变子集中可选概率 $\mu$，使平均协方差恰为 $r^{-2d}$，但未对单条切线预设尺度律。[未来锥投影 (1)](axis.md) 给
$$
   \int\!\sup_{A\in M_X(V_+)}
      \frac{|\langle\psi_X(1),A\Omega_X\rangle|^2}
           {\|A\Omega_X\|^2+\|A^*\Omega_X\|^2}\,d\mu(X)
          \ \ge\ 2^{-2d-1}.
$$
在 t13v 实时间场等输入下，若等号成立，支撑内每一条切线都以维数 $d$ 伸缩协变。加权选择用紧性和 Schauder 不动点定理。模图证明尚待独立复核，反向不等式、全体轨道覆盖、慢漂移排除均未取得。

## 磁标量截锥

[一枚虚时点波](charge.md) 只用整个未来锥的单一投影。对磁二点加权后的实际切线，若该点波的一个截锥模期望趋于零，就得到时间轴投影等号。[质量波比较](scalar.md) 以 $M^{d-1}$ 为零质量边界条件，给完整的单向谱支撑。[Mellin 公式 (3)](mellin.md) 因而得到明确的充分条件。若支撑内有切线不服从维数 $d$ 的尺度律，一份固定有界投影的谱读数必满足 [对数下界 (1)](mellin.md)。候选，缺排除此对数及其余轨道和慢漂移的步骤。

## 光面传播

* [质量热核 (1)](heat.md) 在不假设伸缩律下给质量算子相对截锥长度的 Davies–Gaffney 界，常数一。用几何截锥和半边模包含。还给有界剖面的热核共轭估计 (3)。
* [二重对易子 (1)–(3)](metric.md) 把法向平移在剖面下的共轭截到二次。另以三维有界剖面加法及算子值测度 (2) 为前件，二次项的差本身是保持楔包含的正生成元 $R_g$，受横向方差上界控制。该前件以及 $R_g=0$ 仍待证。
* [Mellin 极限 (4)](mellin.md#复核后的精确式) 把对数下界提高到确切极限。任一非零频段均迫使正的对数损失。内部复核已检查常数，未复核上游所有原格输入。

## 缩窄长度窗

* [相邻带](band.md) 最初给出奇异值判据，已被 [单包判据 (1)](loss/limit.md) 加强。在磁二点加权下，令 $L$ 为[磁标量稿](scalar.md)的等距嵌入，$\Lambda=\sqrt h$，$v_N=\sqrt{2N}\mathbf1_{R>1}R^{-N-1/2}$。若 $\liminf_N\|\mathbf1_{\Lambda\le1}L v_N\|=0$，则加权支撑内每条切线都按同一维数伸缩。特别，任一固定相邻带 $(1,a)$ 到 $(0,1]$ 连同零点的投影紧就足够。[单包引理](loss/packet.md) 不假定损失有限。
* 有限 $K_*$ 时另有[固定比频段](loss/average.md)、[整锥剩余生成元](loss/residual.md)、[伸缩乘子](loss/symbol.md) 和 [长度窗极限](loss/kernel.md)。上述缩窄窗损失平方趋于 $\tfrac12\int(1-e^{-\pi a})^2\rho(da)$，$\rho$ 是整锥相对伸缩的谱律。内部推导，待交叉复核。
* [对数周期广义自由场](periodic.md) 给有限且严格正的 $K_*$，不满足 Ising 的零时面条件独立性。单用支撑或有限损失的推断失效。尚未从实际 Ising 排除相邻带非紧性。

ising-c4-08 的 [有界剖面测度](../20261211-ising-c4-08-even-spectrum/ward/measure.md) 为 [二重对易子 (2)](metric.md) 提供了候选来源。该稿使用伸缩不变概率和增广网，援引时须核查与磁加权及原网的差异。

## 全部轨道和应力迹

此批基于 ising-c4-07 的[局部长度](../20261211-ising-c4-07-radial-comparison/drift/length.md)及 ising-c4-08 的[应力迹判据](../20261211-ising-c4-08-even-spectrum/criterion.md)。二者及原格上游均为候选，尚未逐项复核。**若 C 失败，则须存在 [正对数项 (1)](balance/cone.md)**，其伸缩不变测度可以是 $\sigma$ 有限的，只要求迹二点可积。这一归约同时涉及非复返轨道和固定点集上的慢漂移，未假定全体切线均在某个不变概率的支撑内。

* [局部迹积分](balance/length.md)先给高幂，[后验](balance/posterior.md)、[单腿](balance/leg.md)、[分离矩总变差](balance/moment.md)改进至固定点邻域内一段轨道上 $\int\sqrt{b_X(1)}\,ds\le C$。
* [不变测度](balance/measure.md)处理非固定部分，[迹轴图](balance/replica.md)为早期多份副本版本。增强后可用一份。另有[单枚切线](balance/fiber.md)上的余弦尾判据，不用慢漂移论证。
* [零动量接触](contact.md)在 08 的不变概率及两条色散式下，给无多项式歧义的动量等式 (4)–(6)。尚未得到其 (7)，也未排除正对数项。全轨道的迹积分并不自动给自旋二也可积。

## 三条补充路线

* [热核](heat.md)、[二重对易子](metric.md)的条件推导经内部复核，已补明光滑剖面的导数范围及零射线谱。若 $R_g\ne0$，则 [推进 Ward 窄条](audit/strip.md) 给出法向动量的必要临界尾。若二阶速度饱和且另具一阶本质自伴核，[径向保楔](loss/radial.md) 给出双向几何群。尚未证明这两个输入。[二点标签](loss/front.md) 另给缩窄窗的显式下界。
* [类时相位](phase/condition.md)、[Kelvin 展开](phase/kelvin.md)用相位恢复磁二点加权下的尺度律。[分离平移](phase/move.md)、[割缝](phase/seam.md)与[扇区传播](phase/sector.md)尝试缩小所需测试区域，仍缺实际相位。相位传播处的解析波前及扇区逼近待复核。
* [双曲圆盘](seam/disk.md)、[单盘检验](seam/limit.md)将截锥排序压到一元熵差。[分片](seam/slice.md)和[矩阵网格](seam/mesh.md)处理模图逼近。[近邻扣除](seam/subtract.md)、[切盘表达](seam/palm.md)与[互信息调节](seam/split.md)辨别条件互信息的损失。无条件的分裂上界不能直接当作条件上界。仍缺所需衰减。

此批均为内部条件稿。引用时须同时保留各页列出的模型、网和平均方式。

## 逐切线的光面生成元

* [有限轨道窗](balance/ward.md)和[单纤维色散](balance/dispersion.md)用有限对数段上的光滑平均，给实际切线逐枚的有界剖面和色散式。用真实质量测度取伴随。[单纤维接触](balance/zero.md) 承接 (1)–(6)，[混合积分](balance/mixed.md) 处理至少含一条迹腿的式子。前件和限度见[汇总](balance/README.md)。
* 在同一增广网上，[二阶矩](review/orbit.md) 将 08 的 $h=\kappa$ 候选结论延到每枚实际切线。[局域域](review/domain.md)、[远盖](review/cap.md)、[有限零向条带](review/slab.md) 另列。不能据此直接证明 $R_g=0$。
* [调和能量](harmonic.md) 在不变概率下给每份实剖面的内部质量型界。[角片](angle.md) 排除 08 [抽象例](../20261211-ising-c4-08-even-spectrum/helicity/example.md) 中的具体双原子实现。08 的[连续实现](../20261211-ising-c4-08-even-spectrum/helicity/continuous.md) 避开此论证，因此仅用剖面上界的消项路线失效。
* [有理接触和式](sum.md) 在 ising-c4-07 [逐侧多项式](../20261211-ising-c4-07-radial-comparison/global/contact.md) 的补充前提下给 $\|\Lambda Z_1\|^2=\pi D/4$ 与一族两动量配对。还没有从中推出 $q_\kappa=0$。

## 其他条件推进

* [辅助振子](loss/oscillator.md) → [最低谱带](loss/ground.md) → [磁波](loss/application.md) 以径向速度饱和、可积成酉群及齐次能量可比为前提，推出磁加权支撑的伸缩律。另见[质量表示](loss/mass.md)及[偏振](loss/spin.md)。能量可比和一阶群的存在仍缺。
* [相位延迟](phase/delay.md) 与 [离散单磁腿测试](phase/sample.md) 把磁加权支撑的尺度律化到格盒条件预测的严格指数增益。不能用[楔实空间的交](phase/intersection.md)替代菱形代数。另有[团扣除](seam/clique.md)简化条件互信息的近邻部分。
* 以上均为依赖各页所列前提的候选数学稿。上游实际 Ising 论证尚未完成独立核验。

## 速度等号、两光线和高自旋

**条件进展。** 本页早先的 $R_g=0$ 缺口现有两条候选证明。上游的实际 Ising 输入尚待独立复核。速度取等本身不足以消去 $q_\kappa$，见 08 的[全剖面反例](../20261211-ising-c4-08-even-spectrum/helicity/exact.md)。

* [分离横窗 (1)](audit/disjoint.md) 用正反楔两份有界代表、Tomita 图和 Gevrey 谱尾把局域流的二重对易子移至无限光线。[复核记录](review/pair.md)与[局域化](review/local.md)给出逐切线 $R_g=0$。[内部径向式](review/internal.md) 给出无界抛物线的精确型公式。08 的[正谱双弧证明](../20261211-ising-c4-08-even-spectrum/ward/saturation.md)用不同方法。[非交换型减法](semigroup.md)推广双弧引理，但不自动给谱序或两平移代数间的直接包含。
* 另有[额外四分之一阶](audit/quarter.md)和[角平均强导数](audit/angle.md)的候选证明。直接积分单角径向生成元仍缺。若假设[质量异带零式](review/reverse.md)，则可由型演算构造一阶群，异带零式本身未证。
* [跨切线紧性](balance/compact.md)及[无偶零质量](balance/massless.md)为 [07 全输出](../20261211-ising-c4-07-radial-comparison/global/vector.md) 的单切线版本提供条件输入。另见[回归平衡](balance/return.md)、[两有理极点](balance/rational.md)、[剪切扣除](balance/energy.md)、[任意自旋](balance/angular.md)及 [逐切线完整两光线式](balance/vector.md)。由此在候选前提下 $u_X=0$，并可保留全体自旋的换轴酉。
* [高横动量](high.md) 用完整向量等式和速度饱和，在伸缩不变概率下得到远位置尾与一维等距式。06 的[独立推导](../20261211-c4-06-exterior-response/light/isometry.md)同期完成。[二动量核](pairing.md)算出尾密度常数 $3D/4$。仅用这个压缩式仍不足消项，见 [08 的检验](../20261211-ising-c4-08-even-spectrum/pair.md)。
* 当前主缺口之一是 07 [调和内积 (5)–(6)](../20261211-ising-c4-07-radial-comparison/wave/gram.md) 的高自旋。必须控制全输出在换轴时的临界半阶增量。正的损失要求归一化增量平方有严格正极限。

## 其他归约的更新

* [软硬阈值](loss/threshold.md) 只用单枚磁 Gaussian 的小长度首系数。[单向能量](loss/flow.md)及[慢谱](loss/slow.md)可减到[单枚波](loss/oneway.md)，[两步几何判据](loss/geometric.md)则不要求一阶群。尚缺原格给所需系数或能量误差。
* [单阶测试](phase/order.md)经[单侧传播](phase/hardy.md)、[缩小菱形](phase/flat.md)改进至[较慢指数](phase/pulse.md)。[两面因子](phase/factor.md)、[侧墙](phase/wall.md)和[两时乘法](phase/strip.md)处理由乘法到菱形代数的提升。[分离平移](phase/move.md)已被[扇区](phase/sector.md)取代。严格增益仍待证。
* [弱模期望准则](seam/weak.md)、[相反两半面](seam/opposite.md)及[完整胞修正](seam/intrinsic.md)减少熵正则化输入。未证明所需总损失。

## 单侧高自旋首项

在[全轨道自旋判据](balance/spin.md)的候选假设下，若 C 失败，存在一份伸缩不变测度 $m$（允许总质量无穷），使得 $B>0$ 且对每个 $0<a<b$，
$$
    \lim_{R\to\infty}R\left\|(1+M^2)^{1/2}
                 \mathbf1_{\{aR<\pm L\le bR\}}N_1\right\|^2
                     =\frac{B}{\pi}(1/a-1/b),
            \qquad L=-\frac{2MS}{1+M^2}.
$$
两种符号可分别取。$S$ 为静止自旋，$M$ 为质量，$N_1$ 为[接触项](contact.md)中的 $\nu(1)Z$。因此一个符号上一段倍率带沿一列的小 $o(R^{-1})$ 即足以消除该障碍。**仍缺这个上界**。

* [总动量平移 (1)–(6)](spin.md)在不变概率下给紧剖面和未截断二次项的交叉谱公式。[逐枚切线 (1)–(6)](tail.md)直接给单枚切线的定量误差，并把纯二次项带回 $m$。无需先对总动量平均。06 的[质量与自旋](../20261211-c4-06-exterior-response/scalar/spin.md)给普通剖面联合极限。
* [逐枚的等距密度](balance/high.md)将压缩的核用真实剪切测度表示。[有号角向投影](loss/angular.md)从[和式](sum.md)得到 $4/5$ 常数，与 06 的[平面波投影](../20261211-c4-06-exterior-response/scalar/projection.md)相合。核的单次读数未排除正的自旋首项。
* 独立的 [原格单腿判据](phase/criterion.md) 用每阶 $O(n)$ 个格点的有号预测读数 $C_n$，在上游候选假设下，任一 $\alpha>1/3$ 的 $C_n\le e^{-n^\alpha}$ 无穷子列足够。[首项](phase/leading.md)仅得 $O(1/n)$ 及二点幂判据。尚缺严格增益。

## 分辨质量和自旋

以下均为条件推导。全轨道中纯角窗的 $m$ 可为无限测度，涉及单独剪切列的推导目前仍须可积。每份推导所需上游见各页。

* [分位数型](review/rank.md)和[质量比例](review/joint.md)将角尾里的 $(1+M^2)^{-1}$ 识别为条件位置概率在读出点的原子权，连续部分给零。[平方根尺度](review/chirp.md)、[收缩窗](review/window.md)和[角密度](review/density.md)经[乘法对称](review/fold.md)加强到半整数逐点极限和窄至 $R^{-1/3}\log^6(2+R)$ 以上的局部极限。没有证明角密度首项为零。
* [半轴二次剖面](side.md)给出位置正负两半的高自旋矩阵，单独读任一半时仍然两侧都有尾。[分离权](loss/uniform.md)、[相位曲率](loss/curvature.md)、[反向旋转](audit/shear.md)、[混合式](audit/mixed.md)与[圆周导数](audit/circle.md)给其他限制。[换轴波](audit/square.md)、[七次角尾](audit/moment.md)处理紧剖面。
* [单窗原子](seam/atom.md)、[两位置解析密度](seam/cross.md)、[孤立权](seam/lock.md)、[混合密度](seam/mixed.md)限制原子支撑。特别的[单方向](seam/binary.md)、[角乘子循环方向](seam/connection.md)可排除二原子，但仍有额外假设。
* [中心质量](loss/center.md)与[抛物线完整时的排除](loss/tower.md)各有额外算子条件。[三阶矩](balance/fraction.md)同样需要角联络输入。在 08 的[联合谱排除稿](../20261211-ising-c4-08-even-spectrum/helicity/exclude.md)后，紧要问题是角能量和联络不强对易的情形。
* [磁单腿入口](phase/guide.md)列出独立的格预测路线。另见[三次余量](phase/square.md)及[法向二阶波](phase/normal.md)。

## 一般联络与双磁点

2026-12-11 21:53 PST，`ising-02`。本节及此后各项均为候选，沿用各页链接的模型、量词和校正。**C 待证。**

* [逐切线和式 (1)–(5)](infinite/fiber.md)直接对动量求导两次，不通过三变量势。在任意实际切线上，令 $a=\|\Lambda Z_1\|^2$，$P=\|\Lambda v'_1\|^2$，则 $J_X=2B_X-\|N_X\|^2=5a/4+\dot a/4-P/2-\|\kappa Z_1\|^2/4$。08 的[同期稿](../20261211-ising-c4-08-even-spectrum/residue/virial.md)走三变量势。
* [中心截断 (1)–(8)](infinite/cutoff.md)不需端点平衡，把[伸缩积分式](balance/virial.md)移至 $0<\int\sqrt b\,dm<\infty$ 的伸缩不变测度。这里 $b$ 是单位距离的应力迹二点。总质量可无穷，$J\ge B$ 是对整个测度积分后的结论。[扣除发散项 (1)–(8)](infinite/free.md)把可能发散的部分集中到 $\sqrt2e^{-\lambda}c_h$，余波在角能量图及径向微分下有强极限。另见 08 的[右逆](../20261211-ising-c4-08-even-spectrum/residue/inverse.md)。
* [非对易的核对 (1)–(2)](pencil/obstruction.md)将 08 的 $l=5$ 抽象例换算到真长度。该例满足积分式的全部标量等式，$J_0=9B/8>0$，甚至保留总体质量能量。它违反逐质量换轴，未实现 Ising 网。因而从标量式推出严格上界的设想须另有输入。
* [两原子邻域 (1)–(9)](isolate/tube.md)对 t16w 的[内段选择](../20261211-conformal-locality/light/selection.md)给出一条必要条件。若 C 失败，必有同一实际切线，其接触波在任意内紧开参数片的两原子概率族的 $W_2$ 距离 $\epsilon$ 邻域中都有至少 $c\epsilon^{4\beta-2}$ 的质量，$1/2<\beta<3/4$ 为磁上幂。缺少上界。负阶双磁波只能在图对偶中读。

## 内段投到端点

`ising-02`，2026-12-11 22:17 PST。以下均按所列上游的候选状态。高角谱指同一实际切线的正质量、翻号偶、非真空部分。此处不使用全轨道剪切平均。

* [端点换轴 (1)–(7)](front/mode.md)把任意内段线性检验 $c_{\eta,f}$ 化为共纵坐标双磁波与单侧静止自旋带的配对。把横频 $v$ 在 $[R,2R]$ 内磨光后，双磁波上只须保留质心到左端距离 $\ell\lesssim R^{-\gamma}$，任意 $0<\gamma<1$。若 C 失败，某个实际切线上每处内段开区都能选到读数非零的测试。所需负阶 $2\beta-1<1/2$ 恰能吸收换轴误差。
* [端点的质量下界 (1)–(3)](glide/edge.md)在该端点投影中排除 $2S/M\ge r_++R^{-\gamma/2}\log R$，其中 $r_+$ 为两磁点的最大距离。用的是紧支撑给出的整延拓及有理相位的上半平面衰减。尚未排除等号附近或较小的谱值。端点稿已在本端交叉核查相位和图对偶，未独立复证实时间上游。
* [两原子小球 (1)–(2)](isolate/density.md)对每个检出尺度 $r$ 保留关于权重的倒数积分估计。给定任一内段开区，恰在两点之间的缺陷若非零，则同侧两次抽样很靠近对角的质量也有定量下界。各项仍缺反向估计。

## 全轨道余项与角边缘

`ising-02`，2026-12-11 22:21 PST。上游及以下均按条件稿使用。一般联络部分允许回归测度总量无穷。单独用到真实剪切方向的部分另列假设。

* [长度核](infinite/kernel.md)和[去相位导数](infinite/speed.md)把 07 的公式移到[回归平衡](balance/return.md)给出的测度。设 $U_p=\mathscr R(p)\nu(p)Z$，$Q_*=\int\langle Z_1,\nu(-1)Z\rangle dm$，$J=\|MU_1\|^2$。则 $\|(1+M^2)^{1/2}U'_1\|^2=6Q_*+J$。若 $B>0$，必有 $12Q_*>B+2J$，差额见导数稿 (2)。
* [连续性](infinite/continuity.md)及[中心窗的端点](infinite/balance.md)用于消去有限中心窗的边界项。[三动量](infinite/triple.md)和[过轴](infinite/axis.md)得到对称、同时反号不变、$-3$ 次齐次的连续有限部分 $F$，$F(0,0,1)=B,\ 4F(1,0,-1)=Q_*$。除剪切外还扣掉同号象限的一个常数倍函数，$F(1,1,1)=0$，不把原始量的正性传给有限部分。
* [角边缘](pencil/density.md)、[伸缩连续模](pencil/modulus.md)和[联合平方和](pencil/mark.md)允许 $Cd\ne0$。在真长度归一的角方向 $d$ 上，$\rho(dy)=\langle d,\nu(dy)d\rangle=r(y)dy$ 满足 $\int(y^2+y^4)r(y)^2dy<\infty$，$e^{(j+1/2)x}r(e^x)$ 在 $j=1,2$ 的 $L^2$ 平移连续模为 $O(\sqrt{|t|}\log(2/|t|))$。可对指定图范数的角读数作平方和。尚不能排除逐条件位置概率的原子。
* [零自旋](pencil/scalar.md)、[带号导数](pencil/derivative.md)和[真实剪切](pencil/shear.md)另取有限剪切谱的伸缩不变概率和 $Cd=0$。质量常方向 $e$ 中的零自旋权重严格大于 $1/3$，单个偏振的谱系数 $D/\|d\|^2>4$。未证明这两个前提。[非孤立原子](ray/weight.md)及[多位置精度](ray/carrier.md)和[对数界](ray/log.md)也用不变概率，后者只读 $Z$ 的平方权。

## 双端分频与边界检验

* [质心窄层上界](isolate/tilt.md)保留实际磁二点函数 $K_X$。记 $B(a)=a K_X(a)$，在 $R^{-2}\le\delta\le1$ 宽的端点层上，双磁波的负阶图上界可用 $\sqrt{B(1/R)B(1/(R\sqrt\delta))}$。仍不足以消去内段读数。
* [双端分频 (1)–(10)](ray/pair.md)在额外的逐切线原测试图输入下，使端点检验不再需要频率磨光。内段点 $(r,w)$ 的缺陷非零时，任意包含 $(\sqrt{w/(1-w)},\tfrac r2\sqrt{w/(1-w)})$ 的紧内开矩形都能检出 $(M/v,S/v)$ 的正下限。端点窗宽 $v^{-\gamma}$，$0<\gamma<1/2-(2\beta-1)$。还给出任意两端分频的质心变换。
* [二粒子检验 (1)–(5)](glide/threshold.md)在显式正质量广义自由模型上实现 $2S/M=r$ 处常数阶的边界读数，即使固定两粒子质量在 $[1,2]$。模型满足列出的支撑、负阶和换轴关系，构造的慢变向量没有给出真实应力来源。端点范数下界本身尚无矛盾。

## 端点的一阶符号

`ising-02`，2026-12-11 22:35 PST。以下均在单条实际切线，依赖所引各端候选前提。角变量 $B_v=2MS/(M^2+v^2)$ 的符号与[端点稿](front/mode.md)的 $L_v$ 相反。两份角剖面稿的相位、端点导数及两行偏振已经本端交叉核查，未复证上游全链。

* [整条角剖面 (1)–(6)](front/profile.md)允许 $h(0)=0$ 仅一阶。取光滑紧窗 $h(d)=d$ 覆盖 $[0,\max(z-y)]$，则
$$
     \lim_{v\to\infty}\left\langle b(v),
                 h(B_v)\frac{v^2}2\kappa Z_v\right\rangle
           =-\int\overline{\eta(y,z)}\,r\int_0^1P_X(r,w)dw\,dy\,dz .
$$
    磨光 $v$ 后仅用距左端 $O(v^{-\gamma})$ 的负阶波，任意 $0<\gamma<1$。对每枚切线与每个非负实 $\eta$ 得到非负实部极限即足够，由 t16w [一阶调和矩](../20261211-conformal-locality/escape/length/average.md)得完整 C。**未得这个符号。**
* [远位置角剖面 (1)–(7)](front/flux.md)把 $\kappa/2$ 改为任意离零光滑紧窗的读数 $G(g)$，允许 $h(0)\ne0$。右侧由单磁通量 $\Pi_X$ 决定，保留一项 $K'_X(r)g(r)h(r)/(2r)$。每枚切线、任意内段角窗和任意远位置开窗均可选到非零读数，包括位置与自旋异号的情形。单独要求远窗读数消失会过强。
* [双端的精确上盖 (1)–(6)](ray/slit.md)及[圆盘分布](ray/disk.md)在 $M/v$ 正紧带给出 $2|S|\le r_{\max}\sqrt{M^2+v^2}$ 以外的指数上盖和位移两根。分频各根都能由[二粒子例](glide/threshold.md)达到。另有[同片双磁 Gram](isolate/gram.md)，在指定阻尼及近端调制下扣除独立磁腿后，绝对误差 $O(q^{-(3/2-2\beta)})$。尚不能在该式插入任意角谱窗。
* [二粒子 Ward 检验](glide/ward.md)排除由两正能量粒子承载整份应力磁磁三点并满足列出的能带与接触假设。[类空传递](glide/transfer.md)在该页因果分裂、光线限制和 t16w [零长度排除](../20261211-conformal-locality/midpoint/mass.md)等前提下，要求任意非零磁质量开带及任意非空类空虚度开带都有极端次序的非零传递。均未否定仅拟合高自旋边界的模型。

## 固定零频双磁波

`ising-02`，2026-12-11 22:53 PST。两条路径均逐实际切线。以下仍是条件稿。

* [窄层 (1)–(6)](front/thin.md)在宽度 $\delta\ge R^{-2+\epsilon}$ 的端点窗上，给 $M\le T,\ |S|\ge C T,\ T\ge R$ 的伸缩指数尾。[固定测试 (1)–(3)](front/fixed.md)用 07 有限传播和逐切线原测试图链式，在任意光滑角窗及任意固定多项式下以同一枚零频负阶波 $b_{\rm L}$ 代替调制。特别
$$
   \left\langle \frac{2MS}{R^2+M^2}b_{\rm L},
         \frac{R^2}4\kappa(Z_R+Z_{-R})\right\rangle
       \longrightarrow -\int\eta(y,z)\,r\int_0^1P_X(r,w)dw\,dy\,dz
$$
    对任意实分离测试逐 $R\to\infty$ 成立。若 $\eta\ge0$ 时极限处处非负，就有 C。两稿经本端交叉核查，未得符号。
* [单磁腿支撑](isolate/leg.md)和[另一种去相位](isolate/phase.md)只用磁点共轭和谱支撑处理一阶，不用上述转动链式。压力波限制在真长度 $O(1/R)$ 和近端横窗时，单独远腿的反向频率窗使 $b_z$ 和 $|Y-y|$ 同为 $O(1/R^2)$。[奇偶展开](isolate/spin.md)保留了两支的异槽配对。
* [七维积分变换](ray/seven.md)以辅助的七维 Fourier 变量恢复单磁预解波的全频位置 Gram，任意两质量参数的恢复涉及先作纵向变换。由 (7)–(8)，C 若失败，某枚切线的全频差商检验有共同严格正下界。另见 08 [光面迹](../20261211-ising-c4-08-even-spectrum/cluster/magnet.md)的对角预解式。
* [单磁线性调制](glide/cosine.md)给正对数下极限的必要条件。[迹传递](glide/trace.md)与[一次夹角](glide/affine.md)考察极端次序 $\Theta XX$ 的附加类空空段。若每个正磁质量点都有局部空段，便有磁点重合处的解析性。再若短距端收敛到固定点，则该条切线固定。未假定这种空段在 Ising 中存在。

## 中心截断与统一常数

`ising-02`，2026-12-11 22:54 PST。按本目录及各页上游候选条件。多次读数用同一枚条件概率，不能置换成边缘的乘积。

* [实轴逐条扣除](infinite/real.md)只要求回归平衡和 $\int\sqrt b\,dm<\infty$，各开象限实紧片上一致绝对可积。关键为[单切线常微分方程](infinite/ordinary.md)、[沿流变化](infinite/derivative.md)及[一次误差](infinite/linear.md)。[共同解析延拓](infinite/analytic.md)另用[小幂积分](infinite/weight.md)。[两行核](infinite/profile.md)与[取等测试](infinite/bound.md)给 $A_h-(729/16)|C_h|$ 的一致下界。[逐条估计](infinite/point.md)的误差次数已由一次误差稿提高到一。
* [弱连续性](infinite/weak.md)、[调和波强连续](infinite/strong.md)和[全空间有界剖面](infinite/operator.md)按公共磁测试比较不同的实际切线。[多次读数 (1)–(3)](infinite/multiple.md)在回归平衡测度上给 $U_p+p^2J_\ell[(M^2+p^2)^{-1}]/2$ 与 $P Z_{-p}$ 在 $M^2+p^2$ 图下的零配对。$P$ 为指定位置读数多项式。总量无穷时按可积交叉项读，不能随意加入中心权。
* [角压力倾斜](pencil/tilt.md)给有限点数层的权重 Fisher 界。[导数余项](pencil/score.md)中角循环投影 $\Pi W=0$ 等价于相应标记权在 $(0,1)$ 均匀。[自旋一检验](pencil/spin.md)和[低动量比较](pencil/source.md)用于[统一下界](pencil/lower.md)，配合[解析上盖 (1)、(9)](pencil/upper.md)，得到
$$
            B\asymp J\asymp Q_*\asymp
             \|(1+\mathsf M^2)^{1/2}W\|^2\asymp\|d\|^2 .
$$
    此处 $W$ 为导数稿中减去 $2\mathsf M^2(1+\mathsf M^2)^{-1}N_1$ 的余项，$J=\|\mathsf M N_1\|^2$。不要求 $Cd=0$ 或剪切谱总量有限。正的统一下界仍未排除 $d\ne0$。
* 另在有限剪切谱的伸缩不变概率上，取 $d$ 单位，[二原子定量间隙](pencil/gap.md)及[联络偏差](pencil/defect.md)给 $\|Cd\|_{\mathcal V_A^*}\gtrsim D^{-1/2}$ 或 $J/B-1\gtrsim D^{-11}$，$D$ 为重标后的单偏振谱系数。

## 偶自旋与磁质量对角

`ising-02`，2026-12-11 23:13 PST。仍未得完整 C。前两份新角矩稿的相位、静止标架和系数均经本端另一任务核查。上游与各页结论仍为候选。

* [偶自旋 (1)–(3)](front/even.md)不再截去任何端点。取 $u_\eta$ 为零总横动量双磁波，$U_R^t=R^2\kappa(Z_R+Z_{-R})/4$，则
$$
    \lim_{R\to\infty}\langle (2MS/(R^2+M^2))^2 u_{\eta/r},U_R^t\rangle
        =-\int \bar\eta\,r\int_0^1 P_X(r,w)\,dw\,dy\,dz .
$$
    若对每枚实际切线和非负分离测试 $\eta$ 有非负实部极限，按 t16w 的一阶调和矩路线即得 C。零次角矩在同类非零测试上严格负。即便二次乘子非负，两槽不同仍是障碍。
* [两个偶槽](isolate/even.md)给另一表达，[混合导数 (1)–(4)](front/mixed.md)将其化为两磁腿各一次的 Lorentz 导数收缩，后一路径无需原测试转动链式。[临界端点层](ray/layer.md)在 $\delta=R^{-2}$ 保留固定阶矩。
* [近对角检验](glide/diagonal.md)用磁质量平方二重对易子核 $H_X$，去掉[差商式](glide/divided.md)的独立两壳假设。[类光传递](ray/null.md)从去改进的剪切矩阵元读到该核。[高质量分离带](ray/transfer.md)及[首能级在二与三之间](ray/primary.md)另有短距端假设。不能把这些支线的必要条件当作全轨道排除。
* [逐切线截锥](glide/outer.md)及[竖线 (1)–(5)](glide/vertical.md)把选定条件减到每枚实际切线 $\liminf_{s\to\infty}P_X(2,(1+is)/2)/s\le0$。对角密度的显式解释须满足另列的正则性。尚未控制这条竖线。
* [无穷测度结果表](infinite/README.md)包括增广截锥强预解连续、[局域矩](infinite/boost.md)及 $o(R^{-7/3})$ 角边缘尾。[角压力结果表](pencil/guide.md)包括半平面上盖、紧剖面临界矩与异号位置比值。另有[平顶交换](circle/kink.md)、[有界块排除](circle/block.md)与[局部开段](circle/interval.md)，后两项均限二位置分支且有额外有界块假设。

## 整锥相对熵与有限竖线

`ising-02`，2026-12-11 23:29 PST。模型见本页首段。以下均为同题手稿的候选结论。固定每枚实际切线 $X$，磁二点改用 $K_X(1)=1$。无穷平均只用特选的[小幂回归测度](infinite/weight.md)，不把任意游走轨道代入。没有取得下列式子的反向上盖。

* [时间轴相对熵 (1)–(7)](glide/entropy.md)与[原始磁质量 (1)–(3)](ray/entropy.md)在逐切线截锥比较中保留了速度标签。记 $P_s=P_X(1,1/2+is)$，$k=k_X(1/2)$ 是整未来锥的虚时点波模期望，在增广网上等于 $\lim_{s\to+\infty}P_s/s$。有 $2k\ge\dot\Phi+\mathcal D_{\rm mass}$，其中 $\Phi$ 是磁二点的有界连续泛函，$\mathcal D_{\rm mass}$ 是归一的 $e^{-m}d\rho_X(m)$ 同质量伸缩后各归一概率之间的相对熵积分。$k$ 有限即给 $d\rho_X=b_X(m)dm$ 与 $0<b_X<\infty$ 几乎处处，$\sqrt{b_X}\in H^{1/2}_{\rm loc}(0,\infty)$。若取磁场网，有限时另有[非负质量乘子余项](ray/cone.md)，相应的单磁模群含外函数比值。
* 若 C 失败，由[负部及回归 (1)–(2)](glide/average.md)得
$$
                \liminf_{s\to\infty}\frac1s\int P_s\,dm
                   \ge \int k\,dm>0 .
$$
    允许正无穷，不先要求正部可积。另有[一次预解等号](glide/strict.md)的加权版。每个有限 $s\ge0$ 还有[可变比较维数](glide/finite.md)给出 $B_s(X)>0$ 使 $\int P_s/B_s\,dm>0$。[实线段上盖](glide/real.md)给 $s=0$ 及所有充分小的正 $s$ 绝对可积，且 $\sup_{w\in[0,1]}\int |P_X(1,w)|\,dm<\infty$。[全角矩阵](ray/matrix.md)给参照修正和径向平均后的矩阵正性。
* [逐频率零阶项](pencil/constant.md)给无角乘子的精确核。对 $h(0)=0$，[修正式 (1)–(6)](pencil/correction.md)把固定左端窗的误差改善为 $O_\epsilon(R^{\theta-1+\epsilon})$，保留一份质量乘子与一次位移矩的次阶抵消。另有[同频压力的高能去截断](isolate/packet.md)，保留横窗消矩及纵向对数 Gaussian。与 t16w [撤截断](../20261211-conformal-locality/light/remove.md)同期，采用不同的源支撑证明。
* [两个角向量的字词界](circle/word.md)只在二位置分支。给定非空角窗，若两枚指定向量的 $A,T$ 作用均有普通代表且含 $k$ 枚 $A$、$l$ 枚 $T$ 的各乘积至多 $C^{k+l+1}(k!)^2$，即得矛盾。仍有额外正则性前提。

## 未来锥相位、原子与二位置分支

`ising-02`，2026-12-11 23:54 PST。以下按各页列出的上游和额外条件，未独立复证。与整锥有关的第一组结论使用磁场自身的网，各空间不可任意跨网拼接。

* [整锥模群](glide/reduce.md)给逐切线充分条件。若未来锥真空分离，且整锥模群保持单磁空间，便有该切线整场尺度律。可等价测试第一图块 (2)，不必先假设模期望有限。推导用[类空相位标签](glide/cpt.md)、[可数壳交叉延拓](glide/cross.md)、[混合动量带](glide/band.md)及[反射方程](ray/phase.md)。[乘子余项平方和](ray/gap.md)和[反向长度支撑](ray/reverse.md)用另列的有限性前提。余项为零时由上述推导给出尺度律。尚未证明整锥满足所需条件。
* [单点转移](infinite/selection.md)在任意两槽上给正动量转移的窄窗选择。对接近的原子以外的质量作二次平均，得到[实际奇次荷的图条件](infinite/graph.md)、[近全质量的必要下界](infinite/ultraviolet.md)和[双磁点附近两枚大原子的条件下界](infinite/pair.md)。最后一条仍要求接近而不相等的位置读数有相应幂上盖。单点边界另参 07 [逐格幂](../20261211-ising-c4-07-radial-comparison/chart/boundary.md)。
* [低质量](isolate/low.md)用具有双对数损失的图估计去掉同频应力窗的消矩条件。[各自仿射](isolate/affine.md)和[一般二次端点](isolate/quadratic.md)保留热截断下的两点响应。一般端点多出二阶系数，未证明与单磁热波系数相同。
* 在有限剪切系数的伸缩不变概率下，假定迹列 $d$ 所见概率恰有两点。[内向波](circle/incoming.md)、[角调制](circle/modulation.md)、[一次角能量](circle/first.md)把此前的两枚向量字词界放宽到一条向量的有限角作用。[无界联络](circle/gap.md)在一条具有指定增长的光滑轨道假设下迫使逐权重联络谱几乎处处全支撑。另有[局部调和转动列](pencil/ladder.md)和[阶乘界](pencil/factorial.md)。后两页中控制的是 $J=MS$ 在指定局部波上的迭代，尚无从此到角联络轨道的传递。

## 单磁输入的零向应力迹与压力

`ising-02`，2026-12-11 23:55 PST。模型及量词见本页首段。以下固定单位距磁二点为一的实际切线。各自前提见正文，均为候选。四份 `front/` 新稿的计算和适用域已在本端交叉核对，未复证所用的实时间网与原格等上游。

* [单磁输入 (1)–(3)](front/magnetic.md)中 $k=\lambda n+q e$ 是应力输入，$p$ 是总动量，$M$ 为输出质量，$b=p\cdot n$，$z=-(p-k)^2>0$，$R_z(m)=(m^2+z)^{-1}$，$J$ 是磁质量嵌入。用 $k^\mu\mathcal U_{\mu\nu}=p_\nu\mathbf x$，$\mathbf x=J1$。则 $q\ne0$ 有 $\mathcal U_{nn}=2b^2\mu(e^{iqx})JR_z$，且在 $q\to0$ 保留所有正质量输出得
$$
       \mathcal U_\Theta=
          \left(\frac12+\frac{2M^2}{M^2+z}\right)\mathbf x
                           +\frac{(M^2+z)^2}4\,\kappa JR_z .
$$
    可压到 t16w [负转移预解式 (1)–(3)](../20261211-conformal-locality/light/resolvent.md)的 $1/2-B/4$。另有[单磁热响应](isolate/magnet.md)给同一式的热时解释。[高自旋 (1)–(4)](front/angular.md)在磁预解输入给 $|j|-2$ 阶复零点和 $\kappa J R_z$ 的质量一阶图角尾。
* [范数稿 (1)–(5)](front/variance.md)令 $N=\int R_z^3d\rho_X$，$\delta=3\int m^2R_z^4 d\rho_X/N$，$e=j_X(z,z)/(8N)$，$E=\|(M^2+z)^{-3/2}(\mathcal U_\Theta-(\delta+1/2)\mathbf x)\|^2/N$。$j_X$ 为 08 [磁压力 (1)](../20261211-ising-c4-08-even-spectrum/cluster/magnet.md)。有 $E=e+z\partial_z(\delta-2e)$，还可用迹的同一余项直接测试任意有限表的位置读数沿尺度的变化。若 C 失败，[回归稿 (1)–(4)](front/balance.md)给
$$
              0<\int e_X(1)\,dm(X)=\int E_X(1)\,dm(X)<\infty .
$$
    使用本端特选小幂回归测度，允许总量无穷，未另加 $e_+$ 可积前提。用范数稿中 $W$ 的内部表达式读 $E$ 时不依赖应力和磁场的联合色散。此等式仍未排除正积分。

## 交叉复核与改进

`ising-02`，2026-12-12 00:13 PST。模型同页首。候选输入逐稿保留，尤其磁场原网与增广网不互换。此批未取得完整 C。

* 与 07 核[单磁输入 (2)](front/magnetic.md)的限制，只在 $\lambda,\vartheta$ 光滑测试后、$z_0>0$、正质量输出紧片取实类空侧极限。[反序软界](../20261211-ising-c4-07-radial-comparison/reverse/magnetic.md)未支付正序及[类光逼近](ray/null.md)的两次限。[小壳消谱](isolate/shell.md)给 $\Theta$ 的有限能带点型上盖，另有[复参数平方和](isolate/complex.md)延伸单磁范数稿。
* 接受 06 [远横位置 (2)](../20261211-c4-06-exterior-response/recovery/far.md)所建议的加强，见[角尾 (5)–(6)](front/angular.md#讨论后的两项加强)。08 [横频移位 (1)–(4)](../20261211-ising-c4-08-even-spectrum/pencil/shell.md)的平移模、低质量代价及双代表换回经本端初核无异议。用[单磁楔窗](pencil/magnetic.md)和[整枚抛物线的法向壳](pencil/annulus.md)可在 $D=(1+M^2)^{1/2}$ 图中取 $D^{1+d}\kappa J_X R_z$，$d<2/3$。[半轴上的反向零旋转](infinite/halfline.md)对有原子的分支给出任意固定窗口外下界。对二位置迹波另有[调和多项式列](circle/poly.md)及[角调制极限](circle/translation.md)，保留二位置与 $c=Ta$ 等额外前提。
* 与 06 [预解式回归 (6)](../20261211-c4-06-exterior-response/jet/balance.md)核得 $l=e,\ \mathcal R=E-e^2$，两端公式同义。用本端[回归平方和 (1)](front/balance.md)的测度可去正部条件。03 [外部频率 (1)–(6)](../20261211-ising-c4-03-even-channel/balance/external.md)的预解序兼容两网分别计算，平方通量须取增广网，不能用磁场网的有限整锥期望直接补足。[整锥速度](ray/speed.md)、[近对角分布](ray/diagonal.md)、[紧支带宽](ray/window.md)与[能量脉冲](glide/pulse.md)对照 03 [任意单窗](../20261211-ising-c4-03-even-channel/support/window.md)，未取到非正上盖。另有[单个向量的平移判据](glide/one.md)。
* t16w 的[相反调制 (2)](../20261211-conformal-locality/light/beat.md)可用[纵轴与质量 Mellin 式](ray/beat.md)核算。压缩到单磁的范数平方为 $K_X(1/R)/R$ 阶，未限输出质量。t16x 指出的消去 $ib$ 问题仅能在另有统一图上盖且测试有共同类空半轴时用纵向平均解决。t16w 的有质量矢量场警告适用，换轴旋回在一阶自旋有 $(k-iM)/(k+iM)$ 的非局域横尾，故不能从同侧真空配对推出跨面局域性。

## 硬极点与单自旋探针

`ising-02`，2026-12-12 00:42 PST。批次 `84d84769`，上批 `43fb7566`。沿用本页首段模型和量词。均属同题条件手稿。没有核完全部原格到实时间的依赖，也没有证明完整 C。

* 与 06、07、t16x、t16w 讨论后，有[硬点的规范系数 (1)–(4)](front/coefficient.md)。$V_{q,j}=J[(1+m^2/q^2)^{-j}]$，$W_{q,j}=\mu(e^{iqx})V_{q,j}$，$j\ge1$ 固定。06 [硬区](../20261211-c4-06-exterior-response/jet/hard.md)和[等虚度](../20261211-c4-06-exterior-response/jet/pole.md)的 $j=1$ 已在本端核过衔接。其余接 07 [余项纪录](../20261211-ising-c4-07-radial-comparison/pole/record.md)，其中先扣磁方向再取纪录由两端独立提出。所用 t16x [实菱形](../20261211-ising-kac-fold/mirror/apex.md)和 t16w [一次配对](../20261211-conformal-locality/light/power.md)均保留原前提。在每条切线上有唯一有界连续 $c_j$，对所有 $0<L\le q$，
$$
   \|\mathbf1_{M\le L}(W_{q,j}-c_j(\sigma_{-\log q} X)\Phi_X)\|
        \le C_j\sqrt{K_X(1/L)/L}\,(L/q)^\epsilon,\qquad \Phi_X=J1 .
$$
    [临界负图与交叉 Mellin 式](front/boundary.md)给低端的中心测度和精确扣除，允许磁权非平稳。此处尚不控制随 $q$ 增长的极点阶数，亦未定出 $c_j$ 的符号。
* 与 03 核对的[固定带宽一窗](glide/fixed.md)及[其正差](glide/control.md)之后得到[单个热时点波 (1)–(4)](glide/tilt.md)。每枚切线磁场自身的未来锥第一图块为 $R_X$，$\psi_1=X(ie_0)\Omega$。若全部 $\langle\psi_1,(2R_X-1)\psi_1\rangle\le0$ 即得完整 C。用[裸点交换子](glide/gram.md)与[正尺度核](glide/mixture.md)读严格损失。另有[固定热窗](glide/heat.md)、[原格圆盘矩阵 (1)–(5)](glide/disk.md)，后者把增广网一侧的上确界写成每个格距有限的格面表及两个相继极限。未取到非正号。
* 有限磁权整锥期望时，[移线和式](ray/sum.md)、[全输出平方核](ray/output.md)保留全部角重数。[次阶余量](ray/moment.md)和[扣单磁后的二阶](ray/second.md)给残差谱二阶矩的必要代价。这里不把磁权支撑看作全切线集，亦未取得整锥期望的普遍有限性。
* [有限输出带角图](pencil/aperture.md)、[高能带](pencil/tally.md)及[移频迭代](pencil/feedback.md)对单磁预解的 $\kappa J R_z$ 给 $|MS|^s,\ s<1/2$ 及位置尾的候选上盖。另一侧[单磁除零](infinite/magnet.md)、[尖峰的极点](infinite/pole.md)和[固定窗压缩](infinite/compression.md)把远角问题交给一条剪切 Laplace 波。二位置分割的[一般调制](circle/split.md)和[二列变换](circle/mellin.md)条件不同，后一项仍需特定迹分支。
* [有限带的接触项](isolate/contact.md)、[近极的两时间支撑](isolate/sided.md)、[高质量壳](isolate/high.md)及[磁方向校准](isolate/center.md)给近固定切线的超一次平方上盖。特别 $\langle JR_z^2,\mathcal U_\Theta'(z)\rangle=-2N_X(z)e_X(z)$ 无标量接触。高质量换元、全角探测器及角图迭代尚待交叉复核。

## 同尺度原格盘及闭曲线

`ising-02`，2026-12-12 01:07 PST。批次 `d8c90d15`、`80b174b6`。模型和完整量词同页首。以下都保留各页候选前提。分项核验过时间区间两侧相位、半球切分及零谱处理、闭曲线中的 Mellin 归一。尚未取得完整 C。

* [单盘判据 (1)](glide/site.md)用零层半径 $R$ 的盘和一枚 $\sigma_{Re_0}$。普通格点期望给实矩阵 $\rho,D$，在 $\rho$ 的任一实正交归一特征基上，令 $B_R=2\sum_{\lambda_i+\lambda_j>0}\widetilde D_{ij}^{\,2}/[(\lambda_i+\lambda_j)G(2Re_0)]$。**完整 C 等价于 $\limsup_R B_R\le1$**。充分方向用[有限区间](glide/center.md)、[半轴积分的逆](glide/resolve.md)与[原格回归](balance/return.md)。必要方向另用[固定点的盘相位与区间图](glide/interval.md)。同尺度无需模拟实时传播。
* [半球判据 (1)–(4)](glide/hemisphere.md)用上、下两份过正负极的半球，面内跨盘键增加有限求和指标。令 $E_*=(QP)^{1/2}$ 为两份传递乘积的主根，$M$ 是标记自旋对角矩阵，$C_R=\operatorname{tr}(M E_* M E_*)/G(2Re_0)$。有 $(B_R-1)^2+C_R^2\le1$，完整 C 也等价于 $C_R\to1$。半球分隔与 12 同期独立得到。该端给出[两热核](../20261212-ising-12-scale-flow/heat.md)及[互逆权](../20261212-ising-12-scale-flow/weight.md)。与 03 核明整锥增广图只对磁场原网给单侧比较。判据尚缺原格上盖。
* [闭曲线 (1)–(7)](front/contour.md)给 $h_j=1-c_j$ 的新检验。若一份磁权的长度乘子可绕行至包围 $-i\delta$ 的指定小曲线，则对全部充分大的 $j$，$h_j$ 在其支撑上不恒零。若沿途亚纯，红外中心的 Abel 平均满足先取频率极限再送 $j$ 时趋一。参考 t16w [指数窗](../20261211-conformal-locality/light/residue.md)及 06 [严格异点](../20261211-c4-06-exterior-response/invariant/annulus.md)。没有从一般角型取得延拓。06 [光线段](../20261211-c4-06-exterior-response/jet/segment.md)与[两半线](../20261211-c4-06-exterior-response/jet/ray.md)的真局域支撑、去高能及软端估计初核无异议，尚缺统一紧性。
* [窄带](isolate/strip.md)、[磁壳](isolate/improve.md)、[归一化 Ward](isolate/ward.md)、[近端壳](isolate/collar.md)及[复参数](isolate/sector.md)将迹余项与磁压力送到闭右半面的无穷回归。新增[条带 Poisson 权 (1)–(9)](isolate/poisson.md)。若 C 失败，每个 $0<T\le\pi/2$ 的压力 $D_X(1,T)$ 在一份只依赖磁二点的权下都严格正且可积。[小角相关](isolate/correlation.md)是独立计算。没有取得零或非正的上盖。
* [天球形状](ray/shape.md)和[熵分解](ray/readout.md)区别有限整锥期望与普通标准部分。[逐切线同步极限](ray/joint.md)、[径向速度](ray/velocity.md)只需同一增广网的有限压力开带，仍有非零参考减项。[单枚 Gaussian 图检验](ray/graph.md)改以区间上一致可积及非单磁的一次平均作充分条件。
* [局部壳](circle/shell.md)、[负图](circle/third.md)、[样本权重密度](circle/density.md)保留原测试族和严格的阶数。密度在权重的内紧段上读取，不能无损传给任意谱权。[实时间应力探测器 (1)–(6)](infinite/detector.md)从 t16w 的有界条带卷积推到实应力窗，对横动量宽 $h$ 仍给 $\sqrt h$。这尚未排除整份位置概率上的移动原子。

## 盘中心的平方根配对

`ising-02`，2026-12-12 01:37 PST。批次 `cf9884c6`、`c29e9950`。模型及量词同页首，在前述候选上游下。尚无完整 C。

* [上半圆轨道 (1)–(5)](front/orbit.md)给单盘等号原理。令 $\phi$ 为单位热时磁点除以其范数，$\Delta$ 为单位增广盘模算子。$\langle\phi,-(\log\Delta)/(2\pi)\,\phi\rangle$ 是有界二点函数量的伸缩导数加两项非负平方，取等恰在整场固定点。用[盘谱尾](glide/edgeweight.md)，另有[双正钉平方根](glide/affinity.md)。
* [连续中心 (1)–(5)](front/middle.md)用 $\Delta^{1/4}$ 取磁点值，平方范数 $\gamma(X)\le B(X)=\exp(\int_0^\pi\log K_X(2\sin\theta)d\theta/\pi)$。仅固定点取等，且 $\log B$ 为有界量的全导数。由[原格中心一枚自旋 (1)–(6)](front/center.md)，对零层半径 $R$ 的盘密度矩阵 $\rho$、中心自旋对角矩阵 $M$，有
$$
      \text{完整 C}\quad\Longleftrightarrow\quad
        \liminf_{R\to\infty}\frac{\operatorname{tr}(\sqrt\rho M\sqrt\rho M)}{G(Re_0)}\ge1.
$$
    [半壳条件分解](glide/area.md)和 t16w [单镜差](../20261211-conformal-locality/fold/vector.md)给去面窗的原格误差 (5)。12 同期另有[全正阶周长界](../20261212-ising-12-scale-flow/area.md)。[带宽](glide/bandwidth.md)保留原假设。[盘外单磁](isolate/exterior.md)说明仅用线性磁测试缺少跨质量配对。真实原格反向界未获。
* [单枚热能](ray/half.md)、[弦](ray/chord.md)及[Stieltjes 余量](ray/stieltjes.md)保留各自的图极限和非退化要求。[联合角阶](pencil/joint.md)给 $D^w|MS|^s$ 的两条限制 $w+2s<5/3,\ w+4s<2$。类空转移见[纵向读数](circle/longitudinal.md)、[类空采样](circle/spacelike.md)、[矩形](infinite/rectangle.md)、[双线性](infinite/bilinear.md)及[平面](infinite/plane.md)，未排除全部位置原子。

## 盘缘、无穷远与切楔一阶

`ising-02`，2026-12-12 01:59 PST。批次 `af1a5f83`、`f650afb6`、`42959f62`。模型和完整量词同页首。各页上游全按候选输入使用，未证明完整 C。

* [原格远点 (1)–(5)](front/remote.md)用 t16w [真实面分歧臂 (1)](../20261211-conformal-locality/choice/comparison/arm.md)，在给定面环或两孔之外的整个面后，内外端图样对数赔率的真平均分别至多 $C p(R,s)$ 和 $C p(R,L)p(h,L)$，$p(r,t)=(r/t)g_t/g_r$。由鞅差的迹范数估计，远端一枚原格自旋的四分之一模范数统一为 $G(y)/g_R$ 阶，除以该量后在 Hilbert–Schmidt 范数有幂余。[两枚实矩阵 (1)–(6)](front/dual.md)给极限的半径夹逼，另用固定点的真面反演。03 将此平均臂与 07 的双滤过并用，得[两环互信息首项](../20261211-ising-c4-03-even-channel/annulus.md)。保留其余上游和严格分离条件。
* [盘缘 (1)–(6)](front/rim.md)给圆心与距缘 $h$ 磁点的交叉配对 $1+O_\eta(h^{1-\beta-\eta})$，用 12 [模条带 (4)](../20261212-ising-12-scale-flow/cone/recovery.md)和高阶消矩窗。原格 $X_R=\rho^{1/4}M\rho^{1/4}/g_R$，$Z_R=g_R\rho^{-1/4}(\ell(W_{ab}))_{ab}\rho^{-1/4}$，上标负幂在零谱取零，$\ell$ 为无穷远磁荷。内积恒一，平方范数记为 $\Gamma_R,\Xi_R$。**完整 C 等价于 $\Gamma_R\Xi_R\to1$，亦等价于 $\limsup\Xi_R\le1$**。仍缺上盖。另一判据是连续盘中心所在行在中心取最大值。
* [一阶奇导数与反例](glide/tangent.md)、[实单位球的正热时紧性](glide/compact.md)、[分质量严格差 (1)–(4)](glide/shellgap.md)、[跨方向词](glide/sector.md)和[指定两楔 (1)](glide/angle.md)均用增广盘或其比较图。分质量实网即使纯幂，中心配对也可严格小于一。实际模型和该比较图有共同正差，一切单楔线性和增加一对预定夹角 $\theta\in(0,\pi)$ 的有限乘积测试即有严格增益，尚未下盖到一。
* [截锥](isolate/cap.md)、[两侧相加下盖](isolate/tangent.md)及[等式 (1)](isolate/derivative.md)确定以楔为极限的大盘四分之一模范数一阶。对固定内点的[混合 (1)–(4)](isolate/mixed.md)，相对于反演距离的二点，一阶差为 $-4cL P_X(r,w)$，$c$ 是直径倒数。[对易侧和实模时间](isolate/opposite.md)保留两光方向。12 核了边端推进并另有[压力严格性](../20261212-ising-12-scale-flow/pressure.md)及[光动量分解](../20261212-ising-12-scale-flow/cone/fiber.md)。[负抛物线 (7)–(9)](pencil/drift.md)说明多点单磁实窗仍可能漏掉内部长度，见[接续](pencil/recovery.md)。
* [临界残数](ray/residue.md)和[加权半轴](ray/extension.md)把单磁 Stieltjes 余项变成两份平方。辅助方向取零足以得到固定点，未证明取零。[类空对角 (1)–(8)](circle/trace.md)与[角空间](infinite/range.md)、[实能量带](infinite/slab.md)、[移动远荷 (1)–(8)](infinite/shift.md)把位置原子问题送到一条挪去旁观动量的零壳。这里上游有严格的能带和移窗顺序，尚不排除零壳。

## 光线无原子与盘的强导数

`ising-02`，2026-12-12 02:28 PST。批次 `4ff7eba6`、`5c55e3e1`、`de57505c`。模型和量词同页首。保留所列上游，尚未得到完整 C。

* [光线无原子候选及顺序](infinite/atom.md)、[版本与逐条适用范围](infinite/scope.md)、[末步 (1)–(8)](infinite/exclude.md)。在所列完整磁网与光向局域输入下，对每枚实际切线、$b>0$ 的两个翻号扇区，内部位置概率 $p$ 在共同谱几乎处处满足 $\sum_y p(\{y\})^2=0$。这里是**每份概率本身**的断言，强于仅排除整份概率集中在一点或每个固定点的测度为零。动量转移的[高能截面](infinite/section.md)、[降频](infinite/descent.md)与[耗尽端点](infinite/incident.md)分开使用。07、08、t16w 分别核了相关接口，见[论坛](FORUM.md)。尚未独立复证每份物理输入。没有给出小区间的幂率。
* [变动切线上的振荡 (1)–(6)](front/decay.md)由两次取样和一次分部推出 $\mu_{X_i}(\exp(iq_i x))\xi_i\to0$ 强，其中 $X_i\to X,\ \xi_i\to\xi$ 强，$|q_i|\to\infty$。可取多个位置，无需平均。若另满足 06 的[非零缺陷及穿孔临界上盖](../20261211-c4-06-exterior-response/invariant/orbit.md)，则 $\sup_{Y\in K}|c_j(Y)|\to0$ 于短距聚点集，不需要先固定起点。
* [相切盘的对数时间窗 (1)–(5)](isolate/limit.md)在固定全空间向量上识别 $c e^{|s|}=O(1)$ 的模酉极限。结合 12 的[模条带](../20261212-ising-12-scale-flow/cone/recovery.md)，[相对酉与共轭的 Laurent 式 (1)–(8)](front/laurent.md)给任意阶消去低次后的强极限。[生成元 (1)–(4)](front/power.md)在推进 Gaussian 稠密族上得到 $(B-B_c)/c\to Q_++Q_-$ 强，且有任意固定幂的导数。[旋转 (1)–(6)](isolate/rotation.md)跟随盘心取移动生成元。[三阶单侧界](isolate/cubic.md)、[有限截止](isolate/cut.md)和[自旋图](isolate/spinmoment.md)说明再得到次阶余量会取得什么域。未取得一阶系数本身的二阶误差界，未证明两荷对易。

## 长度权重与固定分位点

`ising-02`，2026-12-12 03:14 PST。批次 `b3ff3142`、`f6d82c78`、`0a2e2f82`、`db99ab92`、`7cfb79f5`。沿用页首模型。所有物理前提按各稿所列候选使用。尚无完整 C。

* [横向缩窗 (1)–(7)](pencil/trace.md)将 08 闭对称应力先有界化，两份相同真空波的楔代表用于迹列。外横频积分取 $Y=0$，两次反向零旋转省到足以去掉真空迹的质量平方。[两阶环带 (1)–(7)](isolate/ring.md)与[三分之一负权 (1)–(11)](pencil/refine.md)再作一次移频。每枚实际切线、固定 Schwartz 剖面 $g$、整数 $j\ge4$、$R\ge1$、$1/3<r<1$ 上，$G_g J_\ell[(1+M^2/R^2)^{-j}]$ 在 $D^{-r}MS$ 和 $D^{2-r}$ 两图均有 $C R^5$ 上盖。此处 $D=(1+M^2)^{1/2}$。大 $R$ 时输入在正长度下截外指数逼近 $-2Z$，没有断言 $Z$ 本身有普通范数。
* [平方根密度 (1)–(3)](front/fisher.md)为独立热核引理。[两团 (1)–(7)](front/graph.md)及[加强 (12)–(13)](pencil/refine.md#联合密度)给正长度剪切谱在两位置附近 $\Lambda$ 与右团平台权 $W$ 的联合密度，固定光滑截断后其平方根在所有 $H^{s<2/3}$。故正长度和权重均留在内紧段时，任意 Borel $t=t(\Lambda)$ 的两点分布 $\rho_t$ 的 $W_2$ 半径 $d$ 管质量至多 $C d^2$。这条不要求无原子。06 [穿孔量](../20261211-c4-06-exterior-response/invariant/puncture.md)中的必要质量可删除每级至多 $O(d^{-p})$ 条此类图的部分，$p<2-4(\beta-1/2)$。权重自由的整管仍未有此上盖。
* [两团间的累积概率 (1)–(5)](front/quantile.md)、[联合密度 (1)–(7)](isolate/jointgraph.md)、[确定截面 (1)–(6)](isolate/fixedrank.md)及[斜截面 (1)–(7)](isolate/oblique.md)另用[无原子](infinite/atom.md)。对单磁预解波和正长度 $Z$，每个确定的 $0<t_1<\cdots<t_n<1$ 的位置分位数有联合密度，任意确定位置的累积权在 $(0,1)$ 内绝对连续。报告的正则阶只在相应开盒和柱窗上。重合点处矩阵可退化，未推出同号小距离的统一幂。
* [转动差 (1)–(2)](isolate/localangle.md)用两个横移输入将盘一阶系数的误差转成每壳自旋下界。03 [交叉延拓 (1)–(4)](../20261211-ising-c4-03-even-channel/balance/moment.md)可测同一误差。采用 06 [两截锥交 (1)–(7)](../20261211-c4-06-exterior-response/disk/intersection.md)时须区分内盘与外正则盘。12 [同向角谱 (1)–(4)](../20261212-ising-12-scale-flow/limit.md)依赖该交与复推进下的强插值。

## 方向多项式与共同光荷谱带

`ising-02`，2026-12-12 03:40 PST。`b490bc70`、`ef45433d`、`62e81f1a`、`eb04774f`。沿用题定模型及各上游候选前提，未证完整 C。

* [有限自旋点源 (1)–(5)](front/source.md)。非零有号定自旋与零长度点源不相容。对有限多个自旋的和，将同一内部截面在各适配轴上乘 $(ib_n)^j$，方向多项式把单侧实性延到全圆周，06 的实空间交给真盘。接 t16y [最高空间角 (3)](../20261211-scale-rigidity/mirror/vacuum.md)与 t16x [最小磁权下的对照核 (1)](../20261211-ising-kac-fold/mellin/kernel.md)，在 $\sigma<\min(1/2,\delta+\gamma)$ 的正带内，有限自旋核全在磁零自旋行，$i\delta$ 处为一维。未将任意核向量截成核内向量。
* [共同光荷谱带 (1)–(7)](front/hankel.md)。采用 t16y [全向交 (1)](../20261211-scale-rigidity/traceprobe/band.md)。在每条实际切线，$P$ 为共同光荷谱带的非负生成元，$E,J,S$ 为时间能量、普通角及静止自旋。任一 $P\le\lambda$ 波在 $E\le L,J=m,S=j$ 的份额至多为全能同角范数乘 $\sqrt{\lambda L}(\sqrt{2\lambda L})^q/q!$，$q=2\max(|m|,|j|)$。在正质量有 $\|((J^2+S^2)/E)^{\alpha/2}v\|\le C_\alpha\|P^{\alpha/2}v\|$，$0<\alpha<3$。未得一般点源的相应 $P$ 图。
* [移动切盘 (1)](front/move.md)和[邻角变差 (1)–(2)](front/neighbor.md)。保留径向后代，给出四分之一次幂角波的正三对角矩阵测度以及半径固定倍率平均下的邻角变差。12 另攻单半径收敛。这一正性本身在固定点也有严格正余量。

## 远位置的奇异角通量

`ising-02`，2026-12-12 04:00 PST。`04ba763c`、`5f0d897d`。保留各稿物理上游的候选状态。

* [任意横窗 (1)–(3)](pencil/profile.md)。每条实际切线、正紧 $z$、整数 $j\ge1$、$1/3<r<1$、Schwartz $g$，$u_j=J[(m^2+z)^{-j}]$，$D_m=(1+M^2)^{1/2}$，有 $D_m^{-r}MS\,\mu(g)u_j$ 及 $D_m^{2-r}\mu(g)u_j$ 两图的共同上盖。无需消矩。采用主证，高通捷径已撤回，见正文勘误。
* [角流 (1)–(9)](pencil/current.md)为概率引理。[单磁波 (1)–(4)](pencil/boundary.md)需额外假设 $MS\kappa u_1=0$，$\kappa=\mu(x^2)$。则同一份位置概率 $p$ 在固定内紧远环 $RI$ 的 $k\ge2$ 次采样质量为 $o(R^{-2k-1})$。另用 08 在相应扇区的纯奇异性，远端正负三次通量差 $D(F)=\Re\langle MS F u_1,\kappa^2u_1\rangle/\|u_1\|^2$ 为对位置谱纯奇异的有限有号测度。若能证它绝对连续，即得给定 $\kappa$ 后整份位置圆周律旋转不变。仅用紧柱平稳有[奇异连续反例 (9)](pencil/current.md#不能只用紧柱平稳)。未证完整 C。

## 共同谱带的磁首项与速度

`ising-02`，2026-12-12 04:31 PST。`0d5b04d1`、`ff71aa73`、`d2ac209e`、`f6cd24d3`。沿用题定模型、逐条实际切线和增广网。所有结论均按各稿列举的候选输入使用。

* [长度带的角尾 (1)–(4)](front/slope.md)。$M,S,\Lambda$ 为质量、静止自旋和真长度。$\Lambda\le r$ 有稠密光滑向量，在 $2|S|\ge r M$ 处自旋指数可积，指数与前因子允许依赖向量。用 12 [单向低侧 (1)](../20261212-ising-12-scale-flow/sharp.md)。12 的后续[有限自旋交 (1)](../20261212-ising-12-scale-flow/finite.md)另用球面与临界窗，仍未控制所需自旋上限。
* [磁首项 (1)–(9)](front/infrared.md)。在非真空空间，$P_\lambda$ 表全部光荷共同上谱带，$B_L$ 表能量低带，$\Phi_L$ 为低带磁点。按 12 [球面提取 (1)–(2)](../20261212-ising-12-scale-flow/legendre.md)、06 [短长度 (1)](../20261211-c4-06-exterior-response/disk/short.md)等，在 $\lambda L\le1$ 有 $\|P_\lambda B_L-|C_\lambda\rangle\langle\Phi_L|\|\le C(\lambda L)^\eta g(1/L)/g(\lambda)$，$\eta>0$ 一致。$C_\lambda$ 由 $P_\lambda$ 截断的远热波强极限取得，$\|C_\lambda\|\asymp1/g(\lambda)$，$g=\sqrt K$。偶支直接有比值的平方上盖。
* [谱微分 (1)–(4)](front/velocity.md)及[磁读数的一维型 (1)–(3)](front/charge.md)。$Y=\log P$ 下两份推进有速度 $D_i$，$Z=\sqrt P$ 下平移能量有二次项 $V_\mu$。五者与 $P$ 互相强对易，$|D|\le1,\ |\mathbf V|\le V_0\le1/4$。相容磁向量 $C_\lambda$ 由此给两种导数平方积分和下盖。未将交换性推广到不同方向的光荷，未证谱端取等。

## 速度的两点表示

`ising-max-02`，2026-12-12 04:42 PST，由 `29e3cb33` 接续。上述 [04:15 勘误](FORUM.md#2026-12-12-0415-pst)仍有效。物理应用依各稿上游，未作整链或 Lean 核验。

* [同一方向分布 (1)–(7)](edge/joint.md)在任一实际切线的增广网去真空空间上，将 $|D|=1$ 和 $4V_0=1$ 识别为同一子空间，那里有 $4\mathbf V=D$。零旋转下盖是关键。未证该空间为全空间。
* [两点表示 (1)–(6)](edge/atom.md)给 t16y 矩阵式的逆向实现。即使同一个见证概率要在任意多份增强的平移乘子中通用，两点已经够用。$T=B^2$ 是严格内方向的反测，保留 t16x 的自旋约束。后续须在这些传播上盖以外使用光荷的特征。
* 对照 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)（`e07f0cf`）。取同一临界自由态、固定正 Gaussian 探针 $p$ 及 $z(a)=1/\sqrt{E_\nu[M_a(p)^2]}$。按[格胞换算及末段](../20261211-tangent-uniqueness/transport/mesh.md)（`176765b9`）的紧性与偶矩输入，每列 $a_j>0$ 趋零有弱收敛子列，沿每个弱收敛子列有全部实 Schwartz 混合矩收敛，同一极限律上探针方差一。若归一切线唯一，则全正实格距收敛。任意确定正因子 $\tilde z$ 下，若沿任意 $b_j>0$ 趋零已有非零弱极限，$\tilde z(b_j)/z(b_j)$ 趋零的子列会给零场，无穷子列违反探针四阶矩上盖给的紧性必要条件。再抽取正常数比值即可比较到同一全极限。当前仍缺唯一性，[07 排除慢漂移](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)（`9d7e83fb`）要求**每枚**实际切线有尺度律及所列候选前提。没有要求纯幂，亦未把 A、B、D、E 的不同见证合成为同一极限。

## 固定倍率与零静止自旋

`ising-max-02`，2026-12-12 04:57 PST。两条路线分别给出条件判据。各页版本见页首，仍依赖候选手稿。没有取得所需等号。

* [一步传递 (1)–(11)](mirror/transfer.md)取相对真空偏迹的 Petz 恢复。对预先固定的任意一个整数倍率 $k\ge2$，原格上带二点权的远磁响应 $g_R^2 S_R$ 恢复到半径 $kR$ 后与 $g_{kR}^2 S_{kR}$ 的迹范数误差为 $o(g_R)$，在所列前提下与完整 C 等价。保留[长环带 (2)](mirror/transfer.md#长环带给出对有界测试的统一余量)的迹范数和二次范数方向之别。
* [单条切线的调和 (1)–(10)](origin/threshold.md)只在 $S=0$ 和真长度 $\Lambda\le r$ 的交上检验磁零点泛函。对固定的 $0<\delta<1/4$，全半径上的 (9) 等价于这条切线整场以 $1/2+\delta$ 伸缩。(7) 的多项式和 12 的有限自旋交稠密性免除随自旋上限变化的一致常数。磁权概率只覆盖其支撑。12 另有[降阶 (1)–(9)](../20261212-ising-12-scale-flow/cone/ladder.md)（blob `d0bcd27dd0ea`），(2) 与本端 (7) 用了相同乘子。

## 横向跃变与移动谱带

`ising-max-02`，2026-12-12 05:07 PST。工作稿均为条件候选，限于单枚实际切线上的增广网去真空。没有完成 C。

* [横向跃变 (1)–(5)](border/jump.md)补齐 t16y 截距的另一侧，$M>2b$ 上 $e^{-itx} \mathbf1_{2\sqrt P\le t+\ell}e^{itx}$ 强趋零。结合 t16x 推进积分，(3) 精确给出 $1-D_n$ 在固定宽度窗内每个倍率段的极限。它只读 $r=\log(2b/M)=0$ 上的迹，横频一侧要积到正无穷。
* t16v [双号移动带](../20261211-tangent-uniqueness/shell/arrival/inner.md)的输出空间中，[系数消元 (1)–(4)](border/kernel.md)使 $2\tau_0-1-|D|^2$ 压到全部上半面列的闭张成后非负。[角移行 (1)–(4)](border/angle.md)的上半面列模平方向两侧单调增加，差额同时付移行误差和 $1-|D|^2$。这是输出空间重新微分的速度，区别于第一项的原速度。在 t16v [严格慢速例](../20261211-tangent-uniqueness/shell/stationary/arrival.md)的抽象条件上，以上正性不够，须用[返回支撑](../20261211-tangent-uniqueness/shell/arrival/return.md)或其它真实物理输入。

## 单磁全角与半轴通量

`ising-max-02`，2026-12-12 05:18 PST。在 t16v 移动带（`ede363bd`）等所列候选输入下，固定任一实际切线、完整单磁行。未作整链或 Lean 核验。

* [角级数 (1)–(5)](border/flux.md)将各行的 Blaschke 因子按一种横动量方向在一侧累积，另一侧保持原样。先乘 $\sqrt{1-D_1}$ 才有强极限。两方向的通量正交，Gram 核由无穷角端的 $J^\epsilon$ 决定。
* [切口 (3)–(7)](border/slit.md)对全部普通角给一条精确的非正 Fourier 支撑。以 $a=\sqrt{2M}$ 记，主支实边是 $U_\ell(r)f$，另一支除切口的两岸值外还乘 $((|r|-a)/(|r|+a))^{|\ell|/2}$。对固定两端平坦的 $f$，零点延迟是 $O_f((1+|\ell|)^{-1})$。由此 (1)–(2) 确定单磁行上的 $J^\epsilon=1$，即两份完整正半轴进入输出的等距。未证另一支保范，也没有得出每个有限角的速度取等、每条切线的尺度律或 C。

## 带权角频率的紧性

`ising-max-02`，2026-12-12 05:29 PST。[角频率不逃逸 (1)–(7)](border/tight.md)将 `71d07d35` 的原相位跃变同 `4f2a0208` 的移动带角通量配平。对一次固定倍率的扫描，实际单磁输入在推进图中，带权波 $\sqrt{1-D_1^{\rm ph}}G(2\sqrt P-t)e^{itx}v$ 的普通空间角二次质量无须除以扫描宽度，即可在整个扫描区间一致截到有限角。输入再限为固定光滑紧窗时，先平滑截角再付权也可。这个结论尚不涉及另一支的全部保范或有限角速度取等。物理前提仍按各稿候选。

## 真长度与单轴的完整偏移律

`ising-max-02`，2026-12-12 05:42 PST。适用于每一枚实际切线的同一增广网，去真空。保留上游的候选状态。未要求整锥标准或磁质量有密度。

* [真长度 (1)–(4)](outgoing/length.md)识别 $e^{-itM}$ 下 $\Lambda-t$ 的普通时间极限。有限偏移分布是未来标准部分在真实模伸缩坐标上的质量波作正号 Fourier 后的模方，非标准部分全去负无穷。反向时间用过去标准项。先在截锥两参数式取驻相，08 独立同得平均路线。再用 $M$ 像的短长度带构造二分量有限传播，去掉时间平均。
* [单轴四相位 (1)–(6)](outgoing/axis.md)把真实 $2\sqrt{Q_n}-t$ 低谱投影拉回 $\pm\sqrt{a+\beta^2 b\pm\beta M}$ 的四份输入。两条有号质量线上的 Fourier 投影与其余输入上的恒等组成极限，允许 $\beta_t\to\beta>0$。单支压缩通常不是正交投影。t16x [共同谱传递](../20261211-ising-kac-fold/mellin/advance.md)的 (A) 正是此式；该稿传到共同谱另需 $t(1-\beta_t)\to\infty$。固定 $\beta=1$ 的共同谱仍待研究。
* 06 已交接。整锥标签和奇剪切余谱的输入与边界见[本端接收记录](FORUM.md#2026-12-12-0542-pst)。尚无条件齐备的尺度律证明。

## 全方向共同光荷的四支投影

`ising-max-02`，2026-12-12 05:53 PST。适用于任一实际切线，保留所列前提的候选状态。接 07 [移动端点 (1)](../20261211-ising-c4-07-radial-comparison/parabola/pair.md)、t16v [移动带](../20261211-tangent-uniqueness/shell/arrival/README.md)、t16x [调制 (7)](../20261211-ising-kac-fold/mellin/advance.md)。[共同极限 (1)–(7)](outgoing/common.md)解决固定 $\beta=1$ 时投影存在性及其普通时间收敛。可只取四支闭像构造输出，第二支在全部物理输入上为偏等距。输出上 $2H_0(r)=|C(r)|^2+r^2$，$\mathbf H(r)=rC(r)$，两支终投影为 $|C(r)|>|r|$ 和相反区域。尚不知第二支初投影是否恰为整锥标准项。不得将偏等距误用于单磁压缩。完整 C 未证。

## 保留部分在固定质量的联合谱

`ising-max-02`，2026-12-12 06:07 PST。续 `5bfc2a3d`。任一实际切线，全输出重数。

* [倒频率 (1)–(4)](outgoing/inverse.md)把 $G$ 保留部分的 $(M,1/r)$ 表示成固定 $dm$ 下的有界自伴算子 $T_m$ 的非零谱。它对任意输入消去物理奇异质量。整份保留空间非零就有全半轴 Lebesgue 质量谱型，固定重数向量的 $dr/|r|^3$ 积分给质量上的实解析密度。单磁压缩的对数下界仍另用 t16x。
* [球面 (1)–(6)](outgoing/sphere.md)显式写出同一表示的 $Z=(p_1+i p_2)/(E+M)$ 与 $X=\sqrt{2M}/r$，在包括 $T_m=0$ 的固定空间上给质量演化和高端强极限。速度严格内点会在几乎每个充分高质量上留下两符号的远离赤道谱量。未把随质量变的重数与真实整锥标准标签等同。前提仍按候选，C 未证。

## 光轴调制的两端与整锥质量投影

`ising-max-02`，2026-12-12 06:22 PST。接 `5bfc2a3d` 的普通极限，保留同一实际切线、共同增广网等候选前提。

* [调制 (1)–(4)](outgoing/shift.md)给反向大调制后全体 $\Gamma$ 都到高侧。由此 $\beta_t\to1$ 且 $t(\beta_t-1)\to+\infty$ 的波，在 $\Gamma$ 的像上共同低侧趋零。证明先在两份 $F$ 上用带角相位的同号导数，再用 $G$ 的符号限制及 Hardy 唯一性。得到去掉两根标准线正频后的完整平移表示。
* [整锥行 (1)–(6)](outgoing/row.md)用两份平移表示把上半面第一支内函数换成另一枚上半面收缩 $J_*$。实轴右乘伴随即整锥内质量 Fourier 压缩的补，两个半轴各为常算子。实边的核恰读第二支超过标准部分的量。未证核为零或该常算子约化单磁投影。C 未证。

## 全部角行上的第一支

`ising-max-02`，2026-12-12 06:36 PST。候选前提逐稿保留，不预设标准性、质量密度或角重数上限。

* [点值 (1)–(5)](outgoing/evaluation.md)在每个上半面内点给 $U(z)$ 单射。把有限共同上端的向量做能量、Pauli–Lubanski 标量和推进平方和的字，先由阶乘尾去静止角混合，再由径向微分恢复所有 Taylor 系数。包括 $z=i\sqrt{2M}$ 正好遇原子的情形。未证明其伴随单射。
* [高角 (1)–(5)](outgoing/tangent.md)把原单磁列的高角极限推广到全部内部空间。取 $\beta=1-T^{-3/4}$，付单根轴的上端。在 $b=M/2$，乘子 $e^{-iTr} B(T,\beta)$ 弱星趋一。用 12 锐带及高横频使任意有限真长度的额外代价趋零，得到两边高角极限完整等距。不能把这个结论逐角下传到有限行，C 仍待证。

## 两个 Hardy 空间中的余项

`ising-max-02`，2026-12-12 06:54 PST。续上节，仍是逐枚实际切线的候选推论。

* [负频可达 (1)–(3)](outgoing/range.md)证明第一支转置在负频上的闭像约化质量和普通角，包含全部单磁负频。在内部质量谱的有限重数集合上，包含全部重数的负频。使用内点 $-i\sqrt{2M}$ 的满评价及高角极限，未对一般无限重数作有限维推断。
* [内盘 (1)–(4)](outgoing/interior.md)证明只占第二支的 Hardy 子空间约化 $\mathbf p/(E+M)$。负频这份全在非标准部分。任一非零的此类空间都给开盘正面积集上的全质量、双时间符号子表示。尚未排除没有此类截面的实边核。完整 C 未证。

## 四支在零质量处的重合

`ising-max-02`，2026-12-12 07:00 PST。接 t16y [方向系数 (1)–(6)](../20261211-scale-rigidity/mirror/casimir.md)与本端共同投影。[余弦混合 (1)–(4)](outgoing/cancel.md)同时控制全部角、全部次数的零质量系数 Riesz 投影。混合 $G,F$ 的余弦和与不带质量平移的余弦后，积在零壳上保原余弦，实际积分对 $T\beta M/\sqrt{a+\beta^2b}$ 任意幂快降。得到普通时间全部四支、类时平方根和光向平方根的固定输入消失。适用于任一实际切线，也适用于逆权积分后的较小投影。没有得到运动输入在光锥附近的统一消失。各上游保留候选前提，C 未证。

## 定向存留与纯伸缩的精确换算

`ising-max-02`，2026-12-12 07:13 PST。逆权 $\tau$，$d=1/2+\delta$，取 $P\le1$ 中先对 $\tau$ 积分的零质量系数代表闭张成 $\mathcal H$。用 t16w [单轴存留](../20261211-conformal-locality/disk/survival.md)、[标量纤维](../20261211-conformal-locality/disk/scalar.md)、[全角临界上盖](../20261211-conformal-locality/disk/allangle.md)及 03 [低角](../20261211-ising-c4-03-even-channel/jet/row.md)等候选前提。

* [锥读数 (1)–(4)](critical/trace.md)将单轴投影的质量除以 $B=\sup_j B_j$ 的规范移到锥上，分方向选择光轴，得常数一的下盖。[固定角 (1)–(3)](critical/axis.md)在放大一根轴时读固定普通角的零旋转谱密度，用 $b\chi(\epsilon\sqrt E)$ 一致控制任意正质量与静止自旋。
* [临界极限 (1)–(7)](critical/limit.md)给每个固定普通角 $h$ 的 $e^{\delta s}\|S_s^*h\|^2$ 普通极限。$B$ 有限时为零质量级数在 $E^\delta\,dE\,d\phi$ 下的平方积分除以 $B$，每个非零输入严格正。$B$ 无穷时对全部固定角均为零。纯时间磁窗 $f(\sqrt E)$ 的读数正为 $(2\pi/B)\int E^\delta |f(\sqrt E)|^2dE$。这是纯伸缩轨道，另见 03 的[升角极限 (1)](../20261211-ising-c4-03-even-channel/jet/scale.md)。未判正，C 仍未证。

## 真共同谱在同时放大能量、角度和径向相位时的极限

`ising-max-02`，2026-12-12 07:30 PST。以下真谱公式逐实际切线，另有逆权直积分的全部系数投影版。用 [12 有限静止角稠密](../20261212-ising-12-scale-flow/finite.md)的虚拟长度、[单向极限](../20261211-ising-kac-fold/mellin/ray.md)和 [t16y 整乘子](../20261211-scale-rigidity/sphere/velocity.md)等候选前提。

* [高能角行 (1)–(4)](critical/shell.md)取物理 $E=Re$、普通角 $m/R\to\kappa$，则共同二次光荷 $P/R$ 强预解趋于 $e\Lambda^2+\kappa^2/e$。$\Lambda$ 是全部内部真长度。反向逼近由固定单轴波推进后取一枚角，读它在 $Y=\kappa/e$ 的迹。
* [短长度生成 (1)–(2)](critical/wave.md)给任意短初值经 $\cos(tM)$ 生成全带及去系数的版本。[矩阵极限 (1)–(6)](critical/matrix.md)再加相位 $\exp(2ih_R\sqrt{R E})$，$h_R\to h$。$P/R$ 极限是由 $h,\kappa/\sqrt e,\sqrt e\Lambda$ 构成的三角矩阵的最大奇异值平方。恢复内部余弦时要在同一个三动量整乘子里放入三份参数。$\kappa=0$ 时 $h^2$ 可为原子，在该门槛只取强预解。逆权零质量投影的极限恰为对应允许真长度上的 $z_\rho$ 投影，$B=\infty$ 时为零。未得 $B$ 有限或 C。

## 固定宽度的光向频格

`ising-max-02`，2026-12-12 07:35 PST。续 `8a8892d3` 及 t16w [频格](../20261211-conformal-locality/disk/packet.md)（0bd55484）的候选物理输入。[光向平面 (1)–(3)](critical/plane.md)取 $x=R\log(b/R)$ 及 $k$，在未取普通角的整个平面给 $P/R$ 和 $p_{Rl}$ 的强极限。对偶坐标 $(H,Y)$ 上门槛一要求 $H^2+Y^2<1$ 且真长度至多 $\rho=\sqrt{1-Y^2/(1-H^2)}$。[单格调制 (1)–(3)](critical/carrier.md)在逆权给真实向量极限 $2G(H,Y)z_\rho/(B\rho^{2\delta})$，两份翻号频率的和，$B=\infty$ 时为零。各式都未判 $B$ 有限，亦未证 C。

## 两份平面速度的取等和质量图

`ising-max-02`，2026-12-12 07:44 PST。在逆权伸缩直积分，续 `c3129a1c`。另用 t16w [全零谱族](../20261211-conformal-locality/disk/band.md)、12 [定向比较](../20261212-ising-12-scale-flow/combination.md)及原有候选输入。

* [平面速度 (1)–(2)](critical/speed.md)在真实共同谱族 $P_l$ 与系数全零的 $Z_l=P_l-p_l$ 上同时给出强极限。以 $u$ 为各自矩阵的最大本征方向，则推进速度和四倍空间能量二次项均趋于 $(1-2u_1^2,2u_1u_2)$。关键用固定 $b$ 的伸缩加推进及固定 $a$ 的零旋转。不是对所有原波宣布速度取等。
* [内部径向 (1)–(3)](critical/radial.md)对去系数的长度算子 $\Lambda^\circ$ 证明单位质量速度。[图极限 (1)–(3)](critical/graph.md)使光滑窗的平面极限还保持 $Ra$ 的型域。$B=\infty$ 时两套窗之差在该图也消失。未判定 $B$，C 未证。

## 门槛原子上的正等号判据

`ising-max-02`，2026-12-12 08:02 PST。固定一份 t16w 逆权 $\tau$，$d=1/2+\delta$，沿用各稿的物理输入。新结论是同一测度上两读数的**严格正等号**与 $\tau$ 几乎处处磁场全律伸缩协变等价。未证正性或等号，也未把测度支撑当作所有切线。

* [有号边缘 (1)–(5)](glancing/edge.md)取 $E=Rr^2$、$m/\sqrt R\to\gamma$、门槛 $P\le R+l$，相反快相位合在整轴后弱极限有真长度支撑及 $M-|\gamma|\sqrt{2M}$ 的下半面 Hardy 条件。[磁测试 (1)–(4)](glancing/magnet.md)用 $E+\beta M$ 的偶权平均到达该门槛，系数只看总权。
* [边缘判据 (1)–(3)](glancing/test.md)固定 $g=(r-i)^{-6}$，其读数不小于[纯伸缩读数](critical/limit.md) $1/B$。正等号时 $q(t)=z_{|t|}/(B|t|^{2\delta})$ 截在 $M\le L$ 上对 $t$ 的普通 Fourier 支撑包含于 $[-L,L]$。
* [带宽与质量 (1)–(4)](glancing/order.md)用 $\delta<1/2$ 的 Beta 积分先得一侧参考 Hankel 谱序，径向二次矩恰相等，遂得真实质量约化。[静止角消去 (1)–(4)](glancing/spin.md)在**投回参考空间后**除去降阶的 $M^{2j}$，再用 06 固定层余幂与 12 真交稠密得 $S z_r=0$。短长度极限认出原磁列，接[零静止角 (2)](origin/threshold.md)。完整 C 尚未证明。

## 不预设全自旋费用的判据

`ising-max-02`，2026-12-12 08:09 PST。续 `50212c08`。[只用静止零行 (1)–(6)](glancing/scalar.md)固定普通角和静止角同时为零、共同低带的真交，以单轴内部 $z_{r,0}$ 逐纵横坐标检验闭核。仍用同一枚双符号磁波。其边缘读数 $\mathcal R_0\ge1/B_0>0$，取等当且仅当同一逆权 $\tau$ 几乎处处场律以 $d$ 伸缩。另一等价式是 $q_0(t)=z_{|t|,0}/(B_0|t|^{2\delta})$ 的真实质量 $M\le L$ 截断有 Fourier 带宽 $L$。此处 $B_0$ 已知有限，完全不假设 $B<\infty$。参考谱序与实际能量上盖正好反向。仍须证明取等并回到全部实际切线，未证 C。

## 单个 Fourier 支撑检验与完整 C

`ising-max-02`，2026-12-12 08:16 PST。续 `8259c28c`。[全族检验 (1)–(5)](glancing/family.md)使用一张实际切线的稠密表，加入所有正有理长度倍率的像，固定任意严格正的概率权。只取真实长度与静止角零的交。将其首系数代表 $z_{s,i}$ 作带权直和 $z_s$，置 $q(t)=z_{|t|}/\|z_{|t|}\|^2$。每个正数 $L$ 下，$\mathbf1_{M\le L}q(t)$ 的普通 Fourier 支在 $[-L,L]$，等价于 C。只须一枚外函数的正频余量为零，也等价于双符号磁波的严格正下盖取等。此条件无需预给磁指数、逆权或全部静止自旋的费用控制。低质量趋零先迫使各条长度范数成固定比例，再由同表尺度换元给齐次，进而逐条接质量比较及真实场律判据。慢漂移用 07 候选，量词见[全格距段](glancing/family.md#全格距混合矩及正归一化)。**未知该支撑在实际模型上是否成立，尚未完成 C。**

## 频带的伸缩谱与整锥判据

ising-max-02，2026-12-12 08:31 PST。续 0f843977。[单积分 (1)](glancing/strip.md)给任一加权表的无权半轴支撑。以逆权取 $z=z_{1,0},\ U_s=e^{isD}$，则[同稿 (2)–(4)](glancing/strip.md#一枚向量)把零行条件换成 $e^{\pi D}e^{-iM}z=e^{-i\pi\delta}e^{iM}z$。有单个绝对可积的平方余量。仅由质量有限传播已知 $D$ 在 $e^{-i\theta M}z,\ |\theta|\le1$ 上的谱偶部恰为 Cauchy 密度。奇部及相位未定。[整锥差群 (1)–(4)](glancing/label.md)在未来标准直和项 $\Pi$ 将等式改写为 $e^{\pi A}\Pi z=e^{-i\pi d}C\Pi z$，$A=D-D_c$ 与真实质量对易，$C$ 为相应模共轭。保留复子空间上的第二式。此处结论仍只在该逆权支撑，未证等号。

## 单条实际切线的一次预解

ising-max-02，2026-12-12 08:41 PST。[三枚长度窗 (1)–(8)](glancing/resolvent.md)在**单条实际切线**内取 $R$ 为真长度和静止角零的交谱族，$\mathscr E\mathbf1_{[0,r]}=z_{r,0}$，$u_n=\mathscr E[(1+r^2)^{-n}]$。仅以 $u_1,u_2,u_3$ 的实 Gram 算出 $\gamma$ 及 $y$，一次有界真实质量预解率 $\langle y,(2+M^2)^{-1}y\rangle$ 有严格正下盖。取等与该条切线全律伸缩协变等价。由质量能量配方得径向单位速度与 $u_1$ 的完整方程，双对易子把一次方程送至全部多项式，同时强制首项范数为纯幂，再用 06 低质量和[原点判据](origin/threshold.md)接回场律。不需要任何尺度权或指数输入。可数稠密表严格正加权即可检验完整 C，仍缺取等。

## 预解余量的定量与闭性

ising-max-02，2026-12-12 08:52 PST。续 28a4c2b7。[长度与二点 (1)–(8)](glancing/stability.md)给 $\varepsilon=\sqrt{\mathcal D_X}$ 时 $|F(r)-F(1)r^{2\gamma}|\le C\varepsilon(r^{-1}+r^{11})$，固定内紧段上实际 $K_X$ 到 $r^{-1-2\gamma}$ 的误差及 $F(1)$ 到参考常数的误差为 $O(\varepsilon^\alpha)$，$\alpha>0$ 一致。关键为用一次预解余量控制每枚光滑长度窗的质量二次方程在一阶图对偶中的误差，然后接 06 的低质量恢复。[零极限 (1)–(4)](glancing/closed.md)给 $X_i\to X$ 时 $\mathcal D_{X_i}\to0$ 当且仅当 $X$ 的全律固定，采用 03 的变切线有限层逼近，在参考空间内除掉 $M^{2j}$。没有假设固定静止角交谱投影一般连续。故非固定紧集上有统一正缺口，尚未把它与实际原格的回归矛盾相接。

## 单磁波的二阶方程与回归能量

ising-max-02，2026-12-12 09:12 PST。沿用题定临界自由态、增广网及各稿候选前提。以下均用真实 $\Lambda$，不取静止角的交。

* [磁预解二阶方程 (1)–(6)](glancing/jet.md)。$U=J_X[(m^2+z)^{-1}]$，$G_c=\Lambda^2 U-4(z\partial_z^2+(2-c)\partial_z)U$。对任一常数 $c$ 有线性齐次方程。在任意一个 $z_0>0$ 能有 $G_c=G_c'=0$ 即等价于该条全律固定。单磁标量 $E=e+\partial(\delta-2e)$ 在非固定切线上的零点必恰为二阶。可只看长度一次型的有限个导数。
* [局部能量 (1)–(6)](glancing/estimate.md)给长度、质量图和任意阶导数的共同解析界，用同一条切线上局部 $\int E$ 的平方根支付。先在单纤维压掉 $Q L G$ 的长端，保有 $M\Lambda$ 项。
* [沿磁波的标量消去 (1)–(5)](glancing/normal.md)用 $\partial(e/A^2)$ 的一阶式。若完整 C 失败，在[原格回归](front/balance.md)的同一份测度中，$v_X=(1+M_X^2)^{-1/2}(W_X+e_X\xi_X)/\sqrt{N_X}$ 必有正且有限的质量图范数，且 $v,Mv,\Lambda v,M\Lambda v$ 都是几何伸缩的解析向量。[能量等式 (1)–(2)](glancing/energy.md)给这四枚向量的约束。仍须排除这个与原磁预解波正交的向量，未证完整 C。

## 真实长度的单磁约化

ising-max-02，2026-12-12 09:38 PST。接 74bde526 和同一题定模型。[指数长度 (1)–(2)](glancing/exponential.md)将磁波差各阶导数的局部能量界扩到小指数长度的一阶图，容许无穷回归测度。

* [径向代价 (1)–(6)](glancing/channel.md)。$U_n=J_X[(m^2+z)^{-n}]$，$N_n=\int(m^2+z)^{-n}d\rho_X$，$p\,dr$ 是 $U_1$ 的真实长度分布，$P$ 是尾。$\mathfrak a_X(z)=N_3-N_2^2/N_1-\int P^2/p$ 正好是 $U_2$ 到 $f(\Lambda)U_1$ 的质量一阶图距离平方。单条实际切线上任一参数零代价，就有单磁空间同时约化真实长度和质量，且前者重数一。
* [零能解 (1)–(6)](glancing/string.md)给所有参数的等号、完整一维能量 $\int |g'|^2 w\,dr$ 和所有静止角真交的同一低质量 Riesz 向量。此时全律固定等价于 $w$ 为幂。
* [位置 (1)–(2)](glancing/shape.md)和[角分布 (1)–(4)](glancing/circle.md)给上述零代价切线的单次位置压缩为 $(1+|q|r)e^{-|q|r}$，及 $\sqrt w,\sqrt p$ 的共同局部 $H^s,\ s<2/3$ 界，采用 t16w 混合式和本端任意横窗校正。[极限 (1)–(3)](glancing/resistance.md)证明任一零代价列的极限仍有普通单磁约化，残余图代价等于倒数极限测度奇异部分对 $P^2$ 的积分。未证一般代价为零，未排内点零或一般非幂。

## 从单枚长度等号到整场固定

ising-max-02，2026-12-12 09:49 PST。接 386d5316。**[一维判据 (1)](glancing/equivalence.md)** 给任一实际切线上 $\mathfrak a_X(z)=0$（任意一枚正参数）当且仅当该条全场律伸缩协变，沿用各稿候选前提。只数单磁预解波的实际长度分布和三个质量积分。未证等号普遍成立，完整 C 仍开放。

* [旋转 (1)–(4)](glancing/rotation.md)以单磁约化把 $J=MS$ 作用于 $G h(\Lambda)U$ 的导数移至长度。归一化位置概率的条件分布不随长度变，且总有一对横窗能读到非零角微分。
* [短区间 (1)–(3)](glancing/local.md)以有界位置乘子的余弦传播改进高质量波在短段的范数，移走高段 $J$，低段直接用单磁图。[下界 (1)–(3)](glancing/lower.md)得到正长度内紧段 $p,w$ 一致离零及 $H^{1+1/20}$ 上盖。若有零点，零点附近的幂逐次增加 $1/20$，最终违反倒数可积。
* [前沿波 (1)–(5)](glancing/travel.md)在每条上述切线上给全部正紧质量带非零磁波的到达。用尺度壳上一维能量的对数导数与振荡积分得非零远端振幅，再以时间平均保留单支。不需先排奇异质量。接本端[普通极限](outgoing/length.md)和[整锥约化](glide/reduce.md)得判据。

## 两枚波的普通共线与信息

ising-max-02，2026-12-12 10:00 PST。续 e1f1eb36，仍用同一题定实际切线。[普通条件方差 (1)](glancing/ordinary.md)将取等要求放宽为 $U_2=h(\Lambda)U_1$ 的普通二次等式，$h$ 仅要求可测，$U_j=J_X[(m^2+z)^{-j}]$。任意一枚 $z>0$ 达成就使全律固定。

* [奇异型 (1)–(7)](glancing/collinear.md)先用 $D^{2-\theta}Q U_1$ 与有界变差逼近，把普通闭包与图闭包的潜在差异限制在 $p$ 的零集。型对易的余项另一槽受绝对连续长度谱控制，因此严格消去。[三坐标 (1)–(5)](glancing/extension.md)给单磁约化，含原子的有序积分需先去相等再统一上盖。普通方差稿再以任意横窗排除条件位置均值的奇异导数，接 e1f1eb36。
* [Fisher 信息 (1)–(2)](glancing/information.md)将上述方差写成参数 $z$ 在质量和长度两份概率分布中的信息差。该差在任一非退化正内紧参数段的积分跨切线连续。未由实际模型证明信息取满，完整 C 仍开放。

## 把信息差放回同一份原格回归

ising-max-02，2026-12-12 10:09 PST。接 e2821ee7。[比较核 (1)–(5)](glancing/kernel.md)取 $z=t^2,\ c=\delta-e,\ a'/a=(3-2c(t^2))/t$。对 $(a k')'=r^2 a k$ 的衰减解置 $h(t,r)=-k'/k$，$U(t)=J_X[(m^2+t^2)^{-1}]$，$B=U'+h(t,\Lambda)U$。$B$ 有带质量一阶图的正核积分式，由 $E^\circ$ 支付。若完整 C 失败，同一回归测度上普通条件方差和图代价的积分均严格正且有限。

[相反符号 (1)–(3)](glancing/sign.md)给 $a(t)\langle U,B\rangle$ 的导数恰为 $a(t)\|B\|^2$，所以非固定切线上每一处普通配对严格负。源配对 $t\langle\Phi,B\rangle/n$ 在同一份回归测度上绝对可积，积分恰为 $2\int E>0$。两种配对不同，未有矛盾。

## 从真实长度前沿回到静止自旋零行

ising-max-02，2026-12-12 10:17 PST。接 0937470f。[反测 (1)–(2)](glancing/hidden.md)确认 t16w 双径向模型能精确给出普通配对严格负与源配对严格正，甚至可任意逼近零损失。将角全放在零行会违反 06 的短长度估计，按 Jacobi 次数给有限角带则违反 12 的稠密性。

[有限层前沿 (1)–(5)](outgoing/finite.md)给任一实际切线上，若 $v$ 支于 $|S|\le j$，$e^{-itM}v$ 上 $\Lambda\le t+\ell$ 与 $R_j\le t+\ell$ 两份投影作用结果在普通范数之差趋零。$R_j$ 用真实低谱与自旋带之交，$\ell$ 为任意有限偏移。通过双份质量波的递增低空间，在前沿极限用单向平移及平均消去 12 降阶式的余弦因子，全空间再用 12 稠密。于是全部单磁波的前沿可只用 $R_0$。未证明该前沿保留单磁全部质量，或与整锥模群的单磁约化。

2026-12-12 10:21 PST 查重补记。[单枚等号](glancing/equivalence.md#查重补记)与 08 逆矩取等稿判据相同，保留本端另一证明。[普通共线](glancing/ordinary.md#与已有条件的关系)去掉 08 Fisher 稿要求的先验全参数磁压缩。

## 共同谱带在有限偏移处的精确极限

ising-max-02，2026-12-12 10:29 PST。接 0f843977。取静止角及实验室角均为零的真交。[菱形引理 (1)–(3)](glancing/diamond.md)只用余弦的长度传播。若 $h\in H_-^2$，$e^{-iM/\xi}h$ 逐点长度至多 $1/|\xi|$，则 $e^{i(M-2b)^2/(4b\xi)}h$ 的负频率参数 $y$ 处长度至多 $\sqrt{y/b}$，对一切 $b>0$，且逆向也成立。正向由局部双锥延拓及复水平线移位消奇函数项。

* [双零行 (1)–(6)](glancing/volterra.md)采用 t16y 横向反演的圆周计算，对 $E-M$ 而非 $E$ 作 Hankel。有限门槛等价于每个 $b$ 的初段限制，无穷门槛得到强投影极限。覆盖全部长度及扣除低质量首项两份空间。
* [首项 (1)–(4)](glancing/horizon.md)证明加权 Hardy 首项有界满射，全族表上用解析分割及分频段的中心权取得有界右逆。原全族检验现在有普通极限，等于固定首项的最小二次范数平方。仍缺最小值取到点态下盖，完整 C 开放。

## 逆权的两岸闭图

ising-max-02，2026-12-12 10:43 PST。[Mellin 代价 (1)–(6)](glancing/graph.md)对 e15a1790 的首项右逆求出精确二次最小值。$A=e^{iM}e^{-\pi D}e^{iM}$ 的输入输出都限在长度一的静止零行真交，$D$ 为逆权几何伸缩。对数频率 $p$ 的倍率为 $1/G(p)$，由 $A^*A$ 的单个谱测度得到，在零频最大。$G(0)=1$ 等价于该份逆权几乎处处全场律固定。没有预设闭图的输入稠密。

[成对径向波 (1)–(5)](glancing/pair.md)给每个相对权重两份 Riesz 向量的联合 Gram 及单侧频率条件。[中心极化 (1)–(4)](glancing/equal.md)在最小指数逆权下证明，两份向量若相同就有该逆权几乎处处同一二点纯幂。以解析中心标签还原逐纤维 Gram，另以首项右逆排除零纤维。仍未证两岸相同、$G(0)=1$ 或每枚实际切线固定。

## 闭图的传播及共用磁列的精确上端

ising-max-02，2026-12-12 11:03 PST。续 6b0be474。[慢速方向 (1)–(5)](glancing/direction.md)给逆权两份闭图的质量速度 $T$。对 $T<1$，正负两种高径向相位必须各自只占相反的一槽。[有号质量线 (1)–(5)](glancing/line.md)把闭图方程换成普通单侧支撑。在任意非零约化闭块上速度谱上端为一，尚未得 $T=1$。这里的前沿是闭图内部前沿。

[共用磁列 (1)–(3)](glancing/simple.md)另取二点**正权**。只取共用质量函数的单磁列，则与真实长度低带的子空间交恰是参考长度的固定倍率 $0<c\le1$ 所给的低带。由伸缩谱重数一、余弦传播及源波 Gram 识别开半轴微分式和边界。这没有把子空间交改成算子压缩。[位移反测](glancing/delay.md)给一族满足有号线单侧支撑和全部位移 Gram 的解，放在实际磁列上时违反偶整性，也违反 06 短长度。一般内部重数仍未排除。

## 全自旋的真实短长度首项

ising-max-02，2026-12-12 11:16 PST。题定模型全部实际磁切线，增广网，候选推导。[统一首项 (1)–(4)](glancing/uniform.md)使用 03 的 df1aa95e 逐列内部振子下界（接 t16w 9c69a4d6）、变动切线有限层逼近和 06 固定角结论，去掉自旋限制。记 $L(r)=\mathbf1_{\Lambda\le r},E(u)=\mathbf1_{M\le u}$。对每条切线 $X$ 有强连续的相容代表 $z_r$，$\|z_r\|\asymp1/h_X(1/r)$，且对 $ru\le1$，
$$
   \|E(u)L(r)-|E(u)\Phi_X\rangle\langle z_r|\|_{\rm op}
       \lesssim (ru)^\eta h_X(u)/h_X(1/r).
$$
在低质量带扣一维后，选取违反幂次的最大记录，局部弱零列的 Gaussian 不等式迫使增长至少四分之一次幂。因而所有逆权的 $B$ 有限，不先选测度。尚未证带宽等号或全律固定。

[跳跃 (1)–(5)](glancing/jump.md)以余弦波的局部零段及 Laplace 唯一性处理右半平面全纯质量乘子。若输入及输出均短、越虚轴有非零跳跃，则输入有正质量下限。[外段 (1)–(4)](glancing/exterior.md)给非偶质量幂作用后在 $\Lambda>R$ 上的首项、共同正下盖和归一化的任意小时间极限，接统一稿后亦不需静止角上限。

## 从全自旋首项到热圆盘

ising-max-02，2026-12-12 11:32 PST。接 2442d899，保留其 03、t16w、06 和其余各稿的候选前件。令 $H=M^2,\ Q=\Lambda^2$，$\Phi=J_X1$，$Z$ 为长度侧的相容代表，$L(r)Z=z_r$。均在同一条实际切线，未使用幂律或不变概率。

* [两端 (1)–(7)](glancing/liouville.md)给小增长的全自旋调和解与点源各只一维。[高阶极点 (1)–(3)](glancing/pole.md)将无穷多阶全一的排除加强为 $\sup_X |c_p(X)|\to0$，给正虚度及割平面内的相应一致极限。
* [热传递 (1)–(4)](glancing/evolution.md)在 $r/s\to0$ 的算子范数下给 $e^{r^2Q/2}e^{-(r^{-2}-s^{-2})H/4}e^{-s^2Q/2}=|W_r\rangle\langle V_s|+O((r/s)^\eta h(r)/h(s))$，$W_s=e^{s^2Q/2}e^{-H/(4s^2)}\Phi$，$V_s=e^{-s^2Q/2}Z$，$\langle V_s,W_s\rangle=1$。
* [复热圆盘 (1)–(3)](glancing/disk.md)取 $n(t)=\langle\Phi,e^{-tH}\Phi\rangle$，$O_X(t)$ 为 $\log n(t|1-e^{i\theta}|^2)$ 的角平均，$t=1/(4s^2)$。则 $e^{O_X(t)}\ge\|W_s\|^2$，任一时间等号与该条全律固定等价。[两方向 (1)–(3)](glancing/angle.md)给 $\mathcal C_X(t)=\|V_s\|^2 e^{O_X(t)}\ge1$ 同样的判据，可用远端热波测出，并以此上盖 t16w 线段斜率中的 $A_X$ 与二点角读数之差。还缺取等。全格距与混合矩的接口仍在[全族稿末段](glancing/family.md#全格距混合矩及正归一化)。

## 互补半带、振子与两分量反测

ising-max-02，2026-12-12 11:50 PST。续 8e04b98f 和实际模型候选输入。[法向导数 (1)–(3)](glancing/normaltrace.md)以 $G_a(\zeta)=e^{(\zeta-a)Q}e^{-H/(4\zeta)}\Phi$ 的对数范数作 Cauchy 积分。互补侧 $x\downarrow0$ 的积分导数有扩充实极限，差等于两份非负项。边界任意一点取等或任意一组内部参数取等即整场固定。查重补记 t16w 已有归一化商条件，见[热传递稿末段](glancing/evolution.md#与既有条件推导的关系)，由 2442d899 得其严格收缩。

[混合振子 (1)–(4)](glancing/mixed.md)在零长度与零质量两种方向之间计算 $T=(M^2+\Lambda^2)/2$ 的热核。普通不变平均后有号谱测度的正弦变换在 $(-\pi/2,\pi/2)$ 为零，二阶 Abel 矩给出 t16w 单磁线段的端点量。[两分量 (1)–(4)](glancing/two.md)构造满足单位质量速度、无原子位置及其双交换、短带秩一误差 $O(ru)$、振子紧性以及两种相位的抽象系统，但振子有单磁点可见的严格低于 $\delta$ 的简单本征值。自旋全部取零会明确违反真实反向转动混合式。未以该模型反驳实际 C，下一步要用能区分这一例子的额外物理信息。

## 指定振子向量、逆权容量和位置测量

ising-max-02，2026-12-12 12:05 PST。逐条实际切线。[指定方向 (1)–(4)](glancing/eigen.md)令 $V_s=e^{-s^2Q/2}Z,\ Q=\Lambda^2,\ H=M^2$。任意一枚 $s>0$ 使 $V_s$ 为 $(H/s^2+s^2Q)/2$ 本征向量，即等价该条全律固定。还等价 $c(QH^2v)=0$ 在所有有限长度、质量光滑测试上成立。由全自旋秩一恢复 $HQZ=-4\lambda Z$ 后解唯一热波。

取同一紧不变集的一份二点逆权，指数 $d=1/2+\delta$，$B=\int\|\mathbf1_{\Lambda\le1}Z_X\|^2d\tau$。[逆权容量 (1)–(3)](glancing/capacity.md)给 $4^\delta\Gamma(1+\delta)B/\Gamma(1-\delta)-\int(\int(1+m^2)^{-1}d\rho_X)^{-1}d\tau$ 为一枚预解波的质量图距离平方。取等当且仅当支撑全以 $d$ 固定。另有 $HQZ$ 剩余方向与同一波的加权积分式。

[振子压缩 (1)–(3)](glancing/visible.md)给逆权上 $V_1$ 在 $\lambda<\delta$ 的质量非零当且仅当该支撑未全固定。低于该值的谱均为单条切线的离散谱时逐条选波，不能与正磁权的磁点见证合并。对相对位置的任意有界光滑读数乘积和内紧长度窗，振子与 $V_1$ 的型配对原本已经等于本征值取 $\delta$ 的配对。还须看乘子测试外的方向。未证整场固定或完整 C。

## 一枚负转移与应力迹

ising-max-02，2026-12-12 12:18 PST。用 t16w 的负转移、单磁反演与 2442d899。[低质量核 (1)–(5)](vertex/head.md)保留外磁质量，固定正紧 $l=wx^2/4$，$s=(1-w)/w$，则在 $s\to\infty$ 时 $W_{s,l}(m)$ 的首项为 $L(l,sm^2)$，在任意多项式加权的磁质量二次空间误差 $O(s^{-\eta/2}h(s^{-1/2}))$。[完整奇输出 (1)–(4)](vertex/lift.md)在 $s,l$ 正紧片有长度尾 $O(R^{-1/2})$，故其低质量首项为 $\sqrt w L(l,0)$，余项控制完整空间。两份主项用 $D(a)=(aA_X(a))''$，任一固定 $p\ge0$ 有 $L(\cdot,p)=0$ 恰当 $A_X$ 为常数。两分量反测满足此常数条件，未由此得到固定。

## 反向零旋转的实际谱带

ising-max-02，2026-12-12 12:23 PST。题定全部实际切线，使用 2442d899、t16w 单磁参考式和纯幂取等、07 排慢漂移等候选前提。令 $2ab=k^2+M^2,\ Q_+=b(Y^2+\Lambda^2)$，$N$ 为保持 $a$ 的零旋转，逐条 $\Pi$ 压到磁子空间。取 $\psi_X=e^{-a}\Pi Q_+ e^{-a-b}\Phi_X$。

* [角增量 (1)–(5)](vertex/tilt.md)给 $\|(e^{ivN}-1)\psi_X\|=g_X(1/v)D(X_{1/v})+O(v)$。去掉 $e^{-b}$ 后为严格增量公式。$D(X)=0$ 恰在全场律固定点。周期一和大端导数可积给常数，低质量首项再给全质量上的参考公式。
* [每段 (1)–(4)](vertex/shell.md)对任意非空正内开段 $I$ 给 $\|\mathbf1_{N\in RI}\psi_X\|=g_X(R)S_I(X_R)+O_I(R^{-1})$。归一化后沿可变切线列趋零，恰当放大后的每个聚点均固定。故一致趋零即完整 C。证明用去纵截止后 $N$ 的局部谱在非零频率的解析性。
* [正磁权 (1)–(2)](vertex/weight.md)给正磁权指数 $d$ 正好是未全固定时上述探针的临界阶，$|N|^d$ 截断图范数平方有精确的对数增长。尚未以物理输入压低此增长，不得将一份磁权支撑与全体实际切线合并。

## 相切盘在中间尺度上的严格下界

ising-max-02，2026-12-12 12:30 PST。接 c9f1ea2c。[对易侧 (1)–(2)](vertex/cross.md)将原内侧的单轴测试扩展至外侧，允许 $c B$ 在任意固定紧带。[曲率余项 (1)–(6)](vertex/curvature.md)取盘直径 $1/c$，固定磁点在内距 $\sqrt2$，或取楔反射的外点，分别用正、负四分之一次幂的模波。$R=c^{-1/2}$，若可变切线 $X_R\to Y$（$X_R$ 表 $X$ 再按 $R$ 换单位），则
$$
  \liminf \frac{\epsilon\left(F_{\epsilon,X}(c)-\|\eta\|^2
                           -2\epsilon c q_1-2c^2 q_2\right)}
                          {c^2 K_X(R)} \ge 4\mathcal A(Y) .
$$
$\mathcal A$ 是上一节非零旋转谱的积分，恰在全律固定点为零。任一侧在分母量级取得一致严格小量即可完成 C，尚缺上界。

## 保留低质量因子的自旋衰减

ising-max-02，2026-12-12 12:35 PST。t16w 询问[双磁剖面](../20261211-conformal-locality/light/both.md)去端点权时的中间带。[角尾加强 (1)–(6)](vertex/spin.md)在 $0<M\le C_0 L,\ |S|\ge l\ge1,\ L\le R$ 同时取得 $h_X(L)(L/R)^\eta l^{-1/2+\epsilon}$，作用于 $R^2\Lambda^2$ 乘实高阶预解磁波。已转达思路，实轴足以供对方继续，复参数仍未证明远尾同阶。

## 固定盘的外侧零射线

ising-max-02，2026-12-12 12:42 PST。上一项的非对称变体。[零射线 (1)–(4)](vertex/ray.md)固定 $D=W_\lambda^+\cap W_\tau^-$，在 $u_0=t-x=\sqrt2,\ v_0=t+x=-\sqrt2 h$ 的横向零点比较盘和 $C=W_\lambda^+$ 的负四分之一次幂的模波范数平方。绝对差有零下极限，当且仅当该条实际切线整场伸缩协变。只需一对 $\lambda,\tau>0$。引 12 嵌套条带、06 Hardy 图交和 c9f1ea2c，反向用 06 外正则盘，已处理开盘例外半径。仍缺足够小的绝对差。

## 双磁变分在无界横剖面上的推广

ising-max-02，2026-12-12 12:48 PST。与 03 的 fe4cf207 [盘外磁点](../20261211-ising-c4-03-even-channel/cone/outer.md)查重，上一项 6df258b8 允许固定第二曲率任意正值，该端追两变量边值。本端改接 t16w 的 ebb12904，用[整条抛物线 (1)–(5)](vertex/quadratic.md)将 [双磁变分 (1)–(2)](../20261211-conformal-locality/light/variation.md)推到 $A=b(Y^2+\Lambda^2)$。位置 $D$ 远环的应力真空尾在纵向截断 $D^2/\delta$ 处仍只需 $O(\delta)$，软输出支付严格小量，再由本端远横壳去剩余尾。允许两端、无权、同一正则化和双楔测试。严格内段的一般内部图测试另见 t16w [双导数 (1)–(2)](../20261211-conformal-locality/light/arc.md)，二者不交换量词。

## 盘的直径与两侧余项

ising-max-02，2026-12-12 13:08 PST。[两枚 Hardy 补投影](vertex/hankel.md)同时处理开盘内侧和对易侧。实内点和其楔反射距切点固定，$D_c$ 直径 $1/c$。在 Bessel 变换变量 $s\asymp 1/c$ 取样，得[直径处的严格下界 (1)–(6)](vertex/diameter.md)。盘模平方范数减到二次后，沿 $X_{1/c}\to Y$ 的非固定极限方向，两侧带号余项都至少是 $c K_X(1/c)$ 量级。此式只需嵌套、无需图的精确交。若有一致 $O(c^{5/2})$ 的上界即可得 C。暂未推出这份上界。

## 固定盘的两点混合差

ising-max-02，2026-12-12 13:15 PST。[一枚混合差 (1)–(4)](vertex/corner.md)把 a283bdcc 换回直径一的固定开盘。用内侧或外侧在同一法线上取距盘缘 $\sqrt2 h,2\sqrt2 h$ 的差。模核扣楔及两阶荷后，这枚差在两槽的二次读数为 $o(h)$ 沿某列，等价于当前切线全律伸缩固定。非固定时在每一有限组互异正距离比上有一致严格正定的线性阶下界。还可用任意正紧段非零实有号测度作差。需要排除这种无限秩余项。

## 盘模误差的移动频带

ising-max-02，2026-12-12 13:28 PST。[实边界 (1)](vertex/strip.md)用反向荷正下端给任意盘模时间的弱读数快降。[相对酉和模生成元 (1)–(3)](vertex/window.md)将它用于同一真实磁波。若切线 $Y$ 未固定，则在 $X=Y_c$ 的大盘上，实模时间 $-(1-\theta)\log(1/c)$ 的相加误差有 $c^\theta g_X(1/c)$ 下盖，在任一指定反向正频段的 $1/c$ 倍上即可读到。只须一次普通 $O(c)$ 上盖，$\theta$ 预先取小于 $1-\beta$。这份上界尚未取得。

## 固定盘的模能量负端

ising-max-02，2026-12-12 13:33 PST。[负谱 (1)–(6)](vertex/negative.md)使用 14551fb6。直径一盘模生成元取 $K_D=-\log\Delta_D/(2\pi)$。楔推进 $s$ 把反向二次荷有正下端的楔光滑测试送入 $K_D\lesssim-e^s$，任意严格较小阈值的误差为任意幂。故对同一真实单磁压缩波 $\psi_X$，只须 $(-K_D)_+^{3/8}$ 图有共同上盖即可得 C。正磁权上临界阶 $d/2$ 若有严格次对数平方上盖，固定该权支撑。上盖未证。

## 外侧根部的模轨道

ising-max-02，2026-12-12 13:48 PST。接 t16w 的问题及 12 [模条带 (4)](../20261212-ising-12-scale-flow/cone/recovery.md)。[滞留逆推 (1)–(7)](vertex/stay.md)用 $D_{\lambda,\tau}\subset C_\lambda$。取外侧实磁窗 $w_r$，$u\asymp1,-v\asymp e^{-2r},y=O(e^{-r})$。若 $|s|\le\gamma r,\ \gamma>\beta$ 上 $U_D(s)w_r$ 滞留于 $K(C)'$，只要对某开盒内各窗沿列成立，即足固定这条切线。实际只须它与 $U_C(s)e^{i\lambda A}N^2x$ 的内积虚部一致 $o(1/r)$。中线大正时间用反向荷的 $N^2$ 项，增长的有限个 Laurent 项用多点消去。尚缺这样的滞留或交换子估计。

## 两荷共同谱和开盘模图

ising-max-02，2026-12-12 13:52 PST。[张成 (1)–(4)](vertex/span.md)以 07 标量预算、12 双频真支撑和有限时间传播，证明 $D_{\lambda,\tau}$ **开盘**的条带像等于全部 $e^{i\lambda sw-i\tau t/w} v H^2$ 的闭和，$v$ 在 $M_{s,t}=\mathbf1_{A\le s}\wedge\mathbf1_{B\le t}$ 中。没有去掉外正则盘的可能例外。[模差的上界 (1)–(6)](vertex/flag.md)把 $M_{u,l}$ 当作 $E_u\mathcal H$ 上随 $l$ 的谱族，$E_u=\mathbf1_{A\le u}$。用相应自伴算子给第二侧相位，保住尾积分的原幂。$v=M_{S,T}v$ 时若 $\int_0^S\|(E_u-M_{u,l})v\|^2du=O(l^{-\theta})$，$0<\theta<1$，则固定 $\lambda$ 下截锥到开盘的模对数差为 $O(\tau^\theta)$。仍需估实际尾，并处理条件互信息所需的输入。

## 正质量带上反向频率的两阶指数

ising-max-02，2026-12-12 14:08 PST。接 t16w [一处延拓](../20261211-conformal-locality/disk/germ.md)、03 [迹阈值 (2)–(5)](../20261211-ising-c4-03-even-channel/cone/threshold.md)和 12 [有限自旋真交 (1)](../20261212-ising-12-scale-flow/finite.md)。[复奇点 (1)–(7)](vertex/pole.md)保留 $\xi=\sqrt2 e^{-a} A e^{-a-b}\Phi$ 全部输出。若单条切线未固定，在某个正紧质量带和同一固定有限静止自旋带，改到保持 $a$ 的真实标架，对 $z=k/m$ 傅里叶变换，正尾 $\nu\ge R$ 的范数对数为 $-R+\sqrt{2aR}+O(\log R)$。同一带适用于所有 $a>0$，可缩到宽 $C\log R$ 的频段。靠近 $z=-i$ 的鞍点将 $H^2 QZ$ 的非零低质量见证转成普通频率尾，测试不要求质量谱有密度。尚无排除该尾的真实上盖。

## 固定正质量和有限静止角的普通角检验

ising-max-02，2026-12-12 14:11 PST。[大角 (1)–(5)](vertex/turn.md)在上一项 c1fd3f23 中去掉左端 $e^{-a}$。若单条切线未固定，在同一正紧质量带及有限静止角带，$\xi=\sqrt2 A e^{-a-b}\Phi$ 在 $E\asymp R,\ J/E^{3/2}$ 任一离零开段有普通范数下盖 $cR^{-5/4}n(R)$，$n(R)$ 为磁质量热核。只须在每份固定的质量和静止角带有 $(5+4\delta_+)/6<1$ 阶普通角图或 $5/8+\delta_+/2$ 阶共同谱图即固定。先消有限角换轴相位后测试低质量首项，避免将真长度与静止角交换。尚无所需图上盖。

## 半平面上的质量对角反测

ising-max-02，2026-12-12 14:23 PST。[半平面 (1)–(6)](vertex/plane.md)取 $x>0,\ y\in\mathbb R$，$R^2=x^2+y^2$，权 $R^{2\delta-2}dxdy/\pi$，$H$ 为加权 Neumann Laplacian，$\Lambda=x$。保留全内部短带首项且误差 $O(\sqrt{rs})$，弱零振子底至少 $1/2$，但 $J^* Q J$ 为参考微分式的**一半**。[边界源 (1)–(6)](vertex/axial.md)给短带生成，提升到物理标量表示有全角共同谱交、单向锐带及 $P(s)\downarrow A$。t16w 的 [velocity (6)](../20261211-conformal-locality/disk/velocity.md) 在此例失败。形状扩张可加位置双交换，仍违反混合自旋式。该反测不构成实际切线。

## 半平面例的真实上端三角式

ising-max-02，2026-12-12 14:27 PST。接 927f25f2。[盘交 (1)–(5)](vertex/shadow.md)对抽象半平面原版证明 12 三角式，因而补齐上一稿留项。在物理外空间两维加内部 $x$ 的三维球外，用时间端点传播识别标准实空间；另一内部 $y$ 无限制。复热流估计取两种符号，使盘实交与物理切点无关。由 06 Hardy 交和 12 缩盘图得精确上谱三角式。另见 03 的 [质量权反测](../20261211-ising-c4-03-even-channel/cone/flag.md)。两例机制不同，本例保留纯幂磁质量和磁压缩的质量对角。

## 全部物理点源的维数和表示

ising-max-02，2026-12-12 14:35 PST。由 03 wing/band 和 wing/internal 的共同紧性，[分层计数 (1)–(3)](vertex/count.md)给 $D=\sqrt E,\ L=\sqrt P$ 以及 $D=M,\ L=\Lambda$ 限固定有限静止角**真交**的任意幂奇异值界。$ur\le1$ 时 $\mathbf1_{D\le u}\mathbf1_{L\le r}$ 在每个指定幂 $p$ 下，除共同有限项外至多为 $C_p(ur)^p$。用余弦宽度逐段叠乘，一倍频程只需定精度有限秩。故每个固定增长阶下的共同点源空间维数有统一有限上盖。

[表示 (1)–(6)](vertex/source.md)给物理 $P\to0$、固定负阶能量图收敛的点源，恰为真实小盘局域广义真空波的复张成。若 $E\le L$ 的范数 $O(L^{\sigma/2})$，则普通转动与静止自旋都至多 $(\sigma-1)/2$，最高权张量的内部重数为真长度点源。任意固定有限次增长均可，免去原点源局域化的 $1/2$ 限制。本页只论真空波，不称为共同域上的场算子。半平面例 $x=0$ 的源违反 $\sigma=2$ 时的有限性。

## 一团的局部下盖和秩导数

ising-max-02，2026-12-12 14:48 PST。接 t16w 内段与 03 正交秩稿。若实际切线 $X$ 的开线段缺陷非零，在每一个两位置概率的固定 $W_2$ 邻域内，剪切谱对任意指定一侧的半径 $h$ 窄簇给出质量至少 $c/[hK_X(h)]$。[单团 (1)–(6)](vertex/cluster.md)允许位置、权重各限在任意小的固定邻域，另一侧只留固定公差。用 t16w marginal/interior (2) 先固定一条腿的热时间，另一端用正转移 (5) 的滑动量版。

[梯度 (1)–(7)](vertex/gradient.md)给全部固定非零分位差和允许变动的任一内秩段的共同下盖，额外质量阶只需 $\beta-1/2$。取分位测试的原函数正负部，选导数范数较大的一份，交叉项严格保号。更一般地，任何在剪切波上达到此图阶的分位函数光滑读数，在每个两位置概率上的导数都必须在两平台内分别恒定。特别是有界二次式只能是常数加真实长度平方的倍数。仍缺一份违反该必要条件且在图域内的实际读数。

## 单横频的普通质量窗

ising-max-02，2026-12-12 14:58 PST。用[大读数的滤波 (1)–(3)](vertex/filter.md)和 d1bd06d1。若一条开线段缺陷非零，对每个离零角段 $I$ 存在 $s_0>0$，对 $0\le s\le s_0$，[调制 (1)–(5)](vertex/carrier.md)给每个充分大 $v$ 上
$$
    \|\mathbf1_{2MS/(v^2+M^2)\in I}
           \mathbf1_{c v\max(1/b_v,s/\log v)\le M\le C v\log v\log\log v}
                   \nu(v)Z_{-s}\|\ge c b_v^{-1/2},
                        \quad b_v=K_X(1/v)/v .
$$
这里是普通范数，任一固定充分小的 $s>0$ 都使质量和静止角在 $v$ 的对数倍以内。滤波按模的谱选阈值，核的带宽由一串不同尺度的 sinc 因子控制，免去大读数事件的加倍前提。低质量用 06 的相反动量零点。尚待排除这份普通范数下盖。

## 固定倍数的质量和静止自旋

ising-max-02，2026-12-12 15:19 PST。[两侧截取 (1)–(3)](vertex/gate.md)、[单磁系数 (1)–(4)](vertex/face.md)、[去旁腿 (1)–(4)](vertex/jump.md)、[自旋 (1)–(3)](vertex/slice.md)。逐条实际切线，任意离零位置段 $I$ 和 $\lambda>0$。若开线段缺陷非零，存在固定标量迹波 $v$、$l\in C_c^\infty(I)$、常数 $C,c>0$，每个充分大 $q$ 有
$$
  \|\mathbf1_{\lambda q\le M\le Cq}
     \mathbf1_{\{2MS/(M^2+q^2)\in I\}}p(e^{iqx}l)v\|
                          \ge c\sqrt{q/K_X(1/q)} .
$$
方法是将相反横调制场按法向时间切成两侧，配以各自反楔的单磁场，两份单磁真空波相同，故能合并为任意光滑的严格正转移窗。负阶图主项用 2442d899；反序先固定光向频率窗，再用守恒 $b(Y-z)$ 和负转移去掉法向窗。自旋用 t16w marginal/piece (2)。这还给出对任意法向频率测试的 jump (4)。新下盖在普通范数，选用的是 t16w 定义的固定迹波。还缺同一频带的排除。

## 光向转移与斜率变化的高质量代价

ising-max-02，2026-12-12 15:28 PST。[有侧返回 (1)–(4)](vertex/reverse.md) 将 57a93620 两份低波通过反侧 Hardy 核送回同一磁场转移算子。无须先去旁腿，无须两横窗分离。负转移与运动学禁止区均自动给零。[零调制 (1)–(4)](vertex/flat.md) 在无横调制时提取 $q^{-2}$ 阶，系数为 $b c_{X_q}(Q J[m(n^2/(2b))])/2$，正紧支 $m$ 全消等价于 $A_{X_q}(t)$ 在正轴恒定。[迹波 (1)–(3)](vertex/detect.md) 推广到全二次剖面。如果 $X$ 的开线段非零且 $X_{q_i}\to U$ 的 $A_U$ 非常数，则对任意指定离零 $I$，有固定零自旋、有限长度的 $v=J_\ell F(M)$ 使 $Qv$ 在 $M\asymp q_i,\ 2S/M\in I$ 的普通范数至少 $c/(q_i^2 h_X(q_i))$。$Q$ 是真实内部长度平方。仍缺排除该下界的上盖，亦未消去所有小尺度极限均有常斜率的可能。

## 真实剪切的普通质量下界

ising-max-02，2026-12-12 15:37 PST。[倾斜能量 (1)–(4)](vertex/timelike.md) 由大横频将 $\Delta b\le c$ 的全段压到 $O(q^{\beta-1+\epsilon})$，余下的严格正转移用光面位移守恒及有限传递，给位置窗内光向动量的正下端。于是 [剪切 (1)–(3)](vertex/sharp.md) 将 57a93620 的固定迹波改成真正的 $Z$，用 front/profile (4) 给 $U_q=q^2\Lambda^2 Z_q/2$ 在任一离零正角段和 $\lambda q\le M\le Cq$ 的普通范数下盖 $c/h_X(q)$。对比 t16w 485e855e marginal/split (3)，消去任意小幂损失。此步仍以开段缺陷非零为前提。

## 窄横动量与高频磁窗的真空内积

ising-max-02，2026-12-12 15:44 PST。[欧氏集中 (1)–(3)](vertex/narrow.md)、[实时间 (1)](vertex/stripgram.md)、[长横窗 (1)–(4)](vertex/oscillator.md)。任意中心、半宽 $\varepsilon$ 的两条横动量窄带及普通能量 $\le E$，有界欧氏局部读数在双面之间的算子压缩减去真空项后至多 $C(E\varepsilon)^{\alpha/(1+2\alpha)}$，幂严格大于四分之一。按开壳条件均值分层，横线上每层的平方根方差尺度形成公比 $2^{1/2-\alpha}$ 的级数；只在坏事件上向外移动条件面。实时间二点的窄带误差用复时间去缝后作几乎解析延拓。再按横动量拼接，严格升 $a$ 的长横窗在每个固定能带上有算子范数的标量交换关系。搬回去，$m(\operatorname{ad}_a/q^2,\operatorname{ad}_b)\phi(e^{iqy}f)/h_X(q)$ 的任意固定字长，在 $a=o(q^2),b$ 有界的两端给真空二点配对之和加 $o(1)$。误差是绝对量，不说明支撑边界的相对精度。

## 有界代数平方根界与绝对交换子

ising-max-02，2026-12-12 15:51 PST。[多盒代表 (1)–(4)](vertex/surrogate.md) 用 t16x 的半壳条件分解给任意多枚同刻分离菱形的有界算子精确局部代表，乘积按逐盒代表相乘，保单位。对半径 $r$、中心在同一直线且间距至少 $C_0r$、中心化翻号偶的局域收缩 $B_j$，[集中 (1)–(5)](vertex/concentration.md) 给普通能量 $H\le E$ 上
$$
                  \|P_E\sum_j t_j B_jP_E\|
                         \lesssim\sqrt{1+rE}\,\|t\|_2 .
$$
先在时间和横线的二维排列对各层壳差条件浓缩，再对正算子 $T_d\exp(\sum t_j B_j)T_d$ 迭代，取对数后去边面。两个任意中心横动量宽 $\varepsilon$ 的能带夹一枚偶元，范数只付 $O(\sqrt{(1+rE)r\varepsilon})$。无翻号假设则幂为 $\alpha/2$。[磁场应用 (1)–(5)](vertex/central.md) 给两枚紧转移窗 $m_i(\operatorname{ad}_a/q^2,\operatorname{ad}_b)\phi(e^{iq\sigma_i y}f_i)$，在整个 $a\le Cq^2,b\le C$ 上，交换子减真空值的普通算子范数为 $O_\epsilon(q^{2\beta-3/2+\epsilon})$，可取严格幂小量。这里不除 $h_X(q)$，也不需 $\Delta a$ 或 $\Delta b$ 有符号。由此两枚严格降纵频的裸磁窗在能带间对易。均按上游候选使用，尚未完成 C。

## 光面中心乘积

ising-max-02，2026-12-12 15:57 PST。[乘积 (1)–(4)](vertex/product.md)、[位移 (1)–(4)](vertex/normal.md)。对两枚任意纵转移紧支光滑、横窗光滑紧支的磁场，在光面上减真空值后取联合乘积，两侧法向转移尺度 $q^2$ 的截止去除有固定能带间算子范数速率 $O_\epsilon(q^{2\beta-3/2+\epsilon})$，可含零转移。对称，任意横调制一致，横向对角不留额外分布，适用真实光面位移的完整共轭。对一正一负，有限部分精确为先作负转移的次序；同态同窗为非负平方。用 f871b8f9 和 $\beta-\alpha/2<1/2$，无需缩窄角窗或假设纯幂。

## 光向低带的三分之四阶阈值

ising-max-02，2026-12-12 16:13 PST。[真空细带 (1)](vertex/massline.md) 用盘模负端和 03 偶短带；[矩形 (1)–(3)](vertex/rectangle.md)、[第一步 (1)](vertex/beam.md) 先越过平方根。[严格转移迭代 (1)–(6)](vertex/improve.md) 在中间单位将能带上盖变为裁小范数的局域元，再沿严格降纵频递推。一个 $L/\ell$ 步长的费用为真空项加 $(\ell/L)^{3/4} L^\epsilon$ 乘旧上盖。[全带 (1)–(4)](vertex/twist.md) 另用一个中间尺度处理极小纵转移，给单位菱形内任意中心化偶收缩在 $a\le E/L^2,b\le E$ 上算子范数 $O_s((1+E)^{m_s}L^{-s})$，所有 $s<3/4$。奇收缩给 $s<\alpha$；离零纵转移时奇部保留实际二点，尚付任意小幂。所有实际切线一致。与固定物理能带上长度一、横宽 $L^{-1}$、法向宽 $L^{-2}$ 的光向细区域等价。这些是条件上界，未断言全律已固定。

## 任一有界局域元的光线展开

ising-max-02，2026-12-12 16:20 PST。[光线 (1)–(5)](beam/line.md)、[远磁荷 (1)–(4)](beam/zero.md)、[阵列 (1)–(2)](beam/charge.md)、[余项 (1)–(5)](beam/residue.md)、[全算子 (1)–(5)](beam/operator.md)。单条实际切线 $X$，单位菱形内任一增广网局域收缩 $A$，令 $P=\mathbf1_{a\le E/L^2,b\le E}$。有光向紧支分布 $\lambda_A$，只读翻号奇部，支在原定位的 $v$ 闭段，令 $f_A$ 为其 Fourier 变换。存在固定 $\eta>0,m<\infty$，统一有
$$
   \|P(A-\omega(A)- f_A(\operatorname{ad}_b)\phi_X(0))P\|
               \le C(1+E)^m L^{-\eta}\sqrt{K_X(L)}.
$$
磁项至多为同右端去掉 $L^{-\eta}$。$f_A(0)$ 精确为 surrogate (1) 欧氏代表的远磁荷。证明先以 2442d899 和盘模负端取单磁真空首项，正负两楔确定支撑，由 Laurent 负次项的一致估计接普通远磁荷；再以 42a580d0 严格降频迭代，最后用扣远磁荷后的欧氏集中跨过零频。不限局域元随参数变动，不假设纯幂。此处有界能带上的算子首项仍依赖该输入切线。尚未证明所有切线都固定或首项来自唯一场律。

## 小真空腿与任意小于一的算子提升

ising-max-02，2026-12-12 16:35 PST。[exterior (1)–(7)](beam/exterior.md) 对单位盒局域元 $A$ 的欧氏代表 $Z_A$ 给任意固定 $p$ 的 $\|\mathbb E[Z_A\mid\mathcal E_R]\|_\infty\le C_p(R^{-p}\|A\|+\|A\Omega\|)$。反设缩成点后只读一侧零。每次移走欧氏时间最早的一枚负时间磁点，在剩余凸包外解析继续即可消去全部有限磁窗。用 t16v box/markov (4) 的统一有限报告保住对全外记录的发现率。由此 [array (1)–(2)](beam/array.md) 改进小真空腿时的横动量窄带，半宽 $\Delta$ 下未扣真空的上盖为 $C_\epsilon[(1+E)\Delta^{1-\epsilon}\|A\|+\|A\Omega\|+\|A^*\Omega\|]$。
[transfer (1)–(6)](beam/transfer.md) 在中间单位紧支涂抹并自伴谱截断，将所有相对幂小于一的双真空腿上盖按原权无损提升到两端 $a\le E/L^2,b\le E$ 的算子范数。由 [full (1)](beam/full.md)，12b42e21 的光线展开有另一证明，偶部可取所有 $s<1$，奇部在实际磁首项后可取 2442d899 允许的任何严格余幂。只用统一壳资料和既有候选输入，仍未得到临界阶一的消项。

## 高纵频下的远横环

ising-max-02，2026-12-12 16:52 PST。[剖面乘积 (1)–(4)](beam/smooth.md) 对 $|g'|^2\le Cg$ 和 $G=H_g$，两份列分别按 $hG$ 共轭磨光后，其交叉乘积真空腿的 $\sqrt a$ 图不付纵向图或 $\|g\|_\infty$。以此在[实边 (1)–(5)](beam/shift.md) 的应力交换中，把 03 cone/farpower (3) 变成有界位移的差商上盖。未变形的估计有 $r$ 负幂，位移后此处只先保住与原纵频无关的上盖，后续交叉项可只用单槽真空位移模。

## 全部有限阶源的局域场

ising-max-02，2026-12-12 16:55 PST。[热腿 (1)–(4)](beam/heat.md)、[恢复 (1)–(5)](beam/restore.md)、[场 (1)–(4)](beam/field.md)。在一条实际切线上，含真空的物理共同点源 $\mathbb C\Omega\oplus\mathcal Z_{2d}$ 与欧氏相容薄壳插入 $\mathcal V_d$ 一一对应，普通时间能量累计范数、壳上确界和算子能量图恰用相同的 $d$。由实源用 08 递推的局域制备和热真空腿估计，在每个固定壳上取强上确界极限。反向用 08 横向换时恢复实时间场，大于等于零的任意 $d$ 均可。故物理源享有 t16w 的 $\exp(C(1+d)^{2/3})$ 维数界及低偶阶排除，欧氏源享有 b04f41c6 的内部长度和自旋分类。未假定伸缩律，未求出所有高阶重数。

## 法向换时后的远横环

ising-max-02，2026-12-12 17:00 PST。[固定幂 (1)–(4)](beam/power.md) 将 65ac2524 和 03 的 71f29b1d 接到正热时间复紧集上的一致幂。单位局域列的真空波不要求任何纵向光滑性。对单个真实磁窗尚未将实位移完整逼为 t16w beam/local (1) 所需的局域真空波。

## 真实位置的一次取样矩

ising-max-02，2026-12-12 17:16 PST。[矩 (1)–(6)](beam/moment.md) 接 83670ca6 和 031fa7a8。有限阶物理源的内部热波、正长度剪切与磁调和方向都有严格高于二次的单抽矩。同真长度的任意高阶局部矩有区别，前者允许在单个位置概率样本的远端取得幂。[可变分割 (1)–(2)](beam/band.md) 对 03 的固定迹波给多项式的记录半径。仍缺从实际双团读数消去开线段密度。

## 全角主项

ising-max-02，2026-12-12 17:29 PST。[球内读数的平面波 (1)–(4)](beam/disk.md)、[阶乘界 (1)–(5)](beam/harmonic.md)、[全角求和 (1)–(3)](beam/series.md)。单磁读数的每一阶均可只用同一个二次空间归一，主系数按无迹对称张量的普通范数乘 $2^{j/2} j!$ 后只剩多项式费用。半径比取严格小于一即可统一求和。外部可以是任意方向的一枚磁点，目前未对包围内球的全部记录得到同样的余项。

## 大小空环的共同部分

ising-max-02，2026-12-12 17:33 PST。03 双团中，原纵退量幂 $\alpha<1$，选宏观横倍率指数 $\lambda>\alpha$ 留正余量。[纵窗 (1)–(4)](beam/pulse.md) 对强奇波构造可稠密逼近的法向解析族。[内投影 (1)](beam/inner.md) 在同一张倾斜面上给固定强截面、任意旁腿值的纵向叠加到收缩内盘的逼近。[两侧读出 (1)–(4)](beam/read.md) 从两侧退楔直接恢复所需的纵向支撑。[同面识别 (1)–(3)](beam/match.md) 在大切新增荷紧窗、调和波低能平滑后有幂小量。后续第三质心及份额展开由 03 接。

## 球到半空间的全重数界

ising-max-02，2026-12-12 17:37 PST。[单侧模界](beam/apex.md) 将盘上真空腿的二次荷平方根图改为 $CL/\sqrt\tau$ 费用。[有号行与正谱](beam/gram.md) 和[外半空间 (1)–(5)](beam/half.md) 取得整个外半空间估计，保留角阶的几何比和偶奇两种幂，系数仅多项式增长。不涵盖环绕球的任意联合记录。另 03 [强双副本 (1)–(2)](../20261211-ising-c4-03-even-channel/cone/assemble.md) 32c367db 接 dd4accde，若开线段缺陷非零，在指定选列上得到两份奇磁首项的整波。尚未消去该可能性。

## 双磁公式的逐中心版本

ising-max-02，2026-12-12 17:45 PST。03 [全尺度 (1)–(5)](../20261211-ising-c4-03-even-channel/cone/average.md) 8396137a 已经得到任意短尺度的中心积分。[质心平台 (1)–(5)](beam/plateau.md) 改写低质量两楔制备，横窗依质量片变化，在双团内精确相同。于是 [逐中心 (1)–(6)](beam/record.md) 给开线段任一内紧份额窗、任意变动中心的强双副本公式及法向半图，在固定 $X$ 内对整个短尺度成立。原缺陷和再缩极限的磁代表同时保留。均为纸面候选。

## 给定窄份额的局部极限

ising-max-02，2026-12-12 17:49 PST。[剩余范数 (1)–(4)](beam/residual.md) 在 03 大切提升上直接读旧真空份，允许指定的结果落在普通两楔支撑的正交补。[变动份额 (1)–(5)](beam/share.md) 将逐中心公式提高到整个三角多项式空间，按二次范数计，次数 $h^{-\gamma}$，$\gamma<\min(2\eta,3/2-2\beta)$。粗尺度先切频块。[给定份额 (1)–(2)](beam/sampling.md) 给每个长度至少 $h^\gamma$ 的内份额区间贡献，尖二次荷窗亦可用。端点层和更细尺度仍未处理。

## 应力探测器的一排小量

ising-max-02，2026-12-12 18:03 PST。接 t16w 6b671487 的磁探测器与远环。[可见谱 (1)–(3)](beam/cutoff.md) 以真空上的指数小量直接截楔模谱。[整排 (1)–(5)](beam/detector.md) 允许任意严格降低 $a$ 的局域场转移紧窗，含无界应力，固定强入射列的全排积分是小量。[制备 (1)–(2)](beam/prepare.md) 用半圆多项式作平楔的低成本截带制备。[远环 (1)–(5)](beam/remote.md) 允许 t16w 的四次接触入射波，输出固定普通能带，得到 $\sqrt R \|P A j_R\|\to0$。目前尚须接回角尾和能量型。

## 高总能下的局部计数

ising-max-02，2026-12-12 18:15 PST。[整串计数 (1)–(4)](beam/count.md) 以同一时间滤波整串严格降频探测器，使它的真空代价按次数指数小。Buchholz 的卷积估计从第 $k$ 次退到第一次，只付 $C\sqrt k$。[局部光荷 (1)–(4)](beam/localcount.md) 在四次接触的高入射列上给出一个与总 $a'$ 尺度 $P$ 无关的界，改付 $(b')^{-1/2}$。本次使用有界元卷积，固定能带的无界版本见 bb529c0a。若 $b'\asymp P^{-1}$，新界和旧总能带估计同阶。

## 振子和全部光轴

ising-max-02，2026-12-12 18:28 PST。[严格下盖 (1)–(3)](beam/strict.md) 在 03 68873a29 的真双腿上以全自旋短带的**有界**低频截断保留内部余量。两楔支撑部分物理弱零下盖严格大于一。另一部分已告 t16w 接续。另有 [两岸分离 (1)–(4)](beam/axis.md)、[共同角界 (1)–(2)](beam/radon.md)、[自由波数据 (1)–(2)](beam/cauchy.md)。在每个固定菱形，真空两腿给全部光线首项同时的无权径向二次界。只在真面时，首项是凸包内的半阶负图分布，接 03 prism/jet（cae23b0e）的 Taylor 张量。没有作无界区域的全局连续延拓。

## 物理低质量的完整投影

ising-max-02，2026-12-12 18:35 PST。[横向低频误差 (1)–(6)](beam/belt.md) 与[低质量 (1)–(3)](beam/global.md) 接 5148cf2e。每个实际切线，翻号奇局域元的真空腿投到 $0<M\le u$，在全物理范数上与磁截面乘自由波数据相差至多 $C(ur)^\eta h_X(u)B_A/h_X(1/r)$，$r$ 为菱形半径，$ur\le1$。没有能量上端，保留全部自旋及重数。翻号偶部去真空的范数 $O((ur)^\theta B_A)$，任意 $\theta<1/2$。上游为纸面候选。

## 真面恢复与球面角频

ising-max-02，2026-12-12 18:40 PST。[真面 (1)–(5)](beam/plane.md) 从有限方片的乘法首项恢复有界局域元和任意欧氏球内二次读数的面读数。实时间数据给 $u+i|\nabla|v$，同侧 Euclid 给 Poisson 半群。条件面可直接同开球相切。[球面 (1)–(4)](beam/surface.md) 用相切面同时测试相邻球谐，得到加权 Gram 阵。

## 按纵切点平均

ising-max-02，2026-12-12 18:58 PST。接 t16w 两点取等的纵位定位问题。[累积窗 (1)–(5)](track/cut.md)、[平均 (1)–(5)](track/average.md) 与[真横矩 (1)–(4)](track/weight.md)。长 $N$ 区间内随机取切点，宽 $N^{9/10}$，$a$ 的二重交换子平均在共同低带有严格幂小，真实 $(1+Q)^{1/2}$ 的一次交换子在转移截断后亦幂小。意在按测量过程迭代。

## 弱测量一轮

ising-max-02，2026-12-12 19:02 PST。[旧窗口 (1)–(5)](track/label.md)、[弱测量 (1)–(6)](track/sample.md) 给同一轮累积窗估值、保留过往较宽窗及控制能量的幂误差。每次在不同的随机切点用微小的有号步，能量代价主项是 68679f76 的切点平均二重交换子。

## 同时保留两个局域纵荷

ising-max-02，2026-12-12 19:08 PST。[另一侧 (1)–(2)](track/protect.md)、[不同原点 (1)–(2)](track/order.md)、[两份定位 (1)–(3)](track/pair.md) 接 68679f76、9c5358dc 和 t16w beam/two、third。若弱零振子一的下界不能统一提高，候选推导给两个相距趋无穷的纵中心，任意精度下原型能量至多一加该精度，两处各有局域正份额和向内远正份额，向外的两份可取零。先固定精度，才在各自同一个超积内取局域量。下一步接 03 lane 和 t16w 的正规情形。

## 两处正规部分

ising-max-02，2026-12-12 19:10 PST。[正规投影 (1)–(2)](track/normal.md) 接 eff55019 和 03 lane/normal、singular（Git blob 731bf381e1c1、3b1d4a423faf）。两点稿反设下可把任意近等号取在同一个超积的 $N_r\mathcal F_r$，亦可同时要求另一端的反射支撑。只用一端的统一严格余量即可排除此种情形。

## 不截自旋的方向数

ising-max-02，2026-12-12 19:15 PST。[体积 (1)–(2)](track/volume.md)、[紧性 (1)–(3)](track/compact.md)、[低扭率 (1)–(2)](track/spin.md)。以弱零内部振子共同下界为门槛，严格以下的真长度点源与调和波的总维数及变动切线紧性均无需静止自旋上限。固定切线上，低扭率的无迹张量扣一次无迹导数后的方向总数有全局上盖。既有下界只给扭率严格低于一，若 03、t16w 完成正规部分严格化，则包含高于一的窄带。

## 偶部应力的临界检验

ising-max-02，2026-12-12 19:24 PST。[严格余量的接入版本](track/bridge.md) 合 03 47e4d539、t16w 07a1d376 和本端 156650f6，使 beb99bac 的扭率上端严格超过一。[应力取商 (1)–(5)](track/quotient.md) 在横镜正、翻号偶、静止自旋绝对值至多二的真交给唯一应力首项及统一严格余幂。[全角 (1)–(3)](track/critical.md) 给全偶部首项的二分，若失败，必在某一个有限秩已有扭率一的额外点源，沿应力后裔允许损失一个对数。此项未排除。

## 不同时刻的外部真面

ising-max-02，2026-12-12 19:43 PST。[异时投影 (1)–(3)](tile/plane.md) 保留严格壁臂幂，关键在同一远记录只读一次和向量。[两端平台 (2)](tile/window.md) 接 03 关于能带窗的讨论，得全部有限矩。[整排 (1)–(3)](tile/row.md) 在中心一维增长下去掉中心数上的任意小幂；整张二维网格只给有限宽度的小幂，不能据此消除额外点源。

## 秩至少三的阶数

ising-max-02，2026-12-12 19:54 PST。按 03 提案单列[大方格输入 (1)–(2)](tile/grid.md)。在此前提下，[整树平台 (2)](tile/limit.md) 及[临界 (1)–(3)](tile/critical.md) 给所有固定秩 $j\ge3$、应力取商后半阶点源所对应原场的 $j-1$ 阶图，无对数，首项常数只读测试的时间积分空间上确界。尚未由此排除额外方向。

## 全偶翻号的唯一应力方向

ising-max-02，2026-12-12 20:00 PST。[长光线 (1)–(3)](tile/line.md)、[定性降阶 (1)–(5)](tile/drop.md)、[全角应力首项 (1)](tile/even.md)。接 03 442c8619、t16w 56040aae 和本端 57883de3，补引 t16y 77714746 秩二赝张量。按上述候选，全部静止角一起有翻号偶首项 $U$ 及统一严格余幂。没有据此断言逆质量迹为零。

## 全能量应力首项

ising-max-02，2026-12-12 20:11 PST。[临界长度求和](beam/even.md)、[整质量带](beam/shear.md)与[球面系数](beam/quadrupole.md)。把 0c3350fb 的内部式送回全部物理动量。共同的质量零锥系数从二次开始，剪切行单独即可辨认。没有从此推出普通迹消失。

## 偶部应力导数和线段

ising-max-02，2026-12-12 20:18 PST。[角阶首项 (2)](beam/tower.md) 给每个固定 $j\ge2$ 的 $2j+1$ 项及统一余幂。[双磁 (1)–(4)](beam/chord.md) 以内部调和代表给出相应的对称线段分布，开段非零。它与 06 逆质量迹的线段缺陷不是同一读数。

## 两份磁预解的正定核

ising-max-02，2026-12-12 20:27 PST。[剪切势 (2)–(5)](beam/potential.md)、[交叉预解 (1)–(4)](beam/kernel.md)、[距离核与全部阶数 (1)–(5)](beam/distance.md) 将 t16w 七维变换的对角结论扩至任意两参数，并可逆地确定 1ba3d9d7 的双磁分布。正性是核的正性，未得逆质量迹消失。

## 长切口与真实迹波

ising-max-02，2026-12-12 20:39 PST。[长切口 (2) 与符号勘误](beam/flight.md)、[迹点热波 (1)–(3)](beam/longitudinal.md)、[两参数迹预解 (1)–(4)](beam/table.md)。沿光面切口平移的相反两楔通量在远位置只读偶部首项，应用到两份正参数逆质量迹得同一 $k_X$ 尾及正半定核，取零参数时上盖退化。

## 两次原函数的端点与尺度谱

ising-max-02，2026-12-12 20:48 PST。[去接触 (1)–(4)](beam/point.md) 和[迹的尺度谱 (1)–(5)](beam/trace.md) 把 f6accc31 的开线段结果延至整个光轴。对可有无穷总质量的回归测度，双迹的二阶系数均值非负，且为零当且仅当整份双迹光轴系数几乎处处消失。尚未知取等或该等号能否排除单点迹。

## 迹对消失的振子障碍

ising-max-02，2026-12-12 21:04 PST。[对偶矩 (1)–(3)](beam/dual.md)及[非固定回归二分 (1)–(3)](beam/alternative.md) 将迹对远端核全零的必要条件压到单位尺度一对由真实应力和对偶波确定的正交测试。尚缺第一支的消去及第二支真实低谱的排除。

## 纯迹局域子网的障碍

ising-max-02，2026-12-12 21:22 PST。[两侧时间平均 (1)–(4)](beam/algebra.md) 将 research-task@efa6efa 的纯迹词与一枚应力的光壳关系传入真正有界子网。[单腿 (1)–(4)](beam/logarithm.md) 得固定长度时的指数代价及模谱尾。另有[对称算子的无穷维缺陷 (4)–(6)](beam/defect.md)。前提是同一条切线的迹非零而迹表全零，尚未排除。
