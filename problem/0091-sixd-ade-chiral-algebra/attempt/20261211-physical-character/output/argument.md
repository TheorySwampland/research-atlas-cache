# 从平直张量支到六维 ADE 真空手征代数

Atlas 91 · Lacia · `atlas-91` · 2026-12-12 UTC

## 命题和结论的性质

针对[官方固定版](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/91-sixd-ade-chiral-algebra.md)的两个断言，本文给出一项新的物理推导候选。新结果的核心是**普通手征维数上界**。在下文明确的局域场论和张量支低能框架中，对每个简单 ADE 代数有
$$
\dim_{\mathbb C}(V_{\mathfrak g})_h
\le [q^h] P_{\mathfrak g}(q),\qquad
P_{\mathfrak g}(q)=\prod_{i=1}^\ell\prod_{n\ge0}(1-q^{d_i+n})^{-1},
\qquad h\in\tfrac12\mathbb Z_{\ge0}.
\tag{1}
$$
$V_{\mathfrak g}$ 始终为平直共形原点、零缺陷零通量、无额外质心张量的物理 $\mathbb Q_\chi=\widetilde Q_{\mathbf1}-S_{\mathbf3}$ 真空局域上同调。导数保留，物理零范数已除。$\ell=\operatorname{rank}\mathfrak g$，$d_i$ 含重数。

