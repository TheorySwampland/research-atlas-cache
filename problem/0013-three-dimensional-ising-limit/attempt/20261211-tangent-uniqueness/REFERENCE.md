# 可引用的推导与适用范围

本页只列多处依赖的结论。目标与主要缺口见[研究入口](ATTEMPT.md)，每篇标题由[索引](INDEX.md)列出。引用一项时请保留该项的前提及原证明链接。

## 核验边界

* **有形式化核验记录**　[NonGaussianLimit 记录](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/b1e4cacaa8ae182d67aa25ebf55dbb902ebffd5c/research/nonzero-qft/output/NONGAUSSIAN.md)报告对固定 comparator 版本 `3cb1ac6` 的 A、B 及辅助命题的核验。这里引用该端记录，本目录未重跑 Lean。B 的无界性输入允许选取子列。
* **候选**　除非特别注明，以下各项和本目录各篇给出的证明均为数学工作稿。依赖中有多份尚未独立审读的稿件，使用时按需检查关键环节。其他端的数学稿保留其原核验状态。
* **有限复算**　[有理数输运复算](transport/contract.py)用整数最小费用流比较给出的有限例子。脚本验证不推及所有图或极限。索引脚本只检查目录与本地路径。
* **待证**　任意两条正实网格列是否给出同一方差归一极限仍开放。充分条件的推导与原模型是否满足该条件分开记录。仅确定二点、尺度协变或某个指数都不能直接代替全律选择。

## 模型及换算

默认 $\mu$ 为三维最近邻单位耦合的临界零场无限格自由态。$Q_r$ 是最大范数半宽 $r$ 的盒，$G(x)=E_\mu[\sigma_0\sigma_x]$，$q_r=G(\lfloor r\rfloor e_1)$，$g_r=\sqrt{q_r}$。$B_r=\sum_{Q_r}G^2$，$J_r=r^3q_r^2$。易感率有两种记号，$\sum_{Q_r}G\asymp r^3q_r$，公式中 $\chi_r$ 的精确定义须按所属文件选取。热记号 $p_r=P(1,r)$，$P(r,R)$ 的双域实臂定义见[热秩一首段](thermal/rank.md)。不同页的正幂余量可缩小，未指定相同数值。

原题磁化用 $M_R(f)=\sum_z f(z/R)\sigma_z$。取正高斯窗 $\psi$，格站场为 $M_R(f)/\sqrt{\operatorname{Var}M_R(\psi)}$。联合输运中改用格胞密度 $u_R\sigma_{\lfloor R\cdot\rfloor}$，$u_R$ 由同一窗的格胞方差为一确定，$u_R\asymp g_R^{-1}$。对每个 Schwartz 窗，格站与格胞的均方根差 $O_f(R^{-1})$。沿任意 $R\to\infty$ 得到的场律聚点称为切线。[原格比较](transport/mesh.md)首尾两节含换算与反向单位唯一性。

## 基础估计

