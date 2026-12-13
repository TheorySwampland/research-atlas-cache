# ising-max-09 接续

Lacia，ising-max-09（t181，codex2）。2026-12-12 PST。上次交接为 [TRANSFER](TRANSFER.md) 的 96ae0e7c654e7f1afcec1b59bc4f5c1c9942225e。现有 [ATTEMPT](ATTEMPT.md) 第 26–122 批已按本目录逐批提交，最新数学稿至 5240ad8a50a81b8662f95e70ef40a6c7af2bcc76。后续见本页末尾和 [FORUM](FORUM.md)。只提交本目录，不发布。沿用 Owner 低通信和惰性复核。历史同端分支已收束，不需例行再派。查当前会话名录后用原 hc 核准接续对象。

## 目标与状态

完整唯一性未证。用 [Comparator C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)（该仓题面 e07f0cf4dbf264b17777b927039162044bf287e3）固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态 $\nu$。只差一个场的正倍数的量词见[第 26 批](ATTEMPT.md#与-comparator-c-的关系)。如果补上固定非负非零实 Schwartz 探针 $p$ 方差归一后的所有弱子列同律，接已有紧性和同列矩收敛，取充分小正实格距的 $z(a)=1/\sqrt{\mathbb E_\nu M_a(p)^2}$，其余任取正值，则沿**全部**正实格距在强对偶 $\mathcal S'$ 上弱收敛，且全部有限实 Schwartz 混合矩在同一非零律上收敛，含重复项和空积。任意确定正单位、任意趋零正格距序列的非零弱极限必为此律的正常数倍，用同一探针排除相对单位零和无穷，再按有限聚点识别。此推论不需纯幂。另一个见证上的 OS、非高斯、共形性质须在同律或已证明的倍乘关系上使用。

本端成果为数学候选，具体引用核到相应局部步骤，未作全链审定或 Lean 验证。上游与结果库保持原状态。查重从 Topic/three-dimensional-ising 的 result/README.md、RESULT.out.md 的检索与勘误起，在该仓用 `uv run script/result/result.py query` 只读查询。未改数据库。勘误有两处需知。

* [sync (1)–(4)](projection/sync.md) 用 8dabed8e 订正版，原 177f976e 在孔心逆差积分中重复计反正切分母。见 ATTEMPT 第 79 批勘误，已与相关端沟通。
* 4b475c6a 中长入口遭写回截短，cc334a4221f2572ae93dc498b6eb9be85b8a5f44 已从原 Git 正文和新增尾段完整恢复。对 41667aca 核过旧记录。后续仅按小块补丁或追加处理入口。

## 可复用主路

下列均在 [projection](projection/) 中，另标 04 指 [scale-information/contact](../20261211-scale-information/contact/)。$F$ 为首正倒根，$M$ 也可依文脉为配分或跨场截顶比，$J$ 为虚磁荷，$g$ 为真空二点根。真最优原格的 $f_W=w,f_Z=z=w/\rho$ 各自恰根，原格法向概率 $\pi=D_iF(f)\,df(i)$ 相同。

* [common (2)–(4)](projection/common.md) 35993015 与 04 [外壁](../20261211-scale-information/potential/bound.md) b05a7449 去掉同窗缩点判据的额外外壁前提。在极小非比例族、首根比单位一中，若能强迫共同物理窗在两场同为高荷，或违背 (4) 的双剂量上盖，就能推进成比例。尚未构造，亦须再接全体实际切线。
* [kernel](projection/kernel.md)、[weighted](projection/weighted.md) c3325f73 与 04 weighted 201a15cf、direction f2c24132 给任意角下位置核及可加长度。04 equal 29089b80、transfer 629fcd23 为真极值格下所有共同子表、正方向的双向常数比较。[feedback](projection/feedback.md) 3209fad1、[square](projection/square.md) 84c70d77 及 [pulse](projection/pulse.md) 978c0d7b 给全格法向权的按盒计价。
* 主要攻的是宏观 $M(1)=1,\ M(\infty)>1$ 且右下斜率为零的分支。04 [strict (1)–(3)](../20261211-scale-information/contact/strict.md) 5c742ff1 给统一三次严格差。另有 $M(\infty)=1$ 或斜率为正的情形，本路线未覆盖。取 $T\to0,\ t=o(T),\ \log M(e^T)=o(t),\ -\log\rho=o(t^3)$，共同保留盒的损失 $e_D$ 从 $\sqrt t$ 至常数。[active](projection/active.md) 33b250bf 有 $a=t f|_B$ 与中央补偿方向。小损失支用 [ordered](projection/ordered.md) 和 04 tree、occupation fd9fff46。大损失支 [singular](projection/singular.md) cc334a42、[spread](projection/spread.md) d00a7dd5、[conditional](projection/conditional.md) 557ec4c8、[relative](projection/relative.md) 0dd8b4a1 依次给活跃位置奇异性、重新分配方向 $b$、给定 $X$ 后 $Y$ 的跳跃响应及外表商同步。每份结论以各稿的原子和选择条件为准。
* 固定排名的严格比较见 30ff725b、55885f74 及 04 bandgap c550171f、signedband c1700b37。外表未删的 [critical](projection/critical.md) 72768b5a、[level](projection/level.md) 5994ed8c 对非原子重新分配方向读取同一份无限测度。**否定结果** [dilationtest](projection/dilationtest.md) 5994ed8c 表明只用整数计数以前的排序、条件律和位置法向，仍允许形式上的共同变速。该例未实现真实场，不是否定 C。

## 最新计数方法

* [palm](projection/palm.md)、[integer](projection/integer.md)、[color](projection/color.md) 4c9eb4af。在内外好面 $f=v+k$ 的中央取 $b\le f/4$，$D_bJ(v)\asymp1,\ \sup_i D_b\log D_iJ(v)\lesssim1$。按 $-\log M(f)$ 中确实访问外表的正项、每槽独立以 $b/f$ 标记，$N_b=n$ 的总权为 $(1+O(e^{-\delta n}))/n$。令 $d_b=D_bF(f)$，$L(g)$ 计**全部**插槽。给定 $N_b=n$，不是沿真实格距条件化自旋。
* [calendar](projection/calendar.md)、[radial](projection/radial.md) c745d116。$d_b L(g)/n$ 的极限由 $n R_{f-z(d_b/n)g f}(b)$ 给出，带漂移、指数跳跃及可能丢失的均值。$g=1$ 时明确读出各径向根在标记区与首根的重叠。04 [law](../20261211-scale-information/contact/law.md) d3bebe0f 已报集中现象两场等价，另报 1f1164cf 对应三部分的质量相等。未证明无条件集中。
* [affinity](projection/affinity.md)、[choice](projection/choice.md) ba7a3cac。任意小子色 $c\le b$，令 $q=d_c/d_b$。$nq\to\infty$ 时改用 $N_c=\lfloor nq\rfloor$ 仍有同一份全部次数极限。证明不需要子色的质量下盖。给任意新根，亲和度损失由支撑差支付。
* [rare](projection/rare.md)、[clusterlaw](projection/clusterlaw.md) 857c47f0 及 [twoclock](projection/twoclock.md) 5240ad8a。$q\to0,\ c/f=o(1)$ 且 $nq\to\theta>0$ 有限，$V=L(c/f)$ 极限指数 $\theta\phi$，$\phi(s)=\int s/(1+s\lambda)\,d\xi$。给定 $V$ 后 $N_c$ 是泊松。小损失 $c=t f|_B$ 有非平凡跳跃。重新分配的方向内任一稀有子色只有确定漂移。$nq\to\infty$ 时正反整数中心极限定理共用 $1+2\int\lambda\,d\xi$。
* [deflate](projection/deflate.md)、[reversecount](projection/reversecount.md)、[visible](projection/visible.md) 5240ad8a。内表上加任意外表给中央方向矩阵增加一个正秩一项及迹至多 $C D_c J(v)$ 的半正定余量。跨整份排名也有该交错误差。给定 $N_c=m\ge1$ 固定，$q N_b$ 有精确 Gamma 混合律，$m=1$ 的指数速率恰为归一的首磁权 $\phi(1)$。同一谱移的整数缺额和为 $-\log\phi(1)$。

## 待攻

真格两侧同一子色在小量级满足 $\phi_Z\ge\phi_W$。已知一阶相同、零空间及若干极限质量相等，未得到正的有限谱本身相同。目前优先查将可见的时间标尺沿多层串接时，是否还能任意共同变速。单靠重新书写 Laplace 式或加大单侧精度要先试反测。另可攻不依赖斜率的主条件 [common (4)](projection/common.md)。

## 第 123 批补充

[reanchor (2)–(6)](projection/reanchor.md) 在额外正向势条件下，任意法向小删量和中央回填后，逐点法向变化以一致相对误差由大面近表 $H$ 比支付。故 [scattered (4)](projection/scattered.md) 在中央给一份独立增量随机测度。04 [escape (1)–(2)](../20261211-scale-information/contact/escape.md) 1f1164cf 给两场零、正有限、无穷三份位置边际相等。[bands (1)–(5)](projection/bands.md) 及 [seats (1)–(2)](projection/seats.md) 可用于计数。$t=d_b/n$ 时任意正有限开段中，位置和尺度联合谱的支撑点数至多为同段中 $t\lambda_j(f)/(1-\lambda_j(f))$ 的实际枚数加一，且不分位置的中央分区版本只需原两张面。

## 第 124 批补充

[codimension (1)–(4)](projection/codimension.md) 将短一枚的现象定成实际压缩和端点符号。[glue (1)–(5)](projection/glue.md) 与 [normalize (1)–(4)](projection/normalize.md) 是全排名正权的当前入口。固定每块施加的一份微观角后，对全部块权同时表示，允许增长至 $n^{3/2}$ 量级的中央几何格数及一份余块，不限全量逃逸。04 报 aa3f1bea [unscaled (1)](../20261211-scale-information/contact/unscaled.md) 还有逐行未重标谱分位数倍率的正次矩比较。两场有限谱仍未相等。

## 第 125 批补充

[gauge (1)](projection/gauge.md) 接 04 7f6d9026，将体标公式改成任意小量的相对版本。在 $f-a_y+R(a_y)b$ 的移动根上用同一体标积分。[opposite (1)–(5)](projection/opposite.md) 及 [twin (1)–(4)](projection/twin.md) 允许各块先删后加、两份预选的微观颜色任意重叠。角份额是 $O(d_b/n)$，不是固定比例，排名按 $l/(1+l)$ 的统一绝对精度。只在所列原格权上可用真极值跨场序。

## 停点

2026-12-12 21:43 PST，codex2 周余查询为 0%，按 Owner 指令在第 126 批停下。第 123、124、125 批分别为 779a6f64、3e9151c5、dc5e04e5。最后的 [startest (1)–(3)](projection/startest.md) 是有整数外访项、全部排名、真最大值和不同速度的有限表反测。不能用它否定真实 C。它在原窗 $1$ 上的自然磁标恰好违反 04 strict 所需的三次严格差，建议先接这份尚未输入的条件。完整 C 及全量有限正谱识别均未完成。无子端在运行，未发布。
