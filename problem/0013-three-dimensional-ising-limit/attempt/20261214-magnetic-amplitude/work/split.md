# 弱标记的逆核在有限时间窗内分成两支

采用[圆柱四点 (1)–(8)](cylinder.md)及[旧稿的卷积逆 (2)–(5)][inv]的候选前件。目的在于辨认**恰好等于三**的谱，允许任意多个更低的标量。固定端取单位轴距二点。记 $V,K$ 为普通磁核与负四阶累积核，
$$
 b=3-\Delta,\qquad d_*=\mathcal V'(b)>0,\qquad
        \mathcal V(z)=\int_{\mathbb R} e^{zt}V(t)\,dt
$$
用亚纯延拓。$b$ 是 $\mathcal V$ 的第一枚正零点。下文 $\nu=\|c\|$ 为两磁与三次标量的系数向量长度。所用微扰只是两个协方差的线性组合，不另行假定带标记的原格传递可微。

## 只在一块固定宽度的窗中检验

取 $u\ge0$ 固定，$T$ 大，$\epsilon=u/T^2$。令
$$
 \begin{aligned}
       U_\epsilon&=V-\epsilon K
           =(1-2\epsilon)V+2\epsilon(V-K/2),\\
       J_\epsilon(t)&=-\mathcal F^{-1}
               \left[\widehat U_\epsilon(\xi)^{-1}\right](t)
                                         \qquad(t>0).
 \end{aligned}
$$
$\widehat U(\xi)=\int e^{i\xi t}U(t)dt$。当 $0\le\epsilon<1/2$，$U_\epsilon$ 是正系数指数和。$J_\epsilon$ 不包含原点的接触项。对 $[0,1]$ 上的有限实原子测度 $a$，置 $\Phi_a(z)=\int e^{-sz}\,da(s)$。有
$$
 \boxed{\displaystyle
  \lim_{T\to\infty}
     \inf_{\substack{\Phi_a(b)=1\\\|a\|_{\rm TV}\le\sqrt T}}
     \frac{\displaystyle\iint J_{u/T^2}(T+s+t)\,da(s)\,da(t)}
          {J_0(T)}
                =\cosh\!\left(\nu\sqrt{u/d_*}\right).}             \tag{1}
$$
只需 $[T,T+2]$ 的逆核读数。定义逆核仍用整条圆柱。无需提供任何低谱数目、位置及斜率。式中 $\sqrt T$ 可换成任意趋无穷的 $o(T)$。也可把原子位置限在预设的、随 $T$ 网距趋零的等距网格。

特别，在一个固定 $u>0$，沿任一趋无穷列只要有一份合格的 $a_T$ 使商的上极限不超过一，就得到 $\nu=0$。于是[四次对数层和 (1)](layer.md)有限时有纯幂。此处并未证明这一上界。只比较未滤的 $J_\epsilon$ 与 $J_0$ 时，热方向即会造成指数增长，和三次谱的存在无关。

## 两个零点与两份权