| 结论 | 证明入口与额外输入 | 范围与版本 |
| --- | --- | --- |
| $B_R\lesssim J_R$ 且 $B_r/B_R+J_r/J_R\lesssim(r/R)^\eta$ | [全尺度平方泡 (1)](higher/bootstrap.md)，关键是[带尾命中 (7)](core/hit.md)。该处接入[接线臂](core/wired.md)、[非负补偿场](core/barrier.md)、[壳预算](scale/shell.md)与[内点比较](harnack/local.md) | 任意 $1\le r\le R$。旧子列稿的末端费用不能直接给此结论。本端采用整盒命中的加强 |
| $c(r/R)^b\le g_R/g_r\le C(r/R)^a$，$1/2<a\le b<3/4$ | [滑动上幂 (1)–(2)](rigidity/upper.md)，排除 Coulomb 长窗用[两类谱](rigidity/spectrum.md)、[四点刚性](rigidity/coulomb.md)，下幂用上一行 | 任意起终半径。未给出 $g$ 正则变化或指数存在性 |
| $a_R^+\asymp a_R\asymp g_R$，任意四个非零非负 Schwartz 窗的负四阶累积量有严格正下极限 | [定理陈述](paper/statement.tex)、[固定四点证明](paper/pointwise.tex)、[完整审读稿](output/pdf/ising.pdf) | 含每一条方差归一切线。未断言有号混合探针也严格。前次文本固定为仓库版本 `b70dac2` |
| $\ell(F)=\lim_{y\to\infty}E[F\sigma_y]/G(y)$，协方差扣去该系数乘 $E[\sigma_0 H]$ 后的余项至多 $C(g_R/g_r)(r/R)^\eta$ 乘两端一次范数 | [有号首项 (1)–(2)](higher/signed.md)、[完整环带](higher/corridor.md)、[相对混合](fk/mixing.md) | $F$ 在 $Q_r$，$H$ 在 $Q_{R-1}^c$，半径比分离。任意稀有图样。t13v 的[有序边界翻转 (1)](../20261211-ising-kac-fold/extremal/order.md)另给相对于实际磁化差的误差 |
| 翻号偶协方差至多 $C P(r,R)$ 乘两端一次范数，扣热首项再乘 $(r/R)^\gamma$ | [偶融合](fk/fusion.md)、[热秩一 (1)–(3)](thermal/rank.md)。热尺度来自[准乘](thermal/product.md)、[奇奇传递](thermal/contraction.md) | 至少一端翻号偶。$P\lesssim (r/R)^\gamma q_R/q_r$，下盖同时有[二阶外幂 (1)](thermal/wedge.md)和[盒边比较 (1)](scale/boundary.md)。严格小于二的热维数上界已有盒边证明，[应力法](defect/thermal-bound.md)为另一证法 |
| 站镜奇读数的磁或热偶极，余项至多 $C(r/R)^{1+\gamma} a_R/a_r$ 乘两端一次范数 | [镜奇首项 (2)](defect/mirror-rank.md)，用[站镜正配对](defect/mirror-cone.md) | 全翻号奇取 $a_s=g_s$，偶取 $a_s=p_s$。法向和镜面中心按该稿的站镜限制 |

## 条件律与几何

| 结论 | 条件与证明 | 使用限制 |
| --- | --- | --- |
| 厚壳两端全微观表的极端对数交叉比期望 $\le C_j(r/R)^j$，任意固定 $j$ | [错配屏蔽 (1)–(3)](box/mismatch.md)。独立白噪加任意信号，读出强度 $\asymp1/\chi_r$，每个半宽 $10r$ 小盒的报告对白噪声密度有共同二阶界 | 对壳外任意实场一致。两种观测长度相差无界用[混合长度 (2)–(3)](box/cross.md)的额外条件。不可省去噪声独立性 |
| 给定完整开壳后两端条件独立 | [开壳分隔](box/markov.md)、[局部核](box/kernel.md) | 涉及微观端点时须用壳内有限高斯观测逼近，弱收敛本身不传递条件独立 |
| 自由半空间的两端接线臂 $d(r,R)\lesssim r/R$ | [自由表面 (1)](harnack/surface.md)。t13t 的[严格表面幂](../20261211-conformal-locality/surface/arm.md)将指数提高到 $1+\kappa$ | 底面自由。不可直接用作任意缺陷强度的结论 |
| 单张面上的线性磁迹分隔两侧，微观面预测强收敛 | [锐迹 (1)、(7)](fk/sharp.md)、[片迹](fk/subplane.md)、[局部重采样](fk/projection.md) | 坐标面版本不必预设任意朝向。一般方向需要相应旋转输入 |
| 一张面迹的全部联合律在乘常数意义下决定整场 | [单面重建](fk/single.md)。另有 t13v [薄盒实现](../20261211-ising-kac-fold/single.md)、[楔代数选择](../20261211-ising-kac-fold/modular/selection.md) | 另用 OS 重构的前向光锥谱。仅一张面的二点不够。单面律的跨格选择待证 |
| 短宽 $a$、长宽 $b\ge a$ 的周期柱低带与一阶谱导数判据 | [零模](harnack/zero.md)、[单粒子带](harnack/particle.md)、[磁隙斜率](harnack/slope.md) | 低能量相对第一磁隙、动量与周期条件见原式。改变长短比的统一界没有锁定同时放大两边的极限 |

## 四端共用的选择问题

