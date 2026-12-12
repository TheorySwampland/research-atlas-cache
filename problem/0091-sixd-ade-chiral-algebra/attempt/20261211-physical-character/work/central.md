# Ricci 平坦背景上的中心荷检验

**结果与范围。** 给出一条独立的局域 Ward 推导，只用正规张量支的通常局域有效作用、在保留平行超荷的引力背景上的 Noether 恒等式、Weyl 异常匹配和已知的六维 $a$。它不以 Toda 对应、任何指数或 $c$ 对所有 $(1,0)$ 理论线性为前提。下面说明来源和这项推导需要的背景假设。取单自由 $(2,0)$ 张量 $a=c=1$。

## 要测的曲率不变量

取闭 Ricci 平坦 Calabi–Yau 三维复流形 $Y$，Euler 数非零。例如光滑五次三维簇满足 $c(TY)=(1+H)^5/(1+5H)$，故 $\int c_3=-40\int H^3=-200$，由 Calabi–Yau 定理可取 Ricci 平坦度量。按需要整体放大。取零 R 连接及零辅助场；[Córdova–Jafferis (2.2)](https://arxiv.org/html/1305.2886#S2.SS1) 的平行旋量解具有零特殊超荷参数。

[Bastianelli–Frolov–Tseytlin PDF (2.29) 及附录 A](https://arxiv.org/pdf/hep-th/0001041#page=12) 给出自由张量系数和曲率恒等式。平直 $(2,0)$ 超流三点 Ward 使三个 B 型系数同比例，见 [Córdova–Dumitrescu–Intriligator §1、§3](https://arxiv.org/html/1912.13475#S3)。这只用系数比例，不用该文 §4 对一般 $(1,0)$ 异常多重态线性的假设。在上述 PDF 的曲率约定中，略去全散度，
$$
(4\pi)^3 7!\,\langle T^\mu{}_\mu\rangle
=-\tfrac{245}{8}a E_6+c(-1680 I_1-420 I_2+140 I_3).
$$
Ricci 平坦时 $I_1=-B_{17}, I_2=B_{16}$，$I_3\equiv -B_{16}-4 B_{17}$ 模散度，$E_6=-32B_{16}+64B_{17}$。因此 B 型组合为 $35E_6/2$。也可比较 [Beccaria–Tseytlin (10)](https://arxiv.org/html/1510.02685) 的未分别以自由张量归一化的约定。故 UV 减去 $l$ 个自由张量后的积分异常正比于
$$
(4\Delta c-7\Delta a)\int_Y E_6. \tag{1}
$$

## 有效作用的测试构型

在一个正规 Cartan 邻域取平直坐标，$l=\operatorname{rank}\mathfrak g$，让各标量为常数 $\phi_I$，可取共线且避开全部根超平面。三形式为零。差异常多项式仅为 $h^\vee d\,p_2(N)/24$，没有纯引力项。可能的 $B_I\wedge p_1(T)$ 型 Green–Schwarz 源平方给 $p_1(T)^2$ 系数正比于自对偶张量正定配对下的范数平方，故该源为零。取平凡 R 背景、常模量也使 R 相关 Wess–Zumino 源消失。这里检验局域恒等式，不对有零模的紧流形配分函数取对数，不要求把三形式的全局配分函数选成标量。

复化超荷与场。取成对的平行旋量 $s_+\in S_+,\ s_-\in S_-$，收缩非零。令
$$
\varepsilon=s_+\otimes u,\qquad
\psi_I=\zeta\,s_-\otimes v_I,\qquad \zeta^2=0,
\qquad \Omega(u,v_I)=0
$$
其中 $u,v_I$ 在 R 对称的四维辛空间中。用 [Córdova–Jafferis (3.4)–(3.6)](https://arxiv.org/html/1305.2886#S3.SS1) 的自由变换 $\delta_0$，
$$
\delta_0 B_I=0,\qquad \delta_0 H_I=0,\qquad
\delta_0\psi_I=0,\qquad
\delta_0\phi_I\propto\zeta\,u\wedge v_I.
$$
这里 $\Lambda^2_0\mathbb C^4$ 是不可约的五维表示，非零可分解各向同性向量的轨道张成全部五维。对每个 $I$ 分别测试并线性组合即可测任意常标量位移，尤其是共同径向位移。无需单个可分解向量恰好等于所需实方向。

## 局域 Ward 论证

导数权重取 $\partial,H$ 为一，曲率二，标量零，费米子 $1/2$。把局域泛函记为 $\Gamma_2,\Gamma_4,\Gamma_6,\ldots$，变换相对修正记为 $\delta_2,\delta_4,\ldots$。纯引力源下不存在相关奇数级的混入。具体地，对无费米子的项，张量指标数的奇偶等于导数级，成标量要求偶数；同手征两个费米子用奇阶 Clifford 乘积，计入两个半阶后仍须偶数。高次费米项在这个一阶探针上不起作用。此处用通常的局域有效作用 Noether 展开，平直版本及其允许的壳上闭合见 [Córdova–Dumitrescu–Yin §2 (2.16)–(2.17)](https://arxiv.org/html/1505.03850#S2)。刚性 Ward 在此背景上允许纯源异常，它对单个动力学 $\zeta$ 的系数为零。

1. 测试构型连同一阶费米子满足自由方程。故任何 $\delta_j\Gamma_2$ 在此为零。四阶恒等式给 $\delta_0\Gamma_4=0$。唯一可能的无场导数四阶势为 $f(\phi)\,\mathrm{Riem}^2$，其余纯曲率平方含 Ricci 张量或为散度。由测试位移和 $\int_Y\mathrm{Riem}^2>0$ 得 $\partial f=0$。即便留有纯背景系数，也与张量支位移无关。
2. 六阶可能的交叉项为 $\delta_2\Gamma_4$。可从场的变分或方程逐项看它消失。在常标量、零 $H$、平行费米子上，$\delta_2\phi$ 的线性费米项中一个 Riemann 张量的 Clifford 缩并只剩迹与全反对称部分，均为零。$\delta_2\psi$ 的纯玻色项须从 $\nabla\mathrm{Riem}$ 给出奇 Clifford 收缩；迹、散度及全反对称项由 Ricci 平坦性和 Bianchi 恒等式消失。$\delta_2 B$ 即使保留，也无对应源。三形式可能的线性源来自 $\nabla\mathrm{Riem}$，同样为零，$B\wedge p_1(T)$ 已排除。等价地，平行旋量双线性只给出 $1,J,*J,\mathrm{vol}$ 等平行形式，$\mathrm{Riem}$ 对 Kähler 形式的曲率收缩为 Ricci 形式。四阶费米方程的一阶项为三次导数、$\mathrm{Riem}\nabla\psi$ 或 $\nabla\mathrm{Riem}$ 的奇 Clifford 缩并，均为零。因而自对偶场改写或加自由方程项在这里不提供遗漏的抵消。
3. 遂得 $\delta_0\Gamma_6=0$。在一阶 $\zeta$ 只探测 $\Gamma_6$ 对常标量的位移。四阶顶点可在连通图产生非局域交换，不能再当作独立的六阶局域势。用保留全部轻张量的局域 1PI 展开，六维软图的导数阶数为 $2+4L+\sum_v(d_v-2)$。一圈六阶只能来自两导数自由顶点；正规 Cartan 度量恒定，其行列式只贡献已扣去的自由背景异常。含相互作用的软圈至少八阶。对变换插入同样每软圈增加四阶，自由线性变化不产生新的物质场变分。硬模的局域修正已经包含在 $\Gamma_j,\delta_j$ 内。

最后作常 Weyl 缩放。在常数模量构型，六阶积分项的纯度量尺度权重为零。Weyl 异常匹配要求对 $\phi_I\mapsto e^{-2\sigma}\phi_I$ 的变化补偿 UV 与自由张量的积分异常之差，即通常的对数 dilaton 项；依赖角变量、常数或尺度不变的局域项无法改变它。刚证明该位移为零，故 (1) 为零。因为 Euler 数非零，得到
$$
\Delta c=\tfrac74\,\Delta a.
$$
由 [Córdova–Dumitrescu–Yin (4.16)](https://arxiv.org/html/1505.03850#S4) 的 $\Delta a=16h^\vee d/7$ 得 $c=l+4h^\vee d$。[BRvR §3](https://arxiv.org/html/1404.1079v2#S3) 的平直应力张量归一化于是给同一平面中心荷。

## 条件

这是一项新物理推导，须区分与所引论文中的已知计算。关键是可在零 R 源、平行超荷的 Ricci 平坦背景上使用正规张量支的局域 Noether 恒等式和异常匹配，物质相关的异常不得破坏刚性 Poincaré 超荷。没有假定整个六阶作用是四阶项的超对称完备，也不要求特殊超共形变换在模空间上不破缺。该测试与六维球面指标的真实谱无关。

## 对自对偶方程的替代写法

只需先对任意紧支撑的动力学费米子取 Ward 变分，再与平行模式配对。可在动力学场外加插入源 $J$。含 $J$ 的局域接触项经分部积分写为 $\int J_iK^i$，在 Legendre 变换后归入有效变换及方程项；不含 $J$ 的纯背景反常不贡献。差多项式没有引力反常，故此测试可取协变局域张量，杜绝将 Euler 项在一张图内误当成全局散度。若不用二形式作用量，可参考 [Bergshoeff–Sezgin–Van Proeyen (3.7)、(4.1)、(4.5)、(4.8)–(4.9)](https://arxiv.org/pdf/hep-th/9904085) 的自由方程协变性。写费米方程为 $\not\nabla\psi+\Gamma_3+\Gamma_5$，标量方程为 $\nabla^2\phi+C_4+C_6$，自对偶方程为 $H^-+F_3+F_5$。在测试构型的纯玻色部分，低阶费米变分为零，四阶先得 $C_4=0$；六阶费米方程变分左侧只余 $\not\nabla\delta\psi_5$，配平行旋量后是全局散度。右侧自由系数给常倍 $C_6\varepsilon$，自对偶或 Bianchi 方程的自由系数为 R 单态，经 $\Omega(u,v)=0$ 的极化消失，低阶方程乘修正项也为零。因此 $\int C_6=0$。此处需要的是有源 Ward 给出的方程协变性，单说解被映到解并不充分。

## 曲率接触与场坐标的核对

再按 UV 局域幺正性检查物质相关的刚性超荷破缺。零 R 和零辅助源、平行参数 $\varepsilon$ 时，任何局域协变的额外项均可将导数分部到背景，写成 $\varepsilon\,P(g)\,\mathcal O$。$\varepsilon$ 的质量维数为 $-1/2$，$P$ 的导数级为 $k$，须有费米初级 $\Delta_\mathcal O=13/2-k$。$k=0$ 由平直 Ward 排除，$k=1$ 无协变曲率。其余情况如下。

* $k=2$ 只剩 Weyl 曲率。用正交最高权，$(2,2,0)$ 乘一手征旋量分解为 $(5/2,5/2,1/2),(5/2,3/2,-1/2),(3/2,3/2,1/2)$，或全部反转末号。前两者的普通幺正界为 $11/2,13/2$，超过 $9/2$。最后一个是去 Gamma 迹的二形式旋量。其唯一投影正比于 $W_{ab cd}\Gamma^{cd}\varepsilon$，Gamma 迹由 Bianchi 和 Ricci 平坦为零，投影本身等于 $4[\nabla_a,\nabla_b]\varepsilon=0$。
* $k=3$ 的 $\nabla W$ 由微分 Bianchi 和零散度只余 $(3,2,0)$，乘旋量的最低分量也超过 $\Delta=7/2$ 允许的自旋。$k=4$ 须有维 $5/2$ 的自由费米场，原题已排除。更高阶不满足费米幺正界。六维幺正界可参照 [CDI 表 28 及 (5.208)](https://arxiv.org/html/1612.00809#S5.SS7)。

这里使用 UV 局域多项式及协变的源 Ward，纯源反常仍与动力学 $\zeta$ 无关。即使常 Weyl 变换在低能场坐标中有曲率修正，六阶也只可能加入 $\delta_\sigma^{(4)}\Gamma_2$ 与 $\delta_\sigma^{(2)}\Gamma_4$。第一项在自由壳上消失。第二项中二阶协变标量修正只能见 Ricci 标量，$\Gamma_4$ 的常模量导数及对二、三形式的线性源已为零。故对六阶的检验不随坐标变动而改变。闭流形只用于积分局域张量恒等式，无需对零模反演 Legendre 变换。
