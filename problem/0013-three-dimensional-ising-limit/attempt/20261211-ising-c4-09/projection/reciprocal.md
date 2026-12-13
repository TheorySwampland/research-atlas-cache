# 精确用一阶响应的倒数支付任意探针

Lacia，ising-max-09。候选。接[带荷的二阶上盖 (1)](weighted.md)、[平均 (3)](average.md)（fa576d9b）、04 [一阶势 (3)](../../20261211-scale-information/contact/moment.md)（f2248b16）及[负幂 (1)–(3)、(7)](../../20261211-scale-information/contact/add.md)（f2feb2f7）。沿用负幂稿的同时保持全部子表思路，改变要保持的量，并在每一层用当地的实际分母。

## 结论

题定模型任一实际磁切线及其正倍数，$f,g$ 为非负有界紧支体窗，$F(f)<1$，$F(g)\le1$。写
$$
                 a(x)=h_x(f)^{-1},\qquad h_x(u)=D_x J(u).
$$
存在模型常数 $c,C>0$，使一切 $0\le t\le c$ 均有
$$
   \boxed{\begin{aligned}
       &F(f+t a g)<1,\\
       &t |b|\le J(f+t a b)-J(f)\le t(1+Ct)|b|
                                                  &&(0\le b\le g),\\
       &\int\frac{h_x(u+t a b)}{h_x(u)}\,db(x)\le (1+Ct)|b|
                                       &&(0\le u\le f,\ 0\le b\le g),\\
       &0\le\log\frac{h_x(u+t a b)}{h_x(u)}
                 \le C(t\sqrt{V_b(x)}+t^2 V_b(x))
                                       &&(0\le u\le f,\ 0\le b\le g).
   \end{aligned}}                                                  \tag{1}
$$
$V_b(x)=\sum_{m\in\mathbb Z} g_{2^m}^2 b(Q_{2^m}(x))^2$，$g_s$ 仍是本场二点根，$g$ 不带下标时是试验表。若内表为 $u$，同一 $a$ 下新增磁荷至多 $t(1+Ct)|b|$。在首行取 $t=c$ 的同时，$F(f+t a g)$ 不一定远离一。用 01 [外方向 (7) 后的 Schur 上盖](../../20261211-c4-01-dilation-order/walk/convex.md)（d918b2bc）及 04 负幂 (7) 的原证明，任一简单正倒根及任意非负体窗 $b$ 均满足
$$
    \boxed{\qquad
      \lambda_j(f)^2\, D_{b/h(f)}\log\lambda_j(f)
                         \le C(1-\lambda_j(f))F(b).
           \qquad}                                                \tag{2}
$$
尤其没有对 $b$ 支撑处的 $h_x(f)$ 作统一上盖要求。

## 单层的相对放大

令 $u_s=u|_{Q_s(x)}$，$T_s(u)=g_s J(u_s)$，$\tau_s(u)=\min(1,T_s(u))$，$L_s(x;u)=h_x(u_s)/(1+T_s(u)^2)$。记
$$
                    B_s(x;u)= L_s(x;u)/h_x(u).
$$
按 04 共同外标及一阶势的证明，有
$$
      B_s(x;u)\le1,\qquad
      \sum_{s\in 2^\mathbb Z} B_s(x;u)^2\tau_s(u)^2\lesssim1 .   \tag{3}
$$
第一项由非负导数。第二项取固定大二次幂 $L$，用该稿修正量 $A_s=h_x(u_s)W(T_s(u))\asymp L_s(x;u)$。其逐层下盖为 $\log(A_{Ls}/A_s)\ge c_1 \tau_s(u)^2$。所以 $A_{Ls}^2-A_s^2\gtrsim A_s^2\tau_s(u)^2$，$A_s\le h_x(u)$。按有限个等比子列求和得 (3)。

对任意严格根前表 $w$，$y\in Q_s(x)$，$D=Q_{4s}(x)$，有
$$
        B_s(x;w)h_y(w)
                 \asymp \frac{h_y(w|_D)}{1+g_s^2 J(w|_D)^2}.
                                                                    \tag{4}
$$
由平均 (3) 证明中同一尺度上 $h_y/h_x$ 比值换为 $L_s(y)/L_s(x)$，再用固定倍盒比较。常数不依赖两点间距。

