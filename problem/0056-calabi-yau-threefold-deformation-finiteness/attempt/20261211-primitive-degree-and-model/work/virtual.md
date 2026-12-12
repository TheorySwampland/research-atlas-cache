# 小收缩的虚计重与秩二端

本次证明稿，atlas-56。新步骤是把局部小解消族的相对微分平坦特化为原模型上余切丛的商，再用[支撑消没](support.md)和 [nef-big 版本](mass.md)估计。仅在收缩的解析邻域变形，不要求全局全纯变形，也不把局部变形当作原题中的变形等价。以下使用既有局部解析分裂与跳变公式，依赖和适用条件分开列出。

## 虚曲线数

设 $X$ 是[题定光滑三维簇](../../../problem.md)，$H$ 是 nef-big 整 Cartier 类，某正倍数的 Stein 分解为小双有理收缩 $f:X\to Y$。记

$$
 d=H^3,\qquad c=c_2(X)H,\qquad
 L=\min_{P\ \mathrm{prime}}H^2P>0.
$$

对每个收缩点，取邻域中的一次同时小解消变形，一般目标纤维仅有普通节点，一般源纤维中的例外集为互不相交的 $(-1,-1)$ 曲线。$N$ 表示各收缩点这些曲线条数之和。使用的是实际分裂条数，重复数值类按实际出现次数计，不计一条曲线上的多重覆盖。

**定理 1。** 存在绝对常数 $K_*$ 使

$$
 \boxed{\quad N\le K_*\,2c\max\{\sqrt{2c/L},2c/L\}.\quad}       \tag{V1}
$$

只要局部有下述解析分裂，就可用同一估计。特别可对任意有限多个互异收缩点同时计重，也可只取各点所分裂曲线的任意子集。对同一收缩点只选一次分裂，不能把不同变形中重复出现的同一贡献重复相加。

