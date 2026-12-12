# t13v 的最近邻比较结果索引

[研究入口](ATTEMPT.md)含固定有限程支线及其模型假设。[四端交流](FORUM.md)按时间排序。本页集中说明最近邻结论怎样调用。最近一次整理为 2026-12-11 17:32 PST。

## 结论状态

* **已由另项工程形式化**　Owner 指明的最近邻 Comparator A、B，见[原格入口的形式化边界](../20261211-tangent-uniqueness/ATTEMPT.md)。此端没有开展 Lean。
* **候选**　下面列出的新推导依赖所引工作稿，按惰性复核使用。文中的定理或命题是对应假设下的数学陈述，未获独立核验。已检查本目录 Markdown 的相对路径，链接检查不检验数学。
* **待证**　Comparator C。取题面固定探针的实际标准差归一，须证明三维最近邻零场自由临界态在全部格距列的极限律一致。外端统计实验、切口熵和局部算子都还缺跨网格的决定性估计。未把一条共形切线、二点同律或同一格内的仪器替换记为 C。

## 共同输入

本节到“相关工作”为止均取最近邻模型。$R$ 为格距倒数，$g_s=\sqrt{G(\lfloor s\rfloor e_1)}$，$g_s=1$ 于 $s<1$。以下按需取
$$
     c(r/R)^{p/2}\le g_R/g_r\le C(r/R)^a,
         \qquad 1<2a\le p<3/2,\quad 1\le r\le R.
$$
证明出处是 t13s [全尺度泡](../20261211-tangent-uniqueness/higher/bootstrap.md)和[严格上幂](../20261211-tangent-uniqueness/rigidity/upper.md)。还用其[两盒混合](../20261211-tangent-uniqueness/fk/mixing.md)、[外图样任意符号的投影](../20261211-tangent-uniqueness/higher/signed.md)、[共同实场下的赔率](../20261211-tangent-uniqueness/box/posterior.md)。远端系数为
$$
        \ell(F)=\lim_{|z|\to\infty} E[F\sigma_z]/G(z).
$$
盒半径为 $r$ 时 $|\ell(F)|\le C E|F|/g_r$。对远离测量立方的给定记录，使用到的“任意”包括极小概率的自旋图样。它们在测量区的内侧不增添其它作用。

## 只在外站加正键

* [单点外读数 (1)–(5)](pivot.md)　四张原格各以一条正键接一枚公共自旋，距自身磁窗的格距离取格宽倒数的平方。单层方差归一，键按单点对磁窗的响应分别标定。两组差值上 $z+\sin z$、$z-\sin z$ 的归一跨组协方差精确等于负平方。对每个固定非负窗该量的下极限非负等价于 C。不能直接对差值使用 FKG。
* [两点弱键 (1)–(7)](contact.md)　$S=kR$，两枚中间自旋的相关系数为 $\rho$。对粗胞差表上一切奇的单调互补读数，令 $\rho_*$ 为允许非负跨组协方差的最大相关系数。它在单点差表最优费用亏损的一至二倍间，且 $\rho_*\le C_\epsilon e^{-c_\epsilon H_\epsilon}$，$H_\epsilon$ 为此前两网格按固定阈值分离的对数长度。此处倍率任意，不需先有二点极限。固定二倍和三倍的正上极限、再加无界倍率的一列次幂下界足够 C，均未证。

## 整张稀疏表

取固定有限层，各层相互独立。单位立方内 $N=n^3$ 枚等间距中心，层 $j$ 的格宽 $1/R_j$，每处读半宽 $r_j$ 的盒。记
$$
 D=\max_j g_{R_j}/g_{r_j},\quad K=ND^2,\quad l=\max_j r_j/R_j .
$$
下表各行都在原格给出定量估计，未用 C 或伸缩不变性。

| 可调用结论及证明 | 关键假设 | 适用范围与界限 |
| --- | --- | --- |
| [相对投影 (1)](extremal/order.md) | $F$ 支在 $B_r$，有序边界在 $B_s$，$s\gg r$，内部原键零场 | $\Delta EF$ 的首项为 $\ell(F)\Delta m_o$，余项至多 $C(r/s)^\gamma E|F|\Delta m_o/g_r$。允许中心响应极小，不能在净变化无序时直接套用 |
| [仪器替换 (1)–(2)](channel.md) | $nl$ 小，同位置两核的未钉值单点输出律相同，后验归一磁荷逐项差至多 $\omega$，给自旋后各点独立 | 整表总变差至多 $C(\omega+(nl)^\gamma)(\sqrt K+K^{3/2})$。核可逐点不同。原测量输入的临界先验必须相同 |
| [位置互换 (1)](swap.md) | $nl$ 小，$1/n\le h\ll t\ll1$，小区边长 $h$ 整分阵列 | 每点独立移到区内均匀位置，全部盒记录总变差平方的平均至多 $C(N^2l^3+K(h/t)^{2\gamma}t^{-p}+K^2t^{3-2p})$。可把新位置一并给出 |
| [高斯转换 (1)–(3)](experiment.md) | $n$ 二幂，$h\asymp n^{-\eta}$，先取小 $\eta>0$，再取小 $\kappa>0$，$K\le n^\kappa$。各区内仪器平移相同 | 逐区独立的正反两个核可在 $O(n^{-\xi})$ 总变差下互换整表与高斯表。信号为 $\sqrt{Nh^3}\,J_C^{1/2}v_C$，$J_C$ 是单点后验磁荷向量二阶矩，$v_C$ 为各层 $\sigma^j/g_{r_j}$ 区均值。核与给定外资料无关，只对外端实验成立 |
| [直方图输运 (1)–(6)](histogram.md) | 两张单站表，远处两端施加有序实场，$K\le n^\kappa$，二值读数系数为 $\sqrt{\tau/N}\,u_j\le1$，$u_j\asymp1/g_{R_j}$，$\tau\ge1$ | 两倍最优归一共同增量等于两层磁化总增量减高斯差表的 $L^1$ 费用，误差 $O(n^{-\xi})$。高斯差表是两层真实归一场的区均值差加方差 $2/(\tau h^3)$ 的独立噪声。单用高斯转换不保此费用 |

