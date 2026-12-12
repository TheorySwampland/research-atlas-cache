# 从二次标记到一次标记的强迹

本端 ising-c4-07，Lacia。沿用[联合闭型 (1)–(2)](../shell/form.md)、[梯度交织 (1)](../shell/transfer.md)、03 [点标度 (6)、(9)](../../20261211-ising-c4-03-even-channel/mark.md)、[小片正负矩 (1)–(2)](../../20261211-ising-c4-03-even-channel/mass.md)、[两种单位](../../20261211-ising-c4-03-even-channel/plane/chain.md#单位)、t16v [位置比较 (1)](../../20261211-tangent-uniqueness/harnack/rotation/density.md)及各自候选前提。记 $M=M_2$、$M_1$ 分别为同一固定参考正磁窗 $H$ 下的二次与一次标记，已包含单位常数。$d\mu_j=\pi(d\xi)M_j(dy)$；$d\nu=\pi(d\xi)M(dy)M(dz)$。$g(s)$ 表磁二点平方根，$\alpha,\beta$ 是滑动幂，$1/2<\alpha\le\beta<3/4$。全部论证在任一真实磁切线上。$M_1$ 与 $M_2$ 互奇异。

## 结论

记 $\mathscr V=\operatorname{Dom}\sqrt K$ 为二次标记联合型域，$K$ 为带势标记生成元，记 $\|\cdot\|_{\mathscr V}$ 为非齐次型范数。固定有界位置方片 $S$。对 $0<s\le1$ 的二幂网格，以 $\mathcal P_s U$ 表将 $U(\xi,y)$ 在每枚网格方片上按 $M$ 取平均，不改变面记录。存在保持正性的线性迹 $\mathfrak T$，使任意 $U\in\mathscr V$ 和每个固定 $1\le q<2$ 满足

$$
 \boxed{\begin{aligned}
   \left\|\int_S|\mathcal P_s U-\mathfrak T U|\,dM_1\right\|_{L^q(\pi)}
                       &\le C_{q,S}\,s g(s)\|U\|_{\mathscr V},\\
   \|\mathfrak T U\|_{L^{1+\eta}(\mathbf1_S\mu_1)}
                       &\le C_S\|U\|_{\mathscr V}
                            \qquad\text{对某个 }\eta>0.
 \end{aligned}}                                                     \tag{1}
$$

若另有某个 $\sigma>0$ 使 $U\in L^{2+\sigma}(\mathbf1_{S^+}\mu_2)$，$S^+$ 为固定加宽片，则存在 $\eta',\theta>0$ 使

$$
 \boxed{\quad
   \left\|\int_S|\mathcal P_s U-\mathfrak T U|\,dM_1
                         \right\|_{L^{2+\eta'}(\pi)}
        \le C_{S,\sigma}s^\theta
              \big(\|U\|_{\mathscr V}+
                        \|U\|_{L^{2+\sigma}(\mathbf1_{S^+}\mu_2)}\big) .
       \quad}                                                       \tag{2}
$$

这里网格尺度以充分小为准，使所用网格片都在 $S^+$ 内。以上两种收敛也给 $\int_S|\mathfrak T U|dM_1$ 的相应范数界，删去小幂因子即可。常数与场律及 $U$ 无关，参考和片的几何参数固定。这个迹对于逐记录位置连续的输入就是该连续版本在 $M_1$ 下的值。它不能据此延拓为整个 $L^2(\mu_2)$ 上的同类映射。

## 两种小片质量与跳率

令 $Q$ 为紧区内边长 $s$ 的小方片，$P\subset Q$ 为其任一半边长子片，$a_Q=\Gamma_\xi(A_s^{x_Q},H)$，其中 $A_s^{x_Q}$ 是相应尺度内一枚固定形状的正磁平均，$x_Q$ 为中心。由所引[点标度 (9)](../../20261211-ising-c4-03-even-channel/mark.md)和[小片质量 (1)](../../20261211-ising-c4-03-even-channel/mass.md)，

$$
 \begin{aligned}
    M_1(Q)&=s g(s) a_Q Z_{1,Q},&
    M_2(Q)&=s^{-1}a_Q^2 Z_{2,Q},\\
    a_Q&\ge c s^D,&
    k(y,z)&\ge c a_Q^{-2}\qquad(y,z\in Q,\ y\ne z).
 \end{aligned}                                                      \tag{3}
$$

$D$ 某个固定有限正常数，$Z_{j,Q}$ 及倒数的每个固定阶矩有一致上盖。前两式将确定常数吸收到 $Z$ 内，$s^2 a_Q/E a_Q$ 与 $s^2 a_Q^2/E a_Q^2$ 正是两种归一尺度。参考从各点正上方移到 $H$ 时在紧区一致可比。$k$ 用[尺度比较 (1)](../../20261211-tangent-uniqueness/harnack/rotation/density.md)，即使 $y,z$ 的间距远小于 $s$ 也由小尺度协方差的上盖得到。$a_P\asymp a_Q$ 逐面成立，按固定倍数清洁链比较。网格边界对两标记质量均为零，由各自期望测度的绝对连续性，一切网格可数。

写 $U_Q=\int_Q U dM/M(Q)$，同时记

$$
            I_Q=\iint_{Q\times Q} k(y,z)|U_y-U_z|^2 M_yM_z .
$$

由 Cauchy 及 (3)，逐面有

$$
  |U_P-U_Q|\le \frac{C a_Q\sqrt{I_Q}}{\sqrt{M(P)M(Q)}} ,
   \qquad
  M_1(P)|U_P-U_Q|
            \le C s^2 g(s)\,Y_Q\sqrt{I_Q} ,                         \tag{4}
$$

其中 $Y_Q$ 为固定有限组 $Z$ 和倒数的正幂积或和，具有各阶一致上盖。关键是 (4) 最后一个系数中 $a_Q$ 完全抵消。网格上求和，按位置片指标作 Cauchy，有

$$
 \int_S|\mathcal P_{s/2}U-\mathcal P_s U|dM_1
   \le C s g(s)\left(s^2\sum_Q Y_Q^2\right)^{1/2}
                              \left(\sum_Q I_Q\right)^{1/2}.
$$

第一括号有任意阶一致上盖，第二括号有 $L^2(\pi)$ 上盖 $C\|U\|_{\mathscr V}$，因为无权联合型仅含有界势。故在每个 $q<2$ 下可求和，$\sum_{h\le s}h g(h)\le C s g(s)$。固定粗网格的上盖用 $|U_Q|\le M(Q)^{-1/2}(\int_Q |U|^2dM)^{1/2}$ 及同一 Cauchy 即可。因而格均值有极限，定义 $\mathfrak T U$，得 (1) 首行。

## 换网格与提高指数

对两套同尺度网格，可用一枚边长 $C s$ 的方片代替 (4) 中的 $Q$，将有交集的两枚网格片分别与它比较。只需均值所在片和大方片的质量，无须交集质量下盖。大方片重数有界，故两套网格的极限相同。也可以取任意固定比例对边的方片及平移或转动后的网格。非负与位置连续输入的结论由均值定义直接得到。

记 $p>1$，在一片上有
$$
       M_1(Q)|U_Q|^p
             \le M_1(Q)M(Q)^{-1}
                               \int_Q |U|^p dM .
$$
对 $p=3/2$ 及 $U\in L^2(\mu_2)$，由 (3) 的粗正幂下盖、总质量矩、网格数目与 Hölder，得

$$
             \|\mathcal P_s U\|_{L^{3/2}(\mathbf1_S\mu_1)}
                                    \le Cs^{-C}\|U\|_{2,\mu_2}.
$$

具体可逐片用 $M_1(Q)M(Q)^{-3/4}(\int_Q |U|^2 dM)^{3/4}$ 的期望，记录 Hölder 指数四和 $4/3$。两层之差也有同样粗上盖。与 (4) 给的 $L^1$ 正幂插值，在某个 $1+\eta>1$ 仍有可和正幂，得 (1) 次行。

若已知 $U$ 的局部 $2+\sigma$ 次矩，同一粗估计给 $\int_S|\mathcal P_sU|dM_1$ 在记录上的 $L^{2+\sigma/2}$ 范数至多 $Cs^{-C}\|U\|_{2+\sigma,S^+}$。只须对每片的 $M_1(Q)M(Q)^{-1/(2+\sigma)}$ 和 $(\int_Q|U|^{2+\sigma}dM)^{1/(2+\sigma)}$ 用 Hölder，再求和。以记录 $L^1$ 的层差正幂作插值，得 (2)。


## 算子图上的混合分部

若 $u\in\operatorname{Dom}A$，则 $D u\in\mathscr V$，$\|Du\|_{\mathscr V}\le C\|(1+A)u\|$，由[梯度交织](../shell/transfer.md)。故[有限反演 (1)](slot.md)在这整个算子图上满足

$$
   \boxed{\quad
      \mathcal T_u(f;P)=E\int f(y)P\,\mathfrak T(Du)(y) M_1(dy) .
       \quad}                                                       \tag{5}
$$

右边由 (1) 及磁多项式的矩界连续。预测核上 $D u$ 位置连续，故 (5) 由预测的原式和图逼近得到。特别这里得到的记录边际对 $\pi$ 绝对连续。$D u\ge0$ 时该迹非负。对 $v=v_{r,x}$，[物理梯度轻微高矩](slope.md)按每个固定 $r,x$ 的坐标与参考换元给 (2) 所需的额外输入。其常数未在 $r\downarrow0$ 一致。

再取 03 [混合分部 (1)](../../20261211-ising-c4-03-even-channel/boundary.md)内的 $P=P(v_1,\ldots,v_k,m_1,\ldots,m_n)$，其中 $v_i$ 是有界正高度紧支预测，$m_j=\xi(g_j)$。令 $J$ 为一或读 $f$ 支撑外正距离资料的任意有界函数。对任意 $u\in\operatorname{Dom} A$ 有

$$
 \boxed{\begin{aligned}
 E[J P L_f u]
   &= E\int J f\sum_i P_{v_i}D_yv_i\, D_yu\,M(dy)\\
   &\qquad + E\int J f\sum_j P_{m_j}g_j(y)\,
                                      \mathfrak T(Du)(y) M_1(dy).
 \end{aligned}}                                                     \tag{6}
$$

确实第二项同 (5)，第一项用 $D v_i$ 的紧片确定上盖、$M$ 的质量矩和磁窗矩，左边由[速度图 (3)](../../20261211-tangent-uniqueness/harnack/rotation/rate.md)连续。故可以在 03 稿中沿预测算子核取极限。对 $u=v_{r,x}$、$f=\rho_x$ 的二次位置本征方程和 $J=1$，(6) 仍成立，左边为 $r\lambda_r E[Pv_{r,x}]$。按[有限反演 (2) 后](slot.md)用 $f=b_N$ 和 $u=v_N$ 先去外截断，再送 $N$ 到无穷。第一项用 $\sqrt{b_N}D v_N$ 的二次强收敛，另一因子用 $\sqrt{\rho_x} D v_i$ 的各阶记录质量矩，见 t16v [通量 (5)](../../20261211-tangent-uniqueness/harnack/rotation/flux.md)。一次标记项只在固定紧片上使用，故由 (1) 及 $A$ 图强收敛即够。

这里的速度 $f$ 在一般的 (6) 中是光滑紧支。两种标记的标量联合微分并未因此相同。$\mathfrak T$ 的输入是物理标记向量本身，连续性需要联合型正则，尤其不把 $D u$ 看成可直接在 $M_1$ 下重取版本的 $L^2(\mu_2)$ 变量。
