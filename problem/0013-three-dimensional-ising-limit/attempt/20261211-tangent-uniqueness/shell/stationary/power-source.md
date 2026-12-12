# 磁源入口允许显式正幂权

采用[真面二次幂尾 (1)](power-tail.md)、[热时间分档 (1)–(7)](source-border.md)、[动量入口 (1)–(6)](source-dini.md)及所列候选前提。另用 05 [磁波 (3)–(4)][packet]和[角频率 (2)–(7)][angle]的 Fourier 约定。允许实际切线变化。以下的正幂只表示上游各严格幂的某个共同正函数，不预设磁场尺度维数。

## 结论

有 $\eta\in(0,1/8)$、$\delta>0$，使 $r\ge2,\ r^{-2}\le t\le1$ 时，对 05 磁波稿 (4) 的任一固定质量窗 $f$，
$$
 \boxed{\quad
  \|b_{r,t}(\,\cdot\,;f)-\overline{f(0)}G_t(\,\cdot\,-2rt e_1)\|_1
          \le C_f\left[r^{-\delta}+\int_0^t s^\eta\sqrt{M_X(s,r)}\,ds\right].
       \quad}                                                       \tag{1}
$$
各符号沿用[磁标定稿](source-charge.md)，$M_X(s,r)$ 是普通热向量 $W_{r,s}$ 的范数平方。$\eta,\delta$ 对全部这些窗及实际切线共同。

