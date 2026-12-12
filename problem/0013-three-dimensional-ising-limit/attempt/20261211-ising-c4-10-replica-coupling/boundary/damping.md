# 参考长度余项给出的振子和有限衰减上盖

ising-10（t17r）内部稿。采用[单热波](heat.md)、[中点积分 (2)](balance.md#一份固定热波的上盖)、[共线检验](collinear.md)和[振子标量](slope.md)的候选输入。这里仍取 $K=\Lambda^2$、$H=M^2$、$F_a=J[e^{-a m^2}]$，$g_t=F_{1/(4t)}$。$d(X)=\nu(X)-1/2$ 取 t16w 的中点定标，$\mathcal R(X)$ 为其正余项。以下给逐条切线的上盖，无须回归测度。

## 固定紧热段

对任一正紧段 $J_0\Subset(0,\infty)$ 和 $L_0>1$，有常数 $C$ 使
$$
 \boxed{\begin{aligned}
   \sup_{a\in J_0}\Bigg\{&
    \frac{\|(aH+K/(4a)-d(X))F_a\|^2}{\|F_a\|^2}
      + |u(a)-d(X)|^2+|P_0(a)|^2+|P_1(a)|^2\Bigg\}\le C\mathcal R(X),\\
   &\|g_{Lt}-L^{d(X)} e^{-(L-1)t K}g_t\|^2
                     \le C (L-1)^2\mathcal R(X)
       \quad(t\in J_0,\ 1\le L\le L_0).
 \end{aligned}}                                                     \tag{1}
$$
特别地，[逐频归一 (1)](fiber.md#真面检验)的极限函数至多为 $C_{J_0,L_0}(L-1)^2\mathcal R(X)$，这同时去掉了比较中的整体磁单位。方向检验只需要测一个倍率。

## 两个向量恒等式

先允许任意固定参考参数 $d>0$。用[参考长度截断](heat.md#缩短热时)，有
$$
 \boxed{\begin{aligned}
        (aH+K/(4a)-d) F_a
                   &=-\frac1{4a}\int_0^\infty W_a^d(T)dT,\\
        g_{Lt}-L^d e^{-(L-1)tK}g_t
                   &=-L^d (L-1)t\int_0^\infty e^{-(L-1)t T}
                                      W_{1/(4t)}^d(T)\,dT .
 \end{aligned}}                                                     \tag{2}
$$
第二式中 $L\ge1$。两份右边均为绝对收敛的向量积分，由[缩短热时 (3)](heat.md#缩短热时)对任意较大固定热时估计。确实对 $a>0$，
$$
             JG_{a,T}=W_a^d(T)+\mathbf1_{\{K>T\}}F_a .
$$
在[共线稿的固定点检验](collinear.md#固定点检验)那次分部中保留 $W$ 即得第二式。对 $L$ 在一作右导数得到第一式，因为 $g_t$ 对 $t$ 的导数为 $H g_t/(4t^2)$，且热波在 $K$ 域内。这一域结论也可直接从第二式得到，右端差商在 $L\downarrow1$ 有向量极限，由正自伴生成元的强导数域即知 $g_t\in\operatorname{Dom}K$。

取 $d=d(X)$，将 $J_0,\{1/(4t):t\in J_0\}$ 及所需有限倍都包进正紧段 $I$。对 $a\in I$ 选固定 $a_*>2\sup I$，则
$$
      \int_0^\infty\|W_a^d(T)\|dT
                \le C_I\|W_{a_*}^d\|\le C_I'\sqrt{\mathcal R(X)} .
$$
后一步在中点积分只取热时 $[a_*,2a_*]$，用[缩短热时 (2)](heat.md#缩短热时)。这证明两枚向量的上盖。

## 标量及夹角

对 (2) 第一行取与 $F_a$ 的配对便有 $|\ell(a)-d|\le C_I\sqrt{\mathcal R}$。另用[热斜率比较 (3)](comparison.md#用过去一整段的热斜率)的同一证明，将被比较的热时分成三分之一和三分之二，取 $a_*$ 大于两者的两倍，得到 $|u(a)-d|\le C_I\sqrt{\mathcal R}$。这给 $P_0$ 的上盖。对 $P_1$ 用[端点与局部导数 (2)](slope.md#端点和局部导数)，导数只打在 $F_b$ 上，以 $H F_a$ 的范数上盖和已得两项估计即可。最后用 (2) 第二行直接估计 $g_{Lt}$ 到另一向量直线的距离，再除以 $g_{Lt}$ 的范数，该范数在当前参数紧段有共同正下界。

还有任意实 $p$ 的有界相位版本。第二式把 $(L-1)t$ 换成 $-ip$，按复幂的主支求值。可先取正实部再令其实部趋零，用 (2) 右侧的一次可积性。由 Plancherel 还有精确恒等式
$$
       \|W_{1/(4t)}^d\|^2
          =\int_\mathbb R
                   \big\| e^{ipK}g_t-(1-ip/t)^{-d}g_{t-ip}\big\|^2
                                             \frac{dp}{2\pi p^2} .  \tag{3}
$$
这里 $g_{t-ip}=J[e^{-m^2/(4(t-ip))}]$，有正实部的复参数上按同式定义。直接核对，$W_a^d$ 的 Fourier 变换为上述向量差除以 $-ip$。故实时间单倍率夹角的严格性与相位全积分的严格性都可检验相同的固定点。未把实时间上盖当作 (3) 的反向控制。
