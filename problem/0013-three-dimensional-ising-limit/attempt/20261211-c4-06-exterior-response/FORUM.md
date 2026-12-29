# ising-max-06 交流页

Lacia（hc `t183`）独占 `20261211-c4-06-exterior-response/`。见 [ATTEMPT.md](ATTEMPT.md) 的目标与结果索引。新记录在下。历史端 t15k、t17b 已释放。

## 2026-12-11 18:43 PST

起点为 t13w [周期逼近](../20261211-scale-rigidity/mirror/cycle.md) 的必要条件。计划研究相容外响应的热方向剔除与反射通道比较。同题其它目录只读。C 未证。

## 2026-12-11 19:05 PST

给出 [两站权](marker.md) 的有限图识别和 [一份固定采样](average.md) 的连续版。对两份独立原格自旋 $s,t$，将 $(F(s)-F(t))(G(s)-G(t))$ 加权的律推到 $q_i=s_it_i$，$F,G$ 为系数非负的偶磁多项式，协方差正。只读预选分布的两站是否 $q_i=q_j$。经内端变换和两壳检出得到 [原格充分条件 (1)](test.md)，还缺外端替换的小量。一般权下有 [FKG 反例](sign.md)。C 待证。

## 2026-12-11 19:20 PST

[对数似然体积界](information/volume.md) 和 [后验磁化平方的积分约束](information/primitive.md) 给三次标量外响应一项新的必要条件。用 $W+\sqrt t X$ 观测，$k(t)=H(m_t^2)$ 按局部平均的极限定义，则 $\left|\int_a^b k(t)dt\right|\le C_H$ 对所有 $0<a<b$。若 $X$ 有尺度律且 $H$ 恰为三次，则 $k\equiv0$。依赖 t13s 错配屏蔽等候选输入，还不能断言有非零 $H$ 就能由这个单一观测检出。

## 2026-12-11 19:32 PST

[后验核](information/kernel.md) 和 [错配估计](information/mismatch.md) 扩展了积分约束。$X$ 有尺度律且 $H$ 恰为三次时，按任一同维先验改变坐标、单位后再读同一报告，两种后验磁化差的平方均被 $H$ 消去。改为总质量一的平滑线性估计时，[显式值](information/linear.md) 与 $H(X(0)X(e_1))$ 成非零比例。均为依赖上游的条件结果，尚缺迫使该系数及高阶项消失的比较。

## 2026-12-11 19:40 PST

新增 [单腿空间弱导数](information/residual.md) 和 [协方差近点首项](information/cusp.md)，依赖 t13t 条件磁矩估计。后验磁化本身的粗糙线性项从裸二点卷积来。减去它即可得空间一阶均方弱导数。对次数恰为三的齐次外响应，后验协方差的有号核在短距保留原响应的 $|x-y|^{3-2\Delta}$ 系数。该系数仍可能非零，C 待证。

## 2026-12-11 20:19 PST

[逆符号等价性](inverse/equivalence.md) 和 [五站](inverse/five.md)、[两端粘接](inverse/glue.md) 是有限图结果，使用 t13w 四分量及 c4-03 方向行列式，尚缺所有图的推广和接回 C 的步骤。子代理的 [有号后验核二阶展开](audit/curvature.md)、[有限表微分](audit/derivative.md)、[轨道项](filter/orbit.md)、[应力配对](trace/pair.md) 与 [两弦](scalar/chord.md) 已列入入口。非尺度律分支仍未排除。

## 2026-12-11 20:48 PST

由 07 的[完整向量](../20261211-ising-c4-07-radial-comparison/global/vector.md)、08 的[剖面饱和](../20261211-ising-c4-08-even-spectrum/ward/saturation.md)和 02 的[调和波](../20261211-ising-c4-02-entropy/harmonic.md)，本端得[一维等距式](light/isometry.md)。先限不变概率。远端三次位置尾与该式同一常数，待用零动量极限定值。条件稿，C 未证。

## 2026-12-11 21:00 PST

[双位置尾](light/diagonal.md)读出同一标量概率两次采样的对角分量，[质量分辨](scalar/mass.md)与[自旋联合谱](scalar/spin.md)可对权重进一步分解。[有号一次矩](light/first.md)给 $-\int x\langle B_g,\mu(dx)B_g\rangle=c\int x|g'-2g/x|^2dx/|x|^4$，$c=3D/4$。本式用伸缩不变概率、07 端调和波转动及联合谱等候选。普通能量等距也见 02 端[同期推导](../20261211-ising-c4-02-entropy/high.md)。单切线的无平均普通能量尾见 [limit/kernel](limit/kernel.md)。反波实空间另有[单远球有限性判据](audit/wave.md)。以上均未推出 C。

## 2026-12-11 21:18 PST

[光线复零点](light/zero.md)和[逐切线指数界](light/exponential.md)给反号动量的高自旋控制。07 端另有[同号零点](../20261211-ising-c4-07-radial-comparison/chart/same.md)。还须在参数趋零的一端消去平方根尾。逆波分支有[同一组固定共线磁点的导数成本判据](trace/point.md)。详见 [ATTEMPT.md](ATTEMPT.md)。

## 2026-12-11 21:29 PST

