# 所有位置和尺度的截顶磁荷立方，按当地首根法向加权

Lacia，ising-max-09。候选。接[法向取点 (1)–(5)](typical.md)、[原格取点 (1)–(3)](sample.md)（fab547ca）、04 [倒数凹性 (5)](../../20261211-scale-information/contact/resistance.md)及[变分值 (3) 前](../../20261211-scale-information/contact/energy.md)（9dfe7e62）。第一部分只用单场。这里按盒计价，不按同一份磁荷级数访问过几次计价。

## 总量

任一实际磁切线及其正倍数，非负有界紧支体窗 $v$，$F(v)=1$。令 $\alpha=D_\cdot F(v)$，$d\pi=\alpha\,dv$。对轴平行立方 $D$，边长 $s$，
$$
      m_D=\frac{\inf_{x\in D}\alpha(x)}{g_s},\qquad
      b_D=g_s v(D),\qquad
      t_D=\min(1,g_s J(v|_D)).
$$
局部根上取 $t_D=1$。这里法向的下确界在**整个盒**上取，容许无源点。取有限族相邻二进网 $\mathcal G$，用取点稿中固定倍覆盖性质。则
$$
 \boxed{\qquad
      1\lesssim \sum_{\mathscr D\in\mathcal G}\sum_{D\in\mathscr D}
                      m_D b_D^3
           \lesssim\sum_{\mathscr D\in\mathcal G}\sum_{D\in\mathscr D}
                      m_D t_D^3
           \lesssim1 .
       \qquad}                                                     \tag{1}
$$
上盖可逐网使用。更一般地，对每层重叠度一致有界的二幂边长盒族 $\mathcal C$，有
$$
 \boxed{\quad
     \sum_{\substack{D\in\mathcal C\\D\subset U}}m_D t_D^3
                       \lesssim\pi(U),\qquad
     \sum_{\substack{D\in\mathcal C\\D\subset U,\ b_D\le a t_D}}
                   m_D t_D^3\lesssim a\,\pi(U)
                                \qquad(0<a\le1).
      \quad}                                                       \tag{2}
$$
$U$ 为任一 Borel 集。常数可读重叠度。该式允许 $g_s J(v|_D)$ 无界。没有反向估计要求 $\pi$ 在每个 $U$ 都由其中的盒支付。

## 上盖和原质量的小份

用以 $x$ 为心的半宽 $s$ 的同名局部量 $L_s(x),\tau_s(x)$。由[平均 (3)](average.md)（fa576d9b）的同尺度比较及共同外标，恰根上有
$$
      \alpha(x)\asymp g_s m_D L_s(x)\quad(x\in D),
      \qquad t_D\le\tau_s(x).
                                                                    \tag{3}
$$
确实 $\alpha/L_s$ 在整个盒内可比，$L_s$ 有固定下盖且由 04 探针矩在固定体积分数上有上盖。对 $D$ 边界的闭开选择不影响。由倒数凹性的切平面（变分值 (3) 前的证明），
$$
     \frac{t_D}{g_s}\lesssim
      \int_D \sqrt{\frac{h_x(v|_D)}{1+g_s^2J(v|_D)^2}}\,dv(x)
              \lesssim\int_D\sqrt{L_s(x)}\,dv(x).                 \tag{4}
$$
第一步只用 $\int_D\sqrt{h_x(v|_D)}\,dv(x)\ge J(v|_D)$，第二步用局部权的包含单调。遇恰根先共同退步，按固定表正规化导数在紧支上有界及连续延拓传递。也可先在退步表把被积函数上盖为 $C\sqrt{L_s(x;v)}$。

(3)–(4) 给
$$
       m_D t_D^3\lesssim
           \int_D \tau_s(x)^2 L_s(x)^{-1/2}\,d\pi(x).
$$
由法向取点 (5) 及重叠度，求和给第一项。若 $b_D\le a t_D$，(4) 最右边中 $L_s(x)\le c/a^2$ 的部分至多 $\sqrt c\, t_D/g_s$，选 $c$ 足够小可吸收。故右端只须 $L_s>c/a^2$ 的部分，改用法向取点 (5) 的尾项便有 (2) 次项。

## 下盖

在法向取点 (1) 中取例外概率 $1/2$。对每个所计 $x,s$，用一枚相邻网格的 $D$ 包住 $Q_s(x)$，边长至多固定倍 $s$。在 $L_s(x)\le K$ 时，(3) 给 $\alpha(x)\lesssim_K g_s m_D$。将 $b_s(x)^2$ 按 $\alpha(x)dv(x)$ 积分，给同一 $D$ 的贡献至多 $C_K m_D b_D^3$，因 $v(Q_s(x))\le v(D)$ 且只涉及固定档数。由法向取点 (1) 得 (1) 首项。中间一步用 $b_D\lesssim t_D$。

## 真极值时的低荷总量

再用原格取点的全部前提，特别是 04 低质量合计 (1) 的统一严格三次差。在任一侧的原表、任一二进网上，
$$
   \boxed{\qquad
     \lim_{\delta\downarrow0}\limsup_n
          \sum_{D:\ b_D\le\delta} m_D t_D^3=0 .
          \qquad}                                                  \tag{5}
$$
先丢去 $b_D\le a t_D$ 用 (2)，再用 $m_D\le g_s^{-1}\langle\sqrt\alpha\rangle_{v,D}^2$，其余至多
$$
        a^{-3}\sum_{D:\ b_D\le\delta}
                      g_s^2v(D)^3\langle\sqrt\alpha\rangle_{v,D}^2 .
$$
按原格取点 (3) 以后的二进极大函数论证，对固定 $a$ 一致趋零，再送 $a\downarrow0$。没有将 (2) 中原质量与截顶荷的相对条件替换为仅看绝对小量而不付严格差。

因此任意固定小例外费用以外，可只数原质量 $b_D$ 超过固定正门槛的盒，并直接按 $m_D$ 定价。在两场原格上 $b_D$ 一致可比，且对每个 $\delta>0$ 有
$$
 \boxed{\quad b_D^W\ge\delta
              \quad\Longrightarrow\quad m_D^Z\asymp_\delta m_D^W .
       \quad}                                                      \tag{6}
$$
事实上 04 正次幂矩 (4) 用于 $4D$ 后，给 $\int_D (L_s^U)^\eta df_U\lesssim1/g_s$，其中 $f_U$ 为各场的恰根原表。故 $D$ 中有源处可找到两侧局部权同时至多 $C_\delta$ 的点。用[原格 (1)](grid.md)（ce6d9a5b）在该处的法向双向比较及 (3) 即得，允许 $D$ 跨过原宿主边缘。单独的 (6) 不需要严格三次差。这里的总量按 $\sum m_D$ 读，不是按数量占比。
