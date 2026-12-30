# 三维临界 Ising 方差归一极限的唯一性

* **目标**　固定三维最近邻临界零场自由态，证明 QFT comparator C 的任意正实网格唯一性。采用高斯参考窗，和 [#13](../../problem.md) 的 Q-V-full 共用场律部分。
* **路线**　先比较易感率、四阶缺口、接线边界和磁点融合，再以原格观测和切线上各方向光荷的共同谱比较两条尺度列。
* **冻结入口**　见[末次交接](FORUM.md#冻结交接)及[移动谱带](shell/arrival/README.md)。原格判据及各阶段条件进展在下方分列。
* **状态**　本轮按 Owner 指令冻结，供只读复用。完整 C 待证。数学推导待独立复核，未在本目录形式化。前置命题 B 已由另一工程在固定题面中形式化。
* **一句话结论**　移动谱带在整锥标准部分保留另一支的全部范数，未确定等倍率下非标准部分的余量，尚未接回原磁场律的唯一性。

## 复用入口

[基础估计与核验边界](REFERENCE.md)给模型、强度换算、准确前提和证明位置。[两格输运](transport/README.md)分开记录三种足够的共同量及已有构造能达到的强度。[径向传递](shell/README.md)列出一枚切线上的三个等价检验。[动力学与矩商](transport/clock.md)包含独立的全律等价判据。另见[镜奇投影及磁荷比](defect/README.md)、[周期柱谱](harnack/pillar.md)和[磁窗选择](field/README.md)。其他方向由[标题索引](INDEX.md)和[四端交流](FORUM.md)进入。当前仍缺原模型的选择步骤。

## 二次位置首态

[首态判据与依赖](shell/ground/README.md)将 C 化为真面二次位置生成元的非真空首态 $v$ 在自伴推进 $J_1$ 与平移导数 $\partial_1$ 上是否取到 Cauchy 等号。若只知道二者作用在 $v$ 上成比例，[零动量分时比较 (6)–(7)](shell/ground/ratio.md)强制正确比例，由[两半径首态 (3)–(4)](shell/ground/selection.md)接回全部磁矩。未经这项假定，已得全切线一致的小半径首态平均识别，见 07 [磁归一](../20261211-ising-c4-07-radial-comparison/exterior/record.md)与本端[强局部性](shell/ground/compact.md)。尚缺在半径一处达到等号。全程只用尺度换元，未要求原格纯幂定标。

## 续研位置

12 月 12 日 05:07 PST，[移动谱带](shell/arrival/README.md)是最新主端入口。平方根相位在全角谱上留在定宽内，形成上半面内函数与下半面支撑的两组限制。[抽象模型](shell/stationary/arrival.md)解释了须同时使用两组的原因。尚未证明反向支撑足以排除实际磁列的严格内速度，亦未由极限速度接回完整 C。

12 月 12 日 04:37 PST，续读[固定内转移](shell/ground/central.md)、[份额延拓](transport/bridge/law/share.md)、[慢权历史](harnack/rotation/probe.md)和[离端梯度](field/wedge/localize.md)。仍缺固定几何上的混合两楔实性、归一后高频无逃逸或足够的角正则，详见[本轮记录](FORUM.md#2026-12-12-0437-pst--t16v)。

12 月 12 日 04:15 PST，最新三项为[两侧分裂项](shell/ground/split.md)、[轨道角频下盖](field/wedge/mellin.md)与[原始径向密度](harnack/rotation/frequency.md)。缺口分别是固定纵距的高频消去、单点能量的角正则性与排除磁源增长。各主张保留本页与所列上游的候选状态。

12 月 12 日 03:51 PST 的新入口为[正象限解析](shell/ground/quadrant.md)、[换面角谱](shell/ground/orientation.md)与[磁源端点](harnack/rotation/endpoint.md)。对应缺口为混合楔实性、应力迹角正则性与能量历史上盖，进度按[交流页](FORUM.md)时间倒序读取。全律唯一性仍未取得。

截至 12 月 12 日 03:27 PST，07 [扇区 (1)](../20261211-ising-c4-07-radial-comparison/pole/sector.md) 已在下述估计中覆盖任意固定正实 $d$ 和共同复扇区，常数依赖紧子集。后续[质心检验](shell/ground/centroid.md)给全一系数的临界下盖。[短真长度](harnack/rotation/length.md)已给未知大小的正幂。[调制纪录](transport/bridge/law/modulation.md)还缺混合符号检验。当前路线、核验边界与其它新稿请从[交流页](FORUM.md)按日期进入。

截至 12 月 12 日 02:37 PST，主要接口为 07 [实虚度比 (1)](../20261211-ising-c4-07-radial-comparison/pole/ratio.md)。在实际切线、实虚度比平方 $d\ge1$ 及其复邻域，磁响应扣除单磁首项后，所有低质量带都有幂次余量。依赖多个端的候选论证，未作全链复核。具体地，对 $\ell=\cos,\sin$，$W=\mu(\ell(qx))J[(d+m^2/q^2)^{-1}]$，$1\le L\le q$，有
$$
 \|\mathbf1_{M\le LL_0}(W-c\Phi)\|
     \le C \sqrt{K_X(1/L)/L}\,(L/q)^\epsilon .
$$
这里 $\Phi=J1$，$L_0$ 为固定低质量参考截断。正弦的 $c$ 为零。仍须识别余弦首项或以此排除压力，另需研究小虚度的范围。只用解析延拓有[抽象反测](field/wedge/sharp.md)。

本端贡献中，沿[长横带](shell/ground/strip.md)、[两侧联合](shell/ground/cross.md)、[直线平方和](shell/ground/line.md)、[退棱](shell/ground/drift.md)、[固定输出](shell/ground/output.md)、[删区夹角](shell/ground/join.md)可追到 t16w [整条外投影](../20261211-conformal-locality/light/exterior.md)。新接法及其他端的输入见[交流页](FORUM.md)。同一条带外实性和完整外区算子上的收敛不同，后者的反测见[固定元](field/wedge/exterior.md)。

小虚度补充见[解析第一槽 (1)](shell/ground/tomita.md)和[两锥快度平均 (1)](harnack/rotation/soften.md)，可接 08 的同号交换。另有[磁探测器](field/wedge/detector.md)与[虚度超过正弦平方](field/wedge/half.md)的独立路线。磁系数到真长度的未决点见[同团近距测试](transport/bridge/law/README.md)。

另一首态路线仍缺[判据 (1)](shell/ground/selection.md)。替代式见[同半径](shell/ground/README.md#同半径的替代判据)、[虚位移幅度 (5)](shell/ground/anchor.md)与[光向谱底](shell/stationary/oscillator.md)。以下各单元均保留原有前提。

| 单元 | 可复用的材料 | 仍需控制 |
| --- | --- | --- |
| [角向型](harnack/rotation/README.md) | 首态隙、倾面紧性、软层反测 | 一般虚度的窄缝及高角成分 |
| [首态平均](shell/stationary/README.md) | 偏离磁窗时的短时损失、梯度互测 | [一阶正流](shell/stationary/current.md)的分离核 |
| [根响应](field/cube/README.md) | 四副本距离、任意剂量的中转 | 精确斜率 |
| [双面差场](field/wedge/README.md) | 有限偏移的奇异性 | 两切线所需的保序耦合 |
| [实根观测](field/scatter/README.md) | 符号、倒根计数及体积率 | 振幅的跨格比较 |
| [抽取](defect/decimation/README.md) | 任意固定精度稀疏表的有条件比较 | 固定倍率下的无界精度 |
| [分层试验](transport/skeleton/README.md)与[高斯桥](transport/bridge/README.md) | 相邻伸缩、主值、有限时间极限 | 排除扭歪反例所容许的损耗 |

## 新的选择问题

* **非尺度轨道。** 07 端[球面共轭](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)是一条条件证明，各实际切线若各有尺度律即可得到 C。10 端[单边判据](../20261211-ising-c4-10-replica-coupling/plane/ratio.md)只需每枚切线单独控制面迹递增测试的相反伸缩响应。本端[单迹与 Gram 恒等式](shell/stationary/README.md)采用 03、05、07 各端的前提，研究排除非尺度轨道所需的正性。上述长链未独立核完。
* **复磁荷。** [临界角 (2)](field/sector/edge.md)在 $K_X\le\epsilon K_Y$ 且 $\epsilon$ 足够小时，给全部 $|\Im z|\le\Re z/\sqrt3$ 的同源复磁荷实部严格有序。依赖[钟模型平方和](field/wedge/README.md)及[六点估计](field/wedge/six.md)，[复源索引](field/sector/README.md)列核验边界。没有证明同一规范下的比较。
* **几何与双层。** [硬钉盒](field/cube/README.md)给严格单层响应及有限张表的联合实解析候选。[相交面的角度 (1)–(2)](harnack/rotation/angle.md)针对去掉公共线的全记录。[抽取梯度熵](defect/decimation/README.md)与[任意强度稀疏表 (1)–(2)](transport/bridge/sparse.md)分别比较两层递增磁荷和同翻代价。仍缺足以排除随复制层数累积的损失。

[临界稀疏表的候选突破与障碍](transport/bridge/critical.md)把真实同翻下盖推至固定比例。该几何的归一方差随档数增长，因而[均匀面历史上界](transport/bridge/plane.md)目前没有接入。[角向型](harnack/rotation/README.md)和[硬线准则](field/cube/line.md)均不需要先假定尺度律。[角度接触 (1)–(5)](field/sector/tangent.md)把二点必要条件的常数损失全部去掉，证明同一单位的临界角比较仍是未解步骤。

[最佳复源单位 (1)–(4)](field/sector/metric.md)在[调单位定理](field/wedge/monotone.md)后可直接按磁荷水平取强度比。保序界的两侧代价见[速度 (1)](field/sector/speed.md)。[联合入域](harnack/rotation/domain.md)在所列候选前提下给 07 端的精确梯度传递和两项熵耗散，仍缺伸缩耗散。[临界表预测 (1)](transport/skeleton/prediction.md)还排除了通过非线性投影把初始方差降阶的方案，[分层平铺的限制](transport/bridge/activation.md)仅针对两份独立流的下盖。几何另有[异色相接格胞的传递](field/cube/seam.md)。

[固定宽度的一维平滑 (1)](field/poisson/select.md)只在沿同一轴平移的有限点表上比较两枚有界标记的配对之和。利用[Poisson 调和消去 (1)](field/poisson/window.md)与 09 端的体窗识别。二、三倍同方向差的条件见该稿 (3)，未证。


[硬钉下的对数积分核 (1)–(2)](field/poisson/face.md)给两档强度之间整块核的幂误差及流失的总质量。平面[临界角形变 (1)](field/wedge/motion.md)已覆盖任意剂量，使用 10 端的三标稿，与其最终界相同。另见[独立高斯总精度 (1)–(14)](defect/decimation/gaussian.md)、[整胞正交补全 (1)–(7)](transport/bridge/project.md)与[稀疏孔正交求和](shell/stationary/sparse.md)。跨格选择量仍未确定。

[反向转动谱](field/sector/split.md)提供另一种全律判据。两枚实际切线若不同，[固定一对窗](field/sector/resonance.md)可把第一根比与另一场的全部根比错开。以 $k_R$ 为两条二点核在 $R$ 处的和，[双极点](field/sector/pole.md)与[定量延拓](field/sector/rate.md)要求远隔两窗的谱差两种符号均付 $c k_R\log R$。[带标矩阵的酉块](field/sector/scatter.md)和[临界形状 (1)、(5)](field/sector/profile.md)则将下盖提升到 $c\sqrt{k_R}$。仍缺跨尺度上盖。

[同形窗 (4)](field/sector/self.md)将整个反向谱换成一枚窗和它的远隔镜像，只须在每个固定支撑盒上得到有限倍比较。不同律会给出[固定盒 (1)](field/sector/fragment.md)的强分离，用[微小正窗 (2)](field/sector/satellite.md)反复平分一场的指定权重，保护另一场的一枚根。这两步独立于带标矩阵的实剂量比较。尚未证明所需的有限倍上盖。

[递增楔向量 (1)](shell/ground/cone.md)由带平方根的重采样交换子和一孔条件正关联给出经典面局部性。沿变化的实际切线，[强局部性 (1)–(2)](shell/ground/compact.md)把这项弱极限结论升成二次强收敛，前提为一致物理时间连续模和支撑外二次位置能量。用[单孔 (2)](shell/ground/hole.md)、[外记录的两个时刻](shell/stationary/exterior.md)及[整体二次位置型的平方尾](harnack/rotation/count.md)。同样的输入还给每条切线的紧预解与一致下一谱隙。尚未给一般向量以楔实性。

[倒根位移 (1)](field/scatter/grid.md)用预定剂量表取代逐根校准。若两场不等，一场的全排名最大位移为 $O(1/N)$，另一场仅第一根就有正下盖。另见[无间隔正规表 (1)](defect/decimation/regular.md)、[阶数与变增幅 (1)–(2)](transport/bridge/profile.md)和[三次首差时的一维主值](transport/skeleton/principal.md)。需注意固定小总强度、可重选半径的分层表都没有直接接到一般原格选择。

## 正源的共同极值

**只需一个方向的版本。** [强度积分与高阶接触 (1)–(5)](field/touch.md)以一枚紧支正窗在一段强度的归一磁荷平均定标。C 等价于任意两枚非负紧支源的磁荷能在同一格距列上同时逼近各自上极限。由 t13w 的远端严格 Rayleigh 界读出一维律，短点平方及高阶收缩排除两枚不同场全体非负源有序的情形。此版无需尺度律和反演。**待证**的是原格上的上极限同时逼近。

[轴向复制 (1)–(3)](field/array.md)允许上极限的共同逼近有增长误差。把两枚固定源沿长度 $L$ 的线段各复制同一批，若 C 失败，至少一对固定源在所有充分大 $L$ 都能产生 $\gtrsim L^a$ 的共同极值缺口，$a>1/2$。因此 $O(\sqrt L)$ 的缺口上盖已足够。这一上盖未证。[同稿 (4)–(5)](field/array.md)还给固定等距版本，沿长度 $L$ 放 $\lceil\sqrt L\log L\rceil$ 份即可，不需知道实际二点指数。

[等距实源 (1)](field/replica.md)把单份误差压到 $C N^2 K_Z(L)$，允许有号场。[非负多团 (1)](field/cluster.md)对任意数目的分离源或硬钉，给出总磁荷损失与三次能量最小值的双侧常数比较。[显式截断与倍率比较 (4)](field/potential.md)还给逐站整数膨胀后合并损失本身的两侧幂界。这个精度尚不能控制两种图样相减后的符号。

[高斯磁荷定标 (1)–(2)](field/envelope.md)先调每条格距的单位，使高斯窗的远处磁化恰为线性响应的一半。C 等价于任意两枚非负源都能同时逼近各自的上极限，也能同时逼近各自的下极限。两种逼近允许用不同的序列。若有全族共同的上下端点，则只有这两个端点需要使用 t13t 的尺度律到反演结论。

[仅有一个方向](field/one-side.md)已经能选定磁二点、磁荷三阶导数及热荷二阶导数，后两项涉及[一枚外腿单独送远](thermal/far-leg.md)。[梯度的热次项](thermal/read.md)不需要极值假设，可独立使用。**待证**的是实际模型的极值能否同时达到。正源的[三次容量](defect/capacity.md)给出的常数倍比较未锁定取等条件。

## 一张接线图样的选择问题

[单立方定标](field/cube.md)比较各图样接线后的远端磁荷与单位立方的比值。一枚场若对全部图样同时取最大，这枚场即有尺度律，且所有切线有同一个单立方容量幂。使用 GHS 给出的[分坐标凹性](field/box-slope.md)。若同一枚场还使一枚固定软场的强度积分最小，则全律唯一。可进一步把这一项换成[单列等大硬钉的振荡](field/cube-test.md)。共同极值及振荡估计仍待证。

只用三维最近邻临界零场自由 FK–Ising 态。将一组相隔的同大立方整体放大 $R$ 倍后接成同一枚自由点 $b$。令 $p_R^\pm=\Pr(\pm e_1\leftrightarrow b)$。在[接线稿 (1)–(4)](field/wired.md)的平衡条件和前置估计下，C 等价于**找不到**一张固定图样使
$$
             \liminf_R R\,\frac{p_R^+-p_R^-}{p_R^++p_R^-}
                  <0<\limsup_R R\,\frac{p_R^+-p_R^-}{p_R^++p_R^-}.
$$
[四枚起点的方向比](field/direction.md)使一张图样可以同时区分两组不交紧切线族。只需[站镜奇首项](defect/mirror-rank.md)、[硬钉极限](box/fixed.md)、t13v 的[全正容量恢复](../20261211-ising-kac-fold/extremal/capacity.md)和[两团合并](defect/merge.md)等输入。无需先证伸缩协变。另有[有限个全正钉](field/positive-pin.md)与[非负软场](field/balance.md)的版本。**待证**的是原格跨尺度的符号控制。

## 同一条件律上的符号判据

只把原格 $+e_1$ 钉正、$-e_1$ 钉负，固定该条件律。对每个正奇数 $m$ 和几乎每组互异非零点 $a_i$，读取
$$
 W_R(\mathbf a)=E\!\left[\prod_i\sigma_{\lfloor Ra_i\rfloor}\,\middle|\,
                           \sigma_{e_1}=+,\ \sigma_{-e_1}=-\right].
$$
在[固定偶极稿](field/dipole.md)列出的前提下，C 等价于这些数随整数 $R\to\infty$ 最终定号。$m$ 只须取任意预定无界的奇数集。证明先用[镜奇投影](defect/mirror-rank.md)读取方向导数，再用[两钉稿 (5)–(7)](field/double.md)的混合 Hessian 排除除逐点乘幂外的差别，最后用[对称双光锥 (1)](field/light.md)消幂。**待证**的是符号稳定本身。另有[三次平移](field/triple.md)的版本，要求三个奇偶约束，前置结构较少。

## 先读唯一性主线

令 $\mu_R$ 为正高斯参考窗的方差归一磁场律。取两张独立临界原格，格宽 $1/R$ 和 $1/(kR)$，在各层按自身单位用同一光滑正窗作指数倾斜。正场一端与负场一端各自仍是两层乘积。比较这两端的任意保序耦合，把两层磁化增加量在每个粗格胞上取较小者，求和及期望。记其最优值为 $I_*(R,k)$。目前最直接的结果是

$$
 I_*(R,k)\le C_\delta\exp\left[-c_\delta\int_1^R
       {\bf1}_{\{d(\mu_t,\mu_{kt})\ge\delta\}}\,\frac{dt}{t}\right].
$$

$d$ 是在紧族上刻画弱收敛的度量。常数对整数 $k\ge1$ 一致。它把一份末端耦合与此前的整段尺度历史联系起来。

1. [远端响应](transport/charge.md)和[两层之和](transport/sum.md)给出足以识别整场的局部读数。[样本恢复](transport/rigidity.md)说明两份场的差若是测度，其绝对连续部分必为零。[互奇异](entropy/singular.md)进一步说明不同的微观行为怎样限制两层共用同一份变化。
2. [固定倍率分解](transport/tree.md)分层控制每个读数依赖各层的相对误差。[原格比较](transport/mesh.md)给出上式和两种充分条件。仅 $k=2,3$ 各有一条无界半径列保持 $I_*$ 的正下界，就推出所有切线各自伸缩协变。再排除倍率趋于无穷时的幂次损失即可得 C。
3. [图割输运定理](transport/cut.md)证明对逐对差场的绝对费用，普通最优值可由保序计划实现。两层各自的均值变化给出费用上盖，任意无序输运节约的费用可精确换成同翻质量。[固定与合并](transport/contract.md)可实现每次选择一对时的最优值。[小强度展开](transport/thinning.md)和[独立观测提升](transport/lift.md)给出稀疏选择下的两类正下界。密度 $p$ 时，后一个下界 $c/(1+p\chi_R)$ 允许强度无界，仍随强度衰减。
4. [同权二值仪器与一枚粗站叶](transport/calibrate.md)把大倍率判据改为等单位差场，或只要求粗站观测保序的[字典序费用](transport/lex.md)。已处理粗细胞数量和单站磁化大小的差异。
5. [适应性报告](transport/reveal.md)给出实际保序耦合，一粗胞内允许任意多个细胞。关键未决量为每次配对前两张格网的归一响应还能保留多少共同部分。[有限对偶](fk/flow.md)和[单端独立的障碍](transport/dynamics-contact.md)排查过弱的构造。其他路线见[局部预测](transport/local.md)、[双层缩放](higher/sinkhorn.md)和[同步创新](box/innovation.md)。

## 另一条直接通向全律的路线

[一枚切线的吸引判据](shell/selection.md)使用原格上的[局部得分](shell/score.md)及[张量投影](shell/projection.md)。若有一条共形切线在翻号偶、立方对称且去掉常数的径向空间中，能量不高于三的子空间至多一维，就得到全律唯一。另一版本是已知所有切线尺度协变，且其中一条没有能量恰为三的相应态。谱条件均未证明。[镜奇磁与热首项](defect/mirror-rank.md)、[周期柱第一磁带](harnack/particle.md)及[对面势的一阶谱导数](harnack/slope.md)给出相邻的限制和选择方式。

## 可独立调用的输入

令 $q(r)=G(re_1)$，$\chi_r=\sum_{Q_r} G$，$B_r=\sum_{Q_r}G^2$，$J_r=r^3q(r)^2\asymp\chi_r^2/r^3$，$Q_r=[-r,r]^3\cap\mathbb Z^3$。本次用“切线”表示任意网格趋零的方差归一场律子列极限。

* [全尺度推导](higher/bootstrap.md)从 $B/J$ 无界选长区间，给出候选界 $B_R\lesssim J_R$，进而 $J_r/J_R\lesssim(r/R)^\delta$。核心是[外壳避让下命中整盒](core/hit.md)，需要[带场四阶估计](field/positive-field.md)、[正场分隔](core/barrier.md)、[接线臂](core/wired.md)、[壳层预算](scale/shell.md)和[删图内点比较](harnack/local.md)。[固定四点](paper/pointwise.tex)再给 $-\kappa_4(\sigma_{x_1},\ldots,\sigma_{x_4})\gtrsim q(R)^2$，允许重合。
* [独立审读稿](output/pdf/ising.pdf)包括上项所依赖的[原 B 稿](../20261211-critical-magnetic-path/ATTEMPT.md)各节，固定旧稿版本为 `b70dac2`。从本目录用 `uv run python -B script/build.py` 生成。另附[完整源稿](output/source.zip)。其余路线只在工作笔记中更新。
* [另一端的严格幂界](rigidity/upper.md)利用[谱极限](rigidity/spectrum.md)和[库仑刚性](rigidity/coulomb.md)排除任意长的库仑区间。若两端论证成立，某个 $\eta>0$ 使 $(R/r)^{3/2+\eta}\lesssim\chi_R/\chi_r\lesssim(R/r)^{2-\eta}$。
* [长环带](higher/corridor.md)、[外图扰动](harnack/fusion.md)和[边界混合](fk/mixing.md)比较相同尺度上的不同外部图。[固定一层的判据](core/selection.md)、[首根](field/first-zero.md)和[局部恢复](entropy/recovery.md)针对不同切线的可区分性。仅有外部边界影响衰减还不足以比较两种格宽。
* [错配屏蔽](box/mismatch.md)、[开壳条件独立](box/markov.md)和[单面迹](fk/sharp.md)按所需观测区域区分。[表面臂](harnack/surface.md)是单面论证的新输入。[单面重建](fk/single.md)另用半侧模平移给候选的单面充分性。单面律的选择仍未解决。
* [热通道](thermal/rank.md)、[热插入](thermal/insertion.md)、[热窗](scale/thermal-window.md)针对相邻键能量。[环面](entropy/chart.md)和[周期谱](entropy/spectrum.md)研究有限几何能否选择原格极限。[一窗判据](field/one-window.md)给出一枚精心选取的固定开集，单个标量的收敛若能证出即可恢复全场。

完整工作稿见[标题索引](INDEX.md)，跨会话要点见[交流页](FORUM.md)。新增笔记后运行 `uv run python -B script/index.py` 可同时重建索引及检查本地链接。各稿的数值复算只检验所列的有限情形。使用前尤其注意文内给出的假设、版本和未证的最后一步。

## 与形式化的边界

QFT comparator 的 [A、B](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/b1e4cacaa8ae182d67aa25ebf55dbb902ebffd5c/research/nonzero-qft/output/NONGAUSSIAN.md) 给出存在子列。B 的易感率输入是 $\chi_r^2/r^{3+\delta}$ 对某个 $\delta>0$ 无界。它本身不包含这里的全尺度比值。固定探针下的全网格紧性、矩传递、换单位和任意两条收敛子列给出同一律共同蕴涵 C，最后一项是本次核心目标。
