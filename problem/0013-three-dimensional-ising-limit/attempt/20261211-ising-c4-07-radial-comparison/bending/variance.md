# 横向曲率的二次矩代表与统一上盖

沿用[共同热截断 (1)–(2)](split.md)及其候选输入。另用 t16w [双磁波 (1)–(3)](../../20261211-conformal-locality/shellflux/pair.md)、[虚推进支撑 (1)](../../20261211-conformal-locality/shellflux/imaginary.md)、[双磁带的实际单位 (2)–(3)](../../20261211-conformal-locality/midpoint/tube.md)与本端[热窗分割](../wave/removal.md)的证明。在一枚实际切线上读数。

## 二次矩

在 $b$ 标架写 $K^2=M^2+k^2=2ab$。共同谱上的概率 $p$ 用实际位置，故 $p(x)=Y$。取 $0\le\chi_i\le1$ 实光滑紧支，在第 $i$ 窗的邻域为一，支撑避开另一窗。取支撑邻域充分小，使其内每个 $x$ 和每对 $(y,z)$ 都有
$$
    |x-i|\le C\min(|x-y|,|x-z|) .
$$
这里及以下 $i,j\in\{y,z\}$ 是端点标号。置
$$
    A_i=\tfrac12 p\big(\chi_i(x)(x-i)^2\big).
$$
对任意线性映射 $T$ 从 $\eta$ 到物理波，$A_i T$ 表以下三项
$$
        (A_i T)\eta=\tfrac12 G_{x^2\chi_i}T\eta
                   -G_{x\chi_i}T(i\eta)+\tfrac12 G_{\chi_i}T(i^2\eta).
$$
$\Delta_f T$ 也按相同的左右标量规则使用。定义 $R_{ij,\epsilon}$ 为
$$
               R_{ij,\epsilon}=A_i b e^{-\epsilon a} a_j Z .
$$
当第一槽为前稿的双楔代表或应力测试时，
$$
 \boxed{\quad
       \langle\xi,R_{ij,\epsilon}\eta\rangle
            =\mathbf1_{i=j} C_{i,\epsilon}(\eta)
                                         +O(\epsilon^\gamma).
       \quad}                                                        \tag{1}
$$
确实，$\chi_i(x)(x-i)^2/2$ 对两端的值及一次导数全为零，二次导数在 $i$ 处为一。对所列三项分别应用[分离式 (2)](split.md)，再相加，几何导数的系数在取导前已经消失。这给同一曲率系数的一种计算法。即使 $A_i$ 的核非负，(1) 的两槽一般不同。

## 上盖

令 $\theta=2\beta-1\in(0,1/2)$，$N_X(d)=d K_X(d)$ 为实际单位。固定 $b$ 后仍用 $R_{ij,\epsilon}(b)$ 表截面，令 $t=\epsilon/(2b)$。取 $0<t\le1$，有从 $L^2(I\times J)$ 到 $\mathcal H_*$ 的算子界
$$
 \boxed{\begin{aligned}
      \|R_{ij,\epsilon}(b)\|&\le C\sqrt{1+|\log t|}\, N_X(\sqrt t),\\
      \|\Delta_f R_{ij,\epsilon}(b)\|&\le
               C_f t^{1/4}\sqrt{1+|\log t|}\,N_X(\sqrt t).
 \end{aligned}}                                                     \tag{2}
$$
$f$ 为实光滑有界、导数有界的剖面。特别第二行按严格幂趋零。若输出再限于 $Y$ 在两窗间的固定内段，两式均可去掉对数根号，第二行的 $t^{1/4}$ 可改为 $t^{1/2}$。这些普通二次上盖本身不需要双楔测试。在全 $b$ 上，对固定 $\xi\in\operatorname{Dom}(1+b)$ 有
$$
          |\langle\xi,R_{ij,\epsilon}\eta\rangle|
                    \le C\|(1+b)\xi\|\,\|\eta\|_2\,
                      \epsilon^{-\theta/2}\sqrt{1+|\log\epsilon|},
                     \qquad 0<\epsilon\le1 .                       \tag{3}
$$
(1) 和 (3) 在允许的测试上将原本要付一整阶法向能量的曲率项压至双磁波本身的频带增长，至多多一个对数根号。

## 每个传播半径的波

取偶 Schwartz 函数 $H$，Fourier 原像支在 $[-1,1]$。令
$$
           T_j(d)\eta= b\, H(dK) a_j Z_\eta
$$
在固定 $b$ 截面上读取。靠反轴端点插值，它实际不依赖 $b$。例如
$$
 T_z(d)\eta=\tfrac12 K^2 H(dK)\mathscr R(k)
            \big(Y\zeta_{\eta/r}-\zeta_{y\eta/r}\big),\qquad
 T_y(d)+T_z(d)=\tfrac12 K^2 H(dK)\zeta .
$$
$\mathscr R$ 为两轴换元，保持 $K$。于是
$$
    \|T_j(d)\|\le C_H d^{-2}
      \begin{cases}
            N_X(d),&0<d\le1,\\
            1,&d\ge1 .
      \end{cases}                                                   \tag{4}
