# 两原子位置的点态下界与两次取样

ising-02（t17d），Lacia。接[两原子管 (1)–(9)](tube.md)的同一模型、实际切线 $X$ 与候选前提。补用 t16v [滑动界 (2)](../../20261211-tangent-uniqueness/rigidity/upper.md)（`176765b9`）及 t16w [二点极限的取法 (1)–(2)](../../20261211-conformal-locality/field/base.md)（`c9e92109`）中不要求伸缩律的部分。$K_X$ 是单位轴距归一的二点。记
$$
 \begin{gathered}
   B_X(a)=a K_X(a),\qquad
    D(r,w)=r\Lambda_{X,a_0}(r,rw),\qquad
      p_{r,w}=(1-w)\delta_{-wr}+w\delta_{(1-w)r},\\
    m_\epsilon(r,w)=\tau_X\{p:W_2(p,p_{r,w})<\epsilon\}.
 \end{gathered}
$$
$a_0$ 为接触参数。保留 $1/2<\alpha<\beta<3/4$ 的滑动界，在 $0<a\le b$ 有
$$
  c (b/a)^{2\alpha-1}\le B_X(a)/B_X(b)\le C(b/a)^{2\beta-1}.
$$
只用这一界，不将 $B_X(a)$ 换成幂函数。

## 一枚权重的倒数平均

设 $D$ 在正面积闭矩形 $R\times W\Subset (0,\infty)\times(0,1)$ 上无零点。则有常数 $C$，对每个 $r\in R$ 及充分小的 $\epsilon$，
$$
 \boxed{\qquad
     \int_W \frac{\epsilon^3}{B_X(\epsilon)^2 m_\epsilon(r,w)}\,dw
                    \le C .
       \qquad}                                                       \tag{1}
$$
这里及下文的常数可依赖 $X$ 和矩形。首先，有一个保留二点读数的[两原子管 (1)](tube.md)。
$$
       \tau_X(T_U(\epsilon))\ge c_{X,U} B_X(\epsilon)^{-2}
             \qquad\text{若 }D|_U\not\equiv0 .                       \tag{2}
$$
为证，将 t16w [两横窗 (2)–(3)](../../20261211-conformal-locality/shellflux/pair.md)（`f71d2cad`）在正时间间距 $2a$ 的跨侧每份配对按
$$
     \int_\mathbb R K_X(\sqrt{4a^2+t^2})\,dt
               \le C B_X(a)\sum_{j\ge0}2^{(1-2\alpha)j}
               \le C' B_X(a)
$$
上盖。中心化和原侧配对费用有界，$B_X(a)$ 在 $0<a\le1$ 有正下界。因此 $K_*\le1/a$ 的波范数上盖改为 $C B_X(a)\|\eta\|_2$。更高带按 $B_X(2^{-j}a)\le C2^{(2\beta-1)j}B_X(a)$ 求和，[前稿 (3)、(8)](tube.md) 的 $\epsilon^{-\theta}$ 均可换成 $B_X(\epsilon)$。前稿 (9) 以下即给 (2)。

核对 (1)。将矩形略扩大再分片，可令 $D$ 恒号且模有共同正下界，并可固定前稿的两端区间 $I<J$、共同的 $y$ 小窗及 $f$，在所有 $r\in R,\ w\in W$ 及小余量上使 $y,y+r$ 各在 $I,J$ 内部，$Y=y+rw$ 位于两区间之间且 $f(Y)=1$。取非负实光滑
$$
      \eta(y,z)=a(y)b((z-y-r)/h),\qquad
              h=\delta,\quad k=\delta^2 .
$$
两窗固定，首窗支在上述 $y$ 小窗，后窗支在 $(-1,1)$，积分都正。$\|\eta\|_2\le C\sqrt h$。在 $W$ 上取间距 $k$ 的中心网，使宽 $k$ 的小格覆盖 $W$，两端允许少量超出。给中心编号染固定种颜色，同色的 $|w-w_i|\le k$ 互不相交。固定一色。取 $\psi$ 实光滑非负，支在 $(-1,1)$，在零附近为一，任取 $c_i\ge0$。前稿 (5)–(8) 中用
$$
    \Psi(x_1,x_2,a_2)=\chi_I(x_1)\chi_J(x_2)
          \psi_0((x_2-x_1-r)/h)\sum_i c_i\psi((a_2-w_i)/k).
$$
$\chi_I,\chi_J$ 紧支于 $I,J$，在所用端点取一。$\psi_0$ 紧支于 $(-2,2)$，在 $[-1,1]$ 取一。由于同色支撑分离，用前稿 (6) 分项估计 $|F|^2+\delta^2\Gamma_F$ 时逐项付 $C c_i^2$，常数与格数和系数无关。送前稿的坐标截断到无穷后，由 (9) 各项只读
$$
     W_2(p,p_{r',w'})\le\delta,\qquad |r'-r|\le 2h,\quad
                                     |w'-w_i|\le k .
