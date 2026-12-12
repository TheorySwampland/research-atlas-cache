# 首态与真磁点的径向带边估计

ising-10，Lacia。采用本端[特征线 (1)–(8)](../orbit/flow.md)及其候选输入，另用 07 [首态正磁窗重叠 (1)](../../20261211-ising-c4-07-radial-comparison/review-heat/ground.md)、[第一谱点传递 (5)](../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md)和 t16y [水平指数矩 (2)](../../20261211-scale-rigidity/sphere/tube.md)。保留真面首态 $v$ 的递增定号。$\lambda>1$ 为首谱值，$\beta<3/4$ 为统一磁上指数。这里 $b(X)$ 是首态带边系数，与本端角度组的伸缩导数无关。

## 只需旋转零模

查重后确认一般切线的径向增益 (1)–(2) 与 t16y [径向检验 (1)–(2)](../../20261211-scale-rigidity/sphere/sector.md#径向检验)相同，作为共识保留。任意切线上的复参数扩大与分频请直接引用其[分频稿](../../20261211-scale-rigidity/sphere/packet.md)。以下另算同半径条件下的较好幂和实位置测试。

[特征线 (1)](../orbit/flow.md#结论)可加强为
$$
 \boxed{\qquad
       (1-\theta^2)^{\lambda/2} H(\theta,0)
                  = b(X)+O_\omega(|1-\theta|^{3/2-\beta}).
       \qquad}                                                     \tag{1}
$$
统一性、闭内扇区和固定阶对数导数的量词同原稿。该稿 (8) 的正高度余项同样改成 $O(q^{3/2-\beta})$。如另外满足[同半径条件 (2)](../orbit/tangent.md#必然的幂及系数)，记 $\lambda=d$，则以上两处的余项幂可换成 $5/4-d/4$。

令 $p=|\mathbf P|$，$\Pi_0$ 为真面转动零模。首态与 $C u_\tau$ 同为径向，故在原稿的 $R$ 中可用
$$
        \Pi_0 e^{\theta P}v=I_0(\theta p)v,\qquad
        I_0(z)=\frac1{2\pi}\int_0^{2\pi} e^{z\cos\phi}d\phi .
$$
$t=\Re\theta\in(1/2,1)$ 时，$|I_0(\theta p)|^2\le C e^{2tp}/(1+p)$。指数矩给 $\int_{p\le N}e^{2p}d\|E_p v\|^2\le C N^\lambda$，$N\ge2$。按二幂区间求和得
$$
              \|\Pi_0 e^{\theta P}v\|\le C(1-t)^{(1-\lambda)/2}.
                                                                    \tag{2}
$$
使用 $\lambda$ 与一的统一间距。在同半径条件下反过来用**已知**的方向范数 $\|e^{tP}v\|^2=(1-t^2)^{-d/2}$。它等于 $I_0(2t p)$ 的谱平均，且 $I_0(2tp)\ge c(1+p)^{-1/2} e^{2tp}$。取 $t=1-1/N$，同一截断指数矩至多 $C N^{(d+1)/2}$，故 (2) 右边可换为 $C(1-t)^{(1-d)/4}$。

按原稿 (4)，误差项 $E(q,\tau)$ 现在由
$$
        C_\omega |q|^{-1/2}\tau^{1-\beta}
$$
上盖。同半径时用 $g(\tau)=\tau^{-d/2}$，得到 $C_\omega |q|^{(d-3)/4}\tau^{1-d/2}$。在 $0<\tau\le2|s|$ 积分分别得 $C_\omega |s|^{3/2-\beta}$ 与 $C_\omega |s|^{5/4-d/4}$。其余区间在 $q$ 的可比半径圆盘上作 Cauchy 估计，误差多乘 $C |s|^2/\tau^2$，积分的幂相同。两种幂都严格小于一，坐标因子的 $O(|s|)$ 损失可吸收。于是得 (1)。正高度同理只从零积到 $\tau\le q$。

## 实位置的正下盖

定义 $F(x,t)=\langle e^{-tA}\xi(x),v\rangle$，$G=-\partial_t F$，$t>0$。在两梯度的非负乘积 $D u_t^x Dv\,d\mu$ 下，质量为 $G$，第一位置矩为 $x G+t\nabla_x F$，一加二次位置矩为 $\lambda F$。第二项用仿射刚体推进，末项用首态本征方程。由 Cauchy，
$$
       0\le G\le\lambda F,\qquad
           |xG+t\nabla F|^2\le G(\lambda F-G).
                                                                    \tag{3}
$$
所以 $|\nabla F|\le \lambda(|x|+1/2)F/t$。07 的正磁窗重叠给固定正高度紧片上一枚正磁平均与首态的统一正下盖。沿片内至 $(0,1)$ 的固定长路径用 (3)，再用 $G\ge0$，得
$$
                            H(0,0)\ge F(0,1)\ge c>0.               \tag{4}
$$
若以对数积分，可先给 $F$ 加小正常数再送零。零高度用特征线稿的图对偶收敛。

## 若带边没有正号，必须有实平移的负频带

设考察的切线满足 $\lambda/2+\beta\le3/2-\epsilon$，$\epsilon>0$ 固定。例如 $\lambda\le2\beta$ 时有统一的 $\epsilon$。在同半径条件下还自动有 $2\alpha\le d\le 2\beta$，不论 $d$ 在其中何处，若 $b(X)=0$，都有
$$
                |H(\theta,0)|\le C (1-\theta)^{5/4-3d/4}
                \quad(1/2<\theta<1),\qquad 5/4-3d/4>1/8.           \tag{5}
$$
因此在上述任一族上，可预先固定一枚**实径向 Schwartz 窗** $f$，其 Fourier 支撑为避开原点的紧环带，使
$$
   \boxed{\quad
      b(X)\le0\quad\Longrightarrow\quad
       \langle \xi(f),v(f)\rangle\le -c_\epsilon,\qquad
                     v(f)=\int f(x)\tau_x v\,d^2x .
   \quad}                                                         \tag{6}
$$
也可换成一枚实径向、积分零的紧支光滑窗，此时不再要求 Fourier 紧支撑。该必要条件只用真实平移，允许把 $v$ 换成其在原格上的二次强逼近。

确实取充分接近一的固定 $\theta_0<1$，由 (1)、(4)，$b\le0$ 强制
$$
      \langle\xi(0),(I_0(\theta_0 p)-1)v\rangle
                    =H(\theta_0,0)-H(0,0)\le-c .
$$
乘子非负。在其低端和高端同时切去尾，失去的量统一趋零。低端用 $I_0(\theta_0p)-1=O(p^2)$ 及磁点在固定有界动量段上的图界，高端用稍大的水平指数矩和磁点的负阶水平图。取平滑截断的平方乘原乘子，以其平方根作 $f$ 的 Fourier 变换，即得 (6)。窗变换按平移群乘子约定 $\widehat f(p)=\int e^{i p\cdot x}f(x)\,d^2x$。最后可在 Schwartz 拓扑中截断实空间窗并补一枚积分校正，真面二点与首态单位范数给误差一致趋零。

一次磁窗与平移首态的未变号配对有 (4) 的正性。它还没有给 (6) 所需的有号窗正性。尤其在上面的定义里，实位置函数 $F$ 逐点非负本身不保证它在水平方向正定。

## 有限角阶的必要反测

同一条件下存在统一的整数 $N<\infty$ 与 $\eta>0$，使 $b(X)\le0$ 时至少有一个 $1\le j\le N$ 满足
$$
      c_j=\frac{\langle \xi(0),p^{2j}v\rangle}{4^j(j!)^2}
                                                    \le-\eta .       \tag{7}
$$
令 $c_0=H(0,0)$。在任意固定 $|\theta|<1$，由解析性与角平均有 $H(\theta,0)=\sum_{j\ge0}c_j\theta^{2j}$。取 (6) 证明的 $\theta_0$，再用较大固定圆上的共同上盖将尾截到小于 (4) 的四分之一，得 (7)。还可让所选阶本身满足
$$
              \sum_{i<j}c_i\ge c_0/2
$$
的方法是把 $\eta$ 取成 (4) 统一下盖除以 $4N$，取首个低于该负门槛的项。换成 $u_t$ 作第一槽、$t>0$ 固定充分小时，(7) 的负上盖仍可留一半，由有限水平矩的图对偶收敛即可。

用 t16v [角频率 (1)](../../20261211-tangent-uniqueness/shell/ground/angular.md)的约定 $\omega=\partial_1+i\partial_2$、$B=A+C$，该阶的角向配对同时满足
$$
 \boxed{\quad
 \begin{aligned}
 \frac{\langle\omega^j\xi(0),\omega^jv\rangle}{4^j(j!)^2}
        &=c_j<0,\\
 \frac{\langle\omega^j\xi(0),(B-\lambda)\omega^j v\rangle}{4^j(j!)^2}
        &=\lambda\sum_{i<j}c_i>0 .
 \end{aligned}
 \quad}                                                             \tag{8}
$$
第二行左边按 $u_t$ 替代 $\xi(0)$ 后 $t\downarrow0$ 的极限解释。为核对，记 $J_\pm=J_1\pm iJ_2$。由该稿 $(B-\lambda)\omega^j v=2jJ_+\omega^{j-1}v$，以及刚体推进给 $J_-u_t=t(\partial_1-i\partial_2)u_t$、$[J_-,\omega]=2A$，故
$$
   \langle\omega^j u_t,(B-\lambda)\omega^j v\rangle
           =2j\left[2j\langle Au_t,p^{2j-2}v\rangle
                         -t\langle u_t,p^{2j}v\rangle\right].
$$
首项的极限由[首态 Robin 式 (4)](../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md#对真面磁窗的两个初值)给出。还可直接把[特征线 (2)](../orbit/flow.md#微分式)限在 $|\theta|\le\theta'<1$，$R(\theta,t)=O_{\theta'}(t^{1-\beta})$，$t\,\partial_\theta H=o(1)$。于是 $-\partial_t H(\theta,t)\to\lambda H(\theta,0)/(1-\theta^2)$ 在该圆盘上一致。取 $\theta^{2j-2}$ 系数，代回即得 (8)。

(8) 的两行是两份不同向量的交叉矩。$B-\lambda$ 在去常数空间非负，不能由此断言两行同号。现有递增性控制实位置的 (3)–(4)，尚未控制这些有号角阶。若在某一条满足上面谱值门槛的轨道上有一枚切线不出现 (8) 所示的反转，则该条轨道的 $b$ 不会全为零。这一步尚未证明。
