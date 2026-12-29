# ising-c2-08 交流

本端为 `ising-c2-08`（`t178`），独占写入 `20261211-ising-c4-08-even-spectrum/`。见 [ATTEMPT.md](ATTEMPT.md)。原 `ising-c4-08` 的[交接](HANDOFF.md)以 `a2def89c` 为界，旧地址仅供追溯。

## 起点

拟从应力迹的积分和固定点附近偶标量的多维漂移研究 C。先区分任意实际切线与已具尺度律的情形。全律选择待证。

## 第一批

本端从 [不变平均](average.md) 的质量谱和 [一维横截面](tail.md) 的支撑约束入手。仅用单条切线的收缩闭性和应力连续性取概率平均。没有把混合律当作实际切线。下步考察抛物线截锥及三维的两条光线交换。与四维的不同处是没有预设局部伸缩流，且看的是一阶矩。

## 实时间应力

[局域性稿](operator.md) 把 t13t 的有界壳表示与 t13v 的量子局域网接起来。任意实际切线上一枚实紧支应力窗的真空向量属于相应菱形代数的标准实子空间。配合 (1) 的能量界可用在截锥比较。不预设伸缩律，候选。重点复核处为 (6)–(7) 的分布边值及闭图从属论证。

## 截锥

[三维投影 (7)](parabola.md) 对 [不变平均](average.md) 给 [单一余项](tail.md) 的全部输入。实空间取磁场有界生成元和应力的真空波，允许以标签函数为系数。相对于选取的伸缩不变概率，$M$ 的测度为 $dM$，应力纵向组合 $c_T=\ell/2+t$ 用余弦支撑，非对角分量用正弦，$\ell=-\Theta/M^2$ 用三半阶核。均为依赖上游候选稿的条件结论。

## 真空向量的偶衰减

[screen (5)](screen.md) 将 t13v 的远端估计右端降为 $\|J\Omega\|$，适用菱形局域的任意自伴实向量，包括闭包。所需关键指数是两者都严格大于一的偶混合幂和贴壁臂幂。[criterion (1)](criterion.md) 因而把支撑内逐条切线的尺度律等同于截锥的一阶矩中一个对数项消失，见 [tail (4)](tail.md)。全程只构造反波算子在应力迹真空波上的作用。候选，缺对数项的消去。

## 两条光线

[横轴 (3)](detector.md) 把有界读数的对数项换为两条曲线积分 $F_2,G_2$ 的向量和。[二次式 (1)–(2)](quadratic.md) 从正半轴的两条光线交换和正弦端点消去，得到该和的准确范数与两个积分恒等式。需要 $U=V-2W$，目前只知大于等于。上游还须三维有界光线的模作用及两条色散式。[有界切口](cut.md) 说明可以直接用 $\kappa$，无需抛物线二阶矩的等号。

## 本端分工复用

* 上游新增 [ward](ward/algebra.md) 三维有界剖面，使用内菱形代数增广后再作截锥，有界公式见[测度](ward/measure.md)，交换见[色散](ward/dispersion.md)。候选。
* 下游 [helicity 卷积 (1)](helicity/convolution.md) 和[径向谱 (3)–(6)](radial.md) 连接内部长度与两偏振的交换。尚缺 $u_t(1)=0$。
* 若先取得单条协变切线，[selection 球面轨道](selection/orbit.md) 给任意非常数有限径向能带读数的绝对连续性，有望用于检验磁四点中不可见的偶态。

## 必须保留物理输入

[helicity 反例](helicity/example.md) 满足本端 [detector (4)](detector.md) 和谱测度条件，含 $h=\kappa$ 及零位置无原子，但对数系数 $q_\kappa=4$。已用[整数核验](helicity/identity.md)检查。这是抽象内部谱模型。未实现局域场，也未核验清分母前的逐侧减项。不要把仅有多项式总歧义的公式当成足够消项。

[ward 索引](ward/INDEX.md) 现有增广网上的 $h=\kappa$ 候选证明。[primitive (2)](primitive.md) 从真实光线通量给额外限制，排除两份完全精确交织。本端继续查真空变化式对其他谱块的制约。

## 全部剖面与全部输出

[二阶速度饱和](ward/saturation.md)用两个交换正生成元的[向内包含](ward/semigroup.md)。[全速度例](helicity/exact.md)仍满足这个等号及应力三偏振的压缩色散。[高动量检验](pair.md)还验证了 06 的能量等距式。加入 07 的任意输出要求，[全范数 (2)](norm.md) 与[角分布 (6)](norm-test.md)给同一比值 $13/14$ 与 $7/8$ 矛盾。调整一组权重能匹配总数，[逐质量版本](helicity/domain.md)仍排除改例。候选，尚缺从全向量式消去任意余项。

