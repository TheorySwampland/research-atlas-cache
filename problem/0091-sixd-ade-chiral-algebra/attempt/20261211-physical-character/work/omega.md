# 有平直尖端的等变圆帽

**一条不同的方案。** 只在无限直边界附近做低能局域算符匹配。关键是能同时让尖端的一个开邻域与题目**完全相同**，在远处用平直小圆弱理论，又在整个区域保有控制手征 OPE 的超荷。这里给出刚性共形超引力方程的显式解。它不需要紧空间热谱假设。这是新构造，以下变分的来源为 [Córdova–Jafferis (2.2)、(2.3)、(A.16)](https://arxiv.org/html/1305.2886#S2.SS1)。采用它们的欧氏复化，源的振幅只作形式变量。

## 所需的超荷

用 [BRvR (2.5)–(2.10)、附录 A](https://arxiv.org/html/1404.1079v2#S2) 的编号。取
$$
\begin{aligned}
\mathcal Q_u&=\mathfrak q+u\,\mathfrak s,\\
\mathfrak q&=Q_{\mathbf1,3}+Q_{\mathbf2,4},&
\mathfrak s&=S_{\mathbf4}^{3}-S_{\mathbf3}^{4},\\
\mathcal Q_u^2&=u(h_2-h_3-2r),&
\{\mathcal Q_u,Q_{\mathbf4,4}\}&=P_{34}+u R^- .
\end{aligned} \tag{1}
$$
$u=1$ 即第一与第四个手征超荷之和。旋量与矢量的常数换算由最后一式固定。$u=0$ 为[旧稿的 Poincaré 微分](https://github.com/TheorySwampland/sixd-chiral-algebra/blob/30f74d70bb92d40f7f9296cb1ec7b5b86b5c208d/research/sixd-ade-chiral-algebra/work/poincare-tensor-map.md)。每个物理谐和代表同时被这两个 Poincaré 分量及两个特殊分量湮灭，故从 $u=0$ 到形式 $u$ 使用**同一组**代表。$H=h_1+R$、$F=h_3+r$ 和 $A=-h_2+r$ 与两项通勤。只在 $A+F=0$ 上取微分。赋 $u$ 质量维数一、形式 R 权一，$\mathcal Q_u$ 总 R 权 $1/2$。

**号数对照。** BRvR 的 (2.4) 取 $\widetilde Q_{\mathbf A}=Q_{\mathbf A,3},\ Q_{\mathbf A}=Q_{\mathbf A,4}$，与其附录表 3 最后一栏有对调。本处用正文 (2.4)、(2.5)、(2.7) 的反全纯平移、(2.8) 的 $\mathcal Z_{14}$ 及表 3 的荷列。若直接以附录振子 $[\alpha_{\mathbf1},\alpha_{\mathbf4}]=[\alpha_{\mathbf2},\alpha_{\mathbf3}]=1$ 复核，取 $\mathcal R_{AB}$ 为对称乘积，得
$$
\{\mathcal Q_u,Q_{\mathbf4,4}\}=P_{34}-u\mathcal R_{34},\qquad
\mathcal Q_u^2=u(h_2-h_3+\mathcal R_{14}-\mathcal R_{23}).
$$
故为与上述正文及荷相符，用 $R^-= -\mathcal R_{34},\ r=(\mathcal R_{23}-\mathcal R_{14})/2,\ R=-(\mathcal R_{14}+\mathcal R_{23})/2$。前两项同附录 (A.3) 的字面号数相反。这也给 $[R^-,\mathfrak q]=Q_{\mathbf3,3}+Q_{\mathbf4,4}$，正好抵消 $[P_{34},\mathfrak s]$。这些是统一原文记号所需的选择，题定的第一手征超荷不变。

在共同谐和空间上，原来的全纯场在 $u$ 下用 $\exp(\bar z\,u R^-)$ 极化。按 R 权守恒，真空 OPE 系数从 $u=1$ 变成 $u^{R_a+R_b}$ 乘原值。由平面局域性和 (1)，在有一个平直管的背景上也能对相隔点使用
$$
\partial_{\bar z}\,a_u(z)=[\mathcal Q_u,(Q_{\mathbf4,4}a)_u(z)\},
\tag{2}
$$
取分级括号。这里右边括号内表示用局部平直超荷作用后作扭转平移。该操作本身不需要 $Q_{\mathbf4,4}$ 是全局对称。$\mathcal Q_u$ 是需要在管外延续的对称。$Q_{\mathbf4,4}$ 与扭转反全纯平移通勤，也有 $A=F=0$。

## 背景

取
$$
ds^2=|dz|^2+(dx^3)^2+(dx^4)^2+dy^2+a(y)^2d\theta^2 .
$$
$y\ge0$，$\theta$ 周期 $2\pi$。$a=y$ 在 $y<y_0$，在 $y>y_1$ 为常数 $a_\infty>0$，中间平滑插值，可取凹函数。记
$$
f=a',\qquad c=(1+f)/2,\qquad d=(1-f)/2,\qquad K=-a''/a .
$$
取正交标架 $5=dy,6=a\,d\theta$。以下 $z=x^1+ix^2$，$\Gamma_{ab}=\Gamma_a\Gamma_b$ 对不同标号成立。取两个上 R 权基向量 $p_+,p_-$ 及同 $r$、下 R 权基向量 $b_+,b_-$，对应编号 $1,2,3,4$。辛配对 $\Omega(p_s,b_{-s})=1$，$s=\pm1$。令
$$
J p_s=s p_s,\quad J b_s=s b_s,\qquad Lp_s=b_s,\quad Lb_s=0,\qquad U=b_+\wedge b_- .
$$
$J$ 是两倍 $r$。$L$ 是三重态的下降矩阵，按对参数或对生成元作用可差一负号。$U^{mn}(p_s)_n=s b_s^m$，用 $(p_s)_n=p_s^m\Omega_{mn}$。取平行扭转旋量 $\epsilon_s$ 满足
$$
\Gamma_{12}\epsilon_s=i\epsilon_s,\qquad
\Gamma_{34}\epsilon_s=-is\epsilon_s,\qquad
\Gamma_{56}\epsilon_s=is\epsilon_s .
$$
这用的是参数的对偶角权。旋量相位取为使 $\epsilon=\sum p_s\epsilon_s$ 代表 $\mathfrak q$。等价约定可同时复共轭 Clifford 标记。取基本 R 协变微分 $\nabla+\mathcal A_0=\nabla-V_0/2$，在极坐标平凡化有
$$
\mathcal A_0=iJ f\,d\theta/2,\qquad
(\mathcal F_0)_{56}=-iKJ/2 .
$$
自旋联络为 $-f\Gamma_{56}d\theta/2$，故 $\epsilon$ 平行。改用光滑平凡化时 $f$ 换为 $f-1$，同时旋转自旋标架。在远处共转标架中为普通周期约化。空间转动与补偿共同给 $F$。具体地，刚性参数按 $i\mathcal L^{\rm Kos}_{\partial_\theta}$ 变换，平直常旋量的角权为 $i\Gamma_{56}/2$。到旋转标架的联合变换 $\exp(-\theta\Gamma_{56}/2)\exp(i\theta J/2)$ 将 $F$ 化为 $i\partial_\theta$。两个因子各自转一周是负一。这里用标准的 $TM\oplus\mathcal N$ 上的 spin 结构，见 [Monnier §2](https://arxiv.org/html/1706.01903#S2)，不能把 R 因子单独当成单值的 Spin(5) 规范变换。

首先令 $u=0$，辅助三形式为零。辅助标量 $D_0$ 取 $SU(2)_R\times U(1)_r$ 单态，使 $\delta\chi=0$。说明其存在不需选择 $D_0$ 的额外自由系数。曲率只作用于 $56$，在 $\Gamma_{56}=is$、$J=s$ 的旋量上，去迹后的曲率作用是等变的，乘 $K$。在 $\mathbf{16}=\mathbf5\otimes\mathbf4-\mathbf4$ 中每种 $r$ 的该双重态重数一。$\mathbf{14}$ 的单态 $\mathrm{diag}(2,2,2,-3,-3)$ 在 $\mathbf5$ 上可逆，乘 Clifford 矩阵给已去迹、非零的映射。$J\mapsto-J$ 与法向反射的对称使两系数相同。因而唯一相应的 $D_0$ 使该方程对**所有** $\Gamma_{56}=is,\ J=s$ 的分量成立。

显式归一化为 $(D\cdot X)^{mn}=\tfrac12D^{mn}{}_{rs}X^{rs}$ 时，$D_0$ 在 $3_0,1_+,1_-$ 上分别取 $-3K,9K/2,9K/2$，辛迹线上为零。对任意 $Jx=t x,Jp=s p$，$\Gamma_{56}=is$，曲率加辅助项在自由指标取 $x$ 时为
$$
(15K/16)st\,x\wedge p-\tfrac14 D_0\cdot(x\wedge p).
$$
$st=1$ 时落在带荷线上，$st=-1$ 时模辛迹落在三重态。两者均为 $-3K\,x\wedge p/16$ 模辛迹，故余项全是指标迹。作为检验，[CJ (3.5)–(3.6)](https://arxiv.org/html/1305.2886#S3) 的自由标量质量平方为 $2K/5+(2/15)D_0\cdot$，分别给 $0,K,K$。$F=0$ 三重态的正规零动量解是常数；带荷标量的径向算子为 $\partial_y^2+(f/a)\partial_y-f^2/a^2-K$，两个解为 $1/a$ 和 $(\int_0^y a)/a$，后者在尖端正规，在圆柱端斜率一。这与自由张量低能的边界选择相容。

## 非零形式源

置
$$
\ell=d\bar z,\quad \gamma=(\Gamma_1-i\Gamma_2)/2,\quad B=\Gamma_{34}+\Gamma_{56},\quad
W=x^3\Gamma_3+x^4\Gamma_4+a\Gamma_5 .
$$
写 $v$ 为 $u$ 乘一个固定非零系数，用平直端 (1) 定标。在平移不变的 R 标架中取
$$
\begin{aligned}
-\tfrac12 V&=\mathcal A_0+v c\,\ell L,\qquad D=D_0,\qquad b_{\rm Weyl}=0,\\
\tfrac1{24}T^{mn}_{abc}\Gamma^{abc}&=-\tfrac i2 v d\, U^{mn}\gamma B,\\
\varepsilon&=\sum_s (p_s\epsilon_s+v b_s W\Gamma_1\epsilon_s),&
\eta&=-v c\sum_s b_s\Gamma_1\epsilon_s .
\end{aligned} \tag{3}
$$
三形式在作用于负手征旋量的 Clifford 块中给出，取 (2.2) 规定的对偶部分。$\gamma B$ 在相反块为零。可取 Wick 旋转 $\Gamma^L_0=i\Gamma^E_1,\ \Gamma^L_j=\Gamma^E_{j+1}$，则 [CJ (A.8)](https://arxiv.org/html/1305.2886#A1) 的手征矩阵是 $-i\Gamma_{123456}$，$\epsilon_s$ 为正手征。$\gamma B$ 非零要求 $\Gamma_{12}=i$ 及 $\Gamma_{34},\Gamma_{56}$ 同号，本征积为 $-i$。$J$ 与 $L$ 通勤，$U$ 对它们均不变。$d=0$ 于平直管内，该处 $v\ell L$ 可用 $\exp(v\bar z L)$ 消去，$\varepsilon$ 同时增加 $v\bar z\sum b_s\epsilon_s$。这时恰是平直 $\epsilon+v x\!\!\!/\sum b_s\Gamma_1\epsilon_s$。由 $[P_{34},S_{\mathbf4}^3-S_{\mathbf3}^4]=-Q_{\mathbf4,4}-Q_{\mathbf3,3}$，特殊部分正是 (1) 的相对符号。尖端处 $a\Gamma_5$ 在光滑标架是径向位置的 Clifford 乘法。所有源均光滑。

### 第一变分

对 $3,4$，$\nabla W$ 给 $\Gamma_\mu$。对 $5,6$，给 $f\Gamma_\mu$。$\Gamma_\mu\eta$ 抵消其中 $c\Gamma_\mu$ 部分，留下系数分别为 $d,-d$。在 $\epsilon_s$ 上，$B\Gamma_\mu$ 分别为 $2is\Gamma_\mu,-2is\Gamma_\mu$，$\gamma\epsilon_s=\Gamma_1\epsilon_s$。借 $U p_s=s b_s$ 和 $\Gamma_1$ 反通勤，(3) 的三形式恰抵余量。对 $1,2$，$B\epsilon_s=0$，$\Gamma_\mu\Gamma_1\epsilon_s=\ell_\mu\epsilon_s$，故 $V$ 的新项与 $\eta$ 抵消。$L$ 和 $U$ 杀掉全部下 R 权分量，无更高阶项。故 $\delta\psi_\mu=0$。

### 第二变分

写 $X^{[m}Y^{n]}=(X\wedge Y)^{mn}/2$。$W$ 的 $3,4$ 部分仍在 $D_0$ 已解的投影内。$a\Gamma_5\Gamma_1\epsilon_s$ 反转 $\Gamma_{56}$ 符号，故相对已抵消的曲率项留下两倍差。$R_{\mu\nu}(V)_{56}=iKJ$，降权曲率为 $-2vc'\,dy\wedge\ell L$。三形式导数只有 $d'=-c'$ 的一项。直接在 (2.2) 中以 $Ka=-2c'$ 提取公共系数 $(15/4) v c'\Gamma_5\Gamma_1\epsilon_s$，得到余张量
$$
2s\,J^{[m}{}_{r} b_s^{n]}
+2 L^{[m}{}_{r}p_s^{n]}
-s\,U^{mn}(p_s)_r . \tag{4}
$$
三项依次来自翻转的曲率、降权曲率、三形式导数。例如 $B\Gamma_5\epsilon_s=-2is\Gamma_5\epsilon_s$。对 $r=p_s$ 前两楔积抵消，对 $r=b_s$ 各自为零，对 $r=b_{-s}$ 第三项抵消第一项，对 $r=p_{-s}$ 只剩 $-(p_+\wedge b_-+p_-\wedge b_+)$。最后者是辛迹，故 (4) 的无迹投影为零。其余二次项中降权曲率的作用要按 (2.2) 的自由指标检查。其 Clifford 乘法含 $\gamma W\Gamma_1\epsilon_s=0$。同理三形式作用于 $\eta_r$ 或三形式导数作用于 $W\Gamma_1\epsilon_s$ 为零。故 $\delta\chi=0$。

以上变分及 (4) 对每个 $s$ 分别成立。故题定的第一超荷 $\mathbb Q_\chi$ 与第四超荷实际各自有全局延拓。选 $P_{34}=\partial_{\bar z}$ 可令 $v=u$。直接的归一化检查是取 $B_0=\epsilon_+^{\mathsf T}C\Gamma_1\epsilon_-$，矢量双线性系数为 $\kappa$，则 $2\kappa B_0=1$ 由 $\{\mathfrak q,Q_{\mathbf4,4}\}=P_{34}$ 固定。$\tfrac12\{\mathcal Q_u,\mathcal Q_u\}$ 的矢量交叉项相应给 $-iv(x^3\partial_4-x^4\partial_3-\partial_\theta)$，与 (1) 一致。

还有两个独立全局平行超荷。将 (3) 中的旋量换为 $b_s\epsilon_s$，特殊参数取零。第一变分立刻消失。第二变分除 $D_0$ 已消项之外，只剩 $2 L^{[m}{}_r b_s^{n]}-sU^{mn}(b_s)_r$，惟 $r=p_{-s}$ 时两项分别为 $-sU,sU$。这给 $Q_{\mathbf4,4}$ 和 $Q_{\mathbf3,3}$ 的全局延拓。

## 闭合和用途

矢量双线性没有二次项。切向 $x^3,x^4$ 保持平直端的旋转，在法向把平直半径换为 $a$ 恰仍给 $\partial_\theta$。这也由方程的闭合和 Killing 场在开集上唯一决定得到。剩下的 R 参数由连接的保形对称确定，在平直管内按 (1) 已固定，协变常数差在开集为零即处处为零。由此可用相同的 $A,F,H$ 分级。$H$ 在平移不变标架中是平面转动和 R Cartan 合成的对称。源仅需作任意**有限阶**响应，不假定复热态存在。

此处用局域 Ward。任一纯背景的局域超对称反常对费米参数必须再含费米源，故在整个纯玻色族上消失，沿 $u$ 求导亦然。对插入可能有的接触项，可先把平直管的规范变换以光滑截断延拓出去，让所用尖端插入都落在严格平直规范中，局部源的 jet 与原题相同。相隔插入间无交叉接触。对 $\mathcal Q_u^2$ 的标准特征类反常，在平移标架下联络与其微分只占 $dy,d\theta,d\bar z$，通常局域一致下降六形式为零。即便有纯背景归一化项，也不影响同一背景的归一化局域 Ward。这个检验不主张一般有源超流关联处处无异常。

在 $y>y_1$，$c=d=1/2$，降权和三形式源平移不变且为 $O(u)$。$u=0$ 即标准的平直小圆和无穿孔帽。这条路线的局域输入是对该物理系统的源微分及低能插入的匹配。方程 (3) 解决的是外背景和刚性超荷的延拓，尚未单凭 Killing 方程断言匹配、六维 Ward 或低能完备性。
