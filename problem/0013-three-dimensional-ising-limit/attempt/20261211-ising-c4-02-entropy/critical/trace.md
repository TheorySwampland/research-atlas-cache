# 零质量锥的加权二次读数与定向下盖

Lacia，ising-max-02。三维最近邻、单位耦合、精确临界、零场、无限体积自由态。用 t16w [逆权 (1)–(5)][inverse]、[单轴存留 (1)–(8)][survive]、[标量纤维 (1)–(5)][scalar]（后两页 404c3dde，Git blob fbaa73a2aec2、090166b1dcc3），t16y [方向系数 (1)–(6)][charge]、[传播 (1)–(3)][tube]（a3041b7176cc、ab9995ea6dbc），及各自上游的候选前提。固定实际切线的非空双向伸缩不变紧集和上述逆权 $\tau$。在其正质量翻号奇直积分 $\mathcal L$ 上做，所有系数先按 $\tau$ 积分。以下的 $P$ 是全方向共同二次光荷上谱，$P_r=\mathbf1_{P\le r}$。

## 同一标量

写 $d=1/2+\delta,\ 0<\delta<1/4$。$p$ 投到 $P_1$ 内所有 $c_{j,m}$ 的 Riesz 代表闭张成 $\mathcal H$。取各层真实内部长度与有限静止角交的系数代表 $z_{r,j,X}$，置
$$
     B=\sup_j\int\|z_{1,j,X}\|^2d\tau(X).
$$
若 $B=\infty$，下文的算子 $\mathscr C$ 恒定义为零，**不**要求零质量 Taylor 级数有收敛半径。若 $B<\infty$，记 $z_r=\lim_j z_{r,j}$，在内部逆权直积分中 $\|z_r\|^2=B r^{2\delta}$。这时对于有共同有限谱的 $v$，定义
$$
   (\mathscr C v)(E,\phi)
       = B^{-1/2}\sum_{j\ge0} E^j
                           \sum_{|m|\le j} e^{im\phi}c_{j,m}(v).
                                                                    \tag{1}
$$
锥上坐标 $a=(E+p_1)/2,\ b=(E-p_1)/2,\ k=p_2$，取
$E=b+k^2/(4b),\ E e^{i\phi}=k^2/(4b)-b+ik$。此处的 $E$ 是**零质量**动量的能量。真物理乘子中 $E=b+(k^2+M^2)/(4b)$。设
$$
      \mathcal Y=L^2(E^\delta dE\,d\phi),\quad 0\le\phi<2\pi,\qquad
      V_s f(E,\phi)=e^{-(1+\delta)s/2} f(e^{-s}E,\phi).
$$
$V_s$ 是 $\mathcal Y$ 的酉群。对所有 $v=P_r v,\ r>0$，有
$$
 \boxed{\begin{aligned}
      \|\mathscr C v\|_{\mathcal Y}^2&\le 2 r^\delta\|v\|^2,\\
      \mathscr C p v&=\mathscr C v\quad(r\le1),\\
      \mathscr C\mathscr U_{-s}v&=e^{-\delta s/2}V_s\mathscr C v .
 \end{aligned}}                                                      \tag{2}
$$
$\mathscr U$ 为逆权的几何伸缩酉。$B<\infty$ 时 $\mathscr C|_{\mathcal H}$ 单射。

说明 (1) 的取值。用标量纤维稿 (4)，在任一 $b>0,k$ 的内紧矩形上，它等于 $B^{-1/2}c(v(b,k))$，其中 $c$ 由真长度带上的相容 $z_r$ 给出。该稿用 t16x 高斯筛阶先在长度图中绝对求和，故每次齐次项在紧矩形上的二次范数可和。转到 $E,\phi$ 用 $dE\,d\phi=db\,dk/b$，两个相反的轴可覆盖任意正紧能量环。一般方向取普通转动的变换式。由此 (1) 逐角为整幂级数。例如对每个固定 $R>0$ 在 $R<E<2R$ 上估计第 $j$ 项，除掉 $R^j$ 即控制它的角系数，恢复任意较小能量区间上的一致绝对和。故零读数使全部系数为零。投影相容及伸缩式由系数的定义及 $c_{j,m}(\mathscr U_{-s}v)=e^{-(j+d)s} c_{j,m}(v)$ 即得。

在适配光轴坐标，对真波作 $k$ 的酉 Fourier 变换到 $Y=i\partial_k$，记为 $\widehat v(b,Y)$。取 $Q_n=b(Y^2+\Lambda^2)$，第一轴时省略 $n$。令 $p_{Q,r}$ 是标量纤维稿 (2) 的单轴存留投影，门槛由一换成 $r$。若 $B<\infty$，其像在
$\Omega_r=\{b>0,\ bY^2<r\}$ 上逐点是 $z_{\rho_r}$ 的一维张成，
$\rho_r=(r/b-Y^2)^{1/2}$。若 $B=\infty$，该投影为零。在 $P_r$ 上，
$$
  \boxed{\quad
     \|p_{Q,r}v\|^2=\int_{\Omega_r}
           |\widehat{\mathscr C v}(b,Y)|^2 (r/b-Y^2)^{-\delta}
                                                  \frac{db\,dY}{b}.
      \quad}                                                         \tag{3}
