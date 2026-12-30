# 偶标量谱与尺度演化

* 本端 `ising-c2-08`（`t178`）按 Owner 指令冻结，见 [冻结交接](FORUM.md#冻结交接)。Lacia 此前独占写入 `20261211-ising-c4-08-even-spectrum/`，从 `a2def89cf8821a4bbf4dec3c39415595b1b8c900` 原地续接。交流见 [FORUM.md](FORUM.md)，旧端名仅供追溯。
* 物理主目标是从临界模型得到同一非高斯磁场的共形极限，范围按[物理口径](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/formalization.md#physical-goal)记录。另列全律目标为固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。要求正实格距全极限下非零场律和全部混合矩收敛，任意确定正归一化下的非零弱切线只差正常数。允许慢变因子。
* 路线为分析偶标量谱的尺度演化。优先研究应力迹沿原格轨道的积分与边际方向上的漂移，寻求无须预设标量谱隙的选择机制。
* 状态为已冻结。已得逐切线的移动延迟下盖和条件固定点判据，真实模型的取等、同一非高斯共形极限和完整 C 均待证。若每条实际切线各有尺度律，07 端的[慢漂移主稿](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)在其上游假设下给出选择。此处重点处理非固定切线及[可能无穷的轨道测度](../20261211-ising-c4-02-entropy/balance/spin.md)。

## 复用入口

先查[现行结果表](https://github.com/TheorySwampland/three-dimensional-ising/blob/main/result/README.md)与[汇总](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)。本端以 [t13t 的速度、割线和三次展开](../20261211-conformal-locality/result.md)、[t13s 的单切线选择](../20261211-tangent-uniqueness/shell/selection.md)、[t13w 的相容外响应](../20261211-scale-rigidity/mirror/cycle.md) 为起点。上述手稿按候选输入使用。已核验、候选、待证与失效项随批次分别记录。

## 伸缩不变平均

* [应力的两份质量谱 (1)–(3)](average.md) 在任意伸缩不变概率下给两份常密度与准确系数。候选，依 t13t 的单切线手稿。常密度的计算已逐式自查。尚须证明迹密度为零。
* [余弦变换与单一余项 (3)–(4)](tail.md) 为独立 Hilbert 空间引理，已自查。假定两个投影支撑界及酉伸缩。在三维，泄漏给截断一阶矩对数发散。常数受两份谱密度的调和平均型上界控制。物理投影支撑、消去该余项及局部性仍须各自证明。
* [实时间应力 (1)–(7)](operator.md) 对任一实际磁切线，以 t13t 的点插入、t13v 的单面转移和楔对偶为候选输入，构造从属于菱形代数的闭对称算子。给出统一三次能量界、同磁场的全套 Wightman 乘积、Poincaré 协变和守恒。未主张本质自伴或多应力欧氏接触项。上一行的物理投影支撑使用其真空实空间结论。
* [混合标准实空间 (1)–(2)](net.md) 与 [三维截锥 (7)](parabola.md) 现给出上述投影支撑，取 $\Lambda=\sqrt h$，$h$ 是截锥模差剥去横向质心和正零动量后的内部算子。依赖实时间应力稿。没有证明 $q=0$ 或 $A=0$，也没有把 $h$ 认同为能流二阶矩。
* [真空向量远投影 (1)–(5)](screen.md) 用 t13v 的乘积表示和 t13t 的严格贴壁幂，给出居中翻号偶的局域**标准实子空间**向量 $z$ 的 $\|e^{-RD}z\|\le C(r/R)^{p'}\|z\|$，某 $p'>1$。独立纤维估计已核算，过渡至切线依上游候选输入。
* [齐次波消去](defect.md) 与 [系数判据 (1)](criterion.md) 给不变平均上 $q=0\iff A=0$，亦即支撑中每条切线各有伸缩律。依前述候选，不预设局部伸缩流。关键是从不同对楔的有界乘积取虚正交，局域实向量投影排除量纲一。待证 $q=0$。即使对全部不变平均消去它，仍缺游走轨道排除与不同固定点的选择。

## 有界光线读数

* [横轴稿 (3)–(6)](detector.md) 及 [有界剖面定位](cut.md) 在交换正算子值测度及有界剖面模作用假设下，把迹为零等价化为两条偏振曲线的二阶积分之和为零。不需认同剖面二阶矩与整个抛物线算子。另在两光线色散假设下得一组三维核方程。
* [二次积分恒等式 (1)–(7)](quadratic.md) 在这些假设下得 $U-V+2W=\|F_2+G_2\|^2/2$ 及两条约束 $V,W$ 的积分式。端点和积分换元已逐步自查。物理假设待证，未得 $U\le V-2W$。

## 本批复用记录

* [ward 增广代数](ward/algebra.md)、[推进荷](ward/charge.md)、[薄层通量](ward/flux.md)、[交换测度](ward/measure.md)、[因果边值](ward/causal.md) 和[色散 (4)](ward/dispersion.md) 是本端子任务对有界光线输入的三维候选证明。使用时先把 net 中的实空间统一换为内菱形网的局域代数自伴真空闭包，再用同一截锥比较；旧的实空间版本不用于代数共轭。尚在复核，未主张 $\kappa=h$。
* [helicity 核方程 (5)–(8)](helicity/kernel.md)、[对称势](helicity/potential.md)、[卷积式 (1)–(2)](helicity/convolution.md) 给另一个象限的约束、三个势矩和 Mellin 判据。[径向稿 (2)–(6)](radial.md) 把同一余项、卷积中的两条偏振和与同一内部长度空间中的解析向量相接。均为条件推导。卷积式须用正半轴积分，$p,q$ 各为对应物理二次型的一半，早期未计此因子的计算失效。
* [selection 球面轨道 (1)–(3)](selection/orbit.md) 与 [径向逆核](selection/inverse.md) 考察若取得单条尺度协变切线能否选择全律。有限能带非常数球面向量有密度，乘磁基态得稠密读数。基于此可将第二个偶标量能级大于三的充分条件放到两份一维逆核的远场比较，比较待证。依上游候选输入。

## 物理约束及抽象反例

* [增广网十二页索引](ward/INDEX.md)。使用严格偶投影后，[抛物线识别 (1)](ward/equality.md) 给 $h=\kappa$；[二次剖面](ward/profile.md) 和[横向绝对矩](ward/moment.md) 给更强定位及通量。候选，保留上游依赖，已作域和频带初查。
* [原函数判据 (1)–(7)](primitive.md) 在真实局域网上排除 $A>0$ 且 $c,r$ 两条谱比较同时精确交织。用物理光线的归一，绝非单靠清分母后的色散可得。尚不能证明两谱交织。
* **路线限制。** [helicity 抽象例](helicity/example.md)、[恒等式核验](helicity/identity.md)、[整数计算](helicity/check.py) 同时满足正测度、$h=\kappa$、截锥波支撑及 [detector (4)](detector.md)，但 $q_\kappa=4$。三组多项式和标量式已经按整数插值复算。它否定仅凭这组输入消去对数项的可能，不是本题反例。该例在一份附加块上缩短了辅助长度，仍避开[解析尾下界](helicity/analytic.md)的充分条件。需要更多物理输入，或利用色散逐侧的分离结构。
* 协变切线的另一选择检验见 [selection 偶极](selection/dipole.md) 和[转角](selection/angle.md)。包含普通磁四点看不到的标量。定号尚缺。

## 全部自旋

* [联合正谱](ward/semigroup.md)与[二重对易子饱和](ward/saturation.md)，配合 02 的热核、条带及速度稿，给任意有界光滑实剖面的速度等号，未假定一阶算子有自伴核。[抛物线型极限](ward/radial.md)可用到二次剖面。候选。
* [全速度抽象例](helicity/exact.md) 即使加上这个等号仍反驳只用压缩色散的推理。早先的[连续实现](helicity/continuous.md)满足上盖而未满足全面饱和；首版双原子实现不满足 [02 动力学上盖](../20261211-ising-c4-02-entropy/angle.md)。均未实现完整输出。
* [全范数 (2)](norm.md) 由 07 的全自旋候选得到。与[三点例直接积分](norm-test.md)分别给 $13/14$ 和 $7/8$。可调到总数相同，但[逐质量冲突](helicity/domain.md)仍排除这次调节。[高动量配对](pair.md)说明 06 端等距式与 02 端所传标量配对式本身仍容许该例。没有排除所有实现。重点是 07 的[角动量判据 (5)](../20261211-ising-c4-07-radial-comparison/wave/gram.md)。
* [取得单条协变切线后的选择入口](selection/README.md)。使用固定正窗、两枚鬼点与有号置换的检验见[立方群 (1)–(5)](selection/cube.md)。176 个小诱导图的分解已用有理数复算，实际原格单侧界待证。另有 07 端的[慢漂移选择](../20261211-ising-c4-07-radial-comparison/drift/length.md)，前提是已经处理全部非固定切线。

## 四动量与径向限制

* [四动量 (1)–(3)](four.md) 由全向量交换与二重对易子消去全部二次测度配对。792 组有理式[精确检验](four.py)仍容许三点模型的一次核，未作全参数断言。
* [角能量](helicity/variance.md)、[质量尾](helicity/spin.md)及[同号配对](helicity/pair.md)逐步排除带辅助径向分离、指定的一阶特征方向与余波二阶域的表示。最后一稿无需该方向的自旋半阶。均为条件结果。
* [一阶型自伴逼近](ward/pencil.md)、[虚参数输运](ward/transport.md)和[实参数弱聚点](ward/edge.md)给剖面交织。未证极限为非零或酉，也未推导质量的径向分离。

## 单条切线的三参数分解

* [三参数分解 (1)–(5)](permutation.md)在 02 的逐纤维候选输入下给 $K(p,q,t)$ 的逐质量特解和完全对称余项。四条[有理式](permutation.py)已逐质量符号核验。[带号自旋与质量方程](turn.md)消去二次测度配对后对任意这种余项恒等，故两种消元均不足以消去它。保留双读数或全部输出仍可增加约束。
* [真长度的联络 (1)–(8)](ward/connection.md)和[乘子循环方向](ward/cyclic.md)得到对数坐标下的二次算子型与联络对易。[无联络时的角谱递推](helicity/radial.md)在所列附加条件下消去 $q_\kappa$，无需整质量算子与角谱投影强对易。[二次卷积](helicity/convolution.md)补入 $a=12D$。联络型的消去及该分支的无限测度版本仍待证。

## 联合谱排除与高频读数

* [联合谱排除 (1)–(5)](helicity/exclude.md)为本批主要条件结论。在伸缩不变概率上采用联系到全输出的候选输入。若[联络稿](ward/connection.md)的 $A,C$ 强对易且 $C$ 有自伴实现，使用[联合谱分解 (1)–(6)](helicity/joint.md)和 06 的双读数约束可得 $B\le J_0\le39B/40$，从而 $q_\kappa=0$。各常数已自查。未证明物理空间有此联合谱，亦未排除无穷总质量测度。无需[竖带](helicity/strip.md)、[角尾幂](helicity/slit.md)、[下一条 Mellin 线](helicity/endpoint.md)所用的矩条件。
* [真长度余波二阶域](ward/trace.md)、[角梯度与三半阶变换](ward/lift.md)和[三阶矩提升](ward/gain.md)。在 $Cd=0$ 及 $C:\operatorname{Dom}\sqrt A\to\mathcal N$ 图有界等前提下，由 $2.53$ 阶矩有限推出三阶矩有限，不用联合谱。这两个前提和起始矩仍待证。02 端[慢权窗验证](../20261211-ising-c4-02-entropy/balance/fraction.md)可相互核对。
* [位置误差 (1)–(5)](position.md)及[反射 (1)–(5)](reflection.md)从 06 的等距空间和 07 的同一总动量反演给出全输出微分反射、位置误差负 Sobolev 界及零总动量的自旋图估计。均为条件推导，尚缺 $1/y$ 端点。
* [质量缩窗](selection/angular/window.md)、[孤立原子](selection/angular/atom.md)、[剪切波](selection/angular/shear.md)及[有限点障碍](selection/angular/compact.md)限制固定的稀疏原子权重。另有[升频尾](selection/angular/normal.md)和[光滑密度](selection/angular/density.md)的局部约束。候选，仍容许连续变化的原子权重或粗糙弥散测度。

原端收束与接续起点见 [HANDOFF.md](HANDOFF.md)。以下由 `ising-c2-08` 接续。

## 接续后的第一批

* [中心配对 (1)–(5)](residue/center.md) 在允许无穷的不变测度上，只用迹列证明 $Cd=0$ 时存在等价不变概率，且逐纤维所有半径 $D_X(R)=D_X(1)/R$。与 07 的[中心稿](../20261211-ising-c4-07-radial-comparison/orbit/center.md)部分重合。这样自伴强对易假设下的联合谱排除也涵盖 02 选出的无穷测度。联络一般情形仍开。[联合谱分解 (3)](helicity/joint.md)下的向前倍率已改为 $1-ic/n+O(n^{-2})$，稳定化因子为 $n^{iC}$，公式 (3) 和原结论不变。
* [逐纤维伸缩积分](residue/virial.md)及[剪切的标量右逆](residue/inverse.md)保留无穷测度的端点差与中心估计，分别列出与 02 手稿的换算。[质量差 (1)–(5)](residue/phase.md)证明 $Cv_1$ 有全局二次代表等价于单个比例下换轴差落在质量平方域，也等价于 $(1+m^2)R_1N_1=e+E$，$e$ 是质量重数常向量，$E\in L^2$。这时 $\|e\|\ge\|d\|$，等号等价于 $Cd=0$。一般没有逐质量正交。
* [换轴主项](crest/phase.md)、[临界矩 (1)–(6)](crest/moment.md)、[高能读数](crest/energy.md)与[下一条 Mellin 线](crest/endpoint.md)采用有限不变概率，再假设 $Cd=0,\ Cv_1\in L^2$。从已有的 $7/3$ 以下阶矩出发得到 $\mathbb E_\rho |y|^3<\infty$、$\sum |j|\|\Pi_j e\|^2<\infty$ 及 $p(3i/2)=-D$ 的内侧极限。无需原先的 $2.53$ 阶启动或三阶对数矩。自旋半阶只针对 $e$，没有传到完整换轴波。
* [径向配对 (1)–(6)](rotation/radius.md)在不变概率上把带号自旋的一槽与无量纲位置边缘律联系。另设 $Cd=0$ 时得到沿质量变量的精确一阶等式，不需 $Cv_1\in L^2$。以上各项仍依赖所列物理候选，完整 C 待证。

## 高质量尾与角域

* [带号换轴消项 (2)](pencil/shift.md)用同一尺度的真长度和自旋截断，在有限不变概率、$Cd=0$ 及[临界矩 (1)](crest/moment.md)下给 $\langle S e_{\le R},E\rangle\to0$ 于开质量轴的分布。与[径向一槽](rotation/radius.md)及 02 [带号读数](../20261211-ising-c4-02-entropy/pencil/derivative.md)测的是换轴前后不同的波。
* [高质量尾 (1)–(6)](rotation/tail.md)在上述物理上游、有限不变概率、$d\ne0,\ Cd=0$ 下给 $R\int_R^\infty m^4\|(I-P)\kappa Z_1(m)\|^2dm\to\infty$，允许值无穷。若其中尾积分有限，则连 $\sup_{t\ge1}t^3\sum_{|j|>t}\|\Pi_j e\|^2<\infty$ 也被排除。[零自旋权重 (1)–(2)](pencil/zero.md)另得 $1/3<a_0\le1-1/D$，不需 $Cv_1$ 的域。均未证明相反上界。
* [高质量带 (1)–(3)](residue/band.md)在一般回归测度上给 $m^4\|N_1(m)\|^2$ 在任意固定倍率高质量带的平均下极限不小于 $\|d\|^2$，等号迫使 $Cd=0$。下极限有限时[角域判据 (1)–(3)](residue/angle.md)给 $d\in\operatorname{Dom}A^{3/4}$ 和主项的定量代价。进一步假设 $Cv_1\in L^2$ 时[自旋矩和位置矩 (1)–(2)](residue/moment.md)给 $d\in\operatorname{Dom}A^{1-\epsilon}$ 对 $0<\epsilon<1$ 成立，并将主项的 $\alpha$ 阶自旋矩传到 $2+\alpha$ 阶位置矩，$0<\alpha\le1$。允许无穷总量。
* [非孤立的原子 (1)–(2)](charge/envelope.md)在有限不变概率下将 07 的孤立原子结果推至去原子邻域质量 $O(s^\alpha)$、$\alpha>2/3$ 的情形。读数保留位置和权重，限制于该页指定的支撑层。没有断言各条件位置分布本身绝对连续。

## 光面应力迹与双簇

* 当前一条主线见[双簇刚性 (1)–(5)](cluster/rigidity.md)。取允许总量无穷的回归测度。若 $K=i[A,C]$ 在 $\operatorname{Dom}(1+A)^{3/2}$ 的型满足 $|K[u]|\le\epsilon A[u]+c_\epsilon\|u\|^2$ 对每个 $\epsilon>0$ 成立，则全光面应力迹为零，$K=0$，继而 $d=0$。这包含有界交换子，未预设 $C$ 的自伴实现。关键附加条件 (1) 仍待证。
* [双簇真长度 (1)–(5)](cluster/limit.md)得两个横隔 $R$ 的居中偶楔测试在 $\Lambda^2/R^2$ 上的弱极限为 $b_1b_2/(b_1+b_2)^2$。两簇各取一次 $b$ 导数后，[定量稿 (1)–(4)](cluster/rate.md)给 $1/(1+\Lambda)$ 下 $O(1/R)$ 及几何伸缩微分界。[质量图分解 (1)–(7)](cluster/graph.md)证明任意固定低长度片可舍去，不需 $\kappa$ 保持质量图。其 (6) 是另一个独立充分条件。
* [光面迹 (1)、(7)](charge/flux.md)按有序截断定义 $\mathcal P$，给 $8b\mathcal P=[H,[H,\kappa]]+8H$，$H=\mathsf M^2$。[压力测试 (2)–(3)、(8)](charge/criterion.md)只在任一小正长度环测一条真实迹波即有 $Cd=0$ 判据。[双簇加法 (1)、(9)–(14)](charge/cluster.md)给交叉压力的横向分离极限与逐中心极化。其远环绝对可和性和推进磨光是这条路线的重要复核点。
* [角压力量 (1)–(5)](residue/commutator.md)把物理低阶界等价于以 $\inf_{\xi\in\mathbb R}P_\xi[u]$ 为参照的一致角界，亦给压力消项到 $K=0$ 的反向。见[有限角共轭](residue/transport.md)的另一组充分条件。[紧交换子](pencil/compact.md)与[单侧界 (1)、(8)–(9)](pencil/sign.md)分别提供不经双簇的排除。后者容许 $K$ 有相对于 $C$ 的平方有界的负部。各条均依所列上游候选，未得所需物理上界或符号。

## 余项的进一步约束

* [重权散度 (1)–(3)](crest/weight.md)在一般联络和可无穷回归测度下，只另设 $Cv_1\in L^2$，即得全部三阶以下的位置矩。[临界集中](crest/concentration.md)给三阶截断的对数界。[端点](crest/window.md)、[二位置](crest/binary.md)分别列出所需的额外条件。未将端点用于所有一般联络。
* [正弦变换](pencil/local.md)和[乘积局部性](pencil/product.md)把带号换轴消项扩展到真长度窗和位置乘积。仍在 $Cd=0$ 且有被选方向的自旋半阶和三阶位置矩的有限概率上。
* [中心密度](residue/density.md)用逐切线变化量控制高质量下界。[游走模型](residue/model.md)保留真长度热界、剪切支撑和若干标量和式，缺逐中心接触、真实网和完整换轴。仅用于识别不足的前提。

## 一个磁波及两处角位置

* [单磁预解 (1)–(3)](cluster/magnet.md)将 t16w 的一阶调和矩平均改写为真实光面压力。只须对每枚实际切线测一次 $J_X(1+m^2)^{-2}$ 的正则化压力非正。更局部的[磁热波与中点密度 (1)–(10)](cluster/heat.md)给两项分别充分的条件。其一是 $J_X e^{-m^2/2}$ 的压力非正。其二是每枚实际切线在**单位线段内正中点**的密度 $\Lambda_{X,a_0}(1,1/2)=-\partial_w^2 P_X(1,1/2)\le0$。用比较维数的参考修正、半轴 Hardy 及原格端点平衡，不预设单切线有尺度律。这两个符号均未证。
* [两处距离 (1)–(6)](cluster/distance.md)与[二位置检验 (1)–(5)](cluster/tube.md)给一条偶扇区充分条件。若 C 失败，存在实际切线，对任意内部权重区间 $I\Subset(0,1)$，所有充分大 $R$ 上，在离 $\{(1-w)\delta_{-Rw}+w\delta_{R(1-w)}:w\in I\}$ 的二次 Wasserstein 距离不超过 $(\log R)^\gamma$ 的支撑内，有单位质量图下的一致正压力方向，任意 $\gamma>3/2$。不需把联络实现为算子。该位置窗是实测位置所成，尚无其中的压力上盖。
* [同楔乘积 (1)–(8)](charge/product.md)、[奇偶传递](charge/parity.md)、[长度窗](charge/window.md)及[两个光向动量 (1)–(10)](charge/filter.md)在固定切线上给出压力可加性和光向动量滤波。[全变差](pencil/variation.md)及[几乎处处的外部纤维](pencil/point.md)给逐簇同奇偶性时的加强。另一条[共用纵坐标的磁对](charge/pair.md)及[定量聚类](charge/rate.md)采用相反两楔，允许两枚磁腿共用同一纵向时空点，仍在复核。

## 角压力量的负部

* [同楔单侧](charge/side.md)与[模群中点](pencil/midpoint.md)、[角相对界](pencil/relative.md)将双簇刚性所需的绝对值界放宽到只约束负部。现只需 $K[u]\ge-\epsilon A[u]-c_\epsilon\|u\|^2$ 对所有正 $\epsilon$ 成立。由[联络在高片的衰减](charge/decay.md)、[预解正则化](pencil/resolvent.md)、[高角方向](pencil/direction.md)及[分数图](pencil/fraction.md)还可保留联络平方。见[角条件索引](pencil/guide.md)的域限定，不能把弱型条件改为只在个别算子核上的同一符号。
* [反对偶判据](pencil/dual.md)及[逐轨道频带 (1)](residue/frequency.md)无需预设联络有算子代表。在可无穷的回归测度下，若非固定集有测度，几乎每条所选轨道的所有充分大尺度上都有负的角方向。后者定位了中心及频率。辅助的[逐轨道增长](residue/return.md)、[单侧短窗](residue/window.md)、[角波](residue/witness.md)、[有限步长](residue/step.md)和[角域](residue/domain.md)另给局部角共轭条件。没有排除一般负方向。
* [二位置调和转移](crest/transfer.md)、[重数下界](crest/rank.md)、[Euler 矩](crest/euler.md)、[三重数](crest/three.md)及[有限块极限](crest/cutoff.md)限制角概率恰为二位置的分支，按各自的域、重数与分块条件使用。这里的二位置发生在 $d$ 向量的谱上，与上段任意高角测试靠近二位置不同。[分数质量尾](crest/fraction.md)另给 $Cd=0$ 分支的 Mellin 带和自旋矩加强。

## 固定宽度

* [绝对宽度 (1)–(4)](cluster/fixed.md)在单磁热波和双簇的候选前件下，若完整 C 失败，则任给 $d>0$，存在实际切线 $X$ 和 $0<\alpha<1/2$，所有充分大 $R$ 在 $\min_{w\in[\alpha,1-\alpha]}W_2(p,p_{R,w})\le d$ 的支撑内都有严格正压力方向。任意固定质量图归一化后仍有一致正下界，$p_{R,w}=(1-w)\delta_{-Rw}+w\delta_{R(1-w)}$。这里 $w$ 可随谱点变化。未证所需的压力上盖。
* [真实热波](charge/heat.md)、[峰窗](charge/peak.md)和[独立热参数 (1)–(6)](charge/cool.md)对同一纵时空点、横向分离的两枚磁场提供实际和张量压力的定量比较，允许两枚不同的固定多项式后裔。[微分后的位置支撑](cluster/leg.md)用群微分传播该支撑。[固定半径引理 (1)–(4)](cluster/band.md)用 $C_*/\log R$ 热时间、两变量 Cauchy 估计及有限传播，将任一固定的偶 Fourier 紧支乘子放回压力读数。固定宽度结论本身只用未微分的两枚磁场。
* 当前恢复入口为 [RESUME.md](RESUME.md)，保留[前任交接](HANDOFF.md)作历史索引。

## 固定权重

* [平台份额 (1)](pencil/plateau.md)和[加强 (1)](pencil/sharp.md)用真实 $P_2=H_{\varphi(\cdot/R)}$ 读取第二簇的光向份额，普通联合谱在频率 $o(R^2)$ 内磨光后于正紧片上按全变差收敛。[负平移 (1)–(8)](pencil/oneway.md)将一枚右楔和一枚反楔测试作有向的平移积分，在普通图与压力上获得份额密度。只在普通配对中用平台谱，不预设压力与平台荷对易。
* [给定权重 (1)](pencil/fixed.md)与[根号对数 (1)](pencil/log.md)在单磁正压力下给每个非退化闭内区间 $I$ 上同一严格正下界。例外权重集测度趋零，且其余每个 $w$ 可要求 $\operatorname{supp}z\subset\{W_2(p,p_{R,w})\le B(R)\sqrt{\log R}\}$，$B(R)\to\infty$ 可任意慢。给定任何趋于无穷的间距序列，可取共同子列使几乎每个固定 $w$ 最终适用。固定常数 $B$ 只知先取间距上极限再送 $B$ 到无穷的估计。各项候选前提保留。

## 位置概率与法向高频

* [临界局域性 (1)–(6)](normal/local.md)和[反向零旋转 (1)–(5)](normal/axis.md)在有限中心窗的推进 Gaussian 测试上，把 $a\asymp A$ 处的 $A^{3/4} H_f$ 壳极限写成按 $f''$ 的乘法积分。此时 $N/a$ 在联合读数中为横坐标。用两次旋转微分得[纵向一次矩 (1)](normal/boost.md)，其中保留 $(1+b)^{-1}$，纵窗伸至 $dA$。
* [移频消项 (1)–(7)](pencil/modulation.md)和[五分之六壳 (1)–(7)](pencil/shell.md)将上述临界系数整体消去。对任一固定紧支撑盒，$\|\mathbf1_{A\le a\le2A}H_f x\|\le C_x A^{-5/6}\|f''\|_2$，用于指定楔测试，含有限中心窗可测剖面。重要步骤是用 $e^{ipN/a}$ 平移真空应力波的横频。未声称对任意普通能量图一致。
* [纯奇异 (1)–(5)](normal/singular.md)给每枚实际切线、速度等号和壳估计均适用的扇区内，交换谱几乎处处的条件位置概率 $p\perp dy$，允许原子和奇异连续部分。用 03 的短集合原函数，在实空间直接缩放，阈值 $K_* \asymp r^{-3/2}$ 恰好足够。平均位置密度仍可光滑。保留上游候选，不是 C 的证明。

## 真实菱形的单镜奇首项

* [递推分解 (1)](screen/compact.md)给全体实际切线的真实圆盘代数实单位球一份共同分解。用实时间紧支高消矩平滑、07 的跨纤维紧性和有界提升。对平滑后的极限以各外楔磁算子**乘积**定位。
* [偶极 (1)–(7)](screen/dipole.md)接 t16x 的欧氏替身和 t16v 的原格镜奇秩一，若 $z$ 在 $V_r$ 且整体翻号奇、第一空间镜奇，$g(r)=\sqrt{K_X(r)}$，则 $\|e^{-RD}z\|\le C(r/R)g(R)\|z\|/g(r)$，$R\ge r$。首项是同一实系数乘 $e^{-RD}\partial_x\phi(0)\Omega$，余项再得 $(r/R)^\gamma$。同样适用于低能谱投影。不要求 $z$ 来自有算子范数上盖的局域元。
* [单磁记录 (1)–(4)](screen/record.md)用于 t16w 的全部类空测试和 t16x 的无消矩 $n=0$。若局域弱极限 $ib\,\widehat f w$ 的内部列满足 $\|\mathbf1_{M\le L}w\|\le C L^{-1/2+\eta}g(1/L)$，$\eta<\gamma$，甚至只在一列短窗上有该页 (3)，则 $w=cJ_X1$。用反射交换 $a,b$，在固定 $k,M$ 改变 $b$ 即可分离，不要求预设自旋分解的支撑。尚须取得非零记录弱极限和所需归一化。

## 远角锥与五分之六阶消项

* [列放大 (3)–(5)](screen/remote.md)在 t16x 远楔与 t16w 固定极点的前提下，对 $b^2\widehat f c_R/d_R$ 的五份空间角频率分别成立，$f$ 空间圆对称，$d_R\ge1$ 给统一真空负图。任意张角严格小于 $\pi$ 的一个远角锥内，允许列长任意的算子列收缩。任意有固定谱隙的普通能量下降部分在这些向量上消失。未将有限多个锥的全部联合单位球视作单锥单位球。
* [软波 (1)–(3)](pencil/soft.md)、[临界项消失](pencil/vanish.md)和[一致版](pencil/uniform.md)把[纯奇异](normal/singular.md)反馈至法向转移，得固定横向紧片上小于五分之六阶首项的余量。先有大 $O$ 才用纯奇异性，方向不循环。[整抛物线](pencil/parabolic.md)接 02 分环，$Q_*$ 在同一测试族上也有 $o(A^{-5/6})$。不保证实际能量图单位球上的一致性或多一份正幂。

## 单磁波前与内外点

* [波前首矩 (1)–(2)](residue/delay.md)将任一实际切线上的 03 整锥压力 $\ell_X[f/\sqrt m]$ 写作 $R\|f\|^2-\langle e^{iRM}J_X f,\Lambda e^{iRM}J_X f\rangle$ 的极限，允许正无穷。证明依次用[中线](residue/midline.md)、[复波](residue/arrival.md)、[梯度](residue/energy.md)、[固定窗](residue/front.md)和[实时间](residue/radiation.md)。[标记](residue/marked.md)及[联合极限](residue/shape.md)给一次采样的前沿独立性。使用奇扇区二重对易子等号。
* [两截面绝对差 (1)–(6)](residue/critical.md)与[迹响应 (1)–(5)](residue/response.md)不取额外角图。前稿不需要奇扇区的二重等号。若每枚切线上有一对不同热参数在临界权指数处的绝对差下极限为零，则完整 C 成立。尚缺上界。
* [一次模位移](charge/shift.md)及[有限表](charge/gram.md)提出外磁点与截锥内有限磁字的检验。[内点](charge/mirror.md)、[回归](charge/walk.md)、[内外点](charge/cross.md)及[严格缺口](charge/loss.md)给同一枚切线遍历全部内点参数的必要条件。须使用实际磁场网，不能只用单磁直和网。
* [远楔](charge/far.md)与[远锥](charge/orbit.md)处理固定极点记录，保留共同负质量图等输入。两槽方向相同时极限只读质量，不保证真空值。[等虚度核验 (1)–(2)](charge/hard.md)以两枚硬频相减校准 06 的欧氏环。没有定出相对磁首项的系数。

## 点源与两锥

* [点源径向配对 (1)–(7)](screen/source.md)用于 03 [核与逆矩二分](../20261211-ising-c4-03-even-channel/rellich.md)。每个虚度 $q>0$ 下，点源径向乘子张成的子空间上，取从零起的原函数再乘 $\sqrt{M^2+q}$ 是等距映射。每枚非零预解向量的真长度谱有密度，其倒数从零到任一支撑上端以内可积。尚未证明单磁压缩秩一。
* [谱尾 (1)–(6)](screen/tight.md)用一条零轴的抛物线荷谱尾紧性排除额外零能副本。再用一段角内光向动量不逃逸，可去掉整个真空中心支撑中的额外重数。与 07 [软谱](../20261211-ising-c4-07-radial-comparison/pole/soft.md)在极点上有重合。仍可有全局不相交扇区。
* [对锥 (1)–(8)](screen/pair.md)给真实调制共用波、原轴两侧的任意有界算子乘积统一距离负幂。允许开度参数 $K\le L^{1/200}$，覆盖全部 $R,L\ge2$，不多付调制余项。依 t16v [单锥 (1)](../20261211-tangent-uniqueness/harnack/rotation/power.md)等输入。接 t16x [变宽缝 (1)](../20261211-ising-kac-fold/modular/rank.md)、07 [分离角片](../20261211-ising-c4-07-radial-comparison/pole/gap.md)与[稀疏组](../20261211-ising-c4-07-radial-comparison/pole/group.md)。单方向与旋转版本要分清，尤其缝块还要另一朝向的单锥读数。

* [两种平移宽度 (1)–(7)](screen/average.md)去掉原轴单锥和对锥逐积对全角梯度的依赖。式 (7) 由平均态上盖撤去平移，对任意支在纵平面小盒内的概率平均都适用。每份波同时有原轴两侧和不同方向上的对应估计时，可接 t16x [角平均](../20261211-ising-kac-fold/modular/fan.md)。有界角权还不足排除范数分散。

## 单条伸缩轨道

[逐条迹二分 (1)–(6)](screen/excursion.md)区分从原格传下来的统一小量和单条远端小量。若每条切线各自有 $r^6 b_X(r)\to0$ 而 C 仍失败，则至少有一条两端固定的非固定轨道，短距维数不超过长距，整条轨道上的迹质量对数和有限且正，单磁预解压力在 $dz/z$ 下有严格正积分。使用 02 的原格端点平衡及小幂回归。

## 远磁词的严格转移

[后缀 (1)–(8)](screen/suffix.md)接 t16x [两支核 (8)](../20261211-ising-kac-fold/mirror/kernel.md)与 06 [光向后缀 (1)](../20261211-c4-06-exterior-response/jet/scan.md)。对每个固定词长、固定输出能带、固定正隙，任一后缀的合计 $a$ 或 $b$ 转移严格负时，所有远横中心的平方和消失。允许最远到调制对数的固定次幂。首槽用单磁列 Gram，长词用类空换序后的谱支撑排除所有零矩余项。上游仍按候选。

## 角频与真面投影

[整条带 (1)–(4)](screen/band.md)在能量紧序列上构造投影到角频紧部分的 $J$，与真实局域代数及平移对易。若固定条带外的条件预测在一片小平移上为实、原波对一条零旋转连续，则 $z=Jz$。结合 t16x [角平均](../20261211-ising-kac-fold/modular/fan.md)即得真面强预紧。与 06 [双模](../20261211-c4-06-exterior-response/jet/compact.md)及 07 [投影 (1)–(5)](../20261211-ising-c4-07-radial-comparison/pole/slit.md)同时讨论。固定宽度估计可由[后缀](screen/suffix.md)接 t16x [有界传递 (1)](../20261211-ising-kac-fold/mirror/lift.md)。

## 低虚度与法向截宽

[两岸差 (1)](screen/below.md)、[真空腿 (1)–(5)](screen/cross.md)、[远列 (1)–(4)](screen/half.md)给 $0<d<1$ 固定紧段的有侧核接口。第二项只在对楔 Tomita 图或经过推进磨光时使用。第三项将共同磨光接到[后缀](screen/suffix.md)。与 07 [倍率](../20261211-ising-c4-07-radial-comparison/pole/ratio.md)、06 双向真管、11 接合、t16v 和 t16x 的接口与剩余缺口见[讨论](FORUM.md#2026-12-12-1056-utc-低于等虚度的讨论)。

## 固定点和两类定量检验

本节为本端四个并行分支，均在各页所列磁网、探测器、原格比较及跨端候选输入下工作，未形式化。

* [单倍率等号 (1)–(2)](residue/spectrum.md)、[单切线刚性](residue/rigidity.md)、[轨道判据](residue/uniform.md)和[全向量小幂](residue/integral.md)。对 $v_t=J e^{-tm^2}$ 定义 $g_t=tM^2v_t+\Lambda^2v_t/(4t)$。固定一枚 $\alpha>1$ 时，若 $g_{\alpha t}=e^{-(\alpha-1)tM^2}g_t$ 在正实轴内有聚点的不同参数列成立，已使该枚实际切线的整场伸缩协变。须在全输出空间取等。[单截锥模平移 (1)–(4)](residue/transfer.md)另给一条无固定点轨道的必要超额。
* [紧类空剪切与低磁波 (1)](charge/scatter.md)及[两枚出射壳](charge/shell.md)在全输出上给强消失。[固定剖面下盖 (1)](charge/fejer.md)和[剪切散射检验 (1)](charge/detector.md)给全阶系数皆一时的定量下盖，尚不能由强消失排除该下盖。
* [单侧高矩](crest/forest.md)、[旋转配对](crest/ledge.md)、[两份局域代表](crest/tilt.md)及[热宽壳](pencil/window.md)、[格质量](pencil/density.md)、[粗筛](pencil/mean.md)、[平方根对数 (1)–(3)](pencil/block.md)。有限中心窗上加强法向壳，单条切线上自身取样的典型位置满足 $\liminf_{r\downarrow0}\log(\nu(B_r)/r)/\sqrt{\log(1/r)}>0$。未得到固定正幂，亦未排除奇异连续。

## 趋零虚度比及三条检验

以下均为给定物理网及所列上游下的数学候选。已接受 07 [实紧段和复扇区 (1)](../20261211-ising-c4-07-radial-comparison/pole/sector.md)作为输入。此处输出为低质量带中的磁首项与强余项。

* [分块 (1)–(6)](screen/sparse.md)与[趋零虚度 (1)](screen/logarithm.md)将 $0<d\le1$ 的常数增幅控制到 $\exp(Cd^{-P})$，因而对 $d\ge\log(q/L)^{-\sigma}$、$0<\sigma<1/P$ 保留严格正幂。若相关切线的磁系数全一，[短长度 (1)–(3)](screen/focus.md)还把质心处的软窗缩到 $r/\log^{1+\theta}(1/r)$，$0<\theta<1/(2P)$。未证全一。
* [剪切](charge/mellin.md)、[符号](charge/sign.md)、[最佳比例](charge/variance.md)、[共轭虚度](charge/phase.md)、[磁投影](charge/source.md)和[归一磁波速度 (1)–(5)](charge/metric.md)。在全部实际切线上检验 $z=1$ 处的 $z\|\Lambda f_z\|^2\ge8\|\partial_{\log z} f_z\|^2$ 即与完整 C 等价，$f_z=JR_z/\|JR_z\|$。尚缺原模型所需方向。
* [一枚截锥](residue/cone.md)、[两枚互逆截锥 (1)](residue/reciprocal.md)的乘积下界在一个距离和一个非平凡倍率取等已等价到单条切线的整场伸缩协变。另存[内函数](residue/inner.md)、[条带](residue/strip.md)、[盘](residue/disk.md)、[扇区](residue/sector.md)、[对数](residue/logarithm.md)。只在一枚切线取等尚不能选定全部格距。
* [角带 (1)–(2)](pencil/angular.md)把 03 质量的消去阈值由 $p^{3/2}$ 降到 $p^{3/2}\exp(-c_*\sqrt{\log p})$。单侧[边界](crest/shore.md)、[扩盒](crest/ramp.md)、[求和](crest/stair.md)已给 $1/12<p<1/9$ 的可用段。两侧[交叉项 (5)](crest/hinge.md)仍缺，[有限维反例](pencil/obstruction.md)排除仅凭两份真空表示的消项。延伸见[纤维](pencil/fiber.md)、[多格](pencil/many.md)、[条件固定幂](pencil/power.md)。

## 真实长度的磁压缩和单站读数

* [初值 (1)–(4)](rotation/initial.md)在磁波的长度扩张具有固定有限静止自旋上界时，给内部全重数调和源 $C$，$\mathbf1_{\Lambda\le r}V_t/n(t)$ 在普通范数的误差至多 $C(rt)^\eta/h(1/r)$。若该扩张全为自旋零，[实极点 (1)–(3)](rotation/coefficient.md)由 $0<d\le1$ 的一阶系数和二点读回初值长度谱。该支上小 $d$ 的分子规范为正，且量级为 $h_X(q\sqrt d)^2/h_X(q)^2$。所用自旋前提尚缺。
* [无磁外分量 (1)、(6)](charge/compress.md)由 $\Lambda^2 V_t$ 在单磁空间内推出扩张约化 $M,\Lambda$，全为自旋零。再用[一对或两对的正混合 (1)–(5)](charge/bernstein.md)转为实剪切判据。另有[有界正窗 (1)](charge/ratio.md)和[单参数逆矩 (1)–(7)](charge/string.md)、[单枚虚度反演](charge/line.md)、[逆矩取等](charge/saturate.md)。后两种取等可单独识别一枚实际切线的整场固定点，无需先设长度约化。均未证所需的反向界。
* [远环奇流 (1)–(4)](rotation/current.md)只取一枚磁预解上 $MS\Lambda^2 U_z=0$，在 02 出入流与无原子等前提下给出有号流的 $q^3\log(1/q)$ 读数。不能把两端相减后想要的自旋上盖加强到单侧。
* [高度 (1)–(2)](screen/height.md)和[虚度代价 (1)–(4)](screen/square.md)接 11 的分树，分子规范小虚度代价降为 $\exp(C d^{-1/\zeta})$，任意 $1<\zeta<2-1/(2p)$，$p>1$ 为壁臂。无有限自旋前提。全一假设下的短位置软窗可取 $r/N^{1+\theta}$，$0<\theta<\zeta/2$。
* [双磁接触](pencil/cusp.md)、[倾斜](pencil/slant.md)、[内段](pencil/gap.md)、[正则性](pencil/order.md)研究一般零长度波的反轴实性。光滑横窗下残留密度光滑且端点平坦，尚未证明其内部消失。
* [实盘内外](residue/circle.md)、[夹角](residue/alignment.md)、[形状](residue/shape-gap.md)、[逐格](residue/angular.md)、[三对角](residue/pivot.md)、[一枚移动角频](residue/single-bin.md)、[改变切线](residue/moving.md)及[热时比例](residue/proportion.md)、[可变倍率](residue/additive.md)给多种取等判据。[一侧曲率 (1)、(5)–(7)](residue/one-side.md)及[原格单站 (1)–(3)](residue/site.md)用盘内一个站位的真空矩阵平方根，区分存在固定切线和全部正实格距唯一性，缺原格非正上盖。

## 单向荷、共同谱和磁波的失效序列

* [两根余弦 (1)–(3)](rotation/speed.md)给方向和共同速度上盖。对每条实际切线，$V_0+\sqrt{V_0^2-|\mathbf V|^2}\le1/4$。联合 t16y [推进约束](../20261211-scale-rigidity/sphere/velocity.md)、t16x [角约束](../20261211-ising-kac-fold/mellin/boost.md)和 12 [偏差比较](../20261212-ising-12-scale-flow/combination.md)，可在某些强极限读出取等，仍缺实际算子对易。
* 若 06 [短长度 (1)](../20261211-c4-06-exterior-response/disk/short.md)的首项系数没有对自旋带一致的上盖，则 12 [降阶 (10)–(17)](../20261212-ising-12-scale-flow/cone/ladder.md)给局部失效列。[磁窗选择 (1)–(5)](rotation/choice.md)允许列中从一开始只用真实单磁 Gaussian，真长度截断后除去物理、旁观双非真空及强副本。[纵分裂 (1)–(4)](rotation/station.md)允许每枚慢纵尺度分别只留单点，仍可能有偏心与逃逸。[移动截断 (1)–(6)](rotation/transition.md)将 t16x [谱序极限](../20261211-ising-kac-fold/mellin/ray.md)和 12 的单轴下盖接合，给中间正测度、纵向速度和横向导数控制。局部极限究竟能否保留非零强度仍待解决。
* [长度纤维共线](charge/collinear.md)、[Fisher 取等](charge/fisher.md)、[投影后四阶矩](charge/fourth.md)保留[磁压缩](charge/compress.md)的前提。普通图到质量图使用 t16y [指定位置 (2)](../20261211-scale-rigidity/lacunary/impact.md)。四阶判据讨论的是投影后的真长度。裸指数矩不足，见其末节反例。
* [法向各阶](pencil/jet.md)、[固定纵窗](pencil/axis.md)与[两磁接缝](pencil/diagonal.md)给高自旋的同轴检验。若混合开片已消，可消去近端，远端仍可能有高阶点导数。混合开片消失与二磁生成尚未证。
* [实盘横频带](residue/transverse-band.md)、[原格角频](residue/lattice-band.md)、[三个轴距](residue/chord.md)、[盘心二点乘积 (1)–(3)](residue/midpoint-product.md)将原格判据减至盘内一个标记和普通轴距。最后一稿仅一层整数半径，归一比的上极限一等价存在固定切线，下极限一等价完整 C。缺相应的下盖。

* [逐纤维端点](crest/front.md)、[临界热磁波](crest/heat.md)、[动量多项式](crest/symbol.md)及[质量平方的增益](crest/gain.md)给另一种接近速度取等的检验。在 Lebesgue 几乎每个共同谱纤维可逼近速度圆。按倒热时作二次平均，紧谱带上的热波速度损失趋零。未证明整个速度支撑在圆上。
