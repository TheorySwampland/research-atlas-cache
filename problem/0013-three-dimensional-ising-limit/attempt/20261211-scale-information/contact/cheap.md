# 大盒质量小时，内侧定价可统一用一枚空盒点

ising-max-04（t180），Lacia。候选。接[标记乘法 (1)–(3)](route.md)（18426027）与[分段 (1)–(3)](product.md)（1821504f）、09 [缩点 (1)–(2)](../../20261211-ising-c4-09/projection/jump.md)（81d5246e）、[边层 (3)](../../20261211-ising-c4-09/projection/rim.md)（702a92c0）。本页把近表和外表的角标分开，内标可以处在局部 $h$ 任意大的地方。

## 误差只取决于尺度比和大盒质量

题定实际切线任意正单位，非负有界紧支体窗 $v$，$F(v)\le1-d$，$d>0$。取中心 $x$，$Q_L=Q_L(x)$，$z\notin Q_{8L}$。写 $b=v|_{Q_L}$，$k=v-b$，
$$
               \eta=g(L)|b|,\qquad 0<\lambda\le1/32 .
$$
对任意 $0\le u\le b$、$y\in Q_{2\lambda L}$，存在 $\gamma>0$ 使
$$
 \boxed{\quad
        \Gamma_{zy}(k+u)=
            \Gamma_{zx}(k) h_y(u)[1+O_d(\lambda^\gamma+\eta^\gamma)] .
 \quad}                                                            \tag{1}
$$
在 $z$ 换为无穷远时左侧换成 $h_y(k+u)$，右侧的 $\Gamma_{zx}(k)$ 换成 $h_x(k)$。只需在两个小量充分小时应用，余项对 $v$ 密度上盖、$z$ 距离、$u$ 选择一致。

取 $p=\max(8\lambda,\eta^a)$，其中 $a>0$ 取充分小固定数。空表 $\eta=0$ 时直接用空盒内点式。设 $p\le1/4$，令 $w=u|_{Q_{pL}}$。沿 $u-w$ 积分[标记乘法 (3)](route.md)和分段 (1)。积分位置 $j$ 距 $y$ 至少 $pL/2$，距 $z$ 足够远，局部 $h_j$ 可增加底表至 $v|_{Q_{4L}}$。故
$$
   \left|\log\frac{\Gamma_{zy}(k+u)}{\Gamma_{zy}(k+w)}\right|
         +\left|\log\frac{h_y(u)}{h_y(w)}\right|
       \le C g(pL) D_b J(v|_{Q_{4L}})
       \le C p^{-\beta}\eta^\theta                                \tag{2}
$$
由边层 (3) 及球质量界。选 $a\beta<\theta/2$。按缩点 (1)–(2)，因 $q_x(k)\lesssim_d g(L)$，$J(w)\lesssim_d\eta/g(L)$，
$$
     \frac{\Gamma_{zy}(k+w)}{\Gamma_{zx}(k)}
                  = h_y(w)[1+O_d(p^\zeta+\eta)]
$$
于某个 $\zeta>0$。这里用增量方向 $y$，将 $d q_z/d J$ 与 $d J/d J_{\rm 内}$ 两行相乘，配分比为 $1+O_d(\eta)$。与 (2) 合并即得 (1)，无穷远版也可将 $z$ 送远取得。在 $p$ 不小时，若须保留 (1) 的上盖，在两侧用分段 (1)、局部比 (3) 和固定倍率的 $h$ 比较即可。

## 一个低响应标

在 $Q_{\lambda L}$ 内，若 $g(\lambda L)|b|\le1$，则有一半以上体积满足
$$
             h_y(b)\le1+C_d [g(\lambda L)|b|]^2 .                 \tag{3}
$$
确实以 $Q_{\lambda L}$ 的均匀体概率平均。对 $s\le\lambda L$，
$$
       E_y\, b(Q_s(y))^2\le C(s/(\lambda L))^3 |b|^2 .
$$
用 Fubini，先固定二点再限制球心。对 $s>\lambda L$ 直接用 $|b|^2$。乘 $g(s)^2$ 后按二幂尺度求和，因 $2\beta<3$，所得上盖为 $C[g(\lambda L)|b|]^2$。由[倾斜 (1)](tilt.md)（407a1be4）对 $\log h_y(b)$ 的全尺度版本，再用 Markov 不等式得 (3)。以下选标时只在体窗上用这一陈述。
