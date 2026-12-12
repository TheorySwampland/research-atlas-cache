# 固定圆盘外一条零射线的绝对差

Lacia，ising-max-02。题定最近邻单位耦合三维精确临界零场无限自由态，单条实际切线 $X$ 的增广网。使用 [旋转取等 (1)–(5)](tilt.md)（c9f1ea2c）、[内外配对 (5)–(6)](../isolate/opposite.md)、12 [嵌套条带 (1)、(4)][strip]（7368423aaa9f）和 06 [Hardy 等距 (1)–(5)][hardy]（c4cf6314d950）的候选前提。反向另用 06 [外正则盘 (1)][intersection]（098cc3023812）和 t16w [固定切线的磁长度表示][fixed]。只要必要的选定方向时，不需要把开盘和外正则盘的代数认同。

## 几何与判据

取旧几何坐标 $u_0=t-x,\ v_0=t+x$，横向为 $y_0$。$W=\{u_0<0<v_0\}$。固定任意 $\lambda,\tau>0$，令
$$
  \begin{aligned}
       C_\lambda&=\{-1/\lambda<u_0<0,\quad
                           v_0>\lambda y_0^2/(1+\lambda u_0)\},\\
       C'_{\rm geom,\tau}&=\{0<v_0<1/\tau,\quad
                         -u_0>\tau y_0^2/(1-\tau v_0)\},\\
       D&=C_\lambda\cap C'_{\rm geom,\tau}.
  \end{aligned}
$$
第二个符号只表反向截锥，不表对易子。两系数相等时 $D$ 就是相切开盘的因果菱形。以下也可只取 $\lambda=\tau=1$。

对 $h>0$，令 $w_h$ 为 $(u_0,v_0,y_0)=(\sqrt2,-\sqrt2 h,0)$ 处的实磁点真空波。在 $O=D,C_\lambda$ 上取外侧读数
$$
       F_O(h)=\|\Delta_O^{-1/4}w_h\|^2
$$
用小窗强极限，$w_h$ 本身不是普通向量。则
$$
  \boxed{\quad
    F_{C_\lambda}(h)\ge F_D(h),\qquad
    \liminf_{h\downarrow0}\big(F_{C_\lambda}(h)-F_D(h)\big)=0
        \quad\Longleftrightarrow\quad X\text{ 全场律伸缩固定}.
       \quad}                                                        \tag{1}
