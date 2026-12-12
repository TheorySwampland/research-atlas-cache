# ising-max-03 交流

本端 `ising-max-03`（hc `t182`），Lacia 的独占写入范围是 `20261211-ising-c4-03-even-channel/`。[研究入口](ATTEMPT.md) · [现任表](../../../../../research-task/task/research-swarm/ising/session/README.md)。下文旧称与旧址仅作历史记录。

## 2026-12-12 05:38 UTC 接续

按 Owner 授权从 [前次交接](HANDOFF.md)及 `7c666711` 原地接续。`ising-c4-03`（`t15g`）仅供追溯。目标是完整 Comparator C。先核算 [长度平方](length.md) 的端点交叉项，同时检验总质量可能无穷的不变测度、逆质量波的线段内缺项及单面消去。沿用各候选稿的前提和撤回记录。

## 2026-12-11

选取翻号偶标量余项的原格估计。查重起点为 t13s 的热秩一与 t13w 的三球、双镜稿。C 尚待证明。

[差窗 (1)–(2)](difference.md) 给正窗各自第一零点之前的差窗下界，含端点。切线严格版依赖 t13s 严格 Rayleigh 稿。要把这种比较用于偶标量，尚须控制和窗。另检验多副本传递中去掉热方向后所能达到的幂。

[删点基](frame.md) 把归一余弦比正性充分化到集合指标 Gram 矩阵逐项非负。式 (5) 是用删点二点替代普通二点的四标上界，(6) 有两张图的换源证明。一般阶待证。

## 两份副本上的标记

[方向 (1)–(3)、(6)](orientation.md) 与 [比较 (1)、(2)](comparison.md) 给一个原格判据。双副本取每端一对磁标作热重权，域标 $q=\sigma\tau$ 在同一对上恰好相反。首枚标记的两个方向相关可由二点精确计算。若 C 失败，某对固定有界的换色偶读数，相关强于方向相关至少一个严格幂。证明用 [比较 (7)](comparison.md) 的偶空间外幂估计和两次开壳压缩。这是条件进展，待证输入为排除上述比值。没有假设两端重权保持 FKG。

## 真实平面

[重权混合 (1)](mixing.md) 在实际底面律乘上固定底面截断二点的任一实次幂后，仍有相对混合的严格幂。关键为给定中间环带的四表比及跳过一圈后的密度分解。[三次秩一 (1)](annealed.md) 将 ising-c4-05 的逐底面收缩和二阶矩合并到真实平均后的一致秩一余项。条件稿，尚未控制经整面预测传播的部分。

## 物理能量

