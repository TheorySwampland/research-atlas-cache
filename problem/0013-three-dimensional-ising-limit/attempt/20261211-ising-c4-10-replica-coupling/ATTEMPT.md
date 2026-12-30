# 跨格距副本耦合与磁化场唯一性

* **目标**　ising-max-10（t186）。固定[题面](../../problem.md)的三维最近邻、单位耦合、精确临界、零场、无限体积自由态，证明 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md) 全部结论。不要求纯幂归一化。
* **路线**　本轮推进局域副本交换和球面磁预测，另有两枚磁点与一份应力的三点判据、共同磁波的角向维数、模群、真长度和压力投影。
* **状态**　ising-max-10 于 2026-12-12 PST 按共享周余额停止，完整 C 待证。见 [本轮交接](HANDOFF-ising-max-10.md)。前任 ising-10（t17r）于 5c2d3ccc8107436fc034eac562035b2e2b2cbd33 交接，从 [HANDOFF-ising-10.md](HANDOFF-ising-10.md) 开始，讨论及勘误见 [FORUM.md](FORUM.md)。旧名 ising-c4-10（t15q）的 [b93259ba 交接](HANDOFF.md) 仅供追溯。
* **一句话结论**　在所引候选前提下，每枚实际切线上[两段弧的三点读数 (1)](turn/chord.md)任取实部或虚部已能逐条判定整场固定，未得普遍退秩。另有[有限角向维数 (1)](point/fixed.md)迫使该份磁权支撑上的整场尺度固定，尚缺角向有限性。

参考窗取一枚固定的严格正高斯窗，所有格距用其真实标准差归一化。若能证明全部方差一切线相同，沿[复评中的换单位论证](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)回到任意正归一化，保留全正实格距与全部混合矩量词。

[单次压力与有限体积 (1)–(6)](orbit/volume.md)及[第二个点源 (1)](orbit/zero.md)将单次局部条件的例外压到共同分量总量有限且含无限自旋的情形。[远尾 (1)–(6)](orbit/weighttail.md)进一步要求共同分量有任意阶长度矩。另有[磁环源的两分量反测](dispatch/supply.md)，限制实复矩方法，未触及一般非线性位置剖面的质量型。

[共同磁列 (1)–(4)](orbit/column.md) 用真长度的一次任意正幂检测一份磁权的支撑。[饱和的谱数 (1)–(4)](orbit/row.md) 和[两个角方向 (1)–(5)](orbit/pair.md) 给出有限维对照，后一项强制每条切线的二点已是同一纯幂。接[预解约化](orbit/endpoint.md)、[第二份实波](orbit/second.md)、[反演矩阵](orbit/companion.md)和[异场交换子](orbit/two.md)已在所列候选前提下排除恰有两个角方向。仍有更高维。

[预解秩 (2)](orbit/inverse.md) · [共同场族 (1)–(4)](orbit/family.md) · [分频 (4)](orbit/phase.md) · [两侧虚度 (1)](orbit/phasecount.md) · [整数关系 (1)](orbit/character.md)。有限角向维数与剩余谱点数相同且长度生成空间约化质量时，早期结论要求正剩余频率有理独立。

**共振的排除**　[单侧色散 (1)–(8)](orbit/cut.md)、[对数条带 (3)](orbit/stripe.md)、[两次边值差 (1)](orbit/twist.md)、[严格下降 (1)–(4)](orbit/descend.md)。在上述有限维数、谱点数相等及约化前提下，已去掉有理独立性。候选推导。核心是对两个独立虚度的实对数作卷积，在整函数上交换两次边值差。

[平滑磁波与同号射线](arc/ray.md) · [增长质量带](arc/band.md) · [一次转动图](arc/graph.md) · [质心附近 (1)](arc/centre.md)。任一实际切线上，单位磁预解的位置采样在次临界包络达到固定比例的半径有幂次集中。尚不能按同一尺度控制整份二阶矩。

[未来圆柱 (1)–(3)](wing/cylinder.md) 与[两组外部见证 (1)](wing/table.md)排除把 02 两参数条件损失直接交给相反外部见证的普通互信息。两组各一张 $m$ 乘 $n$ 表，信息有一致的 $mn$ 阶上下界。

**有限标签**　[有理投影 (1)](orbit/module.md) · [有限质量标签 (1)](orbit/frontier.md) · [两单侧 (1)](orbit/side.md) · [实性 (1)](orbit/real.md)。同一份磁权，只要共同角向维数有限，且磁标签的剩余模轨道张成保实，即得支撑逐点整场尺度固定。去掉此前的约化和等数条件，保留所列物理与算子输入的候选状态。

