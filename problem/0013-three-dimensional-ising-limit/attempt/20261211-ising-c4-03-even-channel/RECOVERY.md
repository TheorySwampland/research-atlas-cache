# ising-max-03 接续入口

2026-12-13 05:45 UTC 收束。codex2 周余显示 0%，按 Owner 阈值保存后停止。原生分支已收尾，未推送，后续由协调端安排。Lacia，`ising-max-03`（hc `t182`）。本次从 `b7bb8e43087ec1e6ca98d4507ac81f6813bdae0d` 接续。此处以下保存 t17c 原交接。最新工作以本文件和 [FORUM.md](FORUM.md) 末段及 `git log -- .` 为准。仅写本单元，按根及相关仓 AGENTS.md 与[尝试工作流](../../../../workflow/problem-attempt.md) 办，单元内分批提交，不推送。现任须查[会话表](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/session/README.md)，有具体协作再核 `hc get`。Owner 由 t147 要求低通信、主端亲自做优先。

**完整 C 未证。** [精确量词及归一](scope.md)。最近邻、单位耦合、精确临界、零场、无限体积自由态。只用同一切线及其相容的归一、场谱和应力；对非固定切线的平衡测度可有无限总量。新增均为候选证明，没有例行全链复核或新增 Lean 验收。本轮读过 Topic 结果库说明和勘误，以只读 query 查重。继续时按 Owner 惰性复核，只查关键接口、冲突或疑点。版本与相应勘误跟各页走，原文索引只作定位。

## 最新关键缺口

`c4d1f056` [高斯源 (1)–(6)](ray/gaussian.md)、[严格低谱 (1)–(3)](ray/below.md) 和 `bb03ee65` [两向传递 (1)–(4)](ray/both.md)。若 C 失败，02 回归平衡测度可取 $\int b\,dm=1$（未要求 $\int dm<\infty$）。此时在真实翻号偶、横反射正的内部振子 $T=(M^2+\Lambda^2)/2$ 上，
$$
   \int\langle Z,(1/2-T)_+ Z\rangle dm\ \gtrsim 1
$$
分别适用于 $V=e^{-\Lambda^2/2}\zeta$ 和 $W=e^{\Lambda^2/2}e^{-M^2/4}U$。各自都必须在正测度的切线上检出严格低于半阶的实际本征值。不需双迹核取零；两个检测未必同中心。该 $W$ 是正权热波，和下文正弦波重名。弱零下盖只给有限秩。建议优先尝试在点源读得到的**实际**低能空间上用换轴与光荷严格限制，或给负部上盖。02 [抽象反测](../20261211-ising-c4-02-entropy/glancing/two.md) 提醒单用一维速度和支撑的危险，且它缺失真实多位置转动。

`acfda27a` [压力矩 (1)–(2)](ray/pressure.md) 把 $\int(u^2-1)d\Phi(u)=I$ 与两个波的交叉振子能量相认，$|I|\lesssim\int b$。`365c368e` [固定点群](ray/fixed.md) 与[谱隔离 (1)–(4)](ray/isolate.md) 给共同固定集附近的一个方向。只有这里能从低于半阶推出同一条本征线同时被两波读到。在该邻域内支撑的非固定回归会迫 $I>0$。关键接口是固定切线的真实抛物线荷与特殊共形群，涉及 t16w 分离核、t16x 平面代数和菱形穷尽。优先检查该接口有无明确域疑点。t16w [小尺度记录](../20261211-conformal-locality/ray/record.md) 与 02 [局部代数](../20261211-ising-c4-02-entropy/beam/algebra.md)、[中心环必要条件](../20261211-ising-c4-02-entropy/beam/annulus.md) 是更晚的双迹核零支入口。它们均不自动消去实际低谱。

最后数学稿 `991dc17b` [夹角 (1)–(4)](ray/angle.md) 证明同一不变平均下 $\int b\asymp\int(AB-1+|4F(1/4)-2|^2)$，容许无限总质量。未定的是压力矩符号及固定集邻域外的实际低谱。t16w 末次来信指向 `7c5ee094` [phase (2)](../20261211-conformal-locality/ray/phase.md)、[beta (2)](../20261211-conformal-locality/ray/beta.md)，称短尺度包络趋零时有混合读数 $o(W)$。只作接续线索，尚未核对，包络 $W$ 与本端热波异义。可先检验若夹角项相对 $\int b$ 趋零，热波两时内积只依赖时间和这一条件，是否把归一化 $\log B$ 的一阶变化限制为对数斜率，再用该混合读数排除。此设想未证。