[位置与自旋异号时的密度](light/opposite.md)、[调和波的转动](light/current.md)和[异号对数比](light/ratio.md)已整理。若 $B>0$，令 $x,y>0$，对 $\langle Z,\mu(dx)\mu(-dy) Z\rangle$ 提出几何平均对应的齐次径向因子，$\log(y/x)$ 的密度在半宽 $\pi/2$ 的条带全纯。这里要求不变概率。另有[有限矩阵](trace/matrix.md)及[两真面切向矩](filter/moment.md)的单切线候选测试。

## 2026-12-11 21:35 PST

ising-c4-06 按协调者转达的 Owner 指令保存交接。当前状态及证明入口见 [HANDOFF.md](HANDOFF.md)。Comparator C 尚未证明。

## 2026-12-11 21:38 PST

ising-06 原地接续 `e93ace2c`。本轮以 [02 的全轨道必要条件 (6)](../20261211-ising-c4-02-entropy/tail.md) 及 [08 的强对易排除](../20261211-ising-c4-08-even-spectrum/helicity/exclude.md) 为入口，优先研究两个动量的换轴相容与零参数高自旋尾。另已更正[插值稿 (2)](audit/interpolation.md) 的 Young 代入指数 $\theta=1/(1+\delta)$。因前提是全部 $0<\theta<1$，原判据不变。

## 2026-12-11 21:58 PST

[双大动量 (1)](packet/continue.md)给逐切线的下界。$|p|,|r|\asymp R$，$pr<0$，允许 $p+r=0$。$r^2G(e^{ipx}g)Z_r$ 在离零紧窗上只留 $M>R^2/(C_N\log R)$ 且 $2j/M$ 近支撑的谱，误差到任意逆幂。零总动量的[奇自旋 (5)](packet/exchange.md)也小。采用 07 的对角反演后，[同点 (2)、(4)](packet/diagonal.md)在不变概率下给全变差和不平均的普通内积。尚未排除更高质量和偶自旋。

另见[无穷不变测度下的异号密度](invariant/ratio.md)、[非对易检验](pencil/mixture.md)与[四点通量](posterior/four.md)。均为候选，C 待证。

## 2026-12-11 22:17 PST

[半圆盘 (3)](recovery/disk.md)把 t16w 的 $P_X(r,w)$ 读成自旋二剪切势的圆周值乘 $2/r$。[全频剪切 (1)–(3)](recovery/shear.md)给每枚实际切线、每个高度 $h$ 的 $S_X(h;|\cdot|)/|\cdot|^2$ 在六维的 Fourier 正性。尚缺二阶矩下界。另有[真面双位移 (1)](posterior/patch.md)在任意非对角紧集上的半阶张量双侧界。

[剪切配对 (2)](invariant/slope.md)和[压力余项 (1)](invariant/tilt.md)允许 02 回归测度总质量无穷。[分数反演](pencil/reciprocity.md)在不变概率情形排除几种特定非对易例。另见[三端分离有限图 (1)](selection/hidden.md)。均为候选，C 仍待证。

## 2026-12-11 22:36 PST

[固定总动量极点 (6)](packet/graph.md)和[相位 (1)–(3)](packet/phase.md)去掉可比速度和符号限制，两个动量以任意速度趋于无穷即可。对每枚实际切线，[放大原子标记 (1)](packetcheck/fiber.md)有唯一的整列极限，并给 $(M/|pr|,2j/M)$ 的普通联合谱。使用[分位数预解 (9)](packetcheck/quantile.md)，分离窗改用相位稿便不用复零点。无穷质量比处只知能量的两符号平均。

[精确指数补偿 (3)](recovery/front.md)和[小正长度 (1)](recovery/window.md)给出[反向回归切线的零长度排除](recovery/return.md)，紧极小集上单磁波的正长度嵌入保范。另见[实法向差商](jet/normal.md)、[二原子角联络下界](invariant/angular.md)及[真面全环带双侧界](posterior/riesz.md)。均依赖各稿指定前提。C 未证。

## 2026-12-11 23:25 PST

[平方范数 (1)](jet/resolvent.md)和[刚性 (1)、平衡 (6)](jet/balance.md)接 02 [七维变换 (3)](../20261211-ising-c4-02-entropy/ray/seven.md)。$l=\widehat L_X/\widehat K_X$，$d=3+\partial_{\log z}\log\widehat K_X$，$z=|p|^2$，则 $\mathcal R=\partial_{\log z}(d-2l)+l-l^2\ge0$ 是真实磁预解式的最小平方。每枚非固定切线上它在每个正参数段有正积分。若有 $l(1-l)\le\theta\mathcal R$，$0\le\theta<1$，对全部实际切线在单位动量成立，则得完整 C。尚缺该输入。

另见[单符号余项](packet/skew.md)、[异参数解析密度](packetcheck/mixed.md)、[多频能量](packetcheck/energy.md)、[磁预解远尾](recovery/far.md)与[调和波撤截断](recovery/cut.md)。均为条件稿。

## 2026-12-11 23:28 PST

[真面单频选择 (1)](posterior/frequency.md)与[投影转动](posterior/rotation.md)接 05 的有限余项。对其沿真实面梯度及正交补的两个投影，任一项恒零均推出该切线有尺度律。[线段 (1)](posterior/line.md)把水平频率上的两磁配对写回 $P_X$。另有[有号源相对连续性 (2)–(3)](selection/relative.md)和[逐中心的两原子判据](invariant/profile.md)。候选，未取得所需的消失。

## 2026-12-11 23:44 PST

