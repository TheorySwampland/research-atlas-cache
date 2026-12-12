# 预定链上每一标签的方差闭合

沿用[单步稿 (1)–(6)](step.md)，$f_k=F_k/m'_k$ 指已经校正的读数。新矩阵 $S'_{kl}=E f_k(y) f_l(y)$。本页证明对充分大的固定 $C_*$ 和充分小的 $\delta$，
$$
        S'\succeq(1-C_*\delta)cD_*c^{\mathsf T},\qquad
                       S'_{kk}\le d_k+\varepsilon .               \tag{1}
$$
这两式可任意多次归纳。常数允许依赖固定小区、势、核、密度等参数，无需关于这些参数一致。

## 半正定下盖

可把所有 $y_j$ 看作以下两份独立小区报告的线性组合加额外独立联合高斯，
$$
 W_i+\sqrt{h_i} Z_i^{\rm field},\qquad
           h_i=\frac{\delta q}{(1-C_*\delta)d_i},\quad i=X,Y .
$$
系数取 $c_{ji}\sqrt{(1-C_*\delta)d_i/q}$，余下协方差由旧下盖为半正定。第 $i$ 层的磁荷对报告律的密度二阶矩为
$$
                           G_i(h)=h-d_i h^2+O(h^3).
$$
这只是 t16v [二阶矩阵 (5)](../../20261211-tangent-uniqueness/transport/skeleton/gram.md) 的有限维单层版本。可直接验证。相对白噪声的普通密度为 $1+h I_2(E Z^{\otimes2})/2+O(h^2)$，插入有界远端代表的密度为 $\sqrt h\,I_1(\mathbf1)+h^{3/2} I_3(\mathcal L_i Z^{\otimes3})/6+O(h^{5/2})$，$Z=Z_i^{\rm field}$。余项取任意固定有限幂范数由固定小区的高斯型尾得到，普通密度由 Jensen 下盖 $e^{-h E\|Z\|^2/2}$。平方后除普通密度积分，三次与一次正交，分母二次项贡献 $-d_i h^2$。

任取有限支撑线性组合的输出，向两份独立磁荷密度作正交投影，用单步稿 (6) 得
$$
       S'\succeq c\,\operatorname{diag}(\delta/G_i(h_i))\,c^{\mathsf T},
       \qquad
       \delta/G_i(h_i)=(1-C_*\delta)d_i/q+\delta d_i+O(\delta^2).
$$
余项常数在 $C_*\delta\le1/2$ 时不依赖 $C_*$。前两项之和超过 $(1-C_*\delta)d_i$ 恰为 $(1+C_*)d_i\delta^2/q$，故可选 $C_*$。

## 余量记号

以下固定一个输出 $k$。简记
$$
 \begin{gathered}
 \alpha_l=m_l/m'_k,\quad w_l=w_{lk},\quad B_l=B_{ll},\quad
   D_l=D_{lk}^{\rm G},\quad e_l=d_l+\varepsilon-S_{ll},\\
           \mathcal E=\sum_l w_l e_l,\qquad
           \mathcal D=\sum_l w_l D_l .
 \end{gathered}
$$
$0\le e_l\le C\varepsilon$，$\mathcal E+\mathcal D=O(\varepsilon)$，$b_k\le C\sqrt{\mathcal D}$，且 $w_k\ge c>0$。由单步稿 (5)–(6)，$w_l\asymp\alpha_l\tau^{|l-k|}$，$|\alpha_l-1|\le Ch(1+|l-k|)e^{Ch|l-k|}$。以下所有余项对 $k$ 一致。常用
$$
 \sum_l w_l|B_l-B_k|\le C(\delta+\mathcal E),\qquad
 \left|\sum_l w_l(d_l-d_k)\right|\le C(\delta^2+\delta\sqrt{\mathcal D}).
                                                                    \tag{2}
$$
第一式用 $B_l=(d_l+\varepsilon-e_l)/q$。第二式在 $k$ 处展开 $d$，用单步稿 (6) 的入流均值界及一致二次矩界。

## 校正后普通梯度的和

写 $\gamma_l=\alpha_l a_{lk}$ 为单步稿末的确定线性校正系数，$\gamma=\sum_l\gamma_l$，$t=\sqrt\delta$，$U_l=\alpha_l E\langle\theta_{lk}(y)\rangle$。有
$$
 \begin{aligned}
 |U_l-w_l|&\le C\delta w_l,\qquad
 \left|\sum_l U_l-1\right|\le C\delta(\delta+\sqrt{\mathcal D}),\\
                       |\gamma|&\le C(\delta+\mathcal E+\mathcal D).
 \end{aligned}                                                       \tag{3}
$$
第一式及第二式都由单步稿 (4) 得出。对第二式，把二次导数项中所有 $c_l,c_u,c_v$ 换为 $c_k$，把全部 $\xi_u$ 换为 $\xi_k$，用[延拓稿 (3)](flux.md)的快速几何界，误差在乘 $\delta$ 前为 $O(\delta+\sqrt{\mathcal D})$。剩项涉及共同输入上
$$
       \sum_l\alpha_l \nabla^2[\theta_{lk}(\operatorname{diag}y)] .
$$
它为 $O(\delta)$，因未校正的共同输入梯度之和为 $\mathbf1+O(\delta)$ 连同正阶导数，见延拓稿 (2)，校正的线性项不贡献导数。

