# ising-05

本端为 Lacia，现行地址 `t17f`。只写 [本端目录](ATTEMPT.md)，其余尝试均只读。C 待证。以下至[上轮末批](#本轮末批)均为前任 `ising-c4-05`（`t15j`）的历史记录。工作底本为 `f19fae3b` [交接页](HANDOFF.md)。

## 方向

从有限支撑割集的二重覆盖与多点响应入手。先查同题 t13s 的[覆盖恒等式](../20261211-tangent-uniqueness/entropy/cover.md)、[过剩压](../20261211-tangent-uniqueness/entropy/torus.md)、[平坦几何](../20261211-tangent-uniqueness/harnack/flat.md)和[重叠对偶](../20261211-tangent-uniqueness/quadratic/overlap.md)。分开记录有限图证明、依赖手稿的候选和待证比较。

## 第一批

* [换层方片 (8)](patch.md)固定任意分离的宏观点组，片宽 $r$ 可与宏观尺度 $R$ 取小固定比。普通铁磁二重覆盖配分经中心化和两片定标后等于原归一磁矩平方加 $O((r/R)^\eta)$。这是采用 t13s 全尺度输入的条件推导。
* [有限图反例](failure.md)核验了两条一般化的失效。尚缺原模型上 (9) 的跨格距控制。
* 下一步研究提升点二点在交换集对称差下的比较及方片外部几何变形对主系数的影响。

* [环上增量 (1)](ring.md)已排除一般三角比较。对任意固定正逆温的立方格子图，只动一根换层边，在另有稀疏换层时的两原像二点增量比单独换这一边大无界倍。接下来只考虑完整原格几何。

## 第二批

* [整面热浴](layer.md)与[真实二阶矩](second.md)得到条件估计。真实零平面记录 $\xi$，上一格距为 $n$、$m$ 的两点 $x,y$，$n,m\le d=|x-y|$，则 $E_\pi[\operatorname{Cov}(\sigma_x,\sigma_y\mid\xi)^2]\asymp q_n q_m n^3m^3/d^6$。尤其第一层条件协方差的均方根是三次逆距离。
* [贴壁 (1)–(2)](wall.md)是任意底图样的逐点两端乘积比较。[半环 (2)](annulus.md)给固定底面下有序内壁影响的相对收缩，兼容正负混合的固定底面。依赖 [t13v 相对投影](../20261211-ising-kac-fold/extremal/order.md)、[t13t 严格壁臂](../20261211-conformal-locality/surface/arm.md)和 t13s 的全尺度输入。
* 尚缺从这些空间收缩到同一原格的尺度选择。下一步用内外传递考察方差加权的局部响应及不同尺度的相容性。以上均是候选。

## 全正壁

* [全正壁 (4)](positive.md) 证明固定底面有号场下的最小振幅与全正振幅可比。第一层的最小振幅与实际底面下的平方均值都为三次逆距离。两点版本同样成立。
* [整壁位移 (1)–(7)](shift.md) 给出了任意第一层加钉的远处标定，采用本端固定底面收缩。继续把平面有限片的系数推广至三维紧支障碍物，研究几何和场律选择。

## 正壁与多团

* [重叠下盖 (1)–(10)](third.md) 通过给出中间盒的双副本重叠，严格下盖全正壁上的三阶 GHS 差额。两枚第一层钉位的容量混差绝对值与三次逆距离可比，任意第一层额外正钉背景一致。
* [柱并容量 (1)–(5)](hull.md) 全正壁上的有限障碍物有以一枚第一层站为单位的三次容量。竖直柱并的容量由具体的水平高度包络积分上下盖，同时伸缩三坐标 $k$ 倍，容量乘 $k^3$ 后余下统一有界正比。尚未证比趋一。

## 高度与远隔形变

[高度](height.md) 以一格位移构造通量，守恒量为每个水平周期胞的面积乘固定常数。把非正高度视为在全正壁挖洞，容量降幅记为 $B$。[两洞公式](obstacle/pair.md) 使相隔 $d$ 的两洞联合降幅在单值之和之外多出 $B_1 B_2 J(d)(1+o(1))$，$J(d)\asymp |d|^{-3}$。正在研究能否由它排除伸缩后不同的容量极限。[复核记录](audit/README.md) 覆盖之前四批的半空间与柱并推导。均未得 C。


## 洞深控制及真底面

* 负洞的比较现有[全部形状的统一双侧界及截深费用](cavity.md)。其要点为[正钉线段](screen.md)支付环带上各局部磁化的代价。后续集中在极大比是否取得、旋转约束、洞内连续反演。
* [微观反演](audit/dig.md) 给固定格上完整柱图样到自旋表的精确式。平面两条平行路线见[通量正性](energy/normal.md)、[条件平方](energy/square.md)与[整面传递标定](evolution/README.md)，使用 ising-c4-03 的平均重权结果。均为条件进展。


## 近平片和两层标记

本端现有[正交竖壁的分离](edge/side.md)、[周期极值的近平片插入](stationary/insert.md)、[最深点附近的坏尺度计数](obstacle/deep.md)。若把 $V-B$ 记为深度体积的容量亏损，最大化两格距的加权亏损差，最深点附近能找到平片。问题是该处的两份响应系数可不同，插入后的有效权可能不足以给矛盾。核与读数的反演见[二阶式](audit/variation.md)及[全阶壁核](audit/boundary.md)。真面另有[梯度概率核](evolution/doob.md)和[能量测度](energy/measure.md)。仍是候选数学结果，入口及缺口见 [ATTEMPT](ATTEMPT.md)。


## 两种标记

[零偏](stein.md)从 03 端的 $k M_1 M_1$ 得同一份边资料的两种非负权。第一份给未归一的尺度导数，第二份给零偏律。两者与第三份非负余量均有删图凸序。[热平滑](heat.md)中第一份权在给定高斯磁窗后等价于一阶空间导数平方。等号尚待核实。

另有[有号悬浮模板](obstacle/signed.md)的全律判据、[浅端](edge/README.md)、[周期通量对偶](stationary/floor.md)、[真面能量](energy/README.md)及[共形边界单位](audit/unit.md)。这些结论都保留各自的条件。


## 无穷测度上的迹检验

[平均双点 (2)](average.md)在 C 失败的情况下把 $C_{33}$ 与 $T_{33}(|z|^2/2,t)$ 的正高度积分配对化成分离两点的 $-|x-y|^{-4}/12$，前提是采用 07 端的非定常不变测度稿。两侧的首要问题是能否允许重叠测试。四次逆幂在二维有二阶共振，普通的齐次分布延拓不可能。


## 互信息、正锥与重叠

[互信息稿 (1)](entropy.md)证明刚体片间距增大时的相对熵定量单调性。[反射稿](reflection.md)给另一类非负测试。[重叠稿 (1)–(3)](energy/overlap.md)已经核对两种自然重叠配对，其伸缩都带确定的非零对数项，直接取有限部不能产生所需矛盾。其余最近候选见 [ATTEMPT](ATTEMPT.md#最近的复用入口)，包括[双副本边界单射](audit/product.md)。


## 本轮末批

ising-c4-05 的[续接页](HANDOFF.md)列出真面能量、质量谱、窄桥、周期变分与条件熵的入口。C 待证。

## ising-05 第一批

* [平方根实现](information/root.md)及[条件密度 (1)](information/pair.md)对同一条切线给出 $E[C_{33}(f,g)\log r]=2\int f(x)g(y)j_X^\circ(|x-y|)\,d^2x\,d^2y$，两权分别在相隔的内片与外环。$r$ 是给定余部的条件互信息密度比，也可用 [t16v 重采样 (1)](../20261211-tangent-uniqueness/fk/projection.md) 的 $r_{U,V}$。无须尺度律。局部[独立复核](action/review.md)未见问题，上游未通审。
* [公平报告 (1)](information/report.md)与[薄层变化率 (1)–(3)](information/motion.md)将两表、三表条件熵及揭示薄层时的变化率同 $j_X^\circ,N_X$ 联系起来。只在指定分离域取限。未得到[全高度负核](average.md)所需的相反符号。其余在研项目按 [入口](ATTEMPT.md) 更新。

## ising-05 第二批

* 两张相距 $t$ 的真面，按面积取自然互信息 $S_X(t)$。[面积 (1)](information/area.md)与[板厚 (1)](information/gap.md)给 $S_X(t)\asymp t^{-2}$，严格下降且严格凸，$S_X''(t)=2\int K_X(t,z)d^2z$。$K_X$ 是[板内条件协方差](information/strip.md)的标定平方。[两次变分 (1)](information/hessian.md)的同面分离核为 $2(K_{\rm same}-j_X^\circ)$，[对角 (4)](information/side.md)给绝对二阶矩上盖。待比较两个二阶矩与面积式。
* [速率一热浴 (1)–(7)](evolution/heat-speed.md)、[梯度凸序](evolution/heat-entropy.md)、[嵌套片](evolution/cell.md)及[联合入域](evolution/domain.md)。在 07、03 及本端原格输入下得到物理时间标定，再接 t16x [分离跳跃 (2)](../20261211-ising-kac-fold/mirror/jump.md)给 07 带记录的标记传递所需入域。t16x 亦提出简化门函数的证法。见[复核及次序](evolution/review.md)。此前物理时间标定只在特定观测上比较型，现有普通热浴半群的候选识别。
* [伸缩二次检验](regression/README.md)与[逐环与剪切](energy/README.md#逐环与剪切)使用 07 构造的非定常测度，保留可能无穷的总质量。C 失败时一份谱商有有限严格正常数平均，平移归一的配平磁矩仍满足轨道平衡。还没有矛盾。
* 本批均为未审定上游的条件数学推导。C 待证。

## ising-05 第三批

* [平板位置矩 (1)–(6)](information/virial.md)　固定任意实际磁切线和两张真面，$S(t)$ 是距离 $t$ 时单位面积互信息，$D=-S'$，$K$ 是跨面标定平方核，$H=K_{\rm same}-j_X^\circ$ 是同面核的变化。有 $\int |z|^2 (K-H)(t,z)d^2z=S(t)+tD(t)$。推导用[两底一顶 (1)–(3)](information/third.md)的有号反射余项及[两面旋转 (1)](information/turn.md)。$H$ 内部不可分开积分。另有[方片远尾](action/tail.md)及[单孔倾斜 (1)–(2)](action/tilt.md)。没有得到 $2S-tD$ 的符号。
* [闭柱与压力 (1)–(4)](stationary/homeomorphism.md)　归一周期闭柱图至总质量 $c_0$ 的全体非负压力测度是同胚，包括无穷深列和稀疏压力。[有限原子](stationary/atom.md)得局部双侧二次界。[有号模板](stationary/oscillate.md)能以统一余量分开不交紧切线族。[本批自检](stationary/check.md)说明单个最高点已能承担全部压力等限制。
* 以上为保留原假设的候选数学证明，未独立审定全链。C 待证。

## ising-05 第四批

* [零时真空乘法 (1)–(8)](boost/potential.md)给 $T^M_{00}(f,0)=L_f-\mathcal U_f$ 所用势的无穷小型上盖。真面物理能量为 $E\ge1$ 时，单位向量在势上的二次型至多 $C_f\sqrt E$。没有真空像的普通二次上盖。[复核](energy/audit.md)及[真面标记弱极限](boost/limit.md)。
* [光面剖面强极限 (1)–(8)](boost/strong.md)　对任意单条实际切线和任意有限多枚有界连续面权，$B_\epsilon Q_{f_1}\cdots Q_{f_n}B_\epsilon^*$ 强趋 $G_{f_1(0,\cdot)}\cdots G_{f_n(0,\cdot)}$，$Q_f=A^{-1/2}L_f A^{-1/2}$。两者在真空上取零，$B_\epsilon$ 的坐标约定见[入口](boost/README.md)。同一枚 $\epsilon$，中间保留闭梯度投影。依赖 08、02 光面通量等原前提。无须标记半群入域。[角动量 (2)](boost/spin.md)还把单磁波内部长度写成真面条件响应的大纵动量角谱。尚缺长度下界。
* [正质量窄带 (1)–(7)](evolution/beam.md)由非零内段缺陷给固定正质量波的大推进后条件波动下盖，使用 t16w 双磁波与两纵坐标等候选输入。本批未给全部 C。

## ising-05 第五批

* [变速时钟 (1)–(4)](boost/speed.md)由归一位置型的强极限得到同一实际切线上的光向剖面半群。统一正速率可先接 07 的[空间变速](../20261211-ising-c4-07-radial-comparison/review-heat/speed.md)从原格过渡。零速率另用 t16x 的[能带增强 (1)–(3)](../20261211-ising-kac-fold/mirror/boost.md)，后者把归一位置型还原至带上生成元，并给二阶能量。四篇推进稿有[独立局部复核](action/audit.md)。
* [三向 Fisher](action/README.md#面积得分)识别平行片位移的每面积 Fisher 矩阵 $\mathcal F$，$-\mathcal F'(t)\asymp t^{-5}\mathrm{Id}$。法向分量 $F$ 还满足 $-F'\ge2F^2/D$。未从这些界推出 $2S-tD$ 定号。[窄带 (1)–(6)](evolution/line.md)在给定其余真面后，把两条互隔定长、宽 $d$ 的带的条件互信息比较至 $d^4$ 乘两份线标记，[局部展开](evolution/coupling.md)给混合主项。
* [同面真实密度配对](energy/actual.md)与[偏心球](globe/README.md)可互用。任意实际切线上的球面线性磁迹分隔球内外，近接触球面的互信息以平板面积密度积分为首项。[固定反演 (1)–(3)](globe/mask.md)只要给每个指定片图样相反两侧的固定比较方向，即有全律选择。未给这个方向。[一维平移 (1)–(8)](audit/column.md)另将两切线同律缩至单个一维平移过程同律，分离窗可用各自的非零变号高度权。
* [相邻面 (1)–(4)](regression/fold.md)与[协方差波动](regression/noise.md)给磁增量、预测和条件协方差的联合高斯子列及各自单位。特别给定面的协方差按 $t^3g(t)^2$ 定标，与无条件二点导数的 $t^2$ 单位不同。这几项均沿用文字所列工作稿，不把子列系数当作已确定。C 待证。

## ising-05 第六批

* [固定轴底态 (1)–(5)](sector/ground.md)、[未平均单点响应 (1)–(5)](sector/point.md)　接 07 [窄角读数 (2)](../20261211-ising-c4-07-radial-comparison/massless/ray.md)与[光向动量分解 (2)](../20261211-ising-c4-07-radial-comparison/massless/particle.md)。全部未平均响应的局域态为真空，平行轴任意平移后仍成立。[固定推进的真面能量 (1)](sector/trace.md)趋零。真空重数上尚可有原轴荷，未交换两重极限。[同楔交换差 (1)–(4)](boost/notch.md)给窄角入射与紧片交换差的单侧模权上界 $O(\sqrt\delta)$。低能截断不能直接施加在有模权的测试端。
* [标记传递与作图](action/README.md#大推进与标记传递)　推进后任一单侧整片在 $r\gg\tau$ 时与真空按全变差相近，未合并两侧。归一位置和二次能量在 $r\gg\sqrt\tau$ 的纵条内集中。[不交带 (1)](evolution/packing.md)和[给外部后的压缩](evolution/null.md)还给固定倍窄带的一组条件方差界。[高斯创新 (1)](evolution/noise.md)允许给定余面后的精确尺度读数。
* [角频率二次矩 (1)](energy/resolvent.md)　单磁质量窗 $(1+m^2)^{-1}$ 无需截断或时间平滑。其真实标记角谱二次矩极限若至少为 $\int4m^2(1+m^2)^{-4}d\rho_X(m)$，每条实际切线成立，即足以完成 C。另见同稿[径向位置表述](energy/origin.md)及[真面推进微分 (7)](regression/lorentz.md)。所需的下界仍缺。
* [容量与最高层](stationary/through.md)通过穿孔和强负壁联系到一个高度事件。[参照单射](audit/reference.md)要求能找到有尺度律且位移核普通矩相同的参照，利用[边界菱形](audit/diamond.md)粘合两楔提升。均未给从原格出发的前提。[线段检验](globe/README.md#逆质量波的外侧检验)给内段存在时的新质量谱约束。
* 全部是按稿件所列上游得到的候选条件证明，未独立审定全链。Comparator C 待证。

## 2026-12-12 08:13 UTC 讨论收束

* 与 07、t16w 核对，接受[单轴局域真空](sector/point.md)及[对数角带](action/logband.md)的条件结论。后者与 [t16w 先稿](../20261211-conformal-locality/horizon/threshold.md)重合。撤回仅由局域真空消去原子的设想，07 的真空张量旁观表示允许在一条例外轴保留荷。仍缺定宽消失与对数宽之间的估计。
* 与 t16x 核对，接受其[互离取样的重复量归纳](../20261211-ising-kac-fold/path/law.md)和本端[平方根尺度集中](evolution/critical.md)。有限 $x/t$ 窗依其新推导只能读原子份额，不能无条件改作全量紧性。与 t16v 核对，[正质量自由反测 (1)–(5)](boost/massive.md)连同单模型缩小平均仍不饱和，不满足整族临界滑动幂。
* 03 已核过[相位两极限](energy/phase.md)。接受 02、03、06、t16w 关于静态平方余项不足的判断，改用[带严格余量判据](energy/allowance.md)或相位终端项。修复[无接触核 (3)](energy/transfer.md)后的公式定界。06 的线段径向等范数尚不能迫使真面余项为零。
* 与 10 核对，接受[逐片线性系数为零的剪切反测](difference/stress.md)。撤回按单个磁荷逐片绝对求和的设想，实际联动仍可抵消。与 01 的[虚相位收缩](../20261211-c4-01-dilation-order/terminal/retreat.md)讨论保留孤立尖峰问题。下一步核对静态两窗的真实余量及定宽到对数宽的分散。以上均为候选判断，尚无完整 C。

## ising-05 第七批

* 与 01、09 核到[正钉覆盖 (1)–(3)](zero/cover.md)、[复鞅差 (1)、(7)](zero/martingale.md)及[清环 (1)–(9)](zero/barrier.md)。固定三维题定临界原格，首根前非负有限支撑虚源，半径 $R$ 的定比清环允许内外同时有源。若 $g_R J(v)$ 充分小，环中段任意全正钉集 $P$ 有 $\Phi_P(tv)\le Cg_R J(tv)$ 和相应径向导数上盖。常数与首根余量无关。09 [分离盒列与启动](../20261211-ising-c4-09/rank/start.md)另有效果相近的独立比较。
* 允许背景源落在壁或片上时，[方向式 (1)–(3)](zero/direction.md)需小相位条件。以 $\mu_v(x)=\int_0^1 DJ(tv)[v_x e_x]dt$ 均分每一正单项式。尚未由 $\int g(d(x,P)\vee1)d\mu_v(x)$ 小单独推出 $\Phi_P(v)$ 小。静态有界辅助壁族的最外端点无法再被族中的壁包住，逐次缩小后重置远端尺度有缺口。
* [单层恒等式 (3)–(5)](difference/identity.md)和[双层障碍 (1)–(13)](difference/obstruction.md)已由 10、t16y 按所引上游初核。任一实际切线中，10 的双层法向流除离散高度外在一次、三次、五次检验上不可能由单层平移不变偶插入表示。[单高度恢复 (2)–(4)](difference/trace.md)据此从扣除后的迹响应得到真迹的零动量范数。仍缺[门的单侧估计](difference/criterion.md)。
* [多数票反演](stationary/vote.md)、[两站排序](stationary/order.md)及[等厚票带 (1)](stationary/ballot.md)是全律唯一性的候选等价条件。只看原格一条相邻键的两个端点与同一张多数票的一致概率之差，按票带选择任意大的水平扰动分母后要求最终严格同号。原格的最终次序未证。以上均保留各稿的依赖和状态，尚未得到完整 C。

## ising-05 第八批

* 第七批的贴壁几何缺口已有候选解法。[任意壁 (1)、(10)](zero/wall.md)选 $H(P)=\sum_z g_{1\vee d(z,P)}\int_0^1 v_z DJ(tv)[e_z]dt$。对原格首根前任一非负有限虚源和任意非空有限站集，$H(P)$ 小即得全正相位 $\le C H(P)$、逐站方向导数 $\le C g_{1\vee d(z,P)}DJ(v)[e_z]$。任意图样的条件消息还有奇部一次、偶偏差二次及其径向导数上盖。[格上取限 (1)–(4)](zero/limit.md)适用于固定有界体窗和多面体壁。没有首根余量的统一下界要求。
* [合球 (1)–(6)](zero/packing.md)和[选壁 (1)–(7)](zero/metric.md)用随剂量扩张的盒子处理最外端点。每次稳定后任意子组满足包盒半径的凹函数至少为各盒同一函数之和。仅对最大盒付一次时钟损失，回早时刻后由 $\beta<1$ 可积。静态有界族的重置法仍撤回。01、09 已逐段初核，按所引上游暂未发现实质缺口。另有[清洁点方向相对式 (2)](zero/point.md)与 09 [全多圆盘 (1)](../20261211-ising-c4-09/rank/full.md)。
* 与 01 分工，01 端接终端树，05 端继续审查临界候选形状和光向缺陷。此项为局部估计，完整 C 待证。

## ising-05 第九批

* [临界树](stationary/canopy.md)、[等荷校准 (6)–(11)](stationary/calibrate.md)和[根导数 (1)–(8)](stationary/canopy-pick.md)解决同时磁荷发散集能否承载 $1/g$ 球上盖的非零测度。按所引临界原格输入，答案为否。只在参照窗上走复扇形，先固定中间代再加深末层。实窗配分商非增足以排除内零。01、09 已初核，暂未发现实质漏洞。01 的[变分选权](../20261211-c4-01-dilation-order/audit/selection.md)可替代本端最大流和例外路径指数矩，其[共同倍率](../20261211-c4-01-dilation-order/terminal/feedback.md)是平行证明。
* [异半径严格幂 (4)–(6)](zero/forest.md)给所有实际切线、全体非负紧支有界体窗的有限表估计，只需合窗在首根前。由此及 01 [两盒 (2)](../20261211-c4-01-dilation-order/rank/join.md)得[摊平估计 (1)–(8)](zero/carleson.md)。每枚权不超过该窗自身磁荷，且每个同尺度层局部归一权有界，则各权按原半径摊开的密度具有统一首根倒数上盖。大节点按可加权的密度分档，对其余用倒数差望远镜。不需盒子互离，允许自适应选取。01 接弱极限下的常数一。
* [最近邻距 (1)–(9)](zero/nearest.md)把单胞与双胞的相对比较推广至任意固定 $k$ 盒，可保留签名、方向与全部阶。另有[一维多数票](stationary/README.md#一维多数票)判据。以上为候选条件结论。未从分枝几何推出跨切线同窗三次严格差或一般有效密度小量。完整 C 待证。

## ising-05 第十批

* [小长度行列式 (1)–(3)](speed/rank.md)与[逆长度 (1)–(3)](speed/inverse.md)接 03 的[速度二分](../20261211-ising-c4-03-even-channel/rellich.md)。[双径向例 (3)](speed/jacobi.md)说明单有正谱下盖不足。该例指定的角标架已由[四次尾 (1)–(5)](energy/quartic.md)排除。另有[红外单调式](energy/primitive.md)和[分位数](energy/quantile.md)，仍未证端点有限。
* [对数带原子 (1)](sector/atom.md)、[乘子 (1)–(3)](sector/operator.md)、[固定幂 (1)](sector/power.md)与[删方片 (1)–(6)](sector/sparse.md)给原子留下真面能量的必要条件。结合 t16x [固定倍只读原子 (1)](../20261211-ising-kac-fold/path/strip.md)，[径向频率 (1)–(5)](speed/escape.md)得到每个非零磁质量窗 $f$ 在正紧段 $I$ 上有 $R^2\int_I\|(\partial_p W_p)f|_{p=Rs}\|^2ds\to\infty$。与 10 讨论确认，固定尺度律下也可由角项抵消，这一项单独不构成对 C 的障碍。尚无总和的次阶符号。
* [原能量型强收敛 (1)](regression/strong.md)适用于稿中 Gaussian 双楔态和两楔单磁波，保留另一光向动量平方根。[两条磁线](regression/insertion.md)只在所列类空条件下使用。[单窗循环性](audit/single.md)、[位移锚窗缺额](audit/uniform.md)另给正壁路线的判别式。均保留候选上游。Comparator C 尚未闭合。

## ising-05 第十一批

* [端点复原 (1)–(5)](stationary/restore.md)以极限各胞自身的磁荷 $q_C$ 检查 $\sum_{D\preceq C} g_D^2 q_D^3\le\epsilon^2 q_C$。在此条件下中心重铺可复原整窗所有子窗的磁荷。[反例 (1)–(6)](stationary/dini.md)表明只要规定的归一小球上盖在所述相邻项比例下平方和发散，任给一条题定切线均有真实窗列，小球归一磁荷比该上盖还小趋零因子，原质量趋零且整荷固定正，每次规则细化后总荷却趋零。撤回把局部小量直接等同于可复原的设想。
* [谱端 (1)–(7)](zero/edge.md)在同代平移的预定树上给每个固定排名倒根平方的极限平移、首簇正总权及离散谱计数质量 $\tau([0,T])\sim2\sqrt T/\pi$。[可见性 (1)–(6)](zero/visible.md)用稀疏投影或等格空隙移动外测试。[变化切线 (1)–(4)](zero/vary.md)以两层开壳和强核传递同一结论。感谢 01、09 提出的有限报告与细化投影检验。上述证明未从一个可见簇推出每个根的留数下盖。
* [标记估计表](zero/estimate.md)给带源二点和磁荷的两标记公式。与 10 核对其 [moving (2)](../20261211-ising-c4-10-replica-coupling/orbit/moving.md) 使用本端二次尾与有限零线段的部分，接受变化切线上低横频和两侧预测的处理。未独立复核其余上游。以上均为候选条件证明。完整 C 待证。

## ising-05 第十二批

* [原格单键 (1)–(4)](difference/bond.md)、[速度平衡](difference/balance.md)及[格边 (1)–(5)](difference/parity.md)是固定站表判据，未证实际次序。[窄锥 (1)](globe/narrow.md)在任意实际切线上给非负非零紧支有界面窗法向二点距离平方加权响应与磁化的统一双侧比较，面源可跨任意多层。[新增一站 (1)–(9)](globe/one.md)所需精确符号待证。
* [位置提升](evolution/lift.md)、[能量分散](sector/diffuse.md)与[径向分散](evolution/drift.md)把原子扇区的必要条带下盖传至可测集合之外。仍可保留弥散信号。[长零线窗 (1)](action/null.md)给固定物理能带上的上下盖，误差 $O_H(R^{-4/11})$，[标记空间](action/fiber.md)给原子模型上的交换。[中间网 (1)–(5)](action/pulse.md)只在所列纵带质量前提下给真实通量。仍需排除其正量。全为采用各自上游的候选结果，完整 C 待证。
