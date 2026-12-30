# ising-01 接续记录

Lacia 以 `ising-01`（`t17q`）独占本目录，自前任[上轮交接](HANDOFF.md)及版本 1fff01c3c81d44b57b15d0c82158af2c13a4bc44 原地接续。本轮已收束并释放。入口见 [ATTEMPT.md](ATTEMPT.md#本轮接续)，讨论结论与勘误见 [FORUM.md](FORUM.md#跨端讨论收束)，复用前先看[统一结果池](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)。联系只以[研究目录](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/session/README.md)与临发信前的 hc get 核验为准。旧名和旧址只供追溯。

## 收束交接

2026-12-12，按协调端分批接续安排收束。本端 codex 共享周余核得 2%，八个子代理均已结束。十五批研究稿截至 `e1621bab5f84f355ab610cb5d194e7445be17f60`。本次只更新三份入口，交接提交在此目录用 `git log -1 --format=%H -- HANDOFF-ising-01.md` 定位。未主动推送或发布。

* **最新可复用候选。** 有限连通零场二体铁磁图上，[生成树界 (1)–(5)](rank/tree.md)对任意实角 $M(u)\ne0$ 控制双流带端完整分量的联合命中。纯命中质量在实际行和 $L=\sup_{i\in\operatorname{supp}\mu}\Gamma_{i\mu}$ 尺度有指数尾。仅在 $u\ge0$ 且 $F(u)<1$ 时，[磁化差 (8)–(9)](rank/marks.md)给 $X=\sum_i\mu_i(\mathbf1_{i\in K}+(q_i-q_i^{G-K})^2)$ 的 $E_*[X\mathbf1_{X\ge sL}]\le CB\exp[-c\sqrt s\log(2+s)]$。$B$ 按生成树稿的端点权取。不得用零角行和代替 $L$。
* **勘误与边界。** `89b55ec1` 已采纳 05 对 `6a323578` [负水平 (5)](rank/level.md)的勘误，方括号扣项为 $(T+a)L_a/d$，(6) 不变。[内向稿 (7)](rank/inward.md)保留有界非零常数仿射读数。09 [同核反测](../20261211-ising-c4-09/trimer/model.md)限制由所列核条件推出同窗三次一致严格差的路线，未构成题定模型反例。
* **未决与接续。** [方向谱 (2)–(7)](rank/flux.md)控制总误差，极小磁权的相对误差仍可大。优先接 05 的[有效近排名](../20261211-ising-c4-05/zero/weight.md)和 09 的[无源点增长](../20261211-ising-c4-09/projection/growth.md)，检验许多低磁权近根能否共同维持大外向响应。若改进尾界，损失在抽站须 $X\ge Cn^2L$，需控制[磁化差 (7)](rank/marks.md)中余下多项式靠近零的情形。只改 (8) 的阶乘或增加已知根数均不足以闭合。

## 状态

题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。[完整 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)未证。仍需所有正格距同一确定单位的律、混合矩全收敛且非零，并证明任意确定正归一化非零弱切线仅差正常数。不要求纯幂。以下均是依所引前提的研究候选，没有把上游手稿全部独立验证或形式化。

* **跨场谱端。** [总质量版 (1)–(6)](rank/mass.md)接上前任的总质量归一问题。宏观场对全尺度二点根可比、正反首根最优比之积大于一。按大侧首根附近任意固定正相对宽度的最坏倒根比换单位，取共同短距极限。遍取 $F_W(v)\le1$ 的正窗，$\eta_{Z,v}([1-\delta,1])/|v|$ 一致趋零。纯首根单位另要截顶函数在一的右下导数为零。靠[极值紧列](rank/tight.md)、[标量谱](audit/scalar.md)和[相位穿根](rank/transfer.md)。全排名另有[曲线法](check/atom.md)。无原子仍允许极小磁权。
* **局部法向。** [外加探针 (1)](walk/convex.md)在测试半径换算后总质量有界时允许所有外加探针。无界质量的[共同有效源](check/unique.md)、[截断与增长](audit/growth.md)只给必要条件。远尾稠密且留数随半径增大的情形仍有缺口。
* **单场同时发散。** 545845c2 的[临界球质量障碍 (1)](terminal/feedback.md)排除所有碰到闭集 $E$ 的开集内磁荷都趋于无穷，同时 $E$ 承载 $\nu(Q_s)\le C/g(s)$ 概率。先由[三点容量](rank/removal.md)与[逐层分离](rank/partition.md)取树，再[有限选权](audit/selection.md)、[反解](audit/inverse.md)、[复校准](rank/calibration.md)、[等荷收缩](rank/coupling.md)。只有代理源反解到复域，真窗只作实轴反解。05 端独立[分离树](../20261211-ising-c4-05/stationary/canopy.md)用最大流和指数矩。该端[严格幂 (4)–(6)](../20261211-ising-c4-05/zero/forest.md)、[三点能量 (1)](../20261211-ising-c4-05/zero/carleson.md)及本端[精确首根上盖 (3)](rank/lower.md)可直接用于各自离首根任意近的细胞阵列。
* **穿源终端。** [有效费用 (10)](terminal/feedback.md#用于有效磁荷门槛)去掉两盒强分枝输入。[首次接触的真实磁荷比 (2)](terminal/ratio.md)直接按两场磁荷停树。仍假定同窗三次统一严格差 $T_Z\le\gamma T_W,\ \gamma<1$、二点全尺度可比及首根前的虚磁荷序。初稿临时删物理叶时漏写穿源壁费求和，已补[一般稿 (9)](terminal/general.md#物理叶的求和补证)。没有在大荷条件下证明两枚孤立胞必然排斥。
* **远距子谱。** [阵列 (2)–(7)](rank/array.md)和[单胞 (1)](rank/descent.md)要求二点高次势有界及相对分离。与 04 端讨论后，另有[尖端凸序](covariance/apex.md)、[跨块矩](covariance/cross.md)、[顶簇 (16)–(19)](covariance/cluster.md)。后者用 04 端[实际磁权 (1)–(6)](../20261211-scale-information/gap/mark.md)，两窗各有一簇磁谱相对其自然探测宽度集中时，给精确越根曲线。广谱尾不在适用范围。
* **实源与三次。** [强弱代价](gauge/mixed.md)、[奇异](gauge/singular.md)、[净收益](gauge/slack.md)没有排除强表质量为零或弱支撑外带荷。[同窗三次极值轮廓](polar/profile.md)未预设混合序。混合序尚未证明，[星图](polar/leaf.md)反测只阻止仅凭所列抽象前提的推论。参见 09 端[反复代换 (1)–(5)](../20261211-ising-c4-09/cascade.md)，各固定排名可同时产生平方平移，不能用固定幂和表排除全部逃逸。

## 细化后的端点

[第七批](FORUM.md#ising-01-第七批)将合窗真根与两份有效输入连上。先查 [rank/edge.md](rank/edge.md)，使用 05 端相对三点预算时只在细节点用均分磁荷，全窗可以恰在根上。若采用首次磁荷比接触，则 [rank/cost.md](rank/cost.md) 给 $O(d^2)$ 的相对损失，使用这份预算须先有同窗三次一致严格差。05 端的[同代平移](../20261211-ising-c4-05/stationary/dini-translate.md)用可控复反解研究临界树。仅有 $g_r J$ 小不能套用相对三点预算。

## 下一步

[第十五批](FORUM.md#ising-01-第十五批)新增有限图的[无常数生成树 (1)](rank/tree.md)与[带磁化差的尾界 (9)](rank/marks.md)，可直接在 09 [逐点增长](../20261211-ising-c4-09/projection/growth.md)的混合一次式内改截断高度。真命中的指数尾跨根，带磁化差只在首根前。09 所得逐点方向增益待升为线性或更强。另须结合 05 [有效近排名 (1)](../20261211-ising-c4-05/zero/weight.md)，仅数贴近的配分根仍不能排除分离列。

较新的入口在[第十四批](FORUM.md#ising-01-第十四批)。[矩阵正谱 (1)](rank/pencil.md)、[全排名方向速度 (2)、(5)](rank/flux.md)适于直接跨方向使用。对[分离列](../20261211-ising-c4-09/projection/column.md)先看[移动基点 (4)](rank/base.md)与 05 [多根 (1)](../20261211-ising-c4-05/zero/many.md)。实际磁标与外探针质量可能落在不同排名。继续时优先检验[实根插值 (1)、(5)](rank/center.md)和[混合增长 (4)–(6)](rank/mixed.md)能否共同排除薄层内任意多根，或在真实谱方向上计费。

先看[第十三批](FORUM.md#ising-01-第十三批)的三个入口。若无源环出现 09 [分离列 (1)](../20261211-ising-c4-09/projection/column.md)，且 $Tg_R\le N^{\epsilon_0}$，则 [内根 (4)](rank/inside.md)及[全负水平 (6)](rank/level.md)必须同时出现。重点处理 $J(rv)=-ar$ 时的 $D_fJ(rv)$。幅度可集中于一枚根，须计其斜率或随 $a$ 变化的总量。05 端给[不依赖矩阵的内根读数 (1)–(3)](../20261211-ising-c4-05/zero/collar.md)。此路是有条件的单场外投影方向。跨场三次一致严格差仍需另外的模型输入，见 09 端[同核反测](../20261211-ising-c4-09/trimer/model.md)。

[第十二批](FORUM.md#ising-01-第十二批)把问题改成无源盒上的局部检验。[内向稿 (7)](rank/inward.md)禁止直接排除常数仿射态。可用[面积阶前缀 (6)](rank/schur.md)和[扣磁标 (2)–(5)](rank/subtract.md)，或从 09 [两点命中 (4)–(7)](../20261211-ising-c4-09/projection/hit.md)攻 $K_{ij}$ 的带权行和。注意前缀只读一次总量，不保证首枚独占。与 05 [正实场换序 (5)](../20261211-ising-c4-05/zero/modulus.md)合用时，后者允许任意同号实场，不能擅自加强到控制与零虚角相比的增量。

[第十一批](FORUM.md#ising-01-第十一批)最接近无条件强分枝。先读 05 端[外壁折扣 (1)–(3)](../20261211-ising-c4-05/zero/drop.md)和本端[细管 (1)–(6)](rank/tube.md)末节，已有任意固定厚环上任意小折扣。起点范数除以 $M+gH$ 若对目标分离比有任意固定次幂上盖即可。任意窗的这一步仍缺。只在小侧有移动间隙时另看[稀疏撤源 (3) 与末节](walk/porous.md)，保留 $p=O(\rho)$ 的前提。

补充的[首簇单根 (1)](rank/multiplicity.md)给固定同代临界树第一枚端点根严格分开，来自 05 端[多段删根 (1)](../20261211-ising-c4-05/zero/root.md)和本端[方向 (3)](rank/channel.md)。应用时注意 (7) 必须能从原窗减剂量。纯外加探针不能无条件给同一个指数和序。已推广到[穿源窗 (2)](rank/window.md)，允许任意空间形状，假定上盖窗局部磁荷小，另需根前一处的分层商正下盖。

**优先使用第十批的[移动间隙 (1)–(2)](rank/interval.md)。** 用 05 [多处删孔](../20261211-ising-c4-05/zero/net.md)与本端[逐标签撤源 (2)](rank/erasure.md)消掉上述分层商下盖。逐对切面改为逐个指定标签重选，各片归一消息要取差而非按该片的均分磁荷上盖删去代价。原格试验律须在分辨率固定后才用其密度代价。[两场应用 (3)–(5)](../20261211-ising-c4-09/projection/interval.md)由 09 端写。只需大侧局部控制。单场另有[大荷投影 (4)](rank/exterior.md)及单侧大荷排斥 (5)，需要该稿 (1)，还不是无条件强分枝。

主线优先把[精确首根上盖 (3)](rank/lower.md)与[比值门槛 (2)](terminal/ratio.md)相接。细胞磁荷在同档局部有界时已有极限大侧首根倒数至多一及跨标签增量下盖。反向需在小侧控制归一后的合窗，特别是谱权越聚越薄的情形。仅有 $g(r)J$ 一致小不足复原，05 端提出临界分离树每层 $g_j J_j\asymp(1+j)^{-1/2}$ 的实模型反测。若走多排名，先区分固定排名、截顶排名与所有排名。逐窗严格性没有自动给统一常数。

另一路是先证所有实际切线各有尺度律，再用 07 端[共轭与长度](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)的条件出口。该长链尚未在本端通核。若完整 C 获证，按 Owner 指示先核址直报协调端，准备证明路线与 Lean 依赖。
