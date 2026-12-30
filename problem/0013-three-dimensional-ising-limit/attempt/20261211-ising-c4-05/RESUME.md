# ising-05 接续记录

2026-12-12 UTC，Lacia。独占目录为本页所在的 `20261211-ising-c4-05/`，本轮 `ising-05`（`t17f`）已按协调端资源调度收束，旧地址只供追溯。前任 [交接](HANDOFF.md) 只供追溯。[入口](ATTEMPT.md)和[交流](FORUM.md)中第七批以前保留了并行路线。仅在本目录写入，逐批按自身路径提交，不主动推送或发布。下一端先读根及相应仓的 AGENTS 和本仓 problem-attempt 流程。Owner 的持续和额度指令以现会话为准。跨端核实 [Swarm](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/session/README.md) 与实时地址，先查后发。

## 目标与状态

[题定 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md) 待证。固定三维最近邻单位耦合、精确临界、零外场、无限体积自由态。要一份只依格距的正单位，在所有正实格距趋零时给非零场全律及全部混合矩收敛。任意其他正单位下非零弱切线只差正常数，无需纯幂。[量词换算](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)和[结果池](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)保留跨端依赖。下列新结论均是采用所引原格、切线和投影输入的候选数学证明，未形式化，未独立核查全部上游。

## 2026-12-12 末次交接

最后一批研究稿为 `80b6e9bf5b74dc9bff63ae511dc473fcf55a6bd6`，[分盒 (1)–(6)](zero/subcell.md)。交接页与入口另作末次目录提交。本端及全部子任务均已收束，未另开 hc 主端、数值批次，未主动推送或发布。`t15j`、`t17f` 及本页早期通信记录中的地址都不要作现行收件人。后续获分配者只按当时授权和地址工作，按需复核具体依赖。

