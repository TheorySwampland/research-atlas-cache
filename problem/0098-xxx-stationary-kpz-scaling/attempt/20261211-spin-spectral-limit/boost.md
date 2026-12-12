# 旋转不变量上的 Galilei 关系

端名 `atlas-98`，Lacia，2026-12-11。新纸面推导，待独立复核。输入为 [双向重构](wiener.md) 和 [物理涨落流](flow.md)。在旋转不变量的 Hilbert 空间上，固定空间锚点的布朗规范变换与物理时间有一个精确的 Galilei 关系。它允许用静态变换的正则性控制动力学矩阵元。向量上还会有共同的随机转动，以下只在该转动确实消去时使用关系。

## 结论

三维标准白噪声 $W$ 取在整条实轴上。令 $\mathscr L$ 是概率 $L^2$ 中对所有共同 $SO(3)$ 旋转不变的闭子空间。所有删点 $D_z$、实快度位移 $D_x(s)$、空间平移 $T_s=D_0(s)$ 及物理群 $\mathcal T_t$ 都保持它。这由 [双向重构](wiener.md) 的有理矩阵公式在 $SU(2)$ 共轭下的协变性和强极限给出。

在 $\mathscr L$ 上存在与 $T_s$ 对易的强连续酉群 $B_u$，满足
\[
 \boxed{\begin{aligned}
 B_u D_z B_{-u}&=D_{g_u(z)},\qquad g_u(w)=w/(1+uw),\quad z\in\mathbb H,\\
 B_u D_x(s) B_{-u}&=D_{g_u(x)}\big(s/(1+ux)^4\big)
                  \qquad(1+ux\ne0),\\
 B_u\mathcal T_t B_{-u}&=T_{2ut}\mathcal T_t .
 \end{aligned}}
 \tag{1}
\]
三个等式都取在旋转不变量上。$u,x,s,t$ 实数。$B_u$ 在仅使用正半线的旋转不变量上按以下方式计算。将每个 $W(f)$ 换成
\[
 \boxed{\begin{aligned}
 W_u(f)&=\int_0^\infty f(s)\operatorname{Ad} M_s(u)\,dW(s),\\
 dM_s(u)&=M_s(u)\sum_{a=1}^3 u\, T_a^{\rm spin}\circ dW^a(s),
 \qquad T_a^{\rm spin}=-i\sigma^a/2,\quad M_0=I_2 .
 \end{aligned}}
 \tag{2}
\]
第一式是 Itô 积分。$\operatorname{Ad}$ 表示经 $T_a^{\rm spin}$ 基的三维表示。这里 $W(f)$ 表示三个分量组成的列，取复 $f$ 时为复线性。

## 单侧的几何作用

