# 双向真管接合时的纵向推进解析逼近

Lacia，t16v。模型、坐标及候选前提同 07 [实虚度比 (1)–(2)](../../../20261211-ising-c4-07-radial-comparison/pole/ratio.md)。本页补 08 [同号楔交换 (1)](../../../20261211-ising-c4-08-even-spectrum/screen/cross.md) 到 11 [整段态的解析接合 §2–§4、§7](../../../20261212-ising-11-scale-rigidity/glue.md) 所需的**第一槽**估计。按 11 提出的左右分段，只在不需要大倾角的那半边用点型，另半边用 06 [对称真管 (1)](../../../20261211-c4-06-exterior-response/jet/below.md)。允许 $0<d<1$ 的固定紧子区间。下证的解析逼近不预设实际切线有尺度律或静止自旋上盖。

## 输入与结论

取 $N=\log q$，$1/2<\kappa<1$ 固定，$r_0=A N^{1-\kappa}$，$A>0$ 固定。相位 $au+bv-ky$，$2ab=M^2+k^2$，$D=(a+b)/\sqrt2$，$E=1+D$。$U_s=e^{isK}$ 为纵向推进，$v$ 乘 $e^s$。$L_\theta$ 是 [倾楔稿 (2)](../../../20261211-conformal-locality/light/tilted.md) 的适配零旋转。$T(p)$ 为平移。$S_\pm=\mathcal J U_{\pm i\pi}$ 用原点楔同一模共轭，$\mathcal J$ 保持 $E$ 图。只用在 $b>0$ 合适标架中，$U_s$ 缩放 $b$，$L_\theta$ 将横动量改变 $\pm\theta b$，都不作用于内部变量。外测度为 $db\,dk/b$。

取 11 (9) 的总窗 $h_q$，其纵向两项在 $a$ 或 $b>3R_*$ 时有 $Ce^{-cL}$ 的余量，其中 $L=\lceil C_* N\rceil$，$R_*=10^5 L/r_0$。横向因子只需有界、总支撑满足下列大小。记 $z$ 为 11 (7) 的精确真空腿或下列等价规格的向量。

* $z$ 在 $D\le q^{1/4}$ 上是有限项 $ib\,\widehat h_q(a,b,k)\,w_q(k)$ 的和。$w_q(k)$ 可取 $\Phi=J1$、$J[(d+(m^2+k^2)/q^2)^{-1}]$ 或
  $$
       A_{\sigma q}J[(d+(m^2+k^2-2\sigma q k)/q^2)^{-1}],
              \quad \sigma=\pm1,\quad A_{\sigma q}=\mu(e^{i\sigma q x}) .
  $$
  允许 $d$ 在正紧段上作有号积分及乘固定 $q$ 幂以内的常数，$m$ 是输入磁质量，$M$ 是输出质量。$w_q$ 在谱波中按先取内部向量、再乘 $a=(M^2+k^2)/(2b)$ 的函数解释。可另有固定可控次数的外动量多项式。
* 允许在上述带内以及高带有任意预定 $q^{-J_1}$ 的 $E^{m_0}$ 图误差。由 t16x [正切口 (6)](../../../20261211-ising-kac-fold/generator/cut.md)，在合并总平移后可以使用其带横截的真空腿，截窗在 $|k|\ll q$ 恒为一。高能用总窗快降及固定粗图支付。此处只需一个预定 $m_0$，不对 11 (8) 的普通幂误差作任意阶提升。
* $\|h_q\|_1$ 至多多对数，$|\widehat h_q|\le|\widehat h|$，$h$ 固定光滑紧支。$p$ 可取整个源窗内任一点，连同 $\operatorname{supp}h_q$ 满足 $|u|,|v|\le C r_0,\ |y|\le CN$。倾角取 $|\theta|\le C N^{-\kappa}$。

给定 $J_0>0$ 和固定整数 $m_0\ge0$。先取 $J_1,C_*$ 足够大。存在 $B<\infty$ 和 $\xi_*$，对
$\xi=L_{-\theta}T(-p)z$ 有
$$
 \boxed{\begin{aligned}
    &\|E^{m_0}(\xi-\xi_*)\|\le q^{-J_0},\\
    &\|E^m\xi_*\|+\|E^m S_+\xi_*\|+\|E^m S_-\xi_*\|
                      \le C_m q^B\qquad (m=0,1,\ldots).
 \end{aligned}}                                                     \tag{1}
