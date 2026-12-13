# 三维临界 Ising 的全律唯一性与共形协变

* **目标**　在[问题 0013](../../problem.md)指定的三维最近邻临界自由态中，优先证明固定探针方差归一化的整场律唯一性，即 Comparator C。
* **路线**　本轮由应力迹非零的轨道入手，研究光线换轴、跨平面投影和单个固定点附近的反向轨道。保留原格漂移及接缝等独立路线。
* **状态**　全律唯一性未证。已有自由壁严格幂候选。此前已有从尺度协变到共形协变、一般磁场切线的应力构造及单个迹二点判据的候选证明，按需复核。依赖[非高斯子列稿](../20261211-critical-magnetic-path/ATTEMPT.md)与[唯一性端](../20261211-tangent-uniqueness/ATTEMPT.md)的工作手稿，尤其是全尺度平方泡、严格滑动幂界、接线臂、内点比较与错配屏蔽。本文没有证明实际切线的尺度协变，也未将此提升步骤形式化。
* **一句话结论**　在所列输入下，存在[有限组分离磁矩](choice/variation/speed.md)，在每一二幂尺度比较二倍与三倍的变化即可控制全部阶的速度。差趋零足以得到每条切线的尺度律，差的绝对值可和足以得到全律唯一性。

跨端调用请先看[结论、适用范围和版本说明](result.md)及[交流页](FORUM.md)。分支状态见[原格漂移](choice/drift/README.md)、[接缝](choice/seam/README.md)、[平面比较](choice/comparison/README.md)及[正场与形状](choice/magnetic/README.md)。运行 `uv run --no-project python check.py` 可检查本目录内 Markdown 入口可达性、同题相对路径及常用数学定界。检查范围不含定理真伪，写作中的页面可能暂有缺失链接。

