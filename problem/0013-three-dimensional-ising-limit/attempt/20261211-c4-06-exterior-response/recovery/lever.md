# 单腿法向差乘一枚横向距离后可跨过两端

Lacia，ising-06，2026-12-12，第一版。采用[负转移的软端 (1)–(2)](soft.md)、t16w 的[共同纵坐标 (1)–(4)](../../20261211-conformal-locality/marginal/axis.md)、[单腿消去 (1)–(6)](../../20261211-conformal-locality/marginal/one.md)、[磁点型 (1)–(3)](../../20261211-conformal-locality/shellflux/point.md)和[热增益 (2)](../../20261211-conformal-locality/shellflux/gain.md)及各自的候选输入。在单条实际切线上工作。以下 $\epsilon$ 是右腿自己的热时。未先假设测试的横质心处在两点之间。

## 陈述

$2du\,dv-dy^2$，$a,b$ 为两轴的平移动量，$E=1+a+b$，$\mathcal E_s$ 为 $E^s$ 的 Hilbert 级。两点在 $u=v=0$，$I<J$ 是相隔正距的横窗，$\eta\in C_c^\infty(I\times J)$，$\Psi_\eta$ 为去真空的波。用 $a_z$ 表在 $a$ 标架只移动右点的光面平移荷。为采用 t16w 共同纵坐标稿的记号，本页取 $\chi$ 在**左窗为一**，在右窗为零，$0\le\chi\le1$。在 $b$ 标架写
$$
       L=H_\chi=bG_\chi,\qquad P=b-L,\qquad
       G_g=\mu(g(Y+x)),\qquad Y=i\partial_k.
$$
$g$ 实光滑有界且各阶导数有界，在右窗邻域为仿射 $F(X)=m X+n$。令
$$
       d_g=\frac{g(z)-g(y)}{z-y},\quad D_z g=m-d_g,\qquad
       \Delta_g=G_g-g(y)-(Y-y)d_g .
$$
按共同纵坐标定义，$y,z$ 变量的光滑系数先乘到磁窗上。若 $T_\eta$ 线性依赖 $\eta$，记
$$
                \mathcal Y_z T_\eta=Y T_\eta-T_{z\eta} .
$$
因此 $\mathcal Y_z$ 不与对磁窗的微分交换。固定 $0<c<R$，取支在 $c\le b\le R$ 且 $\xi,Y\xi\in\mathcal E_{1/2}$ 的任一测试。有 $\gamma>0$ 使
$$
 \boxed{\quad
  \left|
     \left\langle\xi,\mathcal Y_z
       \left(\frac b\epsilon\Delta_g e^{-\epsilon a_z}\Psi_\eta
                     + \Psi_{\partial_z((D_z g)\eta)}\right)
     \right\rangle
  \right|\le C \epsilon^\gamma
               \big(\|E^{1/2}\xi\|+\|E^{1/2}Y\xi\|\big).
 \quad}                                                            \tag{1}
$$
这里 $\Delta_g$ 作用在热波之后，$\partial_z$ 作用于整个括号。(1) 在对其左边的配对作任一固定次 $\epsilon\partial_\epsilon$ 后仍成立。特别可换为
$$
     \mathcal Y_z\left(b\Delta_g a_z e^{-\epsilon a_z}\Psi_\eta
                                  -\Psi_{\partial_z((D_z g)\eta)}\right).
                                                                    \tag{2}
$$
同样的估计适用于把 (1)–(2) 的 $\mathcal Y_z$ 换成 $L$。此时右侧可只留 $\|E^{1/2}\xi\|$，也可以不要求 $Y\xi$ 的图范数。两点交换时把相应的平台方向一同交换即可。

## 分离仿射主项

