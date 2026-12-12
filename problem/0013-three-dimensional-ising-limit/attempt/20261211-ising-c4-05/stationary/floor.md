# 直接限制共用通量的两张图

**条件证明，ising-c4-05。** 沿用[两图对偶](dual.md)及[指数截深](tail.md)。下述有限维极值确实能令两图有同一组逐列正下盖的通量。代价是一张图由带下障碍的最小化给出，不能直接对两图同步插入后作最大值比较。

## 共轭与障碍问题

写 $0<\eta<1$，$\theta=c_0\eta$，$D=c_X^*-c_Y^*$，
$$
 \Delta_\eta=\{\mu\in\Delta:\mu_i\ge\theta\ (1\le i\le n)\},\qquad
 M_\eta=\max_{\Delta_\eta}D,\qquad M_0=\max_\Delta D .
$$
定义向上高度的障碍值
$$
 Y_\eta(g)=\min_{h\in\mathbb Z^n,\ h\ge g}
                    \left[c_Y(h)-\theta\sum_i(h_i-g_i)\right].
$$
则
$$
 \boxed{\quad
 Y_\eta(g)=\max_{\mu\in\Delta_\eta}[\mu\cdot g-c_Y^*(\mu)],\qquad
 M_\eta=\max_{g\in\mathbb Z^n}[Y_\eta(g)-c_X(g)] .
 \quad}                                                            \tag{1}
$$
若 $g$ 是后式的最大图，$h$ 为相应最小图，则存在 $\mu\in\Delta_\eta$，同时为 $c_X$ 在 $g$ 处、$c_Y$ 在 $h$ 处的支撑向量，且
$$
                h_i>g_i\quad\Longrightarrow\quad \mu_i=\theta .      \tag{2}
$$

先说明有限域和取极值。对 $\mu\in\Delta$，共轭可限到 $\max f=0$。把 $f$ 向上截到 $-K$，线性项只会增加，容量最多增加 $CP^3e^{-cK/P}$，见[指数尾 (2)](tail.md)。故共轭是有限个仿射函数的最大值的一致极限，在 $\Delta$ 连续。对 $\mu\in\Delta_\eta$，线性项至多 $\theta\min f$，而 $-c_Z(f)\le CP^3$，故在整数图上可取最大。障碍最小值也取得，因为 $c_Y(h)\ge m\max h-CP^3$，且 $\theta n<m$。

对整格 $c_Y$ 作实延拓 $\bar c(y)=\int_0^1 c_Y(\lfloor y+t\mathbf1\rfloor)\,dt$。在单位立方中按小数部分从大到小扫层，[两图稿 (1)](dual.md)的同一支撑向量在所经每个整数顶点都取等。故延拓在每点等于 $\sup_{\mu\in\Delta}[\mu\cdot y-c_Y^*(\mu)]$，是分片仿射凸函数。障碍为整数 $g$ 时，一个可行实点的下整向量在积分内仍可行，目标值也正好取平均，故最小值不变。在实最小点 $h$ 取支撑向量 $\mu$，使 $\mu_i=\theta$ 在 $h_i>g_i$ 上成立，余下 $\mu_i\ge\theta$。确实若支撑向量的凸集不交该闭凸集，严格分离给方向 $v$，$h_i=g_i$ 时 $v_i\ge0$，且全部支撑向量的 $\mu\cdot v$ 皆小于 $\theta\sum_i v_i$，与沿该方向不能下降矛盾。这里可直接使用经过 $h$ 的有限个线性片的梯度凸包。该向量使 (1) 首式取等，其它向量的反向界由共轭直接得到。

在首式减 $c_X(g)$ 后交换上确界，得 (1) 后式。先选达到 $M_\eta$ 的 $\mu$，再取到 $c_X^*(\mu)$ 的整点 $g$ 即知最大值可以取到。反向从任一最大 $g$ 出发，任一令首式取等的 $\mu$ 在 $c_X^*(\mu)$ 也必须取等。任一最小 $h$ 满足
$$
 c_Y(h)-\theta\sum_i(h_i-g_i)
   \ge \mu\cdot g-c_Y^*(\mu)+\sum_i(\mu_i-\theta)(h_i-g_i).
$$
左边等于右边前两项，故得共同支撑和 (2)。

## 接近无约束最大值

对 $\mu\in\Delta$，令 $\mu_\eta=(1-\eta)\mu+\eta c_0\mathbf1$。用归一在 $[-K,0]$ 的图计算 $c_Z^*$ 时，改变线性项至多 $2\eta m K$。加上截深误差并取 $K=\lceil CP(1+\log(1/\eta))\rceil$，得
$$
        0\le M_0-M_\eta\le CP^3\eta [1+\log(1/\eta)] .               \tag{3}
$$
对 (1) 的两图，由共同支撑，在各自最深位置升高一列的成本至少为 $\theta$，故[最深处整片计数](../obstacle/disk.md)同时适用。由[指数尾](tail.md)的最深列上盖，二图各自振幅都不超过 $CP[1+\log(1/\eta)]$。两个最深位置可以不同。

## 精确的局部比较方向

在所有最小 $h$ 中取逐点最小者 $T(g)$。次模性给出最小图关于逐点最小和最大封闭，且 $g\le g'$ 时 $T(g)\le T(g')$。后者对两张最小图分别取逐点最小、最大，作为较低和较高障碍的候选，次模性强制两者仍各自取等。$T$ 与常数平移交换，因此 $\|T(g)-T(g')\|_\infty\le\|g-g'\|_\infty$。

设 $g$ 为 (1) 的最大图，$h=T(g)$。若在一个列集 $U$ 有 $h=g$，取支撑在 $U$ 的有号整数变动 $v$。令 $h'=T(g+v)$，$k$ 在 $U$ 内等于 $h$，其余等于 $h'$。则
$$
 c_Y(k+v)-c_Y(k)
      \le c_X(g+v)-c_X(g)+2\theta |U|\,\|v\|_\infty .               \tag{4}
$$
事实上 $k\ge g$，$h'\ge k+v$。在 $Y_\eta(g+v)$ 用真正的 $h'$，在 $Y_\eta(g)$ 用上盖 $k$，于是
$$
 Y_\eta(g+v)-Y_\eta(g)
 \ge c_Y(k+v)-c_Y(k)-\theta\sum_{i\in U}(h'_i-h_i-v_i).
$$
由 $T$ 的一致范数收缩及 $g$ 最大即得 (4)。若 $U$ 为平片，$k$ 只在片外与 $h$ 差至多 $\|v\|_\infty$，可按[平片 (2)](flat.md)作相对标定。这里误差含 $\theta$，且在 $h>g$ 的位置缺少自由的同步变动。仅从共同通量和两张图各有好尺度，尚不能保证存在面积足够、通量远大于 $\theta$ 的共同近平片。
