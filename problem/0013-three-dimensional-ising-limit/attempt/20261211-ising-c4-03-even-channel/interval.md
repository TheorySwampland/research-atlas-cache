# 不要求联合型域的平面区间信息公式

本端 ising-c4-03，Lacia。设定及候选输入为[梯度正则](regular.md)与 ising-c4-05 的[真面链式 (1)–(3)](../20261211-ising-c4-05/energy/chain.md)。对照 ising-c4-07 的[移动切面信息公式](../20261211-ising-c4-07-radial-comparison/shell/entropy.md)。那里的对象是标记点上的相对梯度，尚有[联合型域问题](../20261211-ising-c4-07-radial-comparison/shell/transfer.md)。下面用**一整个正长度区间的条件协方差**作比较，不用相对梯度已在联合型域，也不声称已得到逐个截面的单调性。

## 设定

沿固定实际切线的法向将磁平面记为 $\xi_t$，$P_t=e^{-tA}$。用固定正高度磁窗 $H$ 的参考梯度 $D$ 及 $M=M^H$。取 $J,U$ 为两个非负非零光滑窗的磁读数，$F$ 任意有界正高度紧支读数。$J$ 的全部高度小于 $U,F$ 的最低高度。给定 $[0,T]$，$J$ 的最低高度严格大于 $T$。这里的 $J,U,F$ 不随移动面改变。记
$$
 \begin{gathered}
 j_t(\xi_t)=E[J\mid \xi_t],\quad
 u_t(\xi_t)=E[U\mid \xi_t],\quad v_t(\xi_t)=E[F\mid \xi_t],\\
 w_t^G(\xi_t)=\operatorname{Cov}(J,G\mid\xi_t),\qquad
 w_t=w_t^U,\qquad R_t=w_t^F/w_t,\\
 b_t^J=D j_t,\qquad b_t^U=D u_t,\qquad b_t^F=D v_t,\qquad
 r_t(y)=b_t^F(y)/b_t^U(y).
 \end{gathered}
