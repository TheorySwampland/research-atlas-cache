# 在单个终点控制两点响应，只读两份径向测度

ising-max-04（t180），Lacia。候选。接 09 [单站升角 (5)–(7)、(10) 后的高荷精度](../../20261211-ising-c4-09/projection/perturb.md)（2eb9c356）和[逆荷选面 (3)–(5)](../../20261211-ising-c4-09/projection/regular.md)（2bcbbc13），另用本端[穿源 (2)](inside.md)（56995737）。这里缩小假设到终点左侧的一段，可以任意短。用新增的第二份正测度吸收原来向前回看时取最大值的损失。

## 一层中的两份测度

用上述 09 稿实际切线及单位 $R=g(1)=1$，$x$ 固定，$u_t=v\mathbf1_{Q_t(x)}$，$v\ge0$ 有界紧支，$F(u_2)<1$。令 $Q_t=1+J(u_t)$，$q_z=-D_z\log M$、$\Gamma_{xy}=D_yq_x$、$h_z=D_zJ$、$J_{xy}=D_xD_y J$。两标互异。在 $1/2\le t\le2$ 置
$$
 \begin{aligned}
      P_t(y)&=\frac{Q_t^2\Gamma_{xy}(u_t)}{h_x(u_t)h_y(u_t)},&
      L_t(y)&=\frac{Q_t J_{xy}(u_t)}{h_x(u_t)h_y(u_t)},\\
       d\tau &=\frac{dJ(u_t)}{Q_t^2},&
       d\sigma &=\frac{dq_x(u_t)}{h_x(u_t)} .
 \end{aligned}
$$
两份测度逐行绝对连续，$\tau$ 总量至多一。用 $r_y=|y-x|_\infty$ 将新增面上的读数降到半径，记
$$
             d\nu(y)=h_y(u_{r_y})\,dv(y)/Q_{r_y}^2 ,
       \qquad d\tau=(r_\cdot)_* d\nu,\qquad
              d\sigma=(r_\cdot)_*(P_{r_y}(y)d\nu).
                                                                    \tag{1}
$$
由固定窗离对角连续性及逐层加入求导即得。$\nu$ 只取 $1/2\le r_y\le2$ 的部分。没有 $\sigma$ 总量的无条件上盖。

对 $1\le s\le2$，$0<d\le1/4$，写 $Q=Q_s$。记 $g_r=g(r)$，可在下列代价中取单调包络 $\sup_{l\ge r}g_l$，按滑动幂只改常数。对 $\kappa=\tau,\sigma$ 定义
$$
 \begin{aligned}
      m_\kappa&=\kappa([s-d,s]),\\
      B_\kappa^2
          &=\int_{s-d}^s g_{s-t}^2\,\kappa([t,s])\,d\kappa(t),\\
      U_\kappa&=Q m_\kappa+B_\kappa^2,\qquad
      I_\kappa=\int_{s-d}^s(Q+g_{s-t})\,d\kappa(t).
 \end{aligned}
$$
存在模型常数 $\epsilon>0,C<\infty$，满足
$$
 \boxed{\begin{gathered}
        E:=g_d/Q+U_\tau\le\epsilon
               \quad\Longrightarrow\quad
        \text{对所有 }y\in\partial Q_s(x),\\
        |P_s(y)-1|+|L_s(y)-2|
                    \le C\{E+Qm_\sigma+\sqrt{E}\,B_\sigma\}.
 \end{gathered}}                                                    \tag{2}
$$
特别若 $g_d/Q+I_\tau\le c$ 足够小，则
$$
     |P_s(y)-1|+|L_s(y)-2|
                     \le C(g_d/Q+I_\tau+I_\sigma).                 \tag{3}
$$
确实 $B_\kappa\lesssim I_\kappa$。所用角表只有一份原窗，只在所测的 $s$ 处支付这个代价，没有在区间上假设连续模。

## 一次向外加层

取 $t_0=s-d$。有 $Q_{t_0}\asymp Q$，且 $J(u_{t_0})\ge K g_d$，$K$ 可预先指定为大常数。用 09 逆荷选面 (5) 得
$$
     D_{y\infty}:=1-\frac{h_y-1}{J q_y}\le C g_d/Q
                                \quad\text{在 }u_{t_0}.
$$
这是该式证明的单个时刻版本。沿外法线从 $y$ 起空盒半径至少为所走距离加 $d$ 的固定倍，$J$ 有给定下盖。没有用 (1) 式的深度条件。由 $h_y\gtrsim Q_{t_0}^2$，若 $h_0=h_y(u_{t_0})$，
$$
           h_0\gtrsim Q^2,\qquad Q^2 q_y(u_{t_0})/h_0\lesssim Q.