1. **本轮最有用的结果**在 `001e58fe` 的[最高次项](zero/minor.md)、[多根](zero/many.md)和[外向权](zero/weight.md)。量词见本页[第十九批](#第十九批)。先看 09 [指定壁的面积式](../20261211-ising-c4-09/projection/area.md)与[分离盒列 (1)](../20261211-ising-c4-09/projection/column.md)。原格非负 $v$ 严格在首根前，支于 $Q_{R/8}$。$J(v)g_R\le N^{\epsilon_0}$，$\epsilon_0$ 足够小。若 $N$ 个按序分离位置的虚磁化都超过 $d\,g_{\lfloor R/(20N)\rfloor}$，异常必须由大量内根共同承载。切线版在几何与幂次均留余量下先固定 $N$ 取格极限。这里是蕴涵，未构造这种异常。
2. **分盒传递**对上述原格窗取 $K=N^\delta$、$0<\delta<\kappa/3$，存在边长 $R/K$ 的子胞仍有 $\gtrsim N^{\kappa-3\delta}$ 枚正倒根贴近一。其绝对误差界见[分盒 (3)](zero/subcell.md)。按 $g_{R/K}J(yv)$ 小选较早剂量 $y$，(4) 的误差含 $1-y$。主要依据是每次二分对角压缩的弱主序、整张网格壁的一次相位控制及跨胞压差。没有给出不同窗口间根向量的共同实现。
3. **尚待解决**的是根数与外向权的共同内缩。第十九批的异常排名不必和子胞并表逐枚对齐。$K$ 增长时不能把 (4) 的 $y$ 自动提高到 $J(y_*v)g_R=c_*$ 的 $y_*$。可先在随机网格上研究带 $\mu$ 标的跨胞压差导数，检查能否在受控的根距带内传递 $\sum D_\mu(\lambda_j^2)/(1-\lambda_j^2)$。另一入口是 09 的[无源点增长 (1)–(2)](../20261211-ising-c4-09/projection/growth.md)及 01 的[真命中树 (1)–(2)](../20261211-c4-01-dilation-order/rank/tree.md)。未取得[初始壁费用](zero/drop.md)的无条件上盖或跨切线的尺度选择。
4. **勘误和限制**。01 [负水平 (5)](../20261211-c4-01-dilation-order/rank/level.md)早稿漏因子 $(T+a)/(p+a)$，已在 `89b55ec1` 修正，(6) 不变。不同水平可以全落在同一支上，多根结论独立依赖双流同时命中。01 [基点](../20261211-c4-01-dilation-order/rank/base.md) 的 $y$ 是剂量平方，本端 [第二根](zero/second.md)、[多根](zero/many.md)、[分盒](zero/subcell.md) 的 $y$ 均为剂量。真命中树界不自动包含余图磁化差平方。历史撤回见[交流页](FORUM.md)，特别不能把每一小球归一荷趋零当作总荷可复原，见[平方和反例](stationary/dini.md)。

## 最短读法

* [任意壁](zero/README.md)给非负虚源 $v$ 在首根前的全正相位和给定图样条件消息。所付为对壁距离二点根加权的均分磁荷 $\mu_v(dx)=v(x)\int_0^1 DJ(tv)[e_x]dt\,dx$。不要求共同首根余量。先前清洁环限制已经去掉。01、09 均曾初核。用[标记估计表](zero/estimate.md)选有源二点或方向导数。
* [临界流排除](stationary/canopy.md)在 09 分离树上以等荷反演与 Pick 导数矛盾，01 [有限选权](../20261211-c4-01-dilation-order/audit/selection.md)有简化。由此[严格幂 (4)–(6)](zero/forest.md)和[摊平 (1)–(8)](zero/carleson.md)允许异尺度标签，接 01 [极限荷](../20261211-c4-01-dilation-order/rank/lower.md)。不能把 $q_D=J(v|_D)$ 当成可加质量。
* [复原](stationary/restore.md)要求非可加荷的相对三点和小。[反例](stationary/dini.md)在平方和发散时使所有细分后的极限可加荷为零，整窗仍有固定正荷。固定一条切线的同代平移树，[谱端](zero/edge.md)给 $I_k=|v_k|$、$L_k=I_k^{-2}\to\infty$ 时 $L_k-\lambda_i(v_k/I_k)^2\to x_i$，$\sqrt{L_k}$ 倍归一磁谱在该坐标收敛至离散 $\tau$。由下列第十三批结果，每个固定排名单纯且有正权。$J$ 的极点与配分函数的零点应分别计数。
* [外测试 (1)–(6)](zero/visible.md)和[双壳 (1)–(4)](zero/vary.md)在具有空隙的几何内排除有界整荷下去掉局部配分的商趋零。对变化切线也成立。关键是每个固定深度的分母比下盖，不能对无限多盒的条件消息直接取乘积。01 [同排名比较](../20261211-c4-01-dilation-order/rank/transfer.md)及[细胞端点](../20261211-c4-01-dilation-order/rank/edge.md)是可对接处。未证任意两切线的同窗三次严格差，也没有从单场反例推出跨场接触。
* 另一途径见[单磁窗](speed/README.md)、[两极限](energy/phase.md)、[次数二的余量](energy/allowance.md)。径向频率单独逃逸，即使固定尺度律也可与角项抵消。07 的单轴旁观表示、t16w 的双 Bessel 反测及真面压力所需的相位次序见[讨论](FORUM.md#2026-12-12-0813-utc-讨论收束)。未取得符号。避免重做纯标量压缩比较。

## 第十三批续证

[局域单流](zero/obstacle.md)与[整张试验律](zero/net.md)是新的主要输入。按 01 的[逐标签消去](../20261211-c4-01-dilation-order/rank/erasure.md)及本端[有号版](zero/signed.md)，在该处局部上盖前提下可处理相交网格。用[定排名](zero/rank.md)将每个固定 $i$ 的谱端都提升到单根和正磁谱权。第一簇单纯性也有 01 的[斜率证明](../20261211-c4-01-dilation-order/rank/multiplicity.md)。下一步看两场共同端点时的相位次序和一般接触的有效密度。

## 第十四批与后续

[外图的自由截断](zero/README.md#外图的自由截断)接 01 的[通断试验](../20261211-c4-01-dilation-order/rank/tube.md)。首根前任意非负实格表 $v$ 支在 $Q_r$。$D(s)$ 是 $e^{i\sigma(v)}$ 给外壁的条件期望的一次范数，$A(s)$ 为其上确界，$H=MJ$。[越一层 (1)、(3)](zero/drop.md)给任意固定 $p>0$ 的 $A(L)\lesssim_p M+g_LH+(r/L)^pD(2r)$，$L\ge4r$，$r$ 充分大。关键的带端整根保护内域见[外壳 (1)](zero/moat.md)。01、09 共同讨论了支撑与相位要求，参见[交流](FORUM.md#ising-05-第十四批)。

1. 缺少任意移动窗的起点费用。目标 $A(4r)\le C(M+g_rH)$。01 [局部条件 (1)](../20261211-c4-01-dilation-order/rank/exterior.md)成立时已有该上盖，能接远投影、两点排斥及 09 的[饱和插入](../20261211-ising-c4-09/projection/mark.md)。09 [逐片 (1)](../20261211-ising-c4-09/projection/reveal.md)给相位费用。另查虚角带权双流根在无源环中换端点，单站 $q$ 即虚磁化，目标 $q_y\lesssim g_r^2J$。近首根时不能只保截顶后的上盖。
2. 仍追踪全律 C。完整 C 若成立按现行地址直报协调端，并列清核验和 Lean 依赖。普通阶段与恢复入口只报副端。

## 第十五批

[复协方差 (1)–(6)](zero/modulus.md)是本批主结论。允许同号实场任意大，虚角逐站绝对值受原图首根前的非负表上盖。交换实标记分量和带端协方差分量的顺序即得逐项上盖。不声称混号实场。[角速度](zero/angle.md)给沿一实射线的速度、相位及低方差估计。[四标交换](zero/disjoint.md)与[磁荷计时](zero/turnover.md)可配合 01 [删图](../20261211-c4-01-dilation-order/covariance/deletion.md)、[扣项](../20261211-c4-01-dilation-order/rank/subtract.md)及 09 [面积](../20261211-ising-c4-09/projection/area.md)。09 已有接续端，联系前更新地址。主要悬点是 $K_{ij}=\Gamma_{ij}-J_{ij}^2/(4 h_i h_j)$ 在分离列上的行和，其中 $h_i=D_iJ$。有 $K_{ij}\le-D_{ij}\log H$，$H=MJ$。沿实场已解的模比较并不自动给出这一行和。

## 第十六批

优先看 [外窗 (1)–(5)](zero/aperture.md)和[正倒根 (1)–(2)](zero/surplus.md)。在 09 [盒列 (1)](../20261211-ising-c4-09/projection/column.md)的假设下，$v\ge0$ 支在 $Q_{R/8}$，$F(v)<1$，$J(v)g_R\le N^{\epsilon_0}$。若 $N$ 个分离尺度位置都有 $q_i\gtrsim g_s$，$s\asymp R/N$，则存在 $u=\tau v$、$\tau\in(0,1]$ 及放大盒列上一张非负子窗 $f$，以 $m=|f|$ 计有 $K_f\gtrsim N^\eta m$，$G_{ff}\lesssim m$。仍有 $J(u)g_R\gtrsim1$。按 01 [扣单标](../20261211-c4-01-dilation-order/rank/subtract.md)，$K_f$ 以任意标强的扣项为极小，取真实 $1/J$ 后 $H(u+zf)$ 的正倒根中有超过 $M(zf)$ 同排名及 $1/g_l$ 严格幂的项。归一和取限次序见两稿。须再排除该情形。09 接续端和 01 仍各在推进，发前查现址。

## 第十七批

[剩余谱](zero/residue.md)与[近层](zero/collar.md)把上一批同一份探针的异常转到磁分子第一根开始的窄层。$F(v)<1$，$J(z)=J(zv)$，$U_a(z)=q_f(zv)-(D_fJ(zv)-m)/(J(z)+az)$，$m=|f|$。01 [水平 (1)–(6)](../20261211-c4-01-dilation-order/rank/level.md)给任意 $a\ge0$ 的谱。先看[负支 (1)–(6)](zero/negative.md)用原模型在所有 $J(\rho)<0$ 区间上的两份精确积分，还缺 $D_f J(\rho v)$ 的有限预算。留意所有导数均沿 $f$ 在当前剂量加角，不再乘 $\rho$。下一步 $s=z^2,\ L=J(z)/z,\ Q=q_f(zv)/z,\ R=(D_fJ(zv)-m)/s$，接 01 实水平 $c$ 下 $Q-R/(L-c)$ 的分式。$c=L(s_0)$、$s_0<0$ 时多出一枚实场极点，尝试以实场耗散控制其余谱。以上是两场比较尚需的原格步骤，未由此得到同窗接触或 C。

## 第十八批

见 [正水平与第二根](zero/README.md#正水平与第二根)。核心为[第二根 (1)–(5)](zero/second.md)对同一外窗的两种扣项，由 09 [联合命中 (3)](../20261211-ising-c4-09/projection/hit.md)交换端点。对给定 $N$ 盒异常列，$1-\lambda_2(v)\lesssim g_R^2|v|\sqrt{m/A}$，$\lambda_i$ 是正根倒数，$A\gtrsim N^{\eta_1}$。若较早剂量 $J(yv)g_R=c_*$，另有 $1-\lambda_2\lesssim (1-y)g_R\sqrt{m/A}$。后续以无对角外窗的最高次项测同一根的多片同时命中。

## 第十九批

优先看[多点命中与可见排名](zero/README.md#多点真命中与可见排名)。这是第十六批以后最强的计数结论。对 09 [分离盒列 (1)](../20261211-ising-c4-09/projection/column.md)的异常试验，真命中的一次量至少为 $N^\eta$。[最高次项 (1)](zero/minor.md)去同站真空项，结合盒序上的集中或分散，得[多根 (1)](zero/many.md)。对同一份外窗，逐站在指定 $q_i$ 截顶，任意删 $N^\kappa$ 枚内排名，按 01 [方向速度](../20261211-c4-01-dilation-order/rank/flux.md)计价仍有[外向权 (1)](zero/weight.md)。$\nu_j=D_\mu(\lambda_j^2)$，$a_j$ 是 $J(zv)/z$ 的第 $j$ 枚谱质量，$\nu_j\ge N^\rho|\mu|g_R^2 a_j$，且按 $(1-\lambda_j^2)^{-1}$ 加权后余量总和仍超过 $\sqrt{|\mu|}$ 一个严格幂。尚不能排除总磁权极小的这类局部根。当时 01 在查逐站平移，09 在查混合一次导数。后续进展以各自入口为准。
