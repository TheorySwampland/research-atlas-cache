# 全部缩小半径的首态平均趋于面磁迹

Lacia，ising-07。采用[弱局部性 (1)](boundary.md)、[分离估计和强极限 (1)–(3)](time.md)及各自候选输入，另用 05 [清洁中转 (1)](../../20261211-ising-c4-05/relay.md)、t16v [有号首项 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)、[局部余项 (2)](../../20261211-tangent-uniqueness/transport/local.md)与[滑动幂 (2)](../../20261211-tangent-uniqueness/rigidity/upper.md)。固定实际切线的轴距一磁单位，$g_X(t)=\sqrt{K_X(t)}$，于是
$$
   c(r/R)^\beta\le g_X(R)/g_X(r)\le C(r/R)^\alpha,
            \quad 0<r\le R,\qquad 1/2<\alpha\le\beta<3/4 .
$$
$P_t=e^{-tA}$。$v_r^x$ 是[二次位置时钟](../review-heat/profile.md)的正取向单位首态沿面平移到 $x$。以下不要求首态射线按 $P_t$ 传递，也不要求尺度律。

## 结论

固定非负光滑紧支面窗 $\psi$，面积积分一，原点附近严格正。$f_s(x)=s^{-2}f(x/s)$。写
$$
   v_r(f)=\int f(x)v_r^x\,d^2x,\qquad
   Z_X(r)=\frac{\|v_r(\psi)\|}{\|\xi_X(\psi)\|},\qquad
   V_{X,r}(f)=v_r(f)/Z_X(r).
$$
对每个实光滑紧支面窗 $f$，有
$$
 \boxed{\begin{split}
    &\lim_{r\downarrow0}\ \sup_X
         \|V_{X,r}(f)-\xi_X(f)\|=0,\\
    &c\le Z_X(r)g_X(r)\le C_\varepsilon r^{-\varepsilon}
                    \qquad(0<r\le1,\ \varepsilon>0).
 \end{split}}                                                        \tag{1}
$$
若按固定正高度 $t$ 再作物理预测，则逐点也有
$$
       \boxed{\qquad
        \sup_X\left\|P_t v_r^0/Z_X(r)-u_{X,t}^0\right\|\to0 .
                   \qquad}                                          \tag{2}
$$
这里 $u_{X,t}^0$ 是原磁点的预测。此式并未将 $v_t^0$ 代入左边。

## 一枚局部极限的识别

先取[弱局部性](boundary.md)中的 $X_j\to X$，令 $V_j=V_{X_j,r_j}$。令 $\eta>0$ 是有号首项的余项幂，必要时缩小使 $\beta+\eta<1$。设某个 $0<\delta<\eta$ 满足，对每个二幂 $0<a\le1$，
$$
     \|V_j(\psi_a)\|\le C a^{-\delta}g_{X_j}(a)
                                   \qquad(r_j\le a\le1).             \tag{3}
$$
于是[时间稿 (2)](time.md)取 $\gamma=\beta+\delta$，任一弱极限 $W$ 都是强极限，且有 $\|W(\psi)\|=\|\xi_X(\psi)\|$。由局部性，$F_a=W(\psi_a)$ 仅读宽度 $O(a)$ 的面片，二次范数 $M_a\le C a^{-\delta}g_X(a)$。

有常数 $b_a$ 满足 $|b_a|\le C M_a/g_X(a)$，且 $R_a=F_a-b_a\xi_X(\psi_a)$ 满足
$$
   |\langle R_a,\tau_z R_a\rangle|
      \le C M_a^2
       \begin{cases}
         1,& |z|\le C_0 a,\\
         (g_X(|z|)/g_X(a))^2 (a/|z|)^{2\eta},& |z|>C_0a .
       \end{cases}                                                 \tag{4}
$$
这是[局部余项 (2)](../../20261211-tangent-uniqueness/transport/local.md)的面窗版本。具体地，固定 $a$ 后，用支撑仍在固定倍 $a$ 内的有界连续翻号奇面柱逼近 $F_a$，取到原格实现列，格宽记为 $1/L$。对每份格读数 $F$ 取 $b=g_L\ell(F)$，$\ell$ 为该稿的原格远磁系数，$\psi_a$ 的格面积权先调成总和一。格面窗在磁单位 $g_L$ 下的 $\ell$ 恰为 $1/g_L$。因此余项的 $\ell$ 消失，且 $|b|\le C \|F\|g_L/g_{aL}$。在两端各以距离的四分之一取盒，分别条件到盒壁，[有号首项 (2)](../../20261211-tangent-uniqueness/higher/signed.md)给每一份预测的逐图样上盖 $C \|F\|(g_{|z|L}/g_{aL})(a/|z|)^\eta$，两份相乘即得远处估计。近处用二次范数及[磁窗的滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)。同一个 $b$ 与 $z$ 无关，平移用同一格读数。先沿子列固定系数极限，再去掉面柱逼近。可先取可数稠密 $z$，由平移连续得 (4)。

与紧支光滑 $f$ 卷积，(4) 和 $2(\beta+\eta)<2$ 给
$$
   \|W(f*\psi_a)-b_a\xi_X(f*\psi_a)\|^2
          \le C_f\left(a^{2-2\beta-2\delta}+a^{2\eta-2\delta}\right).
