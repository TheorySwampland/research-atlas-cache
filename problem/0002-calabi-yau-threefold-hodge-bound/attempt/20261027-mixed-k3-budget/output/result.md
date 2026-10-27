# 接续结果

日期：2026-10-27（Asia/Shanghai）。

## 结论

本批次从源单元提交 8fd695b4692cba500887221f9a827c61d0c0cb93 的最新未闭合项出发，得到三个正向推进及一个排除错误推广的诊断：

1. 点或曲线 Mori 基底与 Picard 数一曲面基底的混合配对可闭合。因此在源项目的精确半稳定 K3 链框架内，每端的终端基底现在可为点、曲线或 Picard 数一曲面，任意组合。
2. 高 Picard 数曲面基底在两个几何子类中可控：相同实际底映射；或有限底映射且两个覆盖对合交换。
3. 完整加权最小选择子截面环的权 $-3$ 在一个数值分支消失，在另一分支由三次常数和四次线性值检测。这允许源项目的 Francia／固定曲线情形，不再局限于此前有限基点分支。
4. 对一般高秩底项，只保留每端一个法类交数上界不足以控制分配质量。固定 K3 上有明确反例；该反例同时明确违反实际锥曲线判别式有效性，故没有构造目标 CY₃ 反例。

**原题仍然未解决。** 新推导与源项目依赖在各证明稿中分开列示。源项目自述待独立复核的几何结论没有在本批次中自动升级为已独立验证定理。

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

### 有限底映射与交换对合

若两个底映射有限，且其双覆盖对合交换，则
\[
G_{\mathrm{aut}}=\langle\sigma_-,\sigma_+\rangle,\qquad
|G_{\mathrm{aut}}|\in\{2,4\}.
\]
共同商 $Z=S/G_{\mathrm{aut}}$ 是有理连通的 $1/4$-lc log CY 曲面。[Birkar, Theorem 1.6](https://arxiv.org/html/2305.18770v2) 给出该商的有界性；在曲面情形，codimension-one 同构就是同构。选取商上的有界 very ample 除子并拉回，得到共同 **ample** 类 $q$，故没有零根。

有限覆盖的分歧公式、源锥曲线判别式公式与 [Siu, Theorem 0.1](https://numdam.org/item/10.5802/aif.1378.pdf) 给出有界极化底面和有界判别式次数。若 $qn_i\le C$，则可以直接取
\[
M\le2C,\qquad G\le2C+\iota C^2.
\]
有限底映射还使终端边界和终端三维簇光滑，标准锥曲线 Euler 公式控制其第三 Betti 数。

以上两个结论的完整推导及不能删去的有限性／共同收缩条件见 [higher-rank-conic.md](../work/higher-rank-conic.md)。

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

这是一项检测和约化，不断言任意低次元组满足 syzygy，不产生非零延拓，也不消去可能位于 $T_R^2(-6)$、$T_R^2(-9)$ 的障碍。详细证明及与此前有限基点结果的差别见 [low-weight-window.md](../work/low-weight-window.md)。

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

本批次逐一读取新证明，并核对其当前源输入适用条件；没有重新审计源单元的全部历史证明。Birkar 与 Siu 的新增外部使用已核对原始定理表述。提交前检查本目录内文件链接、来源固定提交、公式标记和路径范围。

下一步最有价值的是实际高秩底面的全 nef 测试族约束及不交换对合；加权方向则是检测后的真实兼容元组和低次障碍。更根本的全局缺口仍是：没有证明任意目标 CY₃ 必能进入上述退化类，也没有绝对选择子体积／Chern deficit 上界，更没有满足原题全部假设的无界 Hodge 序列。