$$
$B$ 可依赖 $J_0$ 及固定几何和窗参数，但**不依赖 $m$**。若 $C_*$ 先依 $J_0$ 选择，再增大固定横频门槛 $k_0$，只要 $|y|\le CN$ 这一上盖不变，无需重选 $C_*$。

## 实参数的高阶导数

在未倾前，对显式波乘 $\chi_n(D/R_*)$，$n=\lceil N\rceil$。实窗在 $[0,6]$ 为一、$[8,\infty)$ 为零，前 $n$ 阶导数至多 $(C n)^j$。由有余量窗与 $n$ 个宽 $c/n$ 的概率窗卷积得到。所得波再作 $L_{-\theta} T(-p)$，记为 $v$。由于 $D>6R_*$ 时必有一个纵因子指数小，$h$ 迅降，磁谱在半径 $R$ 内只有固定幂增长，可取
$$
                \|E^{m_0}(\xi-v)\|\le q^{-J_0-2} .
$$
这里 $E$ 与倾后 $E$ 在所用角段一致可比。对 $D\le q^{1/4}$ 的分式只用分母模下盖 $c(1+m^2/q^2)$。对一般实际真空腿先在 $D>q^{1/4}$ 处理高端，再作该窗。

有常数 $C_0,B_0$ 使
$$
       \|E^m K^j v\|\le C_m (1+N)^{C_m}q^{B_0}(C_0 n)^j,
                     \qquad 0\le j\le n .                          \tag{2}
$$
关键是 $C_0,B_0$ 可以与 $m$ 无关。对实推进 $s$ 在零点求导。在推进并经逆零旋转后的波参数写为
$$
       b_s=e^{\pm s} b,\qquad k_s=k\pm\theta b_s,\qquad
                 a_s=(M^2+k_s^2)/(2b_s),
$$
取标架要求的符号。导数只在原截断 $D_0\le8R_*$ 处取值，其中 $D_s=(a_s+b_s)/\sqrt2$。在固定小复圆盘，
$$
   |a_s|+|b_s|+|k_s|\le C R_*,\qquad
   |k_s-k_0^{\rm arg}|\le C|\theta|R_*,
               \qquad k_0^{\rm arg}=k_{s=0}.