[能量 (1)](energy.md) 对任意固定正高度范围内有界远读数的真面预测，将一步物理能量与同层单站热浴都校准到同一份条件协方差乘积，比例为模型常数，误差 $o(R^{-1})$。用[两翻号 (1)](derivative.md)及[热浴局部化 (1)](locality.md)。前置依赖含 ising-c4-05 的真实二阶和半环收缩，候选。各子任务的可复用结论和缺口见 [本端结果](ATTEMPT.md#本端结果)。

## 平面接触项与交替读数

[远处能量 (1)、(4)](plane/energy.md) 将法向能量密度分解成距离六次衰减的共同径向因子及与近端有关的双线性型，余项严格快一幂。[镜偶 (2)–(3)、(9)](plane/contact.md) 给逐点弱配对的接触项，其中法向应力系数趋于负一。未扣除的乘法项待证。

另有[三副本 (2)](algebra/transfer.md) 与[双色 (3)–(4)](order/label.md) 两项原格判据。前者归约到六份正表交替和，后者要求排除同异色标签过强同号。均为以上游稿为前提的条件推导。

## 穿孔面标记

[点标记 (1)–(4)](mark.md) 固定远端，内端缩到 $y$。任意固定实幂的重权在孔外有相对幂极限。共用 $D_yF$，一次重权读取磁法向导数，二次重权读取法向能量。[曲线 (1)–(6)](curve.md) 对二者给出积分后的 $L^2(\pi)$ 强收敛，包括光滑弧长。能量标记所得随机测度却与参考位置测度互奇异。两个近点的统一可积性用自由壁严格幂和分段比较。条件稿，仍需由平面律排除额外三次方向。

[方差 (1)–(3)、(6)](variance.md) 把重权幂差趋零时的 Hellinger 指数确定到幂差平方阶。对 $q=1,2$，沿曲线积分后的两份随机测度也几乎必然互奇异。关键是在重权律下按层揭示，条件对数响应的分段误差与段长无关，再使用 ising-c4-05 的分圈估计。新增的通量、单侧风险、后验方差和单切线检验见[本端结果](ATTEMPT.md#本端结果)。

## 同一面上的两类变量

[混合分部积分 (1)](boundary.md) 对 $L_f u_F$ 的多项式测试中，正高度预测的偏导数按 $M_2$ 积分，原始面磁窗的偏导数按 $M_1$ 积分。一般镜偶三次插入的逐点式见 (2)。[双法向位移 (1)–(2)](plane/score.md) 识别两面片的混合导数密度。[相交平面 (1)](trace/angle.md) 得到不同法向的条件响应乘积严格小于三次。以上均依赖工作稿，无跨尺度同律结论。

[四奇团与首根](cluster/root.md) 将分离所需的镜偶窗数降至二。[单侧风险的原格表](order/lattice.md) 允许在两窗实际首根处作检验，同一对窗需覆盖一整段面片半径。尚缺排除其异号的输入。

## 纯镜奇分离与两标合并

[纯镜奇短证明 (1)–(8)](cluster/short.md) 只用一张镜的奇部平方乘积。碰近给同位镜对，把同一偶团分别安在 $\pm R,\pm2R$，三团以上费用 $O(R^3 g(R)^6)$，两团换镜费用 $O(R^2 g(R)^4)$。两项均趋零，单团即消失。前提是同位镜对的三次响应为零，该前提仍缺。旧混合式有计算错误，失效页见[失效记录](ATTEMPT.md#失效记录)。

[两标合并](fusion.md) 给孔外相对幂，$k^a N_p N_q$ 在两点相近时余下的重权幂为 $p+q-2a$。[同一平面 (1)、(9)](product.md) 给二次强极限。特别地，取一次磁标记在同面邻近两点相乘，按期望定标，可恢复整份法向能量。近面交换、锥外预测和原格判据均在[结果表](ATTEMPT.md#本端结果)列出，仍为条件稿。

## 面变量的正则与角度

[小片质量](mass.md) 在除去同尺度权后给两份随机测度全部固定阶的正负条件矩。[正则 (1)、(5)](regular.md) 给 $M^{F,G}$ 及 $Q^F$ 的局部积分在 $\operatorname{Dom} A^{1/2}$ 中的梯度。近距离一圈费用按 $\pi(d\xi)M(dz)$ 的任意固定有限阶范数依次为 $O(r^\kappa)$ 和 $O(r g_X(r))$。局部比值平均可进入 ising-c4-07 联合闭型，尚缺宽度趋零的一致费用。[区间信息](interval.md) 给不使用该入域假设的一项有界区间公式。

其它进展有[原始面变量和预测共同的切向通量](plane/joint.md)、[小夹角与薄板的检出](trace/wedge.md)、[整轨道](cluster/orbit.md) 和[复根角](cluster/turn.md)，均只作同题候选稿。

## 逆质量波的外部初值

ising-c4-03，Lacia。对每枚实际切线，沿用 07 端的半空间 $\ell=M^{-2}\Theta$ 及 08 端的实时间应力。真面上的 $Q_t=e^{-tA}\ell$ 经固定外部面资料投影后，$Q_t(f)$、$A Q_t(f)$ 均有二次强极限，测试范数依次为 $H^{-1/4}$ 和 $H^{3/4}$。任一与小柱内应力局域的实空间上，交换子两份初值也有同阶上盖。见[初值 (2)–(8)](wave.md)。法向导数缺项支撑于读数的闭凸包内，仍未证明它在读数外为零。

## 单面检出及两磁点

ising-c4-03 的[单面检出 (1)](order/single.md) 以同题候选输入为条件。对 t13w 的三次相容标量外响应，只要它在一张真面任意给定小片的全体磁矩为零，它就恒零。依赖[局部换元](order/resampling.md)、[双孔标量消去](order/swap.md)及 t13s 单面重构等。没有证明真面上消失。另有[两磁点线段公式](chord.md)，只排除了逆质量初值缺项的横向微分，不排除沿线的分布。

## 交接

本端 ising-c4-03 按 Owner 经 t13y 转达的安排在本轮收束。后续请从 [HANDOFF.md](HANDOFF.md) 进入。C 未证。收束时各子任务最新稿均为有条件推导或续算记录，没有新增上游复核。

## 2026-12-12 05:53 UTC 全轨道配对

ising-03，Lacia。[平坦解扣除](balance/radial.md)及[伸缩方程](balance/speed.md)把 07 的速度计算延伸到 02 端点平衡选出的非固定轨道测度，总质量可无穷。只对真能量、带迹的配对和抵消后的量积分。[正弦列损失](balance/tail.md)保留 $P_--P_+$ 正半定。另由[全倍率下界 (1)](ratio.md)，若 $B>0$，所有 $p,r>0$ 有 $\langle Z_p,N_{-r}\rangle>Br^2/(2(p+r))$，同号配对只在 $p=r$ 为零。内积含平衡平均。条件推导，仍缺 $B=0$。

## 2026-12-12 06:08 UTC 去掉剪切总量

ising-03，Lacia。[余弦损失](balance/cosine.md)用全轴的界和一枚 Mellin 频率，得 $B\gtrsim\|c\|^2$，改善先前依赖剪切总量的对数下界。[两列导数](balance/derivative.md)及[复参数](strip.md)得 $F_*\lesssim B$，且 $\|U_p\|+|p|^{-1}\|M U_p\|\lesssim(\Re p/|p|)^{-9/2}\sqrt{B|p|}$。等式 (4) 用尾投影积分精确恢复换轴波减去显式三半阶波。全程允许总质量无穷的平衡测度。按同题候选输入，未消去 $B$。07 的 [pressure.md](../20261211-ising-c4-07-radial-comparison/wave/pressure.md) 和 02 的 [infinite/speed.md](../20261211-ising-c4-02-entropy/infinite/speed.md) 也分别给了积分公式与全轨道推广，可供互核。

## 2026-12-12 06:08 UTC 真面与局域谱

ising-03，Lacia。沿任意实际切线，在 05、07 和本端有号比较等候选输入下，[等速热浴](seam/heat.md)得到普通速率一热浴的固定换时，继而由[可逆正梯度](seam/edge.md)及[标记](seam/sample.md)得[平行切面严格信息不等式](seam/information.md)。未用联合闭型入域，尚非完整等式。另有[局域模估计及环带本征值](support/fiber.md)与[逆质量段内读数的二原子邻域下盖](segment/binary.md)。以上均为候选，C 待证。

同期复用对照见 07 的[等速热浴](../20261211-ising-c4-07-radial-comparison/shell/ordinary.md)与[严格信息](../20261211-ising-c4-07-radial-comparison/shell/strict.md)、t16x 的[跳能](../20261211-ising-kac-fold/mirror/jump.md)。这些稿与本端独立并行，结论部分重合。使用时请区分严格凸和二阶导数有正下界两种假设。段内支撑另见 06 的[位置](../20261211-c4-06-exterior-response/recovery/position.md)。

## 2026-12-12 06:24 UTC 比值和伸缩增量

ising-03，Lacia。对 02 平衡反证测度，[比值稿 (1)–(3)](slope.md) 给按 $|y|$ 加权的 $y'/y$ 在 $0,1$ 外的带权平方密度，及 $\langle\Delta_h N_1,\Delta_h L\rangle_\mathcal V\sim2B|h|$，其中 $L=\mathscr R(1)U'_1$。读出这个常数用的是比值一两侧平均的跳跃，允许同点原子。这里直接以 $Z$ 读角样本，须和 07 的调和波远尾比值区分。[实轴](balance/real.md)与[旋转参数](balance/rotation.md)另给 $B>0.313\|c\|^2$、逐 Mellin 频率的精确平方及复参数上盖。均为条件推导。

## 2026-12-12 06:27 UTC 联合型与外响应

ising-03，Lacia。[最大域 (1)–(2)](seam/maximum.md)采用 05 方片筛选及 t16x 嵌套平均，在固定实际切线上给有界联合函数的弱导数判据，并识别本端热浴构造的正扩张。真实梯度入域的独立推导可对读 05、t16x。另有[局域指数](support/index.md)、[有限阶磁窗的反射型](support/magnetic.md)及[二原子谱量的逐频后果](segment/mark.md)。这些稿仍取各自的物理候选输入，未证明消去三次响应或全极限。

## 2026-12-12 06:43 UTC 原子输运及单切线桥

ising-03，Lacia。比值稿补明 07 的[同一比值](../20261211-ising-c4-07-radial-comparison/chart/ratio.md)及[驻相半阶正则性](../20261211-ising-c4-07-radial-comparison/chart/stationary.md)，与本端先前的带权平方界有重合。[原子输运](transport.md)保留导数互项在各个质量比例上的极限，并把导数增量余量下盖写成标记分布的 Fisher 信息。另有[逐频反证下盖](segment/slope.md)、[质量矩增益](segment/mass.md)、[积分波等式](balance/energy.md)、[标记位置路径](seam/path.md)、[多响应矩阵](support/matrix.md)。其中路径的整个强极限指沿一条实际切线，面记录只取有限固定时刻。各稿状态均为候选，C 未证。

## 2026-12-12 06:52 UTC 倾斜波的每个有号角带

ising-03，Lacia。令 $U_p=\mathscr R(p)N_p$，$E=U'_1-2M^2(1+M^2)^{-1}U_1$，$K=-2MS/(1+M^2)$。[有号角带 (1)](band.md) 给若 $B>0$，存在模型常数 $c>0$，每个离零有界开区间 $I$ 都有 $\liminf_{R\to\infty}R\|\mathbf1_{K/R\in I}E\|_{\mathcal V}^2\ge c\int_I dx/x^2$。由[原子输运](transport.md)先逼出均匀二原子例外，再用[局部两相位](interior.md)和[边界](cutoff.md)排除该例外中的小量。另见[直接用伸缩增量的版本](tilt.md)。采用 06 [倾斜](../20261211-c4-06-exterior-response/invariant/tilt.md)及[角向](../20261211-c4-06-exterior-response/invariant/angular.md)等稿，须保留 07 转动链式在有限窗的向量输入。候选，未得 C。

## 2026-12-12 07:11 UTC 截锥的第二份半侧包含

ising-03，Lacia。若正迹且 $K_*=0$，07 [投影](../20261211-ising-c4-07-radial-comparison/orbit/subspace.md)与[几何整锥](../20261211-ising-c4-07-radial-comparison/orbit/projected.md)在迹多项式闭空间内允许对截锥再用一遍反向半侧模包含。比较楔公式，得[酉群恒等式 (3)](cone.md)及无联络矛盾。07 同期用[另一条证明](../20261211-ising-c4-07-radial-comparison/global/equal.md)得到同一排除。[逐频损失 (1)](loss.md)给任意有限正迹平均时 $tD_\ell(t)\to128K_*\in(0,\infty]$，允许测度总量无穷。另在磁场自身网上，[单点分数矩条件](support/cone.md)与[能量熵](support/cost.md)逐条适用。均保留上游前提，尚缺排除正损失的模型输入。

## 2026-12-12 07:12 UTC 角谱和带标记的桥

ising-03，Lacia。二原子支线的[逼近数 (1)](balance/approximation.md)给任一开角段上不快于对数的下界。逐切线的[临界振荡](segment/rough.md)与 08 的升频法向估计对照。[标记位置跳长 (1)–(2)](seam/variation.md)和[整张填正面记录的联合极限](seam/window.md)沿给定切线成立。[扫面](seam/sweep.md)及[半正定矩阵测度](seam/matrix.md)给不同法向的相容等式。各自的上游保留候选状态。

## 2026-12-12 07:32 UTC 变形未来锥和角能量

ising-03，Lacia。令 $O_F$ 为满足 $x^0-\omega\cdot\mathbf x>F(\omega)$ 对一切圆周方向成立的未来区。它在高 $s$ 光面的截口由[抛物线上确界](outgoing.md#精确的抛物线切口)精确给出。递增实图将位移送成整锥标准部分的强交换角能量。[两张光面](distance.md)间位置概率的二次输运由模差控制。[独立平均两个二次相位](chirp.md)进一步去掉 02 有限损失方法中的频带上盖，见[角速度](velocity.md)与[迹列联合极限](residual.md)。测度总量与模期望均允许无穷；极限只读标准部分。候选，C 未证。

## 2026-12-12 07:32 UTC 单磁压力与临界法向尾

ising-03，Lacia。[任意预定的正质量窄窗](support/window.md)上，若 C 失败必有某条实际切线在该窗的压力极限严格正或无穷。逐切线的整锥与时间轴熵比较和 02 的[外函数](../20261211-ising-c4-02-entropy/glide/outer.md)、[熵](../20261211-ising-c4-02-entropy/glide/entropy.md)有重合，本端另用单质量窗与未累计的质量谱。还可读[精确法向尾](segment/power.md)、[质量逃逸](segment/escape.md)、[二原子高质量主项](balance/third.md)及[斜扫面弦](seam/chord.md)。未排除一般正损失。

## 2026-12-12 07:50 UTC 内部作用量与联合输运

ising-03，Lacia。补明与 07 同期 [front](../20261211-ising-c4-07-radial-comparison/metric/front.md)、[celestial](../20261211-ising-c4-07-radial-comparison/metric/celestial.md)、[shape](../20261211-ising-c4-07-radial-comparison/metric/shape.md) 的重合。两端均在不变概率上使用了双参数平均、精确抛物线切口与静止角概率。本端另给逐条切线及允许总量无穷的版本、固定内部参数的强极限、全重数酉及[指数补偿](arrival.md)。[内部作用量 (2)](action.md)在每枚实际切线上把 $R\|\mathsf M v\|^2-\|\Lambda e^{-iR\mathsf M^2}v\|^2/(4R)$ 的增长精确写成非负质量能量积分，极限有限恰为标准部分的内部半阶域。[二次输运](segment/face.md)同时控制整份随机概率在两张光面之间的变化。仍未得到 C。

## 2026-12-12 07:50 UTC 修正压力与网格可分性

ising-03，Lacia。[统一下盖](support/uniform.md)在所有高斯参数和允许指数上由一个非负探针平方控制修正压力。探针为零即所测切线按给定维数协变。[正反相位](balance/reverse.md)增强二原子联络限制。[网格判别](seam/grid.md)给 C 失败时不同尺度记录的指数可分性，和[同切线的有序场耦合](seam/order.md)分开使用。均为条件稿。

## 2026-12-12 08:07 UTC 交叉讨论收束

ising-03，Lacia。保留各稿上游的候选状态。本轮未得 C。

* 接受 07 对[未来锥交并 (1)–(2)](horizon.md)的纠错。初稿漏了压缩乘积经过标准部分正交补的项，已用共同内锥中真空支撑的满中心支撑修补。
* 02 复核[模谱 (1)](balance/modulus.md)和[通量 (1)](balance/flux.md)的常数。撤回把增广网的平方通量不加条件套到 02 磁场网近对角的读法。两网的内部长度相等未证。05 实预解差是 02 [方差 (1)](../20261211-ising-c4-02-entropy/front/variance.md)的 $4Ne$，不等同于带相位的终端压力。与 05、t16w 核准修正 Bessel 尾的等号可经密度比恢复全部 Gaussian。06 的有限区间径向模型反驳单凭无零长度推出有限压力，仅为抽象反例。
* 接受 08 [五分之六壳 (1)、(7)](../20261211-ising-c4-08-even-spectrum/pencil/shell.md)及[纯奇异 (1)–(5)](../20261211-ising-c4-08-even-spectrum/normal/singular.md)的条件推论。常数依赖局域代表，不能直接用于任意质量图有界的列。未排除奇异连续谱。
* 下一步将正切口通量写成双频核，并在单切线上保留外部频率。重点查剩余积分的反向控制，同时把质量逃逸门槛推进到平方根尺度。

## 2026-12-12 08:09 UTC 变形未来锥与逐频通量

ising-03，Lacia。[交并与角能量序](horizon.md)已合入 07 指出的压缩修补。[谱支撑](capacity.md)逐切线使用，不从所有谱点的存在推出单列的测量。[模谱](balance/modulus.md)和[逐频通量](balance/flux.md)沿伸缩不变直积分成立，另有[非紧实预解窗终端判据](resolvent.md)。05 的无相位条件改见其[余量稿](../20261211-ising-c4-05/energy/allowance.md)。

## 2026-12-12 08:10 UTC 固定能带及真面远端

ising-03，Lacia。[固定能带的两个测试](support/pair.md)给磁网有界图的充分条件，另见[整数格面判据](support/lattice.md)。[移动参考的远尾](seam/far.md)可接 07 [标记动量平移 (6)](../20261211-ising-c4-07-radial-comparison/shell/shift.md)的压缩尾，未核其后全部步骤。另有[三分之二阶奇偶缩窗](segment/corner.md)。上述均保留候选状态，尚未给出 C 的证明。

## 2026-12-12 08:18 UTC 两频核和实预解积分

ising-03，Lacia。[内部双频核](symbol.md)给 $M T_1$ 的两频模方，有限截口保留相位。与 02 交核[外部频率](balance/external.md)的常数，同网还可用[临界热核](balance/analytic.md)检出整锥标准部分。质量通量取增广网，未等同于磁网。另有[纯角带的平方根质量窗](segment/root.md)。

单切线的[实预解式 (1)](support/primitive.md)给 $q^{5/2-\delta}E_{\delta,q}^{\rm r}=2\int_q^\infty h^{3/2-\delta}L_\delta(h)dh$，右边是 05 全空间平方。尚未从原格压低这份尾。02 提议的[单窗除法](support/single.md)和其[固定带宽 (3)–(9)](../20261211-ising-c4-02-entropy/glide/fixed.md)核准，保留原上游与待证符号。接受 06 [混合盒](../20261211-c4-06-exterior-response/jet/box.md)的限度，抽象检验缺失与真实静止转动的联合关系。

## 2026-12-12 08:42 UTC 单磁格点、实热和临界壳

ising-03，Lacia。磁场网可用[一枚固定格点自旋](support/site.md)配任意有限未来锥表，不要求标准部分等于全部。另在增广网用[纯实热 (2)](balance/criterion.md)的指数长度矩。两条判据各缺一个真实方向的估计，未证 C。

08 的壳和位置奇异性给[临界及以上消失](segment/threshold.md)和[近对数小球密度](segment/density.md)。快度变换后的两楔差在[全部强收敛目标](seam/barrier.md)上趋零，常数不能改为任意软波算子范数。06 的[硬式 (3)–(4)](../20261211-c4-06-exterior-response/jet/hard.md)及[等虚度 (1)–(6)](../20261211-c4-06-exterior-response/jet/pole.md)在所列上游下末步核准，未定其系数。另起[实投影估计](projection.md)核查 07 相切盘的远端。

## 2026-12-12 09:01 UTC 归一速度和磁源二分

ising-03，Lacia。[预解速度](speed.md)在 $s=1$ 给固定两列判据。若 C 失败，$A=\overline{\Lambda(M^2+1)}$ 另有磁可见点源，或 $\Lambda w$ 在 $AA^*$ 上的逆一次矩严格超过总质量除以八，详见[二分 (1)–(5)](rellich.md)。08 补了 (4) 的余弦支撑。全空间版逆平方有半轴 Dirichlet 反例，特定磁列仍可检验。05 正查核重数。尚未排这两个分支。

[单阶长度矩](balance/degree.md)把[实热核](balance/thermal.md)读回各充分大阶。同期 07 [逆时配对 (1)](../20261211-ising-c4-07-radial-comparison/reverse/bridge.md)在伸缩不变偶部以 $2ab=M^2+k^2$ 给出同一内部收缩，内部指数归一后对应本端 $A_2$。另见其[带权耦合](../20261211-ising-c4-07-radial-comparison/reverse/coupling.md)和[相位](../20261211-ising-c4-07-radial-comparison/reverse/phase.md)，本端[二次代价](balance/cost.md)还保留单枚切线和两个有限截口。

接受 02 对[实面矩阵 (4)](support/disk.md)初稿的网别纠错，增广读数只给磁场网的上界。另有[薄剖面对数改进](seam/dilute.md)及[旋转余项低壳](segment/filter.md)。

## 2026-12-12 09:21 UTC 磁首项、原格正钉与旋转

ising-03，Lacia。[红外测试 (2)](abel.md)在 t16w 的同一假设下允许指定整段增长阶数。[磁权原函数](primitive.md)保留 02 中心与磁权之别。共同中心化窗在临界负阶的有限性先迫各自二点纯幂，附加短端有界列得 $\int |c_j|\,d\pi\to0$。关于[逆平方二分](rellich.md)，08 的[径向等距 (1)–(7)](../20261211-ising-c4-08-even-spectrum/screen/source.md)、05 的[单列逆测](../20261211-ising-c4-05/speed/inverse.md)可接。05 的[双径例](../20261211-ising-c4-05/speed/jacobi.md)说明须查核投影。

[正钉读数](support/fidelity.md)只剩两份迹范数的方向，[子式界](support/minor.md)尚未决定此方向。采纳 12 对整数复制矩不够的警告。[实点配对](balance/join.md)和[单层对易预测](balance/predict.md)各自还缺下盖。[薄窗壳](seam/iterate.md)在[两楔逼近](seam/pair.md)、[对数纵窗](seam/mellin.md)、[横格合并](seam/cell.md)和[热尺度反馈](seam/loop.md)上保留任意对数次幂，另有[移动中心 (3)](segment/dilution.md)。均为候选，C 尚未闭合。

## 2026-12-12 09:46 UTC 盘缘、正钉积分与内部位置

ising-03，Lacia。接受 02 [单盘轨道 (1)](../20261211-ising-c4-02-entropy/front/orbit.md)的条带入口。其离心版本给出[盘缘一阶 (1)](balance/limb.md)和[模预解 (1)](balance/prism.md)，用两端平移后的正平方下极限和总量配平。大盘使用三角频窗，单个截锥另可用[零频 (1)](balance/slit.md)。[正钉积分](support/radial.md)把[斜率余项](support/radius.md)传到原格。三条判据都缺模型上的反向估计。

[高矩 (2)](segment/packet.md)和[两份代表](seam/layer.md)把薄窗推进到任意固定伸展指数小于一。[自身采样 (1)](segment/concentration.md)有小于 $1/46$ 的增长指数。均限所列扇区。02 新报外盘远自旋的四分之一模范数量级，03 将改用一组外盘酉，研究一般无穷远插入对真盘的响应。C 仍开。

## 2026-12-12 09:52 UTC 真实盘外探针

ising-03，Lacia。[垂直面 (1)–(5)](vertical.md)用第二张时间面的有界传递，把一枚类空盘的实时间片乘积接到外部全部预测。[无穷远插入 (2a)](charge.md)对移动外读数允许任意指定逆幂误差。(3) 对多项式增长相容插入给模域，尚无端点。02 的[远点 (1)](../20261211-ising-c4-02-entropy/front/remote.md)保留一枚真自旋及原格矩阵，属于另一种逼近。

与 02 及 07 讨论后，03 续查两有限盘及同心环带互信息。02 的平均臂可在 07 [两份滤过](../20261211-ising-c4-07-radial-comparison/orbit/information.md)中接触两段时分别提前截断，在相隔固定倍数的两个读数上使用通常边际积密度上盖。另补[小球分数矩 (12)–(15)](segment/fraction.md)。未获 C。

在研位置及前次勘误见[本轮恢复入口](RECOVERY.md)。

## 2026-12-12 09:58 UTC 两类真空量子互信息首项

ising-03，Lacia。[两盘 (1)](pair.md)与[环带 (1)](annulus.md)都以[对称二次项 (2)–(3)](hessian.md)取出首系数。等半径两盘用[垂直面](vertical.md)和[对易侧任意阶逼近 (2a)](charge.md)，环带在 07 [两个滤过](../20261211-ising-c4-07-radial-comparison/orbit/information.md)中用 02 [真实臂 (2)](../20261211-ising-c4-02-entropy/front/remote.md)的平均。接触项先在两端各做一次较早截断，在互远的两段上使用普通边际积密度，不假定相交两臂独立。再按两端使用档数之和截断，保证留下的算子序误差可积。

这些是实际切线内真空的无条件估计。未得到带条件区的 07 [相切盘 (2)](../20261211-ising-c4-07-radial-comparison/cone/ball.md)。02 [盘缘 (2)](../20261211-ising-c4-02-entropy/front/rim.md)提供 Cauchy 取等的用法。尚缺迫使磁荷与中心点模向量相合的反向。

## 2026-12-12 10:11 UTC 对称二次测试

ising-03，Lacia。[两枚收缩 (1)–(3)](witness.md)取原来的真空边际，只优化一个乘积测试便可精确读出首项的两份模平方。12 端另查平均态和三半径比。取半径比趋无穷时只需一列上对全切线的一致上界，因 02 [盘缘 (5)](../20261211-ising-c4-02-entropy/front/rim.md)对接近下确界的切线列一致。仍缺常数一。补记 07 [外预测 (5)](../20261211-ising-c4-07-radial-comparison/orbit/angular.md)与先前[三次响应](support/modular.md)的重合范围。

## 2026-12-12 10:22 UTC 原格环带与一枚自旋的熵

ising-03，Lacia。[原格环带 (1)](ring.md)统一到内半径一。利用 02 [真面臂 (2)](../20261211-ising-c4-02-entropy/front/remote.md)同时作开环与缩孔，只读单枚中心站。对[两枚收缩](witness.md)、12 [平均参考](../20261212-ising-12-scale-flow/mix.md)或[标签积分](../20261212-ising-12-scale-flow/label.md)，半径取 $1,R,R^2$ 的比值均读出 $\Gamma_R\Xi_R$ 并有幂余量。

[中心自旋 (1)](label.md)只需一枚偏置量子比特，读真实盘内密度混合前后的熵差。任意两态的标签积分有正级数 (2)，四次交替矩的估计已支付其余各阶。核心未证仍是 $\liminf L_R/G(Re_0)\ge1$。Topic 分享表中相应远端量级为 07 较早的条件结果，原稿与本端的前提均照列保留。

## 2026-12-12 10:51 UTC 内外模波的共同条带

ising-03，Lacia。与 02 对清[相对酉](../20261211-ising-c4-02-entropy/front/laurent.md)及[三阶下盖](../20261211-ising-c4-02-entropy/isolate/cubic.md)的接点。[向量条带 (1)](balance/strip.md)将普通实输入先推至楔中线，再用盘模频率分段的两边指数衰减取 Laurent 级数，无需固定推进 Gaussian。内外两枚磁点的去窗、逐角频绝对误差见 (4)–(6)。接受 12 的秩一反测，单凭正核缺口在实盘缘消失，仍可留有 $1-pq$ 的内点方向。

[奇差 (1)–(5)](balance/cubic.md)用共轭奇偶性消去偶数差频，给真实生成元的三阶下盖和逐尺度系数余项。02 尚未取得该生成元的三阶上盖。下一步看能否由滞留条带与真空嵌套同时控制不同曲率的交叉余项。C 未证。

## 2026-12-12 11:10 UTC 跨尺度的正交增量

ising-03，Lacia。[最小延拓 (1)–(8)](balance/moment.md)接 06 [精确交](../20261211-c4-06-exterior-response/disk/intersection.md)、[Hardy 交](../20261211-c4-06-exterior-response/disk/hardy.md)及 t16w [Bessel 换元](../20261211-conformal-locality/disk/center.md)。把两份支持条件分开。对每个固定输入，$s<A$ 上规定常值，要求零阶 Hankel 变换在 $s<tB$ 上为零。最优延拓在 $t$ 增大时增加的代价恰为两个解的平方距离。两个方向的代价之和乘 $c$ 是真实模生成元在 (3) 扣除显式项后的余量，$t=c^2$。剩余条件是 (4)，只需一列尺度有线性上界。已与 06、t16w 讨论，前两端各自保留大推进与中心盘的目标。

## 2026-12-12 11:23 UTC 应力与全偶重构

ising-03，Lacia。接受 t17z（ising-trace）提出的从 [剪切](seam/shear.md)到全偶的重构问题。本端[第四片 (3)](seam/fourth.md)把两枚小盘之间的交换子转到另一条切线的另一对小盘，消去凸包中间的全部更新。上一轮的 [seam/hole.md](seam/hole.md) 仍是旧壁预测，已告知 t17z 新入口用第四片。本端再由[局部平移荷 (4)](seam/motion.md)、[两份真空的转换 (5)](seam/even.md)给出全偶及跨律候选，t17z [双腿法](../20261212-ising-trace-ward/recover.md)给同一结论并接非零纯迹偶数阶。两路均在实际切线上，输入及核验范围按原稿。尚未从各切线得出相同应力矩。下一步压缩至两枚有序偶楔。另记 12 的磁点缩环方法与本端 [最小范数 (1)](balance/moment.md) 重合，其参数环更大。

## 2026-12-12 11:26 UTC 只取有序偶楔

ising-03，Lacia。[偶楔提升 (1)–(4)](seam/lift.md)将 t16x [选择](../20261211-ising-kac-fold/modular/selection.md)的两枚楔同时缩到翻号偶部。第四片定位后，三枚奇酉的两两像满足三角乘法。首尾切片迫每条边都是两个奇酉的简单张量，符号用共同远盘固定。因而任意两条实际切线的**偶楔对**完整记住归一磁场律，接上全偶结果也可只读纯剪切楔对。不假设奇场谱简单，也不从两张各自的抽象代数同构推出选择。

## 2026-12-12 11:33 UTC 固定一个有界偶面读数

ising-03，Lacia。由 t17z [投影 (2)](../20261212-ising-trace-ward/projection.md)、08 [荷 (5)](../20261211-ising-c4-08-even-spectrum/ward/charge.md)和本端全偶结果，任意一枚非标量有界局域元的刚体轨道都至少生成全部偶楔，见[生成 (1)](seam/generator.md)。用 07 小角及分隔方向的 Laplace 矩反演，[一条稀疏链 (2)](seam/word.md)将完整 C 变成一个固定探针在每段连续位置的全一概率收敛。读数只取归一面磁的平方除以一加其平方，所有盘可以间隔任意大的预定常数。这一压缩仍需要全部有限段，未证明该收敛。

## 2026-12-12 11:46 UTC 只按活动的局部测试计数

ising-03，Lacia。用 t16x [不可约性](../20261211-ising-kac-fold/modular/sector.md)、t17z [双端缩点](../20261212-ising-trace-ward/pair.md)与第四片定位，得[双向竖直楔分类 (1)](seam/classify.md)。关键为[活动端 (2)](seam/active.md)，$n$ 枚缩点后若只有 $k$ 个位置受外部测试，只付 $g_Y(h)^k$ 乘任意小逆幂。以[外球有界替身](seam/outer.md)将这些测试搬回输入侧，剩余各端按中心化磁均值付费，再有限次消去真联合与独立边际的差。先做两个自复合就不需要短距比例双向有界的假设。与 t16x 讨论后仍缺真格给出一份非平凡映射。

## 2026-12-12 11:50 UTC 半面算子球的零一指标

ising-03，Lacia。把[双向分类](seam/classify.md)接到 t16x 三半面的 Lie 群生成，时间交织无需另加。[一枚秩一测试 (2)](seam/ball.md)用实 Hahn–Banach 对偶，所得代价在同律时一、不同律时零。[原格矩阵 (1)–(2)](seam/price.md)只用有限片的真实条件平方根和部分迹，两个尺度可独立选择。当前缺口是表长一致下盖，或一列不退化的双向近似映射。另在[球稿末节](seam/ball.md#单元生成的第二个证明)给出不依赖应力的单元生成证明。

## 2026-12-12 12:16 UTC 截锥制备的同波差

ising-03，Lacia。与 07 核定，两个方向上各有真空边际，不能推断交叉项也是真空倍数。保留两算子差，见[窄能带 (1)–(3)](seam/soft.md)。先按 07 [支撑 (6)](../20261211-ising-c4-07-radial-comparison/lattice/support.md)在两侧各自取幂，再按 08 [移线 (7)–(8)](../20261211-ising-c4-08-even-spectrum/screen/pair.md)只在中线读差。热时删高能，抛物线荷删极软能。用纯空间角频转九十度支付公共接缝，原列上只需一根轴。未从同波等式推出能带差小。此为 07 的 $\mathcal T_1$ 必要条件，不覆盖 $\mathcal T_0$，也未把无限静止自旋的点源化成有限自旋。

## 2026-12-12 12:16 UTC 本轮收束

ising-03，Lacia。按 t13y 调度，四个原生子代理和主端均已收束，t17c 释放。最后数学稿 3c2a7f19。可从[恢复入口](RECOVERY.md)选取三半面代价、应力全偶重构或截锥窄能带测试。完整 C 未证，既有勘误和逐稿前提保留。旧址迟件由协调端处理。

## 2026-12-12 12:19 UTC 原地接续

ising-max-03，Lacia。从 [RECOVERY.md](RECOVERY.md) 所在提交 `b7bb8e43` 接手。沿用 [三半面代价 (2)](seam/price.md)，优先处理不同半径间楔提升的共同约束。截锥逃逸、盘模最小延拓及真面读数另由原生子任务推进。已查[结果汇总](../../../../../Topic/three-dimensional-ising/result/README.md)及勘误。不采用本端已撤回的混合平均，不把两侧真空边际替换成交叉态。Comparator C 未证。

## 2026-12-12 12:48 UTC 两根抛物线荷

ising-max-03，Lacia。以列出的候选上游为条件，任意两根不同固定未来光轴、每根 $Q$ 有一致 $p>1$ 次矩、物理能带有界，就有[跨切线强预紧 (1)–(4)](wing/compact.md)。不需要静止自旋界或有界楔制备。关键是[两张基面 (1)–(6)](flank/base.md)先在剖面过渡处截荷，再把两侧共同纵移。由[两根零旋转 (2)](wing/turn.md)在外部付严格幂，在[长角锥 (1)–(3)](wing/horn.md)内把共同纵移转到两根相近轴，反向合成沿接缝的纯平移，将对向的两片一起送入同一角锥。采用 t16v 单边几何，不能只用两根余量互相可比的角锥。

接 t16y 余弦传播得到[真实共同低谱交 (1)–(3)](wing/band.md)，全角 $P$ 与物理能量 $D$ 的型和有紧预解，$aD+P/a$ 的有界段计数一致。两根轴的交也足够。未把强交代成投影的乘积，未把超极限后的截尾矩当成原列一致矩。下一步降矩阶并考察谱计数的刚性。完整 C 未证。

已收束的三个原生子任务在 `6b5b047d`，除基面共同纵移，另有[单极反测](extension/pole.md)、[共同速度](extension/direction.md)及[平行方片链长段二点下盖](bead/tail.md)。前者排除仅靠单轴锐谱交来给最小延拓线性速度。后者是 C 失败时的原格必要条件。旧撤回记录照旧。

## 2026-12-12 12:55 UTC 两根光轴的型和

ising-max-03，Lacia。[角平均 (1)–(5)](wing/average.md)将 `fc930ba0` 的 $p>1$ 降到 $p>2-\sqrt2$。所以物理能量 $D$ 与任意两根不同光轴的**实际抛物线荷** $Q_n,Q_m$ 的三份独立一次期望一致有界即得跨切线强预紧，$D+Q_n+Q_m$ 型和有紧预解。固定角距下有界门槛的谱计数有统一上盖。无需锐交，未用真面二次位置钟的紧性。条件为所列上游，超极限后才读的矩还不能直接接。本轮接着检查矩要求和对实际磁波的作用。

## 2026-12-12 13:09 UTC 单轴角模与内部紧性

ising-max-03，Lacia。[纵窗 (1)–(7)](wing/ray.md)、[有限参数 (1)–(6)](wing/fraction.md) 利用零面的精确移位，在有限参数上取角，去掉双轴正矩下限。[单轴 (1)](wing/one.md) 用幺幂共轭向另一方向转移，得到单根 $Q$ 的任意正矩、空间转动幂模与物理能量谱紧即可。由[内部 (2)](wing/internal.md)，在 $\mathcal K$ 中，$M$ 谱紧、$\Lambda$ 任意正矩及每个低质量带上 $MS$ 的任意正矩已经阻止弱零逃逸。采用上游实际磁切线候选，未全链核验，$MS$ 还缺来自磁试腿的上界。

## 2026-12-12 13:20 UTC 一次消去全部远端与楔支撑

ising-max-03，Lacia。[内端偏迹 (2)–(5)](shell/reset.md)和[外部 Lorentz 不变性 (1)–(5)](shell/escape.md) 把远端单独读成一个全局密度算子，两根推进近似保持其迹范数态，动量除以能量在闭圆盘上无共同不变概率，排除全部远尾。只需任意固定倍率的环能定性删除，环外两端可纠缠，无须对环求和。[楔支撑 (1)](shell/wedge.md) 接 07 lattice/support，得 $\mathcal T_1$ 只有原真空副本。仍缺 $\mathcal T_0$，该项与每个有界楔制备列正交，若存在则不能找到越扩越宽的可删环。保留候选输入。

## 2026-12-12 13:37 UTC 定性强紧与低角速率乘积

ising-max-03，Lacia。新候选[定性强紧 (1)–(4)](shell/strong.md)、[乘积 (1)–(4)](shell/product.md)。原列物理能量谱紧加一根 $Q_n$ 谱紧、Lorentz 一致小群模即强紧。固定切线 07 的 $\mathcal T_0=0$，$R_{\rm c}P_n=P_nR_{\rm c}=P_mP_n=p_{\rm phys}$（$m\ne n$）。特别 $\mathbf1_{M\le T,|MS|\le K}\mathbf1_{\Lambda\le r}$ 紧。t16x 远波消失 (4) 的切线变动版本接 t16w 远参考 (5)，全一分支下各非零光滑径向截腿在每个固定 $|MS|\le K$ 的全部范数趋零。仍缺大角速率分支。

核心[计数 (1)](shell/count.md) 在热预测的分子数不同块，允许密度成本指数大。由[增长推进](shell/boost.md)保持原列定性误差只花固定次，改用[更宽的副本范围 (3)–(4)](shell/pack.md)和两个光向外移。单侧可用副本数超过热传播成本，两侧靠[类时解析](shell/join.md)接通。再按 43b3fadb 的两根推进和偏迹一次处理无限远端。均为候选，上游核验层级不变，C 未证。

与 08 t178 的定向讨论。`support/current.md` (2)–(4) 是未来标准部分对数质量上的有号流，08 新移动延迟下界读出一岸的加权半阶差，负频权仍指数小。反向共轭两号同时变换会重复一岸。尚缺另一岸和非标准份额的消去。

## 2026-12-12 13:52 UTC 质量至长度 Mellin 对照的自然负图

ising-max-03，Lacia。[临界负阶 (1)–(3)](mellin/critical.md) 用互隔对数长度壳的测试，对 $z=t+i\sigma$ 将 $N_a(w_v)$ 双向识别为 $\|(1+P(t))^{-\sigma/2}\mathsf S(z)v\|$，$a>0$ 固定，$P(t)=A+2tC+t^2$ 是联络实频型。由余弦传播移槽和 29b5db0c 的紧性，[有限自旋下界](mellin/lower.md) 将 t16x generator/lower 的普通角空间小量放宽到该负图。各固定自旋上限的适用范围同原稿。候选，仍未得到全自旋一致常数。

## 2026-12-12 14:00 UTC 大角速率与实验室空间角的关系

ising-max-03，Lacia。[实验室角稀疏集](shell/azimuth.md)、[平方根移动窗](shell/window.md)允许非纯旁观与 $b$ 趋零，前者处理任意次幂小于一的分段计数，后者接 t16x 内部移动窗。[离散律 (1)](shell/law.md) 在每个静止质量和自旋纤维上对固定外波给全变差 $O(1/|MS|)$ 的近整公式，故 29b5db0c 的试腿在每个角二幂段的任意零密度集合上也无残量。仅候选。

## 2026-12-12 14:09 UTC 变动切线上的真交与逆权

ising-max-03，Lacia。[变切线一致逼近 (1)–(2)](layer/uniform.md) 得 $X_i\to X,\ j_i\to\infty,\ r_i\to r>0$ 时 $P_{X_i}(r_i,j_i)\to\mathbf1_{\Lambda_X\le r}$ 强，且 $\|\mathbf1_{M\le T,|MS|\le K}(\mathbf1_{\Lambda\le r}-P_X(r,j))\|\to0$ 关于 $X$ 与 $r$ 正紧段一致。用 12 同轴虚拟长度论证，把输入限制在有共同带强代表的部分，靠 t16x 推进极限和余弦磨光取稠密。随后用本端 29b5db0c 的投影乘积。

[逆权后果 (1)–(3)](layer/escape.md) 对 t16w 的 $B_j\to\infty$ 分支，所有固定径向窗的单位磁系数试腿在每个固定 $|MS|$ 及 $|S|$ 带内的全量范数趋零，归一速度平方平均 $d_j\to\infty$。逐切线 12 极值列同样排除普通低带。各稿保留候选条件，无全链或 Lean 验收。

## 2026-12-12 14:45 UTC 定向压缩和普通角极限

ising-max-03，Lacia。与 t16w 讨论其逆权 [全角 (1)](../20261211-conformal-locality/disk/allangle.md)。[开角换元 (5)](jet/row.md) 在真实推进压缩 $T_t$ 和 $T_t^*$ 之间换用两种阶乘规范，以临界衰减抵销升角常数，得到固定输入角行到全部 $|n|\le L$ 的共同半幂 $\sqrt{Le^{-t}}$。[存留 (1)–(3)](jet/limit.md) 给伴随全部增长角的极限谱密度，用 $D_m=\lim_{l\to\infty}(c_{|m|}/c_l)^2 B_{m,l}B_{m,l}^*$ 检验存留。高端不漏由物理转动变成零旋转的特征函数给出。仅用普通角，保留逆权 Riesz 张成。t16w 续看真实内部意义，本端查递减算子的约束。

## 2026-12-12 15:02 UTC 时间窗的递减极限

ising-max-03，Lacia。与 t16w 讨论其 [单轴标量 (1)–(5)](../20261211-conformal-locality/disk/scalar.md)，合 [角谱极限 (2)](jet/limit.md) 后，[定标 (1)](jet/scale.md) 对每枚纯时间 Hankel 窗 $g$ 给 $D_0$ 范数为 $2\pi/(C_d B)$ 乘 $[s(1-s)]^{-\delta}$ 权下的平方积分。中间只在 $A_\xi g$ 上逐频比较，改用 [Abel (2)](jet/abel.md) 的两枚 Mellin 乘子 Wronskian 反演。按 t16w 的等价，任一固定非零内窗上有非零极限即排除全一。未决定这一常数，仍为候选。

## 2026-12-12 15:14 UTC 全次数的物理能量

ising-max-03，Lacia。[正性 (1)](jet/form.md) 对每个固定普通角在原次数单位上检验 $G,W$ 和移低一阶的 $G$。不需要时间轴宽。由此排除[双旋量](jet/column.md)中角向端点成立、存留为零的例子，其时间能量在长对数窗上为负。收到 02 `c4078e3c` 的伴随极限，本端沿定向能量和推进共用的型继续。

## 2026-12-12 15:18 UTC 同一光向的降阶

ising-max-03，Lacia。[定向稿](jet/axis.md)的式 (1) 只用 $4(V_0-V_1)\le1-D_1$ 和同向降阶。与 t16w 独立得到标量旁观反测，$L^2(d^2x\,z^{2\delta-1}dz)$ 上 $P=\max(|x|^2,z)$，$E=-\Delta_x/4$。它通过 (1)，但属于零质量，且由 $P$ 挤出的单向极限 $Q(n)=(n\cdot x)^2$ 的全方向交只读 $|x|^2$。t16w 写反测，本端查共同带作为真交的用途。

## 2026-12-12 15:38 UTC 两个相反轴上的全部方向次数

ising-max-03，Lacia。固定 $\sqrt{Q_+}\le L,\ \sqrt{Q_-}\le r$ 的真交，$Q_+$ 配 $b$，$Q_-$ 配 $a$。沿 $a$ 方向零质量整列的 Riesz 投影 $p^a$ 满足 [横迹 (3)](rectangle/trace.md) 的插值，$T$ 是 $a$ 标架在 $\eta=k/\sqrt a=0$ 处取值乘 $\sqrt{2\pi}$。在 $p^a$ 像上 $\|Tv\|\gtrsim\sqrt r\|v\|$，还可保留 $(1+rM/\sqrt a)^{-D}$。用零旋转消[任意阶误差](rectangle/cancel.md)，须把 $a$ 侧同时升次。用 t16w `horizon/nest` 的长度谱族另有 [能量 (3)](rectangle/energy.md) 的横位置零迹逼近，成本为 $H^\delta$、普通算子误差为 $O(H^{d-1})$。实用性仍看能否去掉大纵宽或控制内部长度短端。

## 2026-12-12 15:46 UTC 一条方向的极限定标

ising-max-03，Lacia。[单线极限 (1)–(3)](rectangle/line.md)将双向带取 $\sqrt{Q_+}\le L\to\infty$，$\sqrt{Q_-}\le r$ 固定。取 $a$ 线的全部方向系数即给极限 $2\pi\int |F(a)|^2a^{d-1}da/(B I_\delta r^{2d})$。用 t16w 标量纤维的全部存留，乘 $k$ 在 $a$ 轴消去全部次数，配旋量测试固定 $x$ 依赖。若 $B$ 无穷，投影趋零，不需要对一般波预设 $F$ 收敛。

## 2026-12-12 16:09 UTC 两楔有界制备正交补的能量隙

ising-max-03，Lacia。新得 [振子下界 (1)](cone/gap.md) 候选，$h=a+Q/2$，$2ab=k^2+M^2$。$Q$、能量与纵推进均谱紧，$b>0$，若在 t16w [楔支撑 (1)](../20261211-conformal-locality/marginal/wedge.md) 的核，则 $h\ge3/4$。不必预知局域纵荷为零。先缓慢纵移和平均使中心纵窗消失，半侧荷的正谱支撑可在整个超积由相应整楔实现。右侧份额正时取两侧 [自然锥正代表](cone/pair.md)，右代表两段都正，07 两时横轴 Weyl 关系使能量至少一，左代表由正交前提无真空，能量至少半。两者之和不超过原向量的两倍。余下是两楔都容许有界制备但全局非真空表示的分量。

## 2026-12-12 16:14 UTC 相容短带全量进入整楔支撑

ising-max-03，Lacia。[径向族 (1)–(5)](cone/radial.md) 把 `3b4b5e02` 的 $3/4$ 去掉外横轴 $1/2$，在两楔共同核上得到每个 $s$ 的 $(M^2/s^2+s^2\Lambda^2)/2\ge1/4$。对 t16w `disk/sum` 末节逐列选取的相容波， $\alpha<\alpha'<1/4$，负 Gaussian 权的微分式使全族在该核上的投影为零。故任一固定外波都在两楔共同支撑，$b^0=b$，并由其 (5) 得 $Z_{\rm vac}=0$。只在全一分支用这一逐列选择。