先取 $\eta=f(y)j(z)$，一般情形用固定横盒内光滑张量展开。依 t16w 单腿消去 (3)–(4)，将括号中的第一项与测试配对，按下式拆开，
$$
     -\langle \xi,e^{-\epsilon a_z}
                                \Psi_{\partial_z((D_z g)\eta)}\rangle
                 +\langle T_f\xi,W_\epsilon(j)\rangle ,
 \qquad
     W_\epsilon(j)=\rho(P)\frac b\epsilon
                           (G_g-F(Y))e^{-\epsilon a}\Xi_j .
                                                                    \tag{3}
$$
$T_f$ 表 $u=v=0$ 的左点磁场按 $f$ 涂抹，$\Xi_j$ 为对应的右点单磁真空波，$\rho$ 为在 $[0,R]$ 邻域恒一的光滑紧支窗。复测试按线性和槽位取共轭。这里有 $b\ge c$，所以真空项消失。原稿的 $L\ge c$ 限制在这步只用于排除真空，(3) 的移序在共同纵坐标稿 (2) 上用光面群即可，仍然合法。所依赖的两族群是 $b(G_g-g(y))$ 与 $b(Y-y)$，它们都在型意义保持左点，且与 $P$ 对易。第一槽的 $Y$ 可先光滑截断后在一阶图中取极限。对大 $b$ 的第二槽，用下文的迅降尾解除外带。

在 $\mathcal Y_z$ 的两个项中分别使用 (3)，首项合并后与 (1) 的第二项只差把热乘子换成一，按共同纵坐标稿 (3) 有正幂。$L$ 的情形用 $L$ 在固定 $b$ 带上的半阶图上盖即可。因而只须处理末项。为免除以 $b$，在 (1) 先证明 $b\mathcal Y_z$ 的版本，最后对输入用 $b^{-1}\xi$。

## 严格小的输出荷

下文写 $b'$ 表 $T_f$ 后的纵向动量，$b$ 表输入。重用单腿消去稿 (5)–(6)，有
$$
 \begin{gathered}
      \|W_\epsilon\|=O(1),\qquad
      \|E^{-s} W_\epsilon\|\le C_{s,\gamma}\epsilon^\gamma,\qquad
                 0<s<1/4,\quad
                 0<\gamma<\min\{s,(3-4\beta)/10\} .
 \end{gathered}                                                       \tag{4}
$$
确实在 $b'$ 有界的部分，令 $\tau=\epsilon/(2b')$，纤维的横向一次及二次范数均由
$$
         C\begin{cases}
              \tau^{\eta_0},&\tau\le1,\\
              \tau^{-1/2-\delta_-/2},&\tau\ge1
           \end{cases},
 \qquad 0<\eta_0<(3-4\beta)/10,\quad \delta_-=\alpha-1/2>0
$$
控制。第一行取 $\eta_0>\gamma$，按 $db'/b'$ 积分，负阶时另用该稿的 $b'^{\,s}$ 增益。在充分大的 $b'$ 上，$P$ 被截住，$L\gtrsim b'$，直接用该稿 (5) 首行，带任意固定 $b'$ 幂及任意 $\mathcal E_\sigma,\sigma<1/2$ 图均为任意幂小。

在固定 $b'$ 有界带上还用两条粗界。取 $\delta=\beta-1/2<1/4$，$h=\sqrt\epsilon$，令 $q$ 为零附近恒一、支在 $[-2,2]$ 的光滑窗。写 $W^0=q(L/h) W_\epsilon$。则
$$
 \begin{aligned}
        \|E^{1/2} W_\epsilon\|+\|E^{1/2}W^0\|
                    &\le C\epsilon^{-3/2-\delta/2},\\
        \|E^\sigma(W_\epsilon-W^0)\|&\le C_{N,\sigma}\epsilon^N
                     \qquad(0\le\sigma<1/2,\ N>0).
 \end{aligned}                                                       \tag{5}