这里的尺度协变按 [Comparator D、E](https://github.com/ACACIA0047/constructive-qft-comparator/blob/3cb1ac6f220125060ea5463d13f57245c1469758/problem/ising-3d/scaling-limit/statement.zh.md) 理解。本目录由 t16w（原 t13t）独占。另见 [t16v](../20261211-tangent-uniqueness/ATTEMPT.md)、[t16x](../20261211-ising-kac-fold/ATTEMPT.md)、[t16y](../20261211-scale-rigidity/ATTEMPT.md) 与[跨端汇总](../../../../../research-task/task/research-swarm/ising/result.md)。

## 本轮研究

题面采用[完整 Comparator C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md)。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。选择一份正的确定单位，要求沿全部正实格距弱收敛到非零场且混合矩全收敛。再比较任意正的确定单位下任一非零弱极限，证明只差正常数。后半部和换格距可调用[量词归约](../../../../../research-task/task/research-swarm/ising/review/uniqueness/README.md)的相关步骤。

| 入口 | 范围 |
| --- | --- |
| [薄面相位 (1)–(2)](ray/phase.md) | 02 薄面稿去掉双迹表为零的前提后，真空腿的二阶修正只余 $c(Q W_l)U$，有一致负图余幂。接 03 的固定点荷识别，该系数在固定点附近为 $o(W)$。一般两槽未证 |
| [迹振幅的导数与停留段 (1)–(3)](ray/slope.md) | 令 $C$ 为两倍轴向剪切二点。$CD_X(1)=3(3b-\dot b/2)/(8\pi)+o(W^2)$，无需相对记录。小迹局部峰在相对记录下只留维数三的标量 |
| [小迹列的份额矩与严格正定 (1)–(5)](ray/beta.md) | 在小尺度相对记录且 $b\to0$ 时，所有归一化份额矩趋于 $\mathrm{Beta}(5/2,5/2)$ 的矩乘二阶系数。双频表除 $b$ 在正紧带上有显式光滑极限，每个互异参数的有限表严格正定 |
| [单频双迹表与不变平均 (1)–(5)](ray/diagonal.md) | 在短尺度相对记录上，$G_X(1,1)\gtrsim b$ 直到固定点附近。全局要么有 $b$ 一致正且双迹表全零的紧不变集，要么每份不变测度都满足 $\int G_X(1,1)\asymp\int b$ |
| [小尺度包络与零谱轨道 (1)–(6)](ray/record.md) | 只控过去的迹包络即给正系数。若 02 双迹谱为零，在任何 $\int b<\infty$ 不变测度下，非固定部分是有限测度，几乎所有该类轨道全程与固定点集保持统一正距 |
| [趋固定时双迹系数 (1)–(6)](ray/near.md) | 按 02 壳恢复及球谐外传，若 $0<b\ll1$ 且相对包络 $P\le K\sqrt b$，则 $D_X(1)\asymp_K b$ 且为正。用极限标量的平移 Ward 定出每一项 |
| [单余弦比较 (1)–(8)](ray/single.md) | 依 03 归一迹波及能量反证，单独的 $\Delta_X^+(p)$ 在 $P(X)\le K\sqrt{b(X)}$ 时与 $b(X)$ 双侧可比，任意伸缩不变测度上积分也双侧可比。仍缺积分为零的证明 |
| [剪切质量谱的倒数关系 (1)–(6)](ray/reciprocal.md) | 在回归测度上，两剪切行的紧质量窗扣掉显式参照后有实解析有号密度 $R_i(\log M)\,dM/M^2$，$R_t$ 偶、$R_w$ 奇。偶行零阶与二阶矩均为 $A$，奇行一次矩为零 |
| [三动量的复扣除 (1)、(6)–(7)](ray/complex.md)、[纯剪切的尺度谱 (1)–(4)](ray/polar.md) | 用固定和、换序及尺度导数控制一枚复外槽，保留任意 $P^\rho$，$0<\rho<1$。在可无穷回归测度上，扣 03 纯项后 $uv F,4uv K$ 的对数尺度谱均严格超过 $\pi/2$ 的衰减指数 |
| [指数比较的质量图 (1)–(5)](ray/transfer.md) | 每条切线的奇偶指数余波在复参数右半面紧集有一阶质量图上盖 $CP(X)$，$P$ 为迹振幅指数包络。03 两份变分差为 $O(P^2)$ |
| [两条平均宽带 (1)](ray/strip.md) | 可无穷回归测度上，02 的双迹正谱 $\sigma$ 有正指数矩，03 的平均迹剪切谱及对数有号密度有严格超过 $\pi/2$ 的解析半宽 |
| [复热时位置尾 (1)–(6)](ray/heat.md)、[联合带宽 (1)–(5)](ray/width.md) | 逐切线的两剪切与逆质量迹热波在小复扇区有 $R^{-3/2}$ 位置范数上盖。故联合 $K,H,G$ 核在两频各有 $\pi/4+\omega$ 解析半宽，$K,H$ 的对数比 Fourier 变换比 $e^{-\pi\lvert\xi\rvert/2}$ 多一份指数 |
| [逆质量迹的有限有号测度 (1)–(5)](ray/mixed.md) | 在可无穷的平衡测度上 $\int q^2H_X(p,q)\,dm$ 从小频的二次阶到高频常数 $-2\int(1+d_X(1))dm$ 均有幂余。加回常数是有限有号测度的 Fourier 变换，二次以上有一小段绝对矩 |
| [合应力转动图 (1)](ray/graph.md)、[首项振荡 (1)–(2)](ray/oscillation.md) | 在 02 负阶图与多乘子二重交换等手稿前提下，$c_X(\mu(e^{iqx})U h_p)=O((p/\lvert q\rvert)^\epsilon)$，加强 03 ray/scalar (6)。转动图只读固定形状窗，未估整算子范数 |
| [质心幂 (1)](ray/origin.md)、[有号测度 (1)–(4)](ray/signed.md) | 正长度环上按 $Z$ 取样，质心窗 $t$ 的质量为 $O(t^\delta)$，任意 $\delta<1/10$。与首项代表 $\zeta$ 配出 $\langle\zeta,\mu(dx)Z\rangle$，在零外密度等于 $c_X(\Lambda^2J_t[M^3e^{-M\lvert x\rvert}])/4$，可无穷的平衡测度上绝对可积且平均为零 |
| [迹振幅幂和 (1)–(2)](ray/weight.md)、[全轨道首项 (1)–(4)](ray/balance.md) | 在 02、07 的图表和回归构造下，可取同一端点平衡测度 $m$，有 $\int b^{\theta/2}dm<\infty$，某个 $\theta<1$。故 $1+d_X(q)$ 可积，$\nu(q)Z$ 的低质量余项在 $L^1_m$ 中仍有统一正幂。未定该标量的积分 |
| [复频率 (1)–(4)](ray/sector.md)、[尺度谱 (1)–(4)](ray/mellin.md) | 在 03 交叉尾等候选下逐切线得 $\lvert\arg(\pm p)\rvert+\lvert\arg(\pm q)\rvert<\pi/2$ 内的联合延拓和幂余。另对伸缩不变概率有正谱、指数边缘小量及两个角矩约束，未以概率覆盖无穷质量 |
| [应力反向定值 (1)–(2)](ray/contact.md)、[频率分离 (1)–(4)](ray/ratio.md) | 采用 02 tile/even 与 balance/vector，逐切线 $c_X(\nu(-q)Z_q)=-1/4$。低质量输出下高频调制剪切预解有统一正幂，$\nu(q)Z$ 只余 $J_t1+d_X(q)U$。尚未给 $d_X(q)$ 定值 |
| [横窗内的整光线 (2)–(3)](ray/line.md) | 用三张纵向倾面与局部 Lorentz 推进去掉窗外光动量。若秩 $j\ge3$ 的场满足 02 tile/critical (3) 的无损临界型界，则整线在任意固定光滑能量槽上弱零。输入含大方格条件与光荷逐样本无原子，未证非固定切线消失 |
| [空环内腿真荷 (1)、(6)](beam/join.md) | 在 03 两侧正规和慢倍率空环、02 纵位选择等手稿条件下，新增腿的原列真二次荷交织局域二阶矩。单腿严格余量与另一腿质心合给 $h\ge1+c_*$。结合 02 track/normal (1) 排除两点等号波，物理弱零内部振子下界统一超过 $1/2$，未得到完整 C |
| [三个纵段 (1)–(3)](beam/third.md) | 追踪中心可随列移动。局域份额与两远份额每正一份至少付 $1/2$。只有远左和局域均正时，左楔制备支撑外至少 $5/4$，真空中心支撑内至少 $1+c_*$。余单侧正规且全局奇异的情况 |
| [取等的两点 (1)–(5)](beam/two.md)、[远段 (1)–(4)](beam/axis.md)、[扣动量 (1)–(3)](beam/part.md)及[纵向追踪 (1)–(6)](beam/chase.md) | 在 02 严格余量、03 计数与 07 磁点及整面等候选前提下，弱零振子若无统一严格余量，必有原网标准正代表在超积中只余两枚自由横轴。沿任意纵移，全部固定有界菱形上的态都趋于真空。缺区域增长时的估计 |
| [固定质量与剪切 (1)–(7)](beam/finite.md) | 远环和参数平方平均加一次 Lorentz 导数，给固定质量带 $M\le L$ 上 $\Lambda^2U_z$ 的 $\lvert MS\rvert\ge R$ 参数积分平方尾 $o(1/R)$。远环能量、有号自旋和剪切变化三种极限均可只取 $M>L$，适用于每个固定 $L$ |
| [整面和参数平方平均 (1)–(6)](beam/plane.md) | 采用磁探测器、整面上盖、远尾反演等候选。任一正紧区间 $I$ 上 $R^5\int_I\lVert\mu(g(x/R))U_z\rVert^2dz\to0$。给定任意长端列可选子列使几乎所有参数同时成立 |
| [一轴局部动量的零端 (1)–(4)](beam/edge.md) | 07 的能量紧空间、普通角从属和空间直线唯一性等候选前提下，任意事先固定一轴，有限横位置的总光向动量为零即局域真空。没有要求固定轴的各紧窗从属于全局代数 |
| [严格降频的一排磁窗 (1)–(6)](beam/row.md)及[远环应力腿 (1)–(7)](beam/remote.md) | 跨尺度窄带输入的极限位置律无原子时，严格降 $a$ 磁窗的 $R^{-1/2}$ 界改为小量。应力的四次偏振和真长度接触给高端任意幂衰减。任一固定紧支预解参数平均 $U_\omega$ 有 $R^{5/2}\lVert\mu(g(x/R))U_\omega\rVert\to0$，未直接去平均 |
| [剪切变化与半阶 (1)–(4)](beam/shear.md) | 若长端一枚聚点的无量纲平面积分剪切非常数，单磁预解波的长度平方在归一化静止自旋上必留临界半阶尾。除离散的参数外成立。单独剪切为常数尚未判定迹 |
| [一波长窗 (1)–(6)](beam/wavelength.md) | 若 C 失败，任意正角带的伸缩权 $(1+\lvert\lambda\rvert)^{-2d}$、$0<d<3/2$ 必保留相对份额至少 $c\int_E h_X(R)^{-4}\,d\pi$。用中间面的预测消去换面角损失，仍缺相反上盖 |
| [磁窗和梯度分宽 (1)–(6)](beam/aperture.md) | 若 C 失败，回归联合谱在任意指定 $j/R\in S\Subset(0,\infty)$ 上必须在每个 $|\lambda|<R^\sigma$、$\sigma>(4\beta-2)/3$ 内保留 $\gg R^{1-4\beta-\eta}$ 的谱质量。采用 t16v 的单梯度、联合谱和角带首项等候选输入。仍缺反向上界 |
| [分位相位 (1)–(5)](beam/rank.md) 与 [传播 (1)–(2)](beam/travel.md) | 沿用 07 的分位相位证明和 02 排原子，逐实际切线的正质量偶空间上可由高质量带的 $2S/M$ 读任意有界秩窗 $K_g$。用快速振荡的秩梯度，未放大的相位函数可趋于零。03 已有完整概率的传递延迟，另记实余弦版。候选，无频率误差速率 |
| [单一纵动量 (1)–(7)](beam/slice.md) | 固定一枚正纵动量 $b_0$，一次实抛物线荷位移后的单磁投影若只依赖 $k^2+m^2$，则该切线整场固定。热磁压缩的双线性对称给磁谱纯幂，反向相位用质量型恢复真长度。候选，径向性未证 |
| [一次实位移 (2)–(7)](beam/rigid.md) → [细长区域制备 (1)](beam/local.md) | 在 02 短长度首项和模图等候选输入下，完整 C 等价于一枚固定磁窗经一次固定正参数 $e^{icQ_+}$ 后，单磁投影在 $a+L^2b\le E$ 上可按 $o(g_X(L))$ 由横宽 $r=L^{1-\epsilon}$ 的 $(1,r^2,r)$ 区域制备。仅限真空和伴随腿范数为多项式。逼近上盖待证 |
| [整段相位 (1)–(6)](marginal/envelope.md) → [两份密度 (1)–(3)](marginal/density.md) | 单磁预解波乘 $\mu(e^{iqx})$ 后去掉 $2S\arctan(q/M)$ 相位，整段对数频率上有慢变近似。故有限自旋下的一次取样有普通向量密度，两次取样差在穿孔轴有连续密度。差的中心小窗幂与全输出平方范数的幂等价，尚缺正指数 |
| [半阶窄窗 (1)–(2)](marginal/wide.md) → [真长度二次权 (1)、(5)](marginal/square.md) | 磁预解波 $u$ 的位置概率在半径 $t$ 的质量，乘 $\Lambda^2$ 取期望后上盖 $t^\gamma$，$\gamma<(1+\delta_-)/(2+\delta_-)$。输出小角测试降到逆一次长度图，仍胜磁幂。无权上盖改为任意 $\lambda<\delta_-/(2+\delta_-)$ |
| [真长度四次权 (1)](marginal/parabola.md) → [小角投影 (1)–(2)](marginal/offaxis.md) | 单磁预解波 $u$ 有 $\|\Lambda^2\mu([-t,t])^{1/2}u\|\lesssim_\epsilon t^{1/4-\epsilon}$。调制到 $q$，$|2MS/(M^2+q^2)|\le t$ 只读 $\lesssim t$ 内位置，$qt\ge q^\epsilon$，无质量上端，余项 $O(q^{-j+\delta_+/2})$。对真长度逆二次图的同带测试，所得幂可严格超过 $\delta_+$ |
| [调制与反向速度 (1)、(2)、(6)](marginal/carrier.md) → [完整低带 (1)](marginal/low.md) | 固定阶单磁预解波 $V_{s,j}$ 上，$\|1_{M\le L}\mu(e^{iqx})V_{s,j}\|\lesssim h_X(s)(\max(s,L)/|q|)^d$，一致 $d>0$，不限输出自旋和重数。用有限中心窗估计 $2MS/(q^2+M^2)$ 与 $x$ 的调制差，再按角尾和中心小窗求平均。$M\sim q$ 尚未消去 |
| [中心小窗 (1)、(5)](marginal/center.md) → [横频幂衰减 (1)–(4)](marginal/decay.md) | 奇磁首项的长度一代表在横质心附近的取样质量有共同正幂上盖。结合扇区解析得 $|c_U(\mu(-s)J f(n^2))|\lesssim s^{-d}$，$s\ge1$，$d>0$，故任意切线上高阶极点系数 $c_j=O(j^{-d/2})$。不保证整个普通范数有同一幂 |
| [远位置和质量 (1)](marginal/flux.md) → [换变量 (2)–(4)](marginal/chart.md) → [共同扇区 (1)–(5)](marginal/sector.md) | 任意实际切线、Schwartz 磁质量平方测试 $f$，$c_U(\mu(e^{-isx})J f)$ 对正横频有共同全纯扇区。关键是调制变动时单磁质量平方 $\rho=p(1-d)$ 不动。给离原点的实解析有号核，不给逐份位置概率密度 |
| [单腿](marginal/side.md) → [总法向动量](marginal/total.md) → [质量分解 (1)–(3)](marginal/split.md) | 02 front/fixed 的内段角响应可插入任意固定的 $\varphi(M^2/q^2)$，在位置比例 $w$ 乘 $c_{X_q}(\mu(-1)J[\varphi((n^2+w)/(1-w))])$。得到实际调和剪切输入的固定质量及角带普通范数下界，任意小幂损失。依赖换轴、端层及全自旋磁首项 |
| [端层里的软磁腿 (1)](marginal/layer.md) → [单侧斜率 (1)–(4)](marginal/slope.md) | 宽 $d$ 的左端层在 $M\le T$ 上只付 $h_X(T)h_X(T\sqrt d)$。固定左端窗的 $2S/M$ 上限为线段长，故 02 固定测试的正角配对可锐删 $M/R<\sqrt{w/(1-w)}$ 以下任意严格子段。对指定调和压力波给加权下盖，未给普通范数的相同结论 |
| [两种任意宽度 (1)](marginal/width.md) → [同步收缩 (1)](marginal/nest.md) | 非零开段缺陷要求两点管宽 $\sigma$、一团任意固定比例缩到 $h\le\sigma$ 的谱质量至少 $c/[hK_X(h)\sigma K_X(\sigma)]$。固定迹波的 $2S/M$ 与该团质心可按次序读到相距 $O(\sigma)$，$\sigma\ge R^{-\kappa}$。未得反向上盖 |
| [有次序的双门 (1)–(5)](marginal/mask.md) | 对任一两点概率及其一侧，可在该侧任意小固定线性自旋区间先投影，再在概率的任意小固定 $W_2$ 邻域读出临界下盖。真实迹波上推出。允许剔除 $M<R^\gamma$，$\gamma<1-\delta_+$ |
| [双剖面分带 (1)–(4)](marginal/piece.md) → [中点与自旋 (1)–(5)](marginal/focus.md) | 质量 $R$ 带上，乘 $2S/M$ 的光滑函数等于在双抽距核上按两点中点读该函数，误差 $O(R^{-4/3+\epsilon})$。合 02 单团，非零缺陷要求任意指定正或负位置区间内有 $|S|\asymp M$ 的质量尾。尚缺该区间上盖 |
| [有序三点 (1)–(4)](marginal/triple.md) | 任意二阶质量图的 $v$ 上，一次双抽距乘子的质量尾控制同一窗口内三次取样靠近。允许任意余重。给定单团下盖，临界图要求降至 $1+\delta_+<5/4$ |
| [两次取样距离的临界质量尾 (1)–(4)](marginal/cusp.md) | 若 C 失败，同一枚切线上每个正横段窗 $f$ 的 $\iint f(x)f(y)|x-y|\,dp^2$ 作用于固定迹波后，质量 $2\beta$ 阶图至少对数发散。两枚分位窗之差也适用。靠逐份无原子及质量型等号，尚缺对角折点的上盖 |
| [质量对角时的精确剩项 (1)–(5)](disk/diagonal.md) | $L=J^*QJ$ 不升质量等价于 $d_t(m)=d_0+tm^2(1-c(m))$ 且 $x c(\sqrt x)d\nu=d_0N(x)dx$。给出能迫使固定的单磁投影临界指数检验。未排掉非对角或简单极点 |
| [复横轴热响应 (1)–(7)](disk/germ.md) → [共同谱射线 (1)–(5)](disk/ray.md) → [推进速度 (1)–(6)](disk/velocity.md) | 逐条 $X$，$e^{-a-\epsilon b}\Phi$ 在 $P-A$ 上的绝对差下极限零充要整场固定。也可只取两相反方向。关键是 $J^*QJ$ 的热响应过零迫质量对角。在所引候选前提下，全 C 的一项充分条件是共同上谱的方向速度损失 $j_X(t)$ 一致衰减快于 $e^{-(2\beta-1)t}$ 或任一列的 (4) 小量 |
| [四角轨道 (1)–(3)](disk/orbit.md) | 02 cocycle (1) 加一项 $1/\cosh^2$ 权误差成为等式，两项均为向量误差的平方。相对 Tomita 图及普通模能差也适用。给出单胞 $o(e^{-s})$ 的两槽规格 |
| [只用时刻零大端分离的恢复 (1)–(5)](disk/recover.md)与[内条带核范数 (1)–(3)](disk/nuclear.md) | 12 cone/recovery 的记号。只需 $A$ 本身在 $|t|<\tau$ 模流留于 $F\subset M$，时刻零 $A:M'$ 有分裂成本 $H$。完整条件互信息 $\le C H^2e^{-2\pi\tau}$，不要求 $A:F'$ 有几何间隙。真实盘滞留仍是额外条件 |
| [极限盘高度互易 (1)–(6)](disk/height.md) | 双曲横带的两份根互信息满足 $df_+(t)=e^{-t}df_-(t)$，固定分裂隙时可在 07 相切双曲盘中去掉 $z\ge e^{\tau s},\ 1<\tau<2$。完整胞版保留反向固定高度损失 (6)。横向仍待证 |
| [条件互信息的双槽投影 (1)–(4)](disk/graph.md)、[交换上界 (1)–(5)](disk/flip.md) | 02 切盘的熵增量是两张相对 Tomita 图之间的真空投影平方积分。用两份真空直接交换一个 I 型中间因子，模能量差还给互信息增量加反向熵增量。前式不需交换模能，后式保留有限性条件。未得 $o(h\delta^2)$ |
| [剪切端点层 (1)–(4)](light/shear.md) | 06 剪切势的左半段 $w^{j-1}$ 矩乘 $q^{2j}$，等于已知二点导数乘硬极点 $c_j(X^{[q]})$ 加幂余项。首阶为 $q^2\widehat S_X=8(B/r-B')c_1(X^{[q]})+o(1)$ |
| [半径与圆周导数 (1)–(4)](light/arc.md) | 内段另接 06 [独立热时 (1)](../20261211-c4-06-exterior-response/jet/affine.md)，用 $g=x^2$，将双磁波在 $Q=\lambda^2$ 上的两份热配对化作径向、角向导数。可用紧长度、正一阶质量图的任意测试。未取半圆两端 |
| [无权双磁一阶式 (1)–(2)](light/variation.md) | 任意紧剖面、任意一侧的双楔 Gaussian 测试。实正高阶预解正规化下，导数含两端分别的 $d_j(\sqrt{2P_i/\epsilon})$，对数平均仅含单个 $\bar d_X$。用 [02 角尾 (1)](../20261211-ising-c4-02-entropy/vertex/spin.md) 接[反轴分离 (1)](light/apart.md)及[无权实预解 (1)](light/resolve.md)去掉端点权。未证明压力消失 |
| [双磁曲率 (1)–(4)](light/both.md) | 两端加固定高次的 $b^2(Y-y)(z-Y)$ 权，在楔测试上得到任意光滑剖面的共同法向热一次项，端点系数为 $1/2+A_X(\epsilon/(2bw_i))$。未取零频或去端点权 |
| [消去双腿混合余项 (1)–(6)](light/cross.md) | 共纵坐标的双磁波在楔内 Gaussian 测试上，两份法向位移的热差相乘再配 $H_f$，得 $O(\epsilon^{1+\gamma})$。用两次守恒分部和[移位双磁窗 (1)](light/displaced.md) 的长矩形损失 $D^\beta$。此处不用锐横质心投影 |
| [双磁点的单腿曲率 (1)–(3)](marginal/curvature.md) | 固定切线和横质心内段，任意光滑剖面的右腿热截断在先前的仿射公式上精确多出 $[1/2+A_X(\epsilon/(2b w_z))]f''(z)$，误差有幂。$w_z=(Y-y)/(z-y)$。未用磁幂 |
| [相位带号和式 (1)–(4)](trap/sign.md) | 正磁权支撑不全固定时，正测度的一组实际切线上存在本征波 $T_Xv=\lambda v$，$0<\lambda<\delta$ 且磁点配对非零。把和式唯一负部和磁预解压力相接。还须排除这样的本征波，且逆向不变轨道的支撑问题仍在 |
| [振子半周期 (1)–(7)](trap/phase.md) | 在磁二点正权下，真实内部振子的磁点源谱在 $0<u<\pi$ 的时间 Fourier 变换相位恒为 $-\pi\delta/2$。证明用截断负势和 Riccati 权。单独不足以选定谱。另见 03 [两正代表递推 (1)](../20261211-ising-c4-03-even-channel/cone/iterate.md)，以下低谱紧性门槛可升至 $1/2$ |
| [互补热时间 (1)–(4)](light/flux.md) | 每枚实际切线的一条负长度权内线有显式二点上盖，任意一处等号即可固定整场。与 02 热圆盘共用右半平面，左半使用混合边值。未取得等号 |
| [线段端点 (1)–(5)](light/slope.md) | 所有实际切线的 $P_X/K_X$ 在两端一致 Lipschitz。由低质量首项热波的系数同时给出两端主项及零向迹首项。若所有半径的归一化端点斜率对数平均均零，则这条切线的二点为纯幂。未证该前提 |
| [真内部振子低谱 (1)–(3)](marginal/bottom.md)、03 [排全一 (1)–(7)](../20261211-ising-c4-03-even-channel/remote/exclude.md) | 实际切线列上任一真内部弱零列的振子下界为 $1/4$，严格低于该值的谱窗跨切线强紧，秩一致有界，全部振子一致正下界。接最小磁权候选链，任一不变紧集不能有无穷多阶磁系数恒一。尚缺整场选择 |
| [两腿 Tomita 图 (1)–(8)](marginal/tomita.md) | 任意可数族单轴双楔波，03 [慢倍率 (1)](../20261211-ising-c4-03-even-channel/remote/slow.md)及本端过格 (5) 给分腿等距 $L$，按谱窗 $Q_\Sigma\le Q$。接 03 [两腿 (1)–(5)](../20261211-ising-c4-03-even-channel/remote/both.md)使正纵动量弱零波的总振子至少为 $1$。这是排除磁系数全一分支的候选输入，还没有控制应力迹的严格异点概率 |
| [单侧判据 (1)–(4)](marginal/pure.md)、[原格两门 (1)–(6)](marginal/gate.md)、[中间切缝 (1)–(4)](marginal/slit.md)、[过格 (1)–(5)](marginal/pass.md) | 与 03 [对偶稿 (1)](../20261211-ising-c4-03-even-channel/remote/dual.md)合用，余量共同核是原物理强副本。在格上交换内块并用薄环条件平方根修复，不需 Schmidt 秩上盖。过格 (5) 已允许两输出取任意相同正曲率，源取略严截锥。尚须转到一般波的振子下盖 |
| [宏观零旋转 (1)–(7)](marginal/tilt.md) | 两楔支撑加空环时，外腿动量分布在保持 $v$ 轴的零旋转下总变差趋零。合 03 的原单位零能，得宏观零能及迹范数不变性。尚允许沿 $a$ 的零射线。关键是 (4) 同一向量的两侧精确制备，(5) 只付法向负图 |
| [宏观对齐 (1)–(4)](marginal/join.md)、[横环消失 (1)–(8)](marginal/ring.md) | $\ker A$ 上若一枚非零远横环的荷在给定向量有一阶图，则该倍率的两半空间真空等距相同。等距相同使这一倍率每个环荷都消去该向量。适用于 $\ker A\cap\operatorname{Dom}D$ 的每一变化倍率。尚未排除二次矩摊在许多对数尺度 |
| [整数自旋 (1)–(8)](marginal/step.md) | 正紧质量、两楔支撑、高角列，任意一致有界表的二行差乘 $w_i$ 后送到局域纵荷零空间。故静止自旋分布在 $S\mapsto S+2$ 下总变差趋零。用精确反轴转动相位卷积，例外角为 $0,\pi$，未去掉奇偶限制 |
| [远楔相位 (1)–(6)](marginal/packet.md)、[有标签单边检验 (1)–(3)](marginal/circle.md)、[曲线 (1)–(3)](marginal/curve.md) | 在 03 [根号角窗](../20261211-ising-c4-03-even-channel/cone/root.md)基础上，质量修正为 $Z=r(J)e^{-f(M^2)/2}$，$r(x)=\operatorname{sgn}(x)\sqrt{\lvert x\rvert}$。正斜率且 $s f'(s)<1$ 时有固定宽度磨光后的伸缩总变差连续性，含正紧质量段的 $r(S)$。依赖两楔支撑及高角逃逸，未分辨相邻自旋 |
| [反轴导数 (1)–(5)](marginal/drift.md)、[移动标签 (1)–(5)](marginal/label.md)、[联合薄集 (1)–(5)](marginal/oblique.md) | 两楔支撑内，$i[M^2,F_R]\to 2kA$，极限是型极限。高 $J=MS$ 波不能把正份额放在 $\log\lvert J\rvert=f(M^2)$ 的移动窄带上，条件为 $s f'(s)<1$。反轴位置给 $(k,\log(2\lvert J\rvert/(k^2+M^2)))$ 全部联合薄集的排除，需加宽第二变量。不是二维质量、自旋联合密度结论 |
| [两楔正代表 (1)–(3)](marginal/positive.md) | 03 [径向族 (5)](../20261211-ising-c4-03-even-channel/cone/radial.md)把全一试腿放入两楔都可有界制备而与全局真空不相交的部分。两份标准正代表分别受局域能量、余量的热不等式约束。$\ker A\cap\ker D$ 对此操作封闭。尚无不相交部分上的余量隙 |
| [三频率截带 (1)–(3)](disk/band.md)、[临界 Gram (1)–(6)](disk/symbol.md) | 内圆盘全部高频叠加的临界二次型模紧算子等于方向权 $(2/B)((1-(x\cdot u)^2)/(1-|x|^2))^\delta$。先以光向余弦平均同时截三根频率，再接 02 单格强极限，末步用 $Z_l$ 单调撤平均。$B$ 无限时右侧仍可为零 |
| [旋量测试 (1)–(5)](disk/spinor.md)、[临界紧性 (1)](disk/packet.md)、[标量反测 (1)–(2)](disk/bystander.md) | 单磁波在零质量锥上的振幅取作平面偶窗的 Fourier 变换，投影到先平均系数张成。从任意内圆盘 $H^\delta$ 到此张成有界，紧当且仅当 $B=\infty$。用频格拉回一根单轴，先作纵推进磨光，再对所有格点用带权平方和。上谱非真交的标量模型满足平移及降阶正性而紧。实际不紧性未证 |
| [单轴存留 (1)–(8)](disk/survival.md)、[标量纤维 (1)–(5)](disk/scalar.md) | 逆权下合并伸缩与纵推进，单轴存留非零等价于 $\sup_jB_j<\infty$。关键为 $b(\mathscr D-d)-bL_b-kN=b(D_{\rm int}-\delta)$ 消去全部零质量系数，配合 $M^2$ 使存留纤维在内部每个真交只能取相同磁方向。任一预定非零纯时间 Hankel 磁波足以检验，未证存留 |
| [全部次数的角空间 (1)–(5)](disk/degree.md)、[零角能量 (1)–(6)](disk/damping.md)、[共同谱的临界衰减 (1)](disk/endpoint.md)、[全角 (1)](disk/allangle.md) | 逆权下的物理空间，$P$ 为全方向二次光荷共同上谱。在 $\{P\le R\}$ 上零质量方向的全部普通角零系数 Riesz 代表的闭张成内，$\|\mathbf1_{P\le rR}v\|^2\le C_\delta r^\delta\|v\|^2$，$0<r\le1$。常数不依赖最高次数。任意角时范数上盖多付 $(1+|m|)^{2\delta}$。尚缺向一根光轴的传递 |
| [相邻层外侧方程 (1)–(6)](disk/characteristic.md)、[伸缩压缩 (1)–(6)](disk/lag.md) | 新增向量投至旧层后在外侧为降阶能量的弱解，两个特征频率 $M\pm MS/j$ 控制旧层远端。若逆权平均发散，负伸缩压缩的伴随在对数时长增长的区间内有 (5) 的近似本征向量。未排最低质量与最高自旋两种损失 |
| [二点逆权 (1)–(8)](disk/inverse.md)、[自旋层的伸缩乘子 (1)–(7)](disk/schur.md) | 只取紧不变集的最小二点指数，改用逆二点权 $\tau$。有限带磁系数满足 $\int F_{j,X}(r)d\tau=r^{2\delta} B_j$。若 $B_j$ 有界即排除该集上无穷多阶全一。相邻层增量是 (7) 的向量延拓到 $-i\delta$ 的模平方，上半平面的平方和已受控，下方仍待证 |
| [两薄条模推进 (1)](midpoint/boost.md)、[隐去量交织 (2)](disk/boost.md)、[真实张量和 (1)–(5)](disk/sum.md) | 在真二次剖面谱紧且属于物理真空中心支撑的超积部分，$Q=Q_X+Q_s$，不再限制旁观纵动量的速率。两腿均非真空时有半幂，故全一近核的径向试腿在最小磁权下仅余局域态为真空的旁观部分或全局不相交部分。候选，仍需排这两类 |
| [软片的匹配横环 (1)–(10)](disk/ring.md)、[二次剖面压缩 (1)–(9)](midpoint/slice.md) | $R\to\infty$ 时原局域网在 $a,R^2b$ 紧的向量上给张量等距 $J$。原剖面 $R^2g(y/R)$ 对零外的紧支横窗精确交织到第二腿。若该腿另有二次剖面紧性和 $R^2 b$ 正下界，真实二次剖面压缩为自由横坐标平方加一份独立于该坐标的正算子值测度，尚未证明是投影值 |
| [慢纵投影 (1)–(6)](disk/radon.md)、[无自旋截断 (1)–(5)](disk/order.md)、[单纵站 (1)–(4)](disk/one.md) | 引用 05 长窗、07 全光线等式，保留逐切线扇区条件。[半线两端](horizon/ends.md)和 07 [两段横轴](../20261211-ising-c4-07-radial-comparison/pole/oscillator.md)给完整纵坐标与相对横向半阶界。由全一假设产生的径向试腿上，每个发散尺度仅容一枚纵位置，仍可能丢失极小权重的二阶矩 |
| [两团张量 (1)–(7)](disk/cluster.md)、[同轴反测 (1)–(6)](disk/parallel.md) | 保留实际磁切线的逐切线剖面、楔对偶及正质量前提。沿单一零方向平移一腿构造张量等距，交织真实剖面及平移。两次截断 $P_T L_s$ 在任意正尺度仍不紧，同一零平面的两条抛物口实交不能装入任意有界菱形。06 的两个方向实交没有此问题 |
| [共同近核 (1)–(2)](midpoint/joint.md)、[低振子 (1)–(2)](midpoint/radial.md) | 按所列 Mellin 及磁权输入，若无穷多个磁系数依次恒一，则某份磁权内存在弱零试腿，物理振子的能量上极限至多 $\delta<1/4$。须排除这种逃逸，未得完整 C |
| [盘外角谱 (1)–(5)](disk/outer.md)、[磁权临界量 (1)–(2)](disk/weight.md) | 采用 12 [同向公共倍数](../20261212-ising-12-scale-flow/cone/multiple.md)，外点复角边界值给出 $e^{-u\kappa/2}$ 的实际热波密度。半径 $\sqrt w$ 的外圆周各角频放大 $w^j$，取 Cesàro 型增长率后对磁权平均，与[短长度阈值](light/residue.md)等价。后者尚无上盖 |
| [切楔的半轴表示 (1)–(6)](disk/shift.md)、[盘心 Bessel 公式 (1)–(7)](disk/center.md)、[两侧插值 (1)–(5)](disk/pair.md) | 采用 06 [两个截锥的实空间交](../20261211-c4-06-exterior-response/disk/intersection.md)，外正则盘的四分之一模范数平方由 $Q_\pm$、单磁热波、时间反射和一枚标量 Bessel 变换给出。单位盘式 (7) 等价于完整 C，尚缺下盖 |
| [长度平方的全质量谱 (1)–(7)](light/mellin.md) | 磁权直积分中由同一长度乘子读出 $\kappa J R_1$ 及其乘 $M$ 后的全平方范数密度和磁投影。若磁投影有越过 $-\delta$ 的低质量负图，则 03 [抛物线乘子](../20261211-ising-c4-03-even-channel/support/parabola.md)在 $i(1+\delta)$ 另有一零点。这份负图及第二零点的排除待证 |
| [整条外投影 (1)–(7)](light/exterior.md) | 在 11 [长带接合](../20261212-ising-11-scale-rigidity/glue.md)、07 [竖条投影](../20261211-ising-c4-07-radial-comparison/pole/slit.md)等候选前提下，固定虚度比 $s>1$ 的实高通余项在整条缝外的联合投影为渐近实向量。另用 06 [两根零旋转](../20261211-c4-06-exterior-response/jet/compact.md)及固定角强紧性可排除高角弥散。仍待选择磁系数 |
| [整带平方和 (1)–(5)](light/grid.md)、[有界传递 (1)–(3)](light/scan.md) | 采用 07 方片谱隙与严格壁臂，消真空且有快速局域逼近的算子沿任意定宽带平方可和，不截输出。接 07 [倾棱 (1)–(9)](../20261211-ising-c4-07-radial-comparison/pole/edge.md)及 t16v [固定输出](../20261211-tangent-uniqueness/shell/ground/output.md)可删一般虚度比 $d>1$ 的定宽远缝。中间宽度见上一行 |
| [光向应力薄层 (1)–(6)](light/slab.md) | 过零面时 $T_{vv}$ 可与相反调制按能量图交换。利用普通空间动量转移剔除[锐时势](../20261211-ising-c4-05/boost/potential.md)的大高度。另有[重原子临界检验](marginal/critical.md)、[高频](marginal/over.md)及[压缩算子下盖](marginal/iterate.md)，后者假定有同号异点质量上盖 |
| [固定点系数 (1)–(2)](light/fixed.md)、[红外检验 (2)–(5)](light/residue.md) | 已有整场尺度律的切线满足 $1-c_1=2\delta/(3+2\delta)$，其中 $\delta=d-1/2$。一般轨道有一枚固定点作短距聚点时可用 06 [严格异点判据](../20261211-c4-06-exterior-response/invariant/annulus.md)；还缺该测度上盖。非固定聚点集可用磁权短长度质量的量级上盖代替，此上盖待证 |
| [各阶极点 (1)–(5)](light/power.md)、[复参数区域](shellflux/region.md) | 一次光向导数的全类空配对同时处理余弦、正弦。阶数 $j$ 的代价至多 $C^j$。接 t16x [顶点](../20261211-ising-kac-fold/mirror/apex.md)、07 [余项纪录](../20261211-ising-c4-07-radial-comparison/pole/record.md)可得每固定阶低能强标量化，后者的常数未按阶数控制 |
| [点数消去](marginal/drop.md)、[穿孔管 (1)–(2)](marginal/puncture.md)、[团内探测](marginal/probe.md) | 非零线段缺陷要求删去精确两位置后的邻域仍有临界量级。额外假定某阶极点系数离一时，得[双样本距离下界](marginal/sample.md)。未证系数条件和反向上盖 |
| [固定极点 (1)–(4)](light/pole.md)、[全角 (2)–(6)](light/angle.md)、[换轴位置 (2)](midpoint/direction.md) | 横频等于虚质量，固定一阶极点时，取两次光向导数后只剩五个角频率。真面梯度尾趋零，各轴光面二次位置矩在小修正后统一有界。06 [双镜展开](../20261211-c4-06-exterior-response/jet/pole.md)另给等虚度低能强标量化。一般比及系数仍待查 |
| [外片时钟](escape/clock/README.md)、[单块探测](horizon/score.md) | 外部真面梯度消失的局部识别，及单列横线的块重抽误差。外部弱识别不自动给强紧性 |
| [全类空局域性 (2)、(4)](light/spacelike.md)、[倾楔](light/tilted.md) | $K=cR$，接 t16x 的[小纵频判据](../20261211-ising-kac-fold/mirror/gap.md)后纵窗可取 $\delta_0$。与任意固定的类空磁场乘积的交换子在高阶图上有严格幂衰减。尚未掌握非零弱极限。另见[不变核](shellflux/invariant.md)、[同号与异号的比较](shellflux/switch.md)、[面截断](shellflux/clip.md) |
| [法向间隙](light/gap.md) | 保留真实 $g_X(1/R)$ 后调制误差为 $O(R^\eta g_X(1/R)/K)$。换回未调制二阶波时，07 [分环](../20261211-ising-c4-07-radial-comparison/bending/annulus.md)已给更好的 $2/3$ 门槛 |
| [高度通量](escape/height/README.md)、[条件重抽](escape/block/README.md) | 迹二点预算与球面预测的积分比较、伸缩流端点的判据及块方差；另见[键镜偶极](thermal-seam/nearest.md)与[线性 Harnack](thermal-seam/harnack.md) |
| [相反横调制 (1)–(9)](light/beat.md) | 用 t16x 的实核，$K\ge R^{(1+\beta)/2+\eta}$、纵窗消去固定个数的矩时，双侧单磁响应的非真空差为严格幂小量。两楔读数可直接比较，未取无界波的极限 |
| [非零横动量的两行反演](light/polar.md)、[横动量差](light/resolvent.md)、[剪切振幅](light/formfactor.md) | 在相同的实际切线上，$Z_{-q}$ 的严格负转移由 $J^*\mu(e^{iqy})J$ 的热波完全确定。零动量时可取横 Fourier 差去掉常数接触，检验单个光向比例即可。未证此差为零 |
| [磁质量反演](light/wave.md) | 在所列负转移波动方程和初值下，全部磁质量配对由 $J^*\Lambda^2J$ 确定。对整条正象限作非特征延拓，不预设磁幂。[物理输入](marginal/transport.md)由负频插入与标量 Lorentz 变换给出，待核 |
| [同频调和波](shellflux/packet.md)、[去高端](light/remove.md)、[零旋转](shellflux/turn.md)及[一般光滑剖面](shellflux/widen.md) | 面上切口的同频谐和输入可以保留两个真实剪切极化。消矩及剖面条件见正文 |
| [零长度空间](midpoint/exclude.md) | 在[窄窗压缩](horizon/diagonal.md)、[两侧相等](midpoint/identity.md)及所引近零质量紧性下，每枚切线 $b>0$ 上 $\ker\Lambda=0$。另见[两条齐次波](horizon/bisolution.md)与[窄角响应及其局限](horizon/README.md)、[原子删除紧性](horizon/compact.md)、[单枚原子调制](horizon/erasure.md)；正长度的二点邻域问题仍开 |
| [双磁软输出 (1)](light/vertex.md)、[严格降频 (1)–(6)](light/soft.md) | 翻号偶、中心化的局域光滑输入上，两枚横磁窗到 $0<b\le\epsilon,\ a\le D/\epsilon$ 的投影范数仅 $O((1+D)^m\epsilon^\nu)$。由此给[共同法向一阶局域性](shellflux/twin.md)所需输入。另见[单腿一次消去](marginal/one.md)、[内段](marginal/interior.md) |
| [负转移的低光向输出](light/aperture.md)、[线段端点](light/end.md) | 任一负转移窗的低输出细带按真实磁二点作归一后平方可和。读 $r\asymp h^{-1}, w\asymp h^2$ 的端点密度。该结果还不足以证明中点符号 |
| [横向支撑代数](horizon/algebra.md)、[真空积](horizon/product.md)、[有序窗](midpoint/tilt.md) | 光面能量支在闭集的投影精确来自一份保真空条件期望。沿横轴有序的窗给相互对易的代数和真空张量嵌入。未证明张量像全满或近似支撑的定量版本 |
| [负光向转移](marginal/negative.md)、[外磁窗](marginal/exterior.md) | 在 $b$ 负转移离零时，磁窗将有界 $b$ 上的 $E^{1/2}$ 输入送入 $E^s,\ s<(1-\beta)/2$。用 07 的探测器估计。另见[法向两侧](shellflux/normal.md)、[伴随](shellflux/adjoint.md)、[实外窗](shellflux/outside.md) |
| [短距端的局部作用](escape/trace/README.md) | 短距有协变极限且点迹首项能量 $d<2$ 时给真面局部等价，$d<3/2$ 时进一步给体场局部等价和有限个本征场生成的条件指数密度。首项限制仍缺 |
| [单个读数](escape/length/README.md) | 每条切线的线段双原函数只要在单位中点非正，或[一阶调和矩](escape/length/average.md)非正，即得完整 C。两种符号均待证 |
| [二点分布邻域](midpoint/tube.md) | 若有线段内段缺陷，正长度上的接触波在各个二点剖面区间的 $\epsilon$ 邻域谱质量至少为 $c\epsilon^{4\beta-2}$。与上面同为逐切线判据 |
| [零面点共轭](shellflux/point.md)、[严格幂增益](shellflux/gain.md) | 磁点在零面上按位移剖面逐点平移。法向一阶热正规化时有强二次 Taylor 式，尚缺二阶横权项的识别 |
| [整场选择](light/selection.md) | 若每条实际切线的线段内段均无缺陷，则完整 C。此充分条件尚未证明。主步骤为[单条磁谱支撑](light/scalar.md)、[异侧导数与 Laplace 反演](light/single.md)、[对数条带上的二点指数](light/strip.md) |
| [中点核验与调和矩](midpoint/README.md) | 在磁权平均下把内段读数换成无逆质量的分离应力配对 |
| [移动切口](light/plane.md)、[异侧磁点与线段中点 (2)–(3)](light/magnet.md) | 任一磁权概率下，线段缺陷内段的平均为 Mellin 损失变换的负二阶导。若支撑中有未按同一维数协变的切线，中点严格正。只用此项仍缺反向符号及非支撑轨道 |
| [光线两侧距离比](light/ratio.md)、[质量分辨](light/tail.md) | 若 C 失败，在 02 的平衡测度下，两次异侧抽样的加权对数距离比有非零解析密度。高自旋尾的质量极限由位置原子权决定，允许总质量无穷 |
| [中心反号半差](thermal-seam/phase.md) | 若存在无尺度律切线，逐次选取 $l$ 个同心格环即有有界磁读数的二次法向位移响应至少为 $c\sqrt l$。反向上盖未有 |
| [热接缝与双层响应](thermal-seam/README.md) | 对有固定梯度包络的差场读数，用两份真实磁场夹住层间响应，研究相反伸缩的切向导数 |
| [单条切线附近的反向轨道](escape/README.md) | 偶立方标量谱在零与三之间仅含热态时，排除过快的反向趋近。另列非退化条件所迫的根 |
| [远面投影](shellflux/README.md) | 逐条切线构造逆质量迹在远平面上的缺陷，给两磁窗非零内段的必要高频增长 |
| [边际漂移与低质量](marginal/README.md) | 记录对 07 端[排慢漂移候选](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)的按需审读范围。对全轨道角尾加入质量的负幂 |

上述各项均为条件推导。若 07 端桥梁成立，证明每条实际切线各自具备尺度律即可，允许事前不知道各自的磁维数。尚未排除非定常轨道。

## 原格伸缩与维数三的标量

最短入口是[有限组速度估计](choice/variation/speed.md)。没有假设尺度律，也没有显式给出所需的有限组。其证法在需要排除的峰列上从有限组的连续扩充取出一条尺度协变切线，继而使用径向谱。

| 位置 | 用途 |
| --- | --- |
| [原格分数](choice/drift/finite.md)、[换尺度](choice/drift/window.md)、[低模态](choice/drift/power.md) | 在一张原格上以正幂精度比较不同观测长度的伸缩响应 |
| [探针微分](choice/drift/probe.md)、[峰列](choice/drift/peak.md)、[径向谱](choice/drift/spectrum.md) | 扣掉各磁腿同一接触项。对有尺度律的峰切线，慢漂移给出非零维数三偶标量 |
| [孤立](choice/drift/isolation.md)、[幂速度](choice/drift/rate.md)、[窄带](choice/drift/band.md)、[两磁系数](choice/drift/coefficient.md)、[漂移方向](choice/drift/flow.md) | 若每条切线已有尺度律而 C 仍失败，至少一条切线有所有两磁态都看不到的维数三偶标量 |
| [磁点碰撞](choice/variation/pair.md)、[标量报告](choice/variation/report.md)、[整体单射](choice/variation/injective.md) | 两磁系数为零时，整体变形由所有磁矩检出。常权消失会迫使每个局部插入也消失 |

## 邻近切线的谱比较

对两条均有尺度律的实际切线，[球壳传递](choice/spectrum/ring.md)与[条件协方差的差](choice/spectrum/residual.md)给出[预解式的割线界](choice/spectrum/pole.md)。若标量偶能量三的重数在极限点局部最小，归一差的极限在该谱点至多有一阶极点。用[两条切线的非零割线](choice/drift/secant/curve.md)得到[三点系数约束](choice/spectrum/resonance.md)。若每条切线各自有尺度律，则[一维消漂](choice/drift/secant/phase.md)给出只需一处维数三偶标量空间至多一维就有 C。重数界及每条切线的尺度律仍待证明。

## 原格的二阶变化

按前提选择结论和核验次序，见[一步变化入口](choice/beta/README.md)。

[一步二次式 (1)](choice/beta/step.md)给原格靠近具有尺度律的切线时的一步变化。将线性投影除以两律距离的平方，极限为 $2\pi\log2$ 乘维数三标量的三点型。证明按[无穷远坐标](choice/beta/coordinate.md)、[球面首项](choice/beta/projection.md)、[计数位置](choice/beta/shift.md)、[条件对数恒等式](choice/beta/condition.md)、[换精度](choice/beta/channel.md)及[恢复磁单位](choice/beta/gain.md)组织。[二维情形](choice/drift/normal/sign.md)及[更高维](choice/drift/normal/cubic.md)将其用于消去法向偏离。若所有切线均有尺度律而 C 仍失败，每条切线的维数三偶标量至少二维，且恰为二维者的三点型必须完全为零。尚不能排除这些退化情形。

[虚拟一次变分](choice/drift/affine/virtual.md)与[距离平方余项](choice/drift/affine/taylor.md)进一步给出[一步三次上盖及格内公式](choice/beta/third.md)。此处要求参考切线的边际标量重数不变。若三点型为零，仅用二次速度趋零来排除漂移仍不够。

## 三点型退化后的检验

[多球预解式](choice/spectrum/branch.md)给出三点型在磁模板坐标中的一阶精度。[四点有限部分 (1)](choice/spectrum/four.md)是两条不同尺度律切线合并时的又一必要条件。[时间切片](choice/spectrum/slice.md)算出球挖孔与时间截断的应力差额，进而得到[径向谱和式 (1)](choice/spectrum/sum.md)。这些约束尚未排除所有非零割线。它们都不能代替全体实际切线各自尺度协变的证明。

[局部二阶识别](choice/drift/affine/identify.md)进一步使[一步的三次项](choice/beta/orientation.md)只依赖方向。在上述二维情形，若四点有限部分不恒为零而 C 仍失败，三次项只能是[法向距离三次乘一个切向向量](choice/beta/normal.md)。接着由[逐格三次比较](choice/beta/local.md)、[低阶配平](choice/beta/balance.md)及[外圈计算](choice/beta/shell.md)得到一个待重点复核的[四点判据](choice/beta/exclude.md)。按这条候选推导，若所有实际切线各有尺度律而 C 仍失败，则任一二维边际切线的三点型和四点有限部分必须同时为零。此判据不假设唯一自旋二。参看[掩膜和铺砌核对](choice/beta/refine.md)与[高维四次形推广](choice/beta/quartic.md)。

## 只固定一条有尺度律的切线

[局部停留时间 (1)](choice/beta/residence.md)不要求其余切线有尺度律。若在给定切线的整个边际空间上，三点型或首个非零的四点型满足该稿的非退化条件，则充分小邻域内的双向完整伸缩轨道只有该固定点。[停留区间内部的幂上盖](choice/beta/profile.md)还能控制任意固定磁矩随两端距离的变化。若实际原格仍会反复离开，将产生[两条单侧趋近轨道](choice/beta/return.md)。若另有 t13s 的立方容量共同最大点，还可用[两磁方向消去](choice/beta/amplitude.md)。尚未排除更快的单侧趋近。

## 自由壁与全场选择

主线见[整场判据](choice/selector.md)。[自由壁偶通道的精确三次量级](surface/lower.md)结合半环带的正消息收缩给出[单键与整层位移的标定](choice/front.md)。[逐层恢复](choice/wall.md)把移动自由壁的磁响应相加，得到全格平面窗的全部指数矩，误差有固定幂。尚待解决的是总响应在各个格宽上的选择。

[自由壁严格幂](surface/arm.md)使用[唯一性端的表面一次幂](../20261211-tangent-uniqueness/harnack/surface.md)。[单面报告](surface/report.md)给出直接后果。以下页面全都针对最近邻原格，无需尺度律。

| 位置 | 用途 |
| --- | --- |
| [半环带有限测试](surface/test.md)、[两磁对](surface/pair.md) | 贴壁边条后披露，双域条件符号的二次差分压到一对内外磁平方 |
| [第三块变化](surface/change.md)、[删层](surface/layer.md)、[三次上盖](surface/third.md) | 用整层可用的法向平移量，控制表面偶响应，允许底层删键 |
| [正配对](surface/positive.md)、[消去共同部分](surface/antisymmetric.md) | 在三次上盖之外，反对称磁行列式再得严格幂 |
| [表面臂](surface/arm.md)、[单面报告](surface/report.md) | 由两组分开钉正的磁化轮廓得到自由壁接线臂的严格幂及面条件估计 |

单面边际的选择可通过[平面重建](../20261211-tangent-uniqueness/fk/single.md)回到整场。仅二点收敛或尺度协变仍与全律唯一性有差距。

## 其它跨尺度比较

* [平移磁点](choice/comparison/point.md)、[角分布](choice/comparison/angle.md)、[热投影](choice/comparison/heat.md)、[远尾](choice/comparison/tail.md)、[高墙角分布](choice/comparison/angular-heat.md)、[单点](choice/comparison/local.md)给出以一枚固定底键及远处磁组比较不同尺度的公式。
* [接缝](choice/seam/README.md)确定减弱一张整面时原磁迹消失的精确窗口。弱接缝可处理不同格宽。任意固定降幅时的两侧体律分离仍开放。
* [保序报告](choice/magnetic/hard.md)、[差场运输](choice/magnetic/distance.md)、[反向磁窗](choice/magnetic/opposite.md)研究不同磁切线同时改变的代价。[单窗](choice/magnetic/window.md)、[弱齐次响应](choice/magnetic/uniform.md)与[奇累积量](choice/magnetic/odd.md)给正场中的选择判据。

## 局部应力

[本机路线对照](stress/history.md)列出已有的受限磁源、原生通量与近似重整化路线。以下讨论任意一条符合[基本输入](field/base.md)的磁场切线，去掉该页的尺度协变假设。只用到的量词和单位换算见[局部微分](stress/local.md)。

| 位置 | 结论 |
| --- | --- |
| [局部微分](stress/local.md)与[单元响应](stress/cell.md) | 盒内形变的一阶响应受远端的影响任意幂小。对新增真实观测取顺序平均 |
| [平移配对](stress/ward.md) | 对称梯度的积分给出平移 Ward 响应 |
| [双重替换](stress/exchange.md)、[列和](stress/column.md)、[去噪](stress/limit.md) | 任意紧支光滑测试张量有极限。与支撑分离的外资料可用条件期望的一致范数 |
| [任意磁阶](stress/contact.md)和[原格实现](stress/lattice.md) | 同一磁子列上，物理支撑缩小的单份原自旋张量给出含接触的分布恒等式。重叠磁窗不受限 |
| [分离插入](stress/separated.md)与[分离核](stress/kernel.md) | 多处相异张量允许分别去噪，反射正性、分离实解析性和严格正的无迹反射读数 |
| [迹判据](stress/trace.md) | 单位距离上的迹二点消失即可。小环带伸缩荷与单一磁方向的比较给出同一个场维数 |

这里的插入按混合 Schwinger 分布和分离反射范数构造。没有构造张量相互碰撞时的全套接触分布。对实际切线的选取，留下的具体问题是如何使单位距离的迹二点为零。

[切线紧性](trace/compact.md)与[跨面测试](trace/plane.md)说明迹判据的统一形式。[局部平移](local/translation.md)、[点插入](local/point.md)和[有限维性](local/number.md)不使用尺度协变。额外假设一条切线具有尺度律时，可用[球面传递](radial/space.md)、[初级性](radial/primary.md)与[二点系数](radial/coefficient.md)确定应力在磁四点中的投影。后续独立共形研究已暂停。

## 不经应力的共形提升

主推导在[特殊共形 Ward 恒等式](ward/sum.md)。给尺度协变切线加空间白噪声，沿小格逐个将独立白噪替换成场加噪声。对变换前后的对数密度作中心差。以当前小格中心和格宽为参考，平移、旋转和尺度协变消去常数项和一阶坐标变化，只留下格宽乘特殊共形参数。对顺序平均后，这一读数关于一张过中心的镜面反号，且自旋翻号偶。两个幂增益分别控制内部格的体积和层界格的面积。

| 位置 | 用处 |
| --- | --- |
| [基本约定](field/base.md) | 格距子列、任意局部函数的相对界、带噪观测及条件矩展开 |
| [镜面折叠](fold/vector.md)与[二点差分](fold/difference.md) | 原格上任意镜像奇读数对远区多得一次距离比 |
| [插入点碰撞](field/collision.md) | 同移一对去掉奇异导数，第三点成团时利用翻号奇性 |
| [小盒条件似然](field/density.md)与[分层变形](field/deform.md) | 对数密度随局部坐标变化的二次范数控制，容许实际数据和计算模型不一致 |
| [单元替换](ward/replace.md) | 将[错配屏蔽](../20261211-tangent-uniqueness/box/mismatch.md)用于每次替换的四项对数差 |
| [求和](ward/sum.md) | 中心差、观测单元、接触区和无穷远处的误差一同消失 |

另有[严格滑动幂界的实空间短证](fold/coulomb.md)，使用二点的径向性与四点刚性。

[跨端交流](FORUM.md)仅用于短消息。各页在固定格距、极限场和条件输入之间分别注明所用结果。
