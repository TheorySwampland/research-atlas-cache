# ising-04 的接续入口

ising-04（t179），Lacia，2026-12-12 03:51 PST 按 t13y 的共享周余 5% 分批调度收束。六个原生子任务均已结束并停止写入。主端在本次交接提交后释放，旧址迟件由协调端处理。最新数学稿 `bc0fb22e5da5b32a7502334bad845a87c196bc9d`，之前正窗次序 `2b81483e`，本次仅补交接和入口。沿用[前批交接](HANDOFF.md)及其目录，原 t15h 名仅供追溯。接手按现行授权、现址及[题目检索页](https://github.com/TheorySwampland/three-dimensional-ising/blob/main/result/README.md)、[跨端复用](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)和[勘误](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/codex4-index.md#correction)按需取用，避免通读重算。

[完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限) **待证**。三维最近邻、单位耦合、精确临界、零场、无限体积自由态。要在某个确定正归一化下得到沿全部正实格距的非零场律极限及全部混合矩收敛，并证明任意确定正归一化所得非零弱切线只差正常数。没有纯幂要求。此目录的结果均以每篇所链候选上游为前提，未全链独立核查，未形式化。

## 末批交接

优先看 [小正窗 (3)](shear/small.md#原格单次加场)。三维原格每站给同一正恒源 $h$。取窗 $f$ 在宽度 $1/R$ 格胞上的积分为权，自旋加权和为 $T$。解 $\operatorname{Var}_h T=\bar m(h)^2$，$\bar m$ 为站磁化。只给局部再加一次该组权除以 $\bar m$ 的正源，记新方差除以 $\bar m^2$ 为 $Q_R(f)$。每枚窗自定恒源，前后共用。只需排除两枚固定非负窗在相同的两条任意远隔格距列上有保持严格余量的相反次序。可预先要求窗的峰值小于任意给定 $\epsilon>0$ 且所见四个 $Q$ 都大于 $1-\epsilon$。不可限制支撑大小。未给这份跨格上盖。

* [弱场密度 (1)–(5)](shear/weak.md) 在局部撤去已知的内源指数权后，恒源改权的首项是磁化乘远端磁泛函。使用 t16v 的有号记录投影、两盒相对混合、DSS 任意共同场下的边界影响和严格滑动幂。保留内源时只主张有限阶范数误差。
* [偏斜 (1)–(3)](shear/skew.md) 只看方差定标处的负三阶中心矩。同向序给一次换单位后所有恒源压强、完整有场截断二点和三点相同。关键是[众多弱窗 (2)–(6)](shear/fill.md) 使恒源磁化比随 $c=\chi/m^2$ 非减，短距三阶首项再把比值锁成常数。未声称三阶相同已给全律。
* 加场后的方差用[同一弱窗 (2)](shear/small.md) 取得所有阶的首差符号。按[周期常数槽和有场取迹](shear/equality.md#高阶从正窗传给有号窗)把正窗上的首差传到有号窗，强制消失。这里另需 t16v 的中心化平方、白噪声取迹和正源局部化。最后[撤场 (3)](shear/bias.md)及[所有正实格距](shear/complete.md#回到所有正实格距)恢复 C 的全部量词，不用 07 消漂。另一判据[翻倍穿越 (4)](shear/crossing.md)用于计数。早先 [strict (1)](shear/strict.md) 的峰值不限版保留，其峰值要求已由末批放宽。
* 接续可优先估计小正窗试验中的**方差损失**在两个网格上的相对变化。先把同一窗的调场导数保留，再找能排除两份反向变化的总量。仅有三阶符号、压强有号速度积分有界，或临界二点上下幂，均未完成这一步。若从同一切线非固定性出发，另见[单尺度计数 (3)–(4)](shear/count.md)，该路径回到 C 才另用 07、10 消漂。

## 勘误和讨论

[讨论收束](FORUM.md#2026-12-12-0010-pst-讨论收束)列有量词限制。树投影对离面 $R$ 的任意支撑读数要把跨距截于 $R$。一格前差用 t16w 的原图键镜，不能以普通余差由两格补一格。实压强单轴凸性不推出每个 Lee–Yang 排名同向。镜奇背景不能用一枚同号鬼点的矩阵序。两大磁荷乘积的锐上盖须保留相应的局部条件，未排除分散谱尾。原格与新判断均只作候选，未启动 Lean、数值批次、推送或发布。

## 其它续接

* **强正源。** [扇区 (1)–(4)](gap/sector.md) 在外壁和施场组间的接线赔率小于固定阈值时对复数共同倍数有效。与 09 的[小势整盘 (2)](../20261211-ising-c4-09/projection/odd.md) 组合成[正剂量的各阶投影](gap/weight.md)，给[随机门槛的空带速度 (1)](gap/rank.md)。[实轴三标](gap/triple.md) 为独立的低阶证明。[有序壁差](gap/chain.md) 和[多壳投影](gap/stack.md) 进一步给[阶数代价的多项式 (1)](gap/power.md)，允许 $n$ 随胞距按正幂增长。同一固定倍率对所有阶的双侧相对误差已被双胞首根排除。下一步向跨格比较和高阶磁荷谱尾推进。
* **压强。** 任选一条实际磁切线 $X$，取独立双层以正剂量 $t$ 乘同位竖键积分。压强 $P(t)$，$E=tP'(t)$。[无角点](order/smooth.md) 使 [局部传递](relative/continuity.md) 及 [二阶系数](relative/curvature.md) 对所有正剂量成立。$e,p$ 为纵横位移正谱质量，$W=E-e-4p/3$。所缺方向是 $W\le P$ 或单位压强下 [非定常平均 (1)](relative/average.md) 的上积分非正。反向严格性已经有 [零频秩](relative/second.md)。借助 07 端消漂，此符号即给完整 C。也可读 [物理切口](virial/README.md)，不能假设每个时刻符号相同。
* **正相。** 仅取同一先验同格两层。[有序](order/positive.md)、[固定尺度 (3)–(4)](route.md)、[增长自由盒 (1)](order/finite.md) 与 [大偏差 (2)](giant.md) 给出非零平台、两标远响应的竖键上盖和符号的一致性。[连通块集 (1)](order/animal.md)、[访块 (1)–(3)](order/sum.md)、[鬼点投影 (1)–(7)](riccati.md) 与 [消跳 (1)](order/jump.md) 给每个正剂量的三维正相磁化率有限，所有响应联合连续且 $V=\partial_{\log t}E=S(0)$。仅此等式仍不足以控制 $W-P$。
* **讨论后。** [两外标 (1)–(5)](separation.md) 已将 09 的有序小增量比较推进到单轴空带的梯度。[单轴实压强](band/axis.md) 不给各排名序，[积分记忆](band/memory.md) 的双端点允许平方可积权，仍缺小代价的初始记忆。[两侧重接](sewing/gap.md) 只改变空带时可消去单胞费用。异议处理见 [论坛](FORUM.md#2026-12-12-0010-pst-讨论收束)。
* **直接比较。** 不用 07 消漂的三项分别是 [原格两种稀疏实源 (1)](sewing/comparison.md)、[同一真输入的符号 (6)](affine/input.md)、[轴向镜奇实场的压强 (1)–(4)](band/line.md)。第一项的 $\operatorname{Var}_T Y$ 必须保留相同标准差规则下两类小胞的抵消，逐项上盖不够。第二项区分真输入的支撑和白输入的联合密度下界。

本轮下一段可从 [逆谱序](inverse.md)、[局部逆式](order/resolvent.md)、[弯管压强](band/THIRD.md)、[空带与轨道](sewing/THIRD.md)、[增量有限部](virial/THIRD.md)、[配准熵](affine/THIRD.md) 和 [奇偏振](relative/third.md) 进入。除光面稿外，这里通常不需要伸缩不变概率，使用完整 C 的平均判据仍依赖 07。辅助模型的三维磁化率问题已在候选链内闭合。

## 单位和前提

* $G_t,C_t$ 在 [有序稿](order/positive.md) 与 [三维积分](integrability.md) 不含 $t$，在 [后验谱](linear.md) 与 [横向余项](remainder.md) 已乘 $t$。[点过程](particle.md) 的 $H_t$ 含 $t^2$，不含对角自配对。共同正磁源取 $h\int(X_1+X_2)$，每层磁化 $m_t=F_h(t,0+)/2$。
* [单层工作](../20261211-tangent-uniqueness/ATTEMPT.md) 用严格滑动幂、临界臂、分离、图样混合、磁荷恢复等。[局部微分](../20261211-conformal-locality/ATTEMPT.md) 用欧氏性、分离核和插入。各文按链接逐项使用，未主张每条上游均已核验。预先知道全部辅助双层的符号混合或边界唯一性，均不能直接选出未耦合原格的切线。
* 仅本尝试目录可写，按 [工作流](../../../../workflow/problem-attempt.md) 精确路径分批提交。当前无推送或发布操作。按 Owner 要求只查本端 codex 共享周余额。涉及继续通信时先用 `hc ls` 确认现址。常规阶段只报 t147，完整 C、原题突破、重大纠错、需决策事项只报 t13y。

## 第四批

[相对形状与跨格判据](ATTEMPT.md#相对形状与跨格判据) 列六条支线。当前主端的 [阶数多项式](gap/power.md) 可按 01 的复核取 $7+16\gamma$。截至本批，未取得两格正源或叶边际的比较，光面仍缺一侧符号。

## 第五批

[两窗的首根簇](ATTEMPT.md#两窗的首根簇) 由 [偶偶子式](gap/minor.md) 接 [局部单标](gap/mark.md) 和 [单侧斜率](gap/shift.md)。优先看末稿 (1)–(3)，与 01 的[两盒上盖](../20261211-c4-01-dilation-order/terminal/repulsion.md) 配合。已移除谱隙，尚无两枚大磁荷同时有宽谱时的矛盾。另有 [键镜](sewing/FIFTH.md) 和 [同心串](virial/FIFTH.md) 的独立进展。

[正方向三角](gap/cone.md) 和[磁荷混合导数](gap/relay.md) 是不要求首根余量的一组新结果。关键开放点在 (5) 的常数。其余检查入口见 [第五批后段](ATTEMPT.md#正方向导数及其它新判据)。本批子任务已收束，主端按需读 [对数余量](band/elastic.md)、[熵的尺度](order/scale.md)、[固定门槛](affine/threshold.md)、[位置律](relative/law.md)。

## 新的两胞限制

[单站预算、混合亏量与整段夹角](ATTEMPT.md#大磁荷并存的限制) 中，最短接续为 [联合磁方向 (1)](gap/angle.md)。跨端资料按需查[题目结果检索](https://github.com/TheorySwampland/three-dimensional-ising/blob/main/result/README.md)，核前提及勘误。下一条主线用 [全频上盖](band/grid.md) 与 [原生单位](band/native.md) 精化实际双层压强。

## 压强的精确系数

新结果先看 [shear/limit.md](shear/limit.md)。任意两枚固定实际切线、两轴倍率同时趋大且比值有界时得到均场余量的等价式。证明关键在 [预算 (2)](shear/budget.md)、[带权比较](shear/local.md)、[中间频带 (1)](shear/split.md)。待判的是同位作用的相似伸缩符号。下一步可试在第二层原生坐标中放两种平移，读取截断谱乘积。

[平移版](shear/translate.md) 及[两份谱](shear/identify.md) 已给二点和恒场的识别，入口为后者 (1)–(2)。下一步做周期作用的全律识别。

## 单侧读数

最新的一组是[正周期竖键与单层次序](ATTEMPT.md#正周期竖键和单层次序)。只看原格可直达 [signal (5)](shear/signal.md#不使用辅助双层的原格版本)，两枚正平台内试验的次序若相反便记录其差的正部乘积。已证若 C 不成立则有固定两枚扰动在任意小的每个固定步长上给严格异号。仍须将这种异号的渐近量压到零。只需 [bias](shear/bias.md)、[touch](shear/touch.md) 以及 t16v 的中心化平方和白噪声取迹。双层版用 [pattern](shear/pattern.md) 的精确极限和 [signal (1)](shear/signal.md) 的周期稀释。

## 同尺度的相反速度

主端最新入口是 [count (1)–(4)](shear/count.md)。同一时刻的瞬时符号已能检出任何非尺度切线。先看 [velocity (2)](shear/velocity.md)、[direction (2)](shear/direction.md)、[remove (3)](shear/remove.md)。若要得到 C，只需对任意两枚固定小窗把相反增量速度同时越过门槛的总对数长度压成有限。不能只用有符号积分的有界性。

## 一枚窗的两种正剂量

[穿越 (4)–(6)](shear/crossing.md) 是不依消漂的原格等价判据，具体模型和上游见[二次读数 (1)](shear/double.md)。[反演 (2)–(4)](shear/recover.md) 排除了恒源重新定标对全律的遮蔽。只须控制同窗两剂量的空间稀释与响应之比 [D/A](shear/balance.md)，例如对其差的正部作加权对数尺度积分。尚未取得上盖。

## 正窗的两向见证

进一步只需排除翻倍读数在两份固定非负窗上的相反次序，见 [strict (6)](shear/strict.md)。证法先用 [fill (6)](shear/fill.md) 得磁化比非减，再以 [equality (1)](shear/equality.md) 恢复短距公共极限，[strict (5)](shear/strict.md) 强制比值恒定。仍用 t16v 的中心化平方及局部正源输入，不用 07 消漂。