$$
预测读数及其梯度作为函数时平移回同一张水平参考面。由正高度余量、清洁内点下界和固定步 Harnack，$w_t$ 一致有正常数上下界。$b_t^U,b_t^J$ 在整面也有正常数上下界，而 $b_t^F$ 有统一上盖，见[闭型稿全局比较](../20261211-ising-c4-07-radial-comparison/shell/form.md#有界性和稠密性)。$J,U$ 可先在互隔的邻域分别换成有界预测，不改变以上量。

## 恒等式

取任一非负有界面函数 $a$，任意 $C^2$ 凸函数 $\Phi$ 定义在全部比值所在的闭区间邻域。记
$$
 \begin{split}
 a_t&=P_t a,\qquad
 I(t)=E[a_t w_t\Phi(R_t)],\\
 B_\Phi(x,b)&=\Phi(x)-\Phi(b)-(x-b)\Phi'(b),\\
 \lambda_t(d\xi,dy)&=a_t(\xi)b_t^J(y)b_t^U(y)\,\pi(d\xi)M(\xi,dy).
 \end{split}
$$
则对 $0\le c<d\le T$，
$$
 \boxed{\begin{aligned}
   I(d)-I(c)+2\int_c^d\!\int\Phi(r_t(y))\,d\lambda_t\,dt
     ={}&\int_c^d E\int a_t w_t\Phi''(R_t)|D_yR_t|^2\,M(dy)\,dt\\
        &+2\int_c^d\!\int B_\Phi(r_t(y),R_t)\,d\lambda_t\,dt .
 \end{aligned}}                                                     \tag{1}
$$
取 $\Phi=1$，这就是有权的条件协方差分解。再取 $\Phi(x)=x$ 得对应的一次矩分解。因此右端不等于零时，从左侧的两份较晚信息合成一项较早的信息严格有损失。右端两项依次量化移动面记录及该截面不同位置上比值的差。

为证，任一固定上侧读数 $G$ 在高度 $t$ 的面预测 $p_t^G$ 满足 $\partial_t p_t^G=A p_t^G$，按 Markov 性和剩余正时间余量在二次空间求导。此式对 $G=JF,JU$ 也成立。按[链式 (2)](../20261211-ising-c4-05/energy/chain.md)，
$$
      (\partial_t-A) w_t^G=-2\int b_t^J(y)b_t^G(y)\,M(dy),
                       \qquad G=F,U .                              \tag{2}
$$
右端在二次空间中成立，$w_t^G$ 是三个真预测的多项式。对 $P(x,b)=b\Phi(x/b)$，两偏导是 $\Phi'(x/b)$ 和 $\Phi(x/b)-(x/b)\Phi'(x/b)$，Hessian 对两个梯度的收缩为 $w_t\Phi''(R_t)|D_y R_t|^2$。于是
$$
 \begin{split}
 (\partial_t-A)(w_t\Phi(R_t))
   ={}& w_t\Phi''(R_t)\int |D_yR_t|^2 M(dy)\\
      &-2\int b_t^J b_t^U\,[\Phi(R_t)+(r_t-R_t)\Phi'(R_t)]M(dy).
 \end{split}
$$
和 $a_t$ 配对并积分即得 (1)。$t>0$ 时 $a_t\in\operatorname{Dom}A$，$c=0$ 用强连续性。时间导数的普通链式使用二次可微路径、有界一阶导及导数的连续性，差商有二次强极限故其平方一致可积。能量项在固定区间一致有界，采用 $M(P)$ 的二次矩及固定几何下各梯度的上确界。对一枚随 $t$ 移动的磁窗，用遍历区间的一组共同分离壳在各小时间段取版本即可。

## 无末端剩余量的情形

也允许 $J$ 是位于高度 $T$ 的一枚非负非零光滑紧支面磁窗，$F,U$ 的最低高度仍严格高于 $T$，$J$ 是单时刻磁迹，对 $d<T$ 作上述推导。有
$$
       \lim_{d\uparrow T} I(d)=0,\qquad
       E[a w_0]=2\int_0^T\int d\lambda_t\,dt.                      \tag{3}
$$
此时 (1) 可取 $c=0,d=T,I(T)=0$。为证，$J$ 给定 $\xi_d$ 的均方误差随 $d\uparrow T$ 趋零，由单面半群强连续。故 $E w_d\to0$。另有 $|w_t^F|\le C w_t^U$，常数对 $0\le t<T$ 一致。只需处理 $d$ 靠近 $T$。对 $J$ 中每个磁点，将底面移至高度 $d$，在该点正下方取固定半径 $R$ 的半盒，$F,U$ 在大固定倍外，$R$ 依赖剩余余量。按[逐面比值 (2)](annealed.md)的有序差上盖及清洁 Harnack，$F$ 的条件协方差绝对值至多 $C$ 乘与 $U$ 的协方差。参考比的下盖对磁点的紧支撑一致。逐磁点用正权积分后即得。对每个 $d<T$，$b_t^J$ 的处理仍可以分离壳进行，常数可依赖 $d$。先用 $\Phi=1$，再对一般 $\Phi$ 用有界性及右端非负收敛，证明 (3) 及 (1) 的所述延伸。

特别地，对 $a\ge0$，$E[a w_0]>0$ 时，
$$
 \frac{E[a w_0 \Phi(R_0)]}{E[a w_0]}
       \le
    \frac{\int_0^T \int \Phi(r_t(y))\,d\lambda_t\,dt}
         {\int_0^T \int d\lambda_t\,dt}.
$$
若 $a=1$，$\Phi''$ 在相应区间严格有正下界，且取等，则 $u_F$ 是 $u_U$ 的仿射函数。确实 $B_\Phi$ 项为零给几乎所有 $t$ 和 $\pi$ 几乎所有面记录，$r_t(y)=R_t(\xi)$ 对 $M$ 几乎所有 $y$ 成立。另一项为零给 $D R_t=0$。由平面混合和自伴半群，零能量变量为常数。可直接用时间平移的混合极限识别 $P_s$ 的不动点，紧支撑柱先用分离相对表再二次逼近。因此 $R_t$ 常数，$D(v_t-R_t u_t)=0$，再用 $P_t$ 得初始预测仿射关系。

(1) 的区间积分含两个方向的预测，$J$ 仍在移动面的前方。它尚未证明两个不同截面间的**瞬时**标记信息单调，也没有将 $r_t$ 本身置于位置和记录的联合型域。