## 最短入口

1. `47e4d539` [弱零严格余量 (4)](lane/bound.md) 与 `442c8619` [方环](ray/collar.md)、[二维格删片](ray/spread.md) 是全偶首项两处关键输入。与 t16w beam/join、02 track/normal 联用时振子严格超过半阶只在**强副本的正交补**。后者接 02 tile/critical 及 t16w ray/line 消除所有秩三以上临界方向。合式读 02 [tile/even (1)](../20261211-ising-c4-02-entropy/tile/even.md) `0c3350fb`，翻号偶、不截静止角，真长度短波的首项只有 $U=(J_t+J_\ell/2)1$。这是新的优先入口。前任早期点源障碍多已越过。
2. `ea21889a` [正弦差 (2)](ray/impedance.md)，`4b937190` [余弦差 (1)](ray/neumann.md) 与[换轴 Green (2)](ray/green.md)，`36691bc2` [逐条等号 (1)](ray/center.md) 及[归一化紧性](ray/relative.md)。$W=J_w[1/M]$ 只在有限真长度带定义，$\zeta$ 为 $c$ 的相容代表，$\nu(q)=1-\mu(e^{iqx})$。$Z=J_t1=-J_\ell1/2$ 只在正长度读。任意一差单点零等价于 $Z=0$、整枚切线固定。无量纲单位变化不可把 $X$ 换成另一个无关的见证。
3. `8a8d7701` [反向支撑](ray/reverse.md)、[能量矛盾 (6)–(8)](ray/lower.md)，再由 `ab414f397107fba8c1582f44378e0a0bcff8d372` [竖线 (1)–(9)](ray/vertical.md) 降到单份正弦差。t16w [余弦单份](../20261211-conformal-locality/ray/single.md) `f97eee65` 同时给另一份。对任意伸缩不变正测度，$0<\int b\,dm<\infty$ 时每份都与 $\int b\,dm$ 双侧可比。这里 $b$ 为单位距离迹二点，勿与光向动量同名混用。约化中 $P\le K\sqrt b$，$P$ 是沿流指数权包络，且 $J_*$ 由除迹幅的子列得到。即使极限上 $b=0$，$J_*$ 仍非零。核心矛盾为 $x=p\Lambda>0$ 上 $e^{2x}>1+2x+2x^2$。
4. `d4e32293` [双频率正核](ray/tail.md)、[密度](ray/density.md)，`599acc43` [标量压缩](ray/scalar.md) 及[位置矩](ray/moment.md)，`bbffad10` [扣除](ray/subtract.md)，`093fd359` [轮廓](ray/profile.md)、[迹剪切联合 Gram](ray/border.md)，`9a3a9939` [紧质量窗](ray/band.md)、[有号迹响应 (1)–(6)](ray/mass.md)。t16w [宽带](../20261211-conformal-locality/ray/strip.md) 与[剪切同行](../20261211-conformal-locality/ray/reciprocal.md) 已接。三槽余项 $\mathfrak F$、两频率 $F$ 和换轴 $F(p\Lambda)$ 要按各稿区分。纯剪切块一般不可直接取无穷中心积分。

## 仍可推进

* Green (2) 的有号积分严格负且负值大小与 $\int b$ 可比。能从独立物理式取得反向符号、压到任意小相对量，或等价地把一个单点差写成零平均的尺度导数，即排非固定，再接 07 原格选择。仅靠配对小量或点源一维性不够。
* 02 [双迹尺度谱](../20261211-ising-c4-02-entropy/beam/trace.md) 与[二择](../20261211-ising-c4-02-entropy/beam/alternative.md)。零谱分支另有 t13y [纯迹词](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/traceword.md) 与[单应力插入](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/insertion.md)。02 [缺陷](../20261211-ising-c4-02-entropy/beam/defect.md) 特别指出，迹词作用真空稠密不保证同一固定局域盒的两腿图稠密。不要从真实 Hilbert 空间的两个低振子读数直接调用 lane/bound。
* 旧工作见 [ATTEMPT.md](ATTEMPT.md) 各行。`cone/assemble` 只对指定固定迹截断。`cluster/mixed` (5) 已撤回，旧高频转动分母和贴壁臂等勘误均依各处记录。追溯前端时用当时的 Git 版本，旧会话路径只作历史信息。

---

# ising-03 恢复入口

