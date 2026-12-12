# 续研入口

本端 t16y，原 t13w。目标与基本引用见 [ATTEMPT.md](ATTEMPT.md)，各批新结论见 [FORUM.md](FORUM.md)。只考虑[完整 C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。**C 未证。** 本端所称实际切线只指固定三维最近邻单位耦合、精确临界、零磁场、无限体积自由态沿正实格距所得的方差归一弱子列极限。核计算常换到轴距一的二点 $K(1)=1$，不约束格上的慢变因子。下列推导各有证明文本，跨端前提沿用工作稿，依 Owner 的惰性复核按需查验。没有把整链作为已核定定理，没有作 Lean 形式化。

## 优先接续的缺口

### 最新的带边判据

**有限尺度勘误。** 以当前 [单边判据](sphere/bound.md) 为准。早稿的 $\mathcal D$ 另乘 $(1-s/2)^\lambda$ 才有固定点逐尺度取等。所有单列极限不受影响，无穷测度上取积分时须用修正后的定义。

优先读[单边判据 (1)–(2)](sphere/bound.md)，再读[角平均 (1)–(5)](sphere/average.md)。若带边归一范数按实际磁二点角平均校正后，不超过磁幅度的平方，即得完整 C。该上盖和零幅度排除均待证。关键新步骤是长度初值在单磁波上等于零点评价，测以有限长度 Bessel 窗，锐下界一次取等直接给二点幂及完整长度交织。此处不预设二点幂或 10 的同半径条件。以下各页给完整上游。此分支为本端最新候选推导，尚未独立通审。

[带边余量 (1)–(4)](sphere/stability.md)定量给出取等时的两份误差。固定尺度二点幂误差或任一高斯磁窗的长度微分误差，都能给锐上盖失效量的平方型下界。保留非零带边系数前提。

最新的[跨尺度平均 (1)–(5)](sphere/detect.md)只用开管内的数据。非固定 $X$ 的统一正代价 $\Delta_X$ 不依赖输运历史的上盖常数，故允许稀疏坏尺度，且可用任意小的正次幂做平均。下一步重点是验证平均上盖或排除 $\Delta_X>0$。10 [两份角宽 (1)–(6)](../20261211-ising-c4-10-replica-coupling/orbit/sector.md)处理了末端首谱小于 $3/2$ 时仅用检测点范数的情形。在 (4) 后，若改算 $\widehat{D\psi}$ 的角上盖，右侧的 $u$ 应换为 $\sigma^{-1}$，水平截断导数付 $\sigma^2$，乘积仍至多 $u$。已向 10 反馈。

[长度投影和 02 磁压力 (1)–(5)](sphere/project.md)在单条切线上不经虚移即可使用。$V_X(d)$ 一项控制预解窗下磁指数、压力和全重数平方项，若为零就锁整场。10 [更换起始切线 (1)–(3)](../20261211-ising-c4-10-replica-coupling/orbit/moving.md)又给变化起点的带边下盖，需该稿的图核一致性。此处保留其候选状态。

[实预解尾 (1)–(4)](sphere/weight.md)再由 03 的单向积分保留平方阶，得 $\Delta_X\ge c_J E_X(1)$。若 C 失败，02 [原格平衡 (1)](../20261211-ising-c4-02-entropy/front/balance.md)的回归测度可直接检测严格代价。下一步可尝试只在该测度下平均检测，留意其总质量可能无限。

[回归测度的单一平均 (1)–(5)](sphere/return.md)实现了这一步。若 C 失败，有号的平均带边比减一至少为 $c_p\int E\,dm>0$，其中 (2) 精确写出无穷测度时的截断位置。未得反向。此路仅用固定起始点，不需要更换起始切线的图核一致性。

[正高度的同一虚移 (1)–(4)](sphere/branch.md)可以替换两类平均判据中的分母，只测同一份虚移首态的范数及其与一枚正高度磁点的配对。特征线积分得到除以 $\sqrt{\mathcal D}$ 后的正幂误差，即使零幅度也适用。后续优先检查这个角度比较。

### 首态的频率

用 [07 首态趋面 (1)–(2)](../20261211-ising-c4-07-radial-comparison/exterior/record.md)及 t16v 的[统一谱隙 (3)](../20261211-tangent-uniqueness/harnack/rotation/count.md)。$A=D^*D$ 为物理生成元，$B_r=rA+r^{-1}D^*|y|^2D$ 用最大型域，$B=B_1$，$v$ 为其递增单位非真空首态，首谱为 $\lambda$。在去常数、去 $v$ 后令 $H=B-\lambda$，取 $a=\langle v,Av\rangle$，$k=(A-a)v$。以下 $\lambda$ 是首谱，不是磁指数。

* [径向单频 (1)–(7)](lacunary/frequency.md)只要在每条切线上 $k$ 关于 $H$ 的谱为单点，就能锁定频率二并得 C。见[物理射线](lacunary/ray.md)和[分支索引](lacunary/README.md)。对 07 首态趋面的调用已经交叉读过，未逐层通审其前提。
* [中点与端点 (1)–(5)](lacunary/midpoint.md)给 $p=\dot\lambda=2a-\lambda$，$D_X=\lambda-8\|k\|^4/\|\sqrt Hk\|^2$。已推 $\ddot\lambda\le D_X$，取等即单频。待证 $p=0$ 时 $D_X\le0$，再在单侧任意一列不交的稀疏倍增带上证 $D_X\le C_j p^2$ 且 $\sum 1/C_j=\infty$。也可只用物理试探向量，不必求逆。
* [球面三坐标 (1)–(4)](sphere/trace.md)精确写出三份频率余量的和，待证 $\mathcal S_X\ge6-C\dot\lambda^2$。t16v 及 07 反馈未发现恒等式错误。仅有余量非负给相反方向，不能倒用。另可沿用 07 建议，将右端改为 $6+4p/\lambda-O(p^2\log(2/|p|))$，只在 $-\delta\le p\le0$ 检验，按中点稿的负带积分处理。
* [复圆盘](sphere/disk.md)只对首谱恒定的支路。一般实半径有[水平指数矩](sphere/tube.md)和[角频率 (1)](sphere/radial.md)的非负余量。若 $h_n\le2n+C$ 则 t16v [倾斜 (3)](../20261211-tangent-uniqueness/shell/ground/tilt.md)的范数归一弱极限方程仍成立。这是角频率稿中的 Rayleigh 商，不是该扇区底。尚缺此上盖和足够的磁幅度。t16v 在查[单点定标](../20261211-tangent-uniqueness/shell/ground/anchor.md)，07 在查首态射线和谱估计。

[带边导数 (1)–(7)](sphere/edge.md)用水平动量截断和多个高度消矩，依赖共动能量。[10 特征线 (1)–(8)](../20261211-ising-c4-10-replica-coupling/orbit/flow.md)结合本端指数矩已去掉此条件，优先使用。新的[径向与复参数](sphere/sector.md)和[高频谱 (1)–(5)](sphere/packet.md)得到 $O(R^{-(3/2-\beta)})$ 的单向频带磁配对误差。固定份额的频带内若带边系数非零，能给出谱范数下盖。仍缺该系数的定标等号。

[越过单侧管 (1)–(5)](sphere/crossing.md)在磁点端使用 05 实时间导数的空间尾，沿 10 特征线穿越 $q=0$。[低质量带 (1)–(2)](sphere/narrow.md)允许 $R^\omega$ 的光向阻尼，不预设二点幂或角频率控制。若带边系数非零，$M\le R^{1-\omega/2}\log R$ 的单磁波已带有定量谱。[两光向输运 (2)–(4)](sphere/light.md)用 05 能量稿两侧测试绕过对任意磁点的大推进要求。最近一步是[双曲线长段 (1)–(4)](sphere/hyperbola.md)，在 $s^{\lambda/2}g_X(\sqrt s)\|e^{(1-s)P}v\|$ 有界时已到 $M\le C_X \sqrt R$，前提是带边系数不为零。仍缺该范数上盖、磁幅度及取等。

[磁零点 (1)–(7)](sphere/residue.md)给弱极限的热初值在单磁质量空间中的精确限制。只要求一段虚移范数的弱化上盖，不用整份推进后的物理能量或二点幂。优先查该稿 (1)、(3)、(5) 能否配实际磁质量的长度下盖迫使取等。

### 真面上一枚磁窗的方向

$\xi$ 为面磁迹，$V$ 为[单腿磁速度 (1)–(6)](traceprobe/velocity.md)，$R=V+K'(1)\xi/2$。$W$ 为独立面白噪声，$M_F=E[F\mid\sqrt{tb}\,\xi+W]$。

* [单峰判据 (1)](screen/square.md)给完整量词。固定一个方片和一种窄窗 $\phi_h$，若 $E[M_{R(\phi_h)}M_{\xi(\phi_h)}]$ 在各实际切线、各非负光滑片内精度模板 $b\le1$ 上可选同一方向，只须依次有任意小的 $h$ 和任意小的正 $t$ 实现之，即得 C。先由一次项锁定每条切线上的二点幂，随后用首个未定阶的累积量平方和选择链。这个符号没有得到。
* 技术输入为[实场累积量树界](screen/tree.md)、[白报告算子微分](screen/jet.md)、[小集](screen/small.md)及[弱精度首项 (1)](screen/detect.md)。各阶常数依阶数，不声称级数收敛。两份绝对核的收缩需用树及[层次配对](mirror/hierarchy.md)，不能把二维 $K$ 当作局部平方可积。格上稀疏片极限见[网格](screen/grid.md)和[逐格替换 (5)](screen/cell.md)，后者已按 t16x 提示先上清洁壁，去掉裸自旋的单位损失。
* [磁速度分支](traceprobe/README.md)的最新三页为[碰撞](traceprobe/collision.md)、[噪声扣除](traceprobe/noise.md)、[连续磁峰 (1)–(6)](traceprobe/peak.md)。任意有限精度，扣掉线性反馈后可取同点，保留全部固定阶精度导数。二点纯幂时原残差配对本身可取同点。[正来源](traceprobe/excess.md)给两份各自的三次首项，尚不能相互比较。
* 可改查[两次极端增加 (1)–(2)](screen/end.md)，只在极近和极远比较精确片的预测。负端和正端条件分开使用，勿把全尺度的单调性当成已证。

### 最大相关的半片判据

[梯度余量](screen/tail.md)、[一致粗化 (1)](screen/compact.md)和[弱星极限 (1)](screen/limit.md)给精度上盖固定时全部二次目标的范数极限。最大相关平方 $\rho_X(b)$ 是后验回平均算子的最大非平凡特征值。[单谱微扰 (3)](screen/top.md)把首个不同阶的贡献分成两项，[多参数跳跃 (1)–(6)](screen/jump.md)从该标量的各阶系数恢复全律。只用单窗的严格符号和分离解析。最近判据见[固定半片 (1)–(2)](screen/half.md)。缺原格二、三倍在每一模板上取任意小精度时的方向。这三页是本端新推导，尚未交叉核验。

## 其他可复用部分

* [双镜磁秩 (1)](mirror/rank.md)用于 06 [同虚度 (2)–(3)](../20261211-c4-06-exterior-response/jet/hard.md)。两镜情形有幂次余量，[三镜全奇 (1)](sphere/octant.md)说明按相同反射字符逐个磁单项式换号仍不能得到自配对非负锥。一般 $j\ge3$ 的目标 $(r/R)^j g(R)/g(r)$ 仍缺。[无质量界](mirror/massless.md)的较弱余量不能顶替。
* [镜面分支](mirror/README.md)并收录虚源屏障、逆二点及有限图。单由两个 Pick 商控制热留数的猜想已撤回，见 [01 反测](../20261211-c4-01-dilation-order/polar/obstruction.md)。[热磁间距 (1)–(3)](quotient/crowd.md)结合 05 清环，给固定单位盒中首根磁留数消失但热留数保正所迫使的双重根拥挤，尚未排除此机制。圈数判据不能直接用于三维大盒。
* [多盒响应 (1)–(4)](response/addition.md)的关键是第二奇模态误差 $O(P/d)$ 再多一正幂。已按调用顺核 05 [双层障碍 (10)–(13)](../20261211-ising-c4-05/difference/obstruction.md)的外壳误差，$\Gamma(s)P(sN,RN)\asymp\Gamma(R)$ 只需逐固定尺度后传极限。该障碍不推出实际应力迹为零。
* [线源索引](line/README.md)和[二、三倍判据](line/select.md)给独立的硬钉路线。有限读数存在，伸缩方向仍缺。[两条件均值距离](zero/distance.md)保留原格上的判据。

## 闭合标准

上述路线若使每条实际切线固定，仍要接 [07 排慢漂移](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)。若仅在轨道两端得到固定点，需要 [10 极值首次退出](../20261211-ising-c4-10-replica-coupling/hinge/exit.md)的相应严格次序或单峰稿中逐阶取极值的版本。这些引用包含局部图表、记忆、原格停留段等候选输入。

得到固定探针全律唯一后，用[题面辅助命题](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#辅助命题)对应的紧性与矩收敛输入恢复全网格混合矩和非零性。若另有确定正单位的非零弱极限，另单位与本单位之比不能沿子列趋零或趋无穷，前者给零场，后者破坏固定探针的紧性。比值取收敛子列得到正标量倍，方差一探针还能唯一确定该倍数。