$$
关键是没有要求 $q_y(u_{t_0})\lesssim Q$。

对 $t_0\le t<s$ 令 $a(t)=Q^2 q_y(u_t)/h_0$。以 $Q$ 为常数，利用 $h_y(u_t)\ge h_0$ 和 09 逆荷选面 (3)，有
$$
         da\le C(g_{s-t}^2+a^2)d\tau,\qquad
                  d\log h_y\le C a\,d\tau .
$$
沿面加入时 $y$ 与全部旧源和新增面相距至少 $s-t$。本式可先在任一 $t_1<s$ 的闭段用分层插值，再逼近。令
$$
              b(t)=C_1 Q+C_1\int_{t_0}^t g_{s-r}^2\,d\tau(r)
$$
以 $C_1$ 足够大，有 $a(t)\le b(t)+C_1\int_{t_0}^t a^2 d\tau$。$b$ 递增且 $\int b\,d\tau=C_1 U_\tau$，在首次超过 $2b$ 之前积分项至多 $4C_1 b(t)\int b\,d\tau$，故不能超过。于是
$$
         0\le\log\frac{h_y(u_s)}{h_y(u_{t_0})}\le C U_\tau .         \tag{4}
$$
此处以一行的连续性取到终点。只收平方势，允许线性势较大。

## 在 $x$ 单独升角

用 09 升角稿选角，使终点 $J$ 增加 $\lambda Q$，$0<\lambda\le1$。早期用同一站角，加波浪号记新表。该稿 (5)–(7) 直接给
$$
    \frac{\tilde h_z/\tilde Q_t^2}{h_z/Q_t^2}
           =\frac{1+\lambda_t L_t(z)+\lambda_t^2 P_t(z)}
                        {(1+\lambda_t)^2},
       \qquad \lambda_s=\lambda,\quad 0\le\lambda_t\le C\lambda ,
       \qquad 0\le L_t(z)\le 2\sqrt{P_t(z)}.
$$
右边对每个 $z$ 成立，取 $z$ 是新增面上的点，按 (1) 积分，
$$
                d\tilde\tau\le C(d\tau+\lambda^2 d\sigma).
$$
于是
$$
           U_{\tilde\tau}\le C(U_\tau+\lambda^2 Qm_\sigma
                                             +\lambda^4 B_\sigma^2).   \tag{5}
$$
这里 $B_\kappa^2$ 是核 $g_{\max(s-t,s-r)}^2$ 对 $\kappa^{\otimes2}$ 的积分除以二。单调包络使该核为嵌套区间指示函数外积的正组合，所以平方根有三角式。以 $\tilde Q_s$ 替代 $Q_s$ 至多改常数。

若 (5) 右端充分小，新表同样满足 (4)，因升角稿 (6) 给 $\tilde h_y\ge h_y$ 且 $\tilde Q_t\le C Q_t$。在 $t_0$ 处从旧角向新角移动，整段 $J\asymp Q$，逆荷选面 (5) 始终给 $D_{y\infty}\lesssim g_d/Q$。沿这段读该式的变差不等式
$$
      |d\log(q_y/J)|\le dD_{y\infty}
                             +D_{y\infty}\,d\log(q_y J).
$$
吸收后积分，因 $J$ 对数变化有界，得 $q_y/J$ 比值的对数误差 $O(g_d/Q)$。代入 $h_y=1+Jq_y(1-D_{y\infty})$，$h_y/Q_{t_0}^2$ 在升角前后有同阶相对误差。结合 (4) 对两表的估计和 $Q_s/Q_{t_0}=1+O(Qm_\tau)$ 及其新表版本，得
$$
       |\lambda(L_s(y)-2)+\lambda^2(P_s(y)-1)|
              \le C(E+\lambda^2 Qm_\sigma+\lambda^4 B_\sigma^2).
$$
点角不作为切线上任意强的点源使用。全部式子先按升角稿的单站传递处理，$y$ 及外向路径距升角站有固定正距，故所需无源原格上盖同样适用。

取
$$
     \lambda^2=\min\{1,\epsilon_1/(Qm_\sigma),\sqrt E/B_\sigma\}
$$
（零分母略去），$\epsilon_1$ 取模型小常数。这与 $\lambda/2$ 均使 (5) 可用。解出两个系数得到 (2)。
