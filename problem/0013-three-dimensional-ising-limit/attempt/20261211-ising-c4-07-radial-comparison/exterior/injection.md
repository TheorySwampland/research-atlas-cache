# 无穷远磁点在每个有限时间的带边值

Lacia，ising-07。采用[闭带边 (1)–(2)](endpoint.md)、[双向延拓 (1)–(5)](backward.md)、本端[带边向量 (1)–(5)](../ground/horizon.md)和各自候选输入。$F_t=e^{-tB}\Lambda_X$，$u_h=e^{-hA}\xi(0)$，$P$ 是单轴水平动量，$\theta_s=\tanh s$，$h_s=\sqrt{1+\operatorname{sech}^2s}-1$，$R_s$ 同带边稿 (2)。置
$$
         f(s,t)=\langle u_{h_s},e^{\theta_s P}F_t\rangle
                                           \qquad(s\ge0,\ t>0).
$$

## 有限时间

一致于实际切线和 $s\ge t>0$，
$$
  \boxed{\quad
       f(s,t)=1+\int_0^t
               \langle R_{s-t+v},e^{\theta_{s-t+v} P}F_v\rangle dv
                =1+O\!\left(e^{-2(1-\beta)(s-t)}\right).
        \quad}                                                       \tag{1}
$$
特别每个固定 $t>0$ 的带边值都恰为一。此外在 $s=t+w$、$w\in\mathbb R$ 固定而 $t\to\infty$ 时有
$$
 \boxed{\qquad
       f(t+w,t)\longrightarrow -m_X'(-w),\qquad
       -m_X'(-w)=1+O\!\left(e^{-2(1-\beta)w}\right)\quad(w\ge0).
       \qquad}                                                       \tag{2}
$$
$m_X$ 为本目录[双向延拓稿](backward.md)的解析函数。单靠该稿 (1) 及其所给复圆盘宽度，不能直接微分线性主项取得这个导数余量。积分 (2) 也将该稿的 $m_X(-w)$ 余项改进为 $O(e^{-2(1-\beta)w})$。

## 先保留正时间

按[双向延拓 (5)](backward.md)，沿 $s,t$ 同速增加的方向，
$$
        (\partial_s+\partial_t) f(s,t)
                          =\langle R_s,e^{\theta_sP}F_t\rangle .
$$
具体用该稿的 $m(s,z)$，$z=t-s$，$F_t=B e^{-tB}U$，故左槽固定时 $f(s,t)=-\partial_z m(s,z)$。在任何 $s,t$ 正紧段可由该稿 (4) 对 $U$ 使用略大于 $\theta_s$ 的水平指数参数，取 $\tau$ 在 $t$ 的足够小复邻域，得到局部联合微分。对该稿 (5) 的等式再作 $z$ 微分即为上式。沿固定 $w=s-t$ 且 $s\to\infty$，$m(s,z)$ 在 $z=-w$ 的某个复邻域一致趋 $m_X(z)$，故得 (2) 首个极限。

现在取 $w\ge0$。由[闭带边 (2)](endpoint.md)和[无穷远点 (2)](infinity.md)，
$$
                \lim_{v\downarrow0} f(w+v,v)=1 .
$$
确实虚位移的变化与去掉虚位移的总误差在二次中趋零，按固定 $w$ 配对的 $u_{h_{w+v}}$ 二次有界。未虚移的部分等于 $\Lambda_X(G_v u_{h_{w+v}})$，$u_{h_{w+v}}\to u_{h_w}$ 在 $B$ 图中，$G_v$ 在此图中强趋恒等。最后 $\Lambda_X(u_{h_w})=1$。这一步按每个固定 $w$ 取初值，不要求初值极限的速度一致于 $w$。

由[带边稿 (2)](../ground/horizon.md)的余项和闭带边 (1)，
$$
    \left|\langle R_{w+v},e^{\theta_{w+v}P}F_v\rangle\right|
                  \le C e^{-2(1-\beta)(w+v)}(1+v^{-\beta}).
$$
右侧在 $0<v<\infty$ 积分至多 $C e^{-2(1-\beta)w}$。由初值直接积分证 (1)，再取 $t\to\infty$ 证 (2)。该证明没有把虚位移后的有限时间磁点当作有序实函数。