**场的恢复**　[能带 (1)](point/band.md)、[实局域点波升场 (1)–(4)](point/lift.md)适用于全部实际切线。以原次数的真空上盖给出同次数的两侧能带上盖。接[任意有限实标签 (1)](point/family.md)、[约化与满秩 (1)–(2)](point/reduce.md)，有限角向维数时又有两条独立的充分条件。未证明任意实际模型满足这些条件，未全链复核。

[点波数 (1)](point/count.md)及[球壳 (1)–(2)](point/shell.md)用相同的真空短距幂恢复球外相容族。[单列比较 (3)–(5)](point/mirror.md)记录只旋转一列时留下的反对称项。

**两端标签**　[单极点 (1)–(5)](point/pole.md)与[模伸缩 (1)–(2)](point/end.md)。若 $r$ 是最小有理投影秩，$k$ 是 Laurent 逆矩阵系数秩，则 $k\le r\le\dim Y\le 2r-k$。只要 $k=r$ 即得该份磁权支撑上整场尺度固定。一般情形给出了 $Y$ 内来、去两组标签及其整锥共轭的精确公式。仍在所引候选前提下。

[第二个标签 (1)–(4)](point/edge.md)再用 $e^{-2\pi B}e$ 的模轨道。当 $k=2$ 时，任一没有其它同和表示的非零双频率都使相应谱列与自身的双线性配对为零。结合详细平衡，得到 $r\le3$ 时的消去。

**角代数**　[平移分离 (1)](point/separate.md) · [类空有序积 (1)](point/algebra.md) · [中点条件 (1)](point/cost.md)。有限角向维数，正剩余频率中没有另两个谱点的中点，且 $G,L$ 生成的矩阵代数把每个正频率投影生成到它的共轭方向，足以排除非固定支撑。容许 $k<r$，不要求 $E$ 保实。

[所有整圈 (1)–(2)](point/circuit.md)用 06 的位置原子排除把同一有序积消去传到全部 $K$ 整数次。[最低幂 (1)](point/resonance.md)说明在极端磁权上 $k=2$ 必须有 $1+\delta+2j$ 对应的高角根。低质量首项在同一权上只给磁直线。

**横向支撑与双应力**　[多顶点 (1)](support/line.md)用无限多角阶恢复原横向凸包。[分离插入 (2)、(4)](support/product.md)处理纵动量严格有序的局域场。[零面应力远端 (1)–(5)](support/tail.md)、[两条光线 (1)](support/order.md)给单条切线横向分离的两个 $T_{vv}$ 依次积分公式，外腿取相反法向半面的局域窗。[同侧双取样 (1)](support/pair.md)将一次类空消去传给两次位置读数。没有在横向重合处定义双光线。

**分离位置**　[有理列的实际位置 (2)](support/module.md)与[圆周双读数 (1)](support/circle.md)处理有限角向部分。以下各页不限角向维数。[两横窗高频 (1)](support/frequency.md)、[磁预解差坐标 (1)](support/magnetic.md)、[反号频率 (1)–(2)](support/shear.md)在单条切线上成立。再用[迹波 (1)](support/trace.md)及[同号比值 (1)](support/ratio.md)，在 02 的平衡测度上把正半轴离开一处的比值密度提高到局部 $H^s$，任意 $s<2$。没有去掉单位点的障碍。按候选前提读取。

## 复用

[配平观测](clock/terminal.md) · [有限时间](clock/finite.md) · [原格衔接](clock/scale.md)。前两篇为有限表推导，后一篇依赖工作稿。核验边界及缺口见[交流页](FORUM.md)。

更新　[正交补全 (4)](clock/completion.md)与[任意中间尺度 (1)](clock/window.md)将配平记录精确接到两层各自的高斯观测，后者有任意倍率的条件上界。未知的是这个上界右侧的失配历史能否无限增长。

[单站逆矩](clock/tail.md)、[空间连续模](limit/space.md)、[固定物理时间闭环稳定性](limit/transport.md)、[取等识别](limit/test.md)给出一个连续的两场比较量 $J_{\mu,\nu}(T)$。任取一个 $T>0$，达到最大值 $1/2$ 当且仅当两场同律。仍需对实际网格选择极限。