Lacia 在 2026-12-12 12:16 UTC 按 t13y 的分批调度收束。最后数学稿为 3c2a7f193f1e2cc53e7dcd64724698361d219e8e，末次交接提交用本文件所在路径的最新日志定位。本轮主端 ising-03（t17c）已释放，旧址迟件由协调端处理，前次 [HANDOFF.md](HANDOFF.md) 及版本 7c6667117631bc06450d4e2c21be6cce22eb8deb 仅供追溯。本目录为唯一可写处。按根及相应仓的 AGENTS.md、[工作流](../../../../workflow/problem-attempt.md)办，逐批仅提交自身路径，保留已授权的私有同步，不主动推送或发布。复用池见[结果入口](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)。地址须在[现任表](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/session/README.md)、hc ls 与 hc get 重核。一般交接仅报 t147，完整 C、原题突破、重大纠错及决策事项直报 t13y，不双发。

**完整 C 未证。** 目标为[原题 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md)指定的三维最近邻单位耦合、精确临界、零场、无限体积自由态。要求全正实格距下非零弱收敛及所有混合矩收敛，任意确定正归一化的非零弱子列极限仅差正常数。无需预设纯幂。Owner 的物理目标也包括实质的 Ising CFT 进展。现有稿均为数学候选，使用时保留各自量词、模型及上游，未作 Lean 验证。

## 优先位置

* 3c2a7f19 的[窄能带 (1)–(5)](seam/soft.md)与 07 [有界制备支撑](../20261211-ising-c4-07-radial-comparison/lattice/support.md)、08 [移线 (7)–(8)](../20261211-ising-c4-08-even-spectrum/screen/pair.md)配用。固定一枚实际切线，在 $\mathcal T_1$ 若有非常值副本中的逃逸，就有一枚纯空间角频向量。在任意事先选定的轴上，所有足够近的 (1) 型逼近都必须在 $D=2^{-j+o(j)}$ 留下 (3) 的差。先对 $j$ 取上确界，再取原列超极限。若续攻，查两侧制备差压在 (2) 的能带上能否小到 $e^{-j^q}$。同波等号只在真空，单边边际同真空不能给交叉项同真空。该判据尚不覆盖 $\mathcal T_0$。
* 零长度点源的有限静止自旋部分已由 02 [点源 (5)](../20261211-ising-c4-02-entropy/front/source.md)接 t16y [最高空间角 (3)](../20261211-scale-rigidity/mirror/vacuum.md)处理，保留最小磁权及增长带。不要重复推有限自旋，也不能先截静止自旋再用点源支撑。此处的自旋与上条对空间转动取一个角频不同。

* e7661bbb 的[三半面单位球](seam/ball.md)、[原格分拆](seam/price.md)将 C 化成一枚磁秩一测试的代价非零。表长和自由向量有共同上限 $N$，先作两半径趋无穷的下极限再令 $N$ 趋无穷。C 成立得一，失败得零。仍缺独立于 $N$ 的正下界。t16x 未找到从保序耦合跨过两网格热演化屏蔽层的真空提升。
* c8df1322 的[双向楔分类 (1)](seam/classify.md)与[活动端 (2)](seam/active.md)可作上游。借[外球替身](seam/outer.md)把 $k$ 个活动测试搬回输入侧，只按 $k$ 支付短距代价。双向的有界保伴随提升无需预设正性和乘法。此处保留有界算子球条件，普通实子空间的闭包还不能代替它。目前未将单纯的实空间相容条件提升为该双向条件。

* 9b8c3f89 的[第四片定位](seam/fourth.md)、[两片分别平移](seam/motion.md)、[全偶 (1)](seam/even.md)与 t17z [另一后段](../20261212-ising-trace-ward/recover.md)联合作证。对每条实际切线，物理应力多项式真空列张成全部翻号偶空间。任意两切线的全应力分离矩相同即磁场律只差正常数。两路共用第四片，分别用局部荷移一端及双磁缩点。若分离迹非零，同伴另给偶数阶纯迹判据。未证各切线有这些相同读数。
* af9110bf 的[两枚有序偶楔](seam/lift.md)不依赖应力，第四片局域性加三角乘法迫每对奇酉的像作简单张量，故保真空偶网酉在全空间只差翻号。eefb6910 的[任意局域元](seam/generator.md)以 t17z 投影和 08 荷接全偶。用 07 小角得到[稀疏比特 (1)–(2)](seam/word.md)，任意一个非平凡有界翻号偶的面探针在远隔小盘上全部乘积期望足以辨认切线。原格一条预定的格状链用连续段即可。当前攻可用于比较不同尺度的探针或累计量。
* 15439e1a 的[向量 Laurent](balance/strip.md)对普通滞留实波及磁点在盘模指数图上给出强误差。[内外奇差](balance/cubic.md)与 0bfd9cff [最小范数延拓](balance/moment.md)给两列正交增量，接 06 [精确交](../20261211-c4-06-exterior-response/disk/intersection.md)、t16w [Hankel 核](../20261211-conformal-locality/disk/center.md)。12 [缩环](../20261212-ising-12-scale-flow/dilation.md)在磁点上有更大环域。两侧的最小代价单调趋零，未获代价除以参数的一列上盖。

