# 接续结果

日期：2026-10-27（Asia/Shanghai）。

## 结论

本尝试从源单元提交 8fd695b4692cba500887221f9a827c61d0c0cb93 的最新未闭合项出发，经过两个连续批次得到以下推进：

1. 点或曲线 Mori 基底与 Picard 数一曲面基底的混合配对可闭合。因此在源项目的精确半稳定 K3 链框架内，每端的终端基底现在可为点、曲线或 Picard 数一曲面，任意组合。
2. 高 Picard 数曲面基底在共同实际底映射情形可控；进一步，对合生成有限群且两实际底映射的收缩配置相同时可控，涵盖两个映射均有限的情形。对合无需交换，群阶自动不超过 $16$。
3. 完整判别式 trace 约束排除所有非零齐次分配方向。对固定 K3、固定对合对及固定 trace 上界，预算无界必迫使两对合共同保持一个 genus-one 边界纤维化；此结论尚未跨变化的几何数据统一。
4. 完整加权最小选择子截面环的权 $-3$ 在一个数值分支消失，在另一分支由三次常数和四次线性值检测。新的权 $-9$ 障碍检测进一步把三次常数核内的积分问题化为有限线性求解及两组三次式。这允许源项目的 Francia／固定曲线情形，不再局限于此前有限基点分支。
5. 对一般高秩底项，只保留每端一个法类交数上界不足以控制分配质量。固定 K3 上有明确反例；该反例同时明确违反实际锥曲线判别式有效性，故没有构造目标 CY₃ 反例。

**原题仍然未解决。** 新推导与源项目依赖在各证明稿中分开列示。源项目自述待独立复核的几何结论没有在本批次中自动升级为已独立验证定理。