$$
第一行只在此固定带使用。对 $\tau\le1$，右点裸热波普通范数至多 $C\tau^{-\delta/2}$。半阶图在 $b'$ 纤维再付 $C(1+\epsilon^{-1/2}+b'^{-1/2})$，因为只多一个 $M$ 或横向导数除以 $\sqrt{b'}$。乘 $Y$ 时用热核的一次矩，右窗固定。再乘 $1/(2\tau)$，从 $b'\ge\epsilon/2$ 积到固定上端，得所示幂。在 $\tau\ge1$，允许横向乘一次 $Y$，相应质量一阶、横导一次及零阶之和由 $C(1+\sqrt\tau)\tau^{-\delta_-/2}$ 控制；乘 $1/(2\tau\sqrt{b'})$ 仍可按 $db'/b'$ 积平方。这里 $G_g,\rho(P)$ 用点型和群图界。再乘 $q(L/h)$ 用群的 Fourier 积分，多付的图项是 $C h^{-1}\|W_\epsilon\|$，由 (4) 足够。

第二行先作普通范数。$L\gtrsim h$ 强制 $b'\gtrsim h$，故 $\tau\lesssim\sqrt\epsilon$。在右窗小邻域内 $G_\chi\le C\Lambda^2$，于是 $\Lambda\gtrsim\sqrt{h/b'}$，是参考热长度 $\sqrt\tau$ 的至少 $c\sqrt{h/\epsilon}$ 倍。用单磁余弦支撑和 Gaussian 尾，得到任意幂小量。右窗邻域外用横向 Gaussian 尾。由第一行插值得 (5)。同理 $W_\epsilon-W^0$ 在全轴带任意固定 $b'$ 幂仍保有第二行估计，因大端已用单腿消去稿的首行。实际上 $W^0$ 本身支在 $b'$ 固定有界带，因为 $P$ 及 $L$ 同时有上界。

取 $s_+=1/7$，有 $\delta/2<s_+<1/2$。由 (4)–(5) 插值，
$$
    \|E^{s_+} W^0\|\le C \epsilon^{-(3+\delta)s_+},\qquad
    \|E^{s_+} L W^0\|\le C h\,\epsilon^{-(3+\delta)s_+}.              \tag{6}
$$
第二式把 $xq(x)$ 用作同一类光滑窗，再乘回 $h$。特别 $1/2-(3+\delta)s_+>0$。以上诸式对固定阶 $\epsilon\partial_\epsilon$ 仍有效。可先对 $W_\epsilon$ 求导，裸波增加的 $(\epsilon a)^j$ 是 Gaussian 及其固定次尺度导数，单腿消去稿的热增益与尾仍适用；之后照用同一高度 $h$ 分开两段。对共同纵坐标稿 (3) 的差也有此结论，在 $a$ 标架对 $(\epsilon a_z)^j e^{-\epsilon a_z}$ 用该稿 $\mathcal B_r$ 中的相同乘子和差估计即可。


## 分开两个转移方向

对 $T_f$ 用[软端稿](soft.md)的记号 $T_f[m]$，频率 $p=b'-b$。在两个 $b$ 带都有上界时，任意实 $p$ 窗若在所需段有 Fourier 逆变换一次可积的延拓，则
$$
       |\langle T_f[m]\xi,w\rangle|
           \le C\|\check m\|_1\|E^{1/2}\xi\|\,\|E^{s_+}w\| .        \tag{7}
$$
确实先对恒一窗用负转移稿 (8)，因 $s_+>\delta/2$ 且 $s_++1/2>\beta/2$。再用 $b$ 群共轭时图范数不变。若第二槽无上界但有任意 $b'$ 幂的迅降，逐带的多项式费用由同稿 (7)–(8) 支付。这说明凡出现 $W_\epsilon-W^0$ 均可用任意幂小量代替，包括乘一次 $b'$ 或 $L$。

主张
$$
      |\langle T_f[p]\xi,W^0\rangle|
                      \le C\epsilon^\gamma \|E^{1/2}\xi\| .          \tag{8}
$$
对负半轴，取 $0<s_-<\min(\sigma_*,(1-\beta)/2)$，$\sigma_*$ 见软端稿。由该稿 (2) 及 (4)–(5)，以 $T_f[(-p)_+]$ 与 $W^0$ 配对即得正幂。正半轴中，只需保留 $p\le3h$。这是因为 $P=b-L$ 的群在左窗磁点上作用恒等，而 $W^0$ 限在 $L\le2h$，输入有 $L\ge0$。严格地，在 $p>3h$ 的光滑紧支频窗上，用 $b,b'$ 的光滑谱分割使每对小盒间隔大于 $5h/2$。于是输出的 $P$ 在输入 $P$ 谱上方有正余量，取光滑紧支分隔窗按 $P$ 的图作用在两槽间相移，配对为零。若频窗含 $p=0$ 的折点，先把只需舍去的远段用光滑窗截出，始终不作锐的 $L$ 投影。故可将 $p_+$ 换成 $p_+\omega_0(p/h)$，$\omega_0$ 是在 $[-3,3]$ 上恒一的光滑紧窗。其 Fourier 逆变换一次范数至多 $C h$，由单位窗的分段二次分部及缩放即得。用 (6)–(7) 得 (8)，可取的正幂小于
$$
          \min\{s_-,(3-4\beta)/10,\ 1/2-(3+\delta)s_+\}.
$$

## 两种输入权

先用 $L$。$P$ 在左磁点上不动，故
$$
       \langle T_f L\xi,W_\epsilon\rangle
             = \langle T_f\xi,L W_\epsilon\rangle
                       -\langle T_f[p]\xi,W_\epsilon\rangle .
$$
等式先在两个有限 $b$ 带按点型的群配对微分，后去带。右边第一项由 (6)–(7)，第二项由 (8) 均有严格正幂。

对距离权，固定左点 $y$ 时 $b(Y-y)$ 的群也固定该点。故把 $b(Y-z)$ 移到第二槽得到 $b'(Y-z)+(b-b')(y-z)$。具体地，(3) 末项在 $b\mathcal Y_z$ 下变成
$$
 \begin{split}
     &\left\langle T_f\xi,\,
                 b'Y W_\epsilon(j)-b' W_\epsilon(zj)\right\rangle\\
     &\qquad -\langle T_{yf}[p]\xi,W_\epsilon(j)\rangle
                      +\langle T_f[p]\xi,W_\epsilon(zj)\rangle .
 \end{split}
$$
使用该移序时 $bY$ 在两槽上可由实零旋转作差商。一边由 $Y\xi\in\mathcal E_{1/2}$，另一边先保留固定 $b'$ 带，右窗热核的任意固定横向矩足够，随后以下式去带。后两项已有 (8)。第一项的第二槽恰为
$$
                b'Y W_\epsilon(j)-b'W_\epsilon(zj)
                             =-\epsilon W_\epsilon(j').
$$
因为 $b'(Y-z)$ 乘横向热核等于 $\epsilon\partial_z$ 作用该核，$G_g-F(Y),\rho(P)$ 都不依赖磁窗内的 $z$。分部后用 (6)–(7) 即得所需严格正幂。有限张量和及光滑张量展开保持全部估计。对 (1) 的第一项按 $-(1+\epsilon\partial_\epsilon)$ 微分，得到 (2) 所列的组合和相同上盖。

**范围。** (1) 对输入没有要求正的左端荷下限，因而可以跨过纵向零转移。若去掉横向距离或 $L$，被移到左磁点的 $p$ 因子也随之消失，此处的正负两段估计便都不够。另一个问题是把右腿单独的热时换成两枚腿共同的热时，须另控混合差。本页不作这个替换。

## 版本

在核对时，t16w 共同纵坐标、单腿、磁点型及热增益的 Git blob 依次为 `106c8f760619`、`828f76573180`、`848ace860b8c`、`182c13320461`。本目录[软端稿](soft.md)第一版。