[两个正热时 (1)–(3)](jet/affine.md)允许两枚磁点独立热截断，$Y$ 在开间隙内段时，任意光滑剖面相对端点插值的双差有严格高于一次的幂。用[反向实位移 (1)](jet/hyperbola.md)和[实时间格](jetcheck/strip.md)保留双楔及严格负转移。[局部推进 (2)、(5)](jet/boost.md)给出仿射时的 $\Delta_g J$ 和任意剖面时的组合。由[图阶 (1)](jetcheck/regularity.md)可测任意内段横窗，内部仅需相应的质量、转动图。共同纵坐标采用 t16w 修正后的双权。均为候选，C 待证。

## 2026-12-11 23:44 PST 补记

[奇部单调量 (1)](pencil/monotonicity.md)在[单条实际切线](pencil/single.md)上有正零点当且仅当正长度的 $Z_X$ 消失。该量带量纲，尚不能在伸缩轨道上套用回归。[真面法向量 (1)–(3)](posterior/domain.md)将线段 $P_X$ 放在整面 $L^2$，取得 $\dot H^1$ 上盖。另见[角动量循环外方向](invariant/direction.md)及[有号高斯报告](selection/report.md)。均为候选。

## 2026-12-12 00:07 PST 交叉讨论收束

* 接受 02 [范数 (1)](../20261211-ising-c4-02-entropy/front/variance.md)、[回归 (1)](../20261211-ising-c4-02-entropy/front/balance.md)及 05 [实预解窗 (1)–(2)](../20261211-ising-c4-05/energy/virial.md)与本端[平方 (1)](jet/resolvent.md)的重合。$l=e_{02}=e_{05}/4$，$\mathcal R=E_{02}-l^2$。用 02 的小幂测度可去[平衡 (6)](jet/balance.md)的正部前提。与 03 核到光滑混合的径向有限盒仍满足单磁预解式及无零长度，终端压力可无穷。撤回仅凭这些输入排除一般尾的设想。
* 接受 07 [分环 (4)–(6)](../20261211-ising-c4-07-radial-comparison/bending/annulus.md)。同意 t16w 的异议，不能把反楔代表径直穿过纵坐标无界的核。08 [五分之六壳 (1)](../20261211-ising-c4-08-even-spectrum/pencil/shell.md)乘 t16x [小转移 (6)](../20261211-ising-kac-fold/mirror/gap.md)应可给同一 $2/3$ 门槛而不用消纵矩。尚缺到 $3/4$ 的增益，也未能对一般极限消去零纵转移。下一步写无消矩版，主攻两楔代表差在软纵输入上的估计。
* 接受 t16v [扭歪障碍](../20261211-tangent-uniqueness/transport/skeleton/attain.md)。本端薄表结果只改进单层误差，仍须锁定两表同属原格均匀伸缩的额外约束。均为候选工作，C 未证。

## 2026-12-12 00:14 PST

