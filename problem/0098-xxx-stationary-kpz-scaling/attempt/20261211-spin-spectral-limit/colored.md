# 两个独立噪声与物理时间的混合一阶型

端名 `atlas-98`，Lacia，2026-12-11。新纸面推导，待复核。本文求出极限物理群 $\mathcal T_t$ 在一族显式稠密测试之间的零时一阶矩阵元。对全用原白噪声的光滑柱函数，该矩阵元总是零。对各自施以不同 [布朗规范](boost.md) 的旋转不变量，它可以不为零，且只用两个独立三维白噪声计算。这里不声称有生成元的算子核。

## 零时公式

取实光滑紧支测试，先将支撑都放在正半线内部。写
$F(W)=F(W(f_1),\ldots,W(f_m))$，$G(W)=G(W(g_1),\ldots,W(g_n))$，
允许复数值，有限维函数为二次连续可微且直到二阶的导数至多多项式增长。设 $F$ 在所有三个分量共同作旋转时不变。$G$ 暂不要求旋转不变。令 $J$ 为与 $W$ 独立的三维白噪声，$M_r(u)$ 和 $O_r(u)=\operatorname{Ad} M_r(u)$ 为 [实谱输运](holonomy.md) 的空间布朗矩阵。记
\[
 \begin{aligned}
 dW_u(r)&=O_r(u)\,dW(r),\qquad dJ_u(r)=O_r(u)\,dJ(r),\\
 V_u(f)&=u J_u(f)+\frac{u^2}{2}
       \int_0^\infty f(r) J_u([0,r])\times dW_u(r).
 \end{aligned}
 \tag{1}
\]
$W_u,J_u$ 也是独立的三维白噪声。$F(W_u)=B_u F(W)$。以 $dF_W(V)$ 表示把每个 $W(f_i)$ 沿 $V(f_i)$ 求导，用 $dG_W(J\partial)$ 表示各方向取 $J(g_i')$。则
\[
 \boxed{\displaystyle
 \left.\frac d{dt}\langle B_u F,\mathcal T_t G\rangle\right|_{t=0}
    =\mathbb E\,\overline{dF_{W_u}(V_u)}\,dG_W(J\partial).}
 \tag{2}
\]
在 $u=0$ 还可去掉 $F$ 旋转不变的假设，右端为零。这里说的是标量配对的导数。[短时切向极限](tangent.md) 式 (6) 的非零情形表明 $\mathcal T_t G$ 本身在 $L^2$ 中一般不可微。

若 $G$ 也旋转不变，可将 (2) 推到 $\langle B_u F,\mathcal T_t B_v G\rangle$。事实上它等于
$\langle B_{u-v}F,T_{-2vt}\mathcal T_t G\rangle$，由 [Galilei 关系](boost.md) 式 (1) 得到。空间项可直接对 $G$ 的测试平移求导。不变量情形还可以共同平移所有测试到正半线。

## 同时揭露两种实快度

令 $\delta>0$，$c_\sigma=-\sigma\delta/2$，$\sigma=\pm1$，在双侧空间上写
\[
 S(s)=\prod_\sigma D_{c_\sigma}(s/2),\qquad
 V(t)=\prod_\sigma D_{c_\sigma}(\sigma t/(2\delta)),
 \qquad P=\tfrac12(p_{c_+}+p_{c_-}),\quad R=\tfrac12(p_{c_+}-p_{c_-}).
\]
本节 $V(t)$ 表示位移群，区别于 (1) 的 $V_u(f)$。定义两列有向增量
\[
 \begin{aligned}
 W^\delta([0,s])&=\iota(1-e^{isP}),\\
 J^\delta([0,s])&=\iota\left(\frac RP(1-e^{isP})\right).
 \end{aligned}
 \tag{3}
\]
$\iota$ 按 [双向重构](wiener.md) 式 (11)–(13) 逐分量用。$P$ 无零点原子。两列为相互独立的标准三维白噪声，用 $S$ 平移即为通常的空间平移。

为证这些断言，先对长度 $s>0$ 作等分，在每小段交替放两种快度的各半段，按前缀作用累加增量。不带符号的和恰为 $W^\delta([0,s])$。带上快度符号 $\sigma$ 的和在谱侧逐点趋于 (3) 第二式的输入，因为在每个小段长度 $a$ 上带符号的两项之和为 $-iaR+O(a^2)$，再乘各前缀 $e^{ijaP}$。每组小段使用的增量都是独立高斯，由 [双向重构](wiener.md) 式 (4)–(6) 的独立前缀得到。因此带符号和的单分量平方范数为 $s$。极限输入的平方范数也为 $s$，由 [正权条件矩](entropy.md) 式 (11) 的 $\mathbb E[R^2\mid P=p]=p^2$。有界的 $L^2$ 列逐点收敛蕴含弱收敛，再由范数给强收敛。这也验证第二式输入在等距映射的定义域中。对有限组相邻区间同时分割，不带符号和及带符号和独立，因为是独立高斯的正交组合。用共同的 $S$ 平移可以处理负半线。上述加法与平移性质由谱相位立即得出。

对光滑紧支 $g$，
\[
 \boxed{\displaystyle
 \left.\frac d{dt}V(t) W^\delta(g)\right|_{0}
      =-\delta^{-1} J^\delta(g')\quad\text{于 }L^2 .}
 \tag{4}
\]
确实 $W^\delta(g)$ 的谱表示为 $-iP\widehat g(-P)$，$V(t)$ 乘 $e^{itR/\delta}$，导数的平方可积性由同一条件二阶矩给出。注意此处采用了 $S$ 的空间坐标，未对单独某一实快度下的测试断言同样的强导数。对柱函数 $G(W^\delta)$ 也可按 (4) 使用链式法则。固定 $\delta$，增量的 $L^2$ 范数为 $O_\delta(|t|)$，任一有限高阶范数一致有界，因为各自保高斯边缘。对二次 Taylor 余项以足够高阶插值到略高于一的范数，其除以 $t$ 后在该范数趋零。一次项的差商在略低于二的任意固定范数收敛，由 (4) 和多项式矩界。这样足以与有全部有限阶矩的变量配对。

## 布朗旋转与两个系数

对长度 $s$ 令 $I(s)$ 为 $S(s)$ 的两段词。对任意固定实 $u$，取 $\delta$ 足够小，使 $1-uc_\sigma$ 没有零点。令
\[
 \begin{aligned}
 a(u)&=\frac{u}{1-\delta^2u^2/4},&
 b(u)&=\frac{-\delta u^2}{2(1-\delta^2 u^2/4)},\\
 Z_u^\delta([0,s])&=B_u^\circ Q_{g_{-u}I(s)}.
 \end{aligned}
\]
记 $M^\delta_s(u)=M_{I(s)}(u)$，$O^\delta_s=\operatorname{Ad}M^\delta_s$。用 $\tau(X)=-i X\cdot\sigma/2$，有
\[
 \boxed{\begin{aligned}
 d M^\delta_s&= M^\delta_s
       \tau\left(a(u)\circ dW^\delta(s)+b(u)\circ dJ^\delta(s)\right),\\
 d Z_u^\delta(s)&=O^\delta_s(u)
       \big(a'(u)dW^\delta(s)+b'(u)dJ^\delta(s)\big).
 \end{aligned}}
 \tag{5}
\]
第一行是 Stratonovich 方程，初值为单位矩阵，第二行是 Itô 积分，初值零。第一式中 $a+\sigma b=u/(1-uc_\sigma)$。这正是先前两种快度在倒数谱参数 $u$ 处的各自系数。

给出第一行的极限细节。联合收敛同时取所有有理前缀时刻的有限维分布。按 (3) 的交替分割，整个矩阵乘积恰是原来的有限词输运，因为 [实谱输运](holonomy.md) 式 (4) 的扩展变换对易。每个长度 $l$ 的小段上，矩阵增量因子和该步两个噪声增量分别记为 $I+V_j,\Delta W_j,\Delta J_j$。这些三元组跨小段独立。令
\[
 D_j=\tau(a\Delta W_j+b\Delta J_j),\qquad
 d_0=-3(a^2+b^2)/8 .
\]
由两个独立半段的线性 Itô 方程，
$\|V_j-D_j\|_2=O(l)$，
$\mathbb E(I+V_j)=e^{l d_0}I$。
故在逐段右乘后，可在 $L^2$ 中将各因子换为 $I+D_j+l d_0 I$，总误差 $O_s(\sqrt l)$。具体地，设当前真乘积为 $A$，与近似乘积之差为 $E$，则新差为
$E(I+D_j+l d_0 I)+A(V_j-D_j-l d_0 I)$。条件平方展开，第一项系数至多 $1+Cl$，第二项平方 $O(l^2)$ 因 $A$ 酉，交叉项至多 $C(l^2+l^{3/2})\|E\|_{\rm F}$，用 $Cl\|E\|_{\rm F}^2+Cl^2$ 控制。迭代即得误差。新乘积与两组离散部分和的联合律是 (5) 第一行标准 Itô 左端点近似的联合律，因为两组噪声增量是独立标准布朗增量。该近似收敛到第一行，可由同一线性方程的逐步平方估计得到。两组部分和在原空间对各固定时刻又按 (3) 强收敛，原矩阵不随分割改变，故真实三元组也有上述联合律。矩阵是噪声的可测函数，因而 (5) 在原空间中成立。先在可数稠密参数上处理再按矩阵的参数连续性延拓。

由 [实谱输运](holonomy.md) 式 (6)，$\tau(Z_u^\delta([0,s]))$ 为 $M_s^\delta$ 关于 $u$ 的右对数导数。对 (5) 第一行求导，Stratonovich 乘积法则给第二行。转 Itô 时同一颜色的自身叉积为零。特别 $Z_u^\delta$ 是协方差系数 $a'(u)^2+b'(u)^2$ 的三维白噪声。在共同的物理空间中，$\delta\to0$ 时，
\[
 W^\delta(g)\longrightarrow W(g),\qquad
 Z_u^\delta(f)\longrightarrow W_u(f)
 \quad\text{于 }L^2 .
 \tag{6}
\]
第一式用 (3) 的点态相位收敛和范数相同，第二式先对区间测试用 $Z$ 的定义，因 $g_{-u}I(s)$ 诸段的中心快度趋零、总长度趋于 $s$，仍由同样的相位收敛和范数得到。再用协方差一致界逼近一般测试。

## 一致的时间正则性

对固定的 $u$、测试及 $|t|\le1$，有
\[
 \begin{aligned}
 \|(V(t)-I)W^\delta(g)\|_2&\le C |t|^{2/3},\\
 \|(V(t)-I) F(Z_u^\delta)\|_2+
 \|(V(t)-I) G(W^\delta)\|_2&\le C_\lambda |t|^\lambda,
                         \qquad \tfrac12<\lambda<\tfrac23 .
 \end{aligned}
 \tag{7}
\]
常数对充分小的 $\delta$ 一致。说明第一行及变换标量用到的共同估计。取两点 $y_\sigma=\delta d_\sigma$，$d_\sigma$ 有界，正权 $m_\sigma$ 上下有正界。令
\[
 P_m=\sum_\sigma m_\sigma p_{y_\sigma},\quad
 \omega_m=\delta^{-1}\sum_\sigma \sigma m_\sigma p_{y_\sigma},
 \qquad \left|\sum_\sigma \sigma m_\sigma\right|\le C\delta .
\]
则在 $|t|\le1$ 有
\[
 \mathbb E\left[|e^{it\omega_m}-1|^2\mid P_m=p\right]
       \le C' p^2 |t|^{4/3}.
 \tag{8}
\]
这里期望是 $\mathfrak m$ 的条件期望。先将权除以其总和，时间乘该总和，再将符号方向减去加权均值。扣掉的项是 $O(1) P_m$，符合 (8)。对中心化方向，$|t|\le\delta^3$ 用 [正权条件矩](entropy.md) 式 (11) 直接得 $C p^2 t^2/\delta^2$。$|t|>\delta^3$ 由 [Wold 分解](wold.md) 式 (23)、(35) 的缩放证明，取 $\delta/|t|^{1/3}$ 和缩放动量 $|t|^{2/3}p$，得到 (8)。该估计对所用移动原子一致。具体该文式 (26)–(29) 的路径区间长度可统一取固定的 $l\delta$，线性方向的余项只用方向上界，带宽也只用该上界。原子的共同中心平移不改变联合律，故各步常数直接统一。式 (8) 不要求相应一阶快度矩为一，见该文式 (35) 前的说明。

在 (8) 用 $m_\sigma=1/2,y_\sigma=c_\sigma$，按 (3) 的谱映射得到 (7) 第一行。对 $F(Z_u^\delta)$，它是 $B_u^\circ$ 作用于 $F$ 以 $Q_{g_{-u}I(s)}$ 为区间增量构成的变量。由于 $F$ 为旋转不变量，可将 $V(t)$ 穿过 $B_u$，按 [Galilei 关系](boost.md) 式 (1) 将两个快度和长度各施 $g_{-u}$。此时正中心和时间方向对应
\[
 y_\sigma=\frac{c_\sigma}{1-uc_\sigma},\qquad
 m_\sigma=\frac1{2(1-uc_\sigma)^4}.
\]
这正满足 (8) 的假定。区间增量仍是 $\iota(1-e^{isP_m})$，故对每个原始线性测试有同样的 $C |t|^{2/3}$ 界。所有单时边缘高斯或为其保测像，任意固定高阶矩一致有界。用高阶插值将 $L^2$ 提到略高于二的幂，再以均值定理及 Hölder 处理 $F,G$ 的多项式增长，即得 (7) 第二行。在 $u=0$，上述换词不需要旋转不变性。

## 一次插入与极限交换

由 (7)，$V$ 的谱测度在 $F(Z_u^\delta)$ 或 $G(W^\delta)$ 上的 $|\omega|>R$ 部分均至多 $C R^{-2\lambda}$，$R\ge1$，将平方增量在 $0\le t\le 1/R$ 上平均即可。故混合谱的一阶绝对矩在此部分至多 $C R^{1-2\lambda}$，由二进区间及 Cauchy–Schwarz 得出。另一方面，按 [物理涨落流](flow.md) 式 (1)，$V(t)\to\mathcal T_t$ 强收敛，(6) 及高斯边缘给两测试也强收敛。故零时一阶配对可通过极限。具体可先以光滑紧支截断乘 $i\omega$，按 Fourier 反演对固定时间的配对取极限，再用上述一致尾界。极限侧还有同一 (7) 界。这里没有用仅凭强连续群的强收敛即可交换导数的推断。

在每个固定 $\delta$，用 (4) 得一阶配对为
\[
 -\delta^{-1}\mathbb E
       \left[\overline{F(Z_u^\delta)}\,
                        dG_{W^\delta}(J^\delta\partial)\right].
 \tag{9}
\]
此处只要同一时刻的联合律。因此在 (5) 中把 $(W^\delta,J^\delta)$ 换为一对固定独立噪声 $(W,J)$，无需把 $J^\delta$ 在原切口逐样本取极限。由 (5) 得对于每个固定测试，按任意有限阶矩有
\[
 Z_u^\delta(f)=W_u(f)-\delta V_u(f)+O(\delta^2)
 \tag{10}
\]
在此新耦合下成立。确实 $a=u+O(\delta^2)$，$b=-\delta u^2/2+O(\delta^3)$，$a'=1+O(\delta^2)$，$b'=-\delta u+O(\delta^3)$。第一行矩阵在 $\delta=0$ 的右对数导数为
$-(u^2/2)\tau(J_u([0,s]))$，仍由乘积法则。故第二行的旋转导数向量项恰为 $-(u^2/2)J_u([0,s])\times dW_u(s)$，另一个线性项为 $-u\,dJ_u(s)$。余项由在固定有限区间内的线性矩阵方程对系数参数的二阶矩界和 Itô 积分矩界得到，也可按 [时间面积](area.md) 式 (8) 的解析方法在 $\delta$ 的小复盘上估计。

将 (10) 代入 (9)。零阶项给零，因为 $dG_W(J\partial)$ 在固定 $W$ 下均值零。一阶项给 (2)，高阶余项消失由多项式矩及 Taylor 公式得到。

## 检验与范围

取 $u=0$ 时，(2) 的消失与全迹对易子在光滑测试之间的反对称消去一致。另一方面该混合式不会在所有 $u$ 上恒为零。例如对实旋转不变量 $F,G$，
\[
 \left.\frac{d}{du}\right|_{0}
 \left.\frac d{dt}\right|_{0}
       \langle B_u F,\mathcal T_t G\rangle
   =\mathbb E\, dF_W(J)\,dG_W(J\partial)
   =-\left.\frac d{ds}\right|_{0}
       \langle F,T_s G\rangle .
\]
第一等号用 (1)。第二等号用白噪声的高斯分部积分，将 $T_s$ 作用于各测试的导数 $-g_j'$ 移到各个槽，$G$ 两个导数的收缩因 $\langle g_i,g_j'\rangle$ 反对称消失。取 $G=|W(g)|^2$，$F=W(g)\cdot W(g')$，$g$ 非零，则右端为 $2\mathbb E F^2>0$。

(2) 确定零时的一阶型。即使在旋转不变量上，目前亦未证明这组测试对时间生成元是图范数稠密的，不能将该型按有限矩阵直接作幂或指数来恢复 $\mathcal F$。

## 混合一阶型的消去公式

可以将 (2) 的高斯积分完全化为空间导数。记 $\partial_{\rm sp}G=\left.\frac d{ds}T_s G\right|_{0}$。它把 $dG_W$ 的方向取为 $-W(g_j')$。有
\[
 \boxed{\begin{aligned}
 \left.\frac d{dt}\langle B_u F,\mathcal T_t G\rangle\right|_0
       &=-u\,\langle B_u F,\partial_{\rm sp}G\rangle,\\
 \left.\frac d{dt}\langle B_u F,\mathcal T_t B_v G\rangle\right|_0
       &=-(u+v)\langle B_u F,\partial_{\rm sp} B_v G\rangle .
 \end{aligned}}
 \tag{11}
\]
第一行的假设与 (2) 相同，第二行再要求 $G$ 旋转不变。第二行由第一行和 (2) 后的 Galilei 换元即得。

为证第一行，令 $H=B_u F$，$h$ 为确定性的三维实光滑紧支函数。以 $\partial_h H$ 表示将 $dW$ 换成 $dW+\epsilon h\,dr$ 后在 $\epsilon=0$ 取导数。由布朗矩阵乘积法则，
\[
 \partial_h W_u(f)=\int_0^\infty f(r) O_r h(r)\,dr
   +u\int_0^\infty f(r)
          \left(\int_0^r O_s h(s)\,ds\right)\times dW_u(r),
 \qquad O_s=O_s(u).
 \tag{12}
\]
这里第二项的外积分为 Itô 积分，内积分有限变差。公式亦可通过将带扰动的空间矩阵右乘无扰动矩阵的逆得到，所得相对矩阵仅解带系数 $\epsilon u\tau(O_r h(r))$ 的常微分方程。所以有限阶矩下取导数合法。

令 $\mathcal R_r^a H$ 表示仅将 $r$ 之后的原始输入增量绕 $e_a$ 作共同微小转动所得的角导数，旋转的正方向为 $Y\mapsto e_a\times Y$。由空间输运对共同旋转的协变性，
\[
 \mathcal R_r^a W_u(f)=(O_r e_a)\times\int_r^\infty f(s)dW_u(s).
 \tag{13}
\]
事实上从 $r$ 重新锚定的布朗矩阵随输入作共轭转动，外侧已有的 $O_r$ 保持不动。尾部转动不改变白噪声分布，因此 $\mathcal R_r^a$ 对所用可微变量满足反对称分部积分。

将 (1) 的 $V_u$ 与 $J(g_j')$ 条件于 $W$ 收缩。对第 $a$ 分量，
\[
 \mathbb E\big[dF_{W_u}(V_u)\,J^a(g_j')\mid W\big]
  =u\,\partial_{e_a g_j'}H
       -\frac{u^2}2\int_0^\infty g_j'(r)\mathcal R_r^a H\,dr .
 \tag{14}
\]
为核验交叉项，先用 (12) 对 $u\,\partial_{e_a g_j'}$ 计算，该项系数为 $u^2$，而 (1) 的实际系数为 $u^2/2$。两者的差按 (13) 正是所减积分。条件收缩可先对步进 Itô 和使用独立的 $J$，再用平方等距和矩界取极限。

写 $G_{ja}$ 为 $G$ 关于第 $j$ 个输入第 $a$ 个坐标的导数，类似地用两个下标对写二阶导数。将 (14) 取共轭、乘 $G_{ja}$ 并求和取期望。第一个导数用高斯分部积分，
\[
 \sum_{j,a}\mathbb E\overline{\partial_{e_a g_j'}H}\,G_{ja}
   =\mathbb E\bar H\left[
        \sum_{j,a} W^a(g_j')G_{ja}
       -\sum_{j,k,a}\langle g_j',g_k\rangle G_{ja,ka}\right]
   =-\langle H,\partial_{\rm sp}G\rangle .
\]
分部积分可只沿 $W(e_a g_j')$ 的正交坐标用一维高斯平移密度，(12) 的矩界保证可微。第二项和由于两个下标交换而消失。

还需消去 (14) 中的转动项。对 $\mathcal R_r^a$ 分部积分后，只需以下恒等式，
\[
 \begin{aligned}
 \sum_{j,a}\int_0^\infty g_j'(r)\,\mathcal R_r^a G_{ja}\,dr
 &=\sum_{j,k,a,b,c} G_{ja,kb}\,\varepsilon_{bac}
          \int_0^\infty g_j(s)g_k(s)dW^c(s)=0 .
 \end{aligned}
\]
第一步用 $\int_0^s g_j'(r)\,dr=g_j(s)$，后一步由 $(j,a),(k,b)$ 的交换对称性。于是 (2) 即为 (11)。

特别在旋转不变量上写 $B_u=e^{iuK}$、$T_x=e^{ixP_{\rm sp}}$、$\mathcal T_t=e^{itH_{\rm ph}}$，记 $q(Y,Z)$ 为对 $H_{\rm ph}$ 的一次谱矩配对。它在 (7) 的极限测试上存在，(11) 给出
\[
 q(B_uF,B_vG)=-(u+v)\langle B_u F,P_{\rm sp} B_v G\rangle.
 \tag{15}
\]
即使两个底层柱函数取值不同，该式也只需要静态内积。比如当 $\varphi,\psi$ 为实轴上的光滑紧支复函数时，按 $u,v$ 作 Fourier 叠加，
\[
 q(\varphi(K)F,\psi(K)G)=
 i\langle F,(\bar\varphi\psi'-\bar\varphi'\psi)(K)P_{\rm sp}G\rangle .
 \tag{16}
\]
所需的谱绝对矩一致性可由 $B_u^{-1}\mathcal T_t B_u=T_{-2ut}\mathcal T_t$ 与 $\partial_{\rm sp}F\in L^2$ 得到，其增长至多是 $u$ 的多项式，故可用 Fourier 反演。

特别要区分 (16) 的形式导数与一个有指定定义域的自伴微分算子。未规范变换的柱函数在 $L^2$ 里已经稠密，而在它们之间 $q$ 恒为零。在 $u\ne0$ 时 (15) 可非零，因此该型在普通 $L^2$ 稠密集上的值不能直接按 $L^2$ 连续延拓。