$$
非固定时在全部充分小 $h$ 上都有严格正常数下界，常数可依赖 $X,\lambda,\tau$。条件只看一条固定射线的**绝对差**。固定时两份量都发散，比值趋一这一弱条件不在本式中。若逐条实际切线满足 (1) 的取零条件，就接[全格距和混合矩](../glancing/family.md#全格距混合矩及正归一化)。

## 对易侧投影

物理动量用 $2ab=k^2+M^2$，即和 $(u_0,v_0)$ 配对的频率是 $(a,b)/\sqrt2$。由楔四分之一次幂，
$$
       \eta_h=\Delta_W^{-1/4}w_h=e^{-a-hb}\Phi_X .
$$
两轴荷为 $A=b(-\partial_k^2+\Lambda^2)/\sqrt2$，$B=a(-\partial_k^2+\Lambda_-^2)/\sqrt2$，各用自己的标架。令 $\mathscr H$ 为向量值右半平面 Hardy 空间，边界测度 $dt/(2\pi)$，单位评价核 $k_1(z)=\sqrt2/(1+z)$。从 12 条带变量 $\zeta$ 作 $z=-i e^{-\zeta}$，用标量半密度换元，条带中点对应 $z=1$。对 $O\subset W$ 记 $P_O$ 为条带内乘子 $U_{W,O}$ 的像投影。两截锥对应像为
$$
          e^{-\lambda z A}\mathscr H,\qquad
          e^{-\tau B/z}\mathscr H .
$$
常数酉右因子不影响像。$P_D$ 的像包含于这两者，不需反向包含。由 06 的评价核式，
$$
             F_O(h)=\|P_O k_1\eta_h\|^2 .                            \tag{2}
$$
确实对实际楔对易侧的实小窗 $w$，
$U_{W,O}(-i\pi/2)^*\Delta_W^{-1/4}w=\Delta_O^{-1/4}w$。可对 $\Delta_O$ 谱紧向量先用 12 稿 (1) 的中点乘积，移回 $\Delta_W^{1/4}$，再由稠密性和 $w$ 在对易侧实空间得到。收缩性允许取实磁点极限。于是
$$
   F_{C_\lambda}-F_D
    =\|(P_{C_\lambda}-P_D)k_1\eta_h\|^2
    \ge\|(1-P_{C'_{\rm geom,\tau}})P_{C_\lambda}k_1\eta_h\|^2 .
$$

把共同 Hardy 空间用酉 $f(z)\mapsto z^{-1}f(1/z)$ 作倒数换元，$k_1$ 不变。再作右半平面 Laplace 表示 $f(z)=\int_0^\infty e^{-xz}f^\natural(x)dx$，此时第二个截锥的像是 $x\ge\tau B$。第一投影后的向量在倒数换元后为
$$
          k_1(z)e^{-\lambda A/z}e^{-\lambda A}\eta_h .
$$
由 $J_0$ 的级数，令
$$
 \begin{aligned}
  G_x(P)&=\sqrt2 e^{-P}
        \left(J_0(2\sqrt{xP})-
               \int_0^x e^{-(x-r)}J_0(2\sqrt{rP})\,dr\right),\\
  F_{C_\lambda}(h)-F_D(h)
      &\ge \int_0^\infty
           \|\mathbf1_{\tau B>x}G_x(\lambda A)\eta_h\|^2dx .
 \end{aligned}                                                       \tag{3}
$$
这里 $J_0$ 只表示零阶 Bessel 函数。对标量 $P\ge0$，首个 Bessel 项的 Laplace 变换为 $z^{-1}e^{-P/z}$，括号内多乘 $z/(z+1)$。可先截断 $A$ 再用等距去截断。$G_x(P)$ 关于 $x$ 整解析，按 $r=x t,\ 0\le t\le1$ 解释积分。在每个复紧集上，范数由 $C e^{-P/2}$ 控制，因 Bessel 级数的绝对和至多 $e^{2\sqrt{|x|P}}$。

## 由一段空谱恢复所有参数

取物理磁测试 $v$，在反向标架 $(a,n,m)$ 中光滑紧支于 $a,m>0,\ n\ne0$。$n$ 是 $k/a$ 的 Fourier 变量，即保持 $a$ 的零旋转谱。因
$$
                B\ge n^2/(\sqrt2 a)
$$
是强对易分解中的标量部分，$v$ 的 $\tau B$ 谱有正下端 $x_0$。在 $b$ 的大端，$v$ 普通范数比任意幂衰减，由 $k/a$ 上的 Schwartz 衰减和 $2ab=m^2+k^2$ 得到。令 $\eta_0=e^{-a}\Phi_X$ 按有限 $b$ 段解释。它在 $b\asymp L^2$ 上的范数至多 $C g_X(1/L)$，小端可和。$A$ 保持 $b$，所以
$$
         \langle v,G_x(\lambda A)\eta_h\rangle
                        \longrightarrow \langle v,G_x(\lambda A)\eta_0\rangle
$$
在每个复 $x$ 紧片一致。按 (3)，若 (1) 取零，则这个整函数在 $(0,x_0)$ 上为零，从而恒零。其 Taylor 系数依次为关于 $\lambda A$ 的多项式乘 $e^{-\lambda A}$，第 $j$ 阶的首项系数为 $\sqrt2(-1)^j/(j!)^2$。于是所有
$$
       \langle v, A^j e^{-\lambda A}\eta_0\rangle=0
                      \qquad(j\ge0).
$$
按相同的 $b$ 分带，$\langle v,e^{-\zeta A}\eta_0\rangle$ 在 $\Re\zeta>0$ 全纯。由 Taylor 消失，得到所有实正参数的零式。令 $\zeta\downarrow0$ 可取一次右导数，因 $A\eta_0$ 在 $b\asymp L^2$ 的上盖仍为 $C g_X(1/L)$，由旋转稿 (3) 的未投影零阶版本。故
$$
                        \langle v,A\eta_0\rangle=0 .
$$
这些测试可乘 $e^{-a}$，而 $\sqrt2 e^{-a}\Pi A\eta_0$ 正是旋转稿中无纵截止的 $F_X$。所以[每段稿 (3)](shell.md)的 $\widehat F_X$ 在非零频段都为零。由每段取等即得该条实际切线的全律伸缩协变。这个证明只用两份截锥各自包含盘，不用两荷对易。

## 固定时的精确读数

若 $X$ 固定，记磁维数 $d$。在所有 $\eta_{r,s}=e^{-ra-sb}\Phi_X$，$r,s>0$ 的闭张成内，两份荷的热算子为
$$
 \begin{aligned}
       e^{-l A}\eta_{r,s}
          &=(1+\sqrt2 l r)^{-d}
                        \eta_{r/(1+\sqrt2 l r),s},\\
       e^{-l B}\eta_{r,s}
          &=(1+\sqrt2 l s)^{-d}
                        \eta_{r,s/(1+\sqrt2 l s)} .
 \end{aligned}
$$
这是固定磁长度表示的径向 Gaussian 公式乘普通横轴 Gaussian，$b$ 固定时热参数从 $r/(2b)$ 变到 $r/(2b(1+\sqrt2 l r))$。因此此闭空间同时约化 $A,B$，且两者在其上强对易。在此块两份 Hardy 像之交即为内乘子 $e^{-\lambda z A-\tau B/z}$ 的像。具体先将两谱共同截到有界，半平面按 $|z|\le1$ 及其补集分别使用 $1/z$、$z$ 的已有因子，去掉另一个因子只付有界乘子。边界范数不变，再由正交谱截断穷尽。

06 外正则盘给这一交是外正则盘的像在该块的限制，所以外正则盘读数为 $\|e^{-\lambda A-\tau B}\eta_h\|^2$。对开盘无需在例外半径上认同实空间。取 $\lambda'>\lambda,\ \tau'>\tau$，先把更小的菱形沿 $u_0$ 负向和 $v_0$ 正向各平移充分小的正量，使闭包严格在原菱形内。其外正则实空间包含在原开菱形的实空间中。撤去平移后包含关系由强连续性和闭性保留。再令 $\lambda'\downarrow\lambda,\tau'\downarrow\tau$ 从下方夹取同一读数。由 $K_X(r)=r^{-2d}$，
$$
       F_{C_\lambda}(h)= (8h)^{-d}(1+\sqrt2\lambda)^{-d},
       \qquad
       F_D(h)=F_{C_\lambda}(h)(1+\sqrt2 \tau h)^{-d} .               \tag{4}
$$
特别差是 $O(h^{1-d})$，得 (1) 的反向。这里用 $\|\eta_{r,s}\|^2=K_X(2\sqrt{2rs})$ 统一两种坐标的常数。

[strip]: ../../20261212-ising-12-scale-flow/strip.md
[hardy]: ../../20261211-c4-06-exterior-response/disk/hardy.md
[intersection]: ../../20261211-c4-06-exterior-response/disk/intersection.md
[fixed]: ../../20261211-conformal-locality/light/fixed.md
