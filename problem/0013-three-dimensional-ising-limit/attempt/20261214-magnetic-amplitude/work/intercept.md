# 同一个弱外场处的切线截距

采用[正场逐阶展开 (1)](magnet.md)、[相邻三格 (4)–(7)](three.md)及[迭代对数 (5)](logarithm.md)的候选前件。取临界齐次无限格，$\mathfrak p(h)$ 是相对零场的每站磁压，$m(h)=\mathfrak p'(h)$，$\chi(h)=m'(h)$。令 $h\downarrow0$，取两个实际斜率
$$
        \alpha_h=\frac{h m(h)}{\mathfrak p(h)},\qquad
                    \delta_h=\frac{m(h)}{h\chi(h)} .
$$
前者是 $\log\mathfrak p$ 对 $\log h$ 的斜率，后者是 $\log h$ 对 $\log m$ 的斜率。$P$ 是[固定端磁压 (2)](bulk.md)，$\alpha=3/(3-\Delta)$，$\delta=(3-\Delta)/\Delta$，$A=\lim R^\Delta g_R$ 是[扩充振幅](limit.md)在轴距规范下的值。

## 不预先输入临界指数

在扩充非负轴上，
$$
 \boxed{\begin{aligned}
       \lim_{h\downarrow0}\frac{h}{\mathfrak p(h)^{1/\alpha_h}}
                    &=P^{-1/\alpha} A^{-1},\\
       \lim_{h\downarrow0}\frac{h}{m(h)^{\delta_h}}
                    &=(\alpha P)^{-\delta}A^{-3/\Delta},\\
       \lim_{h\downarrow0}\frac{h}{m(h)^\delta}
                    &=(\alpha P)^{-\delta}A^{-3/\Delta}.
 \end{aligned}}                                                       \tag{1}
$$
因而任意稀疏列上有正常下界和有限上界就足够证明纯幂。前两式只需一次正场测量中的两个热力学量。它们也允许把斜率改成固定倍率的割线，例如以 $\log2/\log(m(2h)/m(h))$ 替换 $\delta_h$。极限等式在两端成立不表示变指数与定指数的**比**一定趋一。仅凭 $\delta_h\to\delta$ 不能把它放在趋零底数的指数上。

## 连续速度及压强导数

