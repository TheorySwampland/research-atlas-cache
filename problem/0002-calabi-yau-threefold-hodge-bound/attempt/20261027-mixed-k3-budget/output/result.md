# 接续结果

开始日期：2026-10-27；最近接续：2026-10-28（Asia/Shanghai）。

## 结论

本尝试从源单元提交 8fd695b4692cba500887221f9a827c61d0c0cb93 的未闭合项出发，经过四个连续批次得到以下推进：

1. 点或曲线 Mori 基底与 Picard 数一曲面基底的混合配对可闭合。因此在源项目的精确半稳定 K3 链框架内，每端的终端基底现在可为点、曲线或 Picard 数一曲面，任意组合。
2. 高 Picard 数曲面基底在共同实际底映射情形可控；进一步，对合生成有限群且两收缩配置的完整群轨道并集负定时可控。最新证明已不要求两配置相同，并保留共同收缩中消失的判别式分量。对合无需交换，群阶自动不超过 $16$。
3. 完整判别式 trace 约束排除所有非零齐次分配方向。对固定 K3、固定对合对及固定 trace 上界，预算无界必迫使两对合共同保持一个 genus-one 边界纤维化；此结论尚未跨变化的几何数据统一。
4. 共同 genus-one pencil 在有限边界映射情形实际下降到终端 cap，其一般曲面纤维对有界。若双方在 pencil 底上的作用都非平凡且所有 K3 纤维不可约，完整质量与加权亏格均不超过 $8$，终端第三 Betti 数为零，得到一个不要求对合群有限的新整链有界子类。
5. 完整加权最小选择子截面环的权 $-3$ 在一个数值分支消失，在另一分支由三次常数和四次线性值检测。权 $-9$ 障碍检测把三次常数核内的积分问题化为有限线性求解及两组三次式。新增的二阶扭曲迹规范进一步把 sextic 修正压到 primitive cubic 的对称二次张量空间，并改进充分维数条件。全部论证允许源 Francia／固定曲线情形，未产生非零解。
6. 对一般高秩底项，只保留每端一个法类交数上界不足以控制分配质量。固定 K3 上有明确反例；该反例同时明确违反实际锥曲线判别式有效性，故没有构造目标 CY₃ 反例。

**原题仍然未解决。** 新推导与源项目依赖在各证明稿中分开列示。源项目自述待独立复核的几何结论没有在本批次中自动升级为已独立验证定理。

