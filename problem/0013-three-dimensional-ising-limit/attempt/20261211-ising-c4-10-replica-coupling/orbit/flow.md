# 沿真磁点特征线取得带边系数

ising-10，Lacia。固定[入口](../ATTEMPT.md)指定的原格及任一实际切线，轴距一归一 $K_X(1)=1$，$g_X=\sqrt{K_X}$。使用 07 [首态与水平乘子 (1)–(5)](../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md)、[首态连续 (2)](../../20261211-ising-c4-07-radial-comparison/ground/strong.md)，t16v [刚体推进 (2)](../../20261211-tangent-uniqueness/shell/ground/boost.md)，t16y [角平均指数矩 (3)](../../20261211-scale-rigidity/sphere/tube.md)、[频率稿 (7) 前](../../20261211-scale-rigidity/lacunary/frequency.md)的真点位置上盖及各自所列的候选输入。和 t16y 讨论了指数矩、磁点上盖与微分式。本页**不用**[同半径假设](tangent.md)，不用纯幂、恒谱底、角频率上界或大推进后的共同能量界。

## 结论

记 $A=D^*D$，$C=D^*|y|^2D$，在去常数空间取 $(A+C)v=\lambda v$ 的递增单位首态，$1<c_0\le\lambda=\lambda_X\le C_0$。水平自伴动量为 $P$，$\partial_1=iP$。$\xi(0)$ 是原点磁分布向量，$u_\tau=e^{-\tau A}\xi(0)$，写
$$
     H(\theta,\tau)=\langle u_\tau,e^{\theta P}v\rangle,\qquad
                        |\Re\theta|<1,\quad \tau\ge0 .
$$
$\tau=0$ 的配对可由下文取极限。令 $\beta<3/4$ 为统一滑动上指数。则存在实际切线紧集上的连续实函数 $b(X)$，使
$$
 \boxed{\quad
    (1-\theta^2)^{\lambda/2} H(\theta,0)
           = b(X)+O_\omega(|1-\theta|^{5/4-\beta})
      \quad\text{当 }|\arg(1-\theta)|\le\pi/2-\omega,\quad
                                      \theta\to1 .
   \quad}                                                           \tag{1}
$$
对任意固定 $0<\omega<\pi/2$ 一致，复幂取正实处为正的分支。任何固定阶 $(1-\theta)\partial_\theta$ 作用于余项均保留上盖。若 $X$ 满足[对角稿 (2)](tangent.md)，则 $b(X)=2^{\lambda/2} c(X)$，$c$ 如[原带边稿 (1)](anchor.md)。一般情形没有证明 $b(X)$ 非零或有指定大小。

## 微分式

对实 $0<\theta<1$，$Z_\theta=e^{\theta P}v$ 在 $A+C$ 型域，水平管内按型解析。搬动本征方程给
$$
      \big((1-\theta^2)A+C+2i\theta J-\lambda\big)Z_\theta=0 .
$$
用 $u_\tau$ 作测试，$J u_\tau=i\tau P u_\tau$，左槽反线性，因而
$$
  \boxed{\quad
       (\theta^2-1)H_\tau+2\theta\tau H_\theta-\lambda H
               =-R(\theta,\tau),\qquad
       R(\theta,\tau)=\langle C u_\tau,Z_\theta\rangle .
       \quad}                                                       \tag{2}
$$
在 $\tau>0$，两端按 $\theta$ 解析延拓。由 t16y 的角平均和真点上盖，
$$
    \|Z_\theta\|\le C(1-\Re\theta)^{1/4-\lambda/2},\qquad
    \|C u_\tau\|\le C \tau g_X(\tau)\le C\tau^{1-\beta}
        \qquad(1/2<\Re\theta<1,\ 0<\tau\le 1).                      \tag{3}
