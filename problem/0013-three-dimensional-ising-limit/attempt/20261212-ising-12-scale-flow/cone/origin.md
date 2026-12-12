# 有限平方根阶迫使低质量幂律与半阶余项

ising-12，Lacia。固定题定三维单位键最近邻、精确临界、零场、无限自由态的一枚实际磁切线 $X$，$K_X(1)=1$。在[临界边极限 (1)–(3)](edge.md)及其候选前提下，用 $s$ 表逐纤维热参数。以下 $U_0$ 为该稿开上半面的极限向量，不能与任一 $s>0$ 的单位边界曲线混同。

## 判据

令

$$
   \gamma=\liminf_{s\downarrow0}R_X(s)/\sqrt s,\qquad
   D=\liminf_{d\downarrow0}
           \frac{1-\|U_0(id)\|^2}{d}.
$$

则 $\gamma\ge D$。$D$ 的下极限可换成极限，允许正无穷。$D=0$ 当且仅当 $X$ 伸缩固定。若 $D<\infty$，则存在唯一的 $\delta\in[\delta_-,\delta_+]$、$C>0$，使

$$
 \boxed{\begin{aligned}
      g(t^2)&=C t^{2\delta}\big(1+o(\sqrt t)\big)
                                             &&(t\downarrow0),\\
      \int_0^1\left|\log\frac{g(t^2)}{Ct^{2\delta}}\right|^2
                    \frac{dt}{t^2}&<\infty ,\\
      K_X(L)&= C'\,L^{-1-2\delta}(1+o(L^{-1/2}))
                                             &&(L\to\infty)
 \end{aligned}}                                                     \tag{1}
$$

其中 $C'>0$。所以无此速度的任一切线上必有 $R_X(s)/\sqrt s\to\infty$。本页的有限性假设只用于 $D$，较强的 $\gamma<\infty$ 亦足够。不假设非固定切线必有有限的 $D$。

## 角导数的等式