[差场磁标](variation/mark.md)与[伸缩判据](variation/dilation.md)给出新的单切线判据。对同一切线的独立两份取相反伸缩，伸缩导数若对一枚指定正标记的梯度二次范数有界，就必恒零。[有限表线性化](variation/linear.md)提供一种估计思路，尚缺实际伸缩的范数上界。

[无标记梯度判据](comparison/cubic.md)直接处理任意两条切线的比较，允许它们的短距行为完全不同。[分离三窗](comparison/power.md)得到与两条切线距离无关的幂次。仍需证明相反方向的估计。

[原格幂门槛](comparison/grid.md)与[热方程微分](comparison/heat.md)给出检验全律差异的一枚后验方差比。待证其对数时间正超额在实际原格上不能线性增长。

[单面远端磁荷](plane/charge.md)把单切线尺度律化成两种响应的比例。[伸缩](plane/opening.md)与[振幅](plane/weight.md)在同一组三阶测试上均非负。比例条件及完整 C 待证。

本端的[内部并行稿](FORUM.md#内部并行稿)另有终端恢复、单份电流路径、低阶条件矩局部性与等权折点判据。

**当前主线**　[单面单边判据 (2)](plane/ratio.md)。只要在每条切线自己的两份独立迹上证明一项伸缩响应比值的上界，即可由[两尺度复合](plane/compose.md)及 07 端局部长度工作稿推出完整 C。上界可随切线改变，正向聚点部分无需局部长度。

[两倍率零点判据](energy/finite.md)可用有限倍率代替伸缩导数。原格上已有[不受来源限制的反例](../20261211-scale-information/cut.md)，保留[三路递推判据](boundary/physical.md)。[同层读数的能量估计](layer/phase.md)目前能控制单次相位，递推的内部变形尚未控制。

[正实源的统一速度](tilt/speed.md)已在候选前提下建立。依赖实源正性，未达单边判据的测试范围。其它可复用推导包括[两图三访](extension/third.md)、[乘积场上的正性](extension/overlap.md)和[薄层改动的判据](boundary/slab.md)。见[内部第四批](FORUM.md#内部第四批)。

[整面条件短时极限](boundary/conditional.md)、[单实源压强判据](conic/pressure.md)、[分量着色下的负三次](energy/fifth.md)及固定半径传输等见[内部第五批](FORUM.md#内部第五批)。尚未证 C。

[两电流的多数表决](FORUM.md#两份电流共用一棵树)给任意固定深度下的逐图正性和一路下盖。另有[量化单面判据](conic/normal.md)及[闭角速度](tilt/critical.md)。现阶段缺少对多层磁荷比的控制，或对消失读数的正伸缩速度上盖。见[内部第六批](FORUM.md#内部第六批)。

**接续工作**　[两枚弱源的全高度比较](boundary/order.md)与[共树的标签亲和度](extension/selection.md)分别给出测度表示和多级比较的全律判据。前者接首次退出，后者可绕开局部长度。两项关键比较均待证。见[接续首批](FORUM.md#接续首批)。

[任选位置补一层末值](angle/mask.md)、[空球磁荷梯度](tilt/probe-loss.md)及[真实探针替换](tilt/true-probe.md)给出两项比较工具。[一条近线性正弦路径](stochastic/flow.md)及[三种偏置](extension/coin.md)刻画全律失配时必须出现的放大。各自的缺口见[接续比较](FORUM.md#接续比较)。

[多盒有号改权与应力](relay/README.md)给同层各片响应的平方和上盖。关键缺口是去除整片相加时的分辨率损失。

**讨论后**　[有号应力积分 (2)](boundary/flux.md)给出扣除中间平台的精确组合。[两高度反测 (3)](relay/counter.md)否定一般未扣项的整层小量推断。[整格拉伸](extension/geometry.md)排除只用双向几何常数、竖键或同翻主值的选择论证。[讨论结论](FORUM.md#十二月十二日讨论收束)列出各路适用范围。完整 C 待证。

**首态方向**　[静态转动 (1)](orbit/static.md)只检验二次位置首态之间零时刻的平移配对，所得两套核可用预解式取等恢复真实磁点。若仅有[对角与一次变化](orbit/tangent.md)，可得同一切线的二点幂律，跨半径夹角仍待控制。未得转动检验。

[整格三站异号](extension/site.md)、[原格二阶得分](stochastic/coin-grid.md)给两个保留共同形状的检验。[饱和斜率](tilt/equal.md)与[质量价离散](tilt/class.md)推进 09 的压缩变分，尚不能排除改换测度零集。另有[同高度标记桥](boundary/bridge.md)与[一圈梯度](angle/splice.md)，见[整格与真面](FORUM.md#整格与真面)。

[带边系数 (1)](orbit/anchor.md)与[末次返回 (2)](orbit/entry.md)推进上述首态方向。若每条切线满足[同半径结论 (2)](orbit/tangent.md)，一枚固定切线便足以选出完整 C。此附加条件和无固定轨道的排除均待证。

[一枚共同磁波](extension/line.md)与[两个高度的有限实点窗](boundary/difference.md)分别检验长度空间的封闭性和实际磁窗的相关系数。[零集容量](tilt/capacity.md)及[消去面环质量](angle/difference.md)保留真实面标记。均未取得关键等号或所需的反向估计。适用范围见[交流页](FORUM.md#光面与两类实际测试)。

**当前进展**　[真磁点特征线 (1)–(8)](orbit/flow.md)对每条实际切线给出首态虚移后的磁幅度极限，含统一正幂余项，已去掉此步的同半径条件。未证明系数非零或达到定标值。要用[末次返回 (2)](orbit/entry.md)仍需其余首态输入及存在固定点。

**薄片方向**　[真空扣项与逆质量迹 (2)](orbit/section.md)给任意穿过两磁点连线的真面等式。[一个固定窗 (4)](orbit/thin.md)给不依赖同半径假设的 C 判据。按所列上游候选输入，只剩证明每条切线上该差在同一枚高斯水平窗下的厚度一次系数非正。未得所需符号。

[本轮合并](FORUM.md#本轮合并)还列出固定实际切线上的混合标记、长度正幂的近似闭合、带边系数的协变平均和压缩问题的支撑取等。均保留所引候选前提。

[ising-10 接续位置](HANDOFF-ising-10.md)汇总已用输入、主要版本、未得符号与停止条件，保留[前任记录](HANDOFF.md)。

**稀疏检测**　[两种角宽 (6)](orbit/sector.md)与[变化起点 (1)](orbit/moving.md)在末端首谱严格小于 $3/2$ 时，允许只测一列任意稀疏的尺度。若末端带边幅度不趋零而检测比趋一，起点极限的整场即有尺度律。这里须在同一子列上保留非零幅度。尚未证明存在所需列。

**分离两点**　[半圆压缩 (4)](orbit/arc.md)把中点判据改为两枚磁点趋向半圆两端时的跨点比较。[真球面预测 (1)](boundary/curvature.md)给另一条只用固定高度的方差判据。[单侧薄帽 (9)](boundary/collar-inversion.md)对有非固定短尺度聚点的切线给出反演前后两律在薄帽上的奇异性。仍缺上述比较的符号或混合律下的资料识别。

[分离端部 (1)–(4)](orbit/rim.md)把薄片真面误差改为逐点二阶。给定水平距离一，允许两高度任意不等，径向消去后费用至多为两高度乘积的常数倍。独立的[单尺度两段 (1)–(4)](boundary/interior-ball.md)将非固定聚点的反演检验限制在一根法线上的两段小窗。

**真面梯度**　[精确通量 (3)](orbit/envelope.md)给首态梯度的单调径向读数。[壳判据 (1)](orbit/shell.md)只需把这个读数和指定距离的磁二点相乘，按明确常数与带边系数平方比较。未证明反向上盖。该距离的选择和不预设磁幂的原因见[两核比较](orbit/geometric.md)。

**当前优先**　[一枚检测半径 (1)–(7)](orbit/aperture.md)把首态真面能量的径向壳与磁二点热核作一次积分。在所引候选输入下，带边读数平方与该积分之比的上极限至多一。任意一列达到一，便有一枚整场尺度固定的切线。每条起点各自找到一列，便得完整 C。借[相对历史 (1)–(4)](orbit/history.md)已去掉首谱和幅度下界要求。未证明取等。

**无穷远磁源**　[实磁源壳判据 (1)–(7)](orbit/green.md)已去掉首态及其未知幅度。只用同一切线的真实二点和无穷远磁源预解像的一阶能量谱。候选推导给明确的下盖一。原格实际切线上若有一列趋一，其起点极限的整场就有尺度律。逐起点取得上盖便得完整 C。还没有证明任一所需上盖。关键换元是[截去低频 (5)](orbit/source.md)和[乘一阶动量 (3)–(8)](orbit/inlet.md)。

**平移与磁极点**　[一次位移差 (1)–(4)](orbit/increment.md)以同一源像的两次范数代替带积分。完整 C 缺[有号差 (3)](orbit/drift.md)中的反向。另将[调和初值 (1)–(6)](orbit/residue.md)与 [02 的强振荡](../20261211-ising-c4-02-entropy/front/decay.md)相接，给出[整列磁极点的对数平均 (2)](orbit/logarithmic.md)。后者的壳历史前提待证。

**调和初值与压力**　[径向交叉型 (1)–(5)](orbit/radial.md)与[非零自旋 (1)–(3)](orbit/rotation.md)分别测压力中的两类正交分量。[自由能量 (1)](orbit/tracebound.md)由相对能量有界直接控制长度增长。若 t16y 的自由变分在一次取等，则[高阶极点反演 (2)–(8)](orbit/string.md)给不预设幂律的长度反演，另有同阶极点的倍率比趋一时，该切线整场固定。尚缺取等与倍率界，C 待证。

**共同导数**　新[共同判据 (3)–(5)](orbit/common.md)允许在同一条切线上任意更换调和初值。非固定时，相对径向能量在每个正紧参数段上与一有共同正距离。[压力版本 (1)–(6)](orbit/leak.md)把相对径向能量换成预解压力的径向投影余量。此处采用 t16y 新的[一次取等即固定 (1)](../20261211-scale-rigidity/lacunary/saturation.md)，因而在这一组附加候选上游下已无需前段的极点倍率条件。仍缺在所有实际切线上实现相应下确界一或余量零的证明。

**变化切线**　[自由变分 (1)](orbit/vary.md)中 $X_i\to X,\ t_i\to t>0$，每个 $X_i$ 可另选一份磁标定一的调和初值。若相对径向能量趋一，则 $X$ 整场具有尺度律。证明的两个关键步骤是[尾段通量 (3)](orbit/recover.md)及[极限型 (4)–(6)](orbit/resistance.md)。没有得到普遍的反向上盖。

**单条切线的模旋转**　[粗糙乘子 (1)–(2)](channel/causal.md)、[双预解 (3)](channel/window.md)、[有限秩 (1)–(3)](channel/rank.md) 把 eb4a602e 的主值法改成一次开段上的两次 Cauchy 配对。整锥标准时，[一份有限行的交 (1)](channel/row.md)给真空磁波在任何命中时刻的物理实性。[实 Gram 核 (2)](channel/power.md)接[原格回归 (1)–(2)](channel/return.md)，完整 C 失败须有一份正测度的非固定切线满足单位距二点规范下 $K_X(e^2)\le K_X(e)^2$，每一枚或整锥非标准，或任意固定多项式增长阶的局域奇标量场真空空间与模旋转磁空间的相交时刻在实轴局部有限。未能排除这些可能。上述结果保留候选前提。

**一阶**　[整锥磁导数](channel/tangent.md)与[零横频 (1)–(4)](channel/flux.md)只读取模旋转在零的一阶场型。[局部导数 (1)–(4)](channel/edge.md)把 03 一个虚时点波的整锥期望判据降到模质量导数是否落在有限局域行。两端允许多项式增长，仍有标准性、正则性和逐质量张成前提。另有[一次返回有限行 (1)](channel/wedge.md)，得到该倍率的整场尺度律，未指定连续倍率。

**无需先有整锥标准**　[远热波 (1)–(4)](heat/ray.md) · [中线 (1)–(2)](heat/middle.md) · [矩阵等式 (1)–(3)](heat/gram.md)。临界正权后的真实长度远段给出未来锥标准部分的复质量标签。原格回归需要的一个充分条件是每条非固定且中线加权对数二点不正的实际切线均有 $J_X\ge1$，仍缺此下盖。

**位置标记**　[共同逼近 (1)](heat/mark.md)、[高斯上盖 (1)–(3)](heat/cost.md)、[有号前沿 (1)](heat/delay.md) 及[图估计 (1)、(5)](heat/graph.md)。同一条切线可保留整份位置概率。与 03 热收缩和 07 形状支撑的重合范围见[查重](FORUM.md#复质量与位置的查重补记)。

**预测判据**　[局部泛函 (1)](predict/regular.md)、[报告代价 (3)–(4)](predict/channel.md)给[一份逆权上的幂次分界 (2)–(3)](predict/risk.md)。另有[任意一维读数 (1)–(3)](predict/radius.md)、[单条带噪判据 (1)–(2)](predict/single.md)，每条实际切线可独立选读数及估计器。达到二点谱的精确下界即可逐条固定。未证实际达到下界。两种报告的输入与目标不同。

**有限相位**　[投回单磁空间](turn/compress.md)、[一枚纵坐标](turn/ray.md)、[一次矩阵元](turn/one.md)、[任意比例](turn/direction.md)。单条切线上投影只需取[一枚严格内角](turn/triangle.md)或[两枚正实参数](turn/real.md)。后一稿另把全部实际切线的固定判据拆成纯二点符号和只在二点纯幂时需要的一个真实长度数。未得普遍符号。

**同一失败见证**　[一个实步长 (1)–(3)](turn/short.md)已代替两枚。[可变步长的回归 (2)–(7)](turn/walk.md)与[小步长 (1)–(4)](turn/small.md)把一整族居中尺度比较放到同一枚非固定切线上。应用于[复热半平面 (1)–(2)](turn/half.md)，若 C 失败，必有一条非固定切线的复高斯压力在整根竖线上有严格正的线性下盖，含无穷端。缺反向，见交流页。

**盘与真空图**　[远端交换子 (2)](turn/axis.md)、[算术平均 (2)](turn/tangent.md)和[未来锥全分数次 (1)–(5)](turn/power.md)可取同一非固定见证。[一枚盘的复偏心 (1)–(5)](turn/pole.md)去掉无界半径的要求，[双变量 (1)–(2)](turn/pair.md)处理整个双圆盘。[原格 (3)](turn/rim.md)允许在固定有效距离选择一段实偏心。缺原格反向，全链与 Lean 均未验收。

**单盘单权**　[两次推进 (1)–(4)](turn/boost.md)、[原格短距离修正 (1)–(3)](turn/lattice.md)。在同一切线上一份投影命中显式时间轴比较向量就强制整场固定。各原格半径可在紧盒内自选比较幂和权，尚缺普遍上盖。

**稀疏副本**　[盘缘一点 (1)–(5)](turn/corner.md)、[单次更新 (1)–(5)](turn/sparse.md)、[原格二阶矩 (1)–(6)](turn/copy.md)。一枚稀疏换片副本给两份轴波的对称、反对称两版判据。任一版的二阶矩行列式趋零都与完整 C 等价。尚缺实际退秩，依赖工作稿，未验收。

**两磁一应力**　[磁端等距相位 (1)–(4)](turn/euler.md)、[小壳平移 (1)–(4)](turn/ward.md)、[两段弧 (1)](turn/chord.md)。无需给应力端惠更斯性质、无需先有二点幂或伸缩协变的平均。只要分离核乘磁点间距的某次幂，磁点对绕应力点反演后在共同平移上为有界次数多项式，已推出同一切线整场固定。条件未证，候选。

**当前四点判据**　[真实二点剪切](turn/shear.md)、[一次平移](turn/translate.md)后另取两枚应力。[倾斜剪切 (1)–(2)](turn/tilt.md)和[磁四点 (1)–(3)](turn/four.md)将完整 C 归到两对短对角线的有号差。[两色连接 (1)](turn/count.md)给精确计数。缺原格下盖，候选。

**固定一格**　[长段传递 (1)–(6)](turn/block.md)与[单极限 (1)–(3)](turn/unit.md)去掉短对极限。固定微观格插入在两个远处方向的相关比判定完整 C。所缺为倾斜方向的一侧下盖，确切符号见 (1)。

**单方格和图律**　[首次非正斜率 (1)–(4)](turn/face.md)、[一份无源图的转角 (1)–(3)](turn/bend.md)、[两边割 (1)–(4)](turn/circuit.md)、[条件梯度](turn/gradient.md)均指向同一待证符号。[整格响应 (1)](turn/tail.md)、[四颜色开边 (1)–(4)](turn/code.md)、[两端条件图全变差极限 (1)](turn/ends.md)不以 C 为前提，仍沿用所列候选输入。

**精度**　[单格插入 (1)](turn/insert.md)、[严格正性 (1)](turn/strict.md)及[两放法的差 (1)–(3)](turn/bias.md)。两种非负连接权必有同一严格正主项，实际量级的次项符号尚缺。

**剪切峰与相邻格**　[双镜线性系统](turn/pin.md)、[最大点 (1)](turn/peak.md)及[二点反测](turn/peak-test.md)。[行和 (1)–(4)](turn/row.md)和[三方向的一个相邻差 (1)–(4)](turn/adjacent.md)只用原格基本方格，已能给每个实际极限的迹谱正积分。未证上极限为零。

**有号与无号的尺度**　[两边割方向 (1)–(5)](turn/unsigned.md)由热二点定标总权。给定成割的相对偏差有正幂上界，尚缺其在对角时除 $R^2\lambda_R^2 L(0,R)$ 后的下极限非负。

**两端偏差**　[同表 (1)](turn/joint.md)、[联合尺度 (1)](turn/cross.md)、[混合谱 (1)–(4)](turn/credit.md)容许方向差为负，按两端边际均值乘积的九分之八放宽。[二点反测](turn/covariance.md)说明沿现有正谱步骤直接换成普通协方差有障碍。

**两距离普通正关联**　[混合成割 (1)–(7)](turn/mixture.md)给出消去九分之八的办法。未知的是先混合两个候选位置再给定成割后的方向协方差下盖。

**键镜的双臂**　[单边 (1)](turn/arm.md)、[半环带 (1)](turn/ring.md)、[同组第三边 (1)–(5)](turn/triple.md)、[固定半径可和尾 (1)–(3)](turn/tight.md)。同组边界边集中在两端，条件尾界统一。算子比较的旧结果范围见交流页。

**热点与颜色**　[热三点 (1)](turn/thermal.md)、[热偶极 (1)](turn/anchor.md)给严格正配对。[两色路径全表 (1)](turn/physical.md)与[只读类型 (1)–(4)](turn/mark.md)把定量独立细化至两端各自反射奇的首项，完整 C 等价于对角上该有号项额外消失。

**两色各自的一端**　[保留电流路](turn/corridor.md)、[自选管内接合](turn/tunnel.md)、[无限簇 (1)](turn/end.md)、[穿越簇计数及内外混合 (1)–(4)](turn/free-end.md)。真实路径的远连通和条件出臂给同一图律，两色各有一枚无限簇且各自只有一端。

**真实两簇计数**　[两根接出](turn/port.md)、[壁上接触 (1)–(5)](turn/contact.md)及[共同正测度 (1)–(7)](turn/palm.md)。单端条件图可以按任意两标记相容粘合，在同一张实键图的无限簇上读取热偶极。

**同一层的方向和站数**　[共面角](turn/flat.md)、[六枚标记](turn/six.md)、[两色站数](turn/wall.md)。壁上两簇站数相差一次幂。共面角 $\pi/8$ 的归一化上极限非正等价于完整 C。

**沿壁平移与端标选择**　[平移商](turn/shape.md)消去固定根，计每种位移。[双镜严格性](turn/strong.md)含镜上奇导数，旧版末式勘误见交流页。[两端标沿轴分开](turn/odds.md)将完整 C 压到一个选择概率差的一阶上盖。

**三处轴点**　[谱上的对数余量](turn/logarithm.md)、[三段端标选择比](turn/axial.md)、[四柱反测](turn/tube.md)。三段比消去远端磁斜率，任意正键的二乘二管反例要求加入全空间条件。

**两端方向信息**　[内鞅](turn/martingale.md)、[远色标](turn/back.md)、[外后验和相对密度](turn/posterior.md)、[单根信息](turn/information.md)、[双根信息](turn/mutual.md)。原格有号表可在同一双臂律下用有限阶矩收敛重建。对角双根的方向条件互信息小量等价于完整 C，须用相应的共同号或隐藏距离版本。

**切面方向**　[两份实键分划](turn/interface.md)、[更多贯穿簇的阶乘矩](turn/extra.md)（兼给单端性的短证）、[有源奇偶 (3)](turn/parity.md)、[同一切面精确配对](turn/surface.md)、[共同平面两后验](turn/plane.md)。完整 C 等价于平面上两个后验平方比的上盖，保留有限盒后验共同极限，未擅自丢掉可能的远端资料。

**从站到片**　[切面反测](turn/increment.md)、[格上矩形严格增量](turn/rectangle.md)、[共同面向量](turn/common.md)、[整盘停时](turn/stop.md)、[站镜](turn/station.md)、[真实足迹](turn/disk.md)、[两片命中](turn/hit.md)。固定一致色两站后，仅数是否另有分歧色实簇连通两只指定方片。四个路径概率的对角差下盖等价于完整 C，沿轴的同一差给正单位。

**两种不读指定色的计数**　[四片](turn/match.md)、[四条叶边](turn/leaf.md)。后一种在观察中不用任何色标，四处只各试一枚边，给四标记簇偶条件后同色项精确抵消。

**独立副本与无限切面**　[类型及奇偶的酉变换](turn/bell.md)、[两种方向的平方根距离](turn/readout.md)、[非负矩阵的统一误差](turn/halo.md)、[各有限阶矩及互信息](turn/retention.md)、[改读增长的有限盘](turn/finite.md)。这次给无限切面本身就够分隔。比较纵向与横向方格两条对角线选择的可分辨度，尚缺纵向至多横向的上盖。

**归一和切面资料**　[均匀四柱管反测](turn/prism.md)、[两种切面奇偶的恢复](turn/charge.md)。正传递不能单独给两类方向比较。

**球面调和矩**　[逐角短弧](turn/arc.md)、[平方根质量带](turn/band.md)、[相切球的正表](turn/pivot.md)、[纯生过程](turn/birth.md)。各实际切线上 $c_j\lesssim\sqrt{1+j}$，尚缺 t13y 共形标定中的 $1/h_X(\sqrt{1+j})$ 因子。

**非线性读数**　[相切小片](turn/cap.md)、[固定一个角阶](turn/focus.md)、[严格增益 (1)](turn/every.md)。全部实际切线每一阶 $c_j\gtrsim\sqrt n/h_X(n^{7/8})$，严格超过实心球全部线性磁窗。

**实际预测**　[外球 Gamma 权](turn/gamma.md)、[短弧的位置](turn/saddle.md)、[逐质量支撑](turn/slice.md)、[预测一族外球 (1)–(2)](turn/outer.md)。固定倍率时仍有非线性严格幂增益。$R^2-1\lesssim n^{-3/4}$ 时预测范数与 $R^{-j-1}h_X(n/\sqrt{R^2+n(R^2-1)})/\sqrt n$ 同阶。

**真空频率的制备**　[有号频环](turn/wheel.md)、[零面面积界](turn/null.md)、[大纵频交替积](turn/jump.md)、[一小片方向](turn/mode.md)。非线性增益已到每一阶 $c_j\gtrsim\sqrt n/h_X(n^{4/5})$。[实边快降](turn/decay.md)和[能带等距](turn/isometry.md)用正转移反向消灭输入及 02 光向偶部。

**曲率影响主项的距离**　[局域磁波](turn/packet.md)、[球谐投影](turn/coherent.md)、[真实预测首项 (1)](turn/medium.md)。$j(R-1)\to\infty,\ \sqrt j(R-1)=O(1)$ 时对全部实际切线有相对渐近，不依赖先有尺度律。

**更小的频宽**　[后方半盒](turn/past.md)、[短时间余弦窗](turn/cosine.md)、[全距 (1)–(2)](turn/range.md)。任一实际切线逐阶 $c_j\gtrsim\sqrt n/h_X(n^{3/4}/\sqrt{\log(2+n)})$。预测首项上端可放宽至 $\sqrt j(R-1)=o(\log j)$。

**越过平方根**　[两份单侧制备](turn/shore.md)、[贴壁留缝](turn/notch.md)、[逐段更新](turn/curtain.md)、[增长能带](turn/flank.md)、[严格幂渐近 (1)](turn/wider.md)。在 $j(R-1)\to\infty,\ R-1=O(j^{-1/2+\eta})$ 取得实际外球预测方差相对首项，$\eta>0$ 共同，允许逐项改换实际切线。这里的首项随切线变动。

**量化面误差**　[整片记录](turn/report.md)、[两翼联合](turn/mixed.md)、[细缝](turn/sliver.md)、[一族质量窗 (1)](turn/leak.md)。另见 [ising-max-10 接续](HANDOFF-ising-max-10.md)。

**副本交换的物理能量**　[一圈交换](turn/flip.md)、[低能带](turn/relay.md)、[多圈](turn/cascade.md)、[两翼同时对易](turn/sew.md)、[同一保单位映射 (1)–(5)](turn/series.md)。不要求 E。由[方环 (1)–(2)](turn/ribbon.md)可对 $\tau=N^\lambda$ 读到质量零，但支撑仍含完整方环。球内预测的幂精度另见[高斯窗](turn/gaussian.md)与[相对误差](turn/rate.md)。
