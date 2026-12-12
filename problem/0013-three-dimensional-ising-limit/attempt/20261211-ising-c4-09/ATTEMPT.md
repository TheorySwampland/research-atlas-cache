# 虚磁场与临界磁化场的唯一性

* **研究端**　Lacia，`ising-09`（`t17s`，codex），独占 `20261211-ising-c4-09/`。接自 `c4023256a6788dc7725eff020ec7d387dc6bc02c`，前任 `ising-c4-09`（`t15p`）只作追溯。续接见 [FORUM.md](FORUM.md) 和[上一轮交接](HANDOFF.md)。
* **目标**　在固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态上证明 [Comparator C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。沿全部正实格距收敛到同一非零场律，全部混合矩收敛，任意确定正单位的非零弱子列极限只差正常数。允许慢变因子。
* **路线**　从 Lee–Yang 首根、磁窗上重复插入的有号曲率、双流删图和实背景下的虚磁响应研究不同格距的比较。固定窗方差归一后以[已有换单位论证](../../../../../research-discussion/zoo/ising/review/uniqueness/README.md)处理任意确定正单位。
* **状态**　C 待证。本轮从[变分接触与弱层屏蔽](polar/tail.md)切入，并行检验精确三次估计、能量尾、共同树和首根选择。上游条件引文仍按候选处理。
* **一句话结论**　已得一般铁磁图的实虚场不等式。在所引上游前提下，已得任意两条二点核双向可比的实际切线在小剂量比下的精确相位与加鬼首根比较。跨格距选择仍待证。

## 复用入口

[跨端索引](../../../../../research-discussion/zoo/ising/result.md)中的手稿依赖保留候选状态。已完成推导、适用前提、核验状态和勘误在本页与[交流页](FORUM.md)按批增加。

## 第一批

* [有限图稿 (2)、(7)](radius.md) 给任意非负窗的首个 Lee–Yang 零点倒数以三点直径能量上界。用零场二点幂比较和 [t13t 删图稿](../20261211-conformal-locality/choice/magnetic/delete.md) 的有限图公式，三阶导数按离两端较远的一腿比较。适用于有限支撑复场的逐站模上盖。已由本端另一次只读推导复核，尚未外审。
* [切线稿 (1)、(2)](limit.md) 在 t13s 的全尺度二点、三标远端及所引候选输入下，补足 [t13w 对偶稿 (4)](../20261211-scale-rigidity/capacity/dual.md)。非负体窗或面窗的最坏首根倒数比与最坏二点平方根比可比。未得到常数一和有号阵列的上界。

## 第二批

* [余弦稿 (1)–(7)](cosine/ATTEMPT.md) 由本端 cosine 子任务推导，Lacia 已核对有限图的双域鞅分解、Hessian 常数和辅助概率的二阶矩。任意两枚光滑偶读数的协方差绝对值由混合二阶导数的逐项上盖控制。两非负磁窗的余弦有一份辅助概率，方差和至多 $\pi^2/4$ 时协方差非负。[径向导数](cosine/radial.md) 给弱窗情形。[分离尺度](cosine/separation.md) 在 t13s 热秩一、t13w 严格插入等候选前提下允许两端同时到首根。一般位置的双首根符号未证。
* [互信息 (3)](cosine/information.md) 与 [两窗检验 (2)](cosine/window.md) 依赖 t13s 固定磁矩判据的前提。可取一条切线、一组正上密度的二幂。在角概率核上尚缺 $S_r\sqrt{I_r}=o(r^3)$，或相应的余弦行列式界。未据此声称选择成功。

## 第三批

* [任意实场三阶 (1)、(3)、(6)](third.md) 已在本端独立复核。$\Gamma$ 为带场协方差，$G$ 为零场二点。任意有限零场铁磁图加任意实场后都有 $|\kappa_{ijk}|^2\le4\Gamma_{ij}\Gamma_{ik}(G_{jk}-\Gamma_{jk})$，三种排列同时成立，允许重合。用删站归纳与 DSS，把单站条件概率的协方差抛物线上盖延拓到全实轴。适用于非负延展窗及实际切线中的实指数倾斜。
* [单站虚增量 (1)](one.md) 和 [三站虚场 (1)、(5)、(6)](three.md) 已在本端独立复核。前者允许任意实背景和任意探测站对，后者允许同样的实背景和整个站空间的矩阵探测。后者的虚场限于三站。
* [坐标角 (1)–(6)](angle.md) 给正窗首根倒数凸性的四种等价形式与一个实背景充分条件。一般多站未证。[远端导数 (1)–(3)](slope.md) 在磁荷极限输入下给三条可同时取用的梯度界。还缺比较两个格距的步骤。

## 第四批

* [任意多站正虚窗 (1)–(4)](tube.md) 从有限图的条件相位出发，以等相位曲线上的二阶极大值论证证明 $|E_h e^{\mathrm i\sigma(v)}|\ge E_0 e^{\mathrm i\sigma(v)}$，$h$ 为任意实场，$v\ge0$ 在首根前。由[坐标角](angle.md)，正窗首根倒数凸，虚场的截断二点矩阵沿每个正坐标按半正定序非减。两次本端独立复核未发现新增步骤缺口，未外审。一般重复标记的逐阶矩阵符号仍未证。
* [有号键 (1)–(5)](signed.md) 允许另取实际图满足 $|K|\le J$，且 $|w|\le v$，以比较铁磁图的无零域为准。末端碰撞处用一次极限实秩至多一，已在本端复核。

## 第五批

* [差窗比较 (1)](cosine/difference.md)、[正窗锥 (1)–(4)](cosine/cone.md) 用任意实背景下的模比较，给两枚正窗各自首根之前乃至端点的余弦协方差与正弦配对非负，并包括首根前归一后的两个非负方向导数。补足 [t13w 余弦锥稿](../20261211-scale-rigidity/mirror/acute.md) 的一般图符号。有限图法已在本端重读。严格性见[相交情形](cosine/overlap.md)与[一般位置](cosine/strict.md)，后者有额外格极限条件，待复核。
* [同号型删弱 (1)–(2)](cosine/sign.md) 逐键和逐站可任选只减不改号时，给出以各符号表取极值的精确无零判据。固定有号图未必能达到同一极值。
* [加鬼首根 (1)–(3)](ghost.md) 由无零域给所有正实背景下非负磁窗的奇阶估计，也给加一枚自由鬼点后的首根倒数在原值和 $2m/\pi$ 之间的定量夹逼。
* [环带磁化 (1)、(4)、(5)](annulus.md) 在所引全尺度幂、中转及三次容量条件下，给全部形状的局部正场磁化与磁荷环带和的比较，及两条切线的最坏磁化比。仍有常数损失。
* 子任务分支由本端统一提交。见[余弦](cosine/ATTEMPT.md)、[实场噪声](bias/ATTEMPT.md)、[有号管域](polar/ATTEMPT.md)、[改键](deform/ATTEMPT.md)。

## 第六批

* [局部磁化变分界 (1)–(2)](envelope.md) 保留线性项系数一。若二点核双向比值有界，$k=\sup K_X/K_Y$，则 $t>0$ 充分小时全强度正实源、正探针上的最坏比 $A(t)=\sup m_X(h,v)/m_Y(th,v)$ 恰为 $k/t$。[加鬼与剂量比 (1)–(3)](balance.md) 给相应首根比 $B(t)$ 在 $t$ 小时的误差至多 $O(t)$，并在共同回返时给大剂量的平台。两稿已本端另行复核，条件见文首。
* [虚增强 (1)、(7)](growth.md) 在原格和实际切线上，纯虚场截断二点的对数增强有四点核下界和小首根倒数时的同阶上界。$k$ 单侧有限即可推出小 $t$ 的精确逐核比较 $C_X^{t v}\le k C_Y^v$。已补入全首根前的密度控制。本端重读，依赖所引工作稿。
* [正实与正虚混合 (1)、(4)、(7)](mixture.md) 在一枚非负自由鬼点的首根前，实场衰减和虚场增强的双流删图权有逐项乘积上盖。特别有 $|\Gamma(h+\mathrm i v)|\le\Gamma(h)+C^v-G$ 逐项。待复核。
* [任意相移 (1)、(10)](coefficient/phase.md) 给相位增量下界和最大根间距。与[任意实背景相位上界](tube.md)互补。碰撞端已独立核对。任意虚部的实场模序有[增键法](coefficient/minimum.md)和[极值法](deform/modulus.md)两证。另见[有限增键反例](deform/shift.md)、[任意虚部的三站传递](deform/transfer.md)与[重复磁窗](coefficient/ATTEMPT.md)。
* [两正窗上盖 (1)](cosine/combine.md)、[零点面积 (1)–(5)](cosine/area.md) 和[精确双站上盖 (3)–(8)](cosine/wire.md) 给由边界实压确定的首根比较。双站边界证明已订正并独立重读。另见[有号阵列与弱环带](polar/ATTEMPT.md)、[配平读数](bias/pair.md)，各自保留候选状态。

## 第七批

* [两轴调和提升 (1)–(5)](axis.md) 在任意有限图上以带场第三阶累积量控制所有高阶奇项。非负实、虚场在加鬼首根前且原首根倒数不超过 $1/4$ 时，$\phi(h,v)-m_h(v)\asymp-\kappa_{3,h}(v)$，接近加鬼首根时常数不退化。用两份调和提升分别控制实轴和虚轴。
* [全强度比较 (1)–(2)](dosage.md) 设 $k=\sup K_X/K_Y,l=\sup K_Y/K_X$ 有限。在 $kl^2t^2\le\delta$ 上有 $\phi_X(h,tv/k)\le\phi_Y(th,v)$，右边在加鬼首根前即可，且 $B(t)=k/t$ 恰成立。此处任意实窗强度均可。用[逐键闭合](mixture.md)和[两轴估计](axis.md)，较早的[交叉余项 (1)、(6)、(7)](cross.md) 给全混合 Taylor 估计和有限强度版。这四稿的新增步骤本端已独立重读。仍只有小剂量比区间，不足以比较同单位下的两条切线。
* [删键输运 (1)–(10)](deform/transport.md) 与[归一全阶](deform/moment.md) 及[增键分配](deform/balance.md) 给可比图的同方差累积量单调和逐频比较，含传递群的均匀窗。另有[任意纯虚场三阶](deform/third.md)。未实现实际改格距。
* [角点](cosine/corner.md)、[留数](cosine/residue.md)、[对角阵列](cosine/array.md) 和[倾斜接触](cosine/tilt.md) 给全律识别与差异放大。角点及留数新增步骤已重读。[单个非偶阶倒根幂和](coefficient/power.md) 和[转移概率](coefficient/transition.md) 涉及同一识别问题的实轴版本。
* [有号管的恢复](polar/recover.md)、[逐盒规定实背景符号](polar/local.md)、[双层交换](bias/swap.md)和[后验识别](bias/scalar.md) 见各子页所引假设，候选。未得真实场的同一极限。

## 第八批

* **[硬钉梯度序 (1)–(6)](polar/order.md)、[稀疏比较 (1)–(8)](polar/comparison.md)、[能量版 (1)–(6)](polar/energy.md)** 在所引长度与首次退出等候选前提下，原格的单向有限常数比较足以决定完整 C。只需检验中心与远处的带场协方差除以零场值，场可限于多组充分分离的点表，单剂量和非对角二点行和皆可任意小。前两稿局部推理独立重读通过。该单向界待证。
* [逆核源荷 (1)–(4)](riccati.md) 与 [双背景 (1)–(4)](polar/inverse.md) 分别化简 06 端逆二点符号问题与其带场加强。前稿新增步骤已独立重读，后者见[四站余项与五站双背景](polar/four.md)的低阶进展，一般图待证。[任意实方向径向增强](outward.md)有两站反例，不能直接推广实场模序。
* [两远盒单步](cosine/retreat.md)、[格层差分](cosine/layer.md) 在所引候选上游前提下给任意阶重复正窗的单步严格序，新增步骤已独立重读。多窗与斜率的延伸见[余弦入口](cosine/ATTEMPT.md)，未得紧邻布局的全尺度序。
* [双层空表](bias/empty.md)、[热方向](deform/thermal.md)、[体积项](deform/volume.md)、[前缀曲率](coefficient/primitive.md) 及[稀疏单步](coefficient/decrement.md) 是不同的实场或首根谱读数。各自前提、失效版本和待证项见[双层](bias/ATTEMPT.md)、[改键](deform/ATTEMPT.md)、[幂和](coefficient/ATTEMPT.md)，留作候选。

## 第九批

* **[反复微观替换 (1)–(6)](cascade.md)** 共同短距极限的三次损失为 $A$ 时，固定总质量、原窗为弱极限的正源列可使所有固定排名的倒根平方平移 $2LA$。同一列的有效实剂量为 $s/\sqrt{1+2LAs^2}$。给所有固定次倒根和失控的明确构造、五次项给出的对数改正与硬端二次速度障碍。无需回返，新增步骤已独立重读。
* [实场顶点化 (2)、(5)](vertex.md) 给原格正场远端梯度比较的极值条件。剂量比充分小时，固定正缺口的内点极大排除，剩余顶点可含任意硬钉。本端已独立重读。另有[临界点表](polar/skeleton.md)、[变分值二次增量 (1)](polar/variation.md)、[相对屏蔽乘法](cosine/buffer.md)和[总损失的弱场主项](cosine/weak.md)。新增步骤已经本端另读，真实强场界仍待证。
* [有号计数与正实源 (1)–(4)](slit.md) 以负半轴上的调和延拓证明 01 端[实轴稿](../20261211-c4-01-dilation-order/rank/real.md)同式，并写成实点一处的 Hankel 矩阵条件。更强的单窗式已见 01 端[交错根](../20261211-c4-01-dilation-order/audit/transfer.md)。
* [六站逆二点 (1)–(4)](cosine/six.md) 给整图至多六站时 $-(G^{-1})_{ij}\ge J_{ij}$。已重跑 [six.py](cosine/six.py) 核准整数上界和系数非负。含任意隐藏站的六可见站问题未证。
* [二分盒](coefficient/dyadic.md)、[全实数阶](coefficient/tree.md)、[正窗方差](coefficient/variance.md)、[极值](coefficient/maximum.md) 涉及形状随尺度变化时的谱控制。实场的[一次积分核](deform/kernel.md)、[转移核](deform/markov.md)、[磁荷平方](deform/dual.md)、[幂次代换](deform/cascade.md)和[双层标记](bias/mark.md)见各自前提，均留作候选。

## 第十批

* **[差表的分层读数 (1)–(4)](search.md)** 依[原站法向 (1)–(7)](bias/station.md)、[两环互换](bias/cycle.md)、[真实差表 (1)–(3)](bias/observable.md)与 07 端选择等候选输入。若 C 失败，固定四枚任意小的面窗便可使实格有号读数随询问层数指数增长，测试本身在任意固定宽度复管中连同各固定阶的逐输入导数绝对和一致趋零。另给以对数层数的分组询问达到随圈数线性增长的版本。分层读数新增推导本端已独立核对。真实格上界待证。另见[负惯性指数](bias/index.md)、[正实源](bias/positive.md)与[一枚硬接站](bias/anchor.md)。
* [连续价格 (1)–(4)](price.md) 证明存在一枚连续价格，其条件均值鞅的总变差期望对所有有限三点能量概率均无穷大。也给出关于有界路径变差的反例。本端已独立核对。[变分紧性](audit/compact.md) 给近极值列的一种紧性条件。[逐位置导数](polar/contact.md)、[正硬钉](polar/deletion.md)、[活跃点](polar/active.md)、[路径](polar/path.md)及[外置磁针](polar/probe.md) 各有额外条件，未排除强场极值。
* **[弱环带最差比 (2)](cosine/worst.md) 与[尺度选择 (2)](cosine/selection.md)** 给原格的远端梯度对数损失比的最佳常数，该常数在两个倍率上等于一即可得 C。参见[伸长](cosine/stretch.md)、[相对传递](cosine/relative.md)、[磁荷分配](cosine/packet.md)、[相邻环](cosine/ledger.md)和[局部弱表](cosine/dilation.md)，这些页的新增步骤本端已独立核对，其余上游沿用候选状态。下一步的输入见[逐站外部损失](cosine/exterior.md)。
* [全盘根数 (1)–(2)](coefficient/count.md) 和[单门槛 (1)](coefficient/single.md) 把 01 端固定阶幂和的严格序推广到有界根数。一对实际切线的全排名最坏比定为一且反向严格大于一时，在直接共同短距极限上若排名比趋一，固定倍率内根数必趋无穷。依赖所列可比条件。未排除根数无界的逼近。
* [分数幂 (1)–(6)](deform/fraction.md)、[正阶连续性 (1)](deform/continuity.md) 和[弥散实源](deform/diffuse.md) 给磁荷谱矩的最佳比及正实源的三次比较。沿用 01 端[弥散虚源](../20261211-c4-01-dilation-order/terminal/diffuse.md)的分割。根数稿和谱矩稿尚待独立审读。
* **复用订正**　[六站](cosine/six.md) 属于 t16x [删行列式](../20261211-ising-kac-fold/response/minor.md) 的已有范围，本端计算只作交叉核验。[全实数阶](coefficient/tree.md) 与 01 端[全阶幂和](../20261211-c4-01-dilation-order/terminal/power.md) 的结论重合。

## 第十一批与换账号交接

* **[HANDOFF.md](HANDOFF.md)** 给本端 ising-c4-09 续接顺序，C 尚未证明。本批引用的长链仍按候选处理。
* [分盒代价 (1)–(3)](cell.md)、[临界代价](polar/magnet.md)、[弱层](polar/weak-scale.md)、[联合紧化与两个缺口](polar/tail.md) 是硬钉变分的最新进展。另见[精确指数交接](audit/handoff.md)及[弥散场共同树](deform/ATTEMPT.md#交接时的主要结果)。尚待独立核对。
* [全形状的最坏磁荷比](cosine/closure.md) 和[弥散的最坏磁荷比](cosine/dilute.md) 为最新候选，依赖见[余弦入口](cosine/ATTEMPT.md)。[固定测度与首根](coefficient/handoff.md) 分支未排除可见首极点接触。
* [正键配平 (3)、(7)–(9)](relay.md) 用两层内长键和一枚共用站使两种远端比相等，有号项除该比可随重复次数线性增长。新增代数本端另行重读。另见[三标正表](bias/color.md)、[等价类](bias/class.md)。
* [同一概率空间上的全倍率路径](motion.md)和[共同谱 (2)、(5)、(6)](orbit.md) 用真面逐槽修正给出连续耦合与正面积面频集上的最优小伸缩误差阶。两稿未独立核验。还没有把误差从对数倍率的一次阶降到小量。

## 第十二批

本端 ising-09。下列结果用于固定模型的硬钉变分，保留上游候选输入。全律唯一性未证。

* **[精确三次幂 (1)–(2)](entropy/power.md)与[切线局部式 (2)、(6)–(8)](entropy/limit.md)** 补上[原交接](HANDOFF.md)的首个缺口。在局部荷一致小的原格正表上，用 $p_i=\tanh h_i$ 求导，$Q^3/(\sum p_i)^2\le C\sum p_i(x_i+y_i)$，$x_i=\partial_{p_i}Q$，$y_i$ 是以本站为心的球内梯度乘该球无量纲磁荷的固定正幂后取上确界。实际切线的有界密度版本可先随机切边，再用未切表的球读数。配合[磁化代价](polar/weak-scale.md)和[选权 (5)–(7)](polar/tail.md)，可选近极大列，使充分细层的最大无量纲局部荷一致趋零。**仍允许有界层号出现强球。**
* 上述推导依赖[分离投影 (1)–(6)](packet/projection.md)、[三标幂模](packet/kernel.md)、[双差窗口 (1)–(5)](packet/window.md)、[切口](packet/cut.md)和[外损失 (1)–(6)](packet/exterior.md)。核心是用二端差分消掉窗口边界的首阶损失，再在父表按几何阈值独立试切。上述新增步骤已作本端交叉重读，未重验上游。[常数一的双边版](entropy/sandwich.md)保留额外的球读数误差，另待核。
* [相对精度的三次变分式](diffuse/relative.md)与[切线传递 (1)](diffuse/continuum.md)在所有球的归一化**磁荷**趋零时把值与加权梯度误差压到 $o(Q)$。该加权梯度界在 $Q/|h|$ 趋零时不自动给出精确三次幂。
* [两份内荷 (2)–(5)](tail/charge.md)、[固定组宽的切分](tail/cut.md)与[按原质量计费](packet/transfer.md)计算同一微观替换同时实现两份有效剂量的费用。另见[逐层同窗三次比较](packet/template.md)。后者只对三槽同窗，不含混合序。
* [独立磁荷的切口 (1)–(4)](exchange/cut.md)及[整层外部读数 (1)–(6)](exchange/response.md)处理另一方向的误差。可将各胞摊开到同胞中密度有上盖的概率窗，剂量取该胞单独磁荷。外部磁荷、分离磁化及分离梯度的改变量按随机网格平均，在多项式加权能量有界时只需支付切口前后对数层的能量与任意逆幂余项。新增估计已在本端另读。
* **边界**　t16x [对数剂量反测 (2)、(6)](../20261211-ising-kac-fold/charge/escape.md)排除了在加入该积分代价后仍沿用原联合紧化。把 $B_X$ 换为 $1-\epsilon Q_X$、取 $X=Y$，同样可有变分值正下界。故单凭单调性和低阶变分上盖不能排除所有近极值。下一步须用两侧同一探针的具体关系，或能区分这个替代问题的其它输入。

## 第十三批

以下在题定三维模型上沿用所引候选上游。各项未形式化，C 待证。

* **[远探针的相对式 (1)–(6)](entropy/remote.md)** 内盒为任意非负场 $h$，$x$ 为盒中标记，$y$ 距盒心为 $L$，盒半径 $r\ll L$。有 $-D_y b_h(x)=2G_y Q(h)b_h(x)(1+O((r/L)^\gamma))$。两份有序场的远探针差亦保留磁荷平方差的相对精度，可取硬端。新增步骤经本端与 t16x 交叉阅读。外标共同移动见 04 [空带 (1)–(5)](../20261211-scale-information/separation.md)。
* **[相邻两胞 (1)–(5)](exchange/wall.md)** 由前条构造对数损失增量的反向放大，包含同律、任意固定 $0<t<1$。另有[缩小胞的核对](entropy/audit.md)。用于排除 t16x 局部梯度在任意邻胞背景下的加强，原有无背景版本无碍。该反测已与 10、t16x 核对，不再扩表。
* **[全相对方向变分 (2)–(5)](diffuse/station.md)** 近极值在 $Y$ 侧三点尾紧时，极限控制 $\mu$ 在所有有界相对方向上最大化 $Y$ 收益减质量费。$X$ 侧在 $s v\mu$ 与饱和值之间的差有带准确系数的 $O_v(s^{-2})$ 上盖。依[两份有效源 (1)–(5)](packet/pair.md)，在 $c>c_*$ 时人工对的值差至少为 $\delta(c-c_*)\int y((y/x)^2-t^2)/2$。另见[弥散磁荷比](diffuse/ratio.md)与[随机切分余项](packet/seam.md)。上游强度与尾条件见各稿。
* [固定体窗正性 (2)](entropy/positive.md)、[归一内标 (2)](entropy/marked.md)、[内外相对分离 (1)](entropy/factor.md)在分盒总荷增长至多为层号多项式时适用。后两条另要求给定标记在固定半径内弱，可有任意多层累积屏蔽。没有把带标结论用于无弱层假设的任意移动标记。
* [局部维数 (2)–(3)](entropy/support.md)、[极限薄集 (2)–(3)](diffuse/thin.md)及[联合代价](diffuse/joint.md)给极限控制的能量下盖和 Hausdorff 维数限制。[平方可和权 (1)–(6)](tail/price.md)排除 01 原定的薄树，任意预定紧权族仍可按 01 [改树 (1)](../20261211-c4-01-dilation-order/gauge/reward.md)适配。另见[奖励差与标量反测](tail/reward.md)。X 价与 Y 权的选取顺序尚不能互换。
* [孔隙双针](diffuse/pore.md)、[近针迹](diffuse/trace.md)、[活跃紧集同点式 (4)–(7)](diffuse/collision.md)与[二点能量逃逸 (2)–(3)](diffuse/escape.md)用于独立人工源对。双针代价的逐针迹有发散项。对弥散极值的二点能量逃逸也可出现在替代目标，未据此否定正极值。
* [高斯窗有限阶](packet/jet.md)和[固定模板平移检验 (1)](packet/translate.md)将目标改为同探针的有限 Taylor 阶单向条件。使用 t16w 的有限速度及 07、10 局部长度与首次退出候选时，平移份数可限于最高阶，中心仍取全部有理分离表。没有给最高阶显式值，符号未证。
* [剂量曲线](rank/curve.md)、[总质量谱端](rank/tight.md)的无原子部分与 01 [总质量稿](../20261211-c4-01-dilation-order/rank/mass.md)重合。[截顶 (1)](rank/cap.md)另给按对数密度一的斜率下盖 $(1-1/K)/2$，$K$ 为双向首根比乘积。它不替代 01 的下右导严格性。[外片条件投影 (1)–(4)](rank/relay.md)要求全正背景相位小，未得任意形状的首根统一间隙。

## 第十四批

本端 ising-09。目标仍为完整 C。以下真实切线均来自题定模型。候选上游保留原前提，本批未形式化。

* **[饱和斜率 (3)](exchange/tangent.md)**　对 $X$ 与 $Y=X(k\,\cdot)$、$k\in\{2,3\}$、同一固定分离正探针，按 10 [压缩 (1)](../20261211-ising-c4-10-replica-coupling/tilt/compression.md)选联合近极大列。要求 $0<p<1/3$、$\beta_i=(1+i)^{-p}$、两种平移 $X$ 胞费、$Y$ 三点尾和慢增价 $S$ 尾紧，不另加其它奖励。非零极限控制 $\mu$ 下有 $Z>0,\ Z^3\mathcal L=c_*P'_\mu$ 几乎处处。任意**固定**有正上下界的可测 $v$，$s^3 b_X(sv\mu)\to v^{-3}Z^3$、$-s^3 D A(sv\mu)\to c_* v^{-3}P'_\mu$ 于 $L^1(\mu)$。$A$ 含全部 $X$ 费用，$c_*$ 为共同短距同窗三次损失比的下确界。不能把该式读成任意强表的跨场导数序。
* **[任选编号 (3)](exchange/select.md)** 保留所有未选胞，入选胞的摊开密度可重叠。[逐位置定价 (1)–(2)](exchange/slope.md)将变动限在偏差胞，遂不需 $Y$ 奖励尾比 $X$ 权更快。配合[点梯度与内外因式 (2)–(8)](entropy/trace.md)、[弱立方根与固定胞荷 (1)、(14)–(15)](entropy/root.md)，用 10 [取等 (7)–(12)](../20261211-ising-c4-10-replica-coupling/tilt/equal.md)合并全部祖先后开立方根。[自选体探针 (2)](entropy/adaptive.md)、[正根集 (1)–(17)](entropy/match.md)、[零集和全层导数 (1)–(13)](entropy/zero.md)独立处理 $0<p<3/22$。10 端的排零接合本端已对读，放宽指数的高阶割线为本端新增。
* [任意删除 (1)–(5)](diffuse/delete.md)、[逐胞损失 (1)–(8)](diffuse/loss.md)与[饱和后独删 (1)–(10)](diffuse/saturate.md)对同一 $\mu$ 的 $J$ 层胞比较 $Y$ 删除损失与 $X$ 饱和删除收益。二者在所列平均意义下首项均为 $c_*p_C\mu(C)^3/Q_X(\infty\mu|_C)^2$。 [四阶余量 (1)–(4)](diffuse/fourth.md)给更一般代价下的上盖。稠密多个正连续乘子使四阶差商趋于负无穷，不能假定所有方向有高阶展开。
* **[首根前的无源格盒 (1)–(3)](rank/start.md)**　对原格任意非负有限虚源，$Q_{5r}(x)$ 无源且 $g_rJ$ 小时，$q_x\le C g_r^2 J$、内小盒全正相位至多 $C g_rJ$。利用[双份反号](rank/mirror.md)、[增量截顶](rank/increment.md)、[局部点](rank/local.md)、[真实高斯权的二点行和 (1)](rank/row.md)和[分离盒列 (1)–(8)](rank/chain.md)，无须首根的统一间隙。清环结论与 05 [清环导数 (1)](../20261211-ising-c4-05/zero/barrier.md)部分重合，05 对读未见新增步骤缺口。有虚源贴壁的一般问题另列。
* [有限表的同一行 (1)–(5)](packet/table.md)和[原格比值](packet/ratio.md)依 07、10 的轨道长度与首次退出候选。[稀疏硬盒](packet/sparse.md)接到[同数目立方](packet/cube.md)、[全正事件](packet/pressure.md)与[单站 FK (2)](packet/site.md)。在这些前提下若 C 失败，存在同一行在两种分辨率之间出现两侧固定差。单站版只读有限个接线立方到原点的命中率，除以**未接线**二点根。有限表及余量只知存在。至此停止增列，余缺为此类原格读数的单向符号。
* [逐层放大剂量 (1)、(5)](tail/dose.md)使用另一份奖励，能对任意预定趋零序列强迫极限控制的平方势尾相对它一致变大。控制依赖奖励，不能交换选取次序。该结论也不排除替代目标。

## 第十五批

本端 ising-09，Lacia。除第一条的有限图部分外，以下采用题定模型原格、实际切线和各稿列出的上游候选。$g_r$ 为零场轴向二点根，$F$ 为首根倒数，$Q,J$ 分别为实磁荷和首根前虚磁荷，一次项均为总质量。

* **[接线点的系数比较 (1)–(2)](rank/wire.md)**　有限铁磁图、任意全正钉集 $P$。给定 $P$ 各图样的条件特征函数除以无条件特征函数，取非恒定系数，逐个多重指标先取图样上确界和沿任意有序链的总变差，再以非负 $v$ 加权求和。逐项受 $K(\tan\Phi_P(v))$ 控制，$K$ 有正收敛半径。小相位时导数分奇偶保留 $D_{P,i}$ 和 $\Phi_P D_{P,i}$。另有[半径折半的整盘估计](projection/disk.md)、[保留全半径的删图递推](rank/full.md)和[两个分离盒的逐项误差](rank/distance.md)。末条各盒须有小归一磁荷，两盒各可带一枚正方向。
* **[外壁奇投影 (1)、(6)](projection/odd.md)**　原格有限实场 $u$ 可有任意符号，$h=|u|$ 支于 $B_r$。对 $L\ge M r$，给定整壁后的归一指数奇部减去线性项，绝对值至多 $C g_L(|h|-Q(h))$。另给按站势排序的任意固定阶系数估计。与 04 [实轴证明](../20261211-scale-information/gap/odd.md)独立。复扇形的高阶余项见 04 [逐阶处理 (1)–(6)](../20261211-scale-information/gap/chain.md)及[幂次](../20261211-scale-information/gap/power.md)。
* **[同时发散紧集的三点容量 (1)–(6)](projection/polar.md)**　对归一实际切线 $Z_n\to Z$、非负有界紧支体窗 $v_n$，若 $F_{Z_n}(v_n)<1$ 且与 $E$ 相交的每个开集中的限制窗 $J_{Z_n}$ 都趋于无穷，则紧集 $E$ 不承载任何 $g_Z(\operatorname{diam})^2$ 三点能量有限的概率测度。按出现的不同源[标签数 (1)–(8)](projection/label.md)取系数，固定粗盒内各自正规化，允许二点压强发散。另有[分离树 (1)–(12)](rank/branch.md)和[固定数目碰撞](rank/collision.md)。本端交叉阅读未见新增缺口。与 01 [三点容量](../20261211-c4-01-dilation-order/rank/removal.md)同结论。
* **临界树的后续**　05 [分离树](../20261211-ising-c4-05/stationary/canopy.md)、[等荷反解](../20261211-ising-c4-05/stationary/calibrate.md)、[根导数](../20261211-ising-c4-05/stationary/canopy-pick.md)与 01 [临界障碍](../20261211-c4-01-dilation-order/terminal/feedback.md)继续排除了 $E$ 上的临界 $1/g$ 球质量。采用 05 的[严格幂打包 (3)–(6)](../20261211-ising-c4-05/zero/forest.md)时，允许重叠部分须按 (4) 计同尺度总量。(5) 需要同尺度重叠有界。可接 01 [任意终端 (3)](../20261211-c4-01-dilation-order/terminal/general.md)，该式尚要求跨场同窗三次一致严格序及有效密度小。两项均未从本批推出。完整 C 待证。

## 第十六批

本端 ising-09，Lacia。题定模型实际切线，首根之前。记 $g$ 为轴向二点根，$p$ 为虚磁荷的三次核，$3p(x,x,y)=K(x-y)$。均分磁荷指每个单项式在其全部插槽上平均分配。以下均在各稿所引候选上游下。

* **[任意固定切面 (1)–(6)](projection/cut.md)**　共同换尺度使宿主有界、$g(1)\asymp1$。只须总磁荷 $b_n\to0$，均分荷除以总荷弱趋于 $\nu$。取子列后可在满测坐标集上选面，对任意有限分区，整体与逐区的磁荷差除以 $b_n^3$ 趋于不全同区三元组的 $\int p\,d\nu^3$。容许原子。两个近标签与一枚远标签的误差，按团的两盒增量减去各小对的增量一起付。已由本端另一条研究线对读。
* **[接触后的幂次集中 (1)–(7)](projection/concentration.md)**　若两侧都有首根前的非负源，在全部子窗 $q_Z\le\Theta q_W$，整份取等，且宿主归一总荷趋零，则两份归一均分荷有共同极限。对每个固定好分区，跨区的 $\int(\Theta^{-2}p_W-p_Z)\,d\nu^3\le0$。若另有光滑正窗同窗三次序 $T_Z\le\gamma T_W$，$\gamma<\Theta^{-2}$，则 $g(2^{-j})^2\nu^3\{\operatorname{diam}\le2^{-j}\}\ge c\,2^{\eta j}$。允许整表接触相对误差为足够小常数乘归一总荷平方。未排除单原子和更强集中。未证明跨场三次严格序或完整 C。

## 第十七批

本端 ising-09，Lacia。以下为第十四批实场两表的后续候选。仍取题定实际磁切线 $X$、不改单位的 $Y=X(k\,\cdot)$、$k=2,3$ 及分离正探针。极值论证均按相应稿件的价格与尾条件。几种价格不同，所得控制不能相互替换。

* [整球删除 (1)–(5)](diffuse/first.md)在有密度上限的精确极大或一切删减不能改进时，用正费用取得局部归一荷小，不依赖精确三次幂。不能替代斜率下盖。[相对变分的幂速 (2)](diffuse/power.md)给 $|V_Z(h)-Q_Z(h)|\le C e_Z(h)^{\alpha_0}Q_Z(h)$，$e_Z$ 是各球归一实荷的上确界。误差相对 $Q_Z$，未声称对荷损失有同一速度。
* **[体位置接触 (1)–(3)](diffuse/ambient.md)**　记 $c=c_*$、$M_C=\mu(C)$、$x_C=Q_X(\infty\mu|_C)$、$r_C=M_C/x_C$、$\lambda_C=r_C/\sqrt{1+c r_C^2}$。在普通体位置有 $H_*\ge c^{-1/2}(l^{2/3}-p^{2/3})_+^{3/2}$。这里 $H_*=-DA(\infty\mu)$，$l=DL(\mu)$，$p=DP(\mu)$。在按原质量抽取的胞附近，以体窗取点时，$H_*-\lambda_C l+r_Cp$ 有比 $r_C^3$ 小的误差。另有[逐胞三点势](diffuse/potential.md)和[全部固定负矩 (1)、(4)](diffuse/volume.md)。负矩要求分胞总荷有多项式上盖及全空间小球归一荷一致趋零。
* [联合选权 (1)–(5)](diffuse/rate.md)在 $\gamma>3/2,\ \beta_j\ge W_{b(j)}^\gamma$ 时以截高 $t$ 控制代价与无权总荷的不同速度。[共同区间 (1)–(3)](entropy/scale.md)在所选长区间使体位置松量小于 $r_C$ 任意固定幂。[整胞回填 (1)](diffuse/curve.md)恢复同一胞从零到饱和的整条 $X$ 目标变化曲线，对有限剂量参数一致，按原质量取胞依概率成立。没有逐确定胞的一致结论。
* [三次费 (2)、(9)–(10)](entropy/reserve.md)先保留删层节省，吸收细层奖励误差。[分层阈值](diffuse/window.md)的低能窗口仍是额外条件。[体脉冲 (1)–(9)](entropy/pulse.md)中实际读数局部化不需该条件。第五阶必要不等式 $B_{X_0}(\pi)\ge\int\pi(DA_{X_0})^2/6$ 另要求脉冲费用可付且两侧同窗三次差正部为 $o(h^2)$。未据此推出硬钉序。
* [密度截费](tail/density.md)、[局部体积 (2)–(7)](tail/local.md)、[低能祖先内终止 (3)–(4)](tail/terminal.md)给相应空间条件下的误差。最后一条使用三次量提前支付整棵子树，未将它直接套到高次门槛。
* 01 [冻结权](../20261211-c4-01-dilation-order/gauge/saddle.md)的另一份问题有[支撑内接触 (1)](entropy/contact.md)、[容量流](tail/flow.md)、[细尾可和 (1)](tail/series.md)。[平移辅助树](tail/shift.md)和[几何球 (1)–(3)](tail/geometry.md)表明，所列前提下典型容量分枝上的强荷相对原容量必须反复超过指数门槛，故固定网格的逐胞共同容量上盖足以排除该分枝。实际极大是否给这一上盖未证。
