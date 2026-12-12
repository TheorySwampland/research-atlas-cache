# 静止零行的单积分等号

Lacia，ising-max-02。题定模型、实际磁切线、真实长度 $\Lambda$、静止角 $S$ 与正质量 $M$ 均沿用[静止零行 (1)–(6)](scalar.md)（8259c28c）、[全族版 (1)–(5)](family.md)（0f843977）及各自候选输入。另用 t16w [逆权与相容伸缩 (1)][schur]（Git blob ded05d3e2c29）。本页内积右线性，Fourier 核取 $e^{-it\xi}$。先给两种测度都可用的换元，随后仅在同一逆权上用尺度群。

## 无权的半轴条件

对[全族版 (2)](family.md#内部条件)的可数表或[零行版 (3)](scalar.md#测什么)的逆权，统一写
$$
      z_r=z_{r,0},\quad F(r)=\|z_r\|^2,\quad
      q(t)=z_{|t|}/F(|t|),\qquad w(t)=e^{-itM}q(t).
$$
有
$$
 \boxed{\quad
   \forall L>0,\quad\operatorname{supp}\widehat{\mathbf1_{M\le L}q}
                                     \subset[-L,L]
   \quad\Longleftrightarrow\quad
   \operatorname{supp}\widehat w\subset(-\infty,0].
      \quad}                                                       \tag{1}
$$
均按普通温和分布，$\|q(t)\|=O(|t|^{-\delta_+})$ 于零端且无穷端有界。若左侧成立，先限质量在 $[0,L]$，以宽至多 $\epsilon$ 的区间切割质量，在每段以左端代替 $e^{-itM}$ 中的质量。每一项的上频率不超过 $\epsilon$。按向量范数支配收敛先去分割后去 $L$ 即得右侧。反向在同一有限段把 $w$ 乘回 $e^{itM}$，相同逼近给上支撑 $L$，由 $q$ 的偶性得下支撑。无需假设 $M$ 有密度。

## 一枚向量

以下用逆权 $\tau$，$d=1/2+\delta,\ 0<\delta<1/4$。记 $z=z_1$，$F(r)=B_0 r^{2\delta}$。内部几何伸缩 $U_s=e^{isD}$ 有
$$
       U_s z=e^{-\delta s} z_{e^s},\qquad U_sMU_s^*=e^s M .
$$
置 $w_+=e^{-iM}z,\ w_-=e^{iM}z$，下标只指 $t$ 的符号。则
$$
 \boxed{\quad
      \text{(1) 两侧成立}
       \quad\Longleftrightarrow\quad
      w_+\in\operatorname{Dom}e^{\pi D},\qquad
         e^{\pi D} w_+=e^{-i\pi\delta} w_- .
       \quad}                                                       \tag{2}
$$
确实 $B_0 w(t)=|t|^{-\delta}U_{\log |t|}w_{\operatorname{sgn}t}$。在 $D$ 的任意有界谱段表示，先乘 $e^{-\epsilon|t|}$。令 $\epsilon\downarrow0$，由 Gamma 积分，在 $\xi>0$ 内紧段的 Fourier 变换除共同归一外是
$$
    \Gamma(a)\xi^{-a}
     \big(e^{-i\pi a/2} w_+(p)+e^{i\pi a/2} w_-(p)\big),
                 \qquad a=1-\delta+ip,\quad p=D .
$$
该极限在所述双紧段一致于每个标量因子，且在全实轴有原分布的 Fourier 极限。首因子在双紧段可逆，故消失等价于
$w_-(p)=e^{i\pi\delta}e^{\pi p}w_+(p)$。穷尽有界谱段，等号右端的范数由 $w_-$ 支付，所以得到全定义域。反向也只需在每个有界段测试。

## 积分的精确余量

记 $a(p)=e^{\pi p}(1+e^{2\pi p})^{-1/2}$，$b(p)=(1+e^{2\pi p})^{-1/2}$。用同一对长度的差、和两枚时间读数
$$
  L(u)=\langle z_1,e^{-i(u-1)M}z_u\rangle,\qquad
  H(u)=\langle z_1,e^{i(1+u)M}z_u\rangle .
$$
则有
$$
 \boxed{\begin{aligned}
  \mathcal D
    &=B_0+\frac2\pi\int_1^\infty u^{-1/2-\delta}
       \left(\frac{\Im L(u)}{u-1}-
             \frac{\Re(e^{-i\pi\delta} H(u))}{1+u}\right)du\\
    &=\big\|a(D)w_+-e^{-i\pi\delta} b(D) w_-\big\|^2\ge0,\\
  \mathcal D=0
    &\quad\Longleftrightarrow\quad
       \tau\text{ 几乎处处的实际磁切线全律以 }d\text{ 伸缩协变}.
 \end{aligned}}                                                     \tag{3}
$$

楔实结构 $C_W$ 保持 $M,\Lambda,\ker S$，在几何换元下相容，单磁谱表示中为逐质量共轭，故低质量系数取共轭，固定 $z$。于是 $C_W w_+=w_-$，$C_W D C_W=-D$。若 $s=\log u$，有
$$
     \langle w_+,U_s w_+\rangle=e^{-\delta s}L(e^s),\qquad
     \langle w_+,U_s w_-\rangle=e^{-\delta s}H(e^s).
$$
第一项在 $s\mapsto-s$ 时取共轭，第二项不变。第一项的实部可完全计算。对 $u\ge1,\ |h|\le u-1$，$\cos(hM)z_1$ 落在 $L_u^0$ 且低质量系数不变。后者从质量趋零时 $\cos(hm)=1+O_h(m^2)$ 及 06 零行估计即得。因此
$$
          \Re L(u)=B_0\quad(u\ge1),\qquad
          \Re\langle w_+,U_s w_+\rangle=B_0 e^{-\delta|s|}.
$$
这还给 $\|(U_s-1)w_+\|^2=2B_0(1-e^{-\delta|s|})$，故 (3) 的 $u=1$ 端绝对可积。无穷端由两配对模至多 $B_0 u^\delta$ 可知。

两对角项之和是 $B_0+\langle w_+,\tanh(\pi D)w_+\rangle$，交叉项为
$-\Re\langle w_+,e^{-i\pi\delta}\operatorname{sech}(\pi D)w_-\rangle$。用
$$
  \tanh(\pi p)=\frac1\pi\int_0^\infty\frac{\sin(ps)}{\sinh(s/2)}\,ds,
   \qquad
  \operatorname{sech}(\pi p)=\frac1\pi\int_0^\infty
                                 \frac{\cos(ps)}{\cosh(s/2)}\,ds
$$
即得 (3)。这些积分可用 $u=e^s$ 化为 Beta 积分与其主值式，或对 $\sinh,\cosh$ 的倒数在矩形上移线一周期。第一式从零截去小段时一致有界，因为减去零附近的 $2/s$ 后可积，正弦积分一致有界。故先在谱测度中去截断，再用上面的绝对收敛。平方为零等价于 (2)，由有界谱段穷尽给定义域，最后用零行判据。

## 还缺哪部分谱

对 $|\theta|\le1$，记 $\rho_\theta$ 为 $D$ 在 $e^{-i\theta M}z$ 上的谱测度，$\check\rho_\theta$ 为反射测度。相同的有限传播计算给
$$
 \boxed{\qquad
   \frac{\rho_\theta+\check\rho_\theta}{2}
                      =\frac{B_0\delta}{\pi(\delta^2+p^2)}\,dp .
       \qquad}                                                     \tag{4}
$$
若 (2) 成立，则
$$
     \rho_1(dp)=\frac{2}{1+e^{2\pi p}}\,
                       \frac{B_0\delta}{\pi(\delta^2+p^2)}\,dp ,
$$
因为 $w_-$ 的谱既是 $\check\rho_1$ 又是 $e^{2\pi p}\rho_1$。仅有 (4) 未能确定奇部，更未确定同一谱重数空间内的交叉相位。式 (3) 的差值时间项正是奇部的贡献，不能用对称性消掉。本页的零值仍是未证条件。

[schur]: ../../20261211-conformal-locality/disk/schur.md
