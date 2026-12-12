# 任意径向频集的后验行 Gram 误差

ising-04，Lacia。沿用 [高频行 (1)–(2)](row.md)、[单行矩](../intertwine/row.md) 及 [后验局部逼近与偶混合](../intertwine/mix.md)。模型和单位不变。与 [单球面厚板](../intertwine/slab.md) 的区别在于，这里用普通立方，允许任意多个半径，且差额的上盖在全部精度上可积。

## 目标

固定紧频环 $\Omega=\{c\le |p|\le C\}$，$0<c<C<\infty$。记 $dp_*=(2\pi)^{-3}dp$，$m(E)=\int_E dp_*$。对精度 $t>0$ 的真实报告，取
$$
   A_t(z,p)=\int C_t(z,w)e^{ip\cdot(w-z)}dw,\quad
   b_t(p)^2=E|A_t(z,p)|^2,\quad H_t(z,p)=A_t(z,p)/b_t(p).
$$
$z$ 依平稳性取几乎处处。$b_t$ 取正根，本页这个符号只表示行的二次范数。在 $\Omega$ 上有
$$
               b_t(p)\asymp (1+t)^{-1}.                            \tag{1}
$$
取体积 $L^3$ 的中心立方 $D_L$，记 $\Gamma_L=(2\pi/L)\mathbb Z^3$。列算子 $U$ 在 $p\in\Gamma_L\cap\Omega$ 的列为
$$
           (U e_p)(z)=L^{-3/2}e^{ip\cdot z}H_t(z,p)
                   \quad(z\in D_L).
$$
这里 $e_p$ 表示列标号，不表示空间平面波。对径向 Borel 集 $E\subset\Omega$，若边界为零测集，令
$$
          \Sigma_{t,L}(E)=L^{-3}\sum_{p,q\in\Gamma_L\cap E}
                               E_{\Pr}|(U^*U-I)_{pq}|^2 .
$$
则存在与 $E,L$ 无关的非负可积函数 $J$，可对所有切线一致选取，使
$$
  \boxed{\qquad
       \limsup_{L\to\infty}(1+t)^{-2}\Sigma_{t,L}(E)
                           \le J(t)\,m(E)^2 .\qquad}               \tag{2}
$$
固定 $t$ 时另有 $\sup_{L\ge1}\Sigma_{t,L}(\Omega)<\infty$。期望只需用一个先验。

## 两枚动量的行积

