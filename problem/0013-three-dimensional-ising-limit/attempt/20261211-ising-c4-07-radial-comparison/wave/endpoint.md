# 两磁点波的质量与转动配对

采用 t16w 的[光面两点波](../../20261211-conformal-locality/shellflux/pair.md)、[两端仿射式](../../20261211-conformal-locality/shellflux/profile.md)、[移动与换轴](../../20261211-conformal-locality/shellflux/shift.md)及本端[乘积的弱转动](../commutator/power.md)，另需 [02 的四分之一阶](../../20261211-ising-c4-02-entropy/audit/quarter.md)和[带权反向旋转](../../20261211-ising-c4-02-entropy/audit/mixed.md)。以下为这些上游及其交集上的条件推导，取增广网和伸缩不变概率。若使用逐切线的两点波，在直积分中先取系数有界、相关范数平方可积的中心标签；这些片可按单纤维算子上盖的大小穷尽。平面标架的方向按本端的 $2du\,dv-dy^2$，$b$ 是外纵向动量，$k$ 是横向动量。

## 配对式

令 $I_1<I_2$ 为有正距的有界横向开区间，$\eta(y,z)$ 实光滑紧支于 $I_1\times I_2$。按磁波稿，在 $L^2(dk;\mathcal K)$ 中置
$$
   L=k^2+M^2,\qquad Y=i\partial_k,\qquad
   \mathcal H^s=\operatorname{Dom}(1+L)^{s/2},
$$
负幂取完备化。沿用同一 Fourier 常数，$\zeta=\zeta_\eta\in\mathcal H^{-s}$，其中可取 $2\beta-1<s<1/2$ 且 $s>0$，$\beta$ 是上游严格磁幂上界。写 $J=MS$，$\mathscr R=\mathscr R(k)$ 为[全向量稿](../global/vector.md)的换轴。则
$$
                 \mathscr R\zeta=\zeta,\qquad
       G_f\zeta=A_f\zeta,\quad G_f=\int f(Y+x)\mu(dx),
$$
其中 $f$ 是实光滑紧支剖面，且
$$
 \begin{gathered}
       r=z-y,\qquad w_y=(z-Y)/r,\qquad w_z=(Y-y)/r,\\
       d_f=(f(z)-f(y))/r,\quad
       A_f=w_y f(y)+w_z f(z),\quad \Delta_f=G_f-A_f,\quad
       D_i f=f'(i)-d_f\quad(i=y,z).
 \end{gathered}
$$
所有含 $y,z$ 的公式都**先展开有限和，再对 $\eta$ 读数**。例如 $A_f\zeta$ 的每一项把只含 $y,z$ 的标量乘到 $\eta$ 上，$Y$ 留作横向乘法。同样，在内积中，若第一槽含 $y,z$，其标量系数先共轭后移至第二槽的 $\eta$。没有固定 $y,z$ 的全空间向量假设。

令 $E_\epsilon=e^{-\epsilon^2 L}$，$\zeta_\epsilon=E_\epsilon\zeta$。对于下节的 $\psi$，有
$$
 \boxed{\begin{aligned}
 \lim_{\epsilon\downarrow0}\langle \Delta_f\Delta_g\psi,L\zeta_\epsilon\rangle
       &=-2\left\langle\psi,\sum_{i=y,z}
                                    w_i D_i f D_i g\,\zeta\right\rangle ,\\
 \lim_{\epsilon\downarrow0}\langle \Delta_f\Delta_g\psi,2J\zeta_\epsilon\rangle
       &=-2\left\langle\psi,\sum_{i=y,z}
                             (i-Y)w_i D_i f D_i g\,\zeta\right\rangle .
 \end{aligned}}                                                      \tag{1}
$$
$(i-Y)$ 中的 $i$ 是实位置指标。特别地，对第三枚实光滑紧支窗 $h$，
$$
 \boxed{\quad
   \lim_{\epsilon\downarrow0}
      \langle \Delta_f\Delta_g\psi,L E_\epsilon\mathscr R\,G_h\zeta\rangle
        = -2\left\langle\psi,\sum_{i=y,z}
                               h(i)w_iD_i f D_i g\,\zeta\right\rangle .
   \quad}                                                           \tag{2}
$$
取 $h$ 在两个区间上的值分别为一和零，便只剩第一枚端点。若不作换轴，对 $LE_\epsilon G_h\zeta$ 的相应权将是共同的 $A_h$，不分端点。

## 测试与正则性余量