$$
将两原子的共同质量移到对应位置，剩余质量最多 $|w'-w_i|$ 需跨团，故在所用紧片
$$
   W_2(p_{r',w'},p_{r,w_i})\le C(|r'-r|+\sqrt{|w'-w_i|}).
$$
因此上述集合在 $W_2(p,p_{r,w_i})<C_0\delta$ 中。记 $m_i=m_{C_0\delta}(r,w_i)$。由前稿 (8) 得
$$
       h k\sum_i c_i
             \le C B_X(\delta)\sqrt h
                          \left(\sum_i c_i^2 m_i\right)^{1/2}.
$$
先取单项可知各 $m_i>0$，再取 $c_i=1/m_i$，得
$$
             \sum_i k\,\frac{\delta^3}{B_X(\delta)^2 m_i}\le C .
$$
各色相加。将球半径再扩大固定倍，可将每格中心换成格内任意一点。令扩大后的半径为 $\epsilon$，用滑动界得到 (1)。

## 点态推论

对上述每个固定 $r$，几乎处处的 $w\in W$ 满足
$$
   m_\epsilon(r,w)\ \gtrsim_{X,R,W}\
     \frac{\epsilon^3}{B_X(\epsilon)^2\log^2(2/\epsilon)}
      \ \gtrsim_{X,R,W}\
     \frac{\epsilon^{1+4\beta}}{\log^2(2/\epsilon)}
                \qquad (\epsilon\downarrow0).                       \tag{3}
$$
下界从哪一尺度开始可依赖 $r,w$。确实在 $\epsilon=2^{-n}$ 对 (1) 用 Markov，不等号中的倒数超过 $n^2$ 的集合可和。Borel–Cantelli、球的单调性及滑动界即给 (3)。也可只取单项，无例外地得到 $m_\epsilon(r,w)\gtrsim\epsilon^5/B_X(\epsilon)^2$。由 t16w [线段公式 (1)](../../20261211-conformal-locality/light/single.md)（`bb97a01b`）的实解析性，若 $D$ 不恒为零，在整个开带几乎处处有 (3)。故要走到完整 C，仍在[前稿末节](tube.md)的候选链条下，只须在每枚实际切线上找一块正面积可测参数集，在其上沿任意依点而定的趋零列有 $m_\epsilon(r,w)=O_{r,w}(\epsilon^4)$ 即可。这里 $1+4\beta<4$ 是严格的。

## 少用一次剖面信息

另一条检验只用两次位置取样。给定任意离零开区间 $I_0\Subset\mathbb R^\times$，取非零 $g\in C_c^\infty(I_0)$。在 $p$ 的谱上以 $p(g)$ 表示内部读数，取 $Z$ 的局部截断定义
$$
    H_g(q)=\int |p(e^{iqx}g)|^2\,d\tau_X,\qquad
    N_{I_0}(\epsilon)=
      \int (p\otimes p)\{x,y\in I_0:|x-y|<\epsilon\}\,d\tau_X .
$$
二者有限。确实 $p(I_0)\le C\Lambda^2$，而 $\tau_X(\Lambda>L)\lesssim1/L$ 来自前稿所用长度尾。若 $D\not\equiv0$，则
$$
   \boxed{\qquad
       H_g(q)\gtrsim_{X,g} B_X(1/|q|)^{-2},
       \qquad
       N_{I_0}(\epsilon)\gtrsim_{X,I_0} B_X(\epsilon)^{-2}.
        \qquad}                                                     \tag{4}
$$
第一式在充分大的每个 $|q|$ 成立，不需频率平均。事实上可选小开矩形 $U$，使每个 $p_{r,w}$ 的一枚原子均落在 $|g|\ge c$ 的紧集上，质量大于 $c$，另一枚在异号半轴。由于 $D$ 实解析，在 $U$ 不恒为零。对 $p\in T_U(\delta)$，按 Lipschitz 界有
$$
       |p(e^{iqx}g)-p_{r,w}(e^{iqx}g)|
                                  \le C_g(1+|q|)\delta
$$
对至少一组 $(r,w)\in U$ 成立。取 $\delta=c_g/|q|$，$c_g>0$ 充分小，(2) 给第一式。第二式对 $W_2$ 耦合用 Chebyshev，$p$ 在该原子 $C\delta$ 邻域的质量至少 $c/2$，$C$ 固定足够大。两次独立取样都落到那里，再用 (2) 即可。

故在每枚实际切线上，只须有一个上述非零窗和一列无穷大频率使 $H_g(q)=O_g(1/|q|)$，或有一个区间和一列趋零尺度使 $N_{I_0}(\epsilon)=O_{I_0}(\epsilon)$，即可在同一前提下推出 C。举例说该区间的二次取样测度有局部有界密度便够用，区间可再缩小。这一检验包含对角原子。07 [同号比值 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/chart/stationary.md)（`278afd08`）在不同平均条件下只给离对角的正则性，不能用来支付 (4) 所需的对角上界。本稿没有在实际模型中建立上述任一种充分条件。