首批提交：[a3169914c2e21453abf5452bfbb98326202daf6a](https://github.com/ACACIA0047/research-cache/commit/a3169914c2e21453abf5452bfbb98326202daf6a)；第二批：[6f437932e504f209cc8c2f234bc4479b7534ce77](https://github.com/ACACIA0047/research-cache/commit/6f437932e504f209cc8c2f234bc4479b7534ce77)。第三批新增五篇完整证明：[轨道根与总判别式预算](../work/orbit-root-discriminant-budget.md)、[判别式根拓扑](../work/conic-discriminant-root-topology.md)、[共同 pencil 的 cap 纤维](../work/common-pencil-cap-fiber.md)、[不可约 pencil 的绝对竖直预算](../work/irreducible-pencil-vertical-budget.md)、[三次扭曲迹规范](../work/cubic-trace-centered-correction.md)。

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

这份早期证明在不同收缩配置下留下两个缺口：新增零根可能并非对两个原映射都竖直；共同商中的 birational contraction 可能把判别式分量收缩掉。第三批通过下面的完整 trace 修正和有效补项同时处理这两项。

### 不同收缩配置：完整轨道根预算

令 $E_i=\operatorname{Exc}(h_i)_{\mathrm{red}}$，现只要求
\[
\mathcal F=\left(\bigcup_{g\in G_{\mathrm{aut}}}g(E_-\cup E_+)\right)_{\mathrm{red}}
\quad\text{具有负定交矩阵}.
\]
这是完整群轨道并集的条件。收缩它给出共同 Du Val K3 与有界商 $Z$；共同 $q$ 的零曲线正好是 $\mathcal F$。新的 [orbit-root-discriminant-budget.md](../work/orbit-root-discriminant-budget.md) 首先将实际映射分解为
\[
S\xrightarrow{\pi_i}\overline B_i=S/\sigma_i
\xrightarrow{g_i}B_i,
\]
其中 $\overline B_i$ 光滑有理，$g_i$ 双有理。记 $R_i$ 为 $\pi_i$ 的分歧除子，严格得到
\[
n_i+\sigma_i^*n_i\equiv4R_i-h_i^*\Delta_i+D_i,
\qquad\operatorname{Supp}D_i\subset E_i.
\]
$D_i$ 是有符号 exceptional 修正；不能从一个二次映射的推前核直接推断此支撑结论，因为该核还含反不变方向。

自身 exceptional root $C$ 满足 $n_iC,n_i\sigma_i(C)\ge0$。分歧根交数有三种情况：逐点固定时为 $-2$，保留但非逐点固定时为 $2$，交换两根时至多为 $1$。因此 $D_iC\ge-8$，逆 Cartan 矩阵给每个修正系数 $\le1360$。于是
\[
F_i:=h_i^*\Delta_i+1360E_i-D_i\ge0,
\quad n_i+\sigma_i^*n_i+F_i\equiv4R_i+1360E_i.
\]
这里保留完整总拉回，包括共同收缩中消失的判别式分量。

令 $N=|G_{\mathrm{aut}}|\le16$，对完整有效出现项 $A=n_-+n_+$ 和上述补项平均，得到
\[
A_G+B_G\equiv D_{\mathrm{out}}+D_{\mathrm{root}},
\quad qD_{\mathrm{out}}\le T:=4NC_Z,
\quad\text{每个根系数}\le U:=1364.
\]
对整个有效左侧作 Cartan 反演，不再要求它与零根交数非负，得到
\[
M(A_G+B_G)\le9691T+19U.
\]
因此可以取
\[
\begin{aligned}
M(A)&\le M_0:=620224C_Z+25916,\\
G(A)&\le M_0+128\iota C_Z^2,\\
\sum_iM(h_i^*\Delta_i)&\le2M_0,\\
\sum_iG(h_i^*\Delta_i)&\le2M_0+512C_Z^2.
\end{aligned}
\]
更精确的次数核算保留为
\[
qA+\frac12\sum_iq\,h_i^*\Delta_i=qD_{\mathrm{out}}\le T.
\]

### 判别式根拓扑的闭合

[conic-discriminant-root-topology.md](../work/conic-discriminant-root-topology.md) 处理从共同收缩返回原始底面的步骤。令 $\overline\Delta_i$ 是 $\Delta_i$ 在 $\overline B_i$ 上的严格变换，$D=(\pi_i^{-1}\overline\Delta_i)_{\mathrm{red}}$。取
\[
L=\lceil2T\rceil,\qquad K_L=L+19,\qquad
Q_L=\lceil L^2/4\rceil+K_L.
\]
由 $qD\le L$，K3 上的 adjunction、Hodge index 和归一化序列给出：分量数 $\le K_L$、归一化总亏格及总 $\delta$ 均 $\le Q_L$。对 $D\cup E_i$ 使用同一估计，又得到全部收缩接触点数 $\le Q_L$。

有限商的归一化序列取不变量，使 $\overline\Delta_i$ 的 $\delta$ 不增加；双有理像只在至多 $19$ 个收缩点改变拓扑。因此
\[
\#\operatorname{Sing}\Delta_i\le Q_L+19,
\qquad |e(\Delta_i)|\le2K_L+4Q_L.
\]
该论证不需要奇异底面点处的代数 $\delta(\Delta_i)$ 上界。加上源单纤维 Euler 界，获得
\[
b_3(W_i)\le259+2K_L+5Q_L+76\iota.
\]
这闭合了有限群、完整轨道根并集负定情形的整链 Hodge 推论。若轨道配置是 affine 或 indefinite，当前收缩与负定 Cartan 论证仍不适用。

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
这没有给出随 $S$ 与对合对变化的统一 $D_H$。第三批在有限边界映射情形将共同 pencil 下降到终端 cap，并闭合下面的一个竖直子类；向 CY 平滑的纤维化延拓仍未证明。

## 共同 genus-one pencil 的终端曲面纤维

在两个实际边界映射均有限时，设共同 primitive nef 类 $F$ 给出 $p:S\to\mathbb P^1$。令 $a_i\in\{1,2\}$ 是 $\sigma_i$ 在 pencil 底上的商映射次数。实际有限商使 pencil 下降为
\[
B_i\xrightarrow{g_i}\mathbb P^1,
\qquad W_i\xrightarrow{g_if_i}\mathbb P^1.
\]
前者一般纤维 $G_i$ 满足 $h_i^*G_i\sim a_iF$、$g(G_i)=a_i-1$。相应 cap 的一般曲面纤维 $V_i$ 光滑，边界 $D_i\sim-K_{V_i}$：$a_i=1$ 时是椭圆二截面，$a_i=2$ 时是两个不交椭圆截面。

记 $d_i=Fn_i$、$\delta_i=\Delta_iG_i$。精确公式及配对预算为
\[
a_id_i=8(2-a_i)-\delta_i,
\qquad
\frac{\delta_1}{a_1}+\frac{\delta_2}{a_2}
\le8\,\#\{i:a_i=1\}.
\]
所以各 $\delta_i\le16$；混合底作用情形的有理侧甚至 $\delta_i\le8$。全部水平出现项的质量不超过 $16$，混合情形不超过 $8$。双方底作用非平凡时，$d_i=\delta_i=0$，全部出现项竖直。

[common-pencil-cap-fiber.md](../work/common-pencil-cap-fiber.md) 进一步证明一般曲面纤维对实际有界：逐一收缩至多 $16$ 个退化 conic 分支后，有理侧来自 $\mathbb F_0,\mathbb F_1,\mathbb F_2$ 上的光滑反典范曲线；椭圆侧来自
\[
\bigl(\mathbb P_E(\mathcal O\oplus L),\text{两个坐标截面}\bigr),
\qquad |\deg L|\le8.
\]
反向只需有界次边界点吹起。双方底作用非平凡时不需吹起，且 $L\in\operatorname{Pic}^0(E)$。这控制一般曲面纤维对，尚不控制任意特殊曲面纤维。

### 不可约纤维情形的绝对竖直预算

进一步假设双方底作用均非平凡，且 K3 pencil 的每个纤维都不可约。此处不要求覆盖对合生成有限群。

每个竖直素因子此时是完整纤维，数值等于 $F$。因此实际分配、分歧与完整判别式拉回可写成
\[
A_i\equiv\alpha_iF,\quad \alpha_1+\alpha_2=M,
\quad R_i\equiv\ell_iF,\quad \ell_i\in\{1,2\},
\quad h_i^*\Delta_i\equiv\theta_iF.
\]
所有重数均保留。实际中央极化关系 $H_i=t_i n_i+B_i-E_i$ 给出
\[
b_1F=b_2F=u>0;
\]
这个严格正值不能由任意 nef 底类替代。

完整 trace 恒等式与 $F^\perp$ 上的负半定性给出新的精确预算
\[
\boxed{
2M+\theta_1+\theta_2
=4(\ell_1+\ell_2)+\frac{2(b_1-b_2)^2}{u}
\le16.
}
\]
故 $M\le8$，而每个不可约纤维的归一化亏格至多一，给出 $G\le8$。这正是此前各向同性测试没有看到的整纤维倍数预算。

该子类的终端拓扑也可精确计算。分歧支撑是光滑椭圆纤维，所以 $e(B_i)=12$、$\rho(B_i)=10$。判别式的竖直不可约分量互不相交，均为光滑椭圆曲线或单节点有理曲线，故其 Euler 数等于节点数。conic Euler 公式遂给出
\[
e(W_i)=24,\qquad \rho(W_i)=11,\qquad b_3(W_i)=0.
\]
完整证明 [irreducible-pencil-vertical-budget.md](../work/irreducible-pencil-vertical-budget.md) 将这些输入接回源 MMP 与 semistable-path 公式，得到一个新的统一整链 Hodge 有界子类。例如沿用源点收缩常数 $D'_d$，取
\[
Q_*=\max_{0\le d\le8\iota}D'_d+2+19\cdot119,
\]
可用粗界
\[
h^{1,1}(X_t)\le29+8\iota,
\qquad h^{2,1}(X_t)\le29+4\iota Q_*.
\]
仍未断言每个目标 CY₃ 都落入这一退化类。可约 K3 纤维中，竖直分支不再等于完整 $F$，上述配对左侧不能直接写成 $uM$，这是该路线下一项具体缺口。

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

## 扭曲迹对二阶修正的进一步限制

第三批 [cubic-trace-centered-correction.md](../work/cubic-trace-centered-correction.md) 对上述实际二阶平坦变形建立新的规范。这里 $r=\dim R_1$，令
\[
C_3=R_3/(R_1R_2),\quad \mu_3=\dim C_3,
\quad J=3r-V,\quad \tau=V-3r+9=9-J.
\]
实际源环的平方零商 $R/(R_1,R_2)=\mathbb C\oplus C_3\oplus W$ 给出固定满射
\[
\rho_6:E_6\twoheadrightarrow\operatorname{Sym}^2 C_3,
\]
即抽取 sextic 方程中的纯 primitive cubic 二次项。低权 $(1,1,2,2)$ 参数的消去不改变这个全环矩阵。

对主障碍为零的实际 $\xi\in K$，只取 $B=\mathbb C[t]/(t^3)$ 上的二阶平坦变形，再除以同一实际正则参数，得到有限自由 $B$-代数 $\mathcal Q_B$。参数权小于 $\deg t=3$，无需修正参数；分次滤过证明正则性及平坦性保留。

以 primitive cube root $\zeta$ 定义次数作用 $g$，其固定 $t$。扭曲迹
\[
\Lambda(a)=\operatorname{Tr}_B(g\circ m_a)
\]
由迹循环性湮灭所有非平凡特征变量生成的理想，包括总特征已经平凡的相应乘积。实际 Artin Hilbert 向量
\[
(1,r-2,V-1,2V-2r+4,V-1,r-2,1)
\]
给出 $\Lambda(1)=\tau$。写 $\Lambda(z_i)=t a_i$，其中 $a_i\in\mathbb C$ 是由分次确定的系数。当 $\tau\ne0$，每个 cubic lift 具有唯一的平移
\[
\widehat z_i=z_i-t a_i/\tau,
\qquad\Lambda(\widehat z_i)=0.
\]
这个一次规范依赖固定参数选择，但在切向坐标中仍是线性的。定义二次迹矩
\[
\Lambda(\widehat z_i\widehat z_j)=t^2\beta_\xi(z_i z_j).
\]
对实际 sextic 方程取迹，得到强制修正的全环公式
\[
\boxed{v_6=-\tau^{-1}\rho_6^*\beta_\xi.}
\]
因此 $v_6$ 在中心规范中只有 $\nu=\mu_3(\mu_3+1)/2$ 维可能值，而不是任意 $E_6^*$ 元素。该论证没有使用三阶提升或假设已积分。

真实 quartic/Francia 分支 $w>0$ 满足源预算 $2w\le10-J$，自动给出 $\tau\ge2w-1>0$。若 $\mu_3=0$ 且 $\tau\ne0$，则 $v_6=0$，权九 syzygy 上的标量三级障碍自动消失；权十线性元组仍需检验。一般 $\mu_3>0$ 时，没有从非零迹推出 $\beta_\xi=0$。

记 $q=\dim T_R^2(-9)$，并令
\[
q_0=\dim\ker\bigl[T_R^2(-9)\to S_9^*\bigr]
\le r\dim S_{10}.
\]
额外施加至多 $\nu$ 个二次条件 $\beta_\xi=0$，可使全部剩余三级障碍落在这个固定 $q_0$ 维核内。结合前一节的主障碍维数 $p$，得到改进的充分条件
\[
\boxed{
\dim K>p+\min\{q,\nu+q_0\}
\quad\Longrightarrow\quad\text{存在非零可积三次类}.
}
\]
新条件严格改善原计数恰在 $\nu<\operatorname{rank}[T_R^2(-9)\to S_9^*]$ 时。这里 $\beta=0$ 是一个更强的充分子簇，可能排除某些可积方向；它不等于完整积分条件。由于权九第一误差映射随 $\xi$ 变化，也没有把其全部三次方程直接误算成 $\nu$ 条。

尚未取得实际 $\dim K,p,q_0,\mu_3$ 的足够比较或非零解。所得推进是约束强制修正与缩减一项有效的充分检验，而非预先证明积分存在。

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

## 第四批：可约共同 pencil 的定量化

前三批的不可约 genus-one pencil 子类得到 \(M,G\le8\) 与 \(b_3=0\)。第四批去掉全部 K3 纤维不可约性，但仍要求两个实际边界映射有限、两个覆盖对合在 pencil 底上作用均非平凡；不要求两个对合交换或生成有限群。

由共同中央实际极化所得 \(b_i\) 的 \(u=Fb_i>0\)、有效分配 \(A_i=n_i+b_i-b_j\) 和完整迹公式 \(n_i+\sigma_i^*n_i=4R_i-h_i^*\Delta_i\)，新的精确能量式为
\[
\frac{b_1A_1+b_2A_2}{u}
+\frac{b_1h_1^*\Delta_1+b_2h_2^*\Delta_2}{2u}
+\frac{-(b_1-b_2)^2}{u}
=\frac{2(b_1R_1+b_2R_2)}u\le8.
\]
各项非负。任何可约 K3 纤维的素分量均为光滑有理 \((-2)\) 根，且由 \(\rho(S)\le20\) 知这样的**不同**根最多 36 条。其余竖直素曲线均为完整的不可约 genus-one 纤维，交数 \(b_iF=u\)。所以**无附加分离条件**
\[
\boxed{G(A_1+A_2)\le8,\quad
\sum_iM(h_i^*\Delta_i)\le160,\quad
\sum_iG(h_i^*\Delta_i)\le16.}
\]
完整判别式拉回的根分量系数至多 2，不能将其与可能高重数的实际 cap/link 出现项混同。关键仍未闭合的是最多 36 条根上的**重复出现质量** \(M_{\rm root}\)。

另一个独立新引理表明，实际 conic 判别式每个节点必在 K3 双覆盖的约化原像中提升为奇点。Kodaira 分类给出 K3 pencil 全部奇异纤维的奇点总数至多 24，所以每端判别式节点数 \(\nu_i\le24\)。归一化各分量亏格不超过一；若 \(r_i\) 是有理归一化分量数，平滑 conic Mori 模型的 Euler 公式得
\[
\boxed{b_3(W_i)=2(\nu_i-r_i)\le48.}
\]
至此，**可约共同 pencil 情形的亏格与终端拓扑都不再是整链 Hodge 上界的缺口**；只剩实际出现项的根系数质量及更外层的全局退化产生问题。若能统一给出 \(b_iC\ge\varepsilon Fb_i\)（所有实际出现根，固定 \(\varepsilon>0\)），则 \(M\le8/\varepsilon\)，借源 MMP/平滑引理可得到对应子类的统一 Hodge 上界；目前未证明这样的绝对 \(\varepsilon\)。

同批证明底作用群的有限性：每个非平凡底对合诱导的 Möbius 变换保持 Jacobian 的 \(j\)-函数与 K3 奇异纤维位置，结合权 \(8,12,24\) 的最小 Weierstrass 数据可证明两底对合生成的二面体群阶至多 \(48\)。乘积适当幂沿一般 genus-one 纤维是 Jacobian 平移，可能有无限阶。**有限底作用不等于有限 K3 deck 群。**

完整新证明在 [可约 pencil 终端拓扑](../work/reducible-pencil-topology.md)、[可约 pencil 加权根预算](../work/reducible-pencil-weighted-budget.md)、[底二面体作用](../work/pencil-base-dihedral-action.md)。涉及源 cap/MMP 结果继续标记为待独立数学复核；没有宣称覆盖所有 Calabi–Yau 三维簇。

## 检查与后续

[精确算术脚本](../script/check_identity.py) 使用标准库 Fraction，对总秩不超过 19 的全部 38 个不可约 ADE 类型检查逆 Cartan 矩阵非负性、逆矩阵恒等式和最大行和 170（在 $D_{19}$ 达到），从而复算 9691 与 12921。它还精确验证三次权 HN 下界的展开及 $V=730$ 时的正值。[输出](check.json) 不声称机器验证几何定理。

四个批次均逐一读取新证明并核对其源输入适用条件，没有重新审计源单元的全部历史证明。新增的轨道根预算与判别式拓扑接口已交叉核对：严格变换的次数、全部收缩接触点和奇异基底处移除纤维的计数相容。三次迹规范所用 Hilbert 向量也在源全 Chern 接口中核实，未引入有限基点假设。外部原始来源与具体定位保存在 provenance。提交前检查本目录内文件链接、来源固定提交、公式标记和路径范围；这些完整性检查不替代独立数学复核。

下一步的几何工作集中在不负定的完整轨道根配置、共同 pencil 的可约纤维和混合底作用，以及终端 cap pencil 向原退化／平滑的延拓。加权工作则是计算真实切向的主障碍与中心二次迹矩，检验新的维数比较。更根本的全局缺口仍是：没有证明任意目标 CY₃ 必能进入上述退化类，也没有绝对选择子体积／Chern deficit 上界，更没有满足原题全部假设的无界 Hodge 序列。

