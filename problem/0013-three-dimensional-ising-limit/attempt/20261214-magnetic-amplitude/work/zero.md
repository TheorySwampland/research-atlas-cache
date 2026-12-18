# 从首个 Lee–Yang 零点到随体积增长的序号

采用[复压强 (1)–(2)](bulk.md)的候选输入。取 $N=L^3$，$\Psi_L$ 是临界无限格中只在 $\Lambda_L$ 加场所得的对数矩母函数。把**矩母函数**在正虚轴上的零点写为 $i\theta_{L,j}$，$j\ge1$，按重数递增列出，越过周期仍续列。$T_r=r^3g_r$，固定端单位距二点为一。定义
$$
       C_0=\frac{P\sin(\pi\alpha/2)}{\pi},
                \qquad \alpha=3/(3-\Delta).
$$

## 两种极限

若 $r\to\infty$ 且 $L/r\to\infty$，则 $K=(L/r)^3\to\infty$，对每个 $t>0$，
$$
  \boxed{\displaystyle
       K^{-1}\#\{j:\theta_{L,j} T_r\le t\}
                              \longrightarrow C_0 t^\alpha .}      \tag{1}
$$
这是任意子体积序号的联合极限。等价地，对 $j\to\infty,\ j/N\to0$，取 $r=\lfloor L j^{-1/3}\rfloor$，
$$
             \theta_{L,j} T_r\to C_0^{-1/\alpha}.
$$
另一方面记 $Y=Q(\mathbf1_{[0,1]^3})$，$E e^{zY}$ 的正虚轴根为 $i\eta_j$。则
$$
  \boxed{\displaystyle
       \theta_{L,j} T_L\to\eta_j\quad(j\text{ 固定}),\qquad
            \eta_j\sim (j/C_0)^{1/\alpha}\quad(j\to\infty).}        \tag{2}
$$
各 $\eta_j$ 严格正有限。这里不假设单根。连续端根的纯幂由固定端尺度律确定，(1) 中实际格点根仍带未知的 $g_r$。

## 直接的正测度反演

有限 $L$ 时，Lee–Yang 性质见[复变量稿](bulk.md#复变量及中心区)。由整函数的配对乘积，
$$
      e^{\Psi_L(z)}=\prod_{j\ge1}(1+z^2/\theta_{L,j}^2).
$$
左边按实轴的矩母函数整延拓理解。它为偶函数，指数型有限，零点成对，Hadamard 分解的一次多项式因子由偶性和在零处为一确定。亦可将有限自旋多项式按单位圆根成对分解，再对正弦函数用乘积公式。

置 $\mu_L=K^{-1}\sum_j\delta_{T_r\theta_{L,j}}$，在紧化半轴 $[0,\infty]$ 考虑有限测度 $(1+t^2)^{-1}\mu_L$。对每个 $s>0$，
$$
       \int\frac{2s^2}{s^2+t^2}\,d\mu_L(t)
          = \frac{s}{K T_r}\Psi_L'(s/T_r)
                     \longrightarrow \alpha P s^\alpha .           \tag{3}
$$
$s=1$ 给加权质量有界。这些极限唯一决定加权测度。在坐标 $x=1/(1+t^2)\in[0,1]$ 中，对加权测度测的是 $2s^2/(1+(s^2-1)x)$，在 $s=1$ 附近展开给出所有矩。任何子列极限因此相同，且恰是
$$
              \frac{\alpha C_0\, t^{\alpha-1}dt}{1+t^2},
$$
因为 $2\int_0^\infty u^{\alpha-1}(1+u^2)^{-1}du=\pi/\sin(\pi\alpha/2)$。两端均无遗失质量，得 (1)。

临界磁窗的收敛及次高斯上盖给 $E e^{zS_L/T_L}\to E e^{zY}$ 在每个复紧集上一致。由[大盒公式 (2)](bulk.md)，实轴正端的对数增长为 $P s^\alpha(1+o(1))$。全复平面的模由实轴同半径值控制，故极限整函数的阶是 $\alpha$。它仍为偶函数，非实根只能在虚轴；阶严格小于二，按同样的配对乘积分解，且不可能只有有限枚根。由孤立零点的重数稳定性得 (2) 第一式。对极限配分的实对数作正割线比较，凸性给 $s\,\partial_s\log Ee^{sY}\sim\alpha P s^\alpha$。将 (3) 中的测度换成 $R^{-\alpha}\sum_j\delta_{\eta_j/R}$，令 $R\to\infty$，同样得到 $C_0 t^\alpha$ 的累积分布，即 (2) 的第二式。

## 一张有限表的两个序号

取 $j=\lfloor\sqrt N\rfloor$。由 (1)–(2) 与相邻比，
$$
  \boxed{\displaystyle
         \frac{\theta_{L,j}^2}{\theta_{L,1}}
            \sim\frac{C_0^{-2/\alpha}}{\eta_1}
                         \frac{g_L}{g_{\sqrt L}^{\,2}} .}          \tag{4}
$$
进一步采用[扩充极限 (9)](limit.md)，(4) 左端存在扩充极限，恰为 $C_0^{-2/\alpha}/(\eta_1 A)$，$A=\lim R^\Delta g_R$。因此在任何一列上这两个序号满足正常双侧比较就能推出纯幂。与[两阶磁矩](moment.md)一起，两者给出对同一盒总磁化两种不输入 $\Delta$ 的读法。