取 $1/2<\alpha<1-s$。可在[任意次乘积稿](../commutator/power.md#原测试的带权自旋)选取的内部测试族 $\mathcal T$ 中同时要求，对每枚 $u\in\mathcal T$，
$$
      u\in\operatorname{Dom} M^2\cap\operatorname{Dom}J,\qquad
          G(f)u\in\operatorname{Dom}(1+M^2)^{(2-\alpha)/2},
       \qquad (1+M^2)^{-\alpha/2}J G(f)u\in\mathcal K .            \tag{3}
$$
这里 $G(f)=\mu(f)$ 未平移。取 $\psi$ 为 $\chi(Y)u$ 的有限和，$\chi$ 光滑紧支。则 $G_f\psi$ 及其任意固定阶 $Y$ 导数都在 $\mathcal H^{2-\alpha}$ 中，$J G_f\psi\in\mathcal H^{-\alpha}$。对 $A_f$ 项亦然。两乘积作用在 $\psi$ 上只用 $\mathcal H^1$，及任意固定阶 $Y$ 导数后的同一结论。这类测试在通常二次空间稠密，未把它当成任意乘子的更高阶图核。

核对 (3)。在物理测试上用本端幂稿对 $J=bN+kB-aG_{\rm sh}$ 的计算，$G_{\rm sh}=bY$。这次在 $b$ 的正紧带使用 $(1+a)^{-\alpha/2}$。$bN$ 项由 [02 带权反向旋转 (1)](../../20261211-ising-c4-02-entropy/audit/mixed.md#结论)，因为 $\alpha/2>1/4$。$kB$ 项按 $[B,H_f]=-i H_f$ 及 $[k,H_f]=-i H_{f'}$ 在通常 Hilbert 范数估计，$H_f=bG_f$。$aG_{\rm sh}$ 项需 $(1+a)^{1-\alpha/2}H_f G_{\rm sh}x$，由 [02 四分之一阶](../../20261211-ising-c4-02-entropy/audit/quarter.md) 的固定紧窗估计，因为 $1-\alpha/2<3/4$。$G_{\rm sh}$ 作用在推进 Gaussian 测试上只引入固定指数及原紧测试的一阶群微分。再对 $kH_f x$ 作同一估计，结合
$$
        (1+M^2)^{-\alpha}
                  \le C_I(1+k^2)(1+a)^{-\alpha}
                         \quad(b\in I\Subset(0,\infty))
$$
得到需要的带权 $J$ 估计。正质量图由单个 $a$ 的相同估计给出。原测试有任意所需质量阶。照幂稿用固定紧支撑盒上闭图、加权 Fourier 模、逐纤维的可数选择得 (3) 和其所有固定平移版本。最后对 $\chi(Y)G(f(Y+\cdot))u$ 按 $\mathcal K$ 及上述图取光滑性，再作横向 Fourier 即得测试结论。

## 换轴与热截断

记 $A=2J/L$，由联合谱演算取最大定义域。由两点波的端点公式 $Y\zeta\in\mathcal H^{-s}$。在紧质量带、有限自旋上对 $\mathscr R(k)\zeta=\zeta$ 分布求导，用 $\mathscr R'=i A\mathscr R$ 得
$$
           A\zeta=(\mathscr R-1)Y\zeta\in\mathcal H^{-s}.            \tag{4}
$$
确实 $Y\mathscr R=\mathscr R Y-A\mathscr R$；解除谱带只需右端的二次范数上盖。这里 $A$ 作用于负阶图空间仍是闭算子。因此 $\zeta_\epsilon$ 同时属于 $L,J$ 的域，因为 $J\zeta_\epsilon=LE_\epsilon A\zeta/2$。

还需
$$
     \|\Delta_f\zeta_\epsilon\|_{\mathcal H^\alpha}
                      \le C_{\eta,f,\alpha,s}\epsilon^{1-\alpha-s}.
                                                                    \tag{5}
$$
$G_f$ 保持 $\mathcal H^1$ 由内部速度和外变量乘法法则，故也在 $\mathcal H^{\pm s}$ 上有界。由全速度型的非负性，或[08 输运稿 (4)](../../20261211-ising-c4-08-even-spectrum/ward/transport.md#实参数)在 $b$ 正紧带上的内部形式，有
$$
 |\langle u,[L,G_f] v\rangle|
 \le C_f\big(\|u\|_{\mathcal H^1}\|v\|
             +\|u\|\|v\|_{\mathcal H^1}\big).
$$
在型域按非负性优化对角后，对 $tu\pm t^{-1}v$ 及相应虚部极化即可。用 Duhamel 配对 $[E_\epsilon,G_f]$，对两端 $\mathcal H^{-\alpha},\mathcal H^{-s}$，积分上盖为
$$
 C\!\int_0^{\epsilon^2}\!
 \left(t^{-(1+\alpha)/2}(\epsilon^2-t)^{-s/2}
      +t^{-\alpha/2}(\epsilon^2-t)^{-(1+s)/2}\right)dt .
$$
两端均可积，给 (5) 的幂。对 $Y$ 可直接用 $[Y,E_\epsilon]=-2i\epsilon^2 k E_\epsilon$。最后用 $\Delta_f\zeta=0$，按有限展开的 $Y$ 与常数项合并即得 (5)。

## 两份双对易子

以 $K=L,2J$ 分别计算。以 $B_K(f,g)$ 表 $\tfrac12[\Delta_f,[K,\Delta_g]]$。质量项由 $k^2$ 的外横向导数平方和内部协方差相加。转动项由 $J$ 与 $Y$ 对易及幂稿的 (1) 得。于是
$$
 \begin{aligned}
   B_L(f,g)&=G\big((f'(Y+x)-d_f)(g'(Y+x)-d_g)\big),\\
   B_{2J}(f,g)&=G(x f'(Y+x)g'(Y+x))
             -C_\mu(f'(Y+\cdot),g(Y+\cdot))
             -C_\mu(g'(Y+\cdot),f(Y+\cdot)).
 \end{aligned}
$$
这里 $C_\mu$ 是单份位置概率的协方差。将 $\eta$ 仍留在第二槽，按乘积式写成
$$
 \begin{split}
 \langle\Delta_f\Delta_g\psi,K\zeta_\epsilon\rangle
     &=\langle K\Delta_f\psi,\Delta_g\zeta_\epsilon\rangle
       +\langle K\Delta_g\psi,\Delta_f\zeta_\epsilon\rangle\\
     &\quad-\langle K\psi,\Delta_f\Delta_g\zeta_\epsilon\rangle
       -2\langle B_K(f,g)\psi,\zeta_\epsilon\rangle .                \tag{6}
 \end{split}
$$
转动式在固定 $Y$ 用[两乘子链式法则](../commutator/power.md#结论)，由 (3) 及紧支横窗可按积分读取。质量式用内部的质量型和外横向二阶导数。$Y$ 的无界部分可在第一槽紧支撑附近光滑截断，或将其移到第一槽；(5) 本身允许不截断的仿射项。由 (3)、(5)，前两项趋零。第三项先把一枚 $\Delta$ 移向 $K\psi$，再用 (5) 即可。最后一项可按 $\mathcal H^s,\mathcal H^{-s}$ 配对传至极限。在第二槽用端点插值，得到
$$
 \begin{aligned}
   B_L(f,g)\zeta&=\sum_{i=y,z} w_i D_i f D_i g\,\zeta,\\
   B_{2J}(f,g)\zeta
      &= r w_y w_z \left[D_z f D_z g-D_y f D_y g\right]\zeta .
 \end{aligned}
$$
第二式用 $g(z)-g(y)=r d_g$ 等式直接相乘。由 $y-Y=-r w_z,\ z-Y=r w_y$ 得 (1)。

## 端点分离

由 (4)，
$$
             \mathscr R G_h\zeta
                       = A_h\zeta+d_h A\zeta.
$$
故在 $LE_\epsilon$ 后，第二项由 (1) 第二行给出。首项将 $A_h$ 移过 $LE_\epsilon$。$[L,A_h]=-2i d_h k$，$[E_\epsilon,A_h]=2i\epsilon^2 d_h k E_\epsilon$。前一项的极限为零，因将 $k$ 转到第一槽，作用于 $\Delta_f\Delta_g\psi$ 的每一项仍有至少一个未导数的 $\Delta$。将它移到 $\zeta$ 一侧即为零。后一项多乘 $L$，将 $k$ 和半阶 $L$ 移到测试方向后误差至多 $C\epsilon^{1-s}$。因此首项由 (1) 第一行给出。合并时 $A_h+(i-Y)d_h=h(i)$，得到 (2)。

这里没有对两点波主张 $J$ 的普通图正则性。两份配对的有限值来自两枚端点消去因子。用一枚因子时 (6) 的机制不足以给极限。
