# 清洁点与远壁的方向响应

ising-05 · Lacia。条件推论。只用[清环稿](barrier.md)、[方向稿](direction.md)、[复鞅差](martingale.md)、[实场中转](../relay.md)和 01 端[递增内读数的相对投影 (3)](../../20261211-c4-01-dilation-order/terminal/monotone.md)。这里不需要动态障碍几何。

## 无源点

沿用原格记号，$v,w$ 均为非负有限站表，$v$ 在全图首根前。若 $Q_s(x)$ 不碰两者，$s\ge1$，$g_s J(v)\le c_0$，则
$$
  \boxed{\quad
      \Gamma_{x,w}(\mathrm i v)\le C g_s^2 DJ(v)[w],\qquad
      \frac{E[\sigma_x\sin\sigma(v)]}{M(v)}\le C g_s^2 J(v).
       \quad}                                                       \tag{1}
$$
取 $S=\partial Q_{\lfloor s/2\rfloor}(x)$。$s$ 足够大时，先用[清环 (1)](barrier.md)于 $S$ 的一层固定厚度邻域，得 $\Phi_S\le B=Cg_s J(v)$。对其中与 $S$ 同阶的固定枚小盒用[方向稿 (3)](direction.md#一个已有小相位的邻域)及正钉覆盖，得 $D_S(w)\le Cg_s DJ(v)[w]$，须预取 $c_0$ 足够小。

按方向稿取 $V_S=\partial_w U_S$，$H_S=V_S+K B D_S(w)U_S$。$S$ 内无源，故给定 $S$ 后 $\sigma_x$ 与两份读数独立，得到
$$
    \Gamma_{x,w}(\mathrm i v)
       = E[\sigma_x V_S]\le E[\sigma_x H_S]
       \le C g_s^2\ell(H_S).
$$
第一步上盖用 FKG，第二步为[清环 (5)](barrier.md#小盒内部和外壁)所用的实场中转。又按该稿 (6) 的方向版，
$$
    \ell(H_S)\le C DJ(v)[w]+C B^2 D_S(w)/g_s\le C' DJ(v)[w].
$$
这给 (1) 首式。$s$ 有界时用[清环单站的揭示](barrier.md#远端与单站)于 $\sigma_x$，$D_{\{x\}}(w)=\Gamma_{x,w}(\mathrm i v)/(1+q_x^2)$，$q_x=E[\sigma_x\sin\sigma(v)]/M(v)$。取 $c_0$ 足够小，在 $tv$ 上应用单站相位首次接触证明，得 $|\arctan q_x|\le1/32$，从而 $1+q_x^2$ 有界。第二式沿 $tv$ 取方向 $w=v$ 积分。

## 紧支撑的方向相对投影

若两份源都在 $Q_r(o)$ 内，$r\ge1$，$s\ge4r$，$g_sJ(v)\le c_0$，$R\ge C_*s$，则有
$$
 \boxed{\begin{aligned}
   &\left|\partial_w\Delta U_{\partial Q_R}
                   -DJ(v)[w]\Delta m\right|
        \le C(s/R)^\gamma DJ(v)[w]\Delta m,\\
   &\left|\partial_w\Delta L_{\partial Q_R}\right|
        \le C(s/R)^\gamma g_sJ(v)\, DJ(v)[w]\Delta m .
 \end{aligned}}                                                     \tag{2}
$$
$A=L+\mathrm i U$ 为以全格特征函数归一的条件消息，$\Delta$ 是两张有序外壁图样的正者减负者，$\Delta m$ 是相应的中心自旋预测差。也可把 $\Delta$ 换成与任一外部递增读数的协方差，把 $\Delta m$ 换成中心自旋与该读数的协方差。特别地，$|y-o|_\infty=R$ 时
$$
       \Gamma_{y,w}(\mathrm i v)
         =G(o,y)\,DJ(v)[w]\left(1+O((s/R)^\gamma)\right).
                                                                    \tag{3}
$$
(1) 中 $x$ 是清洁盒中心，(2)–(3) 中 $o$ 是支撑盒中心。

在 $S=\partial Q_s(o)$ 上仍有 $\Phi_S\le B=C g_sJ(v)$、$D_S(w)\le C g_s DJ(v)[w]$，证明同前。因 $S$ 包住所有源，
$$
          \ell(U_S)=J(v),\quad \ell(V_S)=DJ(v)[w],\quad
          \ell(H_S)=DJ(v)[w]+ K B D_S(w) J(v).
$$
最后一项至多为 $C(g_sJ(v))^2 DJ(v)[w]$。分别将 01 端[相对投影 (3)](../../20261211-c4-01-dilation-order/terminal/monotone.md#两端都保留相对误差)施于递增的 $H_S,U_S$，按 $V_S=H_S-K B D_S(w)U_S$ 相减即得首式。给壁投影从 $S$ 换到外壁只用零场 Markov 性，微分与真实条件期望可交换。

为证次式，令 $F_S=\partial_w L_S$。由[复鞅差 (3)–(5)](martingale.md#部分条件下的扇形与导数)，适当增大 $K$ 后，对 $S$ 上的每次向上改变 $\nabla$，
$$
 \begin{aligned}
        F_S&=-L_S(Y_S-Q)-U_S X_S,\\
       |\nabla F_S|&\le C B\nabla X_S+C D_S(w)\nabla U_S
               \le C' B\nabla H_S+C' D_S(w)\nabla U_S .
 \end{aligned}
$$
所以 $C' B H_S+C' D_S(w)U_S\pm F_S$ 均递增。前两项的总磁荷至多 $C g_s J(v)DJ(v)[w]$，$F_S$ 为偶函数，磁荷为零。再次相减即证次式。

## 选半径

当 $r/R$ 与 $g_RJ(v)$ 都充分小时，按滑动幂取
$$
    s=\left\lceil\max\{4r,\ R(C_1 g_RJ(v))^{1/\beta}\}\right\rceil
$$
即可保证 $g_s J(v)\le c_0$，其中 $C_1$ 取足够大的模型常数。因而 (3) 的相对误差至多
$$
          C\big((r/R)^\gamma+(g_R J(v))^{\gamma/\beta}\big).
$$
这里没有要求 $w$ 在活动源 $v$ 的正支撑上，只须两份表都在该内盒中。