特别，[有界历史稿 (1)–(2)](source-border.md#结论)中的权 $w$ 可以换成 $s^\rho$，$0<\rho<\eta$。若 $X_j\to X,\ r_j\to\infty$，令 $D_j(x)=m_{X_j}(r_j,r_j x)$，只须
$$
 \boxed{\qquad \sup_j\sup_{3/r_j^2\le x\le1}x^{1+\rho}D_j(x)<\infty
                                     \qquad(0<\rho<\eta) .\qquad}    \tag{2}
$$
则得[动量入口 (2)–(3)](source-dini.md#结论)的弱极限、磁质量零点以及一枚正动量或正热时间的锐下盖，任何一处取等迫使 $X$ 整场固定。这里从 (2) 到有界历史先使用相同指数 $\rho$ 的积分权。一般重数的调和性仍另用双楔初值论证。

不设历史条件。记 $\theta=2\beta-1<1/2$，$N_X(r)=1/(r K_X(r))$。则
$$
 \boxed{\begin{aligned}
     t M_X(t,r)&\ge c[1+t^{1+2\eta}N_X(r)]^{-\theta/(2-\theta+4\eta)},\\
     m_X(r,r)&\ge c N_X(r)^{-\theta/(2-\theta+4\eta)}
                         \qquad (r\text{ 充分大}).
 \end{aligned}}                                                      \tag{3}
$$
第一行同取 $r$ 充分大。这里的损失幂严格小于[单壳稿 (1)](source-payment.md)的 $\theta/(2-\theta)$，但仍有损失。由 (1) 亦知 $t^{1+2\eta}N_X(r)\to0$ 时即有绝对消失的磁标定误差。

## 单磁测试的角尾

证明统一速率。取 05 [角频率稿 (2)–(5)][angle]的
$$
    u=(n,k),\quad p=(n^2+k^2)^{1/2},\quad
    \mathcal L=n\partial_k-k\partial_n,\quad
    \epsilon=1/(\sqrt2 R),\quad
    \psi=h(b)h_0(k) f(m) .
$$
取 $h_0$ 在原点小邻域为非零常数，靠近大端截断，$h$ 在每个 $b$ 正紧段有正下盖。记单点能量标架下
$$
   P_R[\psi]=R^{-1/2}\widehat{D U_\epsilon^*\psi},\qquad
     F_R=R^{-1/2}h(n/R)h_0(k) I(u)f .
$$
这里 $P_R$ 是波的表示映射，未用作投影。$I(u)=e^{i\varphi\mathcal J}I(p,0)$，$\mathcal J$ 只作用在标记点的内部变量。由原角频率稿 (4)–(5)，保留其误差幂，
$$
      \|\nabla(F_R-P_R[\psi])\|+
          \|R^{-1}\mathcal L(F_R-P_R[\psi])\|\le C_f R^{-1}.
                                                                    \tag{4}
$$
确实 $h(b-\epsilon^2 a)-h(b)$ 除以 $\epsilon^2$ 后对应共同 Schwartz 磁波族，乘 $a,b,k$ 后也如此。其真面一次位置由 05 [单侧粗界 (3)][packet]至多 $O_f(1/\epsilon)$。$\mathcal L/R$ 用该稿所引角频率 (2) 的乘子展开即可。由[真面二次幂尾 (1)](power-tail.md)，
$$
              \|\partial_n F_R\|\le C_f R^{-c_1},
                      \qquad \|\partial_k F_R\|\le C_f
$$
对某个 $0<c_1<1$，因为纵向坐标 $x$ 对应 $\partial_n$。在 $p\in[R,8R]$、$n>0$、$|k|\le c_0$ 的固定窄条上用
$\partial_p=(n/p)\partial_n+(k/p)\partial_k$，$c_0$ 取在 $h_0$ 恒定区。标量包络的模至少 $c R^{-1/2}$，其径向导数至多 $C R^{-3/2}$。故
$$
          R^{-1}\int_R^{8R}
                  \|\partial_p I(p,0)f\|^2dp\le C_f R^{-2c_1}.      \tag{5}
$$

下面给角标记频率的统一幂。写 $Z_R=R^{-1}\mathcal L P_R[\psi]$。在真面位置表示，它是位置坐标乘 $P_R[b\psi],P_R[a\psi],P_R[k\psi]$ 的逆变换之和，系数模至多一，见原角频率 (2)。对 $K\ge1$，外部 $|z|>K$ 的范数至多 $C_f K^{-c_1}$，缩小 $c_1$ 即可。对内部只需
$$
       \|\mathbf1_{|z|\le K}\mathcal J\,P_R[\psi_1]^\vee\|
                    \le C_f(1+K)R,\qquad
                 \psi_1\in\{b\psi,a\psi,k\psi\}.                    \tag{6}
$$
确实标记点处的转动导数等于共同物理空间转动导数与自变量转动导数之差，符号由 Fourier 约定确定，以下只取范数。对共同物理转动的一项，先在物理空间转动 $U_\epsilon^*\psi_1$ 再取 $R^{-1/2}D$。推进共轭水平转动后是原转动和横向推进的组合，系数为 $O(R)$。这两份固定群导数的 $1+A$ 根图只需固定磁测试的有限半范数。搬回后的能量平方权 $b+\epsilon^2 a$ 由原物理能量的固定倍上盖，故此项代价至多 $C_f R$。自变量转动是位置乘空间导数，限 $|z|\le K$ 时至多 $K\||u| P_R[\psi_1]\|$，按纵向动量 $n/R=b-\epsilon^2a$ 和固定横动量乘子同样至多 $C_f K R$。可先在位置内乘光滑径向截断，两种导数均不作用于它。由闭性或角 Fourier 展开即得 (6)。

$\mathcal J$ 与任意确定位置乘法及动量乘法分别对易。对 $L\ge1$，由 (6) 和外段，
$$
   \|\mathbf1_{|\mathcal J|>LR} Z_R\|
       \le C_f(K^2/L+K^{-c_1}) .
$$
取 $K=L^{1/4}$。由 (4) 同一结论可用于 $R^{-1}\mathcal L F_R$，多付 $C_f/R$。再限到 (5) 的窄条，自变量角导数作用于标量包络的模至多 $C R^{-3/2}$。在 $I(u)f$ 上是 $i\mathcal J I(u)f$。因 $p\ge R$，$|\mathcal J|>Lp$ 的投影在所用的截断内，故由 (5) 及窄条的 $dn\,dk\asymp dp\,dk$，
$$
     e_f(R,L)\le C_f(R^{-c_2}+L^{-c_2})\qquad(R,L\ge1)             \tag{7}
$$
对某 $c_2>0$。这里 $e_f$ 是[有界历史稿 (4) 前](source-border.md)的径向、角向高段共同二次平均的平方根。有界 $R$ 的区间可用原来的上盖扩大常数。(6) 对整个 $Z_R$ 未直接使用高阶位置矩，只对三枚去掉位置因子的波在内部用一次导数。

## 热方程求和及换质量

在[有界历史稿 (6)](source-border.md#时间端点)，$l\ge r^{-1/2}$ 的档有 $rl\ge1/l$。取 $L=l^{-1/8}$，(7) 给方括号至多 $C_f l^\eta$，$\eta>0$ 可以共同取到小于 $\min(c_2/8,1/8)$。$l\le r^{-1/2}$ 的全部费用仍是 $O_f(r^{-1/4+\theta/2}\log(2+r))$。重权换回普通热流时的误差也有负幂。将各档的 $l^{1+\eta}\sqrt{M_X(l/2,r)}$ 由 $[l/4,l/2]$ 上的相应积分支付，即得 (1)。对 $t$ 靠近一的最后一档，原高斯积分估计延到 $2l\le2$ 只改常数。带 $s^\rho$ 的积分若有共同上盖，(1) 的右端在小时间先取列上极限后至多 $C_f t^{\eta-\rho}$。故对应[有界历史稿末节](source-border.md#可撤一枚慢权)的证明成立。由 (2) 的上盖直接有
$\int_{3/r_j^2}^1 x^\rho\sqrt{D_j(x)}\,dx/\sqrt x\le C\int_0^1 x^{-1+\rho/2}dx$。这证明 (2) 所述推论。

由[共同热流上盖 (1)](source-cone.md)，$s\ge r^{-2}$ 时 $M_X(s,r)\le C N_X(r)/s$。更小段的积分按[磁标定 (6) 后](source-charge.md)原始 $K_X$ 的估计，得
$$
       \int_0^t s^\eta\sqrt{M_X(s,r)}ds
                  \le C t^{1/2+\eta}\sqrt{N_X(r)}
                                    \quad(t\ge r^{-2}).
$$
选定 $f(0)=1$ 的一枚上述窗。对 $L\ge1$，置 $f_L(m)=f(m/L)$，换长度单位 $1/L$。由[大动量环的换元](source-disk.md#热方程的源)，新孔径为 $rL$，时间为 $t/L^2$，新 $N$ 为 $K_X(1/L)N_X(r)/L$，整份一次误差不变。由 (1)，原单位一次误差至多
$$
    C_f\big[(rL)^{-\delta}
        +L^{\beta-3/2-2\eta}t^{1/2+\eta}\sqrt{N_X(r)}\big].
$$
令 $L=C_0(1+t^{1+2\eta}N_X(r))^{1/(2-\theta+4\eta)}$，先取 $C_0$ 充分大，再取 $r$ 大，误差小于单位高斯在单位盘质量的一半。对动量中心的 $\sqrt t$ 圆盘用 Cauchy，$\int|f_L|^2d\rho_X\le C_f L^\theta$，得 (3) 首行。再取 $t=1$，用[单壳稿末节](source-payment.md#回到一枚动量)的
$2\pi M_X(1,r)\le m_X(r,r)+O(r^{\theta-1}\log^3 r)$
即证末行，因为 $\theta^2/(2-\theta+4\eta)<1-\theta$。

**边界。** (2) 比 $xD_j(x)$ 有界弱，但仍须沿列控制每枚固定正壳的普通密度。未从 (3) 推出这种上盖，亦未由 (1) 得到量级一时间上的取等。全部输入为候选稿，未独立复核长链。

[packet]: ../../../20261211-ising-c4-05/energy/packet.md
[angle]: ../../../20261211-ising-c4-05/energy/angle.md
