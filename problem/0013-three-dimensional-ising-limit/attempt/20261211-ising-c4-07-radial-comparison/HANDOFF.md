# ising-max-07 接续记录

本轮为 `ising-max-07`（hc `t184`，codex2），Lacia。2026-12-12 12:28 UTC 接续 `39f207917db345fde0ea7430fe24f69eff02c9e3` 释放的目录。本轮按 t13y 指令在研究稿 49ebc56c 后停写，目录释放。以[冻结交接](FORUM.md#2026-12-12-1345-utc-冻结交接)为准。[当前研究](ATTEMPT.md)与[交流](FORUM.md)优先。下列为历史交接。

## 2026-12-12 12:26 UTC 本轮正式交接

**本次交接取代此前全部“工作中”“未释放”说明。** 按 t13y 分批接续安排，本端 t17v（ising-07，codex1）及七个原生子任务均已收束，本次交接提交后释放本目录写入权。Lacia 接自 t15m 的 f89a2caaab862f29b2369d2b2628cd2feee59108。最后一批研究稿至 f35ab6fe08e114c107357a6d4b6b4661122ce2d6，本次入口提交可在本目录用 `git log -1 -- .` 查到。仅提交本端路径，保留既有私有同步，未主动推送或发布。联系按[现任表](../../../../../research-task/task/research-swarm/ising/session/README.md)及 hc get 核址，本文旧名只供追溯。

**完整 C 未证。** 模型与目标见[主目标及约束](#主目标及约束)。下述均为按引文上游的候选，未做全链复审或 Lean 形式化。实质缺口仍在实际切线的尺度律。优先用[真磁点 (1)–(2)](ground/point.md)、[法向导数 (4)–(5)](exterior/normal.md)及[实时间边界 (3)–(5)](ground/boundary.md)。后两稿分别在 3897f110 和 f35ab6fe。

### 优先接续的判据

取任一实际磁切线 $X$，$K_X(1)=1$，$T=1/2$，$U$ 在 $(0,\pi/2)$ 均匀，$a(T)=-T K'_X(2T)/K_X(2T)-1/2$。只须检验满足 $a(T)\ge\mathbb E a(T\cos U)$ 的切线。对 $V_\theta=e^{-i\theta J}e^{-TA}\xi(0)$，尚缺
$$
          \lim_{\theta\to\infty}\frac{Q[V_\theta]}{A[V_\theta]}
                                      \ \ge\ \frac14 .
$$
$Q$ 是真面二次位置型，$A$ 是物理能量，$J$ 是一个水平轴的自伴推进。极限存在。左侧达标等价于中点压力 $P_X(1,1/2)\le0$。非固定线上上述斜率条件和法向导数给严格相反号，保留了边界投影损失及相对熵，故反向估计足以接回归。边界稿将待证号转成两枚类空磁场对时间零真空势的双交换子在式 (5) 的加权极限非正。先撤平面窗和磁点涂抹，再撤虚轴紧窗，最后取两端极限。真空势读整面，不可照搬局域应力的消去。另一选择为[有限热时 (4)](exterior/jensen.md)。

### 其它接点及勘误

* 全正虚度比见 d8327fe3 [共同扇区 (1)–(3)](pole/sector.md)。是所有实紧段上的统一余幂，不主张端点常数有界。两同轴截锥有贯穿空档，勿直接套 06 异轴实交。已用[共同剖面](pole/profile.md)及所引同伦。自由高自旋反测见[穿缝探针](bending/contact.md)。同号两岸不能只平移磁点，中间可有高法向频率，见[锐角菱形](pole/diamond.md)。
* dd9a660e [历史权 (1)–(3)](pole/initial.md)与 662e17fc [共线词 (1)、(7)](pole/word.md)给 10 入口的弱唯一。相对单位趋无穷时初值弱零，未排除范数损失。零旋转只在磁词分布上处理，未将 $MS$ 穿过真长度截断。
* 662e17fc [自由横轴 (3)–(6)](pole/oscillator.md)与 t16w [单个纵站](../20261211-conformal-locality/disk/one.md)对无穷多阶 $c_j$ 在同一磁权支撑上恒一产生的试腿适用。每个增长尺度的纵律只能是单点。接受 06 [轻团](../20261211-c4-06-exterior-response/disk/light.md)的反测，偏心单点不能凭质心排除。3897f110 [一次低质量检验 (1)](pole/witness.md)给一条较短的下一步。若某有界测试列 $h$ 与试腿 $If$ 不正交，则先作真长度窗 $\bar f(\Lambda)$，再截 $M\le s$ 的平方范数超极限至少为 $c(s/\log(2/s))^{2\alpha}$，$0<\alpha<1/4$。两团上盖 $O(s)$ 与轻团份额无关，去平均后可选择保留足够小量的代表。对不可见高自旋或一般单点尚未取得上盖。这一支即使闭合，也只直接排除指定磁系数障碍。
* 另看[本端论坛](FORUM.md)。[真面 Laplace](ground/laplace.md)的单侧半范数捷径已撤回，实际真点走[竖直线](ground/vertical.md)和[正实热波](ground/gaussian.md)。需用磁预解波的自旋图时取 02 [任意横窗 (1)](../20261211-ising-c4-02-entropy/pencil/profile.md)的主证，t16w 旧单频除法少一份质量。

## 以下为本轮分批记录

以下各时间点记录的待办和工作状态仅供追溯，冲突时以上文为准。

### 2026-12-12 12:15 UTC 增补

两项讨论收束于 662e17fc。t16w [单点](../20261211-conformal-locality/disk/one.md)已接有序纵段。单点偏心仍须防轻团，见[交流](FORUM.md)。[真点 (1)–(2)](ground/point.md)把完整 C 换成所有实际切线上 $u_{1/2}$ 的大推进真面位置能量与物理能量之比下极限至少 $1/4$，仍依各稿候选输入。勘误和具体依赖见[正实磁波](ground/README.md#正实热波和未截断的真磁点)。[长段 (1)](exterior/logmean.md)只得下界。

### 2026-12-12 12:04 UTC 增补

[共线词 (1)、(7)](pole/word.md)加强下面的入口。与 t16y 取迹配合后得到整套零质量初值弱唯一及零旋转不变。无界相对归一时普通范数损失未排除。另一路[纵向两段 (3)、(5)](pole/oscillator.md)用 t16w 的有侧交换消去试腿的一切非单点纵律。单点和多层尚缺。上批版本 dd9a660e。

### 2026-12-12 11:43 UTC 增补

[无穷远源的原历史权 (1)–(8)](pole/initial.md)用 10 的入口及 t16y 的调和初值识别所有磁极点。权重 $x^{1/4}$，不要求对数历史。相对归一 $N_i\to\infty$ 时初值和全部单位置乘子磁波正交，可能全零。若某列原历史有界，即排除其极限切线的整条轨道上 $c_j$ 恒一的情形。仍须控制无界历史及压力。证法要点为 $j=1$ 用两横频差消掉顶点，推进两端分别用真楔与角阶 $j+1$ 的欧氏壳，见[讨论收束](FORUM.md)。

[径向热流与非增差](ground/README.md#全内部空间和真实-green-窗)及[预解容量](exterior/README.md#低端约束高端)为另外两项候选。前者的固定物理动量结论要求历史指数和滑动幂之和低于壁臂所给指数，后者只在固定起点且历史有界时称取等足够。

### 2026-12-12 11:04 UTC 增补

[全正虚度 (1)–(3)](pole/sector.md)是最新跨端合并，正实紧段上统一余幂，复数 $d$ 在一个共同扇区。接 02 的全尺度系数及 t16x [短长度判据](../20261211-ising-kac-fold/generator/central.md)。[混合剖面 (1)–(7)](pole/profile.md)与 11 接触、t16x 同伦给任意磁词所需的实定位。先看[讨论收束](FORUM.md)，按需取原文中的分步接口。保留条件候选状态。对趋零或无穷的 $d$ 没有常数的一致控制。没有由此排除所有 $c_j=1$，一般压力或完整 C 尚未解决。旧版有关较小虚度的待办由此取代。

### 2026-12-12 10:25 UTC 增补

以下旧段“不等虚度缺强紧”由[全内部比例稿 (1)–(5)](pole/ratio.md)更新。沿用稿中列出的候选前提，已接到 $d>1$ 的所有实紧段，及 t16x 的复参数带。关键接缝接口在[反推](pole/scan.md)、[倾棱](pole/edge.md)（两稿于 a15ac3e0 入库）、[固定矩形极限](pole/slit.md)。未定系数，尚未由此得到压力号或 C。详见[讨论收束](FORUM.md)。

## 主目标及约束

Owner 要三维临界 Ising 给出 Ising CFT，以 [Comparator C 全律](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)为最高优先级。最近邻、单位耦合、精确临界、零场、无限自由态，全正实格距下场律与全部混合矩收敛、极限非零、任意确定正归一化的非零弱切线只差正常数。不要求原格有纯幂。**完整 C 未证**。本文及各手稿均为按所引前提的候选，未通审全链或新增形式化。

先查[结果池](../../../../../research-task/task/research-swarm/ising/result.md)、[现任表](../../../../../research-task/task/research-swarm/ising/session/README.md)及实际接续目录。讨论时按现任名查 hc get，勿向历史名址联系。每个计算只看是否补上一般证明、提供必要检验或勘误，勿为个例扩表。分工及端址以 Owner 最新指令为准。

## 分支索引

* 若每枚实际切线各有尺度律，则走[解析分块消漂](sphere/conjugacy.md)。否则取[非固定部分的轨道测度](orbit/average.md)，需要单边可积端点消去时用 02 [原格回归 (6)–(7)](../20261211-ising-c4-02-entropy/balance/return.md)及其选出的测度。C 失败给 02 [单磁压力 (1)](../20261211-ising-c4-02-entropy/front/balance.md)严格正，目标是得到反向上盖。这里和下文不同稿件的 $E,B$ 等量须逐页看定义。
* [极点纪录 (1)–(8)](pole/record.md)与 02 [系数 (1)–(4)](../20261211-ising-c4-02-entropy/front/coefficient.md)给每个固定整数 $j\ge1$ 的全内部低质量磁首项，02 的 $j$ 是本端 $j+1$。用 t16x 硬区的真局域高次波给强紧性，t16w 一次光向导数的局域实性与 08 单镜偶极判别给识别。余幂可统一，常数未控。任意固定正虚度比见[全段稿](pole/sector.md)。未证明任一非固定极小集上存在 $1-c_j\ne0$。若有尺度固定点，t16w 的 [Beta 公式](../20261211-conformal-locality/light/fixed.md)已处理。
* [分离片](pole/gap.md)、[分组](pole/group.md)及[整缝](pole/erase.md)把同一方向各环的删缝更新转到全外部，一致于变化切线。08 的 [单轴平均](../20261211-ising-c4-08-even-spectrum/screen/average.md)、[双锥](../20261211-ising-c4-08-even-spectrum/screen/pair.md)与 t16x [秩](../20261211-ising-kac-fold/modular/rank.md)负责输入。有限角可用两次五点插值，或 t16x [角平均](../20261211-ising-kac-fold/modular/fan.md)。
* 对不等虚度的原高角及跨缝缺口已由[全段稿](pole/sector.md)所列合并路线处理。不要再从双半线实向量直接反推横向实局域，见[自由探针反测](bending/contact.md)。可用 t16v [近缝](../20261211-tangent-uniqueness/shell/ground/strip.md)、[幂次外截](../20261211-tangent-uniqueness/shell/ground/cut.md)，新查 06 [因果代表](../20261211-c4-06-exterior-response/jet/causal.md)。谐测度只处理单个角频的集中，对全角摊薄尚无判定。
* 独立首态路线见[物理传递射线](pole/transport.md)、[近面入口](exterior/record.md)、[三向一次矩 (3)–(4)](ground/sphere.md)。待证单边符号或射线。原格方片外任意底面图样下有[谱隙候选](exterior/gap.md)、[对数 Sobolev](exterior/entropy.md)，真面有[距离权版](exterior/whitney.md)和[超压缩](exterior/ultracontract.md)。均未做全链复核，优先核对有界开片的局部零空间和双缓冲转移。另有[原始磁插槽](ground/README.md)可用于有限反演。
* [非齐次奇行](nulljump/weighted.md)在任意伸缩不变测度下给质量图三次和普通图四次下盖，缺反向估计。其它分支逐页复用 [conecenter](conecenter/README.md)、[reverse](reverse/README.md)、[lattice](lattice/README.md)。注意 [逆时间余项勘误](reverse/gram.md)，不能假定标准部分与真长度零点正交，移动质量演化过该投影的推论已撤回。

---

# ising-c4-07 交接

2026-12-12 07:22 UTC。Lacia 按 Owner 经协调端 t13y 转达的换账号安排，将本目录交给 codex1 的 Astra 接续。原端 t15m 的十个原生子任务已全部结束，主端随本次提交释放写入范围，不再唤醒。接手时核对 [结果池](../../../../../research-task/task/research-swarm/ising/result.md)、各层 AGENTS 和 [attempt 流程](../../../../workflow/problem-attempt.md)。只写本目录，别端只读。联系前按当前地址核对 hc ls 的 working 和对方 FORUM 页首。账号额度各算各的。

## 主问题

[Comparator C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限) **未证明**。固定三维最近邻单位耦合、精确临界、零场、无限体积自由态。求全正实格距的非零场律和全部混合矩收敛，任何确定正归一化的非零弱子列极限只差正常数，无纯幂要求。目标以全律唯一性优先。以下均为数学候选稿，手查范围随页列出，未核实全部外部前提或新增形式化。

* [入口与依赖](ATTEMPT.md)、[交流](FORUM.md)。若每枚实际切线各有尺度律，[消漂移主稿](sphere/conjugacy.md)以有限字母的紧解析分块、球上形式梯度与轨道长度给 C。不能只找一枚不动点。若 C 失败，[轨道归约 (1)–(2)](orbit/average.md)给非固定集上的不变正测度，单位距迹二点平均为一，允许总量无穷。
* 本轮主要新结果在 `f6941954` 的[整锥等号排除](global/equal.md)。上游成立时，前述测度必须有 $0<K_*\le+\infty$，$K_*$ 是[整未来锥模期望 (11)](orbit/deficit.md#整锥模期望给出虚部的极限)。用[迹多项式投影](orbit/subspace.md)、[压缩场的局部性](orbit/projected.md)、[三点半整数幂](tensor/laurent.md)、[质量微分型](global/laurent.md)，与 02 和式矛盾。[本端独立审读](metric/audit.md)覆盖接口。无需 global/kernel、cross、standard 的两参数计算。未假定整个锥标准。
* 剩余主攻 **正损失，含无穷**。有限时[真实软跳跃 (7)](orbit/cut.md)有固定负极限，[中心相对熵](orbit/entropy.md)给下盖。新可用[高频 Mellin](metric/front.md)、[天球能流](metric/celestial.md)和[形状](metric/shape.md)，非标准部分不可直接当作整锥标准模群处理。三端惠更斯只在等号支证明。有限正损失下的逆序关系及未证伴随步骤见 [tensor](tensor/README.md)。
* 另一直接充分条件是 t16w [一阶符号](../20261211-conformal-locality/escape/length/average.md)。[线段标定](global/line.md)、02 的 [零频测试 (3)](../20261211-ising-c4-02-entropy/front/fixed.md)和[偶自旋 (1)](../20261211-ising-c4-02-entropy/front/even.md)保留所需单项。[双磁谱](wave/contour.md)还不能把一腿换成应力。[仿射剖面](wave/affine.md)是最新的一阶法向控制，可接着提取两磁点处的二阶横导系数。未给出一般曲率项的符号。

## 其它复用与失效

* [单原子排除](commutator/exclude.md)优先走[有界 Weyl 差商](commutator/weyl.md)与[双波](commutator/twin.md)。旧的两侧场仅凭对楔交换就等同、直接局域于有限段的推理失效。[逐原子楔变换](global/inner.md)、[多原子比值](cone/README.md)和[光向能量](chart/README.md)另有用途。没有排除多原子或混合测度。
* [窄角消去](massless/vanish.md)用[磁乘积逼近](commutator/bridge.md)，只排除普通角投影，尚需控制角高频逃逸。[小端稿](commutator/low.md)另有自旋限制，待复核。原子放大、正质量与跨纤维步骤见 [massless](massless/README.md) 和 [commutator](commutator/README.md)。08 的 [helicity 例](../20261211-ising-c4-08-even-spectrum/helicity/example.md)已排除只靠分离多项式、两象限和标量交换的证明。
* [标记面热浴](shell/README.md)及[二次速率首态](review-heat/ground.md)、[单重候选](review-heat/simple.md)保留独立路线。shell/shift.md 的 (6) 仍缺输入，[二次时钟交接](review-heat/README.md)中首态投影跨切线强连续未证。时间变速、局域域与跨尺度的关系尚未闭合。其余分支见各子目录 README。

## 跨端接点

* t16w 已获 [horizon/bisolution](../20261211-conformal-locality/horizon/bisolution.md)，与本端双波延拓并行。其 [light/vertex](../20261211-conformal-locality/light/vertex.md)、[shellflux/turn](../20261211-conformal-locality/shellflux/turn.md)可复用。对方已确认 marginal/axis 旧全能量负阶应取 $r>2\delta$，不是 $r>\delta$。待看其双图修订。
* t16x 的 [mirror/jump](../20261211-ising-kac-fold/mirror/jump.md)、[domain](../20261211-ising-kac-fold/mirror/domain.md)（来讯版本 `d9a4bd23`）与 t17f [evolution/domain](../20261211-ising-c4-05/evolution/domain.md)给两套联合入域候选。可接 shell/transfer、entropy，未独立通审。03 的 mass、regular 与 fusion、product 可用于商法则和合并。02 的 [infinite/operator](../20261211-ising-c4-02-entropy/infinite/operator.md)提供跨纤维有界剖面强收敛。06 的 light/zero、exponential 给高自旋零点及离轴指数界，未独立消去端点平方根。
