# 一段横窗以外的局部推进

Lacia。沿用[三平面估计 (1)–(3)](plane.md)和 08 [推进荷 (1)–(3)][charge]（Git blob 9cc82c71f435）、t16x [实时间磁网 (1)–(5)][energy]、本端[菱形生成 (1)–(2)](../escape/clock/local.md)及各自的候选输入。题定实际磁切线，三平面稿的 $D,P,B$、$E_L=L+D$ 与 $\mathcal D_\infty$ 取在同一空间。

固定 $S>0$，只需实现 $0\le s\le S$ 的推进。取 $0<w\le1$，$g$ 为任意实光滑紧支横窗，$0\le g\le1$。令
$$
 \begin{aligned}
       \chi_w(x)&=\chi(x/w),&
       h_w(t)&=(\epsilon w)^{-1} h(t/(\epsilon w)),\\
       K&=\int h_w(t)\chi_w(x)g(y)
             \left(xT_{00}(t,x,y)+t T_{0x}(t,x,y)\right)\,dt\,dx\,dy .
 \end{aligned}
$$
$0\le\chi\le1$，在 $[-1,1]$ 为一，支在 $(-2,2)$ 中。$h$ 非负，积分一，支在 $(-1,1)$ 中。二者固定光滑。取 $c=e^{-S}/100,\ \epsilon=c/100$。以下估计中先固定 $w,g$，$L$ 趋无穷后才能改变它们。

## 酉和图界

$K$ 在 $\mathcal D_\infty$ 本质自伴。用 $V_s=e^{is\overline K}$，则 $V_s$ 连续保持 $\mathcal D_\infty$，且有
$$
  \boxed{\quad
    \limsup_{L\to\infty}\sup_{|s|\le S}
                 \|E_L^m V_s E_L^{-m}\|\le C_{m,S},
                   \qquad m=0,1,2,\ldots .
         \quad}                                                      \tag{1}
$$
右侧不读 $w,g$。在两种总平移上记 $C_D=i[D,K],\ C_P=i[P,K]$，它们写成 $T_{00},T_{0x}$ 的时空窗时对应
$$
  \boxed{\begin{aligned}
      C_D&:\quad -\chi_w g\,(x h_w',\, h_w+t h_w'),\\
      C_P&:\quad -h_w g\,(\chi_w+x\chi_w',\, t\chi_w').
  \end{aligned}}                                                       \tag{2}
$$
这里的时间导数仅打在算子分布后分部，特别 $C_D$ 第二项含一次 $h_w$。两行均不含 $g'$。在 $\lambda=0,\pm\ell$，$0<\ell\le\epsilon/10$ 固定时，各窗在 $|t_\lambda|\le 2\epsilon w$ 内，绝对值 $\le C_S/w$。下文取 $\ell=\epsilon/10$。

由三平面 (1)–(2) 对 $T_{00}$ 直接用、对 $T_{0x}$ 用两侧差，$K,C_D,C_P$ 的一阶算子界和半阶两槽界均有限。Nelson 交换子定理以 $1+D$ 为比较算子，得本质自伴性。对 (1) 在光滑核计算
$$
          i[E_L^m,K]E_L^{-m}
              = \sum_{l=0}^{m-1} E_L^l C_D E_L^{-l-1}.
$$
按 (2) 和三平面估计，右侧范数上极限至多 $C_{m,S}$，因为三张平面上 $m_\lambda$ 均有共同上盖。对 $K_n=\mathbf1_{D\le n}K\mathbf1_{D\le n}$ 同样成立，固定 $L$ 用上述右侧的界即可。常微分方程及 Gronwall 给传播估计。$K_n$ 在光滑核上收敛到 $K$，故其酉强收敛，由闭图下半连续性得 (1)。每一固定图的连续性由更高一阶和普通强连续插值。再用 $K$ 的图界把酉的微分公式移到光滑域。

## 内外两个平台上的精确作用

记
$$
                 \mathcal O_w=\{|t|+|x|< c w\}.
$$
对任意紧含 $\mathcal O_w$ 的小菱形 $Q$，若它在 $y$ 上的投影扩大 $w$ 后 $g$ 恒为 $j$，$j=0$ 或 $1$，则
$$
    \boxed{\qquad V_s^* A V_s=U_{-j s} A U_{j s},
       \qquad A\in\mathcal A(Q),\quad 0\le s\le S .\qquad}            \tag{3}
$$
这里 $U$ 是物理纵向推进。式 (3) 对支在这样的开区域内、在 $\mathcal D_\infty$ 上有平移图界及局部从属的场涂抹亦成立，允许有限分片。

确实 $\mathcal L_\sigma Q$ 的每点在 $|\sigma|\le S$ 下有 $|t|+|x|\le w/100$。在 $h_w$ 的整个时间层，因果投影的空间点有 $|x|<w$，横坐标只需再加 $w/20$。当 $j=0$，生成元的测试支撑始终与原小菱形严格类空。当 $j=1$，按推进荷稿 (1)–(2) 对这些小片内的磁时空窗有 $[K,\phi(f)]=[B,\phi(f)]$，右侧按微分窗读。这只用该稿**单个锐时插槽**的等式及其在 $t_0$ 上的积分。原稿第二节把磁窗取在右楔，目的是那里的切口支撑也须落在右楔。这里 $\chi_w g$ 覆盖整份因果投影即可，$t_0$ 正负任意，允许跨 $x=0$，不需楔的符号限制。对 $\mathcal D_\infty$ 的两槽一边作反向的几何推进、一边用 $V_s$ 求导，导数相消，得 (3) 的磁场版本。

原磁场时间卷积、实时间平移和锐时面磁乘法的各固定能量图界允许在 (3) 中撤到锐时测试，见实时间磁网。锐时实磁乘法以光滑能量域为核，亦可用 Gevrey 时空窗在该域取闭包再取锐时强预解极限。具体后一路径中，紧支 Gevrey 窗的磁算子在紧能带并上有解析向量，由 08 [幂级数 (5)][criterion]。故算子等式推出该族酉的共轭等式，靠真面小时间带的生成即得 (3)。若用反向推进后的生成元，先把等式与实际 $U_{j s}$ 复合，固定的酉遂与整个小菱形代数对易。对每个有从属闭包的场，该酉保持其闭图，因 $V_s$ 与 $U_{j s}$ 均保持 $\mathcal D_\infty$，遂可回到原光滑核。有限分片只需逐个求和。

[charge]: ../../20261211-ising-c4-08-even-spectrum/ward/charge.md
[energy]: ../../20261211-ising-kac-fold/modular/energy.md
[criterion]: ../../20261211-ising-c4-08-even-spectrum/criterion.md