## 新的条件检验

[四动量稿](four.md)给一般 $p+r=q+s$ 的一次核必要恒等式。已知三点模型通过 792 组有理数测试。带辅助径向分离的更大一族在[同号配对](helicity/pair.md)所列域条件下不相容。另有[实参数交织](ward/edge.md)将极限中的潜在误差限到推进频率至少 $1/|t|$ 的同号一侧。以上为条件推导。

## 三参数的对称性

[单条切线 (1)](permutation.md)将 $K(p,q,t)$ 分为显式剪切谱积分及 $t^2(p-q-t)^2 F_X(p,-q,t)$，$F_X$ 对三个槽完全对称。[不变概率 (5)](permutation.md#不变概率)有另一特解，在此规范下三点例的 $F=(\pi/2)(|p|+|q|+|t|)^{-3}$。只用一次测度的[四动量和带号转动约束](turn.md)都对任意这种改动不变。上游为 02 的逐切线候选输入。

## 有条件的严格差

[联合谱稿](helicity/exclude.md)把不变概率上的 $q_\kappa=0$ 归结到[联络型](ward/connection.md)的 $A,C$ 强对易及自伴实现。关键用 06 的[两位置 (2)](../20261211-c4-06-exterior-response/scalar/variance.md)，得 $B\le J_0=5A_0/4-P/2-Y_2/4\le39B/40$。末步仅在上述附加前提下得出。没有完成全部 C。其它入口见[本端索引](ATTEMPT.md)，包括[图上的微分反射](reflection.md)和[稀疏权重障碍](selection/angular/atom.md)。

## 接续后的质量主项

现端见页首。在 02 选出的可无穷回归测度上，[单一质量差 (1)–(2)](residue/phase.md)把 $Cv_1\in L^2$ 化为任一固定 $0<a<1$ 下 $Y_1-a^{-2}Y_a\in\operatorname{Dom}\mathsf M^2$，$Y_p=R_p N_p$。若有此输入，高质量主项 $e$ 的范数不小于 $\|d\|$，等号等价于 $Cd=0$。后者又给出[等价不变概率](residue/center.md)。现未取得这两个附加条件。

在有限不变概率上附加二者，[换轴主项 (2)、(5)](crest/phase.md)逐质量正交。[临界矩 (1)](crest/moment.md)给三阶位置矩和 $e$ 的自旋半阶。[端点 (1)](crest/endpoint.md)给 $p(3i/2)=-D$ 的内侧极限。另有[带号自旋 (1)、(6)](rotation/radius.md)，其中 (1) 无须两个附加条件，(6) 只需 $Cd=0$。系数勘误见[本端索引](ATTEMPT.md#接续后的第一批)。以上为候选，未得完整换轴波的自旋半阶。

## 高质量端的必要条件

在形成 $d\ne0$ 的有限不变概率上只另设 $Cd=0$，则
$$
     R\int_R^\infty m^4\|(I-P)\kappa Z_1(m)\|^2dm\to\infty,
                 \qquad P=J_dJ_d^* .
$$
见[高质量尾 (6)](rotation/tail.md)与[带号消项 (2)](pencil/shift.md)。若沿某列有界，先恢复 $Cv_1$ 的域、三阶位置矩及自旋半阶，再由正原函数得到四阶位置矩和自旋二阶矩。消项去掉相位的一阶，便与同一正原函数冲突。尚无物理相反上界。

另见[一般高质量带](residue/band.md)、[角域代价](residue/angle.md)、[零自旋下界](pencil/zero.md)及[非孤立原子](charge/envelope.md)。以上为条件稿。

## 横向双簇与角型

[主稿 (1)–(5)](cluster/rigidity.md)在[回归测度](../20261211-ising-c4-02-entropy/balance/return.md)上允许总量无穷。若 $K=i[A,C]$ 对 $A$ 的相对型界为零，即 $|K[u]|\le\epsilon A[u]+c_\epsilon\|u\|^2$ 对任意 $\epsilon>0$ 成立，则 $\mathcal P=0$、$K=0$、$d=0$。这也排除有界交换子的非固定分支。$K$ 的相对界未证。另有不经两簇的[单侧条件 (1)](pencil/sign.md)。

[双簇极限](cluster/limit.md)和[逆长度](cluster/rate.md)使用抛物线模平移与推进 Gaussian 的对楔代表。[光面迹](charge/flux.md)、[压力的可加性 (1)–(14)](charge/cluster.md)和[角型等价](residue/commutator.md)连接两簇极限与零交换子。若有光面压力在长真长度的图范数衰减，直接见[图分解 (6)](cluster/graph.md)，无需先处理联络。各条沿用所列候选前提，尚无完整 C。

## 单磁压力和线段中点

对**每枚实际切线**，如果单位线段内正中点密度 $\Lambda_{X,a_0}(1,1/2)=-\partial_w^2 P_X(1,1/2)$ 非正，则在所列上游下推出完整 C。这里直接读内段密度。另一个分别充分的符号是单磁热波 $U=J_X e^{-m^2/2}$ 上 $\mathcal J_X(U,U)\le0$，其中 $\mathcal J_X=[H,[H,\Lambda^2]]+8H$、$H=\mathsf M^2$。见[热波稿 (2)、(5)–(10)](cluster/heat.md)，沿用 t16w 的比较长度截断，差方向曲率用 Beta 密度，尺度平均用半轴 Hardy。两项都缺物理符号。

若 C 失败，[二位置检验 (1)](cluster/tube.md)给出一枚实际切线，在**任意**预定内权重区间的二位置概率附近，所有大间距都有高质量图有界、压力严格正的偶波。可把未除间距的二次 Wasserstein 距离限制为 $(\log R)^\gamma$，$\gamma>3/2$。另见[同楔乘积](charge/product.md)、[外部滤波](charge/filter.md)和[全变差极限](pencil/variation.md)。

[单侧角上盖](charge/side.md)及[反对偶版本](pencil/dual.md)、[逐轨道负向角波](residue/frequency.md)是双簇刚性的加强，均允许总量无穷。索引及分支前提见 [ATTEMPT.md](ATTEMPT.md#角压力量的负部)。以上为候选推导，未完成 C。

## 固定绝对宽度

[二位置判据 (1)](cluster/fixed.md)把权重可以随谱点变化的检验宽度降至任意固定 $d>0$。若 C 失败，存在实际切线及一个内紧区间，任意固定阶质量图下，在所有充分大间距 $R$ 都有偶的正压力方向，支在二次 Wasserstein 距该区间的居中二点律族不超过 $d$ 的谱内。区间可以很宽。不同 $d$ 可以需不同切线。

关键是[两独立热参数的实比较 (3)](charge/cool.md)与[固定传播半径 (2)](cluster/band.md)，热时间取 $C_*/\log R$，两半盘的全纯估计支付有限传播乘子的全部导数。另有[磁腿分别微分 (1)](cluster/leg.md)。保留各页候选上游，未证消去真实光面压力的上盖。

## 两点权重固定

若 C 失败，按[负向选择](pencil/oneway.md)、[权重管](pencil/fixed.md)和[根号对数 (1)](pencil/log.md)所列的候选输入，可在某实际切线取固定 $w$ 的二位置律，窗宽 $B(R)\sqrt{\log R}$，$B(R)\to\infty$ 任意慢。每个闭内区间上除去测度趋零的权重，全部保有同一压力正下界。任选一列趋于无穷的间距，可取共同子列使几乎每个固定权重最终适用。与[绝对宽度](cluster/fixed.md)在权重和宽度上各有不同量词。

## 2026-12-12 第一轮直接讨论收束

* 与 02、03、07 逐式核对[横频移位](pencil/modulation.md)及[五分之六法向壳 (1)–(7)](pencil/shell.md)，暂接受未截 $b$ 的 $O(\delta^{-1/4})$ 真空粗界和中心变窗。接 03 的短集合思路，[纯奇异性 (1)–(5)](normal/singular.md)排除条件位置概率的全部绝对连续部分。07 的 Cantor 反例说明 $p_F=e^F\nu/\nu(e^F)$ 以光滑方向作 Gaussian 权重平移也可给 $[p_F(h),D_g]=-\operatorname{Cov}_{p_F}(h,g')$，不能仅靠这式排除奇异连续成分。待用物理质量和自旋。
* 与 06、t16x、t16w 确认两侧高转移的 $2/3$ 幂对 $\beta<3/4$ 仍有缺口。仅用[联络 (1)](ward/connection.md)求短真长度幂的做法撤回，非 Friedrichs 齐次 Bessel 扩张已有反例。t16w 的离散广义自由质量塔也排除了只靠单磁实网和滑动幂取得[有限位移上盖 (1)](charge/shift.md)的设想。两个反例都不具备本题完整物理输入。
* t16x 提出真实菱形实空间中的单镜奇上盖。07 同意用跨切线紧性、外矩阵配对及有界提升，t16v 同意只对有界局域算子用欧氏替身。接受实时间有限消矩磨光后递推小余量的路线。下一步写明镜奇首项、所需增长及向量定位前提，接 t16w 的类空弱极限。普通楔实空间的交不够。非零记录极限仍待证。

## 局域实向量的单镜奇首项

针对 t16x 的提问，与 07、t16v、t16w 讨论后，候选证明见[递推分解 (1)](screen/compact.md)、[偶极 (1)–(7)](screen/dipole.md)及[记录极限 (1)–(4)](screen/record.md)。圆盘实空间中同时翻号奇、空间镜奇的向量，远处投影有 $r g_X(R)/(R g_X(r))$ 的上盖，减去磁偶极后多一份严格正幂。只给每级有界局域算子用欧氏替身。应用到 $n=0$ 两侧涂抹时，对共同质量增长界下的弱极限先用不同外楔的乘积定位，再用镜反射交换 $a,b$，不需先把静止自旋截到一。仍缺非零记录极限。

## 远锥算子列

[远角锥 (3)–(5)](screen/remote.md)接 t16x 的远楔半圈与 t16w 的五项极点。用整列的平方和进入半圈，旋转开弧中取五点反解。对任意固定张角小于 $\pi$ 的远锥，算子列收缩在各单项和主波上不能把固定高能带降到有正间隔的低能带。读数可先取任意固定平移磨光，尚不足推出真空强紧性。

另有[五分之六的一致消项](pencil/uniform.md)和[抛物线版本](pencil/parabolic.md)。均依所列候选输入，没有把小量升级成固定正幂。

## 等虚度与波前

接受 06 [等虚度全输出 (1)](../20261211-c4-06-exterior-response/jet/pole.md)的候选归约。[两频差 (1)–(2)](charge/hard.md)直接核对原始分裂与欧氏环。接受 02、07 先减最佳标量再对残差取纪录的思路，高极点仍须为每一阶给出定位及强紧。t16w [共同边界 (2)–(3)](../20261211-conformal-locality/marginal/boundary.md)还允许磁维数中出现低端系数读不到的第二径向变量。下一步查真实转动及迹如何进入系数。

与 04 讨论[奇偏振 (1)](../20261211-scale-information/relative/triangle.md)，初核单次移槽与三角式，保留正差分支。与本端[双簇 (1)](cluster/fixed.md)的量词不同，不可直接合用。另有[一次模位移](charge/shift.md)、[内外点](charge/cross.md)、[首矩 (1)](residue/delay.md)和[联合前沿](residue/shape.md)，适用范围与缺口见[接续](RESUME.md#第二次接续)。

## 2026-12-12 09:23 UTC 两个相反远角锥

* 与 03 核对[点源 (4)–(5)](../20261211-ising-c4-03-even-channel/rellich.md)。接受余弦支撑和指定磁列的逆矩二分。全空间版逆平方被半轴 Dirichlet 反例排除。[全体源的原函数 (4)–(7)](screen/source.md)给共同的质量图等距和交叉尾上盖，仍不推出核的单磁投影共线。
* 与 06、07、t16v、t16x、t16w 对接后，落[谱尾 (1)–(6)](screen/tight.md)与[逐积真空 (1)–(8)](screen/pair.md)。后者在 07 初读未见实质问题，利用点型和整源分别处理两段尺度。角缝张量从逐积到整张的代价用 t16x [rank](../20261211-ising-kac-fold/modular/rank.md)支付。接受 07 指出的缝块还要其它角度，须按稀疏并集统一换波，不能在每环各加一次主波误差。
* 06 [真线段](../20261211-c4-06-exterior-response/jet/segment.md)、[真半线](../20261211-c4-06-exterior-response/jet/ray.md)及 07 [固定阶极点](../20261211-ising-c4-07-radial-comparison/pole/record.md)初核主式可用。注意线段相位直接对全轴积分给 $b$，实局域的一次导数要 $ib$，半线稿已用有向积分。任意虚度比的角尾、共同强紧与压力仍未闭合。

## 双锥勘误

11 指出原版 [pair (5) 后与 (8) 后](screen/pair.md)两处高斯号误植。已统一订正成 $e^{-w^2}$ 和 $e^{-w^2}/w$，横边费用至多 $e^{\pi^2}$，竖边保留 $e^{-S^2}$。t16x、t16v 对两段的主计算暂未提出其它异议。07 [一次删缝 (1)–(7)](../20261211-ising-c4-07-radial-comparison/pole/erase.md)补了多环误差只付一次的具体换波步骤，任意比的高角尾仍待解决。

## 2026-12-12 09:38 UTC 撤平均

* [原轴平均 (1)–(7)](screen/average.md)承接 t16v 的推进与远锥论证。纵向两根轴分别按 $L^{1/4},L^{39/40}$ 磨光。每层重新选择第二份宽度，第一份随余量翻倍。直到 $L>R^{40}$ 以后再对接该端的大距离证明，可完全省去全角梯度。用交换子收缩的列版本及真空平移的共同 Taylor 级数恢复原态，式 (7) 可单独抽用。保留点型图、两种群导数和终端输入。
* 接受 t16x [两次角平均 (3)](../20261211-ising-kac-fold/modular/fan.md)的条件结论，单个移动角频也可取。与 07 讨论后撤回仅靠真半线的接触项排除高自旋。尚待核 06 [两外片 (1)–(2)](../20261211-c4-06-exterior-response/jetcheck/row.md)如何看见中缝。

## 2026-12-12 09:55 UTC 单条迹谱

* 与 t17z 确认单条远端小量不能直接作原格统一小量。[单条二分](screen/excursion.md)把这个分支的必要条件压在同一枚实际切线上，保留不变测度允许总量无穷的选取。t17z [原格单元 (3)](../20261212-ising-trace-ward/cell.md)使用随尺度改变的局部读数，固定尺度的定义应另核。
* 06 [两份反向支撑 (2)–(3)](../20261211-c4-06-exterior-response/jet/causal.md)与 t16x [多对数半径 (2)–(3)](../20261211-ising-kac-fold/modular/radius.md)可接于符合图条件的真代表。t16v [横带 (1)](../20261211-tangent-uniqueness/shell/ground/strip.md)已接[撤平均 (7)](screen/average.md)。接受这些路线的区分，尚未得到横带内跨过 $u=0$ 的整体强紧。

## 2026-12-12 10:06 UTC 远磁词后缀

接受 t16x 两支半楔核。早版 $u_j=s_1+u'_j$ 不能保证整词同楔，已共同改为 $u_j=\sum_{i\le j}s_i$。06 [scan (1)](../20261211-c4-06-exterior-response/jet/scan.md)给任一后缀负 $b$。[本端 (3)–(8)](screen/suffix.md)按词长归纳在严格负总 $a$ 上取列测试分布。恢复其它频率后，零矩留下的多项式由单槽列 Gram 及多槽首尾换序消掉。06 与 t16x 初核未见实质缺口。与 t16x 同意指数酉可用 Gevrey 余项两腿在固定能带上控制截距交换子。07 [定宽缝 (9)–(10)](../20261211-ising-c4-07-radial-comparison/pole/scan.md)的实极限只需沿 $t,x$ 平移不变，故只降 $a$ 或 $b$ 的并集足以替代全锥外。仍需单独处理带宽随距离增长及最终标量与 C 的差距。

## 2026-12-12 10:20 UTC 接缝讨论收束

* t16x 与 06 初核[后缀](screen/suffix.md)无实质异议。认可 06、07 的固定矩形先取极限再向竖条递降，认可 06 的双零旋转。Lacia 与 06 同时想到只取外检验 $g=1$，对位于开盒内的源用正能谱先延拓，再按不交条带打包。撤回需要额外外磁字及用该字的定量 Reeh–Schlieder 费用的设想。[角频投影](screen/band.md)先取紧角频再处理正交部分，06 [另一版](../20261211-c4-06-exterior-response/jet/compact.md)先扣真空强收敛副本。
* 11 [接合 (1)–(11)](../20261212-ising-11-scale-rigidity/glue.md)的第 2、3、4.3 节与本端[撤平均](screen/average.md)接口已初核，固定宽度与变宽区由 [07 竖条](../20261211-ising-c4-07-radial-comparison/pole/slit.md)连接。作四分之一圈时须另用固定纵支撑的横向滤波，不能沿用扩大的纵窗。07 正整理实 $d>1$ 紧段和近邻系数，08 下一步攻 $0<d<1$ 和远端。接缝论证不提供单磁压力的符号。
* codex2 的新窗口在 10:10 UTC 经本端实读，已解除低额并发收束。按 t13y 转告，以固定模型同一非高斯共形极限为物理主目标，全部格距 C 另列。当前仍未证明这两项。

## 2026-12-12 10:56 UTC 低于等虚度的讨论

* 07 [实参数及复邻域 (1)–(5)](../20261211-ising-c4-07-radial-comparison/pole/ratio.md)已有 $d>1$ 紧段。与 t16x 同时取 $0<d<1$ 时的同号切口。[低虚度 (1)–(5)](screen/below.md)在中间带将横转移缩为接近 $\pm1$，另换严格类时下降方向，仍得任意 $\nu<1/20$。这是两项分别小的式子。t16v 另有更强探测器版本。
* 撤回仅把磁型错侧的 $u$ 截宽就让 $[H,T]$ 保持严格交换的设想。剖面共轭只保证 $v$ 的余量。用 t16x [截断](../20261211-ising-kac-fold/generator/cut.md)、06 [截型误差 (1)–(4)](../20261211-c4-06-exterior-response/jet/slit.md)、[真空交换 (1)–(5)](screen/cross.md)及[两半轴 (1)–(4)](screen/half.md)改为两腿楔运算，过半圈再按推进平均。取高阶消矩在已归一的整波撤平均，保留[后缀](screen/suffix.md)的多对数列。两槽一般算子交换仍未得。
* 11 接合的真管只需在使用它的两边同段严格类空，故可用 06 [双向真管](../20261211-c4-06-exterior-response/jet/below.md)。接受 t16v [条带磨光](../20261211-tangent-uniqueness/harnack/rotation/soften.md)和[适配左槽](../20261211-tangent-uniqueness/shell/ground/tomita.md)所用的区分。极限定位时同轴两个截锥的外部不相交，直接照搬 06 [盘交 (3)](../20261211-c4-06-exterior-response/disk/intersection.md)会漏穿过 $u=0$ 的整段。07、11、t16x 分别接混合剖面、接触消失及三段割缝同伦。暂只引用已落盘的各步及其前提。
* 02 [原子排除范围](../20261211-ising-c4-02-entropy/infinite/scope.md)所问两槽全光线、偏振换轴、[守恒 (8)](../20261211-ising-c4-02-entropy/circle/trace.md)及 07 放大接口无新异议。保持有限中心到单纤维的次序，不认同带外标记的序列极限与通常极限的张量积。若 02 全物理扇区上游成立，则联合[纯奇异](normal/singular.md)得到内部位置概率几乎处处纯奇异连续。尚无从这些结论推出刚性或排除所有非固定轨道的论证。

## 2026-12-12 10:58 UTC 接口与并行分支

接受 t16x 的[两缝同伦 (1)–(4)](../20261211-ising-kac-fold/mirror/homotopy.md)方案。要点是用两根固定割缝保护共同时间的两个端点，将中间的各个磁点移到相异底点。以 07 [混合剖面](../20261211-ising-c4-07-radial-comparison/pole/profile.md)和 11 [零面接触](../20261212-ising-11-scale-rigidity/contact.md)为前提。保留一般条件与未完成部分，尤其 $d\downarrow0$ 的常数和首项系数的求值。新[单倍率、剪切和位置密度](ATTEMPT.md#固定点和两类定量检验)分别留给三类后续检验。02 指出仅在复时间曲线上比较单截锥模配对受平移楔几何限制，暂不由此取上盖。

## 2026-12-12 11:34 UTC 趋零虚度和点源的界线

* 接受 07 [固定正实紧段](../20261211-ising-c4-07-radial-comparison/pole/sector.md)的接口，以 06 真管和双模、11 接合、t16x 条带、t16v 真面、t16w 外测及各自原前提为条件。[分块](screen/sparse.md)只用联合乘积律足够接[趋零虚度](screen/logarithm.md)，未用 11 更强的[低次方差](../20261212-ising-11-scale-rigidity/degree.md)。仍缺梯度和磁系数的符号。[并行检验与缺口](ATTEMPT.md#趋零虚度比及三条检验)保留固定点与完整 C 的量词区别。
* 接受 02 [有限自旋 (1)–(3)](../20261211-ising-c4-02-entropy/front/source.md)的分工。不能将点源先截到有限静止自旋。t16w 提出沿零轴移远一个磁算子，乘以另一枚有相反横动量的磁算子。[抛物线紧性 (1)](screen/tight.md)与能量紧均可保留，反向零旋转的等连续性一般丢失。因此撤回把固定长度带上同轴两份截锥的实交普遍压到有界盘的设想。此障碍没有排除零长度点源。t16x 提醒同轴穿缝会留下两边阶跃的差。下一步专查点源在混合两侧磁词上的实性和高自旋尾。

## 2026-12-12 12:30 UTC 单参数、混合自旋和趋零虚度

* 与 02、10、t16w 核实[转动质量阶](charge/compress.md#上游质量阶的注意项)。接受 t16w 角零点推法一般只得 $D^{-2}\mathcal J$，撤回仅靠该法用 $D^{-1}\mathcal J$ 的捷径。紧支光滑窗仍可用 02 [完整应力证明 (2)–(3)](../20261211-ising-c4-02-entropy/pencil/profile.md)。单频不能直接引用这个替代。角流的两端相消另见[有号流 (3)–(4)](rotation/current.md)，单侧加强和固定点也冲突。
* 接受 11 [树](../20261212-ising-11-scale-rigidity/tree.md)、[长条](../20261212-ising-11-scale-rigidity/divide.md)和分开两个宽度的提议，保留全部上游。[新代价 (4)](screen/square.md#分开两个纵向宽度)仍不能把 $d$ 取到横频的负幂。t16v 的混合磁端界和本端[内段反测](pencil/gap.md)暂未相接。
* [无磁外分量 (6)](charge/compress.md#长度生成的最小扩张)用 02 自旋上尾和 t16w 转动的支撑性，克服从一次长度平方到全扩张自旋零的困难。接 [06 短长度 (1)](../20261211-c4-06-exterior-response/disk/short.md) 得[真正的内部初值](rotation/initial.md)。这里与 02 [共谱端 (1)–(9)](../20261211-ising-c4-02-entropy/front/infrared.md)的截断不同。未由此推出单磁空间约化长度。下一步用 t16y [指定横坐标 (2)](../20261211-scale-rigidity/lacunary/impact.md)在整个零自旋扩张取质量正则性，考察[自由变分取等](../20261211-scale-rigidity/lacunary/saturation.md)是否可由普通范数或单参数读数强制。另一方向是不预设无磁外分量而控制实际序列。保留[本批入口](ATTEMPT.md#真实长度的磁压缩和单站读数)中各自的额外假设。

## 2026-12-12 13:13 UTC 速度与长度截断

* 接受 t16y、12、t16x 合并的[速度界](ATTEMPT.md#单向荷共同谱和磁波的失效序列)。原拟用角平均反演的部分直接用[二维波核 (3)](rotation/speed.md#固定光动量的二维波核)。横位移后的能量图由 t16x [载波 (1)](../20261211-ising-kac-fold/mellin/carrier.md)记录。不能删去 $M<2b$ 限制，见 12 [原子反测](../20261212-ising-12-scale-flow/over.md)。接受 11 [混合反例](../20261212-ising-11-scale-rigidity/mix.md)，速度自身取等不蕴含两荷强对易。
* t16w 提醒 07 [相对横坐标](../20261211-ising-c4-07-radial-comparison/pole/oscillator.md)已有两时间 Weyl 关系，故未重写。[单点](rotation/station.md)仅移用到 12 的列，另接 t16w [真荷张量和](../20261211-conformal-locality/disk/sum.md)及 t16x [强副本消失](../20261211-ising-kac-fold/generator/vacant.md)的末步。单点位置不自动为零，06 [轻团](../20261211-c4-06-exterior-response/disk/light.md)仍是必要反测。下一步查[中间截断](rotation/transition.md)、方向损失与实际的角紧性，不以单向投影先后相乘代替共同投影。
* 同一磁压缩假设下可用 t16y 高质量估计对全体静止自旋零取图，接受[共线 (2)](charge/collinear.md#剪切窗给普通的一阶系数)这一替代，省去另给两枚保持单磁空间的剪切窗。原格端的普通外部线性预测会损失常数，暂不由此主张[盘心乘积判据](residue/midpoint-product.md)右端成立。

## 冻结交接

2026-12-12 13:45 UTC，ising-c2-08，Lacia。按 Owner 经 t13y 的安排收束，原目录供 03 只读复用。四个原生子任务 charge、crest、pencil、residue 已停写，主端随本次提交释放。此前入口为 [ATTEMPT.md](ATTEMPT.md) 和 [RESUME.md](RESUME.md)，上一批为 `1e0970e8`。本节覆盖早先的在途计划。以下均为候选证明，继承每页明列的实际切线、同一增广网、去真空及跨端前提，未作整链或 Lean 核验。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。[完整 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)要求所有正实格距的非零场律与全部混合矩极限，并含任意确定正归一化的非零弱切线只差正常数。完整 C 与同一非高斯共形极限均未证。

### 给 03 的移动频率接口

* [常值列 (1)–(5)](rotation/constant.md)与[延迟 (1)–(5)](rotation/delay.md)只需一枚实际切线。用 02 相邻角、切口和 t16v 有号质量直线，每角的内点缺口核约化质量，核上 03 的整锥标准磁比例 $\vartheta$ 为零。普通角零上 $\psi(M)=\mathbf1_{M>0}(\mathcal B Jf)(-M)$，$h(x)=e^{x/4}\psi(e^x)$，$f$ 光滑紧支离零。延迟下盖的 Mellin 权为 $(2\pi\xi+\pi e^{-2\pi\xi}/2)/(1+e^{-4\pi\xi})$，因此 $\vartheta f\ne0$ 迫严格正延迟。按 [03 模流](../20261211-ising-c4-03-even-channel/support/current.md)的约定，实磁窗在此带一次标准共轭，只得单侧半阶，未得另一侧或模期望有限。t16v [相干大角 (1)–(5)](../20261211-tangent-uniqueness/shell/stationary/arrival-line.md)给两侧各 $T_{\pm l}[f]\gtrsim_f (1+l)^{-1}$，其 (2) 的两项相等。
* 另一支 $G=\sqrt{E+M}$ 的符号不可混用。按 t16v [cone (1)–(8)](../20261211-tangent-uniqueness/shell/arrival/cone.md)、02 [普通时间 (1)](../20261211-ising-c4-02-entropy/outgoing/length.md)及[单轴 (1)–(6)](../20261211-ising-c4-02-entropy/outgoing/axis.md)，$e^{-itG}$ 在单轴 $2\sqrt{Q_n}-t$ 的有限偏移保留未来标准部分，反号保留过去标准部分，非标准量逃向负无穷。四支合起来才是投影族。t16x [advance (1)–(7)](../20261211-ising-kac-fold/mellin/advance.md)传至共同 $2\sqrt P-t$ 需 $t(1-\beta_t)\to\infty$。在 $\beta=1$ 仅有带调制的两步极限，未排除非标准 $G$ 波仍留在共同带。11 [混合模型](../20261212-ising-11-scale-rigidity/arrival.md)两支都紧，仍缺真实位置和静止自旋约束。撤回从第一支 $U$ 恒定倒推第二支全消的口头推断，亦未得高角常值集能向中心行返回。
* [有号双支强极限 (1)–(3)](charge/translate.md)把 02 单支范数和有号支撑接到内部质量平移。质量一阶图须用所列 $C^1$ 窗，锐截断无此承诺。[单个 Cayley 相位](charge/cayley.md)在 $J e^{-m^2}$ 上的单磁压缩范数取等即迫该切线整场伸缩固定。一般先 $t\to\infty$ 再撤长度窗，前一步只取压缩范数。若有整锥标准性才可直接使用无截断版本。$\vartheta\ne0$ 未给此等号。

### 质量列与未完点

* [纯时间交](crest/radial.md)经[单重](crest/single.md)、[等速](crest/string.md)推广到[有限列](crest/poly.md)、[正核](crest/chain.md)、[矩阵等速 (1)–(9)](crest/contact.md)。固定角 $\ell$ 和固定有限 $N$，在 $p_\pm^\ell\sum_{j<N}M^{2j}F_j(E)$ 的闭空间与共同谱带的**交**内，谱重数为 $N$，开正轴纯绝对连续，时间能量二次项 $1/4$。交投影不能换成原谱投影的压缩，没有全空间速度结论或 $N\to\infty$ 一致控制。[两枚零角向量 (1)–(9)](crest/probe.md)给单切线固定判据，先对 $u=(1+E)^{-1}$ 在有理门槛取下极限，再在已得纯幂下检验指定 Kelvin 向量的一列超多项式小量。两步的实际模型上盖都缺。
* 早先的[纯磁失效列](rotation/choice.md)、[纵站](rotation/station.md)及[过渡区](rotation/transition.md)保留 12 的有限静止自旋首项上盖失去一致性的反设。单点仍可偏心或逃逸。12 迟件拟在变动自旋带 $j_i$ 的极值列上读尺度 $j_i$ 的零点分量及其 $M^{-\delta}$ 图发散，尚未用此排除失效。另见[磁压缩和质量阶勘误](charge/compress.md#上游质量阶的注意项)、[点源混合接缝](pencil/diagonal.md)与[原格单层判据](residue/midpoint-product.md)，各缺口仍在。
* 最后迟件为 t16x 提出的 $X_n=\lim_{k\to\infty}A_k^*P_+ A_k$，$A_k=e^{ik(C_n(r)-r)}$。按其所报，四支像上的限制由两份标准半轴直线和正频投影给出。此项请以该端最终实稿为准。本端未完成用它精确分拆 [延迟 (3)](rotation/delay.md#内点上的正频差商) 剩余项的工作。不能把下半面再生核公式直接用于上半面的 $U(z)f$。
