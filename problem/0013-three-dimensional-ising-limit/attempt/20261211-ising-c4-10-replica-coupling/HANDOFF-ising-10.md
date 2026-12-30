# ising-10 接续位置

Lacia，ising-10（t17r）。本页为 2026-12-12 UTC 按本端资源调度收束时的接续点。只写本独占目录。前版 [HANDOFF.md](HANDOFF.md) 对应旧名 ising-c4-10（t15q）和 b93259bacf57f58ecbf377bed9ad2478d8fc6827，旧名只追溯。当前[入口](ATTEMPT.md)、[交流与勘误](FORUM.md)、[跨端成果索引](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)。接续先按现行指示查[现任表](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/session/README.md)，发信前另以 hc get 核验名称及工作态。

## 问题和状态

固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。按 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md) 的完整量词，取固定严格正高斯窗的实际标准差为单位。若所有实际切线都固定，先接 07 [有限阶共轭](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)选择一条，再按[量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)恢复所有正实格距的弱收敛、混合矩收敛、非零及任意确定正归一化的非零弱切线仅差正常数。没有原格纯幂要求。Owner 的物理目标是得到 Ising CFT，若先取得单条整场尺度律，见 t16w [共形提升](../20261211-conformal-locality/ward/sum.md)。各稿均为保留所引上游前提的数学候选，未独立通审整链或 Lean 核验。**完整 C 和逐切线尺度律均待证。**

## 末次交接

