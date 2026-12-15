# 直长为零的圆角势怎样随角度改变

沿用[圆角 (1)–(7)](fillet.md)及[连续角表 (BW)–(BY)](arc.md)。两处圆角的实际中间直长取零。在以公共接点为原点、切线水平的坐标中，左边向上，右边向下。给定图下方。两边允许独立从接点走到角 $\alpha,\beta$ 后各自沿切线继续到无穷远。两端半径仍是 $R,r$。下面的角单调和比较避免对无限条件的倾角作逐点求导。

## 一次只延长一个角

用 $I(\alpha,\beta)$ 表将两翼相背水平拉开时的压力，即[平行翼 (70)](disk.md)的水平分力。可先用[有限窗 (55)、(66)](disk.md)，向两翼分别延长直线即可，等不等角均有水平分力的两种读法。左侧图随 $\alpha$ 增大而上升，右侧随 $\beta$ 增大而下降。在有限窗内由另一翼表达式及根单调性，$I$ 对两变量都非降。传递至无穷窗时有一处要点。正向读数总是指右边给定下方、左边作反射取补后给定下方。各外射线上的实际读数未必逐点非负，因两端倾角可能不同。可直接在有限窗做下面的两次差分，末式只含**等角**的非负量，因此无需分别传递不等角压力。

按 $u=R,r$ 写
$$
      e_{\beta,u}(\theta)=h(u)-C_{0,u}(\theta),\qquad
      0<\theta<\beta ,
$$
$C_{0,u}$ 是一端单独从平台走到角 $\beta$ 的首弧读数。记 $W_u(\beta)$ 为圆角 (5) 的非负余项，$U_0(\beta)$ 是 (6) 的 $U$。若 $0<\beta/2\le\gamma<\beta$，$R,r$ 在尺度 $N$ 的同一固定倍率段内，则
$$
 \boxed{\quad
  0\le U_0(\beta)-U_0(\gamma)
    \le C\sum_{u=R,r}\left\{
        \frac{W_u(\beta)}{\beta}
        +u^2\int_0^{\gamma/2}\sin\theta\,
              [e_{\gamma,u}(\theta)-\delta_\infty(\theta)]d\theta
                         \right\}.
    \quad}                                                         \tag{1}
$$
$\delta_\infty$ 用各自半径，表示整个水平后臂给盘根造成的下降。

证明。以先把右端从 $\gamma$ 加长到 $\beta$ 为例。在右侧的共同弧 $0<\theta<\gamma/2$，实际正向根熵增非降，因为右图下方收缩。故水平力读数差的上盖仅为相应单角读数的增加，乘 $r\sin\theta$。这一份单角读数起初为 $h(r)-e_{\gamma,r}$，后来不超过 $h(r)-\delta_\infty$，因单角的条件包括沿左切线的整个圆头条。有限窗内可先给任意有限长度的这一包含，传递后再放长。其余角段只取新压力的非负项，并把另一边也放大到 $\beta$，因而可以用**等角**上盖。其费用乘 $R+r$ 至多是 $C W_r(\beta)/\beta$，由
$$
        \sin\theta\le C(1-\cos\theta)/\beta
                       \qquad(\gamma/2\le\theta\le\beta)
$$
及 $z\asymp\beta$。再延长左端同证，此次要用左侧的水平力读法。取补后仍是收缩。两份相加，在有限窗先用 (6) 的水平力公式，再按该稿的等角传递给 (1)。由于 $H^\circ\le H^-$，孤立角包括无限后臂时所用的读数方向不需要后臂对偶。

## 对角度上限求导

取 $\epsilon$ 为表上端，$\rho_\epsilon,V_\epsilon,m_\epsilon^*,h_\epsilon$ 与圆角稿相同。令
$$
  A_\epsilon(t)=k*\Psi_{\epsilon,0}(a e^t,b_0e^t),
  \qquad \mathcal W_\epsilon
          = k*\int V_\epsilon(\beta)
                     \frac{W_R(\beta)+W_r(\beta)}{\beta}\,d\beta .
$$
参数 $a,b_0$ 在正紧段上。则有
$$
 \boxed{\quad
   0\le\partial_{\log\epsilon}A_\epsilon
         \le C_3\mathcal W_\epsilon+
          C_4(p+\epsilon^{1/12})\sum_{\xi=a,b_0}
                         k*S^{h_\epsilon}(t+\log\xi)
          +C_5\epsilon^{1/32}(1+k*\bar F(t)).
   \quad}                                                         \tag{2}
