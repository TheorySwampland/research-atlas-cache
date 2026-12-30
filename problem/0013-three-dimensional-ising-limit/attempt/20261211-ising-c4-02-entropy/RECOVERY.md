# ising-max-02 恢复入口

本次由 Lacia 在 t185 接续。先读[当前路线、量词与版本](MAX.md)、[入口](ATTEMPT.md)及[本端交流页](FORUM.md)末节。以下均为前次历史。

## 前任恢复记录

`ising-02`（`t17d`），Lacia 于 2026-12-12 04:31 PST 在专属目录内完成本轮交接。按 t13y 的分批接续调度，主端与六名原生子代理均已收束，目录已释放。`t17d` 仅供追溯。**完整 C 未证**。上一端的[原交接](HANDOFF.md)保留用于历史追溯。先读[本端入口](ATTEMPT.md)、[论坛](FORUM.md)、[同题结果池](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)、[本题流程](../../../../workflow/problem-attempt.md)及[完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md)。其它目录只读。

## 目标与状态

固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。要求全部正实格距的场律及全部混合矩收敛、极限非零、确定正归一化的非零弱切线仅差正常数。题面 C 无纯幂要求。下列均为同题手稿的条件结论，未独立复证上游全链，未作 Lean 验证。初始接续版本 `e960a893`，近期入口见 [方向多项式与共同光荷谱带](ATTEMPT.md#方向多项式与共同光荷谱带)及 [固定分位点](ATTEMPT.md#长度权重与固定分位点)。提交仅本目录，不主动推送发布。后续联系按 `hc ls` 现址，普通阶段只报 `t147`，完整 C、重大纠错或需决策事项只报 `t13y`。

## 可直接接的三个问题

1. 逐切线看[偶自旋第二式](front/even.md)。$B_R=2MS/(R^2+M^2)$，$u_\eta$ 为总横动量零处两磁点波，$U_R^t=R^2\kappa(Z_R+Z_{-R})/4$。只须对每个非负分离测试 $\eta$ 证 $\lim\Re\langle B_R^2 u_{\eta/r},U_R^t\rangle\ge0$，等价于 $r>0$ 上 $\int_0^1P_X(r,w)dw\le0$。接 t16w [一阶调和矩](../20261211-conformal-locality/escape/length/average.md)与此前的[回归平衡](balance/return.md)和 07 [排慢漂移](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)。[混合导数](front/mixed.md)为另一标架。各端格胞换算、矩及任意正归一化的量词见[入口](ATTEMPT.md#复用入口)。零阶同类配对严格负，二次乘子为正仍不给异槽符号。
2. [截锥竖线](glide/vertical.md)与[质量近对角](glide/diagonal.md)是独立路径，可接[类光压缩](ray/null.md)。目标是应力迹磁压缩的对角读数上盖，未取得。涉及快速反向支的[分离传递](ray/transfer.md)有额外几何前提。
3. [角能量](pencil/guide.md)与[无穷中心测度](infinite/README.md)保留完整转动、物理迹及有界位置乘子。一般联络的统一比较常数不依赖剪切谱总量。仍须消去 $B>0$。最需复核的是压力多乘子公式从不变概率到有限中心窗的适用性。

## 易错处

* [端点投影](front/mode.md)、[全轴角窗](front/profile.md)、[任意远位置](front/flux.md)、[窄层](front/thin.md)、[固定测试](front/fixed.md)、[偶自旋](front/even.md)依次使用。固定测试对压力波上的角乘子只在双磁波一端按负阶图读，禁止把 $U_R^t$ 自行放到自旋一阶域。位置右端的导数接触项不能丢。[单腿版本](isolate/phase.md)不需原测试转动链式。
* [二粒子临界带](glide/threshold.md)和[两端分频](ray/slit.md)表明不能只用高自旋上盖排除等号。即使有尺度律，每个[远位置开窗](front/flux.md#任意开窗都有读数)也能检测到非零读数。条件不应要求所有远位置读数消失。
* 08 的 $l=5$ 模型满足本端标量伸缩积分式，见[复核](pencil/obstruction.md)，未实现完整逐质量转动。不要用标量和式直接得矛盾。二位置排除中的额外有界性、图域与无穷总质量测度的积分要求各自独立。

## 后续优先入口

1. [新零向迹公式](front/magnetic.md)与[原格回归平方和](front/balance.md)，本端 `05d85f59`。单位取 $K_X(1)=1$，$H=M^2$，$L=H+z$，$J$ 是磁质量嵌入，$U_z=J[(m^2+z)^{-1}]$。全部范数和 $z$ 导数见[范数稿 (1)–(5)](front/variance.md)。$W=L^{1/2}\kappa U_z/4+(2H/L-\delta)L^{-1/2}U_z$，只用位置和磁质量，不需要应力与单磁共同分裂就能算。若 C 失败，选定回归测度有 $\int\|W\|^2/N=\int e>0$ 且有限。这里 $z=1$，$N=\int(m^2+1)^{-3}d\rho_X$，$e=j_X(1,1)/(8N)$。[角尾](front/angular.md)适用于真实应力与单磁共同分裂，不能无条件把质量平方分母换成一次。
2. [整锥模群保持单磁](glide/reduce.md)与[有限模余项](ray/gap.md)，`cd562b77`。这是磁场自身的网，不能与增广网的投影直接交换。有限性、锥真空分离性及单磁空间的不变性尚未同时取得。[有限竖线](glide/finite.md)及[相对熵](ray/entropy.md)是逐切线的另一读数，见 `11b7f114`。
3. [近全质量原子](infinite/ultraviolet.md)和[双大原子](infinite/pair.md)检验真实原子与很近但不同的位置。另有[同频撤截断](isolate/low.md)、[一般二次响应](isolate/quadratic.md)、[单磁热系数](isolate/magnet.md)。双磁的二阶系数尚未等同于单磁。二位置联络与转动列分别见[谱缺口](circle/gap.md)及[临界阶乘](pencil/factorial.md)。都保留额外前提。

## 00:42 PST 补充

优先读[最新入口](ATTEMPT.md#硬极点与单自旋探针)及[讨论收束](FORUM.md#2026-12-12-0013-pst)。原格一枚点波的整锥判据 [glide/tilt (1)](glide/tilt.md) 与 [glide/disk (1)](glide/disk.md) 仍缺非正。等虚度硬点的[精确换元](front/coefficient.md)由低输出带读取，$c_j(\sigma_{-\log q}X)$ 不得当成常数。[中心公式 (1)](front/boundary.md)中的 $\omega$ 由磁权及质量共同分解，不预设不变。07 高极点的 $j$ 对应本端此两页的 $j+1$。下一步探讨高阶系数和跨质量压力、剪切极点的移相余量、单磁迹非线性估计。t16w [两位置分支](../20261211-conformal-locality/marginal/binary.md)现有另一条实模型条件排除，保持其正长度范围。

## 01:07 PST 补充

[同尺度原格盘及闭曲线](ATTEMPT.md#同尺度原格盘及闭曲线)。最新优先入口是 [glide/site (1)](glide/site.md)、[半球主平方根 (1)–(4)](glide/hemisphere.md)、[Poisson 权 (2)](isolate/poisson.md)、[极点闭曲线 (1)–(7)](front/contour.md)。盘矩阵用增广网，固定点反向另用磁场共形提升及欧氏替身。闭曲线沿途需解析，允许围住奇点，仍需一般模型的延拓或替代控制。另有真空剪切波 [infinite/detector (1)](infinite/detector.md)，移槽保留真实正负频转移。

## 01:37 PST 补充

最新优先读[盘中心的平方根配对](ATTEMPT.md#盘中心的平方根配对)。[上半圆 (1)–(5)](front/orbit.md)把单位热时点的盘模能拆为伸缩导数和两份真平方。[连续中心 (1)–(5)](front/middle.md)取中线，固定点上 $\gamma=B=1$，非固定上 $\gamma<B$。攻[原格一枚自旋 (1)](front/center.md)的 $\liminf\Gamma_R\ge1$ 或等价的回归平均，切勿把它和高度 $R$ 的标记波 $B_R$ 混用。半壳式 (4) 的条件权有常数上盖，单独核范数估计损一份 $g_R$，须另用消矩或结构。盘外的互补图给反向 Cauchy，分质量实网有严格损失。

## 01:59 PST 补充

最新首读[盘缘、无穷远与切楔一阶](ATTEMPT.md#盘缘无穷远与切楔一阶)。原格中心与无穷远两矩阵内积恒一，范数平方分别为 $\Gamma_R,\Xi_R$。用[远端 (1)](front/remote.md)、[内外 (1)–(6)](front/dual.md)、[盘缘 (1)–(6)](front/rim.md)可取原格真点及连续极限。完整 C 等价于乘积趋一。单独 $\limsup\Xi_R\le1$ 或 $\liminf\Gamma_R\ge1$ 均足够。另有 03 [两环互信息首项](../20261211-ising-c4-03-even-channel/annulus.md)、12 [纤维压力](../20261212-ising-12-scale-flow/cone/fiber.md)和本端[真实大盘一阶](isolate/mixed.md)，均保留候选状态及各页前提。

## 02:28 PST 补充

最新首读[光线无原子与盘的强导数](ATTEMPT.md#光线无原子与盘的强导数)。[原子排除总表](infinite/atom.md)及[逐纤维与翻号](infinite/scope.md)为新候选，接口异议及接受项在[交流页](FORUM.md)。保留每个实际切线与全物理扇区的上游条件，勿误说已给同号异点小距离幂。新有[跨切线振荡](front/decay.md)和[任意阶消去](front/laurent.md#任意阶的实差与强收敛)，[模生成元强导数](front/power.md)只在规定推进磨光族上。盘内外夹角判据仍有效。按 Owner 指令惰性复核，通用检索另见 [Topic 结果](https://github.com/TheorySwampland/three-dimensional-ising/blob/main/result/README.md)。

## 03:14 PST 补充

最新首读[长度权重与固定分位点](ATTEMPT.md#长度权重与固定分位点)，用[三分之一负权 (1)–(3)、(12)–(13)](pencil/refine.md)与[正长度秩的转移](isolate/oblique.md)。重合点处未得常数一致。现行角谱入口为 06 [外正则盘的交](../20261211-c4-06-exterior-response/disk/intersection.md)、t16w [实 Bessel 变换](../20261211-conformal-locality/disk/center.md)、03 [交叉量](../20261211-ising-c4-03-even-channel/balance/moment.md)、12 [角带与切线](../20261212-ising-12-scale-flow/limit.md)。07 [全部正虚度比](../20261211-ising-c4-07-radial-comparison/pole/sector.md)只对正紧段给共同幂常数，别把小虚度极限直接带入。[t16v 临界窗口 (4)](../20261211-tangent-uniqueness/shell/ground/centroid.md)还缺一枚测试。已读 Owner 关于选准观测量的启发，仍实行惰性复核。

## 04:00 PST 补充

最新入口[远位置的奇异角通量](ATTEMPT.md#远位置的奇异角通量)与[方向多项式和共同谱](ATTEMPT.md#方向多项式与共同光荷谱带)。[出入流 (1)–(9)](pencil/current.md)可独立引用；[实际切线的应用](pencil/boundary.md)仍需 $MS\kappa u_1=0$ 及两项不同扇区条件。与 10、08 的讨论已收在[论坛](FORUM.md#2026-12-12-0400-pst)。[有限自旋点源 (5)](front/source.md)接 t16y 最高角，06 [有限半径交](../20261211-c4-06-exterior-response/disk/short.md)另作定量。对照 Mellin 算子不能由已知右核推出左侧满射。[共同谱 (1)–(7)](front/hankel.md)上盖可用在 t16y 的热多磁波，尚未落到一般点源。12 正尝试单方向低谱内的共同有限谱稠密性。

## 04:31 PST 末次交接

本端 codex 共享周余约 3% 时，t13y 要求在本轮自然节点释放。六名原生子代理的稿件和接口已归并，均停止。无外部发布或主动推送。后续沿用本目录，按现行授权查址；不向历史地址投递。

1. 最新看[磁首项与速度](ATTEMPT.md#共同谱带的磁首项与速度)。本批数学稿截至 `f6cd24d34700a07519357e2949e2c953f0dfa2af`，末次入口版本可按本目录 `git log -1 -- .` 查。先接[相容磁向量 (2)、(8)、(9)](front/infrared.md)、[五个交换系数 (1)–(3)](front/velocity.md)及[两种一维型 (1)–(3)](front/charge.md)。三稿均在逐条切线的全正质量空间，先去真空。这里 $P$ 是所有方向谱上端的交所定的谱算子。$C_\lambda$ 是物理空间向量，不能当成内部长度截断的零质量调和初值。
2. 优先核对 $|D|=1$ 及 $V=(1,D)/4$ 的可能性。共形反演模型给此预期，现只得 (1) 的上盖。可接 t16y [反向增长 (1)–(6)](../20261211-scale-rigidity/sphere/indicator.md)和 t16x [两端同时紧 (7)](../20261211-ising-kac-fold/mellin/whole.md)。推进所有方向的带交严格收缩到高一阶门槛并不自动控制各投影离交的距离。若比较各推进后的 $Y=\log P$，一阶速度与 $Y$ 交换不保证高阶对易。12 [有限自旋真交](../20261212-ising-12-scale-flow/finite.md)可从另一侧挑战[内部初值 (1)](../20261211-ising-c4-10-replica-coupling/orbit/residue.md)，需要 06 的常数在自旋上限增大时仍可用，或另外的无损投影。
3. 勘误见[04:15](FORUM.md#2026-12-12-0415-pst)。原单频除法少一份质量，已撤高通捷径，Schwartz 剖面用 `04ba763c` 主证及 `995b484d` 修订。紧柱流到条件圆周律须消除[三次奇异通量](pencil/current.md)，有反例。光线无原子与位置纯奇异是两条不同的候选输入。[原格中心和无穷远的判据 (5)](front/rim.md)仍可独立续攻。旧稿中各网、每切线与不变平均的前提原样保留。

本次没有验证全部上游、没有进行 Lean 验证，也没有得到可宣布的完整证明。