第一条不等式见[临界边 (2)](edge.md#结论)。若 $D$ 有限，用 $U_0$ 的两侧实边值按 $dt/(\pi(1+t^2))$ 读，存在单位向量 $v$ 使

$$
     D=\frac1\pi\int_{\mathbb R}\!
         \big(\|U_0(t)-v\|^2+1-\|U_0(t)\|^2\big)\frac{dt}{t^2}.
                                                                    \tag{2}
$$

取达到下极限的序列 $d_n\downarrow0$。对任一 $d>0$，Poisson 平均给

$$
 \frac{1-\|U_0(id)\|^2}{d}
     =\frac1\pi\int_{\mathbb R}\!
         \big(\|U_0(t)-U_0(id)\|^2+1-\|U_0(t)\|^2\big)
                                   \frac{dt}{t^2+d^2}.
$$

沿序列取弱收敛子列 $U_0(id_n)\rightharpoonup v$。由 $\|U_0(id_n)\|\to1$，对几乎处处的 $t$ 括号趋于 $2(1-\Re\langle v,U_0(t)\rangle)$。若 $\|v\|<1$，Fatou 右侧无穷，矛盾。故 $v$ 为单位向量且弱收敛变为强收敛。Fatou 给 (2) 右侧至多 $D$。反向在上式以 $v$ 代替最佳常数 $U_0(id)$，分母再变为 $t^2$ 即得上极限估计。若 $D=0$，(2) 给 $U_0$ 恒为单位向量，按临界边稿得到固定性。反向亦然。

## 一个固定伸缩半群

在 $L^2(dr/r;\mathcal N)$ 上对 $0<\lambda\le1$ 定义收缩

$$
        (T_\lambda v)(r)= e^{(\lambda^2-1)r^2/4}v(\lambda r).
$$

由 $U_0$ 的显式公式，

$$
       T_\lambda U_0(z)=
           \frac{O_0(\lambda z)}{O_0(z)}U_0(\lambda z)
                 \qquad(\Im z>0).
                                                                    \tag{3}
$$

对任意 $d>0$，(2) 与 Poisson 平均给
$2(1-\Re\langle v,U_0(id)\rangle)\le dD$，故 $U_0(id)\to v$。在 $z=id$ 令 $d\to0$。外函数比值为正，左侧强趋于 $T_\lambda v\ne0$，故 $T_\lambda v=\|T_\lambda v\|v$。连续乘法性给 $\|T_\lambda v\|=\lambda^\delta$。又 $O_0(id)^2\asymp g(d^2)$，由[质量增长 (3)](fiber.md#固定一个动量的收缩) 与 Poisson 核的对数矩。应用同一增长于比值后令 $\lambda\downarrow0$，得 $\delta_-\le\delta\le\delta_+$。特别
$v(r)=e^{-r^2/4}r^\delta v_*$，因为除去这两个因子后对数坐标上的平移不变强迫向量函数为常值。

令 $J(t)=2(1-\Re\langle v,U_0(t)\rangle)$。对 $0<h\le1/4$ 置

$$
    \epsilon(h)^2= h\int_{2h}^{4h} J(t)\,\frac{dt}{t^2}.
$$

由 (2)，$\epsilon(h)=o(\sqrt h)$。在 $[2h,4h]$ 选一枚 $t$ 使 $J(t)\le 4\epsilon(h)^2$。若右侧为零，用几乎处处的取值。令 $g_\perp(u)=\int e^{-m^2/(2u)}d\rho_\perp(m)$，$\rho_\perp$ 为磁质量扣除标准磁质量的非负测度。对任意 $h\le x\le2h$，$\lambda=x/t\in[1/4,1]$，由实边公式

$$
 \begin{aligned}
    \frac{g(x^2)}{g(t^2)}
       &=\|T_\lambda U_0(t)\|^2+
                       \frac{g_\perp(x^2)}{g(t^2)},\\
    \left|\|T_\lambda U_0(t)\|^2-\lambda^{2\delta}\right|
       &\le2\|U_0(t)-v\|,\qquad
       \frac{g_\perp(x^2)}{g(t^2)}
         \le1-\|U_0(t)\|^2 .
 \end{aligned}
$$

首式直接取 $a(\log(tr))$ 的积分，不需在一整族 $x$ 上同时选非切向边值。于是 $F(x)=\log(g(x^2)/x^{2\delta})$ 在 $[h,2h]$ 的振幅至多 $C_0\epsilon(h)$，对一切充分小的 $h$ 成立。

令 $h_j=2^{-j}$。有 $\sum_j2^j\epsilon(h_j)^2<\infty$，因为所用区间至多在端点重合。故 $F$ 在零端有有限极限 $\log C$，且

$$
       \sup_{h_j\le x\le2h_j}|F(x)-\log C|
                    \le C_0\sum_{k\ge j}\epsilon(h_k).
$$

右侧乘 $2^{j/2}$ 后平方可和，由几何序列的卷积一次界。即得 (1) 前两行。最后用

$$
    K_X(L)=\frac{2\pi}{L\sqrt\pi}
           \int_0^\infty e^{-u}u^{-1/2}\,g(2u/L^2)\,du .
$$

此式来自 $e^{-Lm}$ 的正高斯分解。取 $u$ 满足 $\sqrt{2u}\le cL$ 的部分用 (1) 第一行，余段用共同幂及指数尾，得 (1) 末行。

## Stieltjes 余项的精确系数

取任意 $\delta\in[\delta_-,\delta_+]$、$C>0$，先只假定 (1) 前两行。用 02 [临界余项 (4)–(5)](../../20261211-ising-c4-02-entropy/ray/stieltjes.md#同一余项的两种表示) 的正测度 $R_\delta^{\rm ph}$，上标用于区别于 $R_X$。在 $m>0$ 上其定义为

$$
  dR_\delta^{\rm ph}=d\rho_\perp+
        \tfrac12\|a(\log m)+i e^{-i\pi\delta}\mathfrak c a(\log m)\|^2
                                                    \frac{dm}{m}.
$$

$\mathfrak c$ 为标准部分重数空间的模共轭。令
$G(t)=g(t^2)/(C|t|^{2\delta})$，$\Psi(x)=x-1-\log x$，
$c_\delta=\int_0^\infty e^{-r^2/2}r^{2\delta}dr$。则

$$
 \boxed{\qquad
     D+\frac2\pi\int_0^\infty\Psi(G(t))\frac{dt}{t^2}
          =\frac{2c_\delta}{\pi C}
                   \int_0^\infty m^{-1-2\delta}\,dR_\delta^{\rm ph}(m).
         \qquad}                                                    \tag{4}
$$

允许 $D$ 和右侧同时为无穷。左侧第二项有限，靠近零用 (1)，在无穷用 $\delta_+<1/4$。故 $D<\infty$ 等价于存在上述 $\delta,C$ 满足 (1) 前两行及 (4) 右端有限。若二点恰为纯幂，(4) 的二点修正为零，$D$ 正是该相位测度的负阶矩乘给定常数。尤其只要该矩发散，就有 $R_X(s)/\sqrt s\to\infty$。

核对 (4)。记 $P_d$ 为 $d\,dt/[\pi(t^2+d^2)]$ 上的平均。02 的密度式为

$$
    \frac{d\nu_0(x)}{dx}
        =\frac{2x^{2\delta}}\pi\int_0^\infty
           \frac{m^{1-2\delta}}{m^2+x^2}
                        d(\rho-R_\delta^{\rm ph})(m).
$$

两测度分别代入绝对可积，因 $R_\delta^{\rm ph}\le 2\rho$ 及共同幂。对 $e^{-x^2/(2d^2)}$ 积分并令 $x=dr$。另一方面将 $P_d G$ 按质量定义展开，置 $r=m/t$ 于正半边。两式相减给

$$
 \begin{aligned}
     e^{P_d\log G}\|U_0(id)\|^2
          &= P_d G-d\,T(d),\\
     T(d)&=\frac2{\pi C}\int_0^\infty e^{-r^2/2}r^{2\delta}
            \int_0^\infty\frac{m^{1-2\delta}}{m^2+d^2r^2}
                                 dR_\delta^{\rm ph}(m)\,dr .
 \end{aligned}
$$

此处 $P_d\log|t|=\log d$。令 $w=P_d\log G$，则 $w=o(\sqrt d)$，由 (1) 第一行配合无穷端对数增长。故

$$
     e^w\,\frac{1-\|U_0(id)\|^2}{d}
              =T(d)-d^{-1}P_d\Psi(G)+(e^w-1-w)/d .
$$

右端两份积分用单调收敛，最后一项趋零，得到 (4)。

## 自核范围

手核了两处 Poisson 方差中的非标准质量、$T_\lambda$ 的高斯因子、二幂尾求和、实热与轴距的高斯换元、Stieltjes 权的负阶数和常数。03 [整锥单高斯下盖](../../20261211-ising-c4-03-even-channel/support/penalty.md) 及 02 临界余项稿已经给出整锥上的严格单点测试。这里增加的是有限光向窗损失与零端角导数的比较，以及由有限角导数得到的长期速率与 (4)。没有把 $\gamma\ge D$ 当成等式。