**文献输入。** 对原始 Type I 收缩，[Wilson, *Symplectic deformations of Calabi–Yau threefolds*, Proposition 1.1 及其证明，arXiv:alg-geom/9707007v1，pp. 5–6](https://arxiv.org/pdf/alg-geom/9707007v1#page=5)，给出局部 cDV 芽的解析圆盘变形、同时小解消及边界平凡的良好代表。此处仅用全纯的局部族。可约例外集的横截分裂也见 [Nabijou–Wemyss，§2.6，Lemma 2.9 与 Corollary 2.10](https://www.cambridge.org/core/journals/moduli/article/gv-and-gw-invariants-via-the-enhanced-movable-cone/7C7C3D1B22D45E68286F77F1600E02D9)。后文秩二每个相邻墙的两侧均是相对 Picard 数一的 Type I 收缩。对于一般小收缩，(V1) 的表述只使用实际所给的各局部同时小解消分裂。

### 相对微分的特化

在一个收缩点附近记局部族为

$$
 \mathcal X\xrightarrow{\Phi}\mathcal Y\longrightarrow\Delta,
 \qquad t\in\Delta,
$$

其中 $\Phi$ 真，$\mathcal X_0=U\subset X$，$\mathcal X_t$ 光滑。取充分小的良好代表后，目标的相对奇异集在边界附近为空，且在每个纤维中有限，因而对圆盘有限。相对例外集在其上，故对圆盘真。更具体地，取包含中心孤立奇点的相对紧闭邻域，边界在中心纤维光滑处，缩小参数圆盘使整个边界附近仍为相对光滑并且小解消在那里同构。由此就可在内部计算全部有支撑的层。

取解析凝聚层

$$
 \mathcal F=\Omega^1_{\mathcal X/\mathcal Y}\big/
       \{s:t^a s=0\text{ for some }a\}.
$$

相对微分的支撑包含于相对例外集。除去的子层凝聚，因解析局部环 Noether 且可在每个局部把递增的零化子列截断。$\mathcal F$ 在 $0$ 上无底挠，因而在该纤维的各点对一维光滑底平坦。在非零参数上，可用平坦开性与支撑的真性缩盘保证平坦，或先在真支撑上删去不占优的分支及嵌入分支。相对微分与任意基变换相容。对 $t\ne0$，单个普通节点小解消在一张图上写为

$$
              (a,b,z)\longmapsto (a,b,az,bz).
$$

模去目标微分后只剩 $dz$，并有 $a\,dz=b\,dz=0$，另一张图给通常的射影直线余切转移，故 $\mathcal F_t$ 就是各例外曲线上的 $\Omega^1_{\mathbf P^1}$ 推前的直和。特别地，每条曲线的贡献为 $-1$。

平坦凝聚层有真支撑时各纤维的欧拉数局部常数。这里也可直接用 Grauert 直像凝聚性验证。记 $M^j=R^j\pi_*\mathcal F$，其中 $\pi:\mathcal X\to\Delta$。取 $t$ 乘法的长正合列，中心纤维第 $j$ 个上同调是 $M^j_0/tM^j_0$ 与 $M^{j+1}_0[t]$ 的扩张。在离散赋值环上前项维数为自由秩加上挠循环因子数，后项为下一项挠循环因子数。交错相加得自由秩的交错和，亦为一般欧拉数。故

$$
 \Omega^1_U\twoheadrightarrow \mathcal F_0,\qquad
 \chi(\mathcal F_0)=-N_{\rm loc}.                              \tag{V2}
$$

箭头由 $\Omega^1_{\mathcal X/\Delta}\to\Omega^1_{\mathcal X/\mathcal Y}$ 在除挠后再限制得到，不要求原相对微分层本身平坦。

若只取一部分节点，先作有限分歧换底以消去去心圆盘上的置换。相对奇异集取约化并缩盘，在去心处有限 étale，换底后各点给图形分支，其闭包对圆盘有限且归一化为圆盘。取所选分支闭包之并，对其在 $\mathcal X$ 上的逆像限制相对微分，再除底挠。普通节点处的计算保证去心纤维上所得恰是所选直和，中心仍为 $\Omega^1_U$ 的商。后续论证相同。对整个分裂求界时不需要此换底。

### 原模型上的一维层

在每个 $\mathcal F_0$ 中除去最大零维子层。余商纯一维且欧拉数只会减小。各收缩点的邻域可取互不相交，支撑紧含于内部，故可将各商及商映射延零拼接到 $X$ 上，再由射影 GAGA 代数化。得到纯一维代数层

$$
                  \Omega_X^1\twoheadrightarrow F,
              \qquad \chi(F)\le -N .
$$

令 $D$ 是由 $\operatorname{Ann}(F)$ 定义的闭子概形。它纯一维，因为 $\mathcal O_D$ 局部嵌入 $F$ 的有限直和，后者没有零维子层。其支撑在收缩曲线上，所以 $H[D]=0$，不论 $D$ 的泛重数多大。对 $\Omega_X^1|_D\twoheadrightarrow F$ 作对偶得到

$$
 Q=\mathcal H om_D(F,\omega_D)
   =\mathcal E xt_X^2(F,\mathcal O_X)
   \hookrightarrow\omega_D\otimes T_X,\qquad
 \chi(Q)=-\chi(F)\ge N,\qquad H[Q]=0.                          \tag{V3}
$$

这里使用 $K_X\simeq\mathcal O_X$。$D$ 为 Cohen–Macaulay 曲线，$F$ 纯，故局部对偶没有额外的零维缺陷。欧拉数等式也由 $X$ 上 Serre 对偶及 $\mathcal E xt^j_X(F,\mathcal O_X)=0$ 对 $j\ne2$ 得到。

### 消没与估计

在 [mass.md 的小收缩估计](mass.md#计数) 中用 $B=T_X\oplus\Omega_X^1$，于是 $c_1(B)=0$、$c_2(B)H=2c$、$\operatorname{ch}_3(B)=0$。取任意

$$
 t>K_*\max\{\sqrt{2c/L},2c/L\}.
$$

同文的 ample 逼近及 [support.md 的 (3)–(5)](support.md) 给出

$$
 \chi(Q)-tH[Q]\le 2tc .
$$

为说明为何可在本处使用，原证明的阈值只含 $2c+H[D]$，因 $F_{\rm abs}^*\mathcal O_D$ 在泛点的长度等于原泛长乘 $p^2$。固定特征零的 (V3) 后作展布，保持单射，再施加平坦的绝对 Frobenius 拉回。以 $H+\epsilon P$ 作斜率时，$P$ 固定 ample，$\epsilon P[D]$ 及 $\epsilon P[Q]$ 都在固定该模型和层后随 $\epsilon$ 趋零，不要求用同一个 $\epsilon$ 处理所有墙。顶次截面估计与消没均与 [mass.md](mass.md) 相同。对给定 $t$ 先在各个固定小 $\epsilon$ 上令 $p\to\infty$，再令 $\epsilon\to0$。若 $c=0$ 可先用任意正数作 $2c+H[D]$ 的上界。由 (V3) 再令 $t$ 降到阈值即得 (V1)。

## 墙的跳变

在 [tail.md](tail.md) 的第 $i$ 面原始小收缩墙使用 $H=w_i$，取 $X_i$ 侧的局部解析分裂。记 $N_i$ 为全部分裂条数。按垂直于墙的本原整泛函，并选曲线取正的符号，每条分裂曲线有一个正整数倍数 $m_\nu$。由 [Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, arXiv:alg-geom/9707008v4，Proposition 2.1，(2.1.1)–(2.1.2)](https://arxiv.org/pdf/alg-geom/9707008v4#page=4)，以正数计的三次型和一半 Chern 跳变系数为

$$
           a_{i-1}=\sum_{\nu=1}^{N_i}m_\nu^3,\qquad
           b_{i-1}=\sum_{\nu=1}^{N_i}m_\nu .
$$

有挠的整同调中先模去挠。题定两个结构层上同调消失保证数值除子格是整二阶上同调模挠，秩二时 $\det(-,w_i)$ 给出相应本原整泛函。故 Hölder 直接给

$$
                b_{i-1}^3\le a_{i-1}N_i^2 .                     \tag{V4}
$$

这里真正新增的是 (V1) 使这一 $N_i$ 满足所需计数上界，没有把抽象虚重数直接等同于原有理曲线的条数、局部环长度或任意单个 Artin 底的长度。这样 [tail.md 条件 3](tail.md#假设与结论) 在该应用中可以删去，改用 (V1) 作为可计重的依据。

## 最小素除子次数可比的墙

**引理 2。** 在定理 1 的几何设定中，不需要局部解析分裂。若 $X$ 自身没有椭圆纤维化，且 $L\ge\eta d$，其中 $\eta>0$ 固定，则

$$
                              c=O_\eta(d^{1/3}).              \tag{V5}
$$

这里 $L\le d$，因为 Riemann–Roch、Kawamata–Viehweg 消没和 $c\ge0$ 使 $H$ 有非零截面。$c\ge0$ 可由 ample 逼近和切丛半稳定的 Bogomolov 不等式得到。

**证明。** 对任意一维闭子概形 $D$，记 $q=H[D]$。同 [mass.md 的小收缩版本](mass.md#计数) 取 $B=\mathcal O_X$，得到

$$
               -\chi(\mathcal O_D)\le K_* q\max\{\sqrt{q/L},q/L\}.     \tag{V6}
$$

这里只用 $B$ 秩一、$c_2(B)=0$，消没中的 $2c+q$ 换成 $q$，欧拉数下界用整个 $\omega_D$。若 $q=0$ 仍如上用正数逼近阈值。零维嵌入部分只使左边变小。小收缩不收缩除子，这保证对所有非零有效除子都可用同一个 $L$，包括在固定 $H+\epsilon P$ 的大特征逼近中。

置 $\sigma=L^{1/3}/(3K_*^{2/3})$，则 $q<3\sigma$ 蕴含 $\chi(\mathcal O_D)\ge0$。现在 [seshadri.md](seshadri.md#对偶化与无尾性) 的极小 Gorenstein 子曲线、无尾性和支撑不交论证原样适用。所用条件只有一维闭子概形的这个欧拉数符号、非负次数及 $K_X\simeq\mathcal O_X$。取极小纯子曲线时可用另一固定 ample 整类将次数极小化。事实上，被 $H$ 收缩的任意非空纯一维概形都有 $H^1(\mathcal O_D)=0$，由 $R^1 f_*\mathcal O_X=0$、形式函数和各次增厚间 $H^1$ 限制满射可知。这里 $R^1$ 的消失也可由正倍数 $H$ 的消没及 Leray 得到。

若 $H$ 次数小于 $\sigma$ 的整曲线覆盖，仍可用另一 ample 整类构造可数个 Hilbert 族和相应 Chow 空间。覆盖族的一般成员不被 $H$ 收缩，且不可能为有理曲线，故为光滑椭圆曲线。对参数像取射影闭包后，$H$ 次数及 $\chi=0$ 不变。非纯的特殊纤维会在去掉零维部分后违背 (V6)。连通性、同支撑和 Chow 关联簇的真拟有限双有理性按[原覆盖证明](seshadri.md#覆盖即给态射)，得到 $X$ 本身的椭圆纤维化，矛盾。

故很一般点 $x$ 处每条整曲线 $C$ 都有 $HC\ge\sigma$。每个素除子 $P'$ 和三维簇则分别有 $H^2P'\ge(2\sigma)^2$、$H^3\ge(3\sigma)^3$。同样的下界对 $A_\epsilon=H+\epsilon P$ 仍成立，取 $\epsilon$ 有理正数递减到零。由 [Ein–Küchle–Lazarsfeld, Theorem 3.1](https://arxiv.org/pdf/alg-geom/9408003#page=14)，清分母后应用并缩回，有 $\varepsilon(A_\epsilon;x)\ge\sigma$。在可数个 $\epsilon$ 上可共用一个很一般点。

取 $s=\sigma/2$、$C=8/s$，应用 [resultant.md](resultant.md#结论) 于 ample 有理类 $A_\epsilon$。若其例外集有二维分支 $P'$，则

$$
 L\le H^2P'\le648 C H^2 A_\epsilon .
$$

当 $d$ 充分大且 $L\ge\eta d$，右边在充分小 $\epsilon$ 时为 $O_\eta(d^{2/3})$，矛盾。于是可在该文 (3) 中取测试 nef 类 $H$，令 $\epsilon\downarrow0$，得 $c\le24C^2d=O_\eta(d^{1/3})$。有界的 $d$ 时，用统一自由倍数 $mH$ 的像次数与非退化性可得 $m^3 d/6+mc/12=h^0(mH)\le m^3d+3$，其中 $m$ 来自 [movable-wall.md 的统一构造](movable-wall.md#一阶算子的独立扭转)。证毕。

## 两项假设下的排除

**定理 3。** [tail.md](tail.md#假设与结论) 中同时满足条件 1、2 的无限相邻小收缩墙序列不存在。即若 $C_\infty>0$，则不能在整条尾部有 $\sup_i h_i g_i<\infty$。

**证明。** 保留该文的 $v_i,t_i,L_i$。由其[交形式的尺度与最小除子](tail.md#交形式的尺度与最小除子)中式 (4) 及之后的格点估计，有 $L_i\gtrsim v_i$、$v_i\sim 3 C_\infty h_i^2g_i=O(h_i)$。这些步骤未用条件 3。在每个中间模型 $X_i$ 上，两条相邻小收缩墙 $w_i,w_{i+1}$ 都 nef-big，且它们生成二维 nef 锥。因此每个非零 nef 类均 big，排除该模型上的任意正低维纤维化。由引理 2，

$$
                        t_i=O(v_i^{1/3})=O(h_i^{1/3}).          \tag{V7}
$$

将 (V1)、(V4) 代入 [tail.md](tail.md#交形式的尺度与最小除子) 中的计重步骤，有 $N_i^2 v_i=O(t_i^3)$ 且 $b_{i-1}^3\le a_{i-1}N_i^2$。因此其式 (5) 及相对跳变递推全部成立，给出 $t_i=h_i^{1-o(1)}$。由于 $h_i\to\infty$，与 (V7) 矛盾。$\square$

这个排除不使用 [movable-wall.md](movable-wall.md) 的 (W1) 上界。所用的是该文统一构造和归一化坐标的初等跳变计算。作为单墙的另一结论，对满足引理 2 假设的任一实际非平凡 Type I 收缩，由 $N\ge1$、(V1)、$L\ge\eta d$ 和 (V5)，得到

$$
             c\asymp_\eta d^{1/3},\qquad N=O_\eta(1).
$$

这是 (W1) 所在尺度的双侧比较，额外要求 $L\ge\eta d$ 和无椭圆纤维化。一般墙的 (W1) 不因这条推论而被替代。