在 [射影切口](projective.md) 上令 $B_u$ 先表示 $[v_w]\mapsto[v_{g_u(w)}]$ 的拉回，暂时允许作用在向量上。它保测、保旋转型、有群律，由方向的 $L^2$ 连续性及柱函数稠密性得强连续。对单个删点，(1) 第一式在单侧旋转不变量上由
\[
 B_u G_{z,\alpha n_z}(w)=
 G_{g_u(z),\alpha' n_{g_u(z)}}(g_u(w))
 \, G_{g_u(z),\alpha' n_{g_u(z)}}(g_u(\infty))^{-1},
 \qquad \alpha'=\operatorname{Im}g_u(z)
 \tag{3}
\]
得到。这是 [边长比](dilation.md) 式 (2) 的一般实 Möbius 版本。直接看有理矩阵的左核、极点、实轴酉性和在无穷远的归一也可核验。使用 [删点](wiener.md) 式 (1)，$B_u D_z$ 与 $D_{g_u(z)} B_u$ 在射影坐标上的像只差同一个酉矩阵的左作用，因为 $g_u(\infty)$ 在实轴或为无穷远。故对连续且逐点旋转不变的柱函数两边一致。用 Haar 平均投影，把普通柱函数的稠密性传给这种柱函数，即得全部单侧旋转不变量上的等式。此处没有将随机旋转代入一个仅对每个固定旋转几乎处处成立的等式。

## 实快度位移

先记录 [双向重构](wiener.md) 式 (4) 的一个连续性细节。若 $x_j\to x$ 为实快度，$s_j\to s\ge0$，则
\[
 1-e^{is_jp_{x_j}}\longrightarrow 1-e^{isp_x}
       \quad\text{于 }L^2(\mathfrak m).
 \tag{4}
\]
由 [轨道导数](path.md) 的连续版本，逐点收敛且二阶范数平方为 $s_j\to s$。有界性和在有限测度上支撑的测试先给弱收敛，再用范数。这也证明当 $\xi_j\downarrow0$、$m_j$ 为非负整数、$(4\xi_j^2/3)m_j\to s$ 时
\[
 D_{x_j+i\xi_j}^{m_j}\longrightarrow D_x(s)
 \quad\text{强收敛}.
 \tag{5}
\]
事实上 [快度谱](rapidity-process.md) 式 (14) 对有界的位移和任意中心快度一致，因为该谱有共同平移对称。用该式及 (4) 先在 $n_w$ 上，再在柱函数上取极限，见 [双向重构](wiener.md) 式 (3)–(4)。

给定 $1+ux\ne0$，有
\[
 \operatorname{Re} g_u(x+i\xi)\to g_u(x),\qquad
 \operatorname{Im} g_u(x+i\xi)=\xi/|1+u(x+i\xi)|^2 .
\]
取 $m=\operatorname{round}(s/(4\xi^2/3))$，$s\ge0$，在 (1) 第一行的 $m$ 次幂中使用 (5)，就得单侧上的第二行。特别 $B_u$ 在单侧旋转不变量上与正向 $T_s$ 对易。

## 确认布朗规范

在单侧取半径 $\xi$、极点 $i\xi$ 的 $m$ 个有序槽，$4m\xi^2/3\to s$。将 $G_I$ 除去标量行列式平方根，并写成 $v=1/w$ 的函数，在 $v=0$ 归一为恒等。其对 $v$ 的导数在零处恰是 $\sum T_a^{\rm spin} Q_I^a$，每个槽给出 $\sum 2\xi n^a T_a^{\rm spin}$。对整个乘积用 (3) 的列表版本，取同样的右对数导数。相异点的等式由左核唯一性得到，重复点先分离，再由删点的强连续性逐槽合流。由于 $1/g_u(w)=v+u$，得到 $B_u Q_I$ 的矩阵形式恰等于**变换后**列表的归一化矩阵关于倒数谱变量在 $u$ 处的右对数导数。标量平方根至多有不影响导数的分支符号。

变换后列表的标签全为 $g_u(i\xi)$，位移仍趋于 $s$。由 (4)–(5) 和 [双向重构](wiener.md) 式 (6) 前的联合收敛证明，它的乘积在同一 $W$ 上依概率趋于 (2) 的 $M_s$，在固定倒数变量的紧集上可取导数。详言之，每个新因子的矩阵系数把 $v$ 换成 $v/(1-v\operatorname{Re}g_u(i\xi))$，在固定紧集上一致趋于 $v$，槽长用 $4(\operatorname{Im}g_u(i\xi))^2/3$。故 [布朗环](loop.md) 中矩阵和前缀端点的联合弱极限以及稍大紧集上的矩界逐字适用。前缀端点和已由 (4) 及 [快度谱](rapidity-process.md) 式 (14) 在同一概率空间上收敛，故联合极限由所给 $W$ 决定，Cauchy 估计可用于导数。

由 [边长比](dilation.md) 式 (3)，$\partial_u M_s(u)M_s(u)^{-1}$ 恰为 (2) 取 $f=\mathbf1_{[0,s]}$ 的矩阵形式。这给单侧上的 $B_u W(f)=W_u(f)$。由等距和 Itô 等距推至所有 $f\in L^2(0,\infty)$。所以对单侧旋转不变量可以直接用 (2)。

## 双侧与物理时间

先在各半线 $[-L,\infty)$ 的旋转不变量上定义 $B_u$ 为 $T_{-L} B_u T_L$，右端用单侧的 $B_u$。这些定义相容，因为它在旋转不变量上与正向空间平移对易。各半线旋转不变量的并在 $\mathscr L$ 中稠密，由柱函数逼近再用旋转平均即得。故有整个 $\mathscr L$ 上的强连续酉群，且与全部空间平移对易。各删点和非负实快度位移也按半线延拓，故 (1) 的前两行随之成立。负位移用双侧逆。此处半线的锚点变化只在旋转不变量上作了相容延拓。

现在对 [涨落流](flow.md) 式 (1) 的近似用 (1) 第二行。所得位移乘积在 [双向重构](wiener.md) 式 (11)–(13) 的谱向量上由下列相位表示
\[
 \exp\left(\frac{it}{2h}
  \left[(1-uh/2)^{-4}p_{g_u(-h/2)}
       -(1+uh/2)^{-4}p_{g_u(h/2)}\right]\right).
 \tag{6}
\]
由 $p'_0=-2\Omega$，它几乎处处趋于 $\exp(it(\Omega+2u p_0))$。因此变换后的位移乘积在**全部**双侧 $L^2$ 上强收敛到 $T_{2ut}\mathcal T_t$，先在区间增量上再用保测柱函数判据。在 $\mathscr L$ 上则由 (1) 第二行及强收敛必也趋于 $B_u\mathcal T_t B_{-u}$。这就证明第三行。并没有在整个向量空间上使用 (1) 第二行。

## 谱的剪切

在 $\mathscr L$ 上写 $B_u=e^{iuK}$、$T_s=e^{isP}$。它们有联合谱。由 (1) 的第三行，
\[
 \boxed{\displaystyle
 \mathcal T_t^{-1}\, f(K,P)\,\mathcal T_t=f(K+2tP,P)}
 \tag{7}
\]
对任意有界 Borel 函数成立，先验证指数再由谱唯一性得到。特别地，若 $F,G$ 的联合谱支撑都落在
\[
 \{(\lambda,p):|\lambda|\le k/3,\ |p-k|\le k/3\},\qquad k>0,
 \tag{8}
\]
则 $\langle F,\mathcal T_1 G\rangle=0$，因为剪切后的矩形与原矩形不交。这个等式仅适用于旋转不变量。用于物理自旋两点函数的步骤见 [频域衰减](decay.md)。