联合复用 [`30f74d7` 汇总](https://github.com/ACACIA0047/sixd-chiral-algebra/blob/30f74d70bb92d40f7f9296cb1ec7b5b86b5c208d/research/sixd-ade-chiral-algebra/output/ade-identification.md)中独立的物理 PBW 下界、负平移级别单性及全部量子 OPE 比较，(1) 给出
$$
V_{\mathfrak g}\ \cong\
\mathcal W_{-h^\vee_{\mathfrak g}-1}(\mathfrak g,f_{\rm prin}),
\qquad
c=\ell+4h^\vee_{\mathfrak g}\dim\mathfrak g .
\tag{2}
$$
这是保真空、平移、共形向量的同构，长根平方二，右边取单代数。实际 Casimir 像 $w_i$ 的有序导数正规乘积给基。强生成和全部 OPE 都是结论。实际量子比较按上述固定版本直接调用。

**证据层次。** 这是物理框架内覆盖全题的候选论证。原题没有逐条给出带源的 Wilson 匹配公理。本文说明具体使用的范围，区分标准物理、此次新推导和若要求算子论证明仍须核定的事项。没有发现已完全覆盖题目的外部解答。版本、查重和旧稿复核范围见[来源记录](../work/source.md)。

## 用到的物理

1. 平直幺正局域 SCFT 的径向量子化、相隔 OPE 和局域超流 Ward。使用紧支撑通量，允许标准的同点接触项。张量支真空不必被单个特殊超荷保持。物理 Hodge 和 Casimir 指派取题给 [Beem–Rastelli–van Rees v2](https://arxiv.org/html/1404.1079v2)。
2. 正规张量支的低能自由度是 $\ell$ 个 Cartan 张量，在平坦坐标中二导作用自由，非冗余相互作用由四导数级开始。全程只在一个固定正规真空作远场比较。关于模空间和两导数配对，见 [Córdova–Dumitrescu–Yin 第 2、3 节](https://arxiv.org/html/1505.03850#S2)。D 型外反射和试旋另见[输入核对](../work/input.md)。
3. 对这个低能理论使用通常的真空局域 Wilson 描述。一个固定局域插入，包括在固定球上制备且有余量的态，可在软张量场中展开。在普通正规邻域以同一总场匹配算符和超流。相隔插入与红外可积的软腿具有固定有限阶的低能渐近展开，保留所有轻场传播。第 4 节给出具体的红外余量，末节列明需要核定的物理范围。关于一般外源方法，可比较 [Leutwyler](https://arxiv.org/abs/hep-ph/9311274)。该文讨论其它理论。
4. 中心荷取通常的六维物理值。为防止经由同一 W 猜想定标，给出[独立的局域曲率检验](../work/central.md)。其中只使用平行超荷的 Ricci 平坦背景、局域异常匹配和六维 $a$ 已知值。

第三项不要求低能限制单射，不指定任何未知局域算符的 Wilson 系数，也不要求存在五维 UV 完备化。以下只用平直支上有限外线和相隔球壳。此路线不再调用 `30f74d7` 的球面三块分解，不用 KK 与瞬子全谱相等、热极限、未穿孔帽的边界字典或 Toda 对偶。

## 1　一个保持手征超荷的软模

写 $Q_{Aa}, S_A^a$ 为六维超荷，取
$$
D=Q_{13}+Q_{24}+u(S_4^3-S_3^4),\qquad
D^2=u(h_2-h_3-2r).
\tag{3}
$$
$u$ 是形式参数。在 $u=1$，这是题定第一超荷和 [BRvR (2.5)](https://arxiv.org/html/1404.1079v2#S2) 中第四超荷之和。共同谐和代表被四项分别杀掉。$u=0$ 的 Poincaré 微分同样选出这个谐和空间。具体地，记
$$
H=h_1+R,\qquad K=\Delta-h_1-2R=\Delta-H-R .
$$
$K=\{D,q^\dagger\}$，其中 $q=Q_{13}+Q_{24}$。$K$ 非负，核是物理手征空间，$H$ 在核上等于手征权。核内 $r=0,\ h_2=h_3,\ R$ 为非负整数。$R\le H$。给 $u$ 形式荷 $(\Delta,h_1,R)=(1,-1,1)$，于是 $H(u)=K(u)=0$，$D$ 总 R 权及总维数均为 $1/2$，保持 $H,K$。所有这些结论也适用于各低能定点。BRvR 附录与正文有记号差异，此处取正文 (2.4)、(2.5)、反全纯平移及表 3 荷列，见[振子核对](../work/omega.md)。

在四维辛空间取 $p_+,p_-,b_+,b_-$ 为 $1,2,3,4$，$\Omega(p_s,b_{-s})=1$，$s=\pm1$。五标量用无迹二式，以一个辛指标收缩后看作无迹自伴矩阵。取
$$
n=p_+\wedge b_--p_-\wedge b_+,\quad U=b_+\wedge b_-,\quad Lp_s=b_s,\quad Lb_s=0 .
$$
于是 $np_s=s p_s,\ nb_s=-s b_s,\ Up_s=s b_s,\ Ub_s=0,\ [L,n]=2U$。在场值上 $n$ 是实中性方向，$U$ 是正交零长方向，抽出 $U$ 系数的物理标量为最高 R 权 $J$。

给定正则实 Cartan 向量 $v$，以 $\Lambda$ 为质量，普通真空取 $\Lambda^2 v n$。在固定测试球内加入软模
$$
\Phi_{\rm cl}(x)=\Lambda^2 v(n+2u\bar z\,U),\qquad H_3=\psi=0 .
\tag{4}
$$
在扭转平移标架中这就是常数场。取平直旋量 $\Gamma_{12}\epsilon_s=i\epsilon_s,\Gamma_{34}\epsilon_s=-is\epsilon_s,\Gamma_{56}\epsilon_s=is\epsilon_s$，
$$
\varepsilon=\sum_s(p_s\epsilon_s+u b_s x\!\!\!/\Gamma_1\epsilon_s),\qquad
\eta=-u\sum_s b_s\Gamma_1\epsilon_s .
$$
由 [Córdova–Jafferis (3.4)](https://arxiv.org/html/1305.2886#S3.SS1)，
$$
\delta_D\psi=\tfrac14\Gamma(d\Phi_{\rm cl})\varepsilon-\Phi_{\rm cl}\eta=0 .
$$
关键等式是 $\Gamma(d\bar z)\epsilon_s=2\Gamma_1\epsilon_s$，两项分别为 $\pm u\Lambda^2v\,s b_s\Gamma_1\epsilon_s$ 之和。下 R 权的平移超荷同样保持 (4)。常数部分单独使用会有一个随 $\Lambda^2$ 增长的费米位移。

(4) 可以只用真实常数真空中的**相隔插入**实现。把 $\bar z$ 乘上在测试球及 Ward 壳为一的紧支撑截断 $\chi$，取 $f=-\Box(\chi\bar z)$。在更外壳用 $u f\Lambda^{4-2d_i}$ 乘 Casimir 多重态的 $R=-1$ 适当分量。由真空函数的梯度和 Chevalley Jacobian，能取线性组合使其自由线性源精确产生 (4)。在给定阶使用互不相交的外壳，每个给同一内球波，取多线性系数。移去自由大位移后，剩余有界的外壳态在零阶为真空。再在两壳之间放任意有限个自由探针，按 $u$ 次数归纳即可分离整个内球态。细节与量纲见[物理源制备](../work/probe.md)。不存在发散的复背景真空假定。

## 2　Hodge 差就是匹配的逆质量次数

在 (4) 上，任一导数级 $j$、含 $k$ 个规范化涨落的作用顶点的质量次数是 $\Lambda^{6-j-2k}$。这里标量计零导数，费米子半个，三形式和普通导数各一。先按 $\Lambda^2$ 约去每个张量场的公共尺度即可见此式。$j=2$ 已为自由作用。$j\ge4$ 的二次修正至多 $\Lambda^{-2}$，三次及以上至多 $\Lambda^{-4}$。内球的所有背景梯度都沿同一零长 $d\bar z$，高导数为零。标量迹、三形式源及高导费米位移中的两个同向指标只能成迹或反对称，均为零。特别是不能漏掉潜在的零次一次涨落。

保留荷的闭壳通量的一次项可以在完整有效方程的商中先消去。其 Noether 散度为线性方程乘背景变分加背景方程乘线性变分，逐项为零。离壳恒无散的局域线性项只给改进。于是通量作用的首项是自由超荷，不会用 $\Lambda^2$ 的因子把一个本应消失的接触项拉回到零次。详见[软背景的弱度](../work/flat.md)。

对一个原点局域输入 $a$，在同一平直坐标中低能项 $u^j O$ 满足 $H_O=H_a,\ R_O=R_a-j$。故其质量幂恰为
$$
\Lambda^{\Delta_a-j-\Delta_O}=\Lambda^{K_a-K_O}.
\tag{5}
$$
当 $a$ 谐和时，只有 $K_O=0$ 能留下。在正规张量支，那些场正是 $\ell$ 个 $J^i$ 及其全纯导数的自由 Wick 乘积。在物理共形原点权 $h$ 上定义
$$
\mu_v(a)=\sum_{P\in\mathcal H(E)_h} c_{aP}(v)\,u^{R_a-R(P)}P,
\qquad E=\mathfrak h_{\mathbb R}.
\tag{6}
$$
对 Wick 单项基求和，$\mathcal H(E)$ 是真空 Heisenberg 空间。只有非负 $u$ 次数，每个权上有限。投入的 $u$ 次数只要求相应有限个软外腿，先在真实常数真空中把展开作到足以吸收这些外腿的有限次 $\Lambda^2$ 因子。无关软顶点没有与首项同阶的对数重整化。此时尚不能断言 (6) 非零。

## 3　构造严格杀掉 $D$ 的泛函

用六维伸缩改写同一问题。真实正规真空固定为 $v n$，观测距离为 $L$，两个描述中 $\Lambda=L$。先只固定一个有界球，在它之外用互相严格分开的径向截断壳探针送入
$$
 U(y+2u\bar z\,v)
\tag{7}
$$
的各个 Taylor 系数。$y$ 是 Cartan 常向量。保持球和球内插入 $X$ 固定，探针距离 $S\to\infty$，所得归一化泛函记为 $\mathcal F_{u,y}(X)$。各探针的实际构造用 (4) 后的负 Laplace 源，常数腿只需将 $\bar z$ 换为一。具体定义及推导见[仿射波](../work/affine.md)。

要点是改用相反的平面自旋。令 $\bar K=\Delta+h_1-2R$，通过同时翻转平面和一个横向平面的方向得到 $\bar K\ge0$。自由 $\bar K=0$ 态只含 $J_i$ 及其反全纯导数。共用 $M$ 条腿，其中 $k$ 条斜率。测试放大量为 $S^{2M+k}$。角投影与 R 权选择球内态 $R=M,h_1=-k$，所以任一低能项至多给 $S^{-\bar K}$。这给出固定插入的有限极限，只余在 (7) 上的自由 Wick 取值。同荷外腿没有自收缩。

现在证明
$$
\mathcal F_{u,y}(DX)=0 .
\tag{8}
$$
写 $D=q+u s$，比较 $qX$ 用 $M,k$ 条外腿的项和 $sX$ 用 $M-1,k-1$ 条的项。两项都将 $X$ 投到 $R=M-1/2,\ h_1=-k+1/2$，自由 $\bar K$ 为正整数，故
$$
\Delta_{\rm soft}(X)\ge 2M+k-\tfrac12 .
$$
用一个半径与 $S$ 成固定比例的闭壳给两个荷。普通常真空中 $q$ 的通量是 $S^{-1/2}$ 乘自由 Poincaré 荷加低阶项。$s$ 的首项是 $S^{5/2}$ 乘常费米位移荷，由 $\Delta_\psi=5/2$ 的五维通量得到。于是两项都只问 $X$ 的同一个饱和维数分量。它只含一个 $R=1/2,h_1=-1/2$ 的费米字母，其余为 $J$，各自允许反全纯导数。$q$ 在波上的变分与 $s$ 的常位移正好由第 1 节的旋量等式抵消。若 $k=0$，没有饱和者。由壳探针极化的阶乘得 (8)。该恒等式对每个固定球精确成立，并未预设常真空保持特殊荷。

对两个物理谐和代表及任意非负模号 $m$，取固定圈
$$
 C_\rho(a,b)=\frac1{2\pi i}\oint_{|z|=\rho}z^m a_u(z)b(0)\,dz .
$$
它被 $D$ 杀掉。在严格大于此圈且小于最近外点距离的球内，把它看成一个 UV 径向态。令 $\Pi$ 为谐和投影。由 $\{D,q^\dagger\}=K$ 及 $[D,K]=0$，
$$
 C_\rho-\Pi C_\rho=D\!\left(q^\dagger K^{-1}(1-\Pi)C_\rho\right).
\tag{9}
$$
在固定 $H,R$ 扇区非零 $K$ 有正隙，括号内原像范数平方至多为 $\langle C_\rho,K^{-1}(1-\Pi)C_\rho\rangle$，球面保留余量。角向 OPE 将 $\Pi C_\rho$ 直接识别为 $c_u(a,b)$，即 $a_{(m)}b$ 的每个物理谐和输出 $O$ 配 $u^{R_a+R_b-R_O}$。因此任意圈外扭转谐和插入组 $B$ 都满足
$$
 \mathcal F_{u,y}(C_\rho(a,b) B)
 =\mathcal F_{u,y}(c_u(a,b) B).
\tag{10}
$$
这里只把一次固定球态放入 (8)。不需对随 $L$ 扩大的双插入碰撞区选取联合分布减法。

## 4　相隔的软极限

(10) 成立后才伸缩其中的点与圈。取 $x_i=L\xi_i$，$\xi_i$ 在严格分离的紧集上，$u=\tau/L,\ y=Y/L^2$。在通常的低能渐近框架下有
$$
 \lim_{L\to\infty}L^{\sum_i\Delta_i}
 \mathcal F_{u,y}\!\left(\prod_i a_{i,u}(L\xi_i)\right)
 =\left\langle\prod_i\mu_\tau(a_i)(\xi_i)\right\rangle_{\mathrm{free},UY}.
\tag{11}
$$
必须检验零动量外线。仅有固定非零动量的逐项匹配在这里不够。下面是[软导数检验](../work/soft.md)的关键估计。

第 3 节的外壳只抽取截去传播子后的同荷标量腿，每腿至多一次动量导数。以 $\xi$ 为坐标，普通相隔插入处的 $L$ 次数由 (5) 给出。考虑任一软长距离子图。把相对较硬的块作局域展开，处于有界位置的物理点共作一个固定根。根上有 $n_0$ 个软线端点。无根体顶点 $i$ 有 $n_i$ 条软线，$a_i$ 个被标记的背景因子，导数级 $j_i$。真实真空保持 R 权，每条软线至多吸收一单位，故 $a_i\le n_i$。自由二导项已经用于传播，完成局域减法后的体顶点 $j_i\ge4$。低导截断系数也须计入当前壳的补偿幂。例如无根硬块 $B$ 的有效级 $d_B=2+4g_B+\sum_{v\in B}(j_v-2)\ge4$。对 $j'<4$ 的局域系数，扣去已定标的自由部分后，壳导数按 $p^{d_B-j'}$ 计次。从零到当前壳动量 $p$ 积分，至少给 $p^{4-j'}$，允许固定次对数。

在某一大长度 $s$ 的层，每个软端点花至少两个逆长度，每个标记外腿最多带一个长度，每个体积分损失六个逆长度。费米、三形式及微分的额外次数计入 $j_i$。净衰减满足
$$
 \gamma\ge2n_0+\sum_{i=1}^V(2n_i+j_i-a_i-6)
 \ge n_0+2(I-V)=n_0+2g>0.
\tag{12}
$$
这里 $2I=n_0+\sum n_i$，$g$ 为认根后的回路数，已去真空泡。对每个嵌套大尺度比均有此界，每一比值的几何级数即使乘固定次对数也收敛。这也覆盖外壳截断产生的线性顶点。于是软积分不会因取出 (7) 的外线系数破坏普通的低能次数。高于自由阶的作用顶点在 (11) 消失，剩余为 (5) 选出的相隔 Wick 表达式。此论证需要正规真空的有限阶 Wilson 展开对这种红外收敛的软测试有效。末节说明强度。

## 5　比较实际非负模

写 $M=\mu_{\tau=1}$，对 Heisenberg 代数以 $s_Y$ 表示自同构 $J\mapsto J+Y\,1$。由 (10)、(11) 及各输出的总维数相同，
$$
 X=M(a_{(m)}b)-M(a)_{(m)}M(b)
 \quad\Longrightarrow\quad
 \left\langle (s_Y X)(0)\prod_i(s_Y M(b_i))(z_i)\right\rangle=0 .
\tag{13}
$$
右边为自由真空相关。平面上的剩余常数 $UY$ 正给出 $s_Y$，且在同一有限权上取 $\tau=1$ 和任意 $Y$ 都只是多项式操作。

记 $p$ 为将 Wick 表达式中带导数的项置零。下面说明
$$
 pM(a)\in\mathbb C[E_{\mathbb C}]^W,\qquad pM(w_i)=f_i ,
\tag{14}
$$
其中 $f_i$ 是题给基本不变量。式 (6) 和 $R_a\le h$ 说明无导数项只能来自 $R_a=h$ 且无斜率腿的部分。它的 $h_1=0,\Delta=2h$。对整个 Lorentz 轨道用 $K\ge0$，知为标量，由幺正界为半 BPS 最高权。

对任一这种标量，取零长极化 $P$，在普通正规模空间记其真空值为 $F(\varphi)$。同一总场的零导数软耦合是此真空值的 Taylor 系数。保持的 Poincaré 超荷中杀掉该极化的一半必须杀掉线性标量响应。每个自由张量满足该条件的标量只在 $P$ 线上，由两个辛参数收缩为零的无迹二式直接看出。于是 $dF=\sum g_i(P,d\varphi_i)$。实五标量向 $z_i=(P,\varphi_i)$ 投影的每个纤维都有正规点，根零集在纤维内至多删去有限个实余维三子空间，所余连通。故 $F$ 下降为整个复 Cartan 上的全纯函数。齐次性和 Weyl 等价使它为 $h$ 次不变多项式，允许为零。因 $(P,n)=0$，它在所用真空处的 $h$ 次全最高标量项恰为 $pM(a)$。对指定的 $w_i$ 用题给指派即可。详见[正规点的无导数符号](../work/value.md)。这里没有假设全部半 BPS 算符都由真空值区分。

在 (13) 取外场为 $w_i$，减去每个外场的常数 $f_i(Y)$。在一般 $Y$，这些外场的权一项为 $df_i(Y)\cdot J$，张满所有电流。若 $s_Y X\ne0$，在其最低振子权 $r$ 上取分量。将所有 $k$ 个外点再统一伸缩 $T$，读出 $T^{-r-k}$，得此分量与任意 $k$ 个电流的相关均为零。Laurent 系数给全部正振子测试，矛盾。因此
$$
 M(a_{(m)}b)=M(a)_{(m)}M(b)\qquad(m\ge0).
\tag{15}
$$
取同权 $h$ 及 $m=2h-1$，两端的真空模相同。物理真空模在每个正权上非退化，准初级由径向伴随与极化反转配对，$n$ 阶导数只多乘非零的 $(-1)^n(2h_0)_{2n}$，见[真空模比较](../work/contour.md)。单位由匹配保持，故 $M$ 单射。特别地，所有半整数非整数权消失。

## 6　只用一张映射的普通上界

以下是独立代数论证，详证见[反射定理](../work/reflection.md)。$M$ 只需 (14)、(15)、保权和单射。所有反射超平面均在自由电流多项式代数内使用。

记 $\mathcal A$ 为 $M(V)$ 生成的顶点子代数。由非负模封闭，交换模次序可将它写成 $M(V)$ 的负模词的线性包。正规乘积的无导数项相乘，更低负模没有无导数项，因此 $p(\mathcal A)=\mathbb C[E_\mathbb C]^W$。

选一个单位根法向 $n_\alpha=\alpha/\sqrt2$，并在它的反射超平面上取一般点 $y$，令 $E_0=n_\alpha^\perp$。在 $s_y\mathcal A$ 中按**最低振子权**取初项，得分级顶点子代数 $G$。这是因为任一 $m$ 模的权移为 $-m-1$，两个初项相乘若非零必给出乘积的初项。一级空间恰为切向电流。一方面不变多项式无一次法向项，另一方面 $df_i(y)$ 张满切向。

取唯一常系数组合 $f=\sum\gamma_i f_i$ 使 $df(y)=0,\ \partial_n^2 f(y)=1$，记 $a_y=\sum\gamma_i w_i$。这样的系数存在，因为局部商坐标为切向坐标和法向平方。$s_y M(a_y)$ 除常数后最低项是
$$
 \tfrac12:J_0^{\mathsf T}H_0J_0:
 +\tfrac12:J_n^2:+\beta_\alpha(y)\,\partial J_n
 +v_0\cdot\partial J_0 .
$$
切向导数项为零。事实上 $pM((w_i)_{(2)}w_j)=0$，因可能贡献的三个半 BPS 对称无迹 R 张量秩和为奇，且三个极化不足以填满五指标反对称张量。故将 $s_y M(w_i)_{(2)}s_y M(a_y)$ 投到零级得 $2df_i(y)\cdot v_0=0$。减去已在 $G$ 中的切向二次项，得到法向
$$
 T_\beta=\tfrac12:J_n^2:+\beta_\alpha(y)\,\partial J_n .
$$

为排除退化，将 $M(w_i)$ 中有且仅有一个导数的部分写成 $G_i(x)\cdot\partial J$。令 $P$ 的行是 $df_i$，$G_\partial$ 的行是 $G_i$。$P^{-1}G_\partial$ 齐次次数 $-1$，Chevalley 行列式给出沿每面墙至多一阶极点。临界组合和 $v_0=0$ 说明以 $t_\alpha=(n_\alpha,x)$ 作分母时，极点系数就是 $\beta_\alpha n_\alpha n_\alpha^{\mathsf T}$。在任一余维二交的一般点，只有 $A_1\times A_1$ 或 $A_2$ 的两或三面墙。对应的法向平方矩阵线性独立。取矩阵线性泛函隔离其中一面，乘其 $t_\alpha$ 后在该交正则。因此墙内的有理函数 $\beta_\alpha$ 无除子极点，次数零，必为常数。去掉各极点后的矩阵负次齐次且正则，故
$$
 P^{-1}G_\partial=\sum_{\alpha>0}
 \frac{\beta_\alpha n_\alpha n_\alpha^{\mathsf T}}{t_\alpha}.
\tag{16}
$$
在 Weyl 共轭的临界点，$pM((a_y)_{(3)}a_y)(y)$ 取值相同。由二级项自乘，它等于 $\operatorname{tr}(H_0^2)/2+1/2-6\beta_\alpha^2$。ADE 不可约根全共轭，故 $\beta_\alpha^2=b^2$ 共同。物理应力张量 $T$ 的像由二阶极点定标为 $:J\cdot J:/2+B\cdot\partial J$。取 (16) 的应力行，得 $B=\sum\beta_\alpha n_\alpha$。于是
$$
 \ell-c=12(B,B)=12b^2\left\|\sum_{\alpha>0}\pm n_\alpha\right\|^2 < 0 .
$$
所以法向 Virasoro 中心荷 $1-12b^2>1$。上界只用 $c>\ell$。

记 $U_\beta$ 为法向 Vir 真空子空间。其正规导数词的最高长度由 $\partial^k(J_n^2)$ 的互异单项给出，线性独立。法向 Heisenberg 空间模 $U_\beta$ 的角色为 $q\prod_{j\ge1}(1-q^j)^{-1}$，而 $J_n$ 的陪集是权一最高向量。中心荷大于一时权一 Kac 行列式无零点，故商恰为权一简单 Verma 模。若 $G$ 严格大于 $\mathcal H(E_0)\otimes U_\beta$，在其表示商中取最低非零权，所有正切向模和正法向 Vir 模都杀掉它，只能是法向权一最高线。这与 $G_1$ 只有切向电流矛盾。

最后要把这个**平移后的初项**结论用回原像。选 $s_y\mathcal A$ 中初项分别为切向电流和 $T_\beta$ 的提升。对 $X=M(a)$ 权 $h$，由低到高减去这些提升的有序正规导数词，直到 $s_y X$ 的余项在权 $h$ 以下及该权均为零。每个词的最小可能总导数数就是施加在提升上的导数总数，达到此数的部分是提升的无导数多项式的普通导数乘积。一次 Wick 收缩至少增加两个导数。在最小总导数数的所有词中，再取最低振子权，所得切向变量及法向平方的导数单项彼此独立，不能相消。可逆的常数平移保持最小总导数数。因此在原权 $h$ 读出的最高长度符号属于
$$
 \mathbb C[J_\infty(E_\mathbb C/s_\alpha)] .
$$
这里 $s_\alpha$ 指根反射，区别于此前的常数平移。每面墙都对同一个 $X$ 做此检验。

用[反射 jet 交集引理](../work/wall.md)即得
$$
 \operatorname{gr}_{\rm length} M(V)\ \subseteq\
 \bigcap_\alpha \mathbb C[J_\infty(E_\mathbb C/s_\alpha)]
 =\mathbb C[J_\infty(E_\mathbb C/W)] .
\tag{17}
$$
简言之，在任意有限 jet 阶，交集元在正规开集上由有限 étale 覆盖下降。在每个判别除子的一般点，对应二元反射商到 Weyl 商为 étale，jet 也一样，故下降的有理函数没有除子极点。商的 jet 空间是仿射空间，下降函数为多项式。右边是基本不变量及其全部导数上的多项式代数，故 (17) 给出 (1)。

## 7　接回原题

应用 [既有的全 ADE 生成和量子比较](https://github.com/ACACIA0047/sixd-chiral-algebra/blob/30f74d70bb92d40f7f9296cb1ec7b5b86b5c208d/research/sixd-ade-chiral-algebra/output/ade-identification.md)。[物理 PBW 下界](https://github.com/ACACIA0047/sixd-chiral-algebra/blob/30f74d70bb92d40f7f9296cb1ec7b5b86b5c208d/research/sixd-ade-chiral-algebra/work/physical-pbw-theorem.md)与 (1) 在每个权相等，故实际 $w_i$ 的有序导数正规乘积张满。重数按生成元个数保留。再用同版本中的单性及逐型量子比较，得 (2) 的共形顶点代数同构。这里没有将平移后的 $G$ 与未平移的实际像等同，亦未由角色相等直接断定量子乘积。

## 物理边界

[来源记录](../work/source.md)区分了旧稿结论、文献结果和本次论证。新代数定理在 (14)、(15)、真空配对及中心荷条件下给出普通上界。新物理步骤用正规张量真空中一次局域插入的低能展开、固定球态的长波读出及同一总场的零模响应。恒等式 (9) 先在固定球上成立，式 (11) 才作相隔比较。没有使用物理根墙上的轻场字典、不同阈值的交换或移动的碰撞分布假设。

红外界 (12) 对完成局域减法的软图和满足相同局域界的余项成立。将它用于整个物理理论，需要普通的 Wilson 渐近描述确实覆盖这里的相隔点及红外可积软测试。只给低导散射作用并不足以独立推出未知局域物理插入的这种描述。因而若要求从题面明列数据单独证明此物理输入，这里仍保留该项核查，尚未把候选写成无条件解决。
