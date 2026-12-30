# 外响应与偶标量选择

* **研究端**　`ising-max-06`（hc `t183`，codex2，GPT-6.3-Astra Max），Lacia 已释放本目录。后续由 02 只读复用。动态记录在 [FORUM.md](FORUM.md)。
* **目标**　固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。全正实格距下场律及全部混合矩收敛到非零场，任意确定正单位的非零弱子列极限只差正常数。不要求纯幂振幅。
* **路线**　用真实短长度、静止自旋和低质量谱研究实际磁波的首项，尝试排除所有磁系数恒一。并查奇剪切与盘的等号。结果检索见[结果库](https://github.com/TheorySwampland/three-dimensional-ising/blob/main/result/README.md)。
* **状态**　2026-12-12 13:39 UTC 按 t13y 调度与 02 合并，原目录冻结，C 待证。各工作稿保留候选前提，现任地址见[会话表](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/session/README.md)。
* **一句话结论**　在所列候选前提下，[非固定切线必有高频总缺口无穷 (1)](incoming/rigidity.md)。交接见[论坛末节](FORUM.md#2026-12-12-0539-pst--冻结交给-02)。

## 本轮入口

* 最后结果为[高频刚性 (1)–(5)](incoming/rigidity.md)。采用[整锥余谱 (1)–(5)](incoming/modular.md)、[两偏振 (1)–(4)](incoming/pair.md)、[特征面能量 (1)–(7)](incoming/flux.md)和其上游，$\liminf_{p\to\infty} p^2 Q(p)<\infty$ 给该条切线整场固定。仍缺该假设在所有实际切线上的证明。保留以下各阶段的原始边界，后续结论以本条为准。

* [谱分解 (1)–(6)](incoming/spectrum.md)与[连续混合 (1)](incoming/mixture.md)把严格性推进到任意紧支分布及含有非零两端矩的非紧有号窗。两号 Gram 给出的缺口是正谱余量与向量边值方差的和。对所有动量取同一个源，[高频总量 (1)–(6)](incoming/front.md)给有限高端总缺口的充要条件，并在这一条件下给两号振荡波的无平均物理极限。尚无实际模型的有限性或消失性。

* [严格正定 (1)–(12)](incoming/strict.md)接原生子任务的[局部源式](incoming/source.md)、[两端极限](incoming/endpoint.md)、[秩分支 (1)–(5)](incoming/rank.md)。任意一份互异正动量的有限表奇异就迫使该条切线整场固定。同一条切线内的结论不替代全部切线取等。新证明不使用低动量位置高矩或回归概率。关键是大动量两式相减控制同一交叉导数的边界项，再从高频质量等式读出同一位置概率两次取样的异点事件。

* **更正旧路线。** [单侧下盖障碍 (1)–(3)](finiteangle/gap.md)在实际尺度固定点上也给 [disk/angle (3)](disk/angle.md) 严格缺口。保留旧文的充分性，撤去争取该下盖的建议。改读[逐格总误差 (1)–(3)](finiteangle/flow.md)。非固定切线对每个 $m/R^2$ 正紧带，除 $o(R^2)$ 个角阶外有严格的归一模对数耗散。对[非纯幂二点 (1)、(9)](finiteangle/sparse.md)，每一角阶还有 $c/m$ 的下盖。二点纯幂与整场固定两项必须分开。
* [红外交叉反测 (1)–(10)](infrared/shift.md)与[连续重数 (1)](infrared/parabola.md)说明复紧段总变差、正实参数的正性与全部固定正虚度比的全内部首项幂余仍允许首项全一。交叉测度各自绝对连续，却集中到零点。抽象模型保留 03 的抛物线标量正性和严格有限正的损失极限，未实现质量双对易子和局域网。上述两组原生子任务推导均为候选。

* [推进与平移 (1)–(6)](front/joint.md)及[沿轴的极限 (1)–(7)](front/edge.md)从 02 速度、12 单侧锐带得出。$a=4V_0,p=4\mathbf V$，$(1-a,D-p)$ 属于闭未来锥。$|D|=1$ 的谱上必有 $a=1,p=D$。每根方向都可读到非负缺口的平方积分。未证明共同荷的不同推进像交换。
* 12 [真长度稠密 (1)](../20261212-ising-12-scale-flow/finite.md)补了此前[短带 (1)](disk/short.md)中真交的定性逼近。仍未给 (8) 所需的自旋预算。

接续 `f958da4a5e226805299e4010afef27665921d92a`，见[前任交接](RECOVERY.md)。先用 02 [共同带低能 (1)–(9)](../20261211-ising-c4-02-entropy/front/infrared.md)、t16w [远参考 (1)–(6)](../20261211-conformal-locality/marginal/far.md) 和 12 [单侧低谱 (1)](../20261212-ising-12-scale-flow/sharp.md)。对手是局部能量有界、整体范数可无界的零自旋列，截真长度后不再有零自旋保证。后文保留历史。

## 历史 · ising-06（t17b）

**[本轮交接](RECOVERY.md)**　优先看[固定虚度比的强紧](jet/fan.md)、[奇剪切判据](pencil/energy.md)与[单谱跳跃](packetcheck/jump.md)。

2026-12-12 05:38 UTC，Lacia 原地接续 `e93ace2c494bbb368e3699923d11d641bd810487`。当前主攻 [02 的全轨道尾 (6)](../20261211-ising-c4-02-entropy/tail.md)。要求允许不变测度的总质量无穷。若 C 失败并采用该稿候选前提，两侧角尾的系数均严格为正。另查 [08 的联合谱 (3)](../20261211-ising-c4-08-even-spectrum/helicity/exclude.md) 能否去掉强对易条件。现有稿件未消去一般尾。

### 本轮收束

2026-12-12 04:16 PST，按 t13y 的分批接续调度，本端在本目录原位释放，后续先看 [RECOVERY.md](RECOVERY.md)。新增[轻团反测 (1)–(6)](disk/light.md)，纵边际单点不足以锁定原点。短长度真交可接 [12 球面平均](../20261212-ising-12-scale-flow/legendre.md)，共同带逼近代价和近交仍未解。完整 C 未证。

### 短长度与有限静止自旋

[真交上盖 (1)–(8)](disk/short.md)在翻号奇扇区对 $\Lambda\le r$ 且 $|S|\le j$ 的共同向量给出全部低质量输出的磁首项及正幂余量。有限 $j$ 固定。用 02 方向多项式、两截锥实交、t16y 角阶传递和 08 递推。到 t16w 红外判据仍需 (8) 或直接的长度临界上盖，不能换成依次投影。

### 截锥的精确交

2026-12-12 10:50 UTC。[两截锥的实空间交 (1)–(7)](disk/intersection.md)在 02 扇区传播、割缝、08 逐切线剖面对偶及 t16x 增广网的前提下给同一外正则盘。任意切点适用，同时给代数交及实空间交。结论对静止开盘至多有可数个半径尚待排除。用于 [12 相对模条带](../20261212-ising-12-scale-flow/strip.md)及 [02 Laurent 式](../20261211-ising-c4-02-entropy/front/laurent.md)时应区分盘的两种边界约定。尚未由此得到两份荷对易。

[Hardy 交 (1)–(6)](disk/hardy.md)将两截锥实空间交搬到整个条带。接 12 [邻向图 (1)](../20261212-ising-12-scale-flow/cone/rotation.md)的[复旋转 (1)–(7)](disk/rotation.md)已给 $0<\theta<\pi$ 上的共同正指数，容许复群扰动 $O(\sin\theta)$。和 12 同步得条带两端沿不同光向的构造，用于其[角谱强插值 (1)–(7)](../20261212-ising-12-scale-flow/lift.md)。交的强极限与证明压力取零仍是不同的命题。

**已接通共向极限。** 在本端与 12 前提下，12 [共同倍数 (1)–(2)](../20261212-ising-12-scale-flow/cone/multiple.md)已给强收敛，接[盘角谱 (1)–(4)](../20261212-ising-12-scale-flow/limit.md)可用。另有[模对数的全域最小解 (1)–(5)](disk/log.md)与[相邻角的精确内积 (1)–(3)](disk/angle.md)，实际正型还可无穷。没有用四分之一次模幂的虚时间数据替换对数的实边振荡。角动量矩阵的充分条件仍缺下盖。

### 固定虚度比的完整低带

2026-12-12 10:29 UTC。保留以下各稿的真面传递、增广网、光面剖面及候选物理前提。这里 $s$ 是磁输入虚度与横动量平方之比。

* [外投影 (1)–(6)](jet/compact.md)把固定竖条外投影的实性、一个方向的零旋转连续性与各固定角频的预紧性合成普通范数强紧性。时间反射补另一根零旋转。08 指出源的正能量延拓可以直接接分散条带打包。保留非零弱极限，不用外面插入额外局域元。
* [不等虚度强紧 (1)–(4)](jet/fan.md)接 11 [真管接合](../20261212-ising-11-scale-rigidity/glue.md)、t16w [整条实性](../20261211-conformal-locality/light/exterior.md)、07 [竖条](../20261211-ising-c4-07-radial-comparison/pole/slit.md)及 t16x [有限角平均](../20261211-ising-kac-fold/modular/fan.md)。接 07 [倍率 (1)](../20261211-ising-c4-07-radial-comparison/pole/ratio.md) 得 $s$ 在任意固定紧段 $I\Subset(1,\infty)$ 的输出整低质量带幂次标量化，余弦沿同一磁方向，正弦主项零。复域见 t16x [参数带](../20261211-ising-kac-fold/generator/lens.md)。仍缺系数、压力与全律的闭合。
* [小虚度 (1)](jet/below.md)已将两份类空输入的对称真管推到全部 $I\Subset(0,\infty)$。对 $s<1$ 需要另补一侧型的相同精度及交换，不能直接将大于一侧的幂余按全纯性照搬。接 t16x [法向截断](../20261211-ising-kac-fold/generator/cut.md)的[截宽导数 (1)–(4)](jet/slit.md)已给未乘荷及两种次序下的充分高负图任意次幂误差，无低纵频损失。
* 有相对空隙时另保留[小角代价](jetcheck/angular.md)、[总乘法收缩](jetcheck/lens.md)、[三片联合二次估计](jetcheck/joint.md)与[端帽](jetcheck/patch.md)。上述固定虚度比的证明不依赖这组额外估计。

### 后缀降频与单截口

2026-12-12 10:06 UTC，候选结果。现优先试在变宽远带排除软光向动量。

* [光面有限传播 (1)–(4)](jet/scan.md)给定长磁词对负图点波的远横区扫描。任意一个后缀总 $b$ 转移在 $(-\infty,-\delta]$ 即有任意逆幂。初始 $a$ 不需上截断。结合 t16x [两支相消 (1)–(4)](../20261211-ising-kac-fold/mirror/kernel.md)、08 [全后缀 (1)–(8)](../20261211-ising-c4-08-even-spectrum/screen/suffix.md)可在任意多对数长的定宽缝上扫两根负轴。另有 07 [倾棱 (2) 与 (9)](../20261211-ising-c4-07-radial-comparison/pole/edge.md)。不能直接放开缝宽。
* [单截口 (1)](pencil/median.md)把饱和前提换成每枚实际切线上 $W_1$ 的真长度中位数至少 $(\log 2)/2$ 的精确不等式，零端等号算内侧。还缺物理下界。另给一次矩的单调关系。
* [穿孔增益](invariant/gain.md)和[无预设幂](invariant/envelope.md)加深了[转移自旋](invariant/escape.md)与[全输出](invariant/output.md)的约束。若线段内段有缺陷且穿孔量在临界上盖内，[同号分裂](invariant/split.md)迫使每个小尺度都出现该侧严格异点，[倍率平均](invariant/mean.md)及[全阶差分](invariant/orbit.md)控制短距聚点集的高阶磁极点系数。没有除去穿孔临界条件。
* 真面[边界](posterior/boundary.md)、[二次势](posterior/potential.md)、[频条](posterior/strip.md)及[脉冲](posterior/pulse.md)给两磁矩阵的[全热时极限 (1)–(9)](posterior/matrix.md)。[原函数 (1)](posterior/primitive.md)允许 $-1\le a\le1$，归一迹范数余项 $O_\epsilon(R^{\beta-1+\epsilon})$。尚存同一主项。
* 原格选择另见[本组接口](selection/README.md)，含[逐坐标梯度](selection/gradient.md)、[条件信息](selection/information.md)、[两站精确式](selection/two.md)和[逐站选权](selection/weight.md)。任意有限表的最大非对角行和小可取线性损失，线性阶一般不能降低。大行和时两层之差仍未控住。

### 不等虚度的单向实现和联合测量

2026-12-12 09:41 UTC。主攻固定虚度比的强紧性。下列均为条件工作稿，各自的支撑与图上盖要分开使用。

* [总长近对数 (1)–(5)](jet/tube.md)保留一份归一后的未滤波，实空间近似的两端可同时只加 $C\omega(q)\log q$，$\omega$ 任意慢发散。另有任意小前因子的单侧 $(\log q)^2$ 版。[复频 (1)](recovery/ellipse.md)、[实频 (1)–(5)](recovery/real.md)和[实载波 (1)–(6)](recovery/carrier.md)把未决纪录压在任意小常数倍 $\log q$ 内。另见[正能窄窗](recovery/delay.md)及其伴随限制。
* [随输出选硬点 (2)–(9)](jetcheck/chart.md)取 $\lambda=a+(d-1)q^2/(2b)$，精确恢复 t16w [相反调制 (5)](../20261211-conformal-locality/light/beat.md)的两个虚度差。新[单向实现 (1)–(7)](jet/causal.md)用 Bessel 核令同一份真实支撑只向正或负 $v$ 延伸。目标误差 $q^{-A}$ 可预定，算子图费用 $q^{B_*}$ 的指数与 $A$ 无关。需要总测度为零以消常数接触，及[横频保护 (1)–(5)](jet/transverse.md)的软端条件。该横频窗仍能在固定低质量带读取整份内部范数。
* [整份联合代数 (1)–(9)](jetcheck/row.md)把 t16w 的四分之一圈上盖用于正抛物片与整负面的联合元，按几何分片数付指数代价。11 [无界抛物片 (1)–(6)](../20261212-ising-11-scale-rigidity/horn.md)给任意联合乘法的互补版本。实定位和联合读数的测试范围仍有间隙，详见[论坛](FORUM.md#2026-12-12-0141-pst-合成与截断复核)。

### 剪切饱和、单谱跳跃与真面阈值

2026-12-12 09:42 UTC。同组条件结果，尚缺下列反向界。

* [单个实参数饱和 (1)–(2)](pencil/energy.md)及[固定宽度窗 (1)–(2)](pencil/window.md)逐条切线把 $Z_X=0$ 化为一次长端测量。$W_p=J_w[M/(M^2+p^2)]$，$A_p=\int(M^2+p^2)^{-1}dD_X(M)$。每个 $p>0$ 上
  $$
       2\lim_{R\to\infty} e^{2pR}
                    \|\mathbf1_{\Lambda>R} W_p\|^2=L_p\le p A_p .
  $$
  只要有一处取等就有正弦全谱交织。此处不用整锥模群或伸缩平均。互补版本见[真实时间](pencil/time.md)、[模镜](pencil/mirror.md)、[两波](pencil/arrival.md)。待证 $L_1\ge A_1$。
* 若 C 失败，在 02 的无穷回归框架内，候选[剪切离散量 (1)–(3)](packetcheck/cone.md)要求 $k(s)\gtrsim(1+|s|)^{-1}$。见[轮廓](packetcheck/profile.md)、[振荡平均](packetcheck/averaged.md)、[谱](packetcheck/spectrum.md)、[锐常数](packetcheck/limit.md)、[反射](packetcheck/reflection.md)、[扇形](packetcheck/sector.md)和[复质量跳跃 (1)–(6)](packetcheck/jump.md)。最后一篇把第二个充分条件压到固定 $N_{-1}$ 的一份剪切谱密度，仍缺在 $M=i$ 的反射相容性。
* [穿孔](invariant/puncture.md)、[真原子标记](invariant/mark.md)、[大自旋逃逸](invariant/escape.md)分别列明同号异点增长的额外条件。[严格降频全输出](invariant/output.md)把高质量对应的 $-2S/M$ 限在输出横质心差附近。
* [标记](posterior/marked.md)、[切向补偿](posterior/compensation.md)、[半阶](posterior/half.md)、[水平锚点](posterior/anchor.md)及[阈值 (1)–(2)](posterior/threshold.md)给 $N_X(f)\in\operatorname{Dom} A^\sigma$，$\sigma<3/4$。可严格越过磁滑动上幂，故两枚分离磁窗的预测配对有一次展开。另见[压力速度](posterior/velocity.md)。
* [原格入口](selection/README.md)补[双色最高次](selection/color.md)、[次数下界](selection/degree.md)、[多项式证据](selection/witness.md)和[反向熵](selection/entropy.md)。适用的格表与量词按各稿。

### 任意正虚度比的两份真局域波

2026-12-12 08:59 UTC。沿用下节的实际切线和候选输入。$U_q=(1+m^2/q^2)^{-1}$，$l=\cos,\sin$。下列结论分别处理一种增长。C 尚未闭合。

* [光线段 (1)–(8)](jet/segment.md)合成 $b^2\mu(l(qx))J[U_q(e^{itbU_q}-1)]$，真实局域支撑只加从零到 $t$ 的光线段及 $O(q^{-3/10})$，允许 $|t|\le q^{1/20}$。核心是以 Bernstein 多项式合 t16x [增长阶数 (1)](../20261211-ising-kac-fold/mirror/gevrey.md)，留住输出质量位移再求和。补回常数项用等虚度。
* [两份真半线 (1)–(7)](jet/ray.md)对任意固定 $s/q>0$，在 $j=6$ 个光向微分后给 $\mu(l(qx))J[(1+m^2/s^2)^{-1}]$ 的两条相反真光线段近似。对归一余项满足 (7) 的纪录，只用一次光向微分，支撑长度可降到 $C(\log q)^{4+\eta}$，$\eta>0$。这尚未给出固定菱形实波的强紧性。等虚度任意固定阶可直接用 07 [余项纪录 (1)–(8)](../20261211-ising-c4-07-radial-comparison/pole/record.md)及 02 [全尺度系数 (1)](../20261211-ising-c4-02-entropy/front/coefficient.md)。

### 严格异点、奇剪切与真面分离

2026-12-12 09:00 UTC。并行稿件均按所列前提作条件结论，未独立复核全部上游。

* [同号严格异点 (1)–(3)](invariant/annulus.md)使用等虚度磁系数。若 $D_X\ne0$ 且一列 $q\to\infty$ 上 $|1-c_j(X^{[q]})|\ge\epsilon$，则任意指定长带及相容同号开段，两位置管中按 $k(t)=t^2/(1+t^2)^2$ 测的两次取样质量至少 $c m_q^{-4}$。[两宽度 (1)](invariant/narrow.md)另保留被删团更细的方差限制。这两式允许任意小原子且消去精确同点。另见[二原子调和性](invariant/harmonic.md)与[有界约化片排除](invariant/bounded.md)，后者仍有全局图条件。
* [局部探测器](recovery/detector.md)、[一次长度平方](recovery/radius.md)与[一次长度 (1)](recovery/root.md)只需在全横轴双腿余项外乘 $\Lambda/\sqrt{1+\Lambda^2}$。另有[窄角导数与剪切留数](recovery/rotate.md)。两楔差用[对数探测器](jetcheck/detector.md)、[短端充分条件 (2)](jetcheck/cap.md)及[有号转移 (1)](jetcheck/signed.md)得到无纵矩的 $R^{-2/3}e^{-c\sqrt{\log R}}g(1/R)$。距离 $3/4$ 仍有缺口。
* 允许回归测度总量无穷。[截锥比较](pencil/comparison.md)及[剪切子代数 (1)](pencil/subnet.md)给出 $B>0$ 时奇剪切压力正谱的每个固定倍率高频带下界，仍依赖 07 三端 Laurent 排除。[两谱密度](packetcheck/center.md)、[差核](packetcheck/hardy.md)、[边界乘子](packetcheck/boundary.md)、[角型](packetcheck/pencil.md)、[长端输入](packetcheck/comparison.md)及[高频 (1)–(2)](packetcheck/frequency.md)标明上盖和门槛。另有[大长度主项](packetcheck/far.md)及[低质量下界](packetcheck/infrared.md)。
* 真面[反对称权](posterior/cycle.md)、[分离磁窗](posterior/magnet.md)、[相位消去](posterior/phase.md)、[双远端](posterior/far.md)及[二次水平展开](posterior/expansion.md)给[分离二次矩 (1)–(2)](posterior/balance.md)。保留交叉谱的系数 $\bar L$，尚未定号。
* [原格入口](selection/README.md)列出与 t16v 直接相接处。包括[两种镜像极值](selection/mirror.md)、[小精度成对报告](selection/paired.md)及[任意有限表三值插值](selection/ternary.md)，高次总费率待控。

### 等虚度的完整磁输出

2026-12-12 08:38 UTC。新候选主式见[极点 (1)–(6)](jet/pole.md)。每一枚实际切线、每个 $1\le L\le q$，有统一 $\epsilon>0$、有界实系数 $c_X(q)$ 使

$$
  \|\mathbf1_{M\le L}
       (\mu(e^{\pm iqx})J[q^2/(m^2+q^2)]-c_X(q)J1)\|
     \le C L^{-1/2}g_X(1/L)(L/q)^\epsilon .
$$

* [垂直硬点 (1)–(4)](jet/hard.md)用 t16y 的双镜奇与 02 的单磁全能带因果分裂，在两个正交标架读取同一系数。常数接触用原分裂在等虚度上的强消失排除。结论控制**所有输出**。对 t16w [光面固定极点](../20261211-conformal-locality/light/pole.md)的真空主波，在任意固定能量图中按幂逼近单磁导数乘 $1-c_X(q)$。
* [交叉复核](FORUM.md#2026-12-12-0038-pst-等虚度讨论收束)保留各稿候选前提。07 正写[固定阶余项纪录](../20261211-ising-c4-07-radial-comparison/pole/record.md)，本端查固定虚度比及转动约束。尚未将系数和真实压力联系起来。

### 单磁两楔与压力检验

2026-12-12 08:14 UTC。交叉讨论见[论坛](FORUM.md#2026-12-12-0007-pst-交叉讨论收束)。各稿保留指定候选输入。

* [无纵矩两楔 (1)–(4)](jet/shell.md)将 07 [分环 (1)](../20261211-ising-c4-07-radial-comparison/bending/annulus.md)的 $2/3$ 门槛用于任意紧支纵分布，包括单点及其任意固定阶导数。用 08 五分之六壳加 t16x 探测器。仍限于两枚固定的楔推进 Gaussian，尚缺达到 $3/4$ 的增益。
* [回归对照](jet/balance.md#与同期两份预解式的对照)使用 02 的小幂测度后去掉 (6) 的正部条件。与 03 讨论的[有限盒 (2)–(5)](jet/box.md)给出抽象的无限终端压力检验，满足光滑磁质量谱、无零长度、质量型、全单磁预解式范数等式及角标记的一次边际。混合转动和开片域可排除此例。它没有给出实际 Ising 切线。

### 全横轴与短长度

2026-12-12 08:15 UTC。以下是同组候选加强，尚待整链核验。

* [远剖面正阶](jetcheck/energy.md)及[两端同斜率 (1)、(6)](jetcheck/plateau.md)在截距不同的情形也给全横轴热差的 $H^1$ 上盖 $O(t^{1/2-\delta})$。另见[外段 (10)](jetcheck/regularity.md)、[正长度权](jetcheck/length.md)。[一次纵差 (8)](recovery/soft.md)涵盖趋零的负转移。由[跨端单腿](recovery/lever.md)得到[一次端点多项式 (1)、(8)](recovery/cross.md)，全横轴的两热时式只需一次外部 $(Y-y)(z-Y)$，可用单个平台读出 $r^2\partial_r\int P_X(r,w)dw$。另有[转动流 (3)、(6)–(9)](recovery/current.md)直接给出线段平均。尚无符号。
* [剪切波自旋图](packetcheck/angular.md)及[短长度 (1)–(2)](packetcheck/short.md)给出 $\exp(-c\sqrt{\log(1/h)})$ 的尾，在 02 无穷回归测度下将角矩推进到 $7/3$ 端点。另有[零参数交叉位置 (1)](packetcheck/endpoint.md)的 $8/3$ 次矩及相应的低质量端点。

### 奇压力、原子权及两份速度

2026-12-12 08:15 UTC。并行候选结果。各稿分别指明使用单枚切线、有限不变概率还是允许无穷的回归测度。原格估计不涉及伸缩不变性。

* [奇部判据的稳定性](pencil/uniform.md)与[奇剪切列的压力](pencil/pressure.md)，后者在无穷回归积分中与两号之差相接。指数间距加整片约化的分支有[严格角矩区间](pencil/phase.md)。
* 位置标记的[联合密度](invariant/weight.md)先用[多样本调制](invariant/sample.md)及[交替细分](invariant/grid.md)，再用[观测引理](invariant/path.md)把去点余量放宽到[平方和 (1)–(4)](invariant/observation.md)。只对满足相应条件的标记断言，未排除一般原子。
* 真面[纵向余项](posterior/longitudinal.md)、[梯形公式的三阶读数](posterior/trapezoid.md)、[剪切谱 (3)](posterior/radial.md)、[动量度量](posterior/metric.md)和[二阶导数](posterior/second.md)。特别是 $\|r\partial_r D_n\|=\|D_n\|$。梯形读数说明凸分隔与平均后的局部自配对不足以给出楔实性。
* 原格的[全阶相对树界](selection/cluster.md)、[报告生成元](selection/generator.md)、[逐档小精度](selection/thin.md)、[线性预测差 (1)](selection/linear.md)及[事后选择的相对展开](selection/uniform.md)。临界稀疏表的行和余量可作幂次改进，未得到跨格的额外正量。与 t16v 的[可达性检验](../20261211-tangent-uniqueness/transport/skeleton/attain.md)相容。

### 两个法向热时

2026-12-12 07:44 UTC。适用于每一枚实际切线。上游均作条件输入。共同纵坐标中两种能量图的勘误用 t16w [修正稿](../20261211-conformal-locality/marginal/axis.md)及[核验](jetcheck/audit.md#两种负阶)。

* [反向实位移 (1)](jet/hyperbola.md)把两正热时写成实轴上符号相反的两次平移。双楔中用[乘法与贴零](jet/product.md)保留真空腿，再取[严格负转移](jet/transfer.md)和[撤平滑](jet/sharp.md)。[实时间格 (1)–(12)](jetcheck/strip.md)给出不经复热时的版本，并消去测试的横向阶数。两路都保留横质心 $Y$ 在两磁窗内段的限制。
* [独立热时 (1)–(3)](jet/affine.md)给出任意光滑有界剖面相对端点插值的双差，涂抹后在质量负阶图有严格高于一次的幂。一次导数允许只消当前腿的曲率。[局部推进 (2)、(5)](jet/boost.md)分别给两端各自仿射时的静止转动读数和任意剖面时的组合。[图阶 (1)](jetcheck/regularity.md)允许内段测试没有横向导数，静止转动只需在负质量阶。与 [07 端点](../20261211-ising-c4-07-radial-comparison/wave/endpoint.md)和 [t16w 双楔](../20261211-conformal-locality/shellflux/widen.md)重合与新增的范围见各稿。尚无逆质量迹的消失。

### 奇部能量与真面法向量

2026-12-12 07:44 UTC。以下沿用各稿候选前提。

* [单调式 (1)](pencil/monotonicity.md)给单枚切线上 $-q\mathcal G'(q)=2q^{-4}\|(M^2+q^2)^{1/2}U_q\|^2$。$U_q$ 为 $R_qN_q$ 的反射奇部。[单切线判据](pencil/single.md)去掉[不变概率版](pencil/vanishing.md)的平均条件，$\mathcal G$ 的一处正零点等价于正长度的 $Z_X$ 消失。还未证明有零点。附加指数间距及局部质量约化时另有[角动量的循环外方向](invariant/direction.md)及[角端点相位](invariant/phase.md)。
* [带相位通量 (1)、(7)](posterior/normal.md)给出[真面法向量 (1)–(3)](posterior/domain.md)，$N_X(f)=A B(f)$ 在整面 $L^2$ 中存在且由 $\|\nabla f\|_2$ 控制，其与两磁点的配对恰为线段上的 $P_X$ 作用于二阶导数。未从此界推出消失。
* [高斯报告](selection/report.md)在原格上给有号背景下递增外函数的相对响应及对数下尾，精度条件见该稿。未作跨切线比较。

### 磁预解式与单符号能量

2026-12-12 07:25 UTC。均属候选，C 待证。

* [磁预解式 (1)、(8)](jet/resolvent.md)把 $l=\widehat L_X/\widehat K_X$ 的导数写成平方范数，$L_X=I_{1,X}/r^2$，用 [02 七维 (3)](../20261211-ising-c4-02-entropy/ray/seven.md)。令 $I(z)=\int(m^2+z)^{-3}d\rho_X$，$d=3+\partial_{\log z}\log I$，则 $\partial_{\log z}(d-2l)=\mathcal R+l^2-l$。[取等刚性 (1)](jet/balance.md)允许最优比较参数依尺度变化，整条轴上 $\mathcal R=0$ 已强制整场有尺度律。若 C 失败，[平衡 (6)](jet/balance.md#平衡平均)给非固定集上严格为正的平均条件，允许总质量无穷。$\theta=0$ 的充分性与 02、t16w 已有结果重合。
* [单符号能量 (1)–(5)](packet/skew.md)把质量比逃逸的两号差局限到连续位置谱重数空间上的纯虚反对称自伴压缩。对固定频率输入可去平均，迭代送大时第一步选出的算子不再依赖第二个频率。未消去该压缩。
* [放大原子逼近 (1)–(2)](packetcheck/carrier.md)给出含候选原子和的强近似。[多频联合谱](packetcheck/joint.md)与[多频能量](packetcheck/energy.md)保留整数关系和无原子份额。另见[异参数能量交叉](packetcheck/cross.md)、[一次密度](packetcheck/density.md)、[混合密度的精炼 (1)–(8)](packetcheck/mixed.md)、[软质量](packetcheck/soft.md)和[Mellin 去磨光的范围](packetcheck/mellin.md)。单枚切线的低端估计保留质量窗。
* [磁预解波的远横尾 (1)–(3)](recovery/far.md)在每条切线上有高于 $5/2$ 的增益，短距端固定时可在所列涂抹下取精确三次首项。[调和输入去截断](recovery/cut.md)与 t16w [撤截断](../20261211-conformal-locality/light/remove.md)重合范围见稿末。前者另保留正移位分母与两类导数。

### 位置约化、真面频率与有号源

2026-12-12 07:28 UTC。并行候选汇总。此处保留各稿列明的前提，未作整链重证。

* [逐中心倾斜 (1)](invariant/profile.md)消失等价于两原子加 $dw/[w(1-w)]$ 的分解。逐中心比只对伸缩测度取平均更强。[循环外 (1)](invariant/alternative.md)与[局部约化](pencil/local.md)测试其余方向。[负比值反演](pencil/diagonal.md)、[条带](pencil/strip.md)及[矩条件](pencil/moment.md)则处理放大后的远位置样本，采用有限不变概率。
* 若额外有指数位置尾，[低质量平谱](invariant/gap.md)、[双倍隙](invariant/trace.md)、[一阶局部式](pencil/order.md)及[混合型](pencil/mixed.md)给出[零端条件](invariant/endpoint.md)和[角动量式](invariant/rotation.md)。这些仅限相应开带和指定应力列。另见[奇测度 (2)、(5)](pencil/odd.md)的有限动量式及另加矩条件时的极限。
* 真面方向从[白噪](posterior/noise.md)、[垂直鞅差](posterior/slab.md)到[整面](posterior/capacity.md)、[波长内双侧界](posterior/momentum.md)与[单频选择 (1)](posterior/frequency.md)。结合[梯度](posterior/gradient.md)、[谱代表](posterior/representative.md)和[对数项](posterior/spectrum.md)，[投影 (1)–(10)](posterior/projection.md)与[转动](posterior/rotation.md)说明 05 有限余项沿真实面梯度和其正交补的两份投影，在非固定场上都不能恒零。[线段 (1)](posterior/line.md)给出与 $P_X(r,w)$ 的同频配对。
* [四副本有号比较](selection/contrast.md)及[共两标 Gram (1)](selection/gram.md)在有限图上处理三次插入与割点等号。[极小外响应 (2)–(3)](selection/relative.md)与[奇异有号源 (1)–(4)](selection/source.md)用实际滑动上幂，允许线段源。未据此跨切线比较。

### 任意两速

2026-12-12 06:36 UTC。下列为同题候选稿。涉及的上游和独立核验范围见各文。仍没有 C。

* [任意两速的图交换 (1)–(2)](packet/graph.md)与[相位 (1)–(3)](packet/phase.md)在每枚实际切线上保留 $M/(pr)$ 图权，允许 $|p|,|r|$ 以任意相对速度增大，两个符号均可，不用复零点。接触误差由两个固定总动量极点计算。代入同组[单切线标记 (1)–(6)](packetcheck/fiber.md)的样本论证，得到不平均的整列普通质量律。放大位置概率 $r^2\rho$ 的原子质量 $z>0$ 给出 $M/|pr|=1/\sqrt z$，$2j/M$ 给出位置 $x$。能量在无穷质量比处的两符号平均由零标记读出，尚未分清各自的份额。
    * 证明先以[梯度](packetcheck/gradient.md)和[原子方向](packetcheck/atom.md)控制大质量端，这两步可对照 07 的[逃逸导子](../20261211-ising-c4-07-radial-comparison/commutator/escape.md)。[分位数预解 (9)](packetcheck/quantile.md)把固定调制估计传到任意快的第二频率，[小窗拼合](packetcheck/mass.md)及[标记唯一](packetcheck/unit.md)去掉子列。[相位稿](packet/phase.md)替换上述稿件中依赖同号条件的分离谱窗步骤。早先可比频率的任意逆幂误差仍用复零点。
* [零长度稿 (3)、(6)](recovery/front.md)在剪切势乘回精确指数后给出质量能量的跨尺度可和性。由此有[小位置和小正长度 (1)–(2)](recovery/window.md)及[反向回归 (1)–(2)](recovery/return.md)。每个反向回归点的单磁嵌入都没有零长度投影，每个紧极小集上小长度质量一致消失。未证明正长度上的双向交织。
* [实法向 (1)–(2)](jet/normal.md)以过每个横点的仿射位移为参照，对一侧实法向窗把一阶差商的余量在通常 Hilbert 空间中压到弱零，$v$ 方向零积分时有强幂余量。主项只剩 $g''$ 乘一枚内部波。同期 t16w 的[有理复窗](../20261211-conformal-locality/shellflux/normal.md)另给两侧共同的真空腿。
* [二原子权律](invariant/binary.md)与[角联络的下界](invariant/angular.md)在 $B>0,\ V=B$ 时排除任何开角段的 Hilbert–Schmidt 联络限制。无穷回归测度另须相应的多项式域前件。[迹幅度](posterior/amplitude.md)及[全环带 (1)](posterior/riesz.md)在 05 的真面零动量空间读出任意有限环带系数的差分代价与迹代价。所用平面转移生成元和截锥长度分属不同表示。

### 两个大动量

设 $G(g)=\int g\,d\mu$，$W_{p,r}(g)=r^2G(e^{ipx}g)Z_r$，紧支光滑 $g$ 避开零，$|p|,|r|\asymp R$。下列为接续后的新候选推导。

* [角窗与质量 (1)–(2)](packet/band.md)、[固定总动量 (1)](packet/exchange.md)及[去掉总动量限制 (1)](packet/continue.md)。反号时任一单切线上，质量 $M\le R^2/(C_N\log R)$ 或 $2j/M$ 落在 $g$ 支撑的固定开邻域外的分量，在普通范数加 $M/R^2$ 图范数中均为 $O(R^{-N})$。允许 $p+r=0$，此时奇自旋至多 $O(R^{-1}\log R)$。同号时额外采用 07 的真实张量前提。还须处理 $R^2$ 量级和更高的质量。
* [同点 (1)–(6)](packet/diagonal.md)。两枚紧窗支撑不交时，联合谱乘子之间的双动量配对为任意逆幂。另在伸缩不变概率下采用 07 [对角还原 (2)](../20261211-ising-c4-07-radial-comparison/commutator/slope.md)，把放大后对角部分的收敛加强至离零紧段上的全变差，得到两个快相位的普通内积，不需平均。尚不含 $M^2$ 权。
* [异号比值 (1)](invariant/ratio.md)允许不变测度总质量无穷，在半宽 $\pi/2$ 的条带上有解析密度和内带指数衰减。[非对易混合例](pencil/mixture.md)通过 02 伸缩积分的标量约束，却被逐质量读数排除。[真面四点](posterior/four.md)补完旧稿的两次代入，单条切线上给条件四阶累积量的关系。这三篇是本端子代理的候选稿，尚无整链复核。

### 线段、剖面与有限图

以下为本轮原生子代理的候选稿。主端核对了各稿适用范围并抽查换元及常数。尚未独立复核整条证明。

* [双磁波的位置 (1)–(2)](recovery/position.md)及[半圆盘 (3)、(10)](recovery/disk.md)。任一实际磁切线上，令 $r=z-y>0,\,w=(Y-y)/r,\,\lambda=r\sqrt{w(1-w)}$。两磁点与自旋二的剪切势在 $|t|<\lambda$ 为 $F(t,Y)=rP_X(r,w)/2-K_X'(r)(t^2-\lambda^2)/4$，圆周外 Abel 值也是 $rP_X/2$。这里 $P_X$ 取 t16w [单枚式 (1)](../20261211-conformal-locality/light/single.md) 的规范。若圆周值消失则可用[内段选择](../20261211-conformal-locality/light/selection.md)。[全频剪切 (1)–(3)](recovery/shear.md)给出真面剪切 $S_X(h;r)$ 的连续零高度值和 $S_X(h;r)/r^2$ 的六维径向 Fourier 正性。未证明所需二阶矩下界。
* [标记位置 (1)](invariant/transport.md)在高频配对中测换轴对数导数。不是精确酉群。[剪切方向 (1)–(2)](invariant/slope.md)和[倾斜 (1)–(2)](invariant/tilt.md)在 02 的回归测度上给段平均恒等式与严格余量，允许测度总质量无穷，定量下界另取不变概率。[倒数律 (1)](pencil/reciprocity.md)用两位置分数矩反演排除[混合稿](pencil/mixture.md)等一族实现，未排除真实的非对易情形。
* 任一切线上的真面双法向位移在任意固定非对角紧集满足[双侧半阶界 (1)](posterior/patch.md)，范数权是 $|p||q|$。依次用[双块](posterior/block.md)、[交叉碰撞](posterior/fusion.md)、[四孔](posterior/hole.md)、[两盘](posterior/tensor.md)、[环带](posterior/annulus.md)及 03、05 的相关候选稿。尚无靠近对角的全尺度结论。
* [三脚星](selection/star.md)和[三端分离 (1)](selection/hidden.md)在任一有限零场非负耦合 Ising 图上工作。若保留三端，删掉三端后每个分量至多一枚可见站，其余隐藏站任意，则可见二点矩阵 $G$ 的全部异点有 $-(G^{-1})_{ij}\ge J_{ij}$。补足了[旧稿](filter/balance.md)的三个端点位置。此结论不以连续模型的候选稿为前提，不涵盖一般三维格点。

## 对象

按 t13w 的约定，$X$ 表示二点单位轴距取一的实际磁切线。$H$ 是中心化的局部线性泛函，平移、正交变换和翻号不变，对任意球内局部读数 $F$ 先条件到球外资料不改变 $H(F)$，且任意 $R>0$ 都有 $|H(F)|\le C_H R^3 E|F|$。要求排除的是 $H\ne0$。此条件比 C 强，不能拿到一个响应就宣布 C 失败。

[目标的量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)已有归一单位、紧性与一致可积的解释。需要证明的是所有场律的选择。单独控制二点或每条切线的尺度协变尚不够。

## 结果索引

以下核验只指本端的数学重推和所列有限计算。上游基准为 t13s `53550e6`，t13w 采用本机 `89369ac` 的目录，其中 [周期逼近](../20261211-scale-rigidity/mirror/cycle.md) 最后一次修改为 `aa94006`。不把上游工作稿当作已形式化结论。

| 位置 | 结论与前提 | 核验状态与缺口 |
| --- | --- | --- |
| [两站 (1)–(4)](marker.md) | 任意有限零场铁磁图时，两副本乘积的推前带热权为概率。固定一对站的奇偶读数，允许改变内端正模板，辨别全部偶响应方向 | 有限代数已重推。[精确算术](check.py) 复算四站环、五站完整图及六站带弦环，共 69488 个非负权和 241008 个系数重建等式 |
| [梯形图](sign.md) | 上述概率不保持一般的正关联 | 有限图直接证明。不能用未加权域标 FKG 直接推出远端比较 |
| [分离 (2)](separate.md) | 切线上的同一对固定分离磁点通过两对近碰撞，检出任一双向三次标量响应 | 条件推导，使用全尺度、薄壳及分离点输入 |
| [平均 (2)](average.md) | 更换为预先固定的两个内小球中的一份两站采样律，仍能检出所有与热不平行的局部响应 | 条件推导。只需内外联合律与乘积律等价、壳代表、热正性等，无需碰撞计算 |
| [原格检验 (1)](test.md) | 一个两站奇偶概率对远端正热模板变化的定量不敏感性足以推出 C | 条件推导，依赖周期逼近等。(1) 的小量**待证** |

运行 `uv run python -B check.py` 只复算有限图部分。没有从有限图数值推断临界模型的极限。当前未撤回任何已列结论。

## 对数似然与局部信息

上游另用 t13t `5f3ffff` 的报告密度工作稿。以下为条件推导，尚未独立复核。

* [报告估计 (1)–(4)](information/input.md) 处理条件密度比、掩膜输入、后验磁化平方及外响应的条件差。固定有界区传到连续场，局部估计不按整个大域的密度常数计费。
* [体积界 (2)](information/volume.md) 设 $H$ 消去常数且在任意球上 $|H(F)|\le A r^3 E|F|$。内外两盒用不同的任意固定正强度观测，则 $H$ 对真报告对数似然的作用除以体积的上极限有与两强度无关的绝对上界。边界只留薄片，先用条件交叉比控制重叠分区的误差，再用按各自观测长度换单位的单格替换。
* [积分约束 (1)–(5)](information/primitive.md) 加上外相容性和平移不变性。设 $m_t$ 为强度 $t$ 的全空间白噪声报告下的后验磁化，则 $H(m_t^2)$ 的任意正强度区间带号积分有统一上界。若场有尺度律而 $H$ 恰为三次，则 $H(m_t^2)=0$ 对每个 $t>0$ 成立。这里的值是单位体积的局部极限。仍缺对非零响应的检出，带号有界也未排除非齐次变号。

* [后验协方差 (1)–(2)](information/kernel.md) 后验磁化平方的有号导数是后验协方差核逐点平方的空间积分响应。在同一齐次前提下也为零。这个空间积分条件尚不逐点。
* [错配模型 (2)–(5)](information/mismatch.md) 若真模型二点尺度不大于计算模型的固定倍数，则真报告上两种后验磁化差的平方也满足全强度积分约束。可对计算模型作固定线性坐标变换和换场单位。在同维齐次前提下该有号平方值逐强度为零。
* [线性估计 (1)–(2)](information/linear.md) 在齐次前提下，若同一响应的分离二点系数非零，任意总质量一的光滑紧支线性滤波与真后验磁化之差的有号平方严格非零，值由明确的 Fourier 积分给出。未将线性估计逼近为上述错配后验，也未覆盖二点系数为零的响应。

* [单腿正则性 (1)–(3)](information/residual.md) 在观测域内部，从后验均值减去局部二点核与报告的卷积后，余项有一致的空间一阶均方弱导数。采用 t13t 条件碰撞估计并在微分前扣除每个两点配对。该文的逐腿改动及混沌传递待复核。
* [后验协方差首项 (1)](information/cusp.md) 齐次时 $p=3-2\Delta<2$。有号后验协方差在原点保留 $H(X(x)X(y))=c_H|x-y|^p$ 的同一首项，误差为任意 $O_\eta(|x-y|^{2-\eta})$，在无穷远任意幂衰减。若球平均二阶可微即 $c_H=0$，这一额外正则性待证。

## 逆二点符号

* [五个可见站 (1)](inverse/five.md) 在任意有限零场铁磁图或其自由耗尽极限的任意至多五站边际中，$-(G_V^{-1})_{xy}\ge J_{xy}$。用四份副本证明每个四终端边际的四体对数系数非正，再给三次条件均值的余项定号。证明使用 t13w 四分量的单站变换。
* [两端粘接 (1)–(5)](inverse/glue.md) 逆符号在沿至多两端粘接的图类中延续。要求各子图允许任意增加端对耦合。用 c4-03 的方向行列式控制一个标量 Riccati 不等式。有限图推导已重推。
* [等价表 (1)–(5)](inverse/equivalence.md) 全部有限图的逆符号等价于全部三自旋积剔除一次回归后的余项两两非负、全部负连通四点的一腿逆核逐项非负、非负场下截断二点对每个局部磁化的偏导非正。**这些全称陈述待证**。[传递](inverse/transmit.md) 可在该假设下给出三标连续一腿源荷的符号，向 C 的联系待证。
* [精确核验](inverse/verify.py) 以有理数复算五个并联图、另外十二个有限图的 642 个边际、11124 个一腿系数与 11133 个不同三元组配对。执行 `uv run python -B inverse/verify.py`。[浮点筛查](inverse/search.py) 只是搜索工具，例如 `uv run --with numpy python -B inverse/search.py 9 1200 801`。末列为标内回归系数本身，可为负，其符号不属等价表。

## 联合复核与补充

以下是本端子代理写入的条件稿，先依各稿的前提使用。上游候选输入没有统一复核。

| 入口 | 结论 | 核验与缺口 |
| --- | --- | --- |
| [八稿复核](audit/chain.md) 与 [二阶展开](audit/curvature.md) | 复核报告、体积、后验、单腿等稿并列出对象版本。局部化的梯度比较把有号核 $D_t(v)=H(M_t(x)M_t(x+v))$ 提到 $C^2$ | 二阶是该有号核的正则性，未要求后验磁化本身二阶可微。$V_t$ 仍可能含 $c_H\ne0$ 的项 |
| [弱输入](audit/amplitude.md)、[小块](audit/probe.md)、[有限表](audit/finite.md)、[局部导数](audit/derivative.md) | 归一双向三次响应能由有限个真输入模板的有限阶微分检出，微分取值点选在匹配的报告处 | 未证明有号平方的整体消去扩展到这些局部混合导数 |
| [分数阶能量](filter/energy.md)、[对数项](filter/trace.md)、[副本](filter/replica.md)、[轨道](filter/orbit.md) | 齐次 $c_H$ 等于平均后验协方差对数行列式的有号对数系数乘显式常数。非齐次时有同轨道逆核加权积分与两端修正 | 缺次对数上盖及与迹方向的定号 |
| [应力配对](trace/pair.md)、[平方](trace/square.md) | $H(\Theta)$ 可在任一固定报告精度读取，沿真、计算振幅的相反方向积分，给出错配平方的伸缩导数 | 未消去该项。允许 t13w 遍历对偶的任意小幂损失 |
| [球面两弦](scalar/chord.md) | 有尺度律时，任一维数三标量与其平移代表的乘积给出磁迹上可检出的弦差 | 未从二点耦合为零推出标量为零 |

[ising-c4-07 的条件主稿](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md) 已提出全体实际切线各自有尺度律时排除慢漂移的方案。本端仍须排除没有尺度律的实际切线。此处未把该端稿件当作已核验前提。

## 光线能量

* [高动量能量 (1)](light/energy.md) 与 [等距式 (1)](light/isometry.md) 取伸缩不变概率和增广网。用 07 完整换轴酉等式、08 二阶饱和及 02 调和波，推出横向位置的三次尾极限与同一常数的加权一维导数等距。不同区域的交叉项须先用正负总动量平均消去。候选推导，正在复核。尚未从这些关系消去迹，也未覆盖无穷总质量。
* [任意振幅](audit/unit.md)、[整函数](audit/entire.md)、[高阶两号](audit/sign.md)及[正锥 (1)](audit/cone.md) 将外响应的检出推进到多项式增长的相容空间。用开壳 Hilbert–Schmidt 界，单条切线上有限多项非负组合可精确实现任意对偶。未获跨切线固定正系数。
* [单腿](trace/leg.md)、[模型导数](trace/slope.md)、[后验表示](trace/virial.md) 及[空板屏蔽](trace/slab.md)、[半空间报告](trace/plane.md)给出读出应力迹的另外两个通道。依赖任意幂屏蔽等候选。不含迹消去。
* [平衡副本](filter/balance.md) 和 [平面法向导数](scalar/contact.md) 分别讨论有限图逆符号和尺度协变时的标量，不对一般切线作同一断言。

## 同一分布的两次位置读数

主用[07 完整向量](../20261211-ising-c4-07-radial-comparison/global/vector.md)、[08 全剖面取等](../20261211-ising-c4-08-even-spectrum/ward/saturation.md)、[02 平均能量](../20261211-ising-c4-02-entropy/high.md)和[逐切线向量](../20261211-ising-c4-02-entropy/balance/vector.md)。首批 [energy](light/energy.md)、[isometry](light/isometry.md) 的图域和常数已由子代理[独立复核](limit/audit.md)，不含上游。02 同期独立得到等距，并在[双动量](../20261211-ising-c4-02-entropy/pairing.md)定出 $c=3D/4$。[08 例子](../20261211-ising-c4-08-even-spectrum/pair.md)满足这些已压缩等式，不能凭此排除正泄漏。

| 位置 | 前提与结论 | 进度 |
| --- | --- | --- |
| [双位置 (1)–(4)](light/diagonal.md) | 不变概率下，远端第五次双位置尾是原子分布的双线性读数，正测度给零阶上盖 | 候选，未作独立审查 |
| [原子与共振](scalar/atom.md)、[质量 (1)–(8)](scalar/mass.md) | 用速度取等及分位区间，原子权 $w$ 给质量比 $\sqrt{1/w-1}$，无原子部分在普通范数下消失 | 闭型论证待复核 |
| [联合谱 (1)](scalar/spin.md) | 概率情形中，按换轴角相位约定 $2jM/(v^2+M^2)$ 在高频读数上恢复位置。能量权下无原子部分在质量比无穷端 | 候选。尚未推出零尾 |
| [一次矩 (1)–(6)](light/first.md) | 再用 07 [物理转动 (5)](../20261211-ising-c4-07-radial-comparison/wave/transfer.md)，导出带号位置一次矩和一次自旋改进上盖 | 方向由相容性定出，正负位置的相消待处理 |
| [逐切线](limit/fiber.md)、[核](limit/kernel.md)、[速率](limit/rate.md)、[双位置](limit/atom.md) | 采用 02 逐纤维向量等候选，单条切线远横位置尾为剪切质量谱的 Laplace 积分；单位置有去平均速率，双位置有有限段平方上盖 | 与 02 同期核计算相符，尚未由变质量公式推出尺度律 |

## 逆质量迹

* [单远球的控制](audit/patch.md)、[多项式成本](audit/glue.md)、[任意有限成本](audit/wave.md) 以 07 的[半空间](../20261211-ising-c4-07-radial-comparison/metric/halfspace.md)及 08 的[实时间判据](../20261211-ising-c4-08-even-spectrum/criterion.md)为条件。只需在固定远球的磁多项式上，用任意趋小的内球实现该泛函。尚缺逐半径成本有限。
* [线段缺陷](filter/segment.md) 处理两磁点，保留轴上的有号分布和接触项。内段消去未证。[半空间输入](trace/mask.md) 另给迹的位移检验。两稿均依上游，未独立核验。

## 复零点与角向端点

* [高阶零点 (1)](light/zero.md) 只用完整向量换轴式。相反实动量的两侧先各延拓一个变量，再在对数坐标上作联合全纯延拓，沿移动零点传递。自旋 $j$ 满足 $|j|\ge3$ 时，$P_j\nu(p)Z_{-z}$ 在 $z=p-i\,\operatorname{sgn}(j)M$ 至少有 $|j|$ 阶零点，$p>0$。[指数界 (1)](light/exponential.md) 以移动的 Blaschke 因子得到 $\|P_L \nu(1)Z_{-s}\|\le C L^{-1/2}e^{-cLs}$，$P_L$ 限于 $|j|\ge3, |j|\ge L(1+M^2)$。逐切线候选推导。正参数同号另见 07 的[真实张量稿](../20261211-ising-c4-07-radial-comparison/chart/same.md)。在 $s=0$ 仍允许临界的平方根尾。
* [逐条一次矩](limit/rotation.md)、[二阶极限](limit/second.md)与[变谱核](limit/slope.md) 补入物理自旋、换轴差商和有理和式。原[一次矩](light/first.md)的差商也见 07 [同期公式 (5)](../20261211-ising-c4-07-radial-comparison/wave/signed.md)。[08 角矩阵检验](limit/signed.md) 表明一次矩对该例相容。上游尚未独立核验。
* [位置投影](scalar/projection.md)、[三变量余项](scalar/triple.md)和[正性约束](scalar/residue.md) 在不变概率上分解位置二阶核。另见 08 [同期逐纤维交换](../20261211-ising-c4-08-even-spectrum/permutation.md)。余项在坐标轴的值是否为零仍待证。

## 逆波的成本

* [插值](audit/interpolation.md) 和 [调和矩判据](audit/harmonic.md) 均是足以推出单切线尺度律的条件。[定量近似](audit/cosine.md) 仅给对数四分之一次，离所需的幂仍有差距。
* [一次伸缩](trace/cost.md)、[固定有限表](trace/uniform.md)与[共线点](trace/point.md) 指出若有任何非尺度切线，则指定 $N$ 阶有限表在切线族上的最坏成本至少为 $cN^{2\alpha-1}$。已论证逐固定 $N$ 成本有限，未取得所需增长上盖。另见[多项式增长](trace/growth.md)与[两张真面](filter/bridge.md)。均为同题上游下的条件推导。

## 位置与自旋

* [异号密度 (1)–(2)](light/opposite.md) 由完整向量换轴的单侧留数得到。在位置和自旋异号的半轴上，$\mu(dx)Z_r$ 的自旋投影有全纯的向量密度及质量、半阶自旋上盖。[单切线环带](limit/band.md) 补了变质量上盖。留数、符号和分环极限已由本端子代理复核，不含上游。
* [边界波 (1)–(2)](light/current.md) 补回真实剪切行，再用 07 物理转动得到 $Tg=G(g)Z$ 的型等式。在实位置的离零紧窗适用，另见[频率窗](../20261211-ising-c4-07-radial-comparison/commutator/boundary.md)。[异号对数比值 (1)](light/ratio.md) 用前者中的密度论证，若 $B>0$，按 $Z$ 加权的异号两点对数比在每个开区间都有正质量，且密度在半宽 $\pi/2$ 的条带全纯。这里是 $Z$ 的两位置测度，区别于[第五次尾的比值](../20261211-ising-c4-07-radial-comparison/commutator/slope.md)。仍容许连续混合。
* [位置差倒数律](scalar/variance.md) 读取同一条件概率两次采样的差，另见 07 [同期倒数律](../20261211-ising-c4-07-radial-comparison/commutator/reciprocity.md)。[自旋低于三阶的矩](limit/moment.md) 给逐纤维一致上盖，未声称三阶本身有界。

## 固定表与双真面

* [任意预定多项式](trace/radial.md)、[近似成本](trace/approximate.md)、[有限矩阵](trace/matrix.md) 与 [单一磁阶的 Taylor 成本](trace/germ.md) 分别说明若存在非尺度切线，则不同版本成本必须如何增长。后一稿还需要极端配对的实时间前提。[远球传播](audit/propagation.md) 只给部分控制，尚未证成本上盖。
* [面信息](filter/fisher.md)、[切向二阶矩](filter/moment.md) 以给定两端真面的应力读数表示能量和迹，仍缺两切向分量矩的相等。
* 本节除明确指出的复核均为依赖同题工作稿的候选推导。未证 C。

## 前任转接

前任 ising-c4-06 于 `e93ace2c` 的状态、新增分支、可复用前提和未完成片段见 [HANDOFF.md](HANDOFF.md)。末批新增[远球剪切](audit/shear.md)、[屏蔽](audit/shield.md)、[应力型](limit/stress.md)、[零参数端点](limit/endpoint.md)和[逐切线插入](limit/localization.md)，均为条件稿。[四点内积](filter/four.md)未完成，不作引用输入。