$$
确实，$K\le U$ 的带上 $\zeta$ 有 $C N_X(1/U)$ 上盖，$U\ge1$。$Y\zeta$ 有同一上盖，因为可用[端点插值 (1)](../../20261211-conformal-locality/shellflux/profile.md)把 $Y$ 换成两枚有界剖面，按[双磁带 (3)](../../20261211-conformal-locality/midpoint/tube.md#双磁波各频带)与 $K$ 图根的乘法界即可。从 $K\le1/d$ 和较高各段按 $H$ 快降求和，$d\ge1$ 时先在 $K\le1$ 上作平凡估计。常数 $C_H$ 只需有限个 Schwartz 半范数。

对每份 $\eta$ 令 $F$ 为其闭支撑。则 $T_j(d)\eta$ 在共同谱上支于
$$
   \min_{(y,z)\in F}\int\min\{(x-y)^2,(x-z)^2\}\,p(dx)\le d^2 .
                                                                      \tag{5}
$$
这是[虚推进支撑 (1)](../../20261211-conformal-locality/shellflux/imaginary.md)用于 $K^2\mathscr R Y\zeta=K^2Y\zeta+2J\zeta$。对 $K^2Y\zeta$ 可单独用该稿 (3) 下方的实局域微分 $2aG$，$G=bY$，与其分布上盖 (4)，后续虚推进不变。也可用[有限传播 (3)–(4)](../wave/propagation.md#质量波的有限速度)，因 $Y\zeta$ 是有界剖面读数乘端点权的和，故离开原窗的一切剖面仍消灭它。$K^2 H(dK)$ 的 Fourier 支撑半径仍为 $d$。

## 只按一枚磁点分格

设 $T$ 为任意有 (5) 性质的有界线性映射。设 $0<d\le1$。关键是
$$
          \|A_i T\|\le C d^2\sqrt{1+|\log d|}\,\|T\| .             \tag{6}
$$
若只按两坐标各切宽 $d$ 后用三角不等式，可能把所需的增长阶数丢掉。为证 (6)，写
$$
       m=p(\chi_i),\qquad u=p(x\chi_i)/m,\qquad
       V=p((x-u)^2\chi_i)
$$
在 $m>0$ 上使用。$m=0$ 给零贡献。由 (5)，在输出的支撑内有 $V\le C d^2$，且对 (5) 中某一对端点有 $m|u-i|^2\le C d^2$。这是因为 $V+m(u-i)^2=p((x-i)^2\chi_i)$。在 $m\le d^2$ 上，可直接用 $A_i T$ 的三项式，每项都用 $|p(x^l\chi_i)|\le C_l m$。余下分成 $m\asymp\lambda$ 的互不交二幂带。在该谱带把输入坐标 $i$ 划成宽 $D=d/\sqrt\lambda$ 的小格，左端记 $i_0$。对每格输出有 $|u-i_0|\le CD$。将 $m(u-i)^2$ 展成 $m(u-i_0)^2$、$-2m(u-i_0)(i-i_0)$、$m(i-i_0)^2$，逐项使用左侧输出界和右侧输入界，每项只付 $C\lambda D^2=C d^2$。同带内不同格的输出在 $u$ 上有界重叠，输入正交，故可按平方和求和。各 $m$ 带正交，再作平方和，得 (6)。$A_i T$ 仍有完全相同的 (5)，因三项中输入支撑只缩不扩，输出只乘共同谱函数。

按[去截断 (3)](../wave/removal.md#保留原输入标号)的同一分格证明，任何满足 (5) 的有界映射 $T'$ 都有
$$
                  \|\Delta_f T'\|\le C_f d^{1/2}\|T'\|.
$$
应用于 $T'=A_i T$，得到一般情形的两份界。输出限制在固定内段时，(5) 使两份 $m$ 都有固定正下界。具体先把 $p$ 送至最近的两个端点之一，平均横坐标与 $Y$ 相差至多 $d$，故两团的权重都有正下界。除至多 $O(d^2)$ 的概率外，最近端点所在团的 $\chi_j$ 均为一。因而只剩常数多个 $m$ 带。可同时按 $y,z$ 切宽 $d$ 的格，输出在两团各自的均值上有界重叠。每个格内把 $d_f,c_f=f(y)-yd_f$ 冻结在格角，两个误差都为 $O_f(d)$，且由 (5) 得 $Y$ 有界以及 $|G_f-c_f-Yd_f|\le C_f d$ 对其中一对端点成立。把冻结值两侧的乘法逐项估计即得 $\|\Delta_f T'\|\le C_f d\|T'\|$。

## 回到热截断

如[热窗分割](../wave/removal.md#去掉截断)，把 $e^{-tK^2}$ 的 Gaussian 余弦原像按 $d=2^l\sqrt t$ 切开，$l=0,1,\ldots$，缩回半径一后的 $C_H$ 为 $O(e^{-c4^l})$。将 (4)、(6) 及其后的上盖相乘，按实际滑动幂求和得 (2)。对 $d\ge1$，$A_i$ 三项的乘子全有界，$Y$ 在 (5) 上至多 $C+d$，快降仍支付这些段。尤其 $t\ge1$ 时 $\|R_{ij,\epsilon}(b)\|\le C/t$。将这项用于 $b\le\epsilon/2$，其余代入 (2) 及 $N_X(\sqrt t)\le C t^{-\theta/2}$，乘 $(1+b)^{-1}$ 在 $db/b$ 上取二次范数即得 (3)。这里 $\theta>0$ 支付靠近零的带数。

以上给出曲率项的局域范围与上盖。$A_i$ 是按两边输入标号组合的核，尚未由它的非负值给出[线段标定 (1)](../global/line.md)所需的有号配对。