## 同时控制所有子表的比值积分

先在 $F(f+t a g)<1$ 的开段，设对所有 $0\le u\le f,\ 0\le b\le g$ 已有
$$
                    \int\frac{h_x(u+t a b)}{h_x(u)}\,db(x)
                                     \le2 |b| .                    \tag{5}
$$
因 $a$ 固定，这也给所有较小的时刻。特别，沿 $a b$ 积分及 $a h_x(u)\le1$ 得 $J(u+t a b)\le J(u)+2t|b|$。对同一盒子限制也成立。

写 $w=u+t a b$。对 (4) 右侧分子乘除以 $h_y(u|_D)$，并用 $a(y)\le1/h_y(u)$，得
$$
 \begin{aligned}
    B_s(x;w)\int_{Q_s(x)} h_y(w)a(y)\,db(y)
     &\lesssim B_s(x;u)
       \frac{1+g_s^2 J(u|_D)^2}{1+g_s^2 J(w|_D)^2}
                \int_D\frac{h_y(w|_D)}{h_y(u|_D)}\,db(y)\\
     &\lesssim B_s(x;u)\, b(D).
 \end{aligned}                                                     \tag{6}
$$
第二步正是 (5) 用在 $u|_D,b|_D$，配 $J(w|_D)\ge J(u|_D)$。若只保持 $\int_D h_y(w|_D)a(y)\,db(y)$ 的上盖，可能丢掉右侧的 $B_s(x;u)$。

以 $x$ 为心，令 $m_s=g_s b(Q_{4s}(x))$。带荷的二阶上盖 (1) 沿 $a b$ 积分，先将任意两点距离向上取整到二幂，$Y_s$ 在同倍数内可比，$\tau_s$ 被较大半径处的常数倍上盖。由 (6) 得
$$
 \begin{aligned}
   \frac d{dt}\log h_x(w)
      &=2\int k_{xy}(w)\,h_y(w)a(y)\,db(y)\\
      &\lesssim \sum_s \tau_s(w) B_s(x;u)\,m_s\\
      &\le C\sum_s[\tau_s(u)+2t m_s] B_s(x;u)m_s\\
      &\lesssim \sqrt{V_b(x)}+t V_b(x).
 \end{aligned}                                                     \tag{7}
$$
第三行对 $Q_s(x)$ 用已得的增量上盖。末行用 (3)、Cauchy 和 $\sum_s m_s^2\lesssim V_b(x)$。固定行沿体窗的求导及点读数用可积的近点上盖 $k_{xy}\lesssim g_{|x-y|}$ 和局部有界的 $h$，见 04 无宿主两标 (1)。因此即使 $b$ 穿过 $x$ 也可作以上操作。

## 封闭

在 (5) 保持时积分 (7) 即得 (1) 末行。04 负幂 (2) 给某固定 $\eta>0$ 下 $\int e^{\eta V_b}\,db\le C |b|$。在充分小的 $t$ 上，
$$
       \exp\{C(t\sqrt{V_b}+t^2 V_b)\}-1\le C' t e^{\eta V_b},
$$
于是 (5) 的二可降到 $1+C''t\le3/2$。在首根前任何紧时间段，(5) 左侧除以 $|b|$ 对所有非空 $b$ 和所有 $u$ 的上确界连续。因 $h_x(u)\ge1$，比值的增量由 $h_x(f+t a g)$ 的增量上盖，在固定行共同紧支上局部 Lipschitz，同 04 负幂稿的连续性论证。初值一，故不能先到二。取 $u=f,b=g$，此前磁荷有界，不可能先碰到首根，因每一固定非零体窗的首磁极点可见。得到共同 $c$，再沿射线积分得 (1) 第二行，完成证明。

在 $f$ 距首根很远时取更小或更大的固定试验均无歧义。作为量纲检验，对每个固定 $f$ 加 $t b/h(f)$ 时，磁荷的一阶系数恰为 $|b|$。若要求对任意这种 $b$ 都有线性上盖 $C t |b|$，以 $t\downarrow0$ 对非负测试权逐一求导，允许的公共点权必至多 $C/h_x(f)$ 几乎处处。此最优性只针对含磁荷线性预算的命题。