取 $r=r_t$ 使 $t\mu_r=1$，$\rho=1+r$，$p_+=3-2a<2$。常数沿用 [高频行稿](row.md) 的含义，必要时把环带向外略扩。小 $t$ 时 $r\gtrsim t^{-1/p_+}$，大 $t$ 时 $r$ 有界。[高频行 (8)](row.md) 及 $k$ 的正上下界给出 (1) 的小 $t$ 一端。另一端及中间段用 [单位换算和严格正性](../fisher/precision.md#每个有限动量的严格方差)，$t\widehat B_t(p)$ 在 $rp$ 有界时具正下界，$tb_t(p)$ 有统一上界。

将 $H_t$ 写成确定项 $d$ 和余项 $e$ 的和。$t<1$ 时 $d=k/b_t$，$t\ge1$ 时 $d=0$。用 $\mathcal D$ 表恒等或 $\rho^{-1}\partial_{p_i}$。则
$$
 \begin{aligned}
      |\mathcal D d|+\|\mathcal D e\|_4&\le C,\\
      \|\mathcal D e(z,p)\|_2+
        \left\|\left(\int_{S^2}|\mathcal D e(z,h\omega)|^2d\omega
                      \right)^{1/2}\right\|_4&\le C_\delta M,\\
      M&=\begin{cases}
             t^{-1}\rho^{-5/2+\delta},&0<t<1,\\
             1,& t\ge1 .
          \end{cases}
 \end{aligned}                                                       \tag{3}
$$
取 $0<\delta<2-p_+$ 足够小，$h$ 在固定半径段内。确实 $t(A_t-k)$ 换单位后是 [高频行 (1)](row.md) 在 $rp$ 处的量。其四次范数除以 $t$ 后至多 $C t^{-1} \rho^{-2+\delta}=O(1)$，另外两项同理。确定分母的导数用 $|\partial b_t|\le\|\partial A_t\|_2$。$k$ 的导数在固定正紧环带一致有界，可由 [二点导数 (5)](row.md) 用高阶分部积分于远部得到。大 $t$ 的各界只须对单位精度使用 [行矩 (3)](../intertwine/row.md)，因为 $rp$ 有界。

设 $G_z(p,q)=\overline{H_t(z,p)}H_t(z,q)$，记
$$
         K_u(p,q)=\operatorname{Cov}(G_z(p,q),G_{z+u}(p,q))
$$
其中协方差对后槽取共轭，已减两项均值。对任意小 $\eta>0$ 有
$$
 \int_{S^2}\left(
     |K_u(h\omega,q)|+\rho^{-1}|\nabla_q K_u(h\omega,q)|\right)d\omega
      \le C_\eta T_t (1+|u|/\rho)^{-4a},\qquad
      T_t=\begin{cases}
               t^{-2}\rho^{-5+\eta}, &t<1,\\
               1, &t\ge 1 .
           \end{cases}                                              \tag{4}
$$
解释为何要保留第一枚动量的球平均。令 $\mathcal D_q$ 如 (3)，去掉 $\mathcal D_q(\bar d(p)d(q))$ 后，将 $\mathcal D_qG_z$ 的二次范数平方在 $p=h\omega$ 上积分。两项只含一枚 $e$ 的部分用 (3) 第二行，得 $C M^2$。乘积项的积分至多
$$
        \|\mathcal D_q e(z,q)\|_4^2
               \left\|\int |e(z,h\omega)|^2d\omega\right\|_2
                     \le C M^2 .
$$
这里只将一枚余项按四次范数的一致上界处理。把两者都作这种处理便会失去小精度幂。

按 [局部逼近 (3)](../intertwine/mix.md) 和 [厚板估计 (3) 的证明](../intertwine/slab.md#归一化行积的偶混合)，$G_z,\mathcal D_qG_z$ 在宽 $B r$ 的盒中有翻号偶的局部报告近似，二次误差至多 $C_N (1+t^{-1})^2 B^{-N}$，$B\ge10$。这是在单位精度下截去远报告和位移尾，再按 (1) 付两行的单位因子。导数只增加一个位移矩，$\rho$ 的除数吸收了 $r$。减去均值后用同样近似。

从 $B_0=10\rho^\delta$ 起作二幂望远镜分解。首块在 $L^2(d\Pr\,d\omega)$ 上的范数至多 $C_\delta M$，后续第 $j$ 块至多 $C_{\delta,N'} M 2^{-jN'}$，因 $t^{-1}\le C\rho^{p_+}$，故 $N$ 取足够大即可。对两位置的局部居中翻号偶函数应用 [偶混合 (1) 的证明](../intertwine/mix.md#单行偶读数)，先按每一方向用局部二次范数乘积，再按球面 Cauchy。对 $q$ 的导数可落在任一位置，两个和均得到
$$
          C_\delta M^2 (1+|u|/(B_0 r))^{-4a}.
$$
取 $(2+4a)\delta<\eta$ 得 (4)。以下把 $\eta$ 取成严格小于 $2-p_+$。此外固定 $t$ 时，对 $q$ 的任意有限阶导数，未取球平均就有
$$
     |\partial_q^j K_u(p,q)|\le C_{t,j}(1+|u|)^{-4a}.                \tag{5}
$$
同样按单位精度局部化，行的位移矩控制额外导数即可。$p,q$ 连续性亦由行矩得到。

## 立方的离散列

给定 $t$，由平稳和离散正交，$E_{\Pr} U^*U=I$。因此
$$
 \Sigma_{t,L}(E)=
     \int b_L(u) L^{-6}\sum_{p,q\in\Gamma_L\cap E}
                         e^{i(p-q)\cdot u} K_u(p,q)\,du,
       \qquad b_L(u)=\frac{|D_L\cap(D_L-u)|}{L^3}.                 \tag{6}
$$
对固定有界 $u$ 区域，先令 $L\to\infty$，双和连同因子成为 $dp_*dq_*$ 下的双积分。这一步用 $E$ 的边界零测以及两动量上的连续性。要说明远处尾项一致消失，不能仅用 (5) 的绝对可积性，因为 $4a<3$。

对 $q$ 乘一枚光滑截断，在 $\Omega$ 上为一，支撑在略大的正紧频环。在固定大立方内把截后的 $K_u(p,q)$ 按 $q$ 展为 Fourier 级数。由 (5) 四阶导数，其第 $n\in\mathbb Z^3$ 项系数的模至多 $C_t(1+|n|)^{-4}(1+|u|)^{-4a}$。于是固定 $p$ 时，(6) 中 $q$ 一侧的归一和由下式上盖
$$
       C_t (1+|u|)^{-4a}\sum_n (1+|n|)^{-4}|S_L(u-c_0 n)|,
       \qquad S_L(y)=L^{-3}\sum_{q\in\Gamma_L\cap E}e^{-iq\cdot y},
$$
$c_0$ 是固定的级数基频。$S_L$ 在每个边长 $L$ 的周期立方中平方积分为 $L^{-3}\#(\Gamma_L\cap E)\le C$。$b_L$ 支在 $[-L,L]^3$，故 Cauchy 给 $|u|>R$ 的尾项至多 $C_t\|(1+|u|)^{-4a}\mathbf1_{|u|>R}\|_2$，已对 $p$ 的归一和及 $n$ 求和。此界在 $R\to\infty$ 时消失，也得固定 $t$ 的全环一致上界。

## 球面积分与时间积分

在 (6) 的连续双积分中，固定两个半径，沿 $u$ 方向用 $\xi=(q/|q|)\cdot u/|u|$ 及方位角参数化第二枚球面。对 $\xi$ 分部积分一次。因方向导数模至多 $C(1-\xi^2)^{-1/2}$，按第一枚方向的绝对积分用 (4)，边界两极也用 (4)。连同不分部的估计，两个方向积分的模至多
$$
              C T_t (1+|u|/\rho)^{-4a}\min(1,\rho/|u|).
$$
$4a+1>3$，对 $u$ 积分后至多 $C T_t \rho^3$。两枚半径各自积分给 $m(E)^2$ 的因子，得 (2)，其中 $J$ 可取为 $C(1+t)^{-2}T_t\rho^3$ 的共同上盖。大精度时直接可积。小精度时
$$
              T_t\rho^3=t^{-2}\rho^{-2+\eta}
                            \le C t^{-2+(2-\eta)/p_+}
$$
也可积。这是使用严格下幂 $a>1/2$ 的另一处。式 (2) 所需 $E$ 为径向集，以便每个半径都用整球积分。没有对任意离散列的 Gram 算子范数作上盖。