为得第三式，先在 $U_l$ 中把 $y$ 换成 $\xi$。因 $Z$ 独立中心化，二阶展开后求和的误差为 $O(\delta)$。给定 $\xi_k$，可写
$$
        \xi_l-\xi_k=\beta_l\xi_k+R_l,\qquad
        \beta_l=\frac{B_l-B_k-D_l}{2B_k}.                           \tag{4}
$$
$R$ 是独立于 $\xi_k$ 的联合高斯，在空间上为白噪声，每个 $R_l$ 的方差系数至多 $D_l$。由 (2)，$\sum_l w_l|\beta_l|\le C(\delta+\mathcal E+\mathcal D)$。把 $\theta_{lk}(\xi)$ 在共同输入 $\xi_k$ 处展开，一次项中 $R$ 部分平均为零，二次余项由快速几何界和 $\sum_l w_l D_l$ 控制。故 $\sum_l U_l$ 与共同输入处的和相差 $O(\delta+\mathcal E+\mathcal D)$。后者为 $1+\gamma+O(\delta)$，即得 (3)。若仅用全梯度有界，此处误差可能到 $\sqrt{\mathcal D}$，在下节平方时会损失主要的负项。

## 以第 $k$ 份输入为基准

置 $f=f_k(y)$，$R=f-\langle y_k\rangle$（无下标的 $R$ 只在本节作标量）。先估计
$$
                   E R^2\le (1-c_0)\mathcal D+
                                  o(1)\mathcal E+C\delta^2          \tag{5}
$$
其中 $c_0>0$ 固定。令 $L_l=\alpha_l P^{s_k}_{k-l}(\xi_k)$。在共同输入 $\xi_k$ 处展开 $f$，利用 (3)–(4)，有
$$
 \left\|R-\sum_l\langle L_l,R_l\rangle_{L^2}\right\|_2
   \le C(\delta+\mathcal E+\mathcal D)+o(1)\sqrt{\mathcal D}.         \tag{6}
$$
逐项说明如下。

* 在共同输入处 $f-\langle\xi_k\rangle$ 范数至多 $C(\delta+|\gamma|)$，因未校正的共同梯度之和与 $\mathbf1$ 相差 $O(\delta)$，从零积分即得。
* 一次项的高斯部分中，带 $\beta_l\xi_k$ 的范数至多 $C\sum_l w_l|\beta_l|$。其余系数与 $L_l$ 之差至多 $o(1)w_l$，范数误差至多 $o(1)\sqrt{\mathcal D}$。
* 一次项的场部分减 $t\langle Z_k\rangle$，用共同梯度之和及 $\|Z_l-Z_k\|_2\le C h|l-k|$，范数至多 $Ct(\delta+|\gamma|)$。
* 二次余项在二范数内由 $C\sum_l w_l(D_l+\delta)$ 控制。确实每个增量的四范数至多 $C(\sqrt{D_l}+t)$，导数在每个输入指标上都有更快的几何衰减。

在各个小区，$\sum_{l\ne k}L_l\le1-c$，由 $\alpha_l$ 的变化及 $P_0^{s_k}\ge c'>0$ 得到。给定 $\xi_k$，各小区的残差独立，故逐区用加权 Cauchy，
$$
 E\left[\left(\sum_l\langle L_l,R_l\rangle_{L^2}\right)^2
             \ \middle|\ \xi_k\right]\le(1-c)\sum_l D_l\langle L_l\rangle .
$$
由 (3) 的旧噪声对角估计（见[单步稿](step.md)）、共同输入光滑性及 (5) 的跳转估计（同稿），$E\langle L_l\rangle=w_l(1+o(1))$ 一致。与 (6) 合并，并用 $(\mathcal D+\mathcal E)^2=o(1)(\mathcal D+\mathcal E)$，可保留固定负余量，证 (5)。

交叉项可精确到更高一阶。按高斯分部积分及 (3)，
$$
 \begin{aligned}
  2E\langle\xi_k\rangle R
      &=2\sum_l B_{kl}U_l-2 B_k\\
      &=\sum_l w_l(B_l-B_k-D_l)+
                  O(\delta^2+\delta\sqrt{\mathcal D}+\delta\mathcal E).
 \end{aligned}                                                       \tag{7}
$$
另有
$$
         2t E\langle Z_k\rangle R
               =O(\delta^2+\delta\sqrt{\mathcal D}+\delta\mathcal E).
                                                                    \tag{8}
$$
事实上在 $\xi$ 处按独立场 $tZ$ 展开到二阶，零次和二次在乘 $\langle Z_k\rangle$ 后为零，三次余项代价 $O(t^4)$。一次项里把所有 $Z_l$ 换为 $Z_k$ 代价 $O(\delta^2)$。把普通梯度换到共同输入 $\xi_k$ 代价 $O(\delta\sqrt{\mathcal D})$。共同输入上的向量和与 $\mathbf1$ 相差 $O(\delta+|\gamma|)$，由 (3) 足够。

最后 $E\langle y_k\rangle^2=B_k+\delta d_k$。把 (5)、(7)、(8) 相加，用 (2) 得
$$
  E f^2\le d_k+\varepsilon/q-c_1(\mathcal D+\mathcal E)
                          +C(\delta^2+\delta\sqrt{\mathcal D}) .
$$
这里 $d_k/q+\delta d_k=d_k+O(\delta^2)$。吸收平方根项后只剩 $O(\delta^2)$，小于 $\varepsilon(1-1/q)$，得 (1)。