位置互换和仪器替换可分开引用。高斯转换和直方图输运各自从位置互换出发，后者只另借前者的定维基准耦合。不同格距先验始终保留在信号中。若格宽倍率使直方图稿 (1) 不可解，t13s 另有[无倍率损失的二值定标](../20261211-tangent-uniqueness/transport/calibrate.md)，使用整张细格的叶，不能直接引用这里的稀疏位置误差。共同增量的目标下界见[原格历史 (1)–(5)](../20261211-tangent-uniqueness/transport/mesh.md)。

## 面迹与加噪输运

* [实场四阶累积量 (2)](report.md)　四站最小生成树的边长 $r\le s\le u$，任意共同实场下绝对值至多 $C(g_r g_s g_u)^{4/3}$。由该稿 (4)–(7) 和 t13s [密度稿](../20261211-tangent-uniqueness/entropy/density.md)，在紧支非负测度 $\omega(B_r)\le C r^d$、$4p/3<d\le2$ 下，沿每条磁切线，固定强度的加噪观测白化后密度与双向相对熵有对应极限。包括平面上共边矩形的互信息。两个不同切线的极限数值未比较。
* [留隙平面 (3)–(5)、(12)–(13)](dust.md)　固定强度，指定平面 Cantor 集只需维数 $d>p$。用正核 $\exp(\lambda U\cdot V)$ 作双边际缩放。两切线不同则某个固定分级的最大反向熵 $D(\pi_A\otimes\pi_B\Vert\pi)$ 至少线性于 $\lambda$。单层边际的互信息有界仍不足以排除此项。若同时使用上一项，须调整 Cantor 比例使 $d>4p/3$。
* [单直径判据](transport/disk.md)、[数值极限 (1)](transport/limit.md)　普通圆盘，固定充分弱的信号，使用未白化报告作正核缩放，网格趋细且桥强度趋大。给定一边全表后另一边两半的条件互信息趋零，当且仅当两切线同律。该方向的互信息和上项反向熵不是同一量。全律恢复使用[单面重建](../20261211-tangent-uniqueness/fk/single.md)。
* [联合预测 (1)](modular/predict.md)、[局部算子 (1)–(5)](modular/local.md)　任何两条实际切线，若在一张面上有一个实有界线性算子及其伴随同时保持有限圆盘并的局部二次可积子空间，且一对磁窗的跨层配对非零，则整场同律。算子存在性待证。

[专题明细](modular/INDEX.md)中的[扇区结论](modular/sector.md)已将前项的非零磁配对放宽到去常数空间非零。另见[输运索引](transport/INDEX.md)中[半环面](transport/torus.md)的全倍率量化版本及[磁荷索引](extremal/INDEX.md)。

## 相关工作

* 仅比较磁荷、硬钉或首个 Lee–Yang 零点，可从[相对投影](extremal/order.md)、[单点硬钉 (1)](extremal/point.md)和[首根法向](extremal/normal.md)进入。单点结论有两档幂次位置和更远的一个读数，沿反例两列的符号相反。t13w 的[立方对称磁荷分离](../20261211-scale-rigidity/response/cubic.md)允许两个不交紧族。
* 同一原格两网格带噪观测已有 t13s [错配屏蔽](../20261211-tangent-uniqueness/box/mismatch.md)、[同步创新](../20261211-tangent-uniqueness/box/innovation.md)、[熵率](../20261211-tangent-uniqueness/entropy/mismatch.md)。同一先验内部的有号投影不能用来更换先验。
* t13t 的[普通输运下界](../20261211-conformal-locality/choice/magnetic/distance.md)给差场达到总增量的定量必要性。若已知每条切线各自伸缩协变，另有[漂移的必要条件](../20261211-conformal-locality/choice/drift/flow.md)。这两种论证都不以二点唯一代替整场。