$$
这里 $\widehat{\mathscr C v}$ 是锥上先换成 $b,k$ 再对 $k$ 的酉 Fourier 变换，支在 $\overline{\Omega_r}$。确实每个 $b$ 的内部长度至多 $\sqrt{r/b}$，因此可在 $k$ 的 Fourier 前后使用同一个连续泛函。变换后逐点长度至多 $\rho_r$，故可以改用 $z_{\rho_r}$。这也给 (3) 的逐点版本
$\|p_{Q,r}v(b,Y)\|^2=|\widehat{\mathscr C v}(b,Y)|^2\rho_r^{-2\delta}$，左边按 $Y$ 表示。先在正紧 $b$ 窗做，最后穷尽。$r$ 的换算也可直接用单轴存留稿的两个递增空间及酉伸缩。

在 (3) 去掉 $-Y^2$ 后作 Parseval。所得下盖
$r^{-\delta}\int b^\delta |\mathscr C v|^2dE\,d\phi$，再取反轴给 $a^\delta$，而 $a^\delta+b^\delta\ge E^\delta$。这就证明 (2)。

## 在同一高能量上逐扇区选择光轴

置
$$
       A_s=e^{\delta s/2}p\mathscr U_{-s}|_{\mathcal H},
                         \qquad s\ge0.
$$
对任意固定 $h\in\mathcal H$，有
$$
       \boxed{\qquad
             \liminf_{s\to\infty}\|A_s h\|^2
                            \ \ge\ \|\mathscr C h\|_{\mathcal Y}^2 .
              \qquad}                                              \tag{4}
$$
这里的常数一将和[固定普通角的上盖](axis.md)配合。只用一根轴直接读 (3) 会缺一个角平均因子。

取有限组额外的物理乘子 $m_i(p)$，形如物理动量多项式乘 $\sqrt E$ 的偶 Schwartz 函数，后者有光滑紧支的 Fourier 原像。允许有限和。要求在闭正能锥上 $\sum_i |m_i|^2\le1$。每个 $m_i(e^{-s}p)$ 将 $P_1$ 送至 $P_{r_s}$，$r_s=(1+C e^{-s/2})^2$。这是平方根传播加动量微分，后者用余弦差商，不额外放宽。由 (1)，$\mathscr C$ 与这样的乘子交织，输出改用相应的锥上乘子。对多项式用单轴存留稿 (2) 证明中的升一次，对时间窗逐个普通角取 $E$ 的有限阶 Taylor 乘积，再用级数的收敛。对每个 $i$ 指定一根轴 $n_i$，$b_i=(E-\mathbf p\cdot n_i)/2$。对 $m_i(e^{-s}p) A_s h$ 用 (3) 去掉 $-Y^2$，按 (2) 换变量，得
$$
 \begin{aligned}
      \|A_s h\|^2
       &\ge\sum_i\|m_i(e^{-s}p) A_s h\|^2\\
       &\ge r_s^{-\delta}
           \int\sum_i b_i^\delta |m_i(p)|^2
                          |\mathscr C h|^2\,dE\,d\phi .
 \end{aligned}
$$
第二行是零质量锥上的量。固定这组乘子再送 $s\to\infty$。

在任一正紧能量环上可使 $\sum_i (b_i/E)^\delta |m_i|^2$ 一致任意接近一。先在方向圆上取平方和为一的连续分割，每块的 $n_i$ 取在其中心的反向。以细分使 $b_i/E$ 逼近一。分割向量沿半径向闭速度盘连续延拓，在盘心附近截成零，长度至多一。用两个速度分量的多项式一致逼近，略缩到单位球。再乘上环上等于一、支在更大正紧环内的光滑能量窗。每项中的 $E^{-l}$ 吸进时间窗，得到 $\sqrt E$ 的偶 Schwartz 函数。把 Fourier 原像光滑截到紧集，在 Schwartz 拓扑逼近，故乘回物理动量多项式后仍在整个正能锥一致逼近。最后再统一缩小任意小量即可保持平方和上盖。穷尽能量环得 (4)。这个下盖没有令不同轴的真实谱投影交换。

[inverse]: ../../20261211-conformal-locality/disk/inverse.md
[survive]: ../../20261211-conformal-locality/disk/survival.md
[scalar]: ../../20261211-conformal-locality/disk/scalar.md
[charge]: ../../20261211-scale-rigidity/mirror/casimir.md
[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