$$
可选 $p$ 足够小，截断 $\eta$ 为固定的光滑非增函数，在 $[0,1/2]$ 等于一。第一份常数可依赖固定幂指数。第二份常数可先固定于一切充分小的 $p$ 上。

给出细节。由 $U_0$ 非降及 $\partial_{\log\epsilon}\rho_\epsilon=-(\beta\rho_\epsilon)'$，导数为正。另有
$$
 \frac1\pi\partial_{\log\epsilon}A_\epsilon
   =k*\int [V_\epsilon(\beta)-\rho_\epsilon(\beta)]U_0(\beta)d\beta .
$$
为把两份差限制到邻近倍率，写 $m(d\beta)=dU_0(\beta)$ 为正测度，先在固定时间做。令 $\chi=-\eta'\ge0$。$q_\epsilon(\beta)=\beta\rho_\epsilon(\beta)$ 的目标质量为 $\int q_\epsilon\,dm$。对 $x\in(0,\epsilon)$，
$$
 \int_x^{\min(2x,\epsilon)} V_\epsilon(\beta)d\beta
    \ \ge\ c q_\epsilon(x).
$$
事实上 $x<\epsilon/2$ 时在 $[x,2x]$ 若 $\eta$ 始终大于其初值一半，只用 $(1-p)\rho_\epsilon$；否则用 $c_p(\beta/\epsilon)^p\chi(\beta/\epsilon)/\epsilon$。$x\ge\epsilon/2$ 也用后一项。由 Tonelli，
$$
 \int q_\epsilon\,dm\le
 C\int V_\epsilon(\beta)[U_0(\beta)-U_0(\beta/2)]d\beta .
$$
端点可能有跳时可先略改倍率，或在两侧积分中解释为半开区间，$V_\epsilon$ 无原子。以上 $C$ 对小 $p$ 一致。

代入 (1)。对其中 $e_{\gamma,u}-\delta_\infty$，使用[远臂比较 (BO)](arc.md)及 (BX) 的连续角段换元，权只取 $\sin\theta$。在 $\gamma=\beta/2$ 下，按 $k$ 卷积后其带 $u^2$ 的上盖为常数倍
$$
 \begin{split}
 &\beta^{1/32}(1+k*\bar F)
      +\beta\, k*\int_{c\beta}^{\pi/2}
                         Z_\infty(\phi)\frac{d\phi}{\phi}\\
 &\hspace{18mm}+ k*\int_0^{\beta/4}\phi^{1/12} Z_\infty(\phi)d\phi .
 \end{split}
$$
各核按本端时间平移。最后一项来自 $\phi=\theta-(\theta/v)^{13/12}/100$ 的换元，逆像的正弦权乘导数至多多出 $C\phi^{1/12}$，积分上端缩短，原来未移位的一份全扣。按 $V_\epsilon$ 平均，中间一项如 (BY) 支付 $C p S^{h_\epsilon}$，末项支付 $C\epsilon^{1/12}S^{h_\epsilon}$。用核平移上盖得到 (2)。

## 沿路径的余量

由[圆角 (7)](fillet.md)，可在 $m_\epsilon^*$ 中增大一次常数，固定足够小的 $p$，使存在固定速度 $v_*>0$。沿 $|(\log\epsilon)'|\le v_*$ 的任何绝对连续路径，均有
$$
 \begin{split}
    \frac{d}{dt}A_{\epsilon(t)}(t)
       \ \ge\ & \tfrac\pi2\sum_{\xi=a,b_0}
                  k*(S^{m_\epsilon^*}-x)(t+\log\xi)
            +c_3\mathcal W_\epsilon\\
       &+c_4 p\sum_{\xi=a,b_0}k*S^{h_\epsilon}(t+\log\xi)
                    -C_6\epsilon^{1/32}(1+k*\bar F(t)).
 \end{split}                                                        \tag{3}
$$
$\epsilon^{1/12}\le p$ 后用 (2) 即得。路径上必须先对固定表作卷积再代入 $\epsilon(t)$。非负的 $W$ 和小角余量各保留一份。$v_*$ 可在所有 $0<\alpha<1/8$ 上统一取小正数：上述 $W$ 的系数仅由半径倍率和角几何给出；(BO)、(BX) 中的正弦项只用单位时间分割下 $k$ 的两个有界对数导数及固定倍率平移，幂次误差的常数允许随核改变。