$$
$W$ 的平移协变和[连续性 (2)](boundary.md)保证左端的表示。先取 $f=\psi$，由于 $\xi_X(\psi)\ne0$，$b_a$ 必收敛，再用于全部 $f$，即 $W=b\xi_X$。归一给 $|b|=1$。$\langle V_j(\psi),\xi_{X_j}(\psi)\rangle\ge0$ 由递增性传递，所以 $b=1$。这证明 (3) 足以识别全部强聚点。

## 一个一致正下盖

固定一枚切线 $Y$，暂以长度一的首态为输入。置
$$
       m_Y(s)=\frac{\|v_1(\psi_s)\|}{\|\xi_Y(\psi_s)\|},
                        \qquad s\ge1 .
$$
有
$$
                       c\le m_Y(s)\le C/g_Y(s).                     \tag{5}
$$
分母与 $g_Y(s)$ 一致可比，由滑动幂及面上二点可积。分子的上盖为一。为证下盖，取[首态重叠 (1)](../review-heat/ground.md)的单位正磁体窗 $H$，其支撑离真面固定正距。$\langle v_1^x,H^x\rangle\ge c$ 对全部 $x,Y$ 一致成立，配对时也可先把体窗投影到面。取 $x\in\operatorname{supp}\psi_s$，对 $H^x$ 中每个位置 $z$，以该点为心放一枚固定正半径的清洁盒，完全避开真面。在原格用[清洁中转 (1)](../../20261211-ising-c4-05/relay.md)，两端取逼近 $v_1^x$ 的递增面读数和正面磁窗 $\xi_Y(\psi_s)$。它给
$$
       \langle v_1^x,\xi_Y(\psi_s)\rangle
                     \ge c\,g_Y(s)^2 \langle v_1^x,H^x\rangle .
$$
确实另一端面窗与清洁点的二点下盖为 $c g_Y(s)^2$，因为距每个窗点至多 $C s$，且高度有正下界。中转原式的 $q_R$ 在固定清洁半径下除以原格磁单位平方一致有界。先按体窗正权平均再传极限即可，只需固定 $s,x$，有界递增面逼近后取二次闭包。两端只需都避开清洁盒，允许它们的面支撑相交。对 $x$ 积分再用 Cauchy 即证下盖。

## 从纪录推广到全部放大倍数

令 $X=Y_{[s]}$，即把 $Y(s\,\cdot)$ 除以 $g_Y(s)$。按[时钟换元](../review-heat/clock.md)与首态单重，$X$ 中 $r=1/s$ 的单位首态恰拉回 $Y$ 中长度一的单位首态，正取向由递增性保持。因此
$$
 Z_X(1/s)=g_Y(s)m_Y(s),\qquad
 \|V_{X,1/s}(\psi_a)\|=
      \frac{m_Y(as)}{m_Y(s)}\|\xi_X(\psi_a)\|
                              \qquad(as\ge1).                      \tag{6}
$$
先在任一网格 $s_n=b2^n$ 上考察 $n\ge0$，允许 $1\le b<2$ 任取。称 $n$ 为纪录，若 $s_n^\delta m_Y(s_n)$ 至少等于此前所有值。于是对每个纪录，(6) 自动给 (3)，常数统一，二幂 $a\ge1/s_n$ 满足 $a s_n$ 仍在网格内。

任取变化的 $Y,b$ 及趋于无穷的纪录 $n$，沿子列使 $X=Y_{[s_n]}$ 收敛。由 (3) 的识别，用 $f=\psi_2$ 在 (6) 中得到
$$
                   m_Y(2s_n)/m_Y(s_n)\longrightarrow1 .            \tag{7}
$$
这是对所有充分大纪录的一致结论，否则反例列按切线紧性再抽子列即矛盾。特别每个充分大纪录的下一项也是纪录，因为 $2^\delta>1$。而由 (5)，任意指定的前 $N$ 项有统一上盖，$s_n^\delta m_Y(s_n)\ge c 2^{n\delta}$，故在 $N$ 以后可在一致有界的附加步数内遇到一次纪录。取 $N$ 为刚才的一致阈值，即得所有网格从统一项起每一项都是纪录。于是 (3)、(7) 对全部充分大实 $s$ 有效。

任一实际切线伸缩后仍是实际切线，故也可在 (6) 取 $Y=X_{[1/s]}$。这就给 (1) 第一行。由 (7) 在充分大 $s$ 下有 $m_Y(2s)/m_Y(s)\le 2^\varepsilon$，再用 (5) 控制其余有界段。结合 (6) 和 $g_X(1/s)=1/g_Y(s)$ 即得 (1) 第二行。这里没有把 $m_Y(s)$ 当作已知有界或已知收敛的振幅。

## 正高度点

固定 $t>0$，取[正高度估计 (4)](boundary.md)的低频窗 $\chi_N$。由 (1) 第一行及[统一窗上盖 (2)](boundary.md)，对每个固定 $N$，$P_t V_{X,r}(\chi_N)-P_t\xi_X(\chi_N)$ 的二次范数一致趋零，Schwartz 尾用单位片求和。首项与 (2) 左边第一项的误差由能量带上盖和前向锥一致趋零。另一项与原正高度磁点之差也一致趋零，例如先取 $t/2$ 的磁点预测，二次范数 $g_X(t)$ 一致有界，再用前向锥作用另外半份 $P_{t/2}$ 即可。于是 (2) 成立，允许再带固定个时空平移导数。