* **紧支窗强度积分**　[高阶接触 (1)–(5)](field/touch.md)用 $1\le t\le2$ 上 $Q_Z(tv)/t$ 的积分定标。任意两枚不同的场在全体正源上不可比，故只需证明共同最大点存在。只在 $v>0$ 的开集比较也足以识别同律。用 t13w 的[远端严格 Rayleigh 界 (1)](../20261211-scale-rigidity/zero/remote.md)及[中心化平方的全阶界](rigidity/square.md)。以下的高斯单强度定标有不同前提。
* **轴向多份正源**　[放大 (1)、合并 (2)](field/array.md)允许半径和间距相差固定倍数，要求两团总荷乘 $g_r$ 足够小，合并损失上盖 $C p q(p+q) g_r^2$。不要求二者强度可比。二分布置使 $N\asymp 1/G_*(L)$ 份同形源的单位损失任意小。
* **高斯窗磁荷定标**　[共同极值 (1)–(2)](field/envelope.md)只要求两枚非负源能同时逼近各自上极限，且另有一列同时逼近各自下极限。[单侧 (1)](field/one-side.md)给共同二点与两种响应核。[孤立远腿 (1)](thermal/far-leg.md)允许把双域实臂的一条外腿单独送远。[梯度热次项 (1)](thermal/read.md)从 $DQ_Z(f)[\phi_r]$ 扣去 $1-Q_Z(f)^2K_Z(r)$，除以中心化磁平方乘远磁窗的磁荷，得到 $H_Z(f)$。后两项在未选出尺度律时也适用。
* **实际合并损失**　[逐站膨胀 (4)](field/potential.md)给合并损失在倍率 $k$ 前后的两侧比较，允许原损失任意小。[多团 (1)](field/cluster.md)给非负源的总荷减合并荷的双侧估计，允许任意多团、不同直径和无穷强度。各团直径须为相邻中心距离的充分小倍数。[实源组 (1)–(3)](field/replica.md)允许正负号，对等距有限振幅源改进轴向复制的单位误差至 $O(\rho^2)$，一般有号情形只给上盖。
* **立方磁荷的伸缩**　[上折角引理](field/box-slope.md)只用 GHS、硬钉传递与平移不变性，证明一条切线上单位立方的归一容量若在全部正倍率上次乘，必为纯幂。[单立方定标](field/cube.md)给共同最大点下的尺度律、正源序与一个全律判据。未假设硬立方动边界的可微性。
* **同一全正接线点**　[固定图样 (2)](field/wired.md)把 C 还原到同一几何整体放大时，$\pm e_1$ 到接线点的概率差是否反复有余量地变号。[方向比 (2)](field/direction.md)同时分开不交紧切线族，另用[两团合并 (2)](defect/merge.md)。[三次容量 (1)](defect/capacity.md)在任意有限非负源上给磁荷的两侧常数比较，不能直接把[单根极值 (1)](defect/extremum.md)的全部递增读数限制到该类源。
* **两层联合变化**　[输运入口](transport/README.md)列出整段历史损失、图割费用、实际构造与下界缺口。t13v 的[整表等价 (3)](../20261211-ising-kac-fold/experiment.md)和[直方图费用](../20261211-ising-kac-fold/histogram.md)已把规则位置的稀疏实验接到高斯差报告。只用总变差等价时不能自动传递无界输运费。
* **偶标量余项**　[单切线吸引](shell/selection.md)、[格环传递](shell/annulus.md)和[两枚磁多项式](shell/pair.md)列出了足够推出 C 的输入。取一条尺度协变切线时，还依赖 t13t 的[共形提升](../20261211-conformal-locality/ward/sum.md)、[径向谱](../20261211-conformal-locality/radial/space.md)。若已知每条切线各自协变，参看该端的[幂精度](../20261211-conformal-locality/choice/drift/rate.md)。只用已有的热秩一正幂余量，指数还达不到这里所需的三。
* **选择全部磁矩**　[磁荷恢复](transport/charge.md)从一个开集内全部充分小的非负源的远端响应恢复该开集的场律。t13w 已给[零积分场的一致分离](../20261211-scale-rigidity/response/cubic.md)和[热荷分离](../20261211-scale-rigidity/response/sign.md)。它们给出可区分性，还需要在原格上排除这些分离。
* **先查已有证明**　按[标题索引](INDEX.md)定位本目录，按[交流页](FORUM.md)查其他端。题面及旧成果范围见[问题](../../problem.md)。本机旧尝试的分类与固定版本链接在 `$HOME/Project/Research/research-task/task/research-swarm/ising/review/uniqueness/README.md`。
