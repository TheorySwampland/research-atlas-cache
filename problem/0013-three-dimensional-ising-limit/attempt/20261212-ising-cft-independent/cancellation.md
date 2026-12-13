# 球面复时间及实角的联合抵消上盖

取[局部循环式 (1)–(3)](cyclic.md)与全部前提。$\eta=\pm$ 允许磁翻号。$g\in O(3)$，$\theta\in[0,\pi]$ 为正转动的角，若 $g$ 反向则取其赤道反射乘正转动的表示。令 $r=\sqrt{\tau^2+\theta^2}$。对任何固定 $0<\delta<1$、$N<\infty$，在实时间 $|\tau|\le t^\delta$ 上，
$$
  \boxed{\quad
      \frac{|Z_\eta(t+i\tau,g)|}{Z(t)}
       \le C_{N,\delta}
          \begin{cases}
            (1+r/t^2)^{-N}, & \det g=+1,\ r\le t,\\
            t^N,            & \text{其余情形}.
          \end{cases}
                \quad}
 \tag{1}
$$
$t\downarrow0$，常数可以依赖同一实际磁切线。第一行不区分磁翻号。使用时还要在主窗口内用[反号角峰](mirror.md)作区分。第二行并未扩到固定的非零实时间。

## 小转角的共同测试

先取 $\det g=+1$，$t^2\le r\le2 t^{\delta/2}$。选[循环稿](cyclic.md#多个独立空间位置的用途)的 $p$ 个区域，$p$ 为待定大偶数。对各测试对取
$$
           A=A_n,\qquad B=B_n,\qquad b=\tau/r,\quad c=\theta/r
$$
如[能量片 (1)](probe.md)，并使 $s\ge C_0t$。$J_3$ 沿该转轴。由于应力对磁翻号为偶，
$$
       \mathcal R A=\sigma_1 A +\frac rs\,\sigma_1 B+E,\qquad
                    \|E\|_{l,t;a}\le C_{l,a}(r/s)^2
 \tag{2}
$$
对任一固定偶数 $l$ 和固定有界 $a$ 成立。沿 $e^{iu(-b D+c J_3)}$ 从 $0$ 到 $r$ 作带积分余项的二阶 Taylor 公式，二阶交换子为[守恒二次导数](probe.md#半周二次型)中的局部型，代价 $C/s^2$。该幺正与 $\rho$ 对易，故即使实时间移动远大于 $t$，热范数也不损失。公式可先在能带截断上证明，使用[热范数截断](average.md#热权乘积)及三角不等式取回。

用 $Q=AB-B\mathcal R A$，则
$$
                Q=AB-B\sigma_1 A-\frac rs B\sigma_1 B-BE .
 \tag{3}
$$
按普通 $\omega$ 的循环恒等式，前两项均值抵消，$\omega(B\sigma_1 B)=\omega(B^2)$。因此 $\omega Q$ 是 $-(r/s)\omega(B^2)+O((r/s)^2)$。余项用[热权 (2)](average.md)，在任一固定的热范数中 $BE$ 也只付 $C(r/s)^2$。由[正下界 (2)](probe.md)，只要 $r/s$ 足够小，每区平均 $Q_i$ 的均值 $m_i=\omega Q_i$ 都满足
$$
                         c_1 r/s\le |m_i|\le C_1 r/s .
 \tag{4}
$$
各中心主项同号，所以不会在平均时消失。以下两种取尺均保证 $m_i^{-1}$ 受固定多项式上盖。

## 热时距内外要分开估计

若 $t^2\le r\le t$，取 $s=C_* t$，$C_*$ 足够大使 (4) 成立。此时 $\mathcal R A$ 本身仍在[片平均 (4)](average.md)的适用范围，实时间移动仅为 $O(t)$，空间移动也不超过 $s$。故**不截断** (3)，直接得
$$
        \|Q_i-m_i\|_{p,t;a}\le C_p s,\qquad
        \frac{\|Q_i-m_i\|_{p,t;a}}{|m_i|}
                                      \le C_p t^2/r .
$$
在[循环上盖 (3)](cyclic.md)取 $p\ge N$，余项取足够小，得 (1) 第一行。$0\le r\le t^2$ 只用酉性。这里若先把二阶 Taylor 余项逐片取绝对值，会在 $r$ 接近 $t$ 时丢掉所需高幂。

若 $t<r\le2t^{\delta/2}$，改取 $s=r^{2/3}$。此时 (3) 的前三项用[片平均](average.md#每组一片或两片)，最后一项用 (2) 及高阶 Hölder。得到
$$
        \frac{\|Q_i-m_i\|_{p,t;a}}{|m_i|}
                     \le C_p(s^2/r+r/s)\le C_p r^{1/3}.
$$
这里无须把实时间位移 $r/t$ 当成有界热时距。取 $p$ 充分大使 $p\delta/6\ge N$，得第二行的相应部分。

## 空间位移更大或有反射

$\det g=-1$，或 $\det g=+1$ 且 $\theta>t^{\delta/2}$ 时，在所选各纬带上的点到其像的距离至少 $c t^{\delta/2}$。取 $s=t^{3\delta/4}$，两测试都取 $A_n$，于是
$$
            Q=A_n^2-A_n\,\sigma_1(U_g A_n U_g^{-1})
                                +O_{p,a}(|\tau|/s)
$$
在固定热范数中成立。只对实时间作一次导数，用[导数上盖](probe.md)，其代价至多 $C t^{\delta/4}$。第二项的普通热均值由[分离片 (3)](average.md)是 $o(1)$，因为两片分离比趋于无穷且各自居中。第一项由[片方差 (2)](probe.md)严格正。两项的平均在任一固定热范数中偏离均值至多 $C_p s$，用[两片版本 (4)](average.md)。它允许某一中心的像贴近同区的另一枚中心。故取均值为 $m_i$ 后，(3) 型的乘积上盖每因子至多 $C_p t^{\delta/4}$，提高 $p$ 即可。

三段覆盖 (1) 的全部范围。每次先固定所需阶数及区域，后取 $t$ 足够小，时间或角度不由探针先行确定。上盖的机制是以多个相互分离的局部交换子检验同一条复迹，而非把复参数下的配分当成概率。