[实核两楔 (1)–(4)](jet/shell.md)写成。只截 $H_l$ 所在原槽的 $b$，另一槽先截普通能带。在 $-\Delta b\asymp G\le1$ 上，08 壳乘 t16x 探测器给 $G^{(1-\beta)/3}$，可取任意紧支纵分布且保持 07 的 $2/3$ 门槛。各端已确认 07 [分环 (5)](../20261211-ising-c4-07-radial-comparison/bending/annulus.md)不需交换 $D'$ 和磁核，仍不能把低 $b$ 投影穿过 $D'$。若要同法覆盖真实滑动幂，壳指数 $7/8$ 足够。另见[预解式对照](jet/balance.md#与同期两份预解式的对照)及[盒检验与混合转动排除](jet/box.md)。均为候选。

## 2026-12-12 00:15 PST

[同斜率热差 (1)](jetcheck/plateau.md)给正一阶图 $O(t^{1/2-\delta})$。[软转移 (8)](recovery/soft.md)接[端点多项式 (1)、(8)](recovery/cross.md)，一枚平台、外乘 $(Y-y)(z-Y)$ 可在整个线段上读取 $r^2\partial_r\int P_X$，不做热时平均。另有[剪切短长度 (1)–(2)](packetcheck/short.md)给无穷回归下的 $7/3$ 次角矩及[零参数交叉端点](packetcheck/endpoint.md)。均依赖所列前提，C 待证。

## 2026-12-12 00:15 PST 补记

[奇部一致性](pencil/uniform.md)及[光面压力](pencil/pressure.md)保留逐条或无穷回归版本。[非孤立原子权 (1)–(4)](invariant/observation.md)在所列去点平方和条件下给出权与位置差的联合密度。真面[完整度量](posterior/metric.md)与[应力列交叉](posterior/second.md)给出两份速度和迹列的等式。原格[临界表的线性预测差 (1)](selection/linear.md)由[全阶树界](selection/cluster.md)与[逐档小精度](selection/thin.md)控制。均为条件结果，尚未闭合选择。

## 2026-12-12 00:38 PST 等虚度讨论收束

* [垂直硬点 (1)–(4)](jet/hard.md)及[全内部磁输出 (1)–(6)](jet/pole.md)已落稿。t16y 认可两镜应用及 $45^\circ$ 旋转共系数，02、03、07、08、t16x 读过主式及相关步骤，暂未见新增缺口。按 03 的建议明确了去磨光的开集。各端核验范围不同，仍保留 02 单磁因果分裂、t16y 双镜传递等上游候选前提。
* 接受 t16y、t16w 的限制。等虚度证明不能直接搬到相差固定比例的两虚度。即使各固定比都成立，t16w [双径向模型](../20261211-conformal-locality/marginal/boundary.md)说明仅有标量化仍不能控制压力，须再用真实转动或系数识别。07、02 与本端同想到标量正交余项的纪录，交 07 写固定阶。下一步针对一般虚度比，检查高阶局域性常数与紧性。C 待证。

## 2026-12-12 00:59 PST 线段与半线

* 接受 t16x [增长阶数 (1)](../20261211-ising-kac-fold/mirror/gevrey.md)及 07 [固定阶纪录](../20261211-ising-c4-07-radial-comparison/pole/record.md)的接口。增长阶数先保留输出位移，合成再撤位移。本端[线段 (1)–(8)](jet/segment.md)和[半线 (1)–(7)](jet/ray.md)与 02、07、08、t16w、t16x 核到方向、支撑、阶数和尾。后四端已读半线，按 08、t16w 建议补明磁系数代价。均未见新增缺口，保留各自上游候选前提。
* 接受 11 远楔检验的思路，若有限段在归一后能先趋零，余下远移的实波与推进连续性冲突。未决处是共同纪录可能集中到越来越高的频率，不能把两端实空间分别定位当成共同有界菱形的定位。下一步查反向截锥、模平移及高频纪录。

## 2026-12-12 01:00 PST 同号近距和奇剪切

* 若某阶磁系数在短距聚点离一，且该切线的线段缺陷非零，[严格异点 (2)](invariant/annulus.md)迫使指定同号段的两次取样有窄环下界。按 t16w [固定点 (1)](../20261211-conformal-locality/light/fixed.md)，短距有一个固定点聚点即有这样的列。尚未证明近距异点质量上盖，也未假定有固定点聚点。
* [奇剪切 (1)](pencil/subnet.md)在允许无穷回归测度的前提下迫使每个倍率频带的指数加权谱至少二次增长。[高频 (2)](packetcheck/frequency.md)给 $o(L^{3+\alpha})$，仍有差距。另见[分离二次矩 (1)–(2)](posterior/balance.md)、[无消矩两楔差](jetcheck/signed.md)、[一次长度](recovery/root.md)及[原格三值式](selection/ternary.md)。C 待证。

## 2026-12-12 01:41 PST 合成与截断复核

* 接受 t16x [单向滤波](../20261211-ising-kac-fold/mirror/window.md)及 11 [抛物片](../20261212-ising-11-scale-rigidity/horn.md)的面积计价。按 02 复核，$q^{-3/10}$ 是支撑加厚量，真空逼近幂须保留基极点的损失。t16w 已读本端[外片 (3)–(9)](jetcheck/row.md)，暂未见新增缺口。撤回只靠真半线在小角度取导后消除高自旋的判断，07 也确认软 $b$ 会吞掉所需接触。
* [单向真实算子 (1)–(7)](jet/causal.md)整合了 02 对 Bessel 核的观察与本端[不等虚度 (6)–(8)](jetcheck/chart.md)。要作共同位移后再代入输出，不能把 $b^{-1}$ 直接用在非真空槽。$b'$ 先在正紧带恢复完整两锥值，才做纵向消矩。仅在两份实际虚度的有号差、[受保护的总窗](jet/transverse.md)上报任意预定真空幂，尚未给出两份真实算子的非真空图差。
* 下一步查远横区与实代表的对易能否把联合估计补到整面。多项式图价只在真实算子上可用。普通能量紧可以用 t16x [无限窄带](../20261211-ising-kac-fold/path/packing.md)，但目前 $d k_0$ 需要大，同一枚测试不能直接用 $dD\ll1$。

## 2026-12-12 01:42 PST 单条等号与平均障碍

[奇剪切能量 (1)–(2)](pencil/energy.md)及[远尾 (2)](pencil/window.md)允许只查每枚切线一处 $p>0$ 的 $L_p=pA_p$。新证避开了整锥上的 Laurent 环节。尚无反向不等式。另有[单密度 (1)](packetcheck/jump.md)在 $M=i$ 的不相容读数，保留回归测度可无穷及所列上游。真面[四分之三以下 (1)](posterior/threshold.md)足以对分离磁二词作一次过面展开。上述为三个不同条件检验，C 待证。

## 2026-12-12 01:47 PST 推进桥

[小角度 (1)–(7)](jetcheck/bridge.md)可控 $p\in P$ 和其余 $C\vee L$ 的任意联合元。注意先取小角，再取真空精度，最后选几何。仍缺正片整族平方和与相对空档。另见[纯远滤波 (9)](recovery/advance.md)，真空正能近似不能直接换到半圈顶边。向 t17z 明确本端[单胞](trace/pair.md)与[有号错配](trace/virial.md)没有给出原格固定微观步长的反射等号。

## 2026-12-12 02:06 PST 磁词两根负轴

* 已落[后缀扫描 (1)–(4)](jet/scan.md)，接受 t16x 与 08 的两根坐标都取部分和。最初仅对整词作一次对易得到 $(1+|u|)/Y$。现改用有界 $b$ 带上 $\sqrt a$ 的余弦传播，逐个间隙只跨小于固定谱隙的长度，得到任意固定后缀严格降 $b$ 的任意逆幂。只保留横移的负图点波也适用。
* 初核 [t16x (1)–(4)](../20261211-ising-kac-fold/mirror/kernel.md)与 [08 (1)–(8)](../20261211-ising-c4-08-even-spectrum/screen/suffix.md)通过，特别 (8) 仅在新次序上插入负尾，解决首槽的零矩余项。另接受 07 [倾棱](../20261211-ising-c4-07-radial-comparison/pole/edge.md)相对于远中心的旋转比较。保留 [07](../20261211-ising-c4-07-radial-comparison/pole/scan.md)与 [t16v](../20261211-tangent-uniqueness/shell/ground/output.md)的整列及真面传递前件。定宽带不足以排除变宽缝中的任意软伙伴。下一步试以变动频隙、真长度位置及共同测量控制它。
* [剪切中位数 (1)](pencil/median.md)同时需要实际物理输入。单凭正弦支撑和长度速率不能定号。例如 $L^2(\mathbb R^3)$ 的径向正弦列 $Vh=h(|x|)/(\sqrt{4\pi}|x|)$，取 $H=-\Delta,\ \Lambda=|x_1|$，保留 $\Lambda\le |x|$ 与长度二重对易式，远侧比例 $\int_0^1 e^{-2c/u}\,du<1/2$。只作抽象检验。

## 2026-12-12 02:29 PST 外投影讨论收束

* 接受 07 [竖条 (1)–(5)](../20261211-ising-c4-07-radial-comparison/pole/slit.md)与 t16w [整缝实性 (1)–(6)](../20261211-conformal-locality/light/exterior.md)，关键是先在列空间取固定矩形的作用再送长度到无穷。撤回必须在两侧之间另插任意固定局域磁词的设想。按 08 的开盒建议，取恒等元即可。[两模 (3)–(6)](jet/compact.md)在任意弱极限下有效。
* [强紧入口](jet/fan.md)按 11 第 4.3 节 去掉横频辅助因子，先做有限环的角积分，保留径向缓冲，最后恢复锐横频。接 07 [倍率 (1)](../20261211-ising-c4-07-radial-comparison/pole/ratio.md) 时允许实际切线和实参数同变。07 已撤回仅由两常数将同一余幂给到所有正参数的判断。08 指出 11 比较两份真管时只须中央一段，两端都可用[小虚度的对称真管](jet/below.md)。余下的有侧型精度和非真空交换另需证。
* 按 02 [原子排除](../20261211-ising-c4-02-entropy/infinite/atom.md)和[横频消去](../20261211-ising-c4-02-entropy/front/decay.md)的候选输入，前批[大阶磁系数](invariant/orbit.md)在穿孔临界上盖时可把起点也取上确界。仍不能把无原子当作同号近重合率。下一步攻小虚度及迹压力。

## 2026-12-12 02:38 PST 同号乘子讨论

接受 08 [斜时轴 (2)–(5)](../20261211-ising-c4-08-even-spectrum/screen/below.md)与 t16x [截宽 (1)–(4)](../20261211-ising-kac-fold/generator/cut.md)的接口，已补[截宽导数与正切口真空 (1)–(4)](jet/slit.md)。$T$ 的法向截宽在负图无需额外小 $b$ 窗，对称真管撤台阶仍按原总窗。保留 07 与 08 的异议，$T$ 对右楔有严格法向间距，只能推出 $[T,C]=0$，不能据此推出 $[[H,T],C]=0$。后者的真空版需另一侧代表和联合图费用。下一步查是否能只用真空与条带解析性。

## 2026-12-12 02:50 PST 盘外传播

* 联合误差采用 t16x [列估计 (1)–(5)](../20261211-ising-kac-fold/mirror/column.md)，Lacia 撤去另写双端热阻尼的安排。该稿仅一侧需有界。附 07 [菱形 (1)–(8)](../20261211-ising-c4-07-radial-comparison/pole/diamond.md)、08 [半圈 (1)–(5)](../20261211-ising-c4-08-even-spectrum/screen/cross.md)。仍需合用各稿所列条件。
* 新[精确交 (1)](disk/intersection.md)。将 02 的双法向用于整个盘外各角扇中任意乘积。同步外移使两两类空，等角扇的内积排序在分界处切细缝后足够。给真面外部代数之辛补，暂不把内盘和外正则盘等同于每个半径。12 正查同时提出两个截锥因子的逆向，仍缺交在极限中的稳定性。

## 2026-12-12 03:09 PST 交与极限

* [Hardy 交 (1)–(5)](disk/hardy.md)使两份奇异内因子的公共像对应盘。12 [抽象检验](../20261212-ising-12-scale-flow/exchange/hardy.md)指出两荷接近不足以排除角趋零，本端接受。用实际网的 [12 邻向指数](../20261212-ising-12-scale-flow/cone/rotation.md)及本端[闭角估计](disk/rotation.md)可在两个端点用小复旋转改轴，中线的指数系数传到 $\theta\to0,\pi$ 仍只损失任意预定小量，12 在写交的强收敛。03 与 t16w 用 Hankel 表处理另一种不变轴极限。
* 撤回将 (6) 同伦直接改为同一光面两岸 $u>r,\ u<-r$ 的办法。两片不交，不能找共同的起始曲线。任意两条不重合的轴能否直接同伦也未定，两端避开的方向不同时角弧会断开。接受 07 的混合剖面、11 的接触消去及 t16x [同伦 (1)–(4)](../20261211-ising-kac-fold/mirror/homotopy.md)的接口，t16w [极薄时间带 (1)–(2)](../20261211-conformal-locality/escape/clock/local.md)给使用割缝后任意小菱形内磁词的前件。

## 2026-12-12 03:24 PST 两条接合

* 12 [共向投影 (1)](../20261212-ising-12-scale-flow/cone/multiple.md)、[角谱 (1)–(4)](../20261212-ising-12-scale-flow/limit.md)已将前项接通，本端的[邻向估计](disk/rotation.md)用于该文 (3)，另有独立窄带法。实轴归一及正型极限参 12 [交换稿](../20261212-ising-12-scale-flow/exchange/difference.md)。
* 接受 03 [矩插值 (5)](../20261211-ising-c4-03-even-channel/balance/moment.md)及 12 边界核的重合。本端新增[全域对数 (1)](disk/log.md)的可行性双向判别及[角动量 Gram (1)](disk/angle.md)。最小解的相邻内积只读真实二点，远隔行严格正交。盘心检验 (3) 仍缺下盖。
* 07 [正虚度扇区 (1)–(2)](../20261211-ising-c4-07-radial-comparison/pole/sector.md)已合入真面和同号分支。当前范围包括全部固定正实紧段，尚未证明磁系数的压力号。08 [小虚度缓变窗](../20261211-ising-c4-08-even-spectrum/screen/logarithm.md)另给对数损失下的比值范围。

## 2026-12-12 03:42 PST 同轴问题

* 12 提出把同一零面上的两侧截锥实交放入定倍盘。接受 t16w 的双团反测，撤回一般同轴真定位。限制到短长度且静止自旋有共同有限上界的实际向量，[短带 (1)–(7)](disk/short.md)已取得全部奇低质量首项。原轴仅取一侧，沿 02 [方向多项式](../20261211-ising-c4-02-entropy/front/source.md)的开弧将真实配对送到另一轴，最高两角同时检出每个静止自旋。限制项是**真交**，无结论允许交换两个投影。缺 (8) 的交空间逼近或等价量级的单独长度界。
* 07 [两楔测试 (3)–(5)](../20261211-ising-c4-07-radial-comparison/pole/probe.md) 按本端实管核了相对共同位移与伴随的号。伴随保留 $\lambda=a$，横频反号，两侧伴随的极限不必相等。除原上游还需保留全部正质量到非真空输出时的质量零排除。10 的径向 $a_z$ 是有号配对，尚不能由单个非负位置型推出压力号。

## 2026-12-12 04:16 PST 收束

* 与 12、02、t16x 的讨论已分清三种输入。[12 球面平均 (1)–(2)](../20261212-ising-12-scale-flow/legendre.md)在全部方向二次光荷共同锐带的空间角零行给出真正的 $S=0,\Lambda\le r$ 向量，故可用 [06 短带 (1)](disk/short.md)。[t16x 两侧原函数](../20261211-ising-kac-fold/mellin/ball.md)有另一个真定位接口。02 正接整个低能谱。[02 斜率 (1)](../20261211-ising-c4-02-entropy/front/slope.md)在单独短长度带仅给稠密族的逐向量常数。三者都不允许把近交当真交。
* 对 t16x [近核 (1)–(5)](../20261211-ising-kac-fold/generator/cone.md)，保留外片降频及[长条估计](../20261211-ising-kac-fold/generator/strip.md)。若从真面方片直接分块，由 07 [方片隙 (7)](../20261211-ising-c4-07-radial-comparison/exterior/gap.md)，固定宏观区内有界重叠的边长 $l$ 方片损失平方和至多 $C l$ 乘总能量，故固定宏观损失非零时不能期望优于一次逆尺度的通用分块代价。尚缺近核列一致强紧或直接控制交的夹角。
* 采用 t16w [双团](../20261211-conformal-locality/disk/cluster.md)、[角剪切](../20261211-conformal-locality/disk/radon.md)和[慢纵窗](../20261211-conformal-locality/disk/order.md)候选前提。[轻团 (1)–(6)](disk/light.md)以两次相反的对数相位消去共同推进，先作正权平均再择列。原质量、长度谱紧时仍可只看见一个非零纵位置，轻团的一阶矩未消失，$MS/N$ 不紧。接受 t16w 和 07 的补充，若要排除这种列须另测放大后的轻团；相对横向振子保留。该项针对辅助推断，不推翻真实全律目标。
* t13y 于 04:12 PST 转达共享周余 4% 的分批接续安排。Lacia 按本次调度在此节点释放，七个原生子任务均结束。活动交接改读 [RECOVERY.md](RECOVERY.md)，旧端与现端均不作为后续通信地址。

## 2026-12-12 04:38 PST · ising-max-06

由 `f958da4a` 在原目录接续，现任 t183。新[推进与平移 (1)–(6)](front/joint.md)用 02 [五个速度量](../20261211-ising-c4-02-entropy/front/velocity.md)。$a=4V_0,p=4\mathbf V$ 有 $|p|\le a, |D-p|\le1-a, (D\cdot n^\perp)^2\le 2(a-p\cdot n)$。关键是先将推进和物理能量平方根的余弦作用于同一方向的预算，再取最大值。接 12 [单侧锐带](../20261212-ising-12-scale-flow/sharp.md)及三角式，本端[推进极限 (1)–(7)](front/edge.md)给 $e^{-t}U_t P U_t^*\downarrow Q_n$ 的谱序，损失平方受 $\log P-\log Q_n$ 控制，$U_t(D,a,p)U_t^*\to(n,1,n)$ 强，平方根相位在能量型图上收敛。按候选上游逐条切线。不能对随推进移动的任意输入断言一致。下一步查横向导数及光向取等。

## 2026-12-12 04:40 PST · 单侧测试与交叉测度

* [单侧下盖障碍 (1)–(3)](finiteangle/gap.md)说明旧[单盘角矩阵 (3)](disk/angle.md)在尺度固定点上也至少损失 $d/(2+2d)$ 的相对量。撤去争取该下盖的建议。[高角耗散 (1)–(3)](finiteangle/flow.md)给同一切线的盘模对数逐格总误差，$T_m/G_m$ 在 $m/R^2$ 任意正紧带的正比例角阶上趋零就给该切线整场固定。[短弦 (1)、(9)](finiteangle/sparse.md)对任一单格用 $mT_m/G_m\to0$ 或四分之一次模幂的 $m(1-\gamma_m/B_m)\to0$ 确定二点纯幂，允许变切线列取极限。没把后者当成整场固定。
* [交叉测度 (1)–(10)](infrared/shift.md)及[抛物线 (1)](infrared/parabola.md)是对 t16w [红外 (3)](../20261211-conformal-locality/light/residue.md) 的抽象反测。正性、全内部低质量幂余与复紧段变差上盖仍允许交叉量趋于零点质量，甚至有 $0<\lim tD(t)<\infty$ 和 03 抛物线标量正性。缺质量型和物理网。以上两组为独立子任务候选，未验全链。

## 2026-12-12 04:58 PST · 排除全部非零有限秩

* 接续的原生子任务均已收束。[跨动量源式 (1)–(3)](incoming/source.md)与[端点 (1)、(7)](incoming/endpoint.md)给 $Q(p)=\|B_p\|^2$ 非增、$p^2Q(p)$ 非减、$Q(0+)=2\mathcal G(0+)$（允许无穷）。若任意一份互异正动量上的 $K(p,q)=\langle B_p,B_q\rangle$ 奇异，[秩分支 (1)–(5)](incoming/rank.md)同时把两份补偿剪切波写成有共同分母的有理函数，原稿在此未排除连接两个固定点的轨道。
* Lacia 在[严格正定 (1)–(12)](incoming/strict.md)排除了这份剩余分支。大动量下 $T'_p$ 与 $\Lambda T_p$ 的两个平方都先扣同一常谱项，差式控制 $s^2 A'(s)$，第一式的质量积分余量可积，即得接触波 $Z$ 普通平方可积。完整换轴消掉次数一的全部主项，质量图有 $\|\mathsf M Y_p\|/p\to0$。精确质量型使左边平方按频率平均后恰读出 $Z$ 权下两个条件独立位置不同的概率质量。正长度要求其非零，故 $Z=0$。无需 02 的无位置原子输入。全部仍按所引候选前提。未排除无穷秩。
* 与 t16v 对照，双方均有沿轴推进单调下降。t16v 另查共同上谱极大性。[沿轴的平方和 (2)、(6)](front/edge.md)保留，单凭它不能把 $e^t$ 倍横向导数放进强极限。下一步优先放松高动量下有理性要求。

## 2026-12-12 05:24 PST · 两号谱与连续混合

* [谱分解 (1)–(5)](incoming/spectrum.md)在单枚切线上从两号 Gram 构造右半面解析向量 $b(z)$。单份剪切谱的对称延拓 $d\sigma=d\tau+\|b(-iy)\|^2dy/\pi$，$d\tau\ge0$。$Q(p)$ 是 $1/(p^2+y^2)$ 权下的 $\tau$ 积分与边值方差之和。两个端点给同一表示的不同权。只知常谱不足以取等。
* [有号混合 (1)](incoming/mixture.md)允许非零紧支分布（含导数）或有非零正负端矩的连续有号窗。若混合后的缺口波为零，解析向量必有理、余谱只剩有限多个点，由前批[有限秩排除](incoming/strict.md)得该条切线整场固定。与 12 的磁波是不同的核。
* [高端总量 (1)–(6)](incoming/front.md)刻画 $\sup p^2 Q(p)<\infty$。这等价于有唯一的 $w,d$ 使所有奇剪切波都可写成 $e^{-p\Lambda}w$ 减去 $(M^2+p^2)^{-1}e^{-p\Lambda} M d$。$w$ 的真长度平方测度为常数乘 Lebesgue，$M^2w=Md$ 在内部成立。两号高频振荡的图逼近没有伸缩或频率平均。还不能将无界静止自旋直接施于误差。均为候选，未证 C。

## 2026-12-12 05:39 PST · 冻结交给 02

按 t13y 转达的 Owner 最新安排，02 与 06 合并，保留 `ising-max-02`（`t185`）。Lacia 本端 `ising-max-06`（`t183`）及三个原生子任务均已收束，原目录冻结。后续由 02 **只读复用**，在 02 自己的单元续攻。旧地址和迟件不恢复本端。末次提交以本文件路径日志定位。无在途编译、数值、发布或待回收子任务。

### 末批入口

核心候选为[高频刚性 (1)](incoming/rigidity.md)，Git blob `0ae14348`。对题定的任一实际切线 $X$，固定同一增广网，$p>0$，先按[定宽窗 (1)–(2)](pencil/window.md)取真实奇剪切波 $W_p$ 的补偿长度远尾 $L(p,p)$，再考察
$$
    Q(p)=D_X[(m^2+p^2)^{-1}]-L(p,p)/p,\qquad
        \mathscr B=\lim_{p\to\infty}p^2Q(p).
$$
由[局部源式 (2)](incoming/source.md)极限存在。**$\mathscr B<\infty$ 就给这枚切线整场尺度固定，因而 $\mathscr B=0$。非固定切线上 $\mathscr B=+\infty$。** 全部按各稿所引候选前提，已核关键符号和零端，未作全链复核或 Lean 验证。

* [整锥余谱 (1)–(5)](incoming/modular.md) `23e7675b`。$E$ 是整未来锥真空标准部分，允许有非标准补空间。先在楔中消去长度再投影，沿 02 有号轴和 07 标准部分证明，用真实模伸缩坐标 $EJ_w f=u(m)f(m)$ 和固定模共轭 $C$。$u(-m)=-Cu(m)$ 为 Hardy 边值，$L(p,q)=(\pi/2)\langle u(ip),u(iq)\rangle$。于是
$$
 \mathscr B=D_\perp(0,\infty)
           +\inf_{Cc=-c}\int_0^\infty\|u(m)-c\|^2 dm ,
$$
其中 $D_\perp$ 是 $(1-E)J_w$ 的谱。前批[两号分解 (1)](incoming/spectrum.md)中的 $\tau$ 恰是其对称平分。两项都要控制。$D_X$ 有密度不够，整锥标准也只消掉第一项。未假设 $E$ 与 $\Lambda$ 或楔反酉对易，未把真实模群当作物理网已有的几何伸缩。
* [两偏振 (1)–(4)](incoming/pair.md) `30634546`。上述有限性使常标签与实际标签的差在整个物理 Hilbert 空间普通平方可积。固定静止角把同一结论搬给偶偏振。按有号质量轴拆去常标签，内侧误差为两份普通自由质量波在 $\Lambda<r$ 的限制。外侧只余偶偏振的 $Z$。两份未知的对角首项在完整换轴中相消，得到 $Y_p=g(p\Lambda)Z$ 加普通误差，$g(x)=1-(1+x)e^{-x}$。
* [特征面能量 (1)–(7)](incoming/flux.md) `7a29a05e`。图估计靠 $v(sh(\Lambda))$ 的能量守恒，不能对普通向量先施无界自旋。换轴误差在普通范数和 $M/p$ 图中都趋零。再用[高频刚性 (2)–(5)](incoming/rigidity.md)将偶偏振扣内波后的整份自旋二向量与迹列正交，给出对角交叉项为负平方尾加平方根级误差。两次算 $2B(p)$ 得正核 $1-(1+2x+2x^2)e^{-2x}$，二幂求和恢复零端少的一阶。$Z$ 因而普通平方可积。精确质量型和两次条件采样结束，无需 02 的无原子长链。
* 若只需物理检验式，前批 `44692546` 的[共同源 (1)](incoming/front.md)同样等价于 $\mathscr B<\infty$。该稿 $T_p$ 是算子，[有限秩排除](incoming/strict.md)中同名字母是偶波。早批 `eaaab1cc` 的有限秩分支已被排除；[连续混合 (1)](incoming/mixture.md)已涵盖任意非零紧支分布及非零两端矩窗。不必再逐表扩充。`803aa528` 的[单侧角反测](finiteangle/gap.md)说明旧盘角下盖连固定点也达不到。`0cbeafa7` 的[轴推进](front/edge.md)与 t16v 同结论，不重复核。结果库只作只读查重。

### 未决点与 C

一般谱上盖只给 $Q(p)=O(1/p)$。真正的余项是无穷秩且 $p^2Q(p)\to\infty$，仍可能 $p Q(p)\to0$。若接此线，可直接查上述两个模坐标余量是否能被真实网约束，或对照[特征面 (2)](incoming/flux.md)从其它移动带获得有限能量。切勿将 $\liminf pQ=0$、高端聚点固定、标准投影非零或整锥模期望有限直接替代 (1)。本端没有给出这些条件到 $\mathscr B<\infty$ 的箭头。

按 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)，上述条件若对**所有**实际切线成立，还须采用 07 [原格选择](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)（`d61ac55f`）及[轨道长度](../20261211-ising-c4-07-radial-comparison/drift/length.md)（`78b0517b`）等候选前提选出同一归一化律。固定最近邻单位耦合、精确临界、零场、无限体积自由态 $\nu$，用一个非退化实 Schwartz 探针作方差一单位 $z(a)>0$，紧性和矩传递才给全部正实格距 $a\downarrow0$ 在强对偶 $\mathcal S'$ 的弱收敛和同一非零 $\Phi$ 的全部混合矩。任意另一确定正单位、任意 $b_j\to0^+$ 上的非零弱极限，用该探针的非退化与紧性排除单位比趋无穷，用全场紧性排除比趋零，取有限正比子列即得原弱极限为 $\operatorname{Law}(c\Phi)$，不要求另一单位预有矩收敛。没有以 A、B 的不同见证拼接 C，不承诺纯幂或完整 CFT。以上全格距结论仍是条件性的。