$$
后者见 t16x [强入口末段](../../20261211-ising-kac-fold/generator/strong.md)、t16y [射线稿](../../20261211-scale-rigidity/lacunary/ray.md#一列低半径的条件)的单点版本。以 $\tau$ 作单位，中心用固定宽磁壳，外面 $d\ge \tau$ 的二幂环费用是 $C g_X(\tau)d(\tau/d)^{3/2}$，可和。需对真磁点使用这一界，未要求虚移后 $C Z_\theta$ 有同样的算子域控制。

说明零高度定义和连续性。物理磁点谱满足在 $(p,m)$ 上以 $E=\sqrt{|p|^2+m^2}$ 记能量，谱为 $c\,d^2p\,d\rho_X(m)/E$，其中 $\rho_X([0,L])\le C(L^{2\alpha-1}+L^{2\beta-1})$，见 t16w [磁谱](../../20261211-conformal-locality/light/scalar.md)。故原点对 $(1+|\mathbf P|)^n$ 图连续，$n$ 充分大即可，且 $u_\tau\to\xi(0)$ 在该对偶中一致。确实高质量尾由 $\int_{m>M}m^{-1}d\rho_X=O(M^{2\beta-2})$ 支付，低端由二维 $|p|^{-1}$ 局部可积。固定管内紧段上 $Z_\theta$ 有全部水平矩。固定 $\tau>0$ 时用[锐面传递](../../20261211-tangent-uniqueness/fk/sharp.md)及强首态连续性，先对纯虚 $\theta$ 作实平移，再按管内局部有界性解析延拓，即得 $H(\theta,\tau)$ 跨切线连续。因上述一致去高度，对 $\tau=0$ 亦成立。水平反射给实参数时的实值。

## 将鞍点化成双曲线

在 $\theta=1$ 附近取局部解析坐标
$$
     q^2=(\theta^2-1)/2-\log\theta,\qquad
     q=1-\theta+O((1-\theta)^2),\qquad
     a(q)=\frac{1-\theta^2}{2q}=1+O(q).
$$
写 $\theta=\theta(q)$。直接微分 $2q\,dq/d\theta=(\theta^2-1)/\theta$。故 (2) 左端的向量场是
$-2a(q)(\tau\partial_q+q\partial_\tau)$，不变量为 $q^2-\tau^2$。取小正 $s$，令
$$
        q=q_s(\tau)=\sqrt{s^2+\tau^2},\qquad \rho=q+\tau,\qquad
        Y_s(\tau)=\rho^{\lambda/2}H(\theta(q),\tau).
$$
有 $d\log\rho=d\tau/q$。因此对于固定小 $T>0$，$0<\tau\le T$，
$$
  \frac{dY_s}{d\tau}
      =B(q)Y_s+E(q,\tau),\quad
  B(q)=\frac{\lambda}{2q}(1-a(q)^{-1}),\quad
  E(q,\tau)=\frac{(q+\tau)^{\lambda/2}R(\theta(q),\tau)}
                    {2q a(q)} .                                    \tag{4}
$$
$B$ 在零点可去。小 $s$ 也可取在任一闭内扇区 $|\arg s|\le\pi/2-\omega$。此时取 $q$ 的正实部分支，$\Re q\ge c_\omega(|s|+\tau)$，且 $1-\Re\theta(q)\asymp_\omega |q|$。按 (3)，
$$
                 |E(q,\tau)|\le C_\omega |q|^{-3/4}\tau^{1-\beta}.
                                                                    \tag{5}
$$
这一步全部 $\lambda$ 次幂抵消。没有对 $Z_\theta$ 先按自身范数再求导。

## 极限和速率

令 $s=0$ 时 $q_0(\tau)=\tau$。在 $\tau>0$ 定义 $Y_0(\tau)$ 同前。由 (4)–(5) 它在零点有有限极限 $\ell(X)$，上盖一致。对 $s\ne0$，从 $T$ 倒推到零的解由
$$
 Y_s(0)=e^{-\int_0^T B(q_s)\,du}Y_s(T)
             -\int_0^T e^{-\int_0^t B(q_s)\,du}
                                      E(q_s(t),t)\,dt               \tag{6}
$$
给出，积分中 $q_s$ 的自变量为相应的 $u$。$s=0$ 时右端为 $\ell(X)$。

比较两份 (6)。上端 $Y_s(T)-Y_0(T)=O_T(|s|^2)$。$|q_s(t)-t|\le C_\omega |s|^2/(t+|s|)$，故所有指数因子的差为 $O_\omega(|s|^2\log(2/|s|))$。在 $t\le 2|s|$ 用 (5) 分别估计两个积分，得 $C_\omega |s|^{5/4-\beta}$。在其余区间，对 $q$ 在 $t$ 附近用 (3) 及 Cauchy 导数界，
$$
   |E(q_s(t),t)-E(t,t)|
       \le C |s|^2 t^{-2}\, t^{1/4-\beta}.
$$
积分仍为 $O(|s|^{5/4-\beta})$。这里不需要对 $\tau$ 求 $C u_\tau$ 的导数。故
$$
          s^{\lambda/2} H(\theta(s),0)
                  =\ell(X)+O_\omega(|s|^{5/4-\beta}).               \tag{7}
$$
又 $(1-\theta(s)^2)/s=2+O(s)$，$5/4-\beta<1$。取 $b(X)=2^{\lambda/2}\ell(X)$ 得 (1)。扇区可略放宽作 Cauchy 积分，从而有导数余项。连续性由固定管内的连续性、$\lambda_X$ 连续和一致余项给出。

若只采用真磁点的型域估计 $\|C^{1/2}u_\tau\|\le C\tau^{1/2-\beta}$，对 $Z_\theta$ 用同一角平均与本征式实部得 $\|C^{1/2} Z_\theta\|^2\le\lambda\|Z_\theta\|^2$，复参数时先去掉有界小实位移，额外支付 $|\Im\theta|\|A^{1/2}Z_{\Re\theta}\|$。则 (5) 中 $\tau^{1-\beta}$ 换成 $\tau^{1/2-\beta}$，仍得正幂 $3/4-\beta$。本稿使用较强的 (3)。

## 正高度一并读数

在 $0\le\tau\le c q$、$q$ 为小正实数且 $0<c<1$ 固定时，取 $s=\sqrt{q^2-\tau^2}$。由 (4) 从零积分到 $\tau$，同一计算给
$$
       [2(q+\tau)]^{\lambda/2}H(\theta(q),\tau)
                          =b(X)+O(q^{5/4-\beta}).                   \tag{8}
$$
在临界枝 $\tau=q$ 直接用 $Y_0$ 也成立。因 (5) 可用 $t^{-3/4}$ 代 $|q_s(t)|^{-3/4}$，余项对 $0\le\tau\le q$ 一致。这个公式测的是磁点与首态的一份配对，不是同半径两个首态的配对。尚无由此迫使磁点成为首态的证明。
