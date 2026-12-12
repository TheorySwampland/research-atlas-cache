# 同一中心在两种面法向上的差

Lacia，ising-07。采用[单点上下界 (1)](sandwich.md)、[整外表 (2)](supremum.md)、t16v [镜奇投影 (2) 及末段双镜结论](../../20261211-tangent-uniqueness/defect/mirror-rank.md)和各自候选输入。固定一条实际切线 $X$，$g=\sqrt{K_X}$。$h_r^{[n]}$ 表在过零且法向为单位向量 $n$ 的平面上读取同一枚磁单位首态，中心零、半径 $r$。由于水平正交不变，这是整场概率空间中的读数，$h_r^{[n]}=h_r^{[-n]}$。$R>0$ 时 $\mathcal O_R$ 给出欧氏球 $B_R(0)$ 的开外域体场资料。

## 结论

有统一的
$$
   \boxed{\qquad
       \left\|E[h_r^{[n]}-h_r^{[m]}\mid\mathcal O_R]\right\|_\infty
                         \le C (r/R) g(R)
                       \quad(0<r\le R,\ n,m\in S^2).
         \qquad}                                                   \tag{1}
$$
特别取球面概率平均 $\bar h_r$，则 $h_r^{[n]}-\bar h_r$ 对所有远端一次测试都只有该级的配对。这是小半径的首阶上盖，未给出两法向之差除以 $r$ 后的极限。

## 先把内端截到一枚圆片

记 $P_s^{[n]}$ 为给出相应面中半径 $s$ 的圆片，$F_s^{[n]}=P_s^{[n]} h_r^{[n]}$。对 $s\ge r$ 有
$$
                 \|h_r^{[n]}-F_s^{[n]}\|_1
                                   \le C (r/s)g(s).
$$
当 $s\ge2r$，取[上下界 (1)](sandwich.md)中半宽 $s/2$ 的方片，两界也都可由圆片读取。当 $s<2r$ 放宽常数，直接用首态二次上盖。并且在 $R\ge C_*s$ 时，
$$
        \left\|E[h_r^{[n]}-F_s^{[n]}\mid\mathcal O_R]\right\|_\infty
                                   \le C (r/s)g(s).                 \tag{2}
$$
确实误差模被上述内方片上的非负夹距上盖，给出远端后夹距的条件均值至多为原均值固定倍，由近远相对密度；小倍率时用[首态上确界 (1)](ultracontract.md)。圆片投影仍在水平正交变换下不变，翻号为奇。

## 双镜求和

若 $m=\pm n$，则 (1) 显然。否则 $n+m,n-m$ 是两正交法向。以它们为法向的两张过原点的镜都交换两张无向平面。取 $s\ge r$，令
$$
       U_s=(F_{2s}^{[n]}-F_s^{[n]})
                            -(F_{2s}^{[m]}-F_s^{[m]}).
$$
$U_s$ 对两镜各自为奇，翻号也是奇。故在 $R\ge C_*2s$ 时
$$
 \begin{aligned}
       \|E[U_s\mid\mathcal O_R]\|_\infty
          &\le C(s/R)^{1+\gamma}\frac{g(R)}{g(s)}\,\|U_s\|_1\\
          &\le C(r/R)g(R)(s/R)^\gamma .
 \end{aligned}                                                       \tag{3}
$$
首行用 t16v [镜奇稿 (2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)，双镜使偶极项为零。具体可先用欧氏旋转将两镜化成格坐标站镜，内端的两张面读数用半径 $3s$ 球内有界体柱逼近，做两镜和全翻号的奇投影。外端先用远域有界体柱，格极限只传递配对及一次范数。固定倍率球盒互换只改常数。再用固定正间隙的双向密度和一次逼近，即得首行。该步与[双镜传递](../../20261211-tangent-uniqueness/defect/thermal-bound.md#双镜奇的上盖传给切线)相同，在此取磁行。无需两法向之间夹角的正下界。

从 $s=r$ 至 $s$ 为 $R$ 的一固定小倍按二幂相加。最小档 $F_r^{[n]}-F_r^{[m]}$ 的一次范数至多 $C g(r)$，用同一个双镜式。最大档外的余数用 (2)。若 $R/r$ 不够大，直接用[首态上确界](ultracontract.md)和滑动幂。得 (1)。

## 推进的弱测试

取紧支在 $\{t\ge1\}$ 的正时间光滑体磁窗 $f_1,\ldots,f_k$，$Z$ 为这些坐标的多项式或有界光滑函数，导数有多项式上盖，$u_Z$ 为其零面预测。取 $n=e_3$。以 $\delta_i Z$ 为绕原点混合第 $i$ 水平轴和竖轴的转动微分。由于 $\bar h_r$ 对整个旋转群不变，
$$
       \boxed{\quad
           |E[h_r^{[e_3]}\delta_i Z]|
                  \le C r\,E|\delta_i Z|,\qquad 0<r\le1 .
          \quad}                                                    \tag{4}
$$
可先把 $R$ 取为 $1/2$，导数仍支在远域。微分按二次差商或先对固定 $r$ 配对，磁窗矩由 Wick 上盖。由[刚体推进配对 (2)](../../20261211-tangent-uniqueness/shell/ground/boost.md)，左端即 $|\langle J_i h_r^0,u_Z\rangle|$。此界不支付首态水平平均，但支付测试的欧氏转动导数，未断言 $J_i h_r^0/r$ 在整个二次空间有界。