写 $\mathcal U_\epsilon$ 为 $U_\epsilon$ 的双边变换。对于任意正系数和 $U(t)=\sum a_j e^{-\lambda_j |t|}$，各不同的 $\lambda_j>0$ 仅在无穷积聚，$\sum a_j<\infty$，有
$$
           J(t)=\sum_{\beta>0:\mathcal U(\beta)=0}
                       \frac{e^{-\beta t}}{\mathcal U'(\beta)}
                                     \quad(t>0).                    \tag{2}
$$
每两极点间恰一零点。由[旧稿的截断与部分分式][inv]，置 $L(s)=\mathcal U(\sqrt{-s})$，在两极点间的零点 $-\beta^2$ 所给权为 $-1/(2\beta L'(-\beta^2))=1/\mathcal U'(\beta)$。传到无穷和时 $\sum m_\beta/(1+\beta^2)$ 受 $1/L(1)$ 控制，$m_\beta=2/(\beta\mathcal U'(\beta))$。每个紧段用简单零点的收敛，远端用 $(1+\beta^2)\beta e^{-\beta t}$ 的尾上界。此论证也给 $\sup_{0\le\epsilon\le1/4}J_\epsilon(1)<\infty$，因为 $U_\epsilon$ 保留 $V$ 的一半。

取固定小 $\delta>0$，$[b-2\delta,b+2\delta]$ 不含 $\mathcal V$ 的极点，且除了可能的 $b$ 外没有 $\mathcal K$ 的极点。在 $b$ 附近，令 $x=z-b$，
$$
       \mathcal U_\epsilon(b+x)
           =d_* x-\epsilon\nu^2/x+O(x^2)+\epsilon O(1).             \tag{3}
$$
由[圆柱谱 (2)–(3)](cylinder.md)，$b$ 处 $K$ 的时间指数权为 $-\nu^2$，故 (3) 的负号。各余项在固定小盘解析。于是若 $\nu>0$，
$$
 \boxed{\begin{aligned}
      \beta_\pm &= b\pm\nu\sqrt{\epsilon/d_*}+O(\epsilon),\\
      1/\mathcal U_\epsilon'(\beta_\pm)
                     &=1/(2d_*)+O(\sqrt\epsilon).
 \end{aligned}}                                                       \tag{4}
$$
换 $x=\sqrt\epsilon\,y$ 直接由两个简单实根得到。若 $\nu=0$，无极点，只有一根 $b+O(\epsilon)$，其权为 $1/d_*+O(\epsilon)$。固定 $u=0$ 同后一情形。这已穷尽此段零点。特别
$J_0(T)=e^{-bT}(1/d_*+O(e^{-\delta T}))$，必要时减小 $\delta$。

## 取下确界

分子是 (2) 各项乘 $\Phi_a(\beta)^2$ 的和。对于 $\beta=b+O(1/T)$，一切允许的表都满足 $\Phi_a(\beta)=1+o(1)$，因为在正半轴 $|\Phi'_a|\le\|a\|_{\rm TV}$。只保留 (4) 两项，或 $\nu=0$ 时的一项，就得 (1) 的下界。

当 $u>0$ 时，$b-\delta$ 以下的各枚正零点 $\beta_i$ 分别趋于 $d-\Delta$，其中 $2\Delta<d<3$ 遍历 $a_d>0$ 的不同能级。理由是 $\mathcal V$ 在 $(\Delta,b)$ 严格负，新增极点权为正，故其左方紧邻处各有一个零点，逐间隙交错已穷尽这里的根。因而数目 $k$ 固定，并且对所有充分大的 $T$ 均与 $b$ 分开。若 $k>0$，取 $h=1/k$ 并令
$$
               \Phi_a(z)=\prod_{i=1}^k
                  \frac{e^{-hz}-e^{-h\beta_i}}
                       {e^{-hb}-e^{-h\beta_i}} .
$$
展开即在 $0,h,\ldots,kh$ 上有统一有界总变差的表。若限网格，取趋于 $1/k$ 且 $kh\le1$ 的网格倍数即可。$k=0$ 时用零处一枚原子。每枚低根**精确**消失。高于 $b+\delta$ 的和乘 $e^{bT}$ 后为 $O(e^{-\delta T})$，由 (2) 在一的统一界得到。故达 (1) 上界。

## 用任意奇读数测全部三次标量

在[球面乘法 (3)][orbit]的前件下，对球面上翻号奇的实标量 $F\in L^2$ 取
$$
        H_F(t)=e^{\Delta |t|}
              \langle(SF)^\circ,e^{-|t|A}(SF)^\circ\rangle ,
           \qquad U_\epsilon=V+\epsilon H_F.
$$
$S$ 为中心磁预测，$A$ 是径向生成元。以 $\nu_F=\|\Pi_3(SF)\|$ 代替 $\nu$，(1)–(4) 仍成立。证明中只改变各极点的正权。特别 $F=M$ 即球面线性磁平均时，$\nu_M=\nu$。由球面 $S$ 几乎处处非零，若对一组二次稠密的这样的 $F$ 在某固定 $u>0$ 均有 (1) 的值为一，则整个边际空间消失，实际磁增益快收敛。即使有其它低维标量也无需逐枚排除。

[inv]: ../../20261211-ising-c4-08-even-spectrum/selection/inverse.md
[orbit]: ../../20261211-ising-c4-08-even-spectrum/selection/orbit.md