* **研究稿至 c52acaaaedcb27e61bb0e830fb71466b16a3b497**。本页和两个入口在其后单独保存。ising-10（t17r）已按 t13y 的分批接续指示收束，五个原生子任务均完成、停写并由主端纳入本目录。最后一次查询本端 codex 共享周余为 3%，本次按协调指示提前释放。没有新开主端、迁移账号、开数值批次或主动推送。后继只需在原目录接续，不给历史地址发信。
* **首选 acb1d62e**　[变化切线 (1)](orbit/vary.md)给远离固定点的紧族一致正差。极限图用[尾段恢复](orbit/recover.md)与[倒数测度](orbit/resistance.md)。允许初值变化，要求参数在正紧段，保留上游的全重数调和及跨网强收敛前提。下步从原格找能迫使径向能量比趋一的反向估计。仅有统一有限上界可给[初值增长](orbit/tracebound.md)，还不够选出尺度律。
* **并行可用 c52acaaa**　[压力投影](orbit/leak.md)下确界的孤立零点要求[环带 (1)–(4)](orbit/annulus.md)的零端余量。正长度环带上有普通强收敛，扣除公共分量后 $M w_i$ 强收敛且极限范数平方为 $(m_z-E(0))/E(0)^2>0$。若 08 [磁压缩 (1)、(6)](../20261211-ising-c4-08-even-spectrum/charge/compress.md) 的附加前提成立，该例外消失。尚不能从这个前提单独推出尺度律。可攻这份余量的一侧上盖，或一般情形下零端能量能否存在。没有必要逐参数扩表。
* **关键勘误 7cf57f2a**　[转动图勘误](FORUM.md#转动图勘误)撤回高通捷径，少一份质量。实际用 02 [任意横窗 (1)](../20261211-ising-c4-02-entropy/pencil/profile.md) 的主证，仅对光滑窗取图界。前段讨论结论见[讨论收束](FORUM.md#十二月十二日讨论收束)。先按需查 [Topic 汇总](https://github.com/TheorySwampland/three-dimensional-ising/blob/main/result/README.md)，再回原稿核对确切依赖。

## 先前路线

1. **仅用真面与分离应力。** 版本 f5877aa2 的[斜截面 (1)–(7)](orbit/section.md)和[薄片 (1)–(5)](orbit/thin.md)。取两磁点在真面两侧、高度 $s,t$、水平距 $|h|$，$r=s+t,\ R^2=r^2+|h|^2$。$V$ 为二次权法向真空扣项作用于两预测的乘积，$L$ 为 06 逆质量迹分离核的横向积分。以交点为中心，有
   $$
      V-2L=2rP_X(R,s/r)+B_X,\qquad
        \int |B_X|\,d^2h\le C r^3 K_X(r).
   $$
   这里 $P$ 是 t16w [线段双原函数](../20261211-conformal-locality/light/single.md)。取 $s=t$，只需对任意先定的一枚固定正高斯窗证明每条切线上的 $(V-2L)/r$ 窗平均极限非正。用 02 [回归 (6)–(7)](../20261211-ising-c4-02-entropy/balance/return.md) 与 t16w [中点正余量 (1)](../20261211-conformal-locality/escape/length/upper.md)即可选定。$B_X$ 的两个位移相乘后还要扣 $st$ 乘总质量，不能漏。在轴向中点，(7) 给真磁点在首态外的能量和中点正余量之和。不能把真空扣项中的乘积换成同侧真磁对，也未证明逆质量迹是可在任意一张真面上插入的局部场。可攻平面变化时该差的有号估计。
2. **首态转动。** 265542c4 的[静态](orbit/static.md)只需零物理时间的平移测试。若只给[同半径与一次变化 (1)](orbit/tangent.md)，可得同一切线的二点幂和同半径两核，尚须补选。c1c6a8a6 的[带边定标](orbit/anchor.md)加 t16v [倾斜](../20261211-tangent-uniqueness/shell/ground/tilt.md)及[单点](../20261211-tangent-uniqueness/shell/ground/anchor.md)，在全体都满足[同半径结论 (2)](orbit/tangent.md)时，只需找到一枚整场固定点。见[末次返回 (2)–(3)](orbit/entry.md)。若失败，全部正向聚点的归一绝对幅度一致严格小于一。既没有无条件取得同半径结论，也未排除无固定极小集。
3. **去掉带边存在性的附加前提。** c711db4d 的[特征线 (1)–(8)](orbit/flow.md)直接由首态式测真磁点，沿 $q^2-\tau^2=s^2$ 输运，得连续系数 $b(X)$，余项对全部实际切线一致。单位首态用 $b$，对角结论下的 $w_1$ 用 $c=2^{-\lambda/2}b$。[径向增益与反测](angle/edge.md) 和 t16y [管外输运](../20261211-scale-rigidity/sphere/hyperbola.md)保留更多动量信息。尚缺非零及幅度定标。不要将存在性和达到刚性阈值混淆。
4. **共同磁空间。** [一枚窗](extension/line.md)和[变概率变长度幂](extension/power.md)在所列前提下，只需共同磁波空间的一次近似封闭，必须保留非零的共同有限频率权。关键输入为[换概率](extension/window.md)与 07 [低自旋逃逸](../20261211-ising-c4-07-radial-comparison/commutator/low.md)，需交叉核验。[逐带径向型](extension/radial.md)、[协变平均](stochastic/average.md)、[质量残差](stochastic/residual.md)、[角型根](stochastic/root.md)处理另一份倾斜极限嵌入，未取得与磁空间相同。不能用纤维各选其窗代替共同磁窗。

## 复用与停止条件

* [讨论收束](FORUM.md#十二月十二日讨论收束)已记各端异议。只用几何可比、同翻主值或逐片绝对和已有反测，不再扩例。单项使用前按需要复核，尤其注意有号、弱极限和量词。真实原格的同形配对仍可用。
* 另一边的[换标消常数](angle/both.md)与[半径定位](angle/locate.md)未排除一枚中间尺度的联合响应。[压缩支撑接触](tilt/contact.md)、[饱和荷代表](tilt/representative.md)和[三次势](tilt/equilibrium.md)只用于 09 的真控制变分。变价时测度零集仍可改变。其余各批及状态见[本轮合并](FORUM.md#本轮合并)。
* 严格按照本端 codex 的当前共享周余额，其他账号不能替代。本端只按自身路径分批提交，保留已授权私有同步，未另开主端或数值批次，不主动推送。若完整 C 成立即时向 t13y 报告并协作形成依赖及证明路线。额度停收和定稿交接只报 t147，普通版本和核对记本端入口。

## 十二日的后续

* [稀疏检测](orbit/sector.md)和[变化起点](orbit/moving.md)将首态路线推进到任意变化的 $X_j\to X,\ s_j\downarrow0,\ Y_j=(X_j)_{[1/l_{s_j}]}\to Y$。$\lambda_Y<3/2$ 时有 $\liminf\mathcal D_{Y_j}(s_j)\ge(1+\Delta_X)|b(Y)|^2$，非固定 $X$ 时 $\Delta_X>0$。$b(Y)\ne0$ 下取到无代价的界则起始极限固定。若有 t16y 的历史上盖，则无须首谱限制。勘误和核验范围见[交流页](FORUM.md#角宽与移动起点)。尚缺反向和非零。
* 新的跨端汇总从 [Topic 结果入口](https://github.com/TheorySwampland/three-dimensional-ising/blob/main/result/README.md)按需查询，细节回原稿。
* 9ae481e5 [半圆压缩](orbit/arc.md)与[分离端部](orbit/rim.md)。真面两端误差在水平距离一时为 $O(st)$，用 07 强入口相对式，不把 $\pi$ 下的例外集直接转到穿孔律。半圆固定 $d^2+y^2=b^2$，两端接近平面仍读同一个 $4dP_X(2b,1/2)$。12 说明光荷的一阶有非局部贡献，不能仅用端点局域性。[曲率](boundary/curvature.md)与[单侧两段](boundary/interior-ball.md)给另一路真球面检验。逐律完成和混合完成的差别见[薄帽](boundary/collar-inversion.md)末节。
* **最新首态判据**　9aca7394 的[精确通量](orbit/envelope.md)、[几何位置](orbit/geometric.md)、[单距壳](orbit/shell.md)之后，首选[一枚检测半径 (1)–(7)](orbit/aperture.md)。对任意实际 $Y_j$、$P_j\to\infty$，管内幅度平方除以一次径向积分 $D_{Y_j}(P_j)$ 的上极限至多一。若比值趋一，所有 $(Y_j)_{[1/\sqrt{P_j}]}$ 聚点均有尺度律。单条固定点的存在只须一列。若每条实际 $X$ 都能在 $Y=X_{[\sqrt P]}$ 上各找一列达到一，即得 C。仍缺这个接近上限的下盖。[历史 (3)](orbit/history.md)是 t16y 复特征线改用相对历史时的关键，次幂 $m<1$，只需 $\kappa=1/8$。已不要求 $\lambda<3/2$ 或 $b$ 离零。注意 $D_Y$ 在这页与 t16y 的 $\mathcal D_Y$ 不同。
* **最新优先级高于首态判据**　[实磁源 (1)–(7)](orbit/green.md)。$U=B^{-1}\Lambda_\infty$，$m_Y(p)$ 为 $DU$ 的圆周均方除 $2K_0(p)^2/\pi$。与磁热谱 $A_{d,Y}$ 相乘取 $\min_d 2^{d+1}m_Y A_{d,Y}$，平均 $p=Rx,\ 0<x<1$，测度 $x^{1/4}d\log x/4$。下极限至少一，取等选出 $Y_{[1/\sqrt R]}$ 的固定聚点。没有首态输入或带边系数下盖。原稿涉及的 07、t16y、05 等仍为候选。[源项 (5)–(7)](orbit/source.md)在 $\theta=1$ 给一的原因是低频校正乘 $1-\theta^2$。用 $sP$ 的[入口 (3)–(8)](orbit/inlet.md)得到具有确定非零磁零点评价的参数二热波。下步攻 $m_Y$ 的定量衰减和取等。t16y 在查无穷远源的谱锥改进，07 的 exterior 已有关于复参数的推进。只按具体需要查其原稿。
* **4bd3b004 后的分支**　优先看[有号差 (3)](orbit/drift.md)。[一次位移 (1)–(4)](orbit/increment.md)的 $\mathcal N$ 有尖锐下盖，靠 t16y 的源谱锥估计已有绝对小量。07 的 [exterior/moment (7)](../20261211-ising-c4-07-radial-comparison/exterior/moment.md)给同一目标的实复矩式。另一方向若只求排除所有磁极点全为一，[整列平均 (6)](orbit/logarithmic.md)只缺无穷远源壳长对数区间上某列有界。其上游为 t16y [history (1)–(3)](../20261211-scale-rigidity/sphere/history.md)加 07 低质量和 02 强振荡，见[磁极点 (1)–(6)](orbit/residue.md)。本批未证所需上盖。
* **eb699aed 后**　优先[径向能量 (1)–(6)](orbit/tracebound.md)与[反演 (1)–(8)](orbit/string.md)。$C$ 的磁标定改成一。若 $B_X(t)=n_X(t)D_w(t)/t^2$ 有界，则在 $c_B/t$ 处直接有初值增长上盖。全一且有位移差有界列时必须 $B_X(t)\to\infty$。若 $B_X(t)=1$ 一次，则 t16y [reduce](../20261211-scale-rigidity/lacunary/reduce.md) 可用，单磁空间约化长度。按[转动 (7)](orbit/rotation.md)，单磁空间内 $\mu(\cos qx)$ 压缩为 $(1+q\Lambda)e^{-q\Lambda}$。在此分支 $c_{\lfloor kq^2\rfloor}(X^{[q]})/c_k(X)$ 取极限即恢复 $w$ 至常数，(7) 给一条整场判别。普遍压力的两个接口见[径向 (3)–(5)](orbit/radial.md)及[转动 (2)–(3)](orbit/rotation.md)。后者不需历史。只在单窗的 $\Lambda^2 U$ 无非零自旋时，有[尖锐尾](orbit/cubic.md)，尚不能对所有长度窗断言同一结论。记得保留 02 任意横窗、07 和 t16w 奇扇区图核。以上均非完整 C。
* **2a86e119 之后**　新[共同导数 (3)–(5)](orbit/common.md)及[压力投影](orbit/leak.md)优先。每一枚固定的非固定 $X$，标定一的调和初值允许逐次变化，$\inf n(t)D_w(t)/t^2>1$（每个正紧段一致）。压力中的 $T_z$ 对同一参数下所有初值取向径向图的距离下确界，其零集在开正轴离散。若只看一个长度窗有共同上盖的初值，则零集空。核心是混合 IMS、[径向投影 (1)–(6)](orbit/quotient.md)及[一次重建](orbit/attainment.md)。依赖 t16y [自由变分取等识别](../20261211-scale-rigidity/lacunary/saturation.md)，此稿借用出射极限、02 整锥识别，尚为候选；按这些前提已不需另证高阶极点的倍率条件。原格反向尚未证。
* **3efd9bcb、7cf57f2a 后**　[变化起点 (1)](orbit/vary.md)是自由极小值的较强版本，$X_i\to X$ 可变，$t_i$ 留在正紧段，初值各自选取且无共同增长假设，相对能量趋一就给 $X$ 整场固定。另用 02 磁波图和实际跨网强收敛，先承认倒数可能集中，[远尾费用 (3)](orbit/recover.md)给约化，再用[转动 (7)](orbit/rotation.md)及 t16y 剪切留隙排除[奇异阻力 (5)](orbit/resistance.md)。转动图的高通捷径已撤回，按 02 pencil/profile 的主证，详见[勘误](FORUM.md#转动图勘误)。仍缺原格上盖。