令 $g(e^t)$ 是[三格稿的谱插值](three.md#反射谱给出的连续插值)的**平方根**，在整数处等于 $g_R$。写
$$
  a(t)=\log g(e^t)+\Delta t,\qquad
  \lambda(t)=\Delta-a'(t),\qquad H(t)=e^{-3t}/g(e^t),\qquad
                 U(t)=\log(e^{3t}\mathfrak p(H(t))).
$$
$H$ 最终严格递减至零，$\lambda\to\Delta$，$U\to\log P$。对慢支有
$$
   \boxed{\displaystyle
        U^{(k)}(t)=O_k(t^{-\kappa-k}),\qquad
        (\lambda-\Delta)^{(k)}(t)=O_k(t^{-\kappa-k})
                    \quad(k\ge1).}                                 \tag{2}
$$
零阶减极限后有 $O(t^{-\kappa})$，快支一律有任意固定负幂上盖。

核对第一份界。写 $t_j=\log R_j$、$\tau=\log B$。令 $v$ 取任意固定紧段，有
$$
       U(t_j+v)=3v+\log p_j\!\left(
          e^{-3v}g_{R_j}/g(e^{t_j+v})\right).
$$
由[格点稿 (1)](point.md)、谱插值与[正场稿 (1)](magnet.md)，右边对每个精度 $j^{-A_0}$ 都有固定的 $x_j$ 多项式展开，系数是 $v$ 的连续函数。指数小的取整误差无碍。一次移位 $j\mapsto j+1$ 的中心图切于恒等，故把多项式取一次前差至少升一次次数。对 $U$ 用充分高的 $\tau$ 阶梯差，结果为 $O_{A_0}(t^{-A_0})$。在另一张倍率 $B'$ 图表上同样成立，此处用两枚充分大且对数比无理的整数倍率。若第二图表走快支则同样满足高差界。

取第一份展开的有限维系数函数空间，照[两种差分](point.md#有限维的两个差分)，在这空间中投到同时被两种固定高差消去的公共核，只付 $O_{A_0}(j^{-A_0})$。确实，只需在固定有限个 $v$ 处看两份差分便能给出公共核，范数等价控制补空间。系数函数可在每个所需固定大紧段上使用同一张表，因 (1) 的正场稿可以先在一段覆盖一个倍率的区间上展开，再按精确倍率关系延伸。若不同区间的多项式选取有差异，可在实轴取局部有限的光滑单位分解分别拼接同次数上界的展开。该上界能取共同的，因为向任意固定档延伸时只须将中心形式映射和倍率比截至 $(N+1)\kappa>A_0$，对数、伸缩在每个固定段只用相同有限阶的系数。两种步长生成的群稠密，因此公共核只含有界次数的多项式函数。这里有界指次数，不限制函数在整条实轴上的大小。

所以 $U(t_j+v)$ 能以任意上述精度写成 $v$ 的多项式。按[三格稿 (5)](three.md)在 $0,\tau,\ldots,n\tau$ 上用真实值插值。在 $v=0$，$U(t_j)-\log P$ 有任意阶中心展开。由[变化率 (2)](index.md)，它的每个固定 $k$ 阶前差为 $O_k(j^{-\kappa-k})$，也包括快速小量支。求 $k$ 阶导数时从第 $k$ 阶差开始。插值误差可在稍大紧段上借助两倍阶数的一致导数上盖恢复所需精度，该上盖由谱插值和正源的复紧集界给出。即得 (2)。第二份界直接用三格稿。同一证明还给 $U(t_j+v)$ 及其任意固定阶导数的 $(x_j,v)$ 多项式展开至任意预置精度。

## 两种截距

下文 $h=H(t)$，记 $b_t=3-\lambda(t)$，$D=h\,d/dh=-b_t^{-1}d/dt$。直接微分得
$$
 \begin{aligned}
        \alpha_h&=(3-U')/b_t,&
        D\alpha_h&=-3\lambda'/b_t^3+O(t^{-2-\kappa}),\\
        m(h)&=\alpha_h e^{U}g(e^t),&
        \delta_h&=(\alpha_h-1+D\log\alpha_h)^{-1}
                     = b_t/\lambda(t)+O(t^{-1-\kappa}).
 \end{aligned}                                                       \tag{3}
$$
由 (2) 两种斜率在任一固定对数长度内的变化也是 $O(t^{-1-\kappa})$，故给出的割线替换在最终对数截距上只花 $o(1)$。代入底数，
$$
  \begin{aligned}
     \log h-\alpha_h^{-1}\log\mathfrak p(h)
        &=-[a(t)-ta'(t)]-\alpha^{-1}\log P+o(1),\\
     \log h-\delta_h\log m(h)
        &=-\frac3{\lambda(t)}[a(t)-ta'(t)]
                                        -\delta\log(\alpha P)+o(1),\\
     \log h-\delta\log m(h)
        &=-\frac3\Delta a(t)-\delta\log(\alpha P)+o(1).
  \end{aligned}                                                       \tag{4}
$$
余量已包含实际斜率误差乘 $t$。

说明 $a-ta'$ 与 $a$ 具有同一扩充极限。若 $a'$ 是快速小量则显然。否则由三格稿 (4)，$a'$ 最终严格同号，趋零，$a''\sim-\rho\,a'/t$，其中 $\rho\ge\kappa>0$。$a$ 有限时 $|a'|$ 最终递减可积，故 $ta'\to0$。$a$ 发散时，$(a-ta')'=-t a''\sim\rho a'$，积分知 $a-ta'\sim\rho a$。代入 (4) 即得 (1)。

## 只检验一条曲线的凹凸

还可令 $u=\log(1/h)$，取[迭代对数乘积](logarithm.md) $W$。有
$$
  \boxed{\displaystyle
     u W(u)\left|
        \log\frac{\mathfrak p(h)\mathfrak p(4h)}
                         {\mathfrak p(2h)^2}\right|
                \longrightarrow
             \begin{cases}
               0&\text{纯幂成立},\\
               +\infty&\text{纯幂失败}.
             \end{cases}}                                            \tag{5}
$$
可把 $\mathfrak p$ 换为 $m$，或直接用 $|D\alpha_h|$ 代替差的绝对值。因为两种对数二阶导数均为 $-3\lambda'/b_t^3+O(t^{-2-\kappa})$，后者用 $D^2\log\alpha_h=O(t^{-2-\kappa})$；固定步长二阶差只多一个 $(\log 2)^2$ 主因子，误差同阶。$u\sim(3-\Delta)t$，固定倍数改变不影响[对数稿 (2)](logarithm.md)的有限层零或发散判别，后续 $W$ 的因子仅为次幂。若纯幂失败，$\mathfrak p,m$ 的三点对数差各自最终严格定号，负号对应 $A=+\infty$，正号对应 $A=0$。尚不知实际磁曲线在 (1) 或 (5) 是否达到所需的界。