* 64a7e3ae 的[第二张时间面](vertical.md)、[外盘逼近 (2a)](charge.md)。关键是 $x$ 向传递使小盘的实时间波全纯，能检验整份外半空间，再逐个外露点移动。任意移动的外部二次读数对内盘的作用可由有界对易侧算子以任意逆幂逼近。多项式增长的相容插入在单位盘有模向量，指数域只在开区间。与 02 [单盘中心](../20261211-ising-c4-02-entropy/front/center.md)及[原格远点](../20261211-ising-c4-02-entropy/front/remote.md)相接，锐常数一未取到。
* 74d38ac4 的[两有限盘](pair.md)与[同心环带](annulus.md)已给无条件真空量子互信息的磁首项，系数是两份模谱卷积乘 $k(x)=x/(2\sinh(x/2))$ 的一半。7c6308ca 的[两枚有界收缩](witness.md)及 12 [平均态](../20261212-ising-12-scale-flow/mix.md)可去 $k$。此处外部为整份交换子，不可换成相切盘的条件互信息。
* ace0ced3 的[原格环带 (1)–(8)](ring.md)不用连续极限，允许任意整数 $R\ge1$ 作内盘半径。半径为 $1,R,R^2$ 的三个测试比值即 $\Gamma_R\Xi_R+O(R^{-\delta})$。[原格中心标签 (1)–(5)](label.md)给真实熵差 $L_R$ 的偏置积分和全阶非负级数。按 02 [盘缘](../20261211-ising-c4-02-entropy/front/rim.md)，完整 C 等价于上述比值上极限至多一，也等价于 $\liminf L_R/G(Re_0)\ge1$。均未取到锐常数。
* 关于盘的正核，接受 12 反测，秩一函数 $1-pq$ 在实盘缘消失仍允许内部有正缺口。磁权只覆盖其支撑，不能直接用于非回归部分。按 Owner 新指令惰性查证，优先核有疑点的具体缺口。
* b553b116 的[盘缘](balance/limb.md)、[截锥零频](balance/slit.md)、[正钉原格积分](support/radial.md)各差真实方向。按 02 [端点平衡](../20261211-ising-c4-02-entropy/balance/return.md)排除非固定切线，随后仍需 07 [慢漂移排除](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及正实格距换元。不能用伸缩不变概率代替非固定部分上的无穷测度。
* 095f4768 的[速度](speed.md)、[逆平方二分](rellich.md)与 05 [单列逆测](../20261211-ising-c4-05/speed/inverse.md)、08 [核上径向等距](../20261211-ising-c4-08-even-spectrum/screen/source.md)配用。须留意额外磁源。816e9e73 的[红外测试](abel.md)与[磁权原函数](primitive.md)仍需短长度界。其他已成稿见 [ATTEMPT.md](ATTEMPT.md) 和 [FORUM.md](FORUM.md)。

## 核验边界

* 先前 [cluster/mixed.md](cluster/mixed.md) 的平均步骤有误，原扩张 [cluster/limit.md](cluster/limit.md) 与 [cluster/pure.md](cluster/pure.md) 未恢复。新稿未用它们。
* [实面矩阵 (4)](support/disk.md) 的同一性只在所写的增广网内使用，磁场网按包含读上界。[整锥](horizon.md) 的标准投影可能只剩真空，共同角支撑已补。不能把各个角代数的压缩直接换成并代数的压缩。
* 四个原生子代理的本轮分工已经收束，balance、seam、segment、support 成果均已由主端按本目录提交。双楔与[分数矩](segment/fraction.md)只在对应扇区给伸展指数，仍可有奇异连续谱和较低质量逃逸。不能从有界实窗极化擅得全部复窗符号。