首批提交：[a3169914c2e21453abf5452bfbb98326202daf6a](https://github.com/ACACIA0047/research-cache/commit/a3169914c2e21453abf5452bfbb98326202daf6a)。本次接续的三篇完整证明为 [有限覆盖群](../work/finite-deck-group.md)、[完整判别式分配](../work/full-discriminant-allocation.md)、[三次障碍与积分](../work/cubic-obstruction-kernel.md)。

## 原题与文献基线

原题要求
\[
\exists B\in\mathbb Z_{\ge0}\quad\forall X:\quad
h^{1,1}(X)+h^{2,1}(X)\le B,
\]
其中 $X$ 光滑、连通、复射影、三维，$K_X\simeq\mathcal O_X$，且 $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$。不附加极化次数、纤维化或基本群条件，也不以变形类型有限性替换目标。

[Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 1.2](https://arxiv.org/html/2507.00973v1) 给出纤维化 CY 三维簇的有界性；本批次核对了其纤维化限制。[Filipazzi–Xu, §1.1.1](https://arxiv.org/html/2607.27048v1) 仍将三维中间 Betti 数的一般上界列为开放难题，其 Hodge bundle 整性定理绕过该估计，没有给出所需上界。这些文献提供问题背景，不承担本批次新曲面不等式的证明。

源 README 与 continuation 明确留下混合基底配对、高秩锥曲线底项、负权一至三及全局退化产生等缺口。此次没有重新进行全档案独立审计，而是读取这些缺口的直接证明依赖并接续。

## 混合端点

### 几何范围

所有整链推论保持以下假设：射影 SNC 中央纤维为路径，分量光滑射影，双曲面为光滑 K3，无三重交，中央对偶化层平凡，两个端帽有理连通；存在总空间光滑的 proper semistable smoothing，其一般纤维为目标类中的光滑射影 CY₃。两个普通端帽 $K$-MMP 必须由同一个实际中央 ample 有理除子的限制、通过 scaling 选出。

任意链接、实际粘合与重复根贡献保留。这里没有断言每个 CY₃ 都有这样的退化。

### 新曲面机制

令源项目的共同 K3 分配为
\[
A_-=\sum_a\lambda_ac_aC_a,\qquad
A_+=\sum_a(1-\lambda_a)c_aC_a,\qquad
c_a\ge1/\iota,\quad0\le\lambda_a\le1.
\]
这里 $\iota=\operatorname{lcm}(1,\ldots,20)$；证明稿沿用源记号 $r$ 表示该指数。本节用 $\iota$，避免与后文截面维数 $r$ 混淆。

曲面端的实际底项为 $yq$，其中 $q$ 是整数 nef and big 类，
\[
2\le q^2\le D_0,\qquad qn\le C_0,\qquad nR\ge0\quad(qR=0).
\]

点端的分配为
\[
A_-=a-yq,\qquad A_+=n+yq,\qquad a^2\le V_0.
\]
$A_-$ 的有效性和 Hodge index 给出
\[
yq^2\le \frac{a^2q^2}{aq}\le\sqrt{V_0D_0}.
\]
这同时控制曲面端的测试次数，并将另一侧放入有界平方的 nef and big 有效补全中。

曲线端令 $C^2=0$，$d=n_CC\in\{1,\ldots,9\}$，
\[
A_-=n_C+xC-yq,\qquad A_+=n+yq-xC.
\]
由于 $e=qC\in\mathbb Z_{\ge1}$，
\[
ye\le d\le9,\qquad xe\le C_0+9D_0.
\]
规范化类 $q_C=n_C+\alpha C$ 的 nef 性进一步给出
\[
\alpha\le x+2d\le C_0+9D_0+18.
\]
这补齐实际 del Pezzo 终端负反典范体积的控制。对 $q$-零根，
\[
CR\le e,\qquad A_+R\ge-xe\ge-(C_0+9D_0),
\]
所以重复根贡献有下界约束，不能从预算中省略。

### 统一预算

取
\[
T=C_0+\max\{\sqrt{V_0D_0},9D_0\},\quad
J=\lceil T+V_0/2\rceil,\quad D_*=\max\{V_0,162+18J\}.
\]
完整推导得到
\[
M:=\sum_ac_a\le9691\iota^3D_*+12921T=:M_*,
\]
\[
G:=\sum_ac_ag(\widetilde C_a)\le M_*+2\iota D_*+\iota T^2=:G_*.
\]
实际锥曲线判别式同时满足 $H_B\Delta\le T$。源项目的终端 Betti 估计、MMP 拓扑转移与半稳定链公式据此给出整个平滑族的统一 Hodge 上界。证明见 [mixed-endpoint.md](../work/mixed-endpoint.md)，其中明确列出了每个几何依赖，且给出了可直接采用的整链上界表达式。

## 高秩曲面基底

### 共同实际底映射

若两个共同 K3 到终端基底的映射满足 $h_+=u\circ h_-$，其中 $u$ 是底面同构，则源有界底面定理产生一个共同 nef and big 拉回类 $q$。此时
\[
A_-+A_+=n_-+n_+,
\]
底项完全抵消，并且每条 $q$-零根对两个实际映射都竖直，故对应根交数非负。

若 $qn_i\le C$，直接对完整有效和应用逆 Cartan 估计可取
\[
M\le 2C\cdot9691,\qquad G\le M+\iota C^2.
\]
此处不需要两个底面 Picard 数为一，也不要求底映射有限。

### 从交换对合推广到有限覆盖群

首批 [higher-rank-conic.md](../work/higher-rank-conic.md) 处理了有限底映射与交换对合。新的 [finite-deck-group.md](../work/finite-deck-group.md) 将其推广为
\[
G_{\mathrm{aut}}=\langle\sigma_-,\sigma_+\rangle\text{ 有限},\qquad
\operatorname{Exc}(h_-)=\operatorname{Exc}(h_+)=\mathcal E.
\]
允许 $\mathcal E\ne\varnothing$，两个映射均有限时 $\mathcal E=\varnothing$。两个覆盖对合都是非辛对合，乘积 $\tau=\sigma_-\sigma_+$ 是有限阶辛自同构。[Mukai, Basic Observation 3.4](https://www.impan.pl/~pragacz/mukai.pdf) 的阶数界给出
\[
|G_{\mathrm{aut}}|=2\operatorname{ord}(\tau)\le16.
\]
证明稿另给出忠实格作用及模 $3$ 同余核的初等论证，能用一个较大的绝对常数替代 $16$，从而不依赖这项精确阶数分类。

相同的实际收缩配置给出共同 Du Val K3 曲面 $S\to Y$。各底面是 $Y$ 的二阶子群商，并向 $Z=Y/G_{\mathrm{aut}}$ 作次数至多 $8$ 的有限映射；子群无需正规。共同商是有理连通的 $1/16$-lc log CY 曲面。[Birkar, Theorem 1.6](https://arxiv.org/html/2305.18770v2) 给出 $Z$ 的有界性。商上有界 very ample 除子拉回为共同 nef and big 类 $q$，其零曲线恰为 $\mathcal E$。

设 $-K_ZH_Z\le C_Z$，可以取 $C=32C_Z$。分歧和判别式公式、完整有效分配给出
\[
qn_i\le C,\quad q(n_-+n_+)\le2C,\quad H_i\Delta_i\le2C.
\]
每条 $q$-零根对两个实际底映射均竖直，因此
\[
M\le2C\cdot9691,\qquad G\le M+\iota C^2.
\]
若两个映射有限，$q$ ample，第一式改进为 $M\le2C$。

新增的有限覆盖拓扑引理控制底面与判别式的 Euler 数和奇点数：有界嵌入曲面上的有限覆盖，只要覆盖次数、完整分歧支撑次数及目标曲线次数有界，就可沿光滑分层计算这些量。分歧曲线的光滑点处局部模型为 $(u,v)\mapsto(u^e,v)$；其余点落在有界有限集上。这使相同非空收缩配置的奇异底面情形也能闭合，不需把光滑底面的 Matsusaka 定理用于奇异底面。随后沿用源终端纤维、MMP 和半稳定链公式。

若两端收缩配置不同，单纯收缩其负定并集仍有两个缺口：新增零根可能并非对两个原映射都竖直；共同商中的 birational contraction 可能把判别式分量收缩掉。当前定理没有删去配置相同的假设。

### 完整判别式与固定对合对的纤维化替代

对实际有限双覆盖 $h_i:S\to B_i$，记 $R_i$ 为分歧除子。源判别式恒等式给出比一个标量交数更强的约束：
\[
n_i+\sigma_i^*n_i
=h_i^*(-4K_{B_i}-\Delta_i)
=4R_i-h_i^*\Delta_i\preceq4R_i.
\]
这里 $u\preceq v$ 表示 $v-u$ 伪有效。将 trace 上界记为固定类 $K_i$，并保留实际分配
\[
A_i=n_i+b_i-b_j\succeq0,\qquad
b_i\text{ nef},\quad\sigma_i^*b_i=b_i,
\quad n_i+\sigma_i^*n_i\preceq K_i.
\]

[full-discriminant-allocation.md](../work/full-discriminant-allocation.md) 首先证明：若 $K_1=K_2=0$，则
\[
A_1=A_2=n_1=n_2=0,\qquad b_1=b_2.
\]
关键是 $b_1b_2\le\min\{b_1^2,b_2^2\}$ 与 Hodge index 同时成立：big 情形迫使两底类相同，isotropic 情形迫使其位于同一条射线，再由两侧 trace 确定系数相等。零类情形单独处理。

对固定 $S,\sigma_i,K_i$，若 $H(A_1+A_2)$ 无界，归一化紧致性因此产生一个两对合共同固定的非零 nef 类。共同不变子空间若有正平方向量，格稳定子和极化自同构群的有限性产生共同 ample 类，反而直接给出预算上界。因此无界情形只能落在共同不变子空间的一维有理 radical，产生
\[
0\ne F\in\operatorname{NS}(S)\text{ primitive integral nef},\qquad
F^2=0,\quad \sigma_i^*F=F.
\]
其线性系是边界 K3 上共同保持的 genus-one pencil；所用 K3 线性系与自同构标准事实见 [Huybrechts, Proposition 2.3.10、5.3.3 及 Remark 15.2.2(ii)](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf)。

当固定数据下存在次数上界 $D_H$ 时，出现项的质量和亏格满足
\[
M\le D_H,\qquad G\le D_H+\frac{\iota D_H^2}{2H^2}.
\]
这没有给出随 $S$ 与对合对变化的统一 $D_H$，也没有把边界 pencil 延拓为 CY 平滑的纤维化。两项仍是明确的几何缺口。

## 三次权切向

本节回到截面环，$r$ 表示 $\dim R_1$，与前述 K3 指数无关。对源项目的实际非纤维化最小选择子，令
\[
R=P/I,\quad V=H^3\ge730,\quad c=c_2(X)H,\quad12r=2V+c,
\]
\[
w=\dim\frac{R_4}{R_1R_3+R_2R_2},\quad
\mu_3=\dim\frac{R_3}{R_1R_2},\quad E_j=(I/P_+I)_j.
\]

源项目已经消去所有 $T_R^1(-m)$、$m\ge4$。本批次证明以下更细分支。

若 $r\le w+2$，四次预算 $2w\le10+V-3r$ 给出
\[
0<\delta=r-3\le(V-1)/5.
\]
因此
\[
3\delta-\frac{\delta^2}{V}-c
\ge\frac{4V-853-1/V}{25}>0,
\]
源项目的完整 HN 判据直接推出 $T_R^1(-3)=0$。

若 $r\ge w+3$，五次方程系数矩阵在每个素除子泛点满秩。源项目的局部多项式结构及极点消除方法于是对所有负权的相对核有效：凡消去四次以下方程的 conormal map，都来自四次坐标环境导子。

令 $\mathcal T_3$ 为三次生成元平移在四次方程上的值，便得到
\[
T_R^1(-3)\hookrightarrow
\frac{E_3^*\oplus\operatorname{Hom}_{\mathbb C}(E_4,R_1)}
{0\oplus\mathcal T_3}.
\]
在该分支 $\dim\mathcal T_3=\mu_3$，所以
\[
\dim T_R^1(-3)\le\dim E_3+r\dim E_4-\mu_3.
\]

这项切向检测本身不断言任意低次元组满足 syzygy，也不消去位于 $T_R^2(-6)$、$T_R^2(-9)$ 的障碍。详细证明及与此前有限基点结果的差别见 [low-weight-window.md](../work/low-weight-window.md)。本次进一步得到下面的完整障碍检验。

## 三次常数核内的积分判据

令 $S_j=\operatorname{Tor}_2^P(R,\mathbb C)_j$ 为最小一次 syzygy 空间。源全加权环的变量次数至多 $4$、方程次数至多 $8$、一次 syzygy 次数至多 $12$。新的 [cubic-obstruction-kernel.md](../work/cubic-obstruction-kernel.md) 证明
\[
\boxed{T_R^2(-9)\hookrightarrow S_9^*\oplus
\operatorname{Hom}_{\mathbb C}(S_{10},R_1).}
\]
因此权 $11$ 的二次值与权 $12$ 的三次值不携带独立的障碍数据。这不是只检测权 $9$ 常数，也不是把一个 Artin 商上的消失直接提升到全环。

证明在实际 $(1,1,2,2)$ 参数商中使用源 syzygy 恒等式：低权值消失时，权 $11$ 的值被 $Q_2$ 湮灭。源 radical localization 使一个固定全环二次截面在移动曲线上属于每个一般二次 pencil，因而消失。再对权 $12$ 的值使用 $Q_1$ 湮灭、移动 pencil 的乘积空间交为零，消去全环三次值。整个论证让同一个实际截面在不同参数选择下比较，保留固定曲线与非约化除子。

将三次方程常数映射记为 $c_3:T_R^1(-3)\to E_3^*$，取实际切向类 $\xi\in K:=\ker c_3$。固定 conormal 代表与多项式 lift $u_i$，其中 $u_i=0$ 对所有 $d_i:=\deg F_i\le3$ 成立。令参数 $\deg t=3$，待求的二阶修正属于
\[
C_6=\operatorname{Hom}(E_6,\mathbb C)
\oplus\operatorname{Hom}(E_7,R_1)
\oplus\operatorname{Hom}(E_8,R_2).
\]
实际 syzygy 求值矩阵定义
\[
\Delta_6:C_6\longrightarrow
\bigoplus_{j=6}^{12}\operatorname{Hom}(S_j,R_{j-6}),
\qquad v\longmapsto\left(\sum_i a_i v_i\right)_\sigma.
\]
由于 $T_R^1(-6)=0$ 且不存在次数 $-6$ 的环境导子，$\Delta_6$ 单射。故主障碍为零时，二阶修正在这个一次 gauge 中是唯一的，不能把它当作额外自由变量消去下一阶障碍。

具体地，对 $\sigma=\sum_i a_i[F_i]$ 选取
\[
\sum_i a_i u_i=\sum_i b_iF_i,
\qquad h_2(\sigma)=-\sum_i b_i u_i\pmod I.
\]
主障碍为零当且仅当 $h_2\in\operatorname{im}\Delta_6$，此时
\[
v=-\Delta_6^{-1}(h_2).
\]
再选取 $\sum_i a_i v_i-\sum_i b_i u_i=\sum_i c_iF_i$。完整三阶障碍为
\[
h_3(\sigma)=-\sum_i b_i v_i-\sum_i c_i u_i\pmod I.
\]
新的检测单射与次数约束将其消失精确化为
\[
\begin{aligned}
-\sum_{d_i=6}b_i v_i&=0&&\text{在 }S_9\text{ 上，值在 }\mathbb C,\\
-\sum_{d_i=6,7}b_i v_i-\sum_{d_i=4}c_i u_i&=0
&&\text{在 }S_{10}\text{ 上，值在 }R_1.
\end{aligned}
\]
不存在三阶方程修正，因为 $d_i-9<0$。强制的八次方程修正虽不单独出现在两式第一项中，仍可通过第二误差影响 $c_i$，没有被省略。

上述检验成功后，源 $T_R^2(-m)=0$（$m\ge12$）消去所有后续障碍；正次数分次使实际方程只能为
\[
P[t]/(F_i+t u_i+t^2v_i)_i.
\]
证明稿进一步由分次的 $t$-进分离性与无扭性证明这是一族 $\mathbb C[t]$-平坦代数。对非零 $\xi$，沿用源内禀延拓定理可得到其指定的 canonical Gorenstein Fano 延拓及 $27V\le V_4$。

固定线性代表与分解后，主障碍是 $K$ 上的二次式，两组剩余元组是三次式。若主障碍实际值张成空间的维数为 $p$，$q=\dim T_R^2(-9)$，则
\[
q\le\dim S_9+r\dim S_{10},\qquad
\dim K>p+q\ \Longrightarrow\ \text{存在非零可积三次类}.
\]
这是一项有明确矩阵输入的条件判据。当前没有取得所需的维数比较，也没有构造非零解；主障碍及非零切向的产生仍然开放。

## 数值失败记录

固定一个沿光滑 $(4,4)$ 曲线分歧的双覆盖
\[
S\longrightarrow\mathbb P^1\times\mathbb P^1,
\]
令 $E,F$ 为 ruling 拉回，$EF=2$，$E^2=F^2=0$。固定光滑亏格三曲线 $C\in|E+F|$ 及 $q_1=E+F$、$q_2=E+2F$。对 $N\ge1$ 取
\[
n_1=6N(E-F),\quad n_2=4N(-E+2F),\quad
b_1=N(E+8F),\quad b_2=N(6E+F).
\]
则 $q_i$ 和 $b_i$ 都 ample，$q_1n_1=q_2n_2=0$，且两个有效分配均为 $NC$。用 $2N$ 个单位出现项与权 $1/2$ 表示后，
\[
M=2N,\qquad G=6N.
\]
故所列标量约束不足以推广高秩结论。实际锥曲线正常类还必须满足对所有 nef 底测试类的判别式不等式；这个模型的 $Fn_1=12N$、$En_2=16N$ 却分别应当不超过 $8$，对每个 $N\ge1$ 都违反。因此它精确指出丢失的几何条件，同时不能充当 CY₃ 反例。见 [base-term-diagnostic.md](../work/base-term-diagnostic.md)。

## 检查与后续

[精确算术脚本](../script/check_identity.py) 使用标准库 Fraction，对总秩不超过 19 的全部 38 个不可约 ADE 类型检查逆 Cartan 矩阵非负性、逆矩阵恒等式和最大行和 170（在 $D_{19}$ 达到），从而复算 9691 与 12921。它还精确验证三次权 HN 下界的展开及 $V=730$ 时的正值。[输出](check.json) 不声称机器验证几何定理。

两个批次均逐一读取新证明并核对其源输入适用条件，没有重新审计源单元的全部历史证明。外部使用核对了 Birkar、Siu、Mukai、Burns–Rapoport 和 Huybrechts 的原始表述；特别区分有限群与交换群、固定数据与统一数据、切向检测与实际积分。提交前检查本目录内文件链接、来源固定提交、公式标记和路径范围。

下一步的几何工作是跨变化对合对的统一 trace 预算、无限群与不同收缩配置，以及共同边界 genus-one pencil 的延拓。加权工作则是对真实兼容元组计算有限积分判据，取得非零解或排除整个核。更根本的全局缺口仍是：没有证明任意目标 CY₃ 必能进入上述退化类，也没有绝对选择子体积／Chern deficit 上界，更没有满足原题全部假设的无界 Hodge 序列。

