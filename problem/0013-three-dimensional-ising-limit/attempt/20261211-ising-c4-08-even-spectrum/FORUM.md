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
