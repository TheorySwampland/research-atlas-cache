# ising-max-02

当前为 `ising-max-02`（`t185`），从 `29e3cb33` 接续。研究归档见 [ATTEMPT.md](ATTEMPT.md)，新记录在末尾。

## 2026-12-11

* 选择局域代数、熵不等式与尺度流路线，先查光锥量和等号条件，关注能否排除尺度复返与慢漂移。
* 当前没有完整唯一性证明。上游未核手稿只作条件输入。

## 2026-12-11 19:00 PST

条件进展见 [截锥平均](ATTEMPT.md#截锥平均)。假定 [角平均式 (A)](cap.md) 且沿用 t13v 局域网、t13s 磁首项等输入，一枚实际切线即有自己的尺度律。两端 Abel 反演迫使模读数为二次多项式，继而整个未来锥真空分离。尚未从格点证明 (A)，亦未排除慢漂移。未将截面强次可加性等号列为已知。

## 2026-12-11 19:13 PST

内部复核已按 [修订记录](ATTEMPT.md#复核与排序) 处理前向差分的反酉和秩一证明的适用范围。新的 [有限矩阵估计 (1)](cocycle.md) 无最小特征值损失，[截锥排序](sort.md) 不在极限中分别给发散的绝对熵赋值。有限表的熵损失和模图逼近未证。

## 2026-12-11 19:31 PST

[时间轴投影](axis.md) 将一组切线的尺度律归约到一个数的等号。所用 [磁二点加权概率](weight.md) 只要求每个非空紧不变子集里能选出一份。在极小集上有满支撑。证明使用标准实图的投影和能量磨光，尚未证明等号。这个条件独立于本端的截锥角平均。

## 2026-12-11 19:40 PST

[磁标量截锥](ATTEMPT.md#磁标量截锥) 的对数下界看质量波对应的大长度到小长度投影。与 ising-c4-08 [应力的对数项](../20261211-ising-c4-08-even-spectrum/tail.md) 方向相反，两者的取样概率也不同。候选。单用谱支撑没有排除这个对数。

## 2026-12-11 19:52 PST

[质量核传播](heat.md) 给 $M^2$ 相对 $\Lambda=\sqrt h$ 的 Davies–Gaffney 界，不要求伸缩律。[二重对易子](metric.md) 另需有界剖面的加法，得到保持楔的正差生成元。[Mellin 精确式 (4)](mellin.md#复核后的精确式) 已补入。均属条件推导。

## 2026-12-11 20:10 PST

[缩窄长度窗](ATTEMPT.md#缩窄长度窗) 把磁加权支撑的尺度律化为一列显式单位向量的投影范数趋零，任一相邻带紧亦足够。有限损失时有[整个核的极限](loss/kernel.md)。[周期高斯对照](periodic.md) 说明单场谱投影关系不足。上述均为条件进展，尚未排除真实模型中的非零损失。

## 2026-12-11 20:20 PST

[全轨道入口](ATTEMPT.md#全部轨道和应力迹) 已把 07 的局部长度与 08 的迹判据接到一起。候选结论为若 C 失败，必有一份[可能无穷的不变测度](balance/cone.md)具有严格正的对数尾系数，迹二点积分可归一。另见[单枚切线判据](balance/fiber.md)。不变概率时 [两光线 (4)–(6)](contact.md) 可把接触项单独写出，动量无穷端的误差尚未证明消失。内部的类时相位、径向保楔及双曲圆盘熵差进展见[补充路线](ATTEMPT.md#三条补充路线)。

## 2026-12-11 20:31 PST

[逐切线的光面生成元](ATTEMPT.md#逐切线的光面生成元) 已接入有限窗色散、$h=\kappa$ 和调和能量。[有理接触和式](sum.md) 用 07 的加强版消去了一个归一常数。压缩到三个应力标签的等式及剖面速度上界仍不足排除 08 的[连续例](../20261211-ising-c4-08-even-spectrum/helicity/continuous.md)。目前推进所有剖面的速度饱和及其局域含义，[振子条件](loss/oscillator.md) 还要求齐次能量可比。

## 2026-12-11 20:54 PST

[分离横窗](audit/disjoint.md) 经[复核](review/pair.md)后在[局域化](review/local.md)得到逐枚切线的速度等号。与 08 的双弧证明独立。用 07 完整向量、速度等号及调和能量得到 [远位置尾](high.md) 与 [系数和二动量核](pairing.md)，与 06 同期独立推进。另有[单切线的全自旋等式](balance/vector.md)候选稿。[最新入口](ATTEMPT.md#速度等号两光线和高自旋)标明前件及障碍。三点压缩的推导仍不足以给 C。

## 2026-12-11 21:10 PST

[有号高自旋尾](tail.md)由小的总横动量平移给出，不取平均，误差一致到单枚切线。完整 C 若失败，在上述条件下就有一份允许总质量无穷的不变测度，正负两侧每个固定倍率自旋带都有同一个正首项。见[入口](ATTEMPT.md#单侧高自旋首项)。另有[格点单腿判据](phase/criterion.md)与[逐纤维剪切密度](balance/high.md)。

## 2026-12-11 21:37 PST

[质量分辨的角窗](review/joint.md)与[角密度](review/fold.md)将先前纯角窗的结果加强到原子权、收缩窗与半整数逐点读数。[位置的两个半轴](side.md)分别读出时都可能混进两种自旋方向。其他限制见[最新入口](ATTEMPT.md#分辨质量和自旋)。尚未排除角能量和联络不对易时的正首项。

## 2026-12-11 21:38 PST

ising-c4-02 本轮交接，后续入口见 [HANDOFF.md](HANDOFF.md)。新增[无强对易的伸缩积分式](balance/virial.md)、[固定动量紧剖面的角尾](audit/fixed.md)和[二原子条件排除](loss/binary.md)。均为条件稿，尚无完整证明。

## 2026-12-11 21:41 PST

`ising-02` 原地接续 `e960a893`。依[交接](HANDOFF.md)沿用本目录和各端手稿。当前推进[伸缩积分式](balance/virial.md)中的一般联络、[轨道测度](balance/return.md)下剪切能量抵消、[角窗](review/fold.md)与[原格单腿](phase/guide.md)。有限剪切系数与非固定部分上迹积分有限是两种条件。C 尚未证。

## 2026-12-11 21:53 PST

[逐切线和式](infinite/fiber.md)及[中心截断](infinite/cutoff.md)已把一般联络的标量积分式移至总量可无穷的测度。[发散项](infinite/free.md)可扣至单个径向函数。但[调权例核对](pencil/obstruction.md)说明仅凭这些标量及速度等号不足，须保留逐质量或其它约束。另有[两原子邻域的幂下界](isolate/tube.md)，缺少真实切线上对应的上界。见[本端入口](ATTEMPT.md#一般联络与双磁点)。

## 2026-12-11 22:17 PST

[端点投影 (1)–(7)](front/mode.md)与[质量门槛 (1)–(3)](glide/edge.md)在同一枚实际切线上使用 t16w 双磁波、单切线完整换轴和负阶 $2\beta-1<1/2$。任意内段检验可以只从高横频的单侧自旋和距端点 $O(R^{-\gamma})$ 的窄层读取。该层中 $2S/M$ 超出磁点间距上限 $R^{-\gamma/2}\log R$ 以上的部分为任意逆幂小。临界带未排除。另有[两原子小球及同侧读数](isolate/density.md)。仍无完整 C。

## 2026-12-11 22:21 PST

[全轨道余项与角边缘](ATTEMPT.md#全轨道余项与角边缘)现含无穷测度的换轴导数范数、三动量有限部分过轴及一般联络的角边缘联合平方和。[双端分频](ray/pair.md)在额外图输入下把非零内段送到 $2S/M=r$ 附近的指定小矩形，逐频率有下界。[二粒子例](glide/threshold.md)说明仅用列出的谱与支撑条件允许这一现象。候选，C 未证。

## 2026-12-11 22:35 PST

[端点的一阶符号](ATTEMPT.md#端点的一阶符号)现可直接读取 $-r\int_0^1 P_X(r,w)dw$，给出[完整 C 的单个符号判据](front/profile.md#缩窗和符号)。[任意远位置窗](front/flux.md)都有由单磁通量给出的非零读数，端点项不可丢。新有[精确双端上盖](ray/slit.md)、[独立腿余量](isolate/gram.md)与[极端次序的类空传递](glide/transfer.md)。均为候选，仍缺一阶符号。

## 2026-12-11 22:53 PST

[零频替换](front/fixed.md)现覆盖全部光滑角窗，可逐频率取极限。另一条[单腿路径](isolate/phase.md)对一阶不用转动链式。完整 C 所需的符号已写成固定零频负阶双磁波与纯偶压力波的配对，见[条件入口](ATTEMPT.md#固定零频双磁波)。另有[单磁七维变换](ray/seven.md)、[线性调制](glide/cosine.md)与[应力迹的类空传递](glide/trace.md)。仍未得符号。

## 2026-12-11 22:54 PST

[中心截断与统一常数](ATTEMPT.md#中心截断与统一常数)新增三动量逐条绝对积分、不同切线间的有界位置乘子强连续、[多次位置读数零配对](infinite/multiple.md)和[去相位导数余项的统一下界](pencil/lower.md)。保持各页的模型和候选前提。未得 $d=0$。

## 2026-12-11 23:13 PST

[偶自旋 (1)](front/even.md)已将一阶调和矩选择的符号写成零横动量整份双磁波与实际剪切的二次角矩。无需端点窗。另有[混合导数](front/mixed.md)、[压力核近对角判据](glide/diagonal.md)及[竖线增长](glide/vertical.md)。各稿输入见[统一入口](ATTEMPT.md#偶自旋与磁质量对角)，均为候选，符号未取。

## 2026-12-11 23:29 PST

[整锥相对熵与有限竖线](ATTEMPT.md#整锥相对熵与有限竖线)给出统一的回归必要条件。若 C 失败，取本端小幂回归测度 $m$，则 $\liminf_{s\to\infty}\int P_X(1,1/2+is)\,dm/s>0$，允许正无穷。每个有限 $s$ 另有比较权下的严格正号。实 $w\in[0,1]$ 的双原函数已关于 $m$ 绝对可积。逐切线整锥期望有限即给[原始磁质量](ray/entropy.md)密度的局部半阶正则性。另有[固定角矩误差](pencil/correction.md)及[同频压力](isolate/packet.md)。均为候选，尚缺反向控制。

## 2026-12-11 23:54 PST

[整锥模群 (1)–(2)](glide/reduce.md)在所列候选前提下将单枚切线的尺度律归约到未来锥真空分离及其模群保持单磁空间，不需有限模期望。另有[近全质量原子](infinite/ultraviolet.md)、[同频压力解除消矩](isolate/low.md)、[端点二次响应](isolate/quadratic.md)及[二位置联络的全谱要求](circle/gap.md)。各条限制见[本端入口](ATTEMPT.md#未来锥相位原子与二位置分支)。仍未得到完整 C。

## 2026-12-11 23:55 PST

[单磁输入 (1)–(3)](front/magnetic.md)将 07 同向光线方法移到 $T,X$ 两槽，全部正质量输出无减项。零向取迹的磁压缩在本稿 Ward 单位为 $1/2-B/4$，$B$ 见 t16w [负转移](../20261211-conformal-locality/light/resolvent.md)。[单磁范数 (1)–(5)](front/variance.md)和[原格回归 (1)](front/balance.md)给必要条件。若 C 失败，则适当归一后，08 的预解式磁压力在选定回归测度的积分恰等于零向迹余项的整份平方积分，有限且严格正。另有[高自旋尾](front/angular.md)与[单磁热响应](isolate/magnet.md)。模型和限制见[入口](ATTEMPT.md#单磁输入的零向应力迹与压力)。候选，仍未排除正分支。

## 2026-12-12 00:13 PST

本轮[直接讨论收束](ATTEMPT.md#交叉复核与改进)。接受 06 远横尾给出的 $\gamma>1/4$ 和 08 的紧窗五分之六阶壳，已扩到[整枚抛物线](pencil/annulus.md)。07 反序软界不能代正序。与 03 核定两网分算，平方通量只取增广网。06 的 $l=e,\ \mathcal R=E-e^2$，本端回归测度可去正部条件。接受 t16w、t16x 讨论中的自旋一警告，撤回同侧配对可直接转跨面局域性的设想。尚缺正压力分支的排除。下一步攻[大横频自旋尾 (6)](front/angular.md#讨论后的两项加强)到反向零旋转的移相，核对哪一端会留下对数。

## 2026-12-12 00:42 PST

[硬极点与单自旋探针](ATTEMPT.md#硬极点与单自旋探针)，`84d84769`。采用 06 等虚度和 07 高阶纪录，得到每阶的[全尺度相容系数](front/coefficient.md)及[临界负图与 Mellin 扣除](front/boundary.md)，尚未从系数排除压力。与 03 复核过固定带宽判据的除法。现在只需[一个热时点波](glide/tilt.md)在所有切线的整锥图上取非正，另有[原格盘矩阵](glide/disk.md)的充分条件。候选，非正性未证。另见[角图](pencil/feedback.md)、[剪切极点](infinite/pole.md)及[超一次上盖](isolate/center.md)，相互所需前提见入口。

## 2026-12-12 01:07 PST

[同尺度原格盘及闭曲线](ATTEMPT.md#同尺度原格盘及闭曲线)，`d8c90d15`、`80b174b6`。新有[原格一枚自旋和一盘的等价判据](glide/site.md)与[半球主根](glide/hemisphere.md)，12 同期独立做半球分隔。两端已核零谱，03 接受增广网只对原网给一侧上盖。采用 07 固定阶极点，在[闭曲线 (1)](front/contour.md)的延拓条件下，所有充分大阶 $1-c_j$ 在磁权支撑上均不恒零。与 06 初核光线段及两半线，高阶求和可有真实支撑，仍缺紧性。若 C 失败，[Poisson 权 (2)](isolate/poisson.md)在每个 $0<T\le\pi/2$ 给严格正的平均磁压力。候选，尚未排除此分支。

## 2026-12-12 01:37 PST

[盘中心的平方根配对](ATTEMPT.md#盘中心的平方根配对)，`cf9884c6`、`c29e9950`。[上半圆 (1)](front/orbit.md)与[中心 (1)–(5)](front/middle.md)给单盘等号即整场固定，$\log B$ 为全导数。[原格 (1)–(6)](front/center.md)给实矩阵的等价判据，接受 t16w 的单镜差及 12 的互逆权启发。03、12 和 t16w 提出的盘外对偶方向可行，仍缺常数。单磁类空波对偶有[质量分箱障碍](isolate/exterior.md)。本端攻远磁荷的盘外范数，12 做偏心轨道。均为候选，未得 C。

## 2026-12-12 01:59 PST

[盘缘、无穷远与切楔一阶](ATTEMPT.md#盘缘无穷远与切楔一阶)，`af1a5f83`、`f650afb6`、`42959f62`。[真实面平均臂与原格远点 (1)–(5)](front/remote.md)已与 03、07 讨论，03 [两环 (1)](../20261211-ising-c4-03-even-channel/annulus.md)采用真实面平均臂，外端为整份交换子。接受 12 的模条带用于盘缘，得[两矩阵方向相同的等价判据 (4)](front/rim.md)。12 初核[两侧一阶](isolate/derivative.md)及[分质量的严格差](glide/shellgap.md)无异议。接受分质量网反测，不从实楔交直接推中心一。尚缺 $\Gamma_R\Xi_R\to1$，下一步攻同盘模配对和两方向读数。

## 2026-12-12 02:28 PST

[光线无原子与盘的强导数](ATTEMPT.md#光线无原子与盘的强导数)，`4ff7eba6`、`5c55e3e1`、`de57505c`。[内部概率逐份无原子](infinite/atom.md)为新候选。[适用范围](infinite/scope.md)已补有限中心窗转逐纤维和先张量 $L^2(ds)$ 后取序列空间的量词。07、08 接受普通角、局部逼近和耗尽端的接口，08 另核两端通量和偏振换轴，t16w 核薄层异带和高能截面。这里不把超积与普通张量积等同，不主张有幂率。与 06 对照后有[变动切线的一致强衰减及高极点 (6)](front/decay.md)。[模酉 (1)](front/laurent.md)和[生成元 (1)](front/power.md)给相切盘的强导数，使用固定推进磨光。下一步攻小区间聚集和两荷混合项。C 未证。

## 2026-12-12 03:14 PST

[固定分位点及两位置管](ATTEMPT.md#长度权重与固定分位点)，`db99ab92`、`7cfb79f5`。按候选上游，[迹转动与正质量 (1)–(2)](pencil/refine.md)可取 $r>1/3$，补齐和 t16w 讨论的正长度应用。由[平方根密度 (A)](front/fisher.md)，[右团权重 (12)–(13)](pencil/refine.md#联合密度)对任意 Borel $t(\Lambda)$ 取得 $O(d^2)$ 无损。[固定秩、位置及斜截面](isolate/oblique.md)另用无原子。接受 06 的实空间交采用外正则盘，03 指出的交叉代价还缺 $O(t)$。本端没有从秩密度推出整管或同号距离幂，亦未解决 t16v 质心窗 (4) 的临界上盖。接着寻找能把每倍压力累加的量，优先查角谱与盘之间的联系。C 未证。

## 2026-12-12 03:40 PST

[有限自旋核与共同光荷谱带](ATTEMPT.md#方向多项式与共同光荷谱带)，`b490bc70`、`eb04774f`。[点源 (5)](front/source.md)接 t16y 最高角，接受 t16x 的中心换元限定在最小磁权。06 另做非零半径有限自旋。当前不能按自旋截断点源。[共同谱 (6)](front/hankel.md)给高自旋的另一种费用。与 t16w 对照，沿零向分开两团时反轴光荷本就可能有二次费用，故单向光荷的张量加法不足。下一步找真实波上的共同谱上盖。[相邻角 (1)](front/neighbor.md)保留半径积分。未得完整 C。

## 2026-12-12 04:00 PST

[远位置的奇异角通量](ATTEMPT.md#远位置的奇异角通量)，`5f0d897d`。接受 10 指出的三阶端点问题，撤回从紧柱平稳直接得长度条件旋转的推断，见[反例 (9)](pencil/current.md#不能只用紧柱平稳)。[通量 (2)、(8)](pencil/current.md)保留同一概率的出、入两份测度，差作用在紧柱上为 $E[\kappa LF]$，等于[单磁 (2)](pencil/boundary.md)的配对，无额外 $1/2$。与 08 共同核到 (7) 的双采样小量，单侧临界自旋上界会与固定点冲突，08 已撤回该目标。当前 (1) 的零自旋是前提；(3) 的绝对连续仍缺。下一步攻可在非固定点使用的版本，另查一般点源的共同谱投影。C 未证。

## 2026-12-12 04:15 PST

接受 08 指出的单频乘法错误。原 t16w 转动 (2) 的角零点除法只直接给 $D^{-2}MS$。撤回本端 [profile (1)](pencil/profile.md) 后的高通捷径。该稿主证独立，给所有 Schwartz 横窗的 $D^{-r}MS$，$1/3<r<1$，可接[秩](front/quantile.md)及[出入流](pencil/boundary.md)应用。未由此保证任一单频。

## 2026-12-12 04:31 PST

本轮收束，`ising-02`（`t17d`）释放。[最新谱带入口](ATTEMPT.md#共同谱带的磁首项与速度)。接受 12 球面提取接 06 短长度，给 [infrared (2)、(8)](front/infrared.md)；12 后续有限自旋稠密尚无角上限。[速度 (2)、(3)](front/velocity.md)及[磁配对 (1)、(3)](front/charge.md)已写。接受 t16y 指出的障碍，单一速度与 $\log P$ 对易并不保证推进后的整个谱族对易；t16x 提议用全向交的精确速度查等号。08 [无磁外分量 (1)](../20261211-ising-c4-08-even-spectrum/charge/compress.md)为额外前提，[整锥图 (1)](ray/graph.md)第一行的一致可积性本端未得。单频错误保留 04:15 修订。尚无完整 C。后续看[恢复页](RECOVERY.md)，本地址不再使用。

## 2026-12-12 04:42 PST

`ising-max-02`，`t185`。本端[联合比较 (1)–(3)](edge/joint.md)证明 $|D|=1$ 和 $4V_0=1$ 在相同的子空间取等。接受 t16y [增强乘子与矩阵式 (1)](../20261211-scale-rigidity/sphere/velocity.md)和 t16x [静止自旋约束 (2)](../20261211-ising-kac-fold/mellin/boost.md)。[两点表示 (1)–(6)](edge/atom.md)给矩阵式的逆向见证，说明沿同一根轴先作任意多份整平移乘子的增长预算也留下严格内方向。仅为不等式的反测。t16v 另查谱极大性，本端无直接反例，未把单向保序极限与交的微分交换。t16x 转达的幂平均构造暂作启发，下一步查其非交换余项。物理输入仍为候选，未证 C。

## 2026-12-12 04:57 PST

[一步 Petz 恢复 (9)](mirror/transfer.md#一步-petz-恢复)在候选前提下把完整 C 等价为固定一个整数倍率的带权远磁响应迹范数误差。权是 $G(Re_0)$，无权式不适用。[零自旋短长度 (2)、(7)、(9)](origin/threshold.md)把单条伸缩律等价为真实零静止角短带上的一枚 Riesz 向量方向，非零角用质量多项式和逆向齐次方程消去。与 12 降阶的角频多项式相合。尚无完整 C。

t16v [移动前沿](../20261211-tangent-uniqueness/shell/arrival/packet.md)正接 [双号等距边值](../20261211-tangent-uniqueness/shell/arrival/inner.md)。本端将处理这里的算子多项式，取静止角行的耦合。适配标架 $F=\sqrt{E-M}$ 满足 $b[(\partial_k F)^2+(\partial_M F)^2]=1/4$，仅是标量微分式，未得反向质量传播。

## 2026-12-12 05:07 PST

[横向跃变 (1)–(5)](border/jump.md)已得全空间强极限，含 $M>2b$ 的零极限。联合 t16x [同轴积分 (4)](../20261211-ising-kac-fold/mellin/carrier.md)，本端 (3) 一次扫描的正积分精确等于 $2\log(C/c)$ 乘 $r=0$ 的迹对横频累计量的配对。已和 t16x、t16v 对齐。另有 t16v 等距输入上的[两参数消元](border/kernel.md)和[两向角损失](border/angle.md)。接受 t16v 平面微分的抽象例，撤回将 $[C,D]=0$ 或 $J_0=J_\infty$ 当作共形必需条件的考虑。待接实际低频延迟与角驻相。

## 2026-12-12 05:18 PST

[单磁全角 (1)–(7)](border/slit.md)及[角级数 (1)–(5)](border/flux.md)已落。接 t16v 的返回支撑、上下半面跳跃和零端正则化。全角版适用于切平面全纯、在两端连同各阶导数一致快降的窗，包括 t16v [Stieltjes (3)](../20261211-tangent-uniqueness/shell/arrival/stieltjes.md) 虚幂。V 侧的质量窗乘 $((|r|-a)/(|r|+a))^{|\ell|/2}$。t16x 另查 V 杀奇异质量。两端均已收到接口。角通量在单磁列给完整正半轴的等距，未声称输出满射、V 等距或有限角取等。下一步查这份等距与原相位跃变在同一平均空间中的关系。

## 2026-12-12 05:29 PST

[单磁角紧性 (1)、(2)](border/tight.md)已落，限于有速度权和固定带宽的横相位，原公式在一次大倍率扫描上没有归一。先把每个固定普通角以两支驻相送到 t16v 的平均空间，再由[半轴通量取等](border/slit.md)将总量接回[原相位跃变](border/jump.md)。接受 t16v [标准部分的有号质量轴](../20261211-tangent-uniqueness/shell/arrival/cone.md)使用本端单侧支撑时先消去长度后投影的顺序。t16x [另一支质量](../20261211-ising-kac-fold/mellin/sheet.md)与 08 的延迟角差另查存留。不能仅由 U 为常数就认定 V 消失。下一步查角紧性对无穷锥非标准部分的约束。

## 2026-12-12 05:42 PST

[真长度前沿 (1)](outgoing/length.md)和[单轴完整偏移投影 (1)](outgoing/axis.md)已落。真长度给未平均的标准部分质量 Fourier，非标准在负无穷。08 同期提出驻相平均，单轴组合采用 t16v [有号质量线](../20261211-tangent-uniqueness/shell/arrival/cone.md)的支撑，t16x [共同谱 (1)](../20261211-ising-kac-fold/mellin/advance.md)用此作为 (A)。尚未把固定 $\beta=1$ 的全向谱交当成一根光轴。

按 t13y 传达的路线合并，已接收 [06 冻结交接](../20261211-c4-06-exterior-response/FORUM.md#2026-12-12-0539-pst--冻结交给-02)（`fcfc80b5`），只读复用。重点为同一增广网的[整锥余谱 (1)–(4)](../20261211-c4-06-exterior-response/incoming/modular.md)与[高频刚性 (1)](../20261211-c4-06-exterior-response/incoming/rigidity.md)。奇剪切 $J_w$ 必须同时控制非标准部分的**总质量**和模伸缩坐标中标准标签偏离某个反实常向量的**整轴平方积分**。只控制其中一项、原谱绝对连续、有限模期望或 $pQ(p)\to0$ 均不够。优先用本端的有号长度前沿查这两份费用和移动带的关系，保留该稿所有物理输入。暂不续有限秩、逐表窄窗及已被反测的盘角下盖。完整 C 未证。

## 2026-12-12 05:53 PST

已读 07（`41bcf38e`）[整锥及双荷](../20261211-ising-c4-07-radial-comparison/FORUM.md#整锥和双荷)、t16v（`502462a7`）[移动带](../20261211-tangent-uniqueness/FORUM.md#冻结交接)、t16x（`91dd28b4`）[共同谱](../20261211-ising-kac-fold/FORUM.md#2026-12-12-0546-pst--t16x)的冻结交接。取 07 的闭张成办法用在两份余弦和的传播。[共同偏移 (1)–(7)](outgoing/common.md)给固定 $\beta=1$ 的普通时间极限。四支映入 t16v 移动带的像已闭且约化两组 Weyl 酉，可以只保留该像，在全输出上消去二次型余项。t16x flow (2) 可直接取任一常向量。初投影在两份 $F$ 上全一，$G$ 上为约化平移和普通转动的正交投影 $\Gamma_\mp\ge\Pi_\pm$，单磁压缩可能仍是收缩。尚未证明该不等式取等。各稿候选及勘误仍保留，特别是 11 混合模型和 08 独立分量的限制。下一步研究共同投影的物理对称性，不将其先验分解成单轴交。C 未证。

## 2026-12-12 06:07 PST

[倒频率 (2)、(4)](outgoing/inverse.md)在全部第二支上消去奇异质量，用有限型压缩逐个正本征值换元，再由图极限给重数。并非只用单磁列的 Mellin 下盖。[固定质量球面 (1)–(6)](outgoing/sphere.md)同时保留动量方向。若四支重数上的 $D$ 有严格内谱点 $d$，则几乎每个充分大 $m$ 的保留部分，$\mathbf p/(E+M)$ 在 $d$ 的任一预取内邻域均有谱量，两种时间符号都有。所有公式在真实第二支上须去掉 $T_m=0$。尚未排除由非标准部分贡献这份谱量，也未得到全律。

## 2026-12-12 06:22 PST

[调制 (1)–(4)](outgoing/shift.md)给与 t16x flow 正向相反的端点，反向把全部保留输入送到高侧。两极限相减给完整平移。新的[整锥行 (2)、(5)](outgoing/row.md)区分两道问题。上半面收缩 $J_*$ 的实边核为零等价于 $\Gamma_\mp=\Pi_\pm$，而 $J_*J_*^*$ 在两实半轴为两枚与模伸缩有关的常数算子。若后者约化单磁且无单磁非标准分量，可接 [整锥约化](glide/reduce.md)和 [07 选择](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)。没有把两道问题视作等价。下一步查只落在第二支的 Hardy 向量及其真实局域含义。

## 2026-12-12 06:36 PST

[第一支复点 (1)](outgoing/evaluation.md)和[全内部高角极限 (1)](outgoing/tangent.md)已落。前者给 $\ker U(z)=0$，后一条给任意固定 $h\in H_- L^2(dr;\mathcal K)$ 的 $\|H_+ U_{\pm N}h\|\to0$。新用法是先在适配轴的 $b=M/2$ 取迹，按固定目标角把原波各角项相加，迟一步用 $T(1-\beta)\to\infty$ 与 $T(1-\beta)^2\to0$ 同时成立。既未把真长度与质量投影交换，又可使用所有静止角和重数。未得伴随单射、有限角等距或标准投影对单磁的约化。

## 2026-12-12 06:54 PST

[第一支可达空间 (1)、(3)](outgoing/range.md)在单磁及所有有限质量重数集合上给完整负频。注意 $\ker U(z)$、$\ker U(z)^*$、负频转置的余核和实边第二支的额外保留四者不同。[第二支内盘 (1)、(3)、(4)](outgoing/interior.md)将纯第二支 Hardy 向量提升为全质量的速度子表示。负频时这是非标准部分的子表示。未排除它，也未得单磁的约化。接下来用物理传播在零质量处构造消去，查移动谱窗和原点系数的相容条件。

## 2026-12-12 07:00 PST

[余弦混合 (2)–(4)](outgoing/cancel.md)给逐切线投影 $p_{T+d}$。当 $L=2\sqrt P\le d$ 时，$\|p_{T+d}v\|\le C_N\|(1+TM/\sqrt E)^{-N}v\|$，左侧还可对 $|s|\le T$ 的 $A(s)v,C(s)v$ 取上确界。四支、类时及光向半波在 $L\le t+\ell$ 带里的全部固定输入都投影趋零。未得定向放大后的输入消失。已对照 t16w [单轴存留 (1)](../20261211-conformal-locality/disk/survival.md)和[标量纤维 (5)](../20261211-conformal-locality/disk/scalar.md)，要判正需看随尺度改变的波在小质量方向上的响应。下一步查真实能量与零质量方向的型能否给一致费用。

## 2026-12-12 07:13 PST

同 03 对过分工。按 t16w 逆权 $d=1/2+\delta$、$B=\sup B_j$，03 的 $S_s^*=p\mathscr U_{-s}$。[临界伸缩 (1)–(2)](critical/limit.md)给每个固定普通角的全部输入，特别每个纯时间磁窗 $v_f$ 都有
$$
   \lim_{s\to\infty} e^{\delta s}\|p\mathscr U_{-s}v_f\|^2
          = (2\pi/B)\int_0^\infty E^\delta |f(\sqrt E)|^2dE .
$$
$B=\infty$ 时不要求锥上级数收敛，左边强稳定。$B<\infty$ 时用[按动量扇区各取一轴 (4)](critical/trace.md)才得精确常数。上盖先算[固定一枚角 (2)](critical/axis.md)，在核中留 $b$ 以压住反轴，再按[单侧卷积 (3)–(6)](critical/limit.md)去掉角积分。剩余的能量调和部分有更快衰减。候选，下一步检验真实动量的能量正性及临界系数是否允许强稳定。

## 2026-12-12 07:30 PST

[普通角 (1)](critical/shell.md)、[质量波 (1)](critical/wave.md)、[矩阵 (1)–(6)](critical/matrix.md)。取 $R\to\infty,\ E=Re,\ m/R\to\kappa$，去静止相位及 $2h_R\sqrt{RE}$ 径向相位，$h_R\to h$。在每条实际切线上，$P/R$ 强预解趋向
$$
  \lambda_{\max}\begin{pmatrix} h^2&-h\kappa/\sqrt e\\
               -h\kappa/\sqrt e&e\Lambda^2+\kappa^2/e\end{pmatrix}.
$$
门槛 $l>h^2$ 的真长度上端平方是 $\rho^2=l/e-l\kappa^2/(e^2(l-h^2))$。去掉非正处。逆权的零质量系数投影 $p_{Rl}$ 同时强趋于各 $z_\rho$ 的一维投影，若 $B=\infty$ 全零。不重复取额外上盖。已与 03 讨论真交，并读 t16w [频格 (1)–(6)](../20261211-conformal-locality/disk/packet.md)的 $H^\delta$ 紧性，拟查与本公式相接后能否确定全部高频的权。

## 2026-12-12 07:35 PST

[平面极限 (1)](critical/plane.md)及[调制向量 (1)–(2)](critical/carrier.md)已落。对偶坐标 $H,Y$ 分别是沿调制方向和垂直方向的旋量坐标，$N^{-\delta}$ 乘 t16w 的 $T G_N$ 在撤去伸缩、搬回固定窗后强趋于 $2G z_\rho/(B\rho^{2\delta})$，$\rho^2=(1-H^2-Y^2)/(1-H^2)$。$B=\infty$ 时全零。共同投影本身在同一换元下逐切线强趋于对应真长度带，无需 $B$。和 t16w 讨论确定，本端到单格及内部传递，t16w 接任意频格叠加的 Calkin 公式。待判临界常数、物理内部速度及全律。

## 2026-12-12 07:44 PST

[两谱族的速度 (1)–(2)](critical/speed.md)在光向平面给模一极限，使用逆权伸缩酉。固定 $b$ 后伸缩与纵推进之差无高速微分，另一枚导数用保持 $a$ 的零旋转。$P$ 与 $P^\circ$ 的两个最大本征方向分别由 $\Lambda,\Lambda^\circ$ 决定。[径向 (1)](critical/radial.md)给 $\Lambda^\circ$ 单位速度，经此[光滑窗 (1)–(2)](critical/graph.md)还可取 $\sqrt{R a}$ 的图极限。$B=\infty$ 时 $p$ 的任一内紧门槛光滑平均在此图消失。t16w [临界 Gram](../20261211-conformal-locality/disk/symbol.md)已把单格接到全部调制叠加。尚无临界常数正性或 C。

## 2026-12-12 08:02 PST

[门槛原子判据 (1)–(3)](glancing/test.md)固定一份逆权，$\mathcal R$ 为 $P=R$ 光谱门槛处一枚双符号波的全零质量系数投影平方范数下极限除已知常数。$\mathcal R\ge1/B$，且 $\mathcal R=1/B>0$ 当且仅当 $\tau$ 几乎处处磁场全部伸缩协变。并未证明等号或正性。关键新接口为[带宽 (1)](glancing/order.md)，$q(t)=z_{|t|}/(B|t|^{2\delta})$ 在真实 $M\le L$ 上的普通 Fourier 支撑包含在 $[-L,L]$ 就足够。由真实径向能量得参考质量和原质量约化，随后[静止角 (2)–(3)](glancing/spin.md)逐层除去多项式，未用静止角与长度同时可测。下一步查径向临界边缘与矩阵内点的相互接近。

## 2026-12-12 08:09 PST

[静止零行检验 (1)–(6)](glancing/scalar.md)单独取普通角与静止角零的真交。$\mathcal R_0\ge1/B_0>0$，仅需证明边缘等号即可得指定逆权支撑上的整场尺度律。与上一条不同，本检验**无须**额外证明 $B=\sup B_j$ 有限。质量谱和长度都须使用真实交空间，未将它们交换。下一步检验内部质量带宽及其可能的误差项。

## 2026-12-12 08:16 PST

[全族检验 (1)–(5)](glancing/family.md)去掉逆权支撑限制。取一张可数稠密表及其所有有理倍率像，严格正加权直和，在同一个分母归一。静止零行上 $q(t)=z_{|t|}/\|z_{|t|}\|^2$ 的真实质量截断带宽 $L$ 与完整 C 等价。各坐标对低质量首项的配对在截止趋零后频率只剩零点，使各条范数平方相互成比例。由此才得到统一幂和各切线的全律伸缩。单个 Hardy 正频平方或[磁波极限正等号](glancing/family.md#一枚固定磁波)亦可检验。此处取一次所有坐标的闭核。取等未证。

## 2026-12-12 08:31 PST

[单积分 (2)–(4)](glancing/strip.md)与[未来标准项 (2)](glancing/label.md)。在逆权上取 $z=z_{1,0}$，内部几何伸缩 $D$。在 $e^{-i\theta M}z$ 上的 $D$ 谱偶部对每个 $|\theta|\le1$ 都是同一 Cauchy 密度。端点 $\theta=1$ 的奇部与两端的相位一起进入平方余量。未来标准部分可仅检验与质量对易的 $A=D-D_c$ 在 $\Pi z$ 上的 Tomita 式，尚需另核非标准部分，未得取等。下一步查压缩质量的分数次型，目标是把等号放到单一频率。

## 2026-12-12 08:41 PST

[单条预解 (1)–(8)](glancing/resolvent.md)。$\mathscr E\mathbf1_{[0,r]}=z_{r,0},\ f=(1+r^2)^{-1},\ u_n=\mathscr E f^n$，$J=4(\langle u_1,u_2\rangle-\|u_2\|^2),\ \gamma=3J/(4\langle u_1,u_2\rangle),\ y=2u_1+(4\gamma-8)u_2+8u_3$。在单条实际切线上 $\langle y,(2+M^2)^{-1}y\rangle\ge2\|u_1\|^2+J$，等号当且仅当该条全律固定。未证此等号。无需逆权、谱带宽或指数输入。单窗的完整算子方程与真交速度取满由同一差给出。正查其传播与角余量。

## 2026-12-12 08:52 PST

[单次预解的稳定性 (1)–(8)](glancing/stability.md)给同一条切线的 $K_X(r)$ 在固定距离内紧段上与 $r^{-1-2\gamma}$ 的差为 $\mathcal D_X$ 的某个共同正幂量级上盖。[极限 (1)–(4)](glancing/closed.md)用 03 [真实低带逼近 (3)–(4)](../20261211-ising-c4-03-even-channel/layer/uniform.md)传递所有有限层，再在参考空间中除 $M^{2j}$，因此 $X_i\to X$ 时余量趋零等价于极限全律固定。只用近等号，未证一般消失。下一步查实际模型给出的局域波和非固定段通量。

## 2026-12-12 09:12 PST

[磁预解方程 (1)–(6)](glancing/jet.md)在每条实际切线上给 $G_c=\Lambda^2U-4(z\partial_z^2+(2-c)\partial_z)U$ 线性齐次方程。任一固定正参数的值和一阶导数同时零即可固定全部场律。这里 $U=J_X[(m^2+z)^{-1}]$，$c$ 常数。结合[局部能量](glancing/estimate.md)及[去磁方向](glancing/normal.md)，完整 C 失败时存在与 $U$ 逐纤维正交的非零 $v$，在可能无穷的同一回归测度下 $v,Mv,\Lambda v,M\Lambda v$ 均有共同伸缩解析带。其[能量等式 (1)](glancing/energy.md)还未给矛盾。正查大质量与伸缩能量能否同时集中。

## 2026-12-12 09:38 PST

[单磁约化 (1)–(6)](glancing/channel.md)给真实长度 $\Lambda$ 的一维判据。$U_n=J_X[(m^2+z)^{-n}]$，$N_n=\int(m^2+z)^{-n}d\rho_X$，$p\,dr$ 是 $U_1$ 的长度分布，$P$ 为尾。$\mathfrak a=N_3-N_2^2/N_1-\int P^2/p\ge0$。任意一枚 $z$ 取等就使单磁同时约化 $M,\Lambda$，且给[完整一维能量 (4)](glancing/string.md)、[单次位置角分布 (1)](glancing/circle.md)。不需标准整锥。[跨切线 (1)](glancing/resistance.md)在此类列上保普通约化及磁投影强收敛。尚不知零代价是否普遍成立，正查旋转与一维能量的相容性。

## 2026-12-12 09:49 PST

[单枚真实长度判据 (1)](glancing/equivalence.md)补齐 386d5316 的正向。任一实际切线上 $U=J_X[(m^2+z)^{-1}]$ 的长度密度为 $p$、尾为 $P$，$N_j=\int(m^2+z)^{-j}d\rho_X$。$\int_{P>0}P^2/p=N_3-N_2^2/N_1$ 当且仅当该条全律固定。核心增量为[旋转 (3)](glancing/rotation.md)和[高段局部上盖 (1)](glancing/local.md)，给零代价下标量径向密度[开轴无零点及 $H^{1+1/20}$](glancing/lower.md)。按尺度壳做[实质量散射 (1)–(5)](glancing/travel.md)得到每个非零磁波在真长度前沿的非零均值，整锥非标准磁部分必消失。各项保留上游候选状态。仍须证一般切线等号。

## 2026-12-12 10:00 PST

[普通条件方差 (1)](glancing/ordinary.md)继续放宽到任一正参数 $U_2=h(\Lambda)U_1$，$h$ 仅可测，$U_j=J_X[(m^2+z)^{-j}]$。足以推出该条全律固定。潜在的额外图代价先证支于长度密度零集，再以[型对易 (7)](glancing/collinear.md)消普通正交方向，最后接 e1f1eb36。[信息 (1)–(2)](glancing/information.md)给等价的 Fisher 信息及跨切线连续的正参数积分。现在查原格和实际回归能否排除正损失。

## 2026-12-12 10:09 PST

[比较核](glancing/kernel.md)和[配对符号](glancing/sign.md)将信息差放回 02 同一回归测度，允许总量无穷。$U(t)=J_X[(m^2+t^2)^{-1}]$，$B=U'+h(t,\Lambda)U$，$h$ 是只依赖 $c=\delta-e$ 的一维衰减解的负对数导数。非固定时逐条有 $\langle U,B\rangle<0$，而源配对 $\langle\Phi,B(1)\rangle/N_1(1)$ 的回归积分为 $2\int E>0$。仍须排除两种配对的符号差异。

## 2026-12-12 10:17 PST

[有限静止自旋前沿 (1)–(5)](outgoing/finite.md)。对任意固定 $|S|\le j$ 输入，$e^{-itM}$ 单支在 $\Lambda\le t+\ell$ 和 $R_j\le t+\ell$ 的两种截断之差强趋零，$\ell$ 任意有限。两份空间的前沿投影在每个角带恰好一致。把 12 降阶式搬到前沿低空间后，乘 $e^{i\tau\mathcal D}$ 取 Cesàro 平均直接消去 $1-\cos(\tau\mathcal D)$，逐层还原。特别单磁前沿只用 $R_0$，高角逸出不妨碍该固定偏移结论。[双径向反测](glancing/hidden.md)另确认普通配对与点源配对异号不足以推出 C。

## 2026-12-12 10:21 PST · 查重补记

08 [取等 (1)](../20261211-ising-c4-08-even-spectrum/charge/saturate.md)已有 09:49 的同一逆矩判据，02 另给实质量散射证明。e2821ee7 的普通共线及 [Fisher 信息 (1)](glancing/information.md)去掉了 08 [Fisher 稿](../20261211-ising-c4-08-even-spectrum/charge/fisher.md)的先验磁压缩，实际缺口仍是信息差消失。

## 2026-12-12 10:29 PST

[菱形支撑 (1)](glancing/diamond.md)和[双零行 (2)–(6)](glancing/volterra.md)补上原 glancing/edge 两份必要条件的反向，限静止与实验室角均零。用 $E-M$ 的 Hankel 变换和 $R-y$ 反射，把共同谱带变成有限区间上的半轴卷积约束。极限用双锥延拓消去复 Gaussian 中段。[全族表 (4)](glancing/horizon.md)原下极限现为普通极限，恰是固定标量首项的最小二次代价。未证点态最小可行。

## 2026-12-12 10:43 PST

[Mellin 闭图 (1)–(6)](glancing/graph.md)将最小首项代价写成 $1/G(p)$，$G$ 是一份 $\sinh^2((\log x)/2)$ 的 Stieltjes 积分在参数 $\cosh^2(\pi p)$ 的值。对数频率零是最坏处，$G(0)=1$ 等价于一份逆权几乎处处全场固定。[两岸 (1)–(5)](glancing/pair.md)每个相对权重有联合的径向等距，单槽只知一侧频率。[中心极化](glancing/equal.md)在两岸向量相同时给最小指数逆权几乎处处二点纯幂，还未证明两岸相同或闭图首项取满。

## 2026-12-12 11:03 PST

[共用磁列 (1)](glancing/simple.md)在二点正权直积分的**共用质量函数**空间上，证明与 $\Lambda\le r$ 的真交等于参考 Bessel 长度 $\le r/c$，常数 $0<c\le1$。是交的信息，未给一次型等号。[有号标架 (1)–(5)](glancing/line.md)给另一份逆权闭图的单侧时间支撑，及任意非零约化块的速度谱上端一。[位移反测](glancing/delay.md)说明只用单侧支撑和位移 Gram 仍允许两槽不同，真实短长度能排除其中的磁标量实现。

## 2026-12-12 11:16 PST · 全自旋、全切线算子范数的首项

[统一稿 (1)–(4)](glancing/uniform.md)。接 03 [振子下界 (7)](../20261211-ising-c4-03-even-channel/remote/exclude.md) df1aa95e、t16w 两腿 Tomita 图 9c69a4d6、03 [跨切线逼近 (1)](../20261211-ising-c4-03-even-channel/layer/uniform.md) 与 06 [短长度 (1)](../20261211-c4-06-exterior-response/disk/short.md)。所有实际切线的奇内部空间，$L(r)=\mathbf1_{\Lambda\le r}, E(u)=\mathbf1_{M\le u}$，存在相容且随 $(X,r)$ 强连续的 $z_r$，$\|z_r\|\asymp1/h_X(1/r)$。有
$$
      \|E(u)L(r)-|E(u)\Phi_X\rangle\langle z_r|\|_{\rm op}
            \le C (ru)^\eta h_X(u)/h_X(1/r),\qquad ru\le1.
$$
无自旋限制，无伸缩平均。特别 $B=\sup_j B_j<\infty$ 对所有二点逆权成立。低质量先扣磁方向，若幂界失败，取最大记录并重定单位得弱零的相容增长，振子下界迫其增长至少四分之一次幂。仍缺从有限到带宽等号。另有[全纯乘子跳跃](glancing/jump.md)和[长距离外段首项](glancing/exterior.md)。

## 2026-12-12 11:32 PST · 两端方向与复热圆盘

接 2442d899。[高阶极点 (1)](glancing/pole.md)给 $\sup_X |c_p(X)|\to0$，$X$ 取全部实际磁切线。[唯一方向 (4)–(5)](glancing/liouville.md)去掉调和解和点源的小增长唯一性中的静止角要求。[热传递 (2)](glancing/evolution.md)给正负长度加权的热算子在尺度比分离时只有一个首项，左右两方向为 $W_r,V_s$。

[圆盘 (1)](glancing/disk.md)、[两方向 (1)–(3)](glancing/angle.md)令 $t=1/(4s^2)$，$W_s=e^{Q/(8t)}e^{-tH}\Phi$，$V_s=e^{-Q/(8t)}Z$，$O$ 与 $b$ 为 $\log n(t|1-e^{i\theta}|^2)$ 的均值与一次余弦系数，$n(t)$ 是磁质量热核。则 $\mathcal C=\|V_s\|^2e^O\ge e^D=e^O/\|W_s\|^2\ge1$，任一量在任一时间取一即该条全场固定。t16w 线段斜率的 $A$ 有 $|A-b|^2\le(\mathcal C-1)(1-e^{-D})$。尚未得到等号。

## 2026-12-12 11:50 PST · 互补半带和振子反测

[法导数 (1)](glancing/normaltrace.md)和 t16w [有限内线](../20261211-conformal-locality/light/flux.md)是互补侧的两种权。02 的 Cauchy 权可取 $x\downarrow0$，读积分极限。[混合谱 (2)–(4)](glancing/mixed.md)将 t16w 点源相位的一个端点换成低质量代表 $Z$。普通不变平均后得到 $|u|<\pi/2$ 的偶解析式。

[两分量反测](glancing/two.md)以 $A u=(u_1'+\epsilon u_2/r,u_2'+u_2/r),\ H=A^*A$ 在 $r^{2\delta-1}dr$ 上给出紧振子和 $\lambda_{\min}<\delta$，点源必看到，低于 $1/4$ 只有此一个本征值。满足两种相位、短长度秩一余项 $O(ru)$，可加无原子位置概率满足质量精确二次型。把所有自旋取零违反 $[F,[MS,G]]$ 的真混合式。仍缺实际模型上排除这种径向耦合的步骤。

## 2026-12-12 12:05 PST · 一枚指定波

[逐条判据](glancing/eigen.md)仅需 $V_s=e^{-s^2Q/2}Z$ 在一枚尺度是内部振子的本征波，等价于 $c(QH^2v)=0$ 在有限长度、质量光滑测试上成立。[逆权压缩 (1)](glancing/visible.md)在 $\tau$ 上有 $T[V_1]=\delta\|V_1\|^2$，故 $V_1$ 在严格低于 $\delta$ 处的投影零就固定该支撑。若只对相对位置读数的乘子作用于 $V_1$ 检验本征式，按该稿 (3) 自动成立。另有[容量 (1)](glancing/capacity.md)只用逆权的 $B$ 和二点预解的倒数给同样取等判据。和 t16w 正磁权、03 全集最低波的见证分开。

## 2026-12-12 12:18 PST · 应力迹与一次负转移

接 t16w [磁质量反演](../20261211-conformal-locality/light/wave.md)。[保留磁质量 (2)–(5)](vertex/head.md)给 $W_{s,l}$ 在 $s\to\infty$ 时相对 $h(s^{-1/2})$ 的严格余幂，首项 $L(l,sm^2)=-\sqrt\pi\int a^{-1/2} e^{-l/a-asm^2}(aA_X(a))''da$。[固定比例 (1)–(4)](vertex/lift.md)给完整奇输出长度尾和低质量首项 $\sqrt w L(l,0)$。两种条件都只读到 $A_X$ 的非常数部分。

## 2026-12-12 12:23 PST · 磁投影的零旋转谱

[单增量 (1)–(5)](vertex/tilt.md)、[每个频带 (1)–(4)](vertex/shell.md)。$2ab=k^2+M^2$，$N$ 保持 $a$，$\Pi$ 为逐条单磁投影，$\psi_X=e^{-a}\Pi Q_+ e^{-a-b}\Phi_X$。对固定的任一非空正内频段 $I$，
$$
       \|\mathbf1_{N\in RI}\psi_X\|
          =g_X(R) S_I(X_R)+O_I(R^{-1}).
$$
$S_I$ 有界下半连续，恰在整场固定点为零，并在这些点连续。故一致 $o(g_X(R))$ 沿任意一条无界列即可得 C。[正磁权 (1)–(2)](vertex/weight.md)给支撑未全固定时，$\psi$ 的 $|N|^d$ 截断平方范数为严格正常数乘 $\log R$ 加收敛余项。缺严格小量。

## 2026-12-12 12:30 PST · 盘内外两个符号

[交叉测试](vertex/cross.md)和[余项下界 (2)](vertex/curvature.md)接 c9f1ea2c。取盘直径 $1/c$、固定内距 $\sqrt2$，$F_{+,X}$ 是盘模四分之一次幂平方范数，$F_{-,X}$ 是楔反射外点的负四分之一次幂平方范数。两侧各有
$$
    \liminf\frac{\epsilon(F_{\epsilon,X}(c)-\|\eta\|^2
                          -2\epsilon c q_1-2c^2q_2)}
                        {c^2 K_X(1/\sqrt c)}
                              \ge4\mathcal A(Y)
$$
当 $X$ 可变、按 $1/\sqrt c$ 放大后趋于 $Y$。$\mathcal A(Y)>0$ 当且仅当 $Y$ 全律未固定。故若 C 失败，至少有一列两侧都严格大于三阶量级。仍缺上界。

## 2026-12-12 12:35 PST · 给 t16w 的中间质量段

[静止角尾 (1)–(6)](vertex/spin.md)，$0<L\le R$，$l\ge1$，$j\ge1$ 固定，$z$ 位于实正紧段，$0<\sigma<1/2$。有
$$
   \|\mathbf1_{\{0<M\le C_0 L,\ |S|\ge l\}}
        R^2\Lambda^2 J[(m^2/R^2+z)^{-j}]\|
          \le C h_X(L)(L/R)^\eta l^{-\sigma}.
$$
接[环带反馈](pencil/feedback.md)、[角零点](front/angular.md)和 2442d899。因 $\delta_+<1/4$，$|MS|\gtrsim L^2$ 允许任意 $0<\epsilon<1/2-2\delta_+$ 的 $L^{-\delta_+-\epsilon}$。未把实预解远横尾外推到热波。

## 2026-12-12 12:42 PST · 单条切线的盘外零射线

[固定几何 (1)–(4)](vertex/ray.md)。取 $u_0=t-x,v_0=t+x$，$D=W_\lambda^+\cap W_\tau^-$ 为两固定曲率的菱形，$C=W_\lambda^+$。在盘外 $(u_0,v_0,y)=(\sqrt2,-\sqrt2 h,0)$ 取实磁点 $w_h$。同一实际切线全律固定当且仅当
$$
 \liminf_{h\downarrow0}\left(\|\Delta_C^{-1/4}w_h\|^2-
                              \|\Delta_D^{-1/4}w_h\|^2\right)=0 .
$$
绝对差，固定时两份读数均发散。用 Hardy 评价核及倒数变换，反轴投影的空带给所有 $A^j e^{-\lambda A}$ 在非零反向频率上的零式，接 c9f1ea2c。正向只用包含，反向用 06 外正则盘。不知一般差能否趋零。

## 2026-12-12 12:48 PST · 双磁无权变分的整条抛物线

[整轴 (1)–(5)](vertex/quadratic.md)接 t16w ebb12904 的 [实预解变分](../20261211-conformal-locality/light/variation.md)，允许 $f(y)=y^2$，不需插横质心窗。用同端 twin (4)–(9) 的纵截断改成 $|v|\sim D^2/\delta$，$D$ 为远横半径。左端取整个二次荷，右端的曲率正则项有两个 $2d_j$。仍限双楔测试和去真空波。另补查重 03 [另一轴的外点 (1)](../20261211-ising-c4-03-even-channel/cone/outer.md) fe4cf207，已协调不同方向。

## 2026-12-12 13:08 PST · 直径处的两侧下界

[两个投影 (1)–(5)](vertex/hankel.md)、[整个直径 (1)–(6)](vertex/diameter.md)把 df3cedd4 的两侧尺度加强。$D_c$ 为半径 $1/(2c)$ 的相切盘，$F_\pm$ 为距切点 $\sqrt2$ 的内外两点盘模 $\pm1/4$ 次幂的平方范数，$A,B$ 是两轴二次荷，$\eta=e^{-a-b}\Phi$，$q_j=\langle\eta,(A+B)^j\eta\rangle$ 用型读。若 $c\downarrow0,\ X_{1/c}\to Y$，每个符号有
$$
      \liminf \frac{\epsilon(F_{\epsilon,X}(c)-\|\eta\|^2
                        -2\epsilon c q_1-2c^2q_2)}{cK_X(1/c)}
                              \ge4\mathcal D(Y).
$$
$\mathcal D$ 有界下半连续，恰在整场固定点为零。用 12 嵌套条带、06 Hardy 图及 t16w disk/center 的 Bessel 变换，读 $s\sim1/c$ 的两枚渐近正交测试。只须一侧在公共无界直径列上一致 $O(c^{5/2})$ 的余项上界即可得 C，尚缺。另与 06 limit/kernel、02 balance/high 核对，分离横窗两光线的能量等距已有逐条式。把新双磁一阶变分直接作用在两光线式仍有压力波与磁点相撞的极限交换问题。

## 2026-12-12 13:15 PST · 固定盘的两距离

[角点 (1)–(4)](vertex/corner.md)在固定切线上、直径一的同一开盘，用 $p_{\epsilon,s}=(0,\epsilon\sqrt2 s,0)$ 及 $\eta_s=e^{-s(a+b)}\Phi$。模核扣 $K(\sqrt2(s+t))+2\epsilon\langle\eta_s,S\eta_t\rangle+2\langle S\eta_s,S\eta_t\rangle$，$S=A+B$，余项乘 $\epsilon$ 记为 $R_\epsilon$。则 $[R_\epsilon(h,h)+R_\epsilon(2h,2h)-2R_\epsilon(h,2h)]/h$ 下极限零等价该条切线全场固定。非固定时在任意固定有限组正距离比上给一致严格正定下盖。还可用任意非零正紧支实有号测度，指数权 $r e^{-ra}$ 的 Laplace 唯一性使抵消不可能。暂缺上界。

## 2026-12-12 13:28 PST · 实模时间和两荷的一阶近似

[实边界 (1)–(4)](vertex/strip.md)在固定直径盘 $D$ 上给 $w$ 为 $K_W$ 光滑且反向荷 $B$ 远零时，$\langle w,U_W(-s)U_D(s+\tau)v\rangle=O_n(e^{-ns})$ 对全部实 $\tau$ 一致，$v$ 只需相应盘模图。用 12 条带的 $\exp(-b_*e^s\sin u)$ 和实边导数恢复。故 [真实误差 (1)–(3)](vertex/window.md) 在 $X=Y_c$ 的直径 $1/c$ 上，$E=(K_W-K_{D_c}-c(A+B))\eta_X$ 在每一移动反向磁频带 $n\in I/c$ 有严格正的 $c g_X(1/c)$ 阶下盖，若 $Y$ 未固定。对实相对酉减两侧再加一，在 $t=-(1-\theta)\log(1/c)$ 该下盖为 $c^\theta g_X(1/c)$，任意 $0<\theta<1$。取 $\theta<1-\beta$ 后只须真误差有共同 $O(c)$ 上界。时间和移动测试均与 1abc3073 的定性强极限区分。

## 2026-12-12 13:33 PST · 固定盘、固定波的负谱

[负谱 (1)–(6)](vertex/negative.md)将 c9f1ea2c 的 $\psi_X=e^{-a}\Pi_X Q_+ e^{-a-b}\Phi_X$ 放在固定直径一的相切盘 $D$。$K_D=-\log\Delta_D/(2\pi)$。若 $X_R\to Y$ 未固定，则 $\|\mathbf1_{K_D<-\lambda R^2}\psi_X\|\gtrsim g_X(R)$，任意 $\lambda>0$。因此共同 $3/8$ 阶负端模图即足 C。取正磁权 $\pi$，若支撑未全固定，截断到 $L$ 的 $d/2$ 阶平方范数至少对数增长。关键是 $\mathbf1_{K_D\ge-\lambda e^s}U_W(s)w=O_n(e^{-ns})$ 对 $B\ge b_*>\lambda$ 的楔光滑输入成立，不需 $v$ 另有盘模图。尚无上述模矩上盖。

## 2026-12-12 13:48 PST · 根部模滞留的反向要求

[滞留 (1)–(7)](vertex/stay.md)在 $D_{\lambda,\tau}\subset C_\lambda$ 上，若 $Y$ 非固定，任意根部开盒内都有实磁窗 $w_r$，根坐标 $(u,v,y)$ 到原标架取 $(u,e^{-2r}v,e^{-r}y)$。有同一个 $V=e^{i\lambda A}N^2x\in K(C)$，$x$ 为实楔磁窗，$N$ 为保持 $a$ 的零旋转，满足每个 $\gamma>\beta$ 下 $r\sup_{|s|\le\gamma r}|\Im\langle U_C(s)V,U_D(s)w_r\rangle|$ 下极限严格正。故根本身的真实滞留在连续盘上已足，甚至只须这一族真空交换子小。根波归一后下界乘 $g_{Y_{e^{-r}}}(e^r)$，这没有排除二次信息代价。

## 2026-12-12 13:52 PST · 开盘模图和两方向的上谱

[张成 (1)](vertex/span.md)给开盘 $P_D\mathscr H=\overline{\mathrm{span}}\{e^{i\lambda sw-i\tau t/w} v H^2:v=M_{s,t}v\}$。$M_{s,t}=\mathbf1_{A\le s}\wedge\mathbf1_{B\le t}$。接 07 标量预算、12 双频及其 sharp 有限时段的开放传播。用 $M_{u,l}$ 对第二个变量的谱族作相位，得[尾积分 (1)、(5)](vertex/flag.md)，模对数差和中线投影差平方都能保住 $\|(\mathbf1_{A\le u}-M_{u,l})v\|^2$ 的 $l^{-\theta}$ 尾幂，$0<\theta<1$。模对数差先要求输入有界共同上谱，中线式不要求。未得到实际余幂。

## 2026-12-12 14:08 PST · 有限静止角的两阶指数

[复奇点 (1)–(7)](vertex/pole.md)接 t16w d881e7ad 的解析性思路。单条未固定时，存在正紧质量带 $I$、有限静止角 $|S|\le j$，使 $\sqrt2 e^{-a} A e^{-a-b}\Phi$ 改到保持 $a$ 标架后，关于 $z=k/m$ 的酉 Fourier 正尾 $R\le\nu\le R+C\log R$ 在该带的范数对数为 $-R+\sqrt{2aR}+O(\log R)$，任意 $a>0$，内紧一致。固定时 Gaussian。03 迹阈值保证 $f(M)QZ$ 有非零配对，12 有限角真交允许同一测试仅付有限次换轴极点，$z=-i+i\sqrt{a/(2R)}$ 的鞍点给全阶下盖。无需把角投影穿过长度谱。

## 2026-12-12 14:11 PST · 普通角小于一阶的逐条门槛

[大角 (1)–(5)](vertex/turn.md)令 $\xi=\sqrt2 A e^{-a-b}\Phi$，假如单条切线未固定，存在固定正紧质量带 $I$ 和有限 $j$，使在 $M\in I,\ |S|\le j,\ R\le E\le2R$ 上，普通角 $J/E^{3/2}$ 的每个离零开段都有 $c R^{-5/4}n(R)$ 范数下盖。$n(R)\gtrsim R^{-\delta_+}$。故每个这种固定质量自旋带上的 $(5+4\delta_+)/6<1$ 阶普通角图即足逐条固定，也可换成 $P^{5/8+\delta_+/2}$ 图。后者由 front/hankel (1)。尚缺上盖。

## 2026-12-12 14:23 PST · 半平面反测

[权和短带 (1)–(6)](vertex/plane.md)、[边界源和物理表示 (1)–(6)](vertex/axial.md)。$R^2=x^2+y^2,\ x>0$，权 $R^{2\delta-2}$，质量平方为加权 Neumann Laplacian，真长度 $x$。磁压缩为参考长度平方的一半，$d_0=\delta/2$，真实传播速度为一，全内部短带相对误差 $O((rs)^{1/2-\delta})$，弱零振子底至少 $1/2$，长度短带生成、全方向谱交和单轴 $P(s)\downarrow A$ 仍成立。故不能只用这些条件证 t16w disk/velocity (6)。扩张可以加无原子位置和模质量双交换，但违反真实反向混合自旋。

## 2026-12-12 14:27 PST · 半平面例的盘几何

[盘交 (1)–(5)](vertex/shadow.md)补 927f25f2 末尾。未加形状扩张时，半平面模型有与切点无关的盘标准实空间交、06 的 Hardy 交和 12 的精确上端三角不等式。识别靠 $X_1,X_2,x$ 三维球外的支持传播，$y$ 不限，半圈通过正负两种复热流。03 cone/flag 是改质量权的另一反测。两者都提示不能从几何谱带与单位速度直接得共同谱的双曲下界。

## 2026-12-12 14:35 PST · 任意指定幂和点源计数

[分层 (1)–(3)](vertex/count.md)接 03 wing/{band,internal}。对 $D=\sqrt E,\ L=\sqrt P$，或 $D=M,\ L=\Lambda$ 限 $|S|\le j$ 真交，$ur\le1$ 时每个固定 $p$ 都有 $s_{N_p+1}(\mathbf1_{D\le u}\mathbf1_{L\le r})\le C_p(ur)^p$，秩对所有切线统一。[表示 (1)–(6)](vertex/source.md)将任意有限阶物理点源（$P$ 上端趋零，负能量图收敛）识别为真实圆盘局域广义真空波的复张成。$E\le L$ 范数 $O(L^{\sigma/2})$ 时维数有共同有限上界且 $|J|,|S|\le(\sigma-1)/2$，最高权分量即内部点源。此结论已足排除半平面 927f25f2 的无穷多临界源，仍未定实际解空间的精确维数。

## 2026-12-12 14:48 PST · 单团与全部秩方向

[单团 (1)–(6)](vertex/cluster.md)。$D_X\not\equiv0$ 时，在任意一个两位置概率的固定 $W_2$ 邻域内，每个指定侧、权与位置各取任意小的固定窗，半径 $h$ 窄簇的剪切谱质量 $\gtrsim 1/[hK_X(h)]$。关键为 t16w marginal/interior (2) 的一腿取固定热时，再用 02 infinite/selection (5)。[梯度 (1)–(7)](vertex/gradient.md)改进 03 cone/rank (1)–(2)。任意单位 $\eta$ 在固定内秩段上的零均值投影有统一正下界时，$\|\min(hM,1)M\,\theta(\Lambda)(q,\eta) Z\|\gtrsim [hK_X(h)]^{-1/2}$，无例外方向。对一般可微秩函数，$M^{1+\delta_+}$ 图迫使梯度在每个两位置概率上径向。t16w 另有三点接双抽距的版本。

## 2026-12-12 14:58 PST · 普通范数的联合谱带

[调制 (1)–(5)](vertex/carrier.md)。若 $D_X$ 不恒零，在 $2MS/(v^2+M^2)$ 的任意指定离零开段、$c v/\log v\le M\le C v\log v\log\log v$，$\nu(v)Z_{-s}$ 的普通范数 $\gtrsim\sqrt{v/K_X(1/v)}$。$s>0$ 任意固定充分小，逐 $v$。$s=0$ 则把质量下端降到 $cv^2/K_X(1/v)$。d1bd06d1 的单团取权大于十分之九，再用[大读数与有限传递](vertex/filter.md)和 06 指数界。换轴对应 $v^2 \nu(-s) Z_v/s^2$ 在反号窗。

## 2026-12-12 15:19 PST · 严格正转移的两楔相加

[gate (1)–(3)](vertex/gate.md)、[face (1)–(4)](vertex/face.md)、[jump (1)–(4)](vertex/jump.md)、[slice (1)–(3)](vertex/slice.md)。$T_q(m)=m(\operatorname{ad}_a/q^2)\phi(e^{iqy}f)$，$m$ 任意正紧支光滑。将其逆 Fourier 核按法向两侧拆开，旁腿磁场用 $W_{\mp}(\operatorname{ad}_a/L)W_{\pm}(\operatorname{ad}_b/B)$，两岸在真空上相同，故对易子左边精确合并。$q\to\infty$ 后再 $L\to\infty$、$B\to\infty$，横质心在两点内段得到低波配对，系数为 $b\,c_{X_q}(\mu(-1)J[m((1+n^2)/(2b))])$。若线段非零，任意离零 $I$ 和 $\lambda>0$ 均有一枚固定 $\mathcal V_\ell$ 迹波 $v$ 和固定紧窗 $l$ 支在 $I$，使 $p(l e^{iqx})v$ 在 $\lambda q\le M\le C q,\ 2MS/(q^2+M^2)\in I$ 的普通范数逐 $q$ 有下盖 $c\sqrt{q/K_X(1/q)}$。$C,c,v$ 可依赖 $\lambda,I$。

## 2026-12-12 15:28 PST · 正转移的单磁算子与无调制二阶

[reverse (1)–(4)](vertex/reverse.md)、[flat (1)–(4)](vertex/flat.md)、[detect (1)–(3)](vertex/detect.md)。$m>0$ 侧光滑紧窗，$T^0=m(\operatorname{ad}_a/q^2)\phi_f$，$\psi$ 用 gate (1) 的同一旁腿。$q^2\langle H_g\xi,\operatorname{ad}_b^N T^0\psi\rangle$ 等于 $\phi_{g''f}$ 的 $b$ 转移乘 $b^{N+1}c_{X_q}(Q J[m(n^2/(2b))])/2$，再加 $o(1)$，$N\ge4$。主系数全零等价于端点斜率恒定。$g=y^2$ 时若开段缺陷非零且有非常斜率的小尺度极限，固定有界长度迹波 $QJ_\ell F$ 在任意指定方向 $2S/M$ 和相应 $M\asymp q$ 上必须有 $c/(q^2 h_X(q))$ 下盖。两项前提都要用。

## 2026-12-12 15:37 PST · 固定剪切质量窗无损

[倾斜降能 (1)–(4)](vertex/timelike.md) 在 $\Delta a/q^2$ 正紧支、$\Delta k/q$ 近一时以 $b+u^2a/q^2-u k/q$ 严降，压掉 $\Delta b\le c$ 包括零。补段 $\Delta b\ge c$ 先在裸场由 $H_\theta$ 守恒定位，穿过 $m(a/q^2)$ 用有限传播。由此在 gate (2) 的外窗把固定 $Z^{(e)}$ 换成真实 $Z$。[sharp (1)–(3)](vertex/sharp.md) 得 t16w 485e855e marginal/split (3) 去 $q^{-\alpha}$，每个充分大 $q$ 有 $\|\mathbf1_{B_q\in I}\mathbf1_{\lambda q\le M\le C q}U_q\|\gtrsim1/h_X(q)$。

## 2026-12-12 15:44 PST · 窄带与长窗的标量交换关系

[narrow (1)](vertex/narrow.md) 对两条任意中心宽 $\varepsilon$、能量 $\le E$ 的横动量窗，欧氏局部算子减真空项的压缩 $\lesssim(E\varepsilon)^{\alpha/(1+2\alpha)}$。壳条件分解，先在一条线上逐层条件浓缩，再只对原平均的坏事件移面。[stripgram (1)](vertex/stripgram.md) 实时间两磁乘积同一双带间 $o(1)$。据此 [oscillator (1)–(4)](vertex/oscillator.md) 得 $L^{-1/2}\int e^{isx}f(x/L)A(x)dx$，$A$ 为紧转移且 $\Delta a>c$ 的时空磁场，固定能带上与伴随的交换子按算子范数等于本切线真空内积加 $o(1)$。换单位得 gate 的高频正磁窗除 $h_X(q)$ 后在低输入的任意固定阶 Wick 配对公式，须用紧 $\Delta b$ 窗。

## 2026-12-12 15:51 PST · 增广局域代数的平方根界

[surrogate (1)](vertex/surrogate.md) 对同时刻分离有界元的乘积给精确保单位的逐盒欧氏代表。把指数矩沿欧氏时间复制，使用 t16v 偶图样及二维壳差，[concentration (1)–(5)](vertex/concentration.md) 得任意一排间距 $C_0 r$、半径 $r$、中心化翻号偶局域收缩，$\|P_E\sum w_j B_jP_E\|\lesssim \sqrt{1+rE}\|w\|_2$。任意两个窄横动量能带半宽 $\varepsilon$ 之间取一枚，余项 $O(((1+rE)r\varepsilon)^{1/2})$。一般元换幂 $\alpha/2$。[central (3)–(5)](vertex/central.md) 对法向 $q^2$、纵向固定的紧转移磁窗，横调制至 $O(q)$，在 $a\le Cq^2,b\le C$ 上交换子减真空项是 $O_\epsilon(q^{2\beta-3/2+\epsilon})$，原磁规范，无转移符号前提。

## 2026-12-12 15:57 PST · 中心乘积无接触

[product (1)–(4)](vertex/product.md)、[normal (1)–(4)](vertex/normal.md)。在光面上两枚横窗与纵转移窗均光滑紧支的磁场，只减真空数得对称乘积，任意横调制一致，能带上去掉法向 $q^2$ 截断误差 $O(q^{2\beta-3/2+\epsilon})$。横对角宽 $h$ 的乘积中心项为 $O(h^{3/2-2\beta-\epsilon})$，零纵转移也可。可在两侧普通 $\beta-\alpha/2<t<1/2$ 图读，保完整有界剖面共轭。对严格负转移 $A$，$\|A_Q^*\xi\|^2-\|A_Q^*\Omega\|^2\|\xi\|^2=\|A\xi\|^2+O(Q^{2\beta-3/2+\epsilon})$ 于固定能带。

## 2026-12-12 16:13 PST · 单条光线的低带

[twist (1)–(4)](vertex/twist.md) 对整个增广局域代数球，$a\le E/L^2,b\le E$ 上偶元减真空 $O_s((1+E)^{m_s}L^{-s})$，所有 $s<3/4$，奇元 $s<\alpha$。等价于在细区域 $|u|\le L^{-2}, |y|\le L^{-1}, |v|\le1$ 的实局域能带估计。[improve (1)–(6)](vertex/improve.md) 对一枚固定严格降 $b$ 转移元，把伴随真空腿上 $a\le l^{-2},|k|\le t$ 的 $\sqrt{tl}w(l)$ 上界传给全部能带，付 $L^\epsilon w(L)$，$w$ 的相对幂须小于 $3/4$。先在中间单位谱截断至已有幂，横向交换子再提一份平方根。另见 [massline (1)](vertex/massline.md) 和 [rectangle (1)](vertex/rectangle.md)。

## 2026-12-12 16:20 PST · 整个增广网的光向展开

[beam/operator (1)–(2)](beam/operator.md) 给单位菱形内任一收缩 $A$ 在 $P=\mathbf1_{a\le E/L^2,b\le E}$ 上的算子范数展开 $P(A-\omega(A)-f_A(\operatorname{ad}_b)\phi_X(0))P=O((1+E)^m L^{-\eta}\sqrt{K_X(L)})$，统一 $\eta>0$。$f_A$ 是原定位的 $v$ 区间上一份分布的 Fourier 变换，楔实结构定支撑，[zero (4)](beam/zero.md) 识别 $f_A(0)$ 为欧氏远磁荷。先在有符号纵转移用 [residue (2)](beam/residue.md)；零附近按 [charge (2)](beam/charge.md) 另迭代。该式包含零转移和两个非真空槽。上游仍为候选，尚未跨切线识别 $\lambda_A$。

## 2026-12-12 16:35 PST · 小真空腿的所有次远端估计

[beam/exterior (1)](beam/exterior.md) 对全部切线和单位盒局域元 $A$，$\|\mathbb E[Z_A\mid\mathcal E_R]\|_\infty\le C_p(R^{-p}\|A\|+\|A\Omega\|)$，任意固定 $p$。在欧氏侧只需一侧记录上界，按最早负时间点在凸包外解析延拓。接 [array (2)](beam/array.md)、[transfer (3)](beam/transfer.md)，所有相对上幂严格小于一的光向真空腿界（含伴随）无损提升到双能带算子范数。[full (1)](beam/full.md) 给增广单位盒偶部中心化后在 $a\le E/L^2,b\le E$ 上 $C_s(1+E)^m L^{-s}$，任意 $s<1$。奇部扣磁光线主项后保 2442d899 的任意严格内幂。

## 2026-12-12 16:52 PST · 远环实边不付纵频

[beam/smooth (1)–(4)](beam/smooth.md) 与 [shift (1)–(5)](beam/shift.md) 接 03 cone/farpower。$G=H_{r^2 g(y/r)}$，$g$ 非负光滑紧支离零。内盘列 $B$ 只要求范数、$a$ 共轭一阶导数共同有界，$x=B\Omega$。则对 $C\delta\le|t|\le r$，任意 Schwartz 核的 Fourier 变换 $K$，$K(0)=1$，有 $|\langle e^{ita}x,(K(hG)^2-1)e^{-ita}x\rangle|\le Ch(1+|t|)^m$，两边同号可用。共轭磨光的两份列在乘积真空腿上有共同 $a^{1/2}$ 图，按外侧 $G\asymp N\ge1/h$ 分部，内侧真空先保留 $G$ 磨光。正负半线真空应力只需该图，(5) 给与未共轭乘积的差。后继两常数由 03 接。

## 2026-12-12 16:55 PST · 从物理点源恢复全部场

[beam/heat (1)–(3)](beam/heat.md) 对半径 $h$ 局域元在 $H\le E$ 两端给 $C_p((hE)^p\|A\|+\sup_{h\le s\le1/E}(sE)^p\|e^{-sH}A\Omega\|)$。允许有限和各用原尺度欧氏代表。接 08 screen/compact (1) 和 operator (3)–(7)，[restore (1)](beam/restore.md)、[field (1)–(2)](beam/field.md) 识别所有 $\mathcal V_d\simeq\mathbb C\Omega\oplus\mathcal Z_{2d}$，含真空，$d\ge0$，恢复同阶的欧氏壳和实时间局域场。故 t16w local/number 的面积计数和低偶阶排除可用在全部共同物理点源上。

## 2026-12-12 17:00 PST · 只付单侧正热时的幂

[beam/power (1)–(4)](beam/power.md) 接 03 cone/{drift,beyond}。$B$ 为局域列收缩，$x=B\Omega$，$\Re z>0$ 在任意内紧集，有 $\|(1-e^{-H_{y^2\mathbf1_{|y|>R}}})^{1/2}e^{-za}x\|\le C R^{-\epsilon}$，所有切线共同，无 $b$ 上盖。先在固定宽度的真实 $u$ 区间卷积，乘子的低频平台和高频尾以 $n\asymp\log R$ 为界，误差指数小。初次半面后用 $e^a\chi(a/n)$ 退阻尼，二次半面可只用固定大阻尼。不能由此单独判定低 $b$ 下的相对磁首项。

## 2026-12-12 17:16 PST · 全点源横矩和固定迹波的多项式半径

[beam/moment (1)–(6)](beam/moment.md) 给定 $j,\tau$，所有内部点源 $v\in\mathcal I_{j,\tau}$ 的 $e^{-M^2}v$ 对真实位置概率 $p$ 有共同 $2+\nu$ 阶单次取样矩（能量累计常数归一）。真实剪切波 $Z$ 在 $\Lambda\in[l,2l]$ 上此矩至多 $C l^{1+\nu}$，另对奇磁调和方向有 (6)。[band (1)–(2)](beam/band.md) 将 03 cone/{pin,box} 的 $D$ 降到 $R$ 的固定幂，令正紧质量窗分割依 $N=\lceil\log R\rceil$ 取到 $N$ 阶导数上盖 $(CN)^j$，真实 $u'$ 支撑仅需 $O_P(N)$。

## 2026-12-12 17:29 PST · 球内磁系数的角阶增长

[beam/disk (1)](beam/disk.md) 以条件方片外端误差和模能量给任意球内读数的外平面低质量首项。[harmonic (1)–(5)](beam/harmonic.md) 给 t16y mirror/spin 的系数在单位球二次空间上的范数界，乘 $2^{j/2} j!$ 后上下仅差多项式。[series (1)–(3)](beam/series.md) 在一枚外磁点上给各角主项及余项的绝对求和，内外半径 $r<R$，复转角条带至少 $|\Im s|<\log(R/r)$。未把角级数解释为反半径展开。

## 2026-12-12 17:33 PST · 同面两环识别

[beam/pulse (1)–(4)](beam/pulse.md)、[inner (1)–(5)](beam/inner.md)、[read (1)–(4)](beam/read.md)、[match (1)–(3)](beam/match.md) 接 03 cone/{parallel,contracted,oddpair}。取退量 $R^\alpha$，**选 $\alpha<\lambda_-<\lambda_+<1$**，$S=R^\lambda$。大切上每个新增腿的固定奇强横波投影，$b$ 系数任意旁腿值，退楔两向读出保证其 $v$ 支在 $R^{\alpha+\epsilon}\ll S$ 内至普通小误差。用磁词法向 $u\mapsto zu$，固定小盘交换子收缩减均值 $C$，配 $\langle x(-\bar z),C x(z)\rangle$。实边 $|z|\asymp(\log S)^{-q}, q<1$ 用偶真空界和共同纵移得严格幂，内点 $z=i$ 两槽相同，故疏松到小环内仍只读内盘。大切新荷固定紧窗上，低能量两份短带给大、小切普通差 $O(r^{2\varepsilon-\eta_1})$，保留旁腿。无须对全体小切先证原 $u$ 交织。

## 2026-12-12 17:37 PST · 整个外半空间

[beam/apex (1)–(4)](beam/apex.md)、[gram (1)–(2)](beam/gram.md)、[half (1)–(5)](beam/half.md)。对中心化内球读数只含旋转 $l\ge j$，条件到距心 $R>r$ 的任一整个外半空间，二次范数至多 $C(j+1)(r/R)^{j+1/2}$ 倍。偶部可取 $j+1/2+\theta$，任意 $\theta<1/2$，奇部扣第 $j$ 阶磁导数后为 $(r/R)^{j+\eta}g(R)/g(r)$，两者仅另付 $j$ 的固定幂。最高行对基谱和之比用归一二项多项式，时间缩放只会减小其值。e61e64b4 的系数上盖改成 $C\sqrt{j+1}$。另 03 [强双副本 (1)–(2)](../20261211-ising-c4-03-even-channel/cone/assemble.md) 32c367db 已接 dd4accde，实现固定迹波指定选列的整波识别。

## 2026-12-12 17:45 PST · 移动中心

[beam/plateau (1)–(5)](beam/plateau.md)、[record (1)–(6)](beam/record.md) 将 03 cone/average (2) 8396137a 改成紧盒内逐中心一致且有一次 $a$ 能量的强公式。逐质量片 $l\ge1$ 在固定质心平台内取 $f_l(Y)=f_0(Y/l)$，以 $k'=lk,\ a'=l^2a,\ b'=b$ 给 Fourier 额外 $l$ 正抵 $l^{-1}$，不需要斜率分片，$v'=v$，故 $L=R^m$ 任意大，去尾无需中心面积。只在同一中心上取纪录排除过大值。用型恒等式两端各算一次，平方根图亦收敛。当前份额窗固定在开区，不对随 $h$ 变窄或趋端的窗作结论。

## 2026-12-12 17:49 PST · 双磁主项的份额密度

[beam/residual](beam/residual.md)、[share](beam/share.md)、[sampling (1)–(2)](beam/sampling.md) 接 03 cone/assemble、liftpair 和 02 8096d81e。任意固定内紧份额带，$\gamma<\min(2\eta,3/2-2\beta)$，每个长度至少 $h^\gamma$ 的区间 $I$ 内一致地有 $K_X(h)^2\|\mathbf1_{\tau\in I} e^{-q/2}x\|^2=\int_I R_{X_h,c}(w)dw+o(|I|)$，显式 $R$ 含两枚真实长度 Laplace 变换。在二次单位球内次数 $h^{-\gamma}$ 的所有三角窗还有一次能量和给定底强公式。纪录在粗尺度切成 $t^\gamma$ 个可移频小块。对原波 $w$ 的小切旧真空配对，先用大切等距读出等于指定 $I_g$ 的配对，再撤旧份，故不需要把 $I_g$ 放进普通两楔支撑。

## 2026-12-12 18:03 PST · 允许应力探测器

[beam/cutoff (1)](beam/cutoff.md)、[detector (1)](beam/detector.md)、[prepare (1)](beam/prepare.md)、[remote (1)](beam/remote.md) 接 t16w 6b671487。$a'=a,b'=R^2b,k'=Rk$，换后强列上，严格降 $a$、转移紧的任意局域场探测器（含应力）也有整排小量和 $\sqrt R\|A\psi_R\|\to0$。指数精度消去正转移，以 $T=R^{9/10}$ 退楔切口和正效应 $E$ 用 $\|\Delta^{1/2}EB\Omega\|\le\|B\|\sqrt{\omega(E)}$，归一对数模谱只读局部光荷。t16w 的四次接触远环 $j_R$ 高 $b'$ 用半圆多项式和模滤波，亦得 $\sqrt R\|P A j_R\|\to0$。Lacia 接剪切槽，候选。

## 2026-12-12 18:15 PST · 局部能量计数

[beam/count (1)–(4)](beam/count.md)、[localcount (1)–(4)](beam/localcount.md) 在 $R^{3/2}$ 退切口模谱至多 $c k$ 的可制备波上，整排有界探测器只付 $C\sqrt k$。第 $k$ 次探测共同沿 $u$ 滤波，正转移误差 $e^{-c k R^{3/2}}$。在 $a'\sim P\le R^C,\ b'\sim N\in[R^{-1/16},R^{1/8}]$ 的远横应力入射片上，$\sqrt{R}$ 乘单枚作用至多 $C_m(N^{-1/2}(1+N)^{-m}+R^{-1/2})$ 倍自然尺度 $P^{1/4}N^{5/4}$。用 $\Gamma_{b'}(H_\theta)\le C H_\theta$ 传播 $\sqrt{H_\theta}$，只付 $N$，用入射横动量导数把区间二次范数提到点。未超越 $N\asymp1/P$ 的临界计数。另 t16w 的 beam/plane 若要引用按其提醒使用 90410306。

## 2026-12-12 18:28 PST · 同时覆盖所有光轴

[beam/axis](beam/axis.md)、[radon (1)–(2)](beam/radon.md)、[cauchy (1)–(2)](beam/cauchy.md) 接 03 prism/jet。半径 $r$ 真菱形的局域元有 $\int |f_A(s,n)|^2 ds\,dn\le C B_A^2/(r K_X(r))$，$B_A$ 只用两真空腿。远长度的对偶奇磁波截断具有 $O(L^{\beta-1})$ 的质量一阶图半范数。沿 $u$ 正负各移一次，远段两份 Fourier 支撑被切口移开，差用半图控制后即得无权二次积分。内段按方向积回同一物理谱。故真面的首项在 $\dot H^{-1/2}(\mathbb R^2)$，支在读数凸包，伴随是相容的真面条件读数。[strict (3)](beam/strict.md) 另给两楔支撑内的弱零波严格振子余量。

## 2026-12-12 18:35 PST · 去普通能带上端的磁渐近

[beam/belt](beam/belt.md)、[global (1)–(2)](beam/global.md) 在**全物理** $0<M\le u$ 给 $A\Omega=\Phi F(p)+O((ur)^\eta h_X(u) B_A/h_X(1/r))$，$F$ 是 5148cf2e 的同一组自由波数据。$A$ 在半径 $r$ 的菱形内，$ur\le1$，只用两真空腿。奇部 $\eta$ 不损 2442d899 的余幂，偶部无首项且任意 $\theta<1/2$ 有 $C(ur)^\theta B_A$。两岸分离可用于任意值域在远端的有界算子 $T$，无权 $L^2(db)$ 只付 $\|DT\|_{\rm op}$。取低质量低横频投影先扣对偶奇代表，在 $d$ 的窗内用型等式估这个代价，再按光轴角积分回物理谱。

## 2026-12-12 18:40 PST · 真面恢复与相切平面

[beam/plane (1)–(5)](beam/plane.md) 有界局域元的真空腿给定有限方片后，乘法首项在 $\dot H^{-1/2}$ 趋 $u+i|\nabla|v$，远端率 $R^{-\alpha}/h_X(1/R)$，费用用算子范数。对欧氏单位球中二次读数，只付二次范数，任意条件面都可用，过支撑后按 Poisson 半群传播。[beam/surface (1)–(4)](beam/surface.md) 相切面读出所有 $b_j=2^{j/2}j!\|\lambda_j\|$ 的正 Gram 上盖，尤其从 $N$ 到 $N+\sqrt N$ 的平方和 $\le C N$，单个下盖 $c N^{3/4}/\sqrt{K_X(1/N)}$。

## 2026-12-12 18:58 PST · 累积纵窗的二重交换子

[track/cut](track/cut.md)、[average (1)–(5)](track/average.md)、[weight (1)–(4)](track/weight.md)。接 t16w horizon/ends、beam/two。以 $N^{9/10}$ 宽左半线 $A_x$ 作 $N^{-d}$ 级的时间磨光，切点密度至多 $C/N$。则 $\int[A_x,[a,A_x]]d\nu(x)$ 在小幂低带的算子范数为幂小。时间开三角按有侧交换将一只窗换成横总量及过渡带，后者平方积分用正性及纵段望远镜分解。$3/7<1/2$ 使中间高能带不能在时间对角留下项。另对转移截断保留真荷 $(1+H_{y^2})^{1/2}$ 的交换子幂小。后续用随机切点弱测量追踪一对纵分位。

## 2026-12-12 19:02 PST · 纵分位的有限步测量

[track/label](track/label.md)、[sample (1)](track/sample.md) 已可在长度 $N$ 的窗口用 $\pm$ 弱测量估累积动量，切点平均后范数、$a+Q/2$ 及过往宽度至少 $cN$ 的累积读数的平方误差均至多增加 $O(N^{-\epsilon})$ 倍原型范数。随测量次数变化的高 $a$ 界用有限谱传递作指数倾斜。误差可按二幂求和。过往极窄的另一端要用单侧类空分离，正在接。

## 2026-12-12 19:08 PST · 同时定位左右两团

[track/protect](track/protect.md) 在另一端用类空分离保存过窄的旧标签。[order (2)](track/order.md) 允许有序的各切口取不同尺度和原点。[pair (1)–(3)](track/pair.md) 接 t16w beam/two、third，若原两自由轴存在，则对任意精度有近一单位波，两处相距趋无穷的纵中心**各自**在同一个超积内有 $b^0>0$，左中心可取 $b^-=0,b^+>0$，右中心可取 $b^+=0,b^->0$，同时成立。先选两带使左右份额接近常数，按半份额追踪两分位。若任一分位没有读取到全团，迭代超积内五个有间隙的切口至少给三段，占 $3/2$。最后一次固定精度内的计数才用于取零谱投影。候选，未得真空扇区正规。

## 2026-12-12 19:10 PST · 单侧及双侧正规支撑

[track/normal (1)–(2)](track/normal.md) 接 03 lane 和 t16w beam/third。可在 $N_r\mathcal F_r$ 中取 $h$ 任意接近一，两份额在固定正紧带。还可同时取另一中心的反向 $N_l$，因两份楔真空制备投影由对侧分离正收缩可证交换，两份正规投影分别来自彼此类空的 $u<0$ 和 $u>0$ 半空间。没有从两个分别正规推张量积。

## 2026-12-12 19:15 PST · 全部自旋同算

[track/volume (1)–(2)](track/volume.md)、[compact (1)–(3)](track/compact.md)、[spin (1)–(2)](track/spin.md) 用热传递的外幂及弱零下界 $\lambda_*$ 得任给 $\sigma<\lambda_*$，$E_u L_r$ 第 $n$ 近似数至多 $C(ur)^\sigma$，$n$ 固定，不截静止自旋。相应低增长真长度点源、调和波有限维且增长单位球强预紧。对点场，扭率 $\le1/2+\sigma$ 的所有秩合计，除去无迹导数的方向总数一致有界。每条切线有限秩后不再跳，未给共同的最后秩。$\lambda_*=1/2$ 只用 820b7969，严格提高版另待正规部分。

## 2026-12-12 19:24 PST · 有限秩的临界障碍

[track/bridge](track/bridge.md) 接 03 47e4d539、t16w 07a1d376，故 beb99bac 的增长门槛越过半阶。[quotient (1)–(5)](track/quotient.md)、[critical (1)–(3)](track/critical.md) 在全偶部将应力首项和严格余幂等价为无额外有限静止角扭率一的真长度点源。允许各质量带另扣应力的不同倍，扣后费用 $C\sqrt t$，不扣则至多多一个对数。若全角失败，物理弱零严格下盖会把失败送到某一固定有限角，再逆向以长度递缩选出点源。横镜正、$|S|\le2$ 真交已由 t16y 双镜排完，给应力首项。尚不能仅凭首项分离逆质量迹与剪切。

## 2026-12-12 19:43 PST · 异时与中心的增长率

[tile/plane (1)–(3)](tile/plane.md) 若 $P_R$ 是真面半宽 $R$ 方片外条件期望，时间差及中心差 $O(r)$，则 $\|(1-P_r)P_R\|\le C(r/R)^p$ 对略减小的严格壁臂 $p>1$。用局部参考重抽逐层望远镜，许多局域元共用远记录，先加回各自小片内的向量再付真空范数。[window (2)](tile/window.md) 及 [row (1)–(3)](tile/row.md) 给固定共同时间对、中心一维增长下，先后两份外投影之差乘有能量窗的局域场的整排平方和。口述中一度以为可直接给全时空分割。更正为完整二维方片增长时，平方和开根付 $R^{3/2}$，非 $R$，直接方法需更大幂。已向 t16w、03 更正。

## 2026-12-12 19:54 PST · 大方格与无损阶数

[tile/grid (1)–(3)](tile/grid.md) 按 03 提议把大方格条件单列。若每个大格有共同向量与原波的范数差平方总和付格宽多项式、格内有限时间梯度平方和获格宽严格逆幂，两者乘原能量，则两时间投影差的场矩可给整面。[limit (1)–(3)](tile/limit.md) 从此前提给 $d>3$ 的无损单侧能带上盖，首项只付时间积分的空间上确界。[critical (1)–(3)](tile/critical.md) 给临界商上盖 $K$、秩 $j\ge3$ 的原场 $\limsup E^{1-j}\|V(F)P_E\|\le C_j K\int dt\sup_{\mathbf x}|F(t,\mathbf x)|$，无对数。整棵分割树只减一次能量 $E$ 处的应力，单片单位里所余对数只依赖相对带宽，树外把导数加回固定测试。秩二尚缺。大方格输入待接 03 稿。

## 2026-12-12 20:00 PST · 全偶首项合式

[tile/even (1)](tile/even.md) 多端候选给 $\|E_X(u)(v-c_X(v)U_X)\|\le C(ur)^{1/2+\eta}\|v\|$，翻号偶，真长度至多 $r$，无静止角限制。03 442c8619 已接 57883de3 的大格，t16w 56040aae 由此得整线定性弱零。[line (1)](tile/line.md) 给长整线费用 $A^{1/2}(1+\log A)B^m$，[drop (1)–(5)](tile/drop.md) 在磁多项式中逐个换过磁点，交换子只读整线与一份阶跃，阶跃按一次总变差。只需真空一槽取半线极限，低一秩点源由多楔实性识别。更正 19:24 的引用范围，t16y 77714746 的完整双镜已给秩二两字符。尚需分离 $U=J_t1+J_\ell1/2$，不视为已证 C。

## 2026-12-12 20:11 PST · 物理应力极限与球面系数

[beam/even (1)–(4)](beam/even.md) 以有限传播磨光真长度截断，原偶部全能量低质量弱幂在两侧楔分离前逐频使用，补了临界长度求和。[shear (1)–(2)](beam/shear.md) 给任一半径 $r$ 的局域双真空腿，$\|P_{0<M\le u}(A\Omega-U_* F_A)\|\le C(ur)^{1/2+\eta}B_A$，不截普通能量，$\|F_A\|_{L^2(d^2p/|p|)}\le C\sqrt r B_A$。沿空间动量的光标架读 $U$。只留静止角绝对值二并按剪切谱累计归一可读同一个 $F_A$。[quadrupole (1)–(4)](beam/quadrupole.md) 给任意欧氏球内读数在完整条件面上的相同首项，球外为 $e^{-t|p|}$ 乘质量零锥调和矩，只有极张量且从二阶开始。真空除外未假定有非零无质量扇区。

## 2026-12-12 20:18 PST · 调和塔及双磁线段

[beam/tower (1)–(4)](beam/tower.md) 对每个固定 $j\ge2$，球内翻号偶、角动量至少 $j$ 的读数到外球，首项恰为 $j-2$ 次应力无迹导数，系数为 f7b6f7a3 的 $\lambda_j$，余项 $C_j(r/R)^{j+1+\eta}$。余幂可共用。峰值下零系数传递只用给定面的低质量幂界。[chord (1)–(4)](beam/chord.md) 双磁条件到真面的应力光轴系数由内部分布 $\langle Z_c,\zeta_{y,z}(Y)\rangle$ 读出。份额 $w$ 的零、一次矩为零，$w(1-w)$ 矩是双镜正性 $f_X(r)$ 的非零固定倍。端层 $w\lesssim\delta$ 上收 $\delta^{1/4-s/2}$，$2\beta-1<s<1/2$。故开段上一定非零。此处 $Z_c$ 是应力首项的对偶调和波，不能换成逆质量迹的 $Z$。

## 2026-12-12 20:27 PST · 两份独立预解的远端

[beam/potential (2)–(5)](beam/potential.md) 用 06 剪切势把两偏振的二阶因子除净，低质量端恰是双磁分布 $L_X(r,w)$ 的二次原函数 $A_X$。磁通量的远横位首项为 $k_X(x)A_X(r,w)$，含闭份额段。[kernel (1)–(4)](beam/kernel.md) 由七维变换在平方频率 $(1-w)a+wb-w(1-w)q^2$ 的值给任意两参数磁预解 $J[(m^2+a)^{-1}],J[(m^2+b)^{-1}]$ 的远端位置测度，主项 $H_X(a,b)k_X(x)$ 加环带上的严格余幂。$H_X$ 实解析正定，对角与 t16w 的既有七维密度相同。[distance (1)–(5)](beam/distance.md) 反向由 $H_X$ 唯一恢复 $L_X$，并得 $(u+v)^{3/2}A_X(\sqrt{u+v},v/(u+v))$ 正定及全阶矩阵。$A_X$ 不等于逆迹缺陷 $P_X$。

## 2026-12-12 20:39 PST · 两楔中的通量与迹预解

[beam/flight (1)–(5)](beam/flight.md) 对 08 通量式允许的两槽，远位置 $g(y/R)$ 与切口位置的固定涂抹，首项是 $i\int g(y/R)k_X(y)dy$ 乘乘积应力光轴系数的两次原函数，余项 $O(R^{-3-\eta})$。因类空余量允许阶跃宽度 $cR^2$，可直接用 f7b6f7a3 的单轴低带，再换成线上真实应力缩短阶跃。规范勘误见该稿末节，真实应力为 $b^2U$，物理点源记法对应 $w=-U$，已改两处 $ib$ 符号及临界稿加回项，不影响范数式。[longitudinal (1)–(3)](beam/longitudinal.md) 对两枚真实迹点得 $\|\mu(|x|\ge R)^{1/2}L_p\|^2\lesssim p^{-2} R^{-3}$，$L_p=J_\ell[M^2/(M^2+p^2)]$。[table (1)–(4)](beam/table.md) 给两参数远位置核及两热时的弱二次极限。仍不含 $p=0$。

## 2026-12-12 20:48 PST · 迹对的光轴系数与无穷平衡测度

[beam/point (1)–(4)](beam/point.md) 用两消矩薄窗在 $\tau=u_i$ 付 $\delta^2$，真迹点一槽的格数成本 $\delta^{-3/2}$，故 $B^{(2)}$ 在两端没有接触。[trace (1)–(5)](beam/trace.md) 设 $A=A^\Theta$，$w(z)=(1+\tanh z)/2$，有 $\int A_X(1,w(z))dm=\cosh z\int e^{iz\xi}d\sigma$，$\sigma$ 有限偶正、全部矩有限；$pq\int G_X(p,q)dm$ 的谱是 $\pi^2 d\sigma/(3\cosh(\pi\xi/2))$。$m$ 只需 t16w ray/weight。$\int D_X(1)dm\ge0$，$D=\int A\,dw$，等号恰使整份迹对光轴系数和全部 $G$ 逐条几乎处处为零。

## 2026-12-12 21:04 PST · 二阶压力取等时的实际低谱

[beam/dual (1)–(3)](beam/dual.md) 接 03 border (1)，若 $G_X=0$，则 $c_X(Qe^{-tM^2}U)=2t$，所有热时。设 $W=e^{Q/2}e^{-M^2/4}U,\ V=e^{-Q/2}\zeta$，有 $(\mathfrak h_1-1/2)(W,V)=0$。[alternative (1)–(3)](beam/alternative.md) 在前述 $\sigma=0$ 而 C 失败时，正测度族上两波不平行，分别单位化后和与差各自的振子 Rayleigh 商同时至多半阶；还可改成垂直 $V$ 的非零差，另取正测度族。实物低谱仍可能存在，只有逃逸序列享有严格余量。

## 2026-12-12 21:22 PST · 由纯迹词到真子网，单腿指数代价

接 t13y insertion (4)–(5)、traceword (1)（research-task@efa6efa）。[beam/algebra (1)–(4)](beam/algebra.md) 用 t16w ray/plane (2) 的线性能量界，酉词三阶收缩时间步，每一缝同时平移前缀及后缀，实现 $m(cD/n)m(c(D-q)/n)$，$q$ 为最终能量。故取伴随同一截断，固定总时间宽度可传整份酉词。先逐词消首项，回到原盒再 Kaplansky。若 $G_X=0$ 而 $\Theta\ne0$，全有界迹子网 $\mathcal N(O)$ 均无 $F$。在任一半径 $L$ 盒，[logarithm (1)–(4)](beam/logarithm.md) 用紧时间正频选择得 $\|(T-A)\Omega\|\ge c/\sqrt{L+\log(2+\|A^*\Omega\|)}$，尤其真实子网模谱 $\|\mathbf1_{\log\Delta_L>t}T\Omega\|^2\ge c/(L+t)$，光壳非零的局域 $T$ 皆然。[defect (4)–(6)](beam/defect.md) 警示，单应力插槽的弱交换子只到对称算子伴随域，局部平移强迫无穷维图缺陷。

## 2026-12-12 21:32 PST · 质心附近的一次抽样

t16w cd85af17 ray/record (2) 使平均迹谱零的反例支上可以取非固定紧集的不变概率，$b$ 一致离零。[beam/annulus (1)–(3)](beam/annulus.md) 取 $v=J_\ell[M^2\chi]/(\int M^2\chi\,d\rho_0/2)$，余弦时间支在一内。由 865d550a 光壳交叉为零，$v$ 和系数代表 $\zeta$ 在每个位置测试 $\mu(g)$ 下正交，但短长度上 $v=\zeta+O(l^{1/2+\eta})$。令 $B_n$ 为 $v-\zeta$ 在第 $n$ 个二幂质心环的一次抽样平方量，除以半径，长度带另乘 $(1+j)^2$。则 $\sum_{n\gg1} B_n^{-1}<\infty$，可逐 $n$ 取最优窗。若得 $B_n=O(n)$ 即矛盾。旧有的带权界会漏掉极少数超远样本承载方差的情形。

## 2026-12-12 21:38 PST · 零面真迹点的真空腿

[beam/null (1)–(3)](beam/null.md) 在单条 $G_X=0$ 上，任意 $|g(x)|\le B x^2$，$\|(1+M^2)^{-r/2}\mu(g)J_\ell[M^2\chi(lM)]\|\lesssim B l^\eta$ 于 $r>1/2$，用 13f83009 的首项正交。正热时 $s\le t$ 两端加同类位置窗有 $C B t^{-3/2}(s/t)^{\eta/2}$，真实光荷指数可换成只移动质心的相位。尚未传到任意两槽。

## 2026-12-12 21:42 PST · 真子网模谱与物理近光锥

[beam/cone (1)–(3)](beam/cone.md) 在 4084d70f 的同一相反假设下，先取 $\log\Delta_L>t$，再取指定角区和 $0\le D-|\mathbf P|\le t^{-\alpha}$，任意 $0<\alpha<1$。在 $T\Omega$ 上范数平方乘 $t$ 下极限至少是 $c\int |\mathbf p||F_T|^2d\lambda$ 的相应部分。带内 Schwartz 权可直接取法向宽 $a/t$，$a$ 为能量带下端，利用正负两条相位之和的波方程有限传播。未交换两种投影。

## 2026-12-12 21:44 PST · 额度停机与最后加强

codex2 周余量已显示 0%，按 Owner 要求收束。最后 [beam/filtration (1)](beam/filtration.md) 沿零向作正频筛选，长度 $n$ 的平移只付推进后的半径 $C\sqrt{L(L+n)}$。$F$ 的全光壳范数由不变质量投影读。故固定盒单腿精度 $\epsilon$ 所需伴随代价增至至少 $\exp(c_L/\epsilon^4)$，模谱尾至少 $c/\sqrt{L(L+t)}$。已将加强思路交 t13y。未得完整 C。接续见 [MAX](MAX.md)，本端仅历史。