$$
这些上盖直接由实点的 $M^2+k_{s=0}^2\le C bR_*$ 得到，在 $b\downarrow0$ 一致。取 $\mathbf1_{M\le C R_*}$ 在内部向量左侧，$w_q(k_s)$ 是解析向量，范数至多 $q^{B_0'}$。可先对每份内向量用分母估计，再由输出谱演算乘外相位及总窗。总窗与移心相位的模上盖为
$$
  C(1+N)^C\exp\!\big(C r_0 R_*+C N|\theta|R_*\big)
              \le C(1+N)^C e^{C' N}.
$$
在这里横项只用 $k_s$ 的**虚部**。由 Cauchy 公式，除去非解析截断后，第 $j$ 阶上盖为 $C^j j!\,q^{B_0''}$ 乘 $b$ 及固定多对数。

截断的复解析性不需要。将 $D_s/R_*-D_0/R_*$ 展成解析级数，各正阶系数至多 $C^j$。第 $j$ 阶合成导数上盖为
$$
       C^j \sum_{l=1}^j \binom{j-1}{l-1}
                           \frac{j!}{l!}(C n)^l
                         \le (C' n)^j .
$$
用乘积法则、$b\,db\,dk$ 在上述有限带上仅有多对数体积及 $E\le C R_*$，即得 (2)。若将 $|\theta|$ 改成 $N^\kappa$，横相位这一步即告失效。

## 解析近似单位

令 $H_l$ 是物理学约定的 Hermite 多项式，$\lambda\ge1$ 稍后固定，取实核
$$
     G_n(s)=\sqrt{\lambda n/\pi}\,e^{-\lambda n s^2}
           \sum_{l=0}^n \frac{(-1)^l H_{2l}(\sqrt{\lambda n}\,s)}
                                      {4^l l!} .
$$
Fourier 变换为 $e^{-x}\sum_{l=0}^n x^l/l!$，$x=\omega^2/(4\lambda n)$，故积分一并消去前 $2n+1$ 阶正矩。对任意固定 $m$ 及 $|t|\le\pi$，有
$$
 \begin{aligned}
 \int |s|^n e^{m|s|}|G_n(s)|ds
             &\le C_m(n+1)(C/\sqrt\lambda)^n ,\\
 \int e^{m|s|}|G_n(s+it)|ds
             &\le C_m e^{C(1+\lambda)n}.
 \end{aligned}                                                       \tag{3}
$$
第一式用 Gaussian 权的 Cauchy。各归一 Hermite 项的二次范数为 $\sqrt{(2l)!}/(2^l l!)\le1$，另一槽的 $2n$ 次矩用 $2m|s|\le\lambda n s^2/2+2m^2/(\lambda n)$。第二式可用 $H_{2l}(x+iy)$ 的生成式 $e^{2(x+iy)z-z^2}$ 在 $|z|=\sqrt l$ 上作系数估计，$l=0$ 单独取一。除以 $4^l l!$ 后阶乘和 $l^{-l}$ 合起来至多 $C^l$，其余至多 $\exp(x^2/2+C l+C y^2)$。恢复 Gaussian 得第二式。指数里的常数与 $m$ 无关。

取 $\xi_*=\int G_n(s)U_s v\,ds$。因 $\|E^m U_s E^{-m}\|\le C_m e^{m|s|}$，(2) 及消矩给
$$
   \|E^{m_0}(\xi_*-v)\|
       \le C_{m_0}(1+n)^{C_{m_0}} q^{B_0}
                       \frac{(C_0n)^n}{n!}(C/\sqrt\lambda)^n .
$$
选 $\lambda$ 充分大即可。另一方面，将积分核移到 $s\mp i\pi$ 得 $U_{\pm i\pi}\xi_*$，先对 $K$ 紧谱验证，再由 (3) 及闭性。任意 $E^m$ 图有同一指数上盖。吸收固定多对数至 $q$ 的一个额外幂即证 (1)。

## 用于接合的次序

按 08 同号楔稿，$R(C)=C P^+\Omega-P^+ C\Omega$，负侧同理。先按其普通粗图定 $m_0$，使
$$
               |\langle\xi,R(C)\rangle|
                   \le C q^{b_0}p_{m_0}(C)\|E^{m_0}\xi\| .
$$
平移及上述倾角只损失有界常数。目标误差为 $q^{-J}$ 时，先把 (1) 的 $J_0$ 取到超过 $J+b_0$ 及整源积分、归一所用全部固定幂，留出至少二。再用 (1) 的 $B$ 选 08 同号楔稿 (1) 的任意幂指数大于 $B+J$ 加同样的费用。最后依该稿给出的有限整数 $m$ 取正的平移磨光指数 $\lambda_0$ 足够小，使 $\max(m,m_0)\lambda_0<1/2$。例如对位移或推进后支撑仍有法向余量 $4/q$ 的收缩，$p_j(C)\le C_j(1+N)^{C_j}q^{j\lambda_0}$ 即够。此过程使用 $E^{m_0}$ 控制被删的部分，而非在得知 $m$ 后重新选精度。

具体用 11 的 (5)，令 $e^S=c_0 Y^2/r^2$。在整个上边 $\theta=0$。在 $-S\le s\le-2$ 的下边，$U\asymp r(1+e^{-s})>0,\ |V|\lesssim r,\ \Delta y\asymp Y$。故取 $\theta=C r/Y$ 即有 $V-\theta\Delta y+\theta^2 U/2<0$，先取 $C$ 足够大再取 $c_0$ 小。横坐标负侧改号。相应的 $P^\pm$ 及倾楔差仍须使用 t16x [截断 (5)](../../../20261211-ising-kac-fold/generator/cut.md) 与 08 [两岸差 (1)](../../../20261211-ising-c4-08-even-spectrum/screen/below.md) 的普通负幂，只有**未换型**的正楔上边需以上任意精度。在 $-6\le s\le S$，上下实像都可直接用对称真管，因法向间距为 $O(r)$，纵向间距为 $O(r e^S+r+T)$，$rT/Y^2$ 可预定小而 $r^2 e^S/Y^2=c_0$。于是只作一次接合，不会用到 $s\gg1$ 的大倾角。

本页只给上述第一槽桥。要由此得到全部实虚度比的单磁首项，还须接入同侧角锥、两侧逐积、倾棱、局域配对和整条实投影的相应版本。完整 C 另需磁系数或压力判据。
