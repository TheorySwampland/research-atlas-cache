# 一对有给定边缘的位置足够

本篇直接移动[远端熵](entropy.md)，省去[最优窗](optimum.md)及[长链求和](chain.md)。构造一对空间位置 $X,Y$，二者的边缘分布事先给定，只有它们之间的相关性由磁体决定。本文保留[远端磁荷](../../20261211-tangent-uniqueness/transport/charge.md)存在和传递的前提。将最终判据接回全场时再用[熵稿 (7)–(9)](entropy.md)所列候选输入。热流的估计不使用两团融合、全尺度正场质量隙或任何切线的尺度律。

## 实验和判据

取一组有权点的概率分布 $\mu$，令 $f_t=\mu*\gamma_t$，$\gamma_t$ 是协方差为 $t I_3$ 的高斯密度。取 $f=f_t$。按下式在整个原格上放权重，$a$ 是格胞内的平移，
$$
 x_i=(i-a)/R,\qquad v_i=R^{-3} f(x_i),\qquad
 K_v(i,j)=\int_0^\infty [-\partial_i\partial_j q](s v)\,ds .
$$
$q$ 为[熵稿](entropy.md)中的无穷远端磁荷，故零处单站导数为一。给 $a,i,j$ 赋以下联合概率，空间读数分别是 $X=x_i,Y=x_j$，
$$
           \boxed{\quad d\Pi_{R,f}=v_i v_j K_v(i,j)\,da,\qquad
                           a\in[0,1)^3 .\quad}                      \tag{1}
$$
离散行和是 $v_i$，对 $a$ 积分后两边缘**恰为** $f(x)\,dx$，对任意实半径成立。等价地，先按 $f$ 取 $X$，以此确定 $a,i$，再按一行 $K_v(i,j)v_j$ 取 $Y$。记
$$
 J_R(\mu,t)=E_{\Pi_{R,f_t}}
       [\nabla\log f_t(X)\cdot\nabla\log f_t(Y)] .
$$
当 $\mu=\delta_0,t=1$ 时，只读 $E[X\cdot Y]$，其中 $X,Y$ 均为三维标准高斯。一般混合时 $\nabla\log f_t(x)$ 只用已知的点权与位置。

**结论。** 以下三条等价。

1. C 成立。
2. 对每个有限支撑概率 $\mu$，$J_R(\mu,1)$ 在 $R\to\infty$ 时收敛。
3. 对每个有限支撑概率 $\mu$，$J_R(\mu,1)-J_R(\delta_0,1)$ 在 $R\to\infty$ 时收敛。

可只取有理位置与权重。只需一个热时间，只读一对站，不读任何自旋方差或磁化单位的比值。**还没有证明真实原格满足第 3 条。** 下文还给出任意两格距的相对误差上盖和可进一步收窄的一侧检验。

## 热流的两次微分

令
$$
       \mathcal E_R(f)=\int_{[0,1)^3}E_q(v)\,da,\qquad
       F_R(\mu,t)=\mathcal E_R(f_t).
$$
用未归一格表，按 (1) 的格胞积分自动恢复连续质量。对 $\mu$ 亦允许任意紧支概率。则
$$
 \boxed{\quad 2\partial_t F_R=J_R,\qquad 0\le J_R\le 3/t,\qquad
                   |\partial_t J_R|\le C/t^2 .\quad}              \tag{2}
$$
常数与 $\mu$ 的点数、直径、最小权重以及半径无关。

为证之先把 $f$ 限制为固定热时间的高斯平移混合。由[熵稿 (3)](entropy.md)，$-D^2 E_q(v)=K_v$。对任意光滑变化方向 $h$，记 $v[h]_i=R^{-3}h(x_i)$。在中心 $a$ 上分部积分，得到
$$
   \int D E_q(v)[v[\Delta h]]\,da
          =E_{\Pi_{R,f}}\left[\frac{\nabla f(X)}{f(X)}
                              \cdot\frac{\nabla h(Y)}{f(Y)}\right].
                                                                    \tag{3}
$$
确实 $\Delta_a v[h]=R^{-2}v[\Delta h]$，而一对一阶导数各带 $-1/R$。取 $h=f_t$ 用热方程即得 (2) 第一式。正性来自 $K_v$ 的半正定性。两边缘相同和 Cauchy–Schwarz 给上盖 $\int|\nabla\log f_t|^2 f_t\le3/t$，最后一步用 $X=A+\sqrt t Z$，其中 $A\sim\mu$ 与标准高斯 $Z$ 独立，则 $\nabla\log f_t(X)=-E[Z\mid X]/\sqrt t$。

设 $\dot f$ 是在另一个参数上的速度。对 (3) 左端取 $h=f$ 后微分，对含 $\Delta\dot f$ 的一项再次用 (3)，得到
$$
     \boxed{\quad
       \dot J_R= E_{\Pi_{R,f}}\left[
         \frac{\nabla f(X)}{f(X)}\cdot\frac{\nabla\dot f(Y)}{f(Y)}
             -\frac{\dot f(X)}{f(X)}\frac{\Delta f(Y)}{f(Y)}
                            \right].\quad}                         \tag{4}
$$
没有出现磁荷的三阶导数。取 $\dot f=\Delta f/2$，各阶 $\nabla^k f_t/f_t$ 在 $L^2(f_t)$ 中的范数至多 $C_k t^{-k/2}$，将相应高斯 Hermite 多项式对 $X$ 条件平均即可。因此 (4) 给 (2) 最后一式。

说明无限站及分部积分。可先把 $v$ 限制在固定大格盒。取非负光滑紧支权 $\zeta$ 使 $\sum_{j\in\mathbb Z^3}\zeta(a+j)=1$，将格胞积分改为对 $\zeta(a)\,da$ 积分。有限截断时分部积分还有含 $\nabla\zeta$ 的项。由[单站上盖 (3)](optimum.md)和 $d_i(v)\ge v_i$，在固定 $R$ 及参数紧集内 $|\partial_i E_q(v)|\le C(1+|i|^2)$。各个 $v[h]$ 及其有限次导数带高斯尾。固定坐标的 $K_v$ 收敛、极限行和与一阶导数传递可直接用[链稿的截断论证](chain.md#撤去截断)，只需 $v$ 可和、尾有高斯上盖和正坐标，无需最优性。对二次型，行和与 Cauchy–Schwarz 将尾部控制为相应加权二次均值的尾。由此可在参数紧集积分后取极限，极限被积式连续。含 $\nabla\zeta$ 的项因其余因子逐格周期而精确消失，得到 (3)–(4)。

## 移动输入点

在 (4) 中使 $A$ 以速度 $V$ 移动，$V$ 可与 $A$ 相关，但二者都与 $Z$ 独立。此时
$$
       \frac{\dot f(X)}{f(X)}
             =t^{-1/2}E[V\cdot Z\mid X],\qquad
       \frac{\nabla\dot f(X)}{f(X)}
             =t^{-1}E[(I-ZZ^\top)V\mid X] .
$$
由两边缘及条件 Jensen，沿任意见证两分布的耦合把位置线性插值，得
$$
      |J_R(\mu,t)-J_R(\nu,t)|\le C t^{-3/2} W_2(\mu,\nu).           \tag{5}
$$
取逼近最优的耦合即可，$W_2$ 是二次 Wasserstein 距离。纯平移不改变读数，因为 $a$ 覆盖一整格胞。于是和 $\delta_0$ 比较时也可将右边的 $W_2$ 换成 $\sqrt{\operatorname{Var}(\mu)}$，方差取欧氏平方距离。特别地，单个 $J_R$ 在无穷端只得到 $3/t$，作差后却有一致的绝对可积上盖。

## 任意两半径的统一误差

定义 $\Phi_R(\mu,t)=F_R(\mu,t)-F_R(\delta_0,t)$，$H_R(\mu,t)=J_R(\mu,t)-J_R(\delta_0,t)$，$\mu_c$ 表乘 $c$ 后的点分布。由[熵稿 (2)](entropy.md)的两种凹性和中心平均的平移不变性，
$$
    0\le\Phi_R(\mu,t)
         \le\mathcal H_{\rm c}(f_t)-\mathcal H_{\rm c}(\gamma_t)
         \le\frac{\operatorname{Var}(\mu)}{2t}.                    \tag{6}
$$
这里 $\int\mathcal H(v)\,da=3\log R+\mathcal H_{\rm c}(f_t)$，$\mathcal H_{\rm c}$ 是微分熵。最后一步先移到均值零，再用相对 $\gamma_t$ 的熵非负。合并 (2)、(5) 与 (6)，
$$
       \Phi_R(\mu,t)=-\tfrac12\int_t^\infty H_R(\mu,s)\,ds,\qquad
       H_R(\mu,s)=s^{-1}H_{\sqrt s R}(\mu_{1/\sqrt s},1).            \tag{7}
$$
后一式直接换格距。任意 $0<t<T$ 及任意 $R,S>0$，
$$
  \boxed{\quad
    \left|\Phi_R(\mu,t)-\Phi_S(\mu,t)
          +\tfrac12\int_t^T [H_R(\mu,s)-H_S(\mu,s)]\,ds\right|
               \le \frac{\operatorname{Var}(\mu)}{2T}.
  \quad}                                                          \tag{8}
$$
这个带号尾界比 (5) 直接取绝对积分还小，且**不含** $\log(S/R)$。在 $[t,T]$ 用 (2) 作有限求积，最大步长 $\eta$ 的左端点和另付 $O(\eta/t)$，当 $\eta\le t$ 时直接按各段 $s^{-2}$ 上盖求和。要精确到任一固定公差，只需有限多个位置表和实半径倍率，表与倍率均无需随 $R,S$ 调整。

## 磁场极限与判据的证明

沿通常单位 $u_R M_R\Rightarrow X$ 的任意子列有
$$
        F_R(\mu,t)-\log u_R\longrightarrow
          E_X(f_t):=\int_0^\infty[L_X(sf_t)-\tanh s]\,ds/s^2 .
                                                                    \tag{9}
$$
固定 $t>0$，光滑紧支概率密度的版本由[远端熵 (9)](entropy.md)给出。一般有界紧支概率密度用[格胞逼近 (1)](optimum-limit.md)。中心取任意 $a$ 时采样高斯的总质量 $m$ 可能不精确等于一，先用 (1) 的齐次式，即 $E_q(v)=m E_q(v/m)-m\log m$，并用 $\int m\,da=1$ 消去共同的 $\log u_R$。采样质量在 $R\to\infty$ 时一致趋于一。

为去掉高斯尾，把空间按单位立方分组。某组的格质量为 $w$，组内表归一到一。该概率表的 $E_q-\log u_R$ 在 $[\frac12\log w-C,C]$ 内。上界用局部远端一次范数界和支撑直径，平移组不改常数。下界因该表零场方差 $Q$ 至多 $C g_R^2/w$，又有 $q(sp)\ge s e^{-s^2 Q/2}$，积分至 $1/\sqrt Q$ 给 $E_q(p)\ge-\frac12\log Q-C$。$Q\le1$，所有常数允许依赖 $\mu,t$。对于按质量混合的概率表，$E_q$ 在加权平均与其加上分组 Shannon 熵之间，分别用凹性和次可加性。将固定大盒内的各组先并为一组，余下的 $\sum w(1+|\log w|)$ 有一致高斯尾。这样可先截断后送格距到零再扩大盒。极限场也可同样分组，或用局部一次范数界与 Gaussian 尾逐盒控制 $L_X$，得到 (9)。

若 C 成立，规范化后只有一个 $X$，故 (9) 对全部实半径收敛。由 (2)，$F_R$ 的一阶导数在任一紧正时间段上一致有界且等度连续，故一阶导数也收敛，得到第 2 条。第 2 条蕴涵第 3 条。

反过来，第 3 条由 (5) 延拓到所有紧支概率。用 (7) 和一致可积上盖，得任意两枚切线满足
$$
           E_X(f_t)-E_Y(f_t)=E_X(\gamma_t)-E_Y(\gamma_t).
$$
对同一个 $t$ 比较两张任意光滑紧支概率密度 $\mu,\nu$，右边抵消。再令 $t\downarrow0$，由紧支有界密度上的连续性及 (9) 证明中的高斯尾截断，得到 $E_X(\mu)-E_Y(\mu)=E_X(\nu)-E_Y(\nu)$。故全部合并损失相同，由[熵稿 (8)](entropy.md)和[三次积分反演](remote.md)得 C。

## 相对于纯幂的精确标尺

令 $U(R)=\exp(-F_R(\delta_0,1))$，则
$$
    \boxed{\quad
       -\frac{d\log U(R)}{d\log R}=J_R(\delta_0,1)
                   =E_{\Pi_{R,\gamma_1}}[X\cdot Y]\in[0,3].
    \quad}                                                        \tag{10}
$$
用 $F_R(\delta_0,t)=F_{\sqrt t R}(\delta_0,1)$ 与 (2) 即得。$U$ 的量纲由 (9) 确定。C 成立时 $U$ 给非零全极限，是否还可以取纯幂，恰由
$$
   \lim_{R\to\infty}\ \sup_{S\ge R}
        \left|\int_R^S[J_r(\delta_0,1)-\Delta]\,\frac{dr}r\right|=0
$$
决定。由 C 与 (2) 已能得到 $J_R(\delta_0,1)$ 有极限，导数有极限与带号积分收敛仍有距离。

## 从离散点权出发的总和恒等式

令 $\mu=\sum_{k=1}^m w_k\delta_{z_k}$，各点互异，$w_k>0$，$\sum w_k=1$，$\mathcal H(w)=-\sum w_k\log w_k$。对任一枚切线 $X$，以 (9) 以及 (2) 的导数传递定义 $\Phi_X,H_X$。则
$$
   \boxed{\quad
       \Phi_X(\mu,0+)=\mathcal H(w),\quad
       \Phi_X(\mu,\infty)=0,\qquad
       \frac12\int_0^\infty H_X(\mu,t)\,dt=-\mathcal H(w).
   \quad}                                                          \tag{11}
$$
积分绝对收敛。开头的熵与几何排列无关，最后为零。下面给出从同一原格得到的带误差小时间证明，调用[有号图样 (1)](../../20261211-tangent-uniqueness/higher/signed.md)中已经用于远端磁荷的输入。

在原格上 $0\le\Phi_R\le\mathcal H(w)$。上界与下式均由[熵稿 (1)、(5)](entropy.md)及格胞平均下的平移不变性给出。令 $v^k$ 是质量系数为 $w_k$ 的第 $k$ 个格高斯，原始格质量允许因采样稍变。则
$$
      \mathcal H(w)-\Phi_R(\mu,t)
         =\int_{[0,1]^3}\int_0^\infty
             \left[\sum_k q(sv^k)-q(s\sum_k v^k)\right]
                              \frac{ds}{s^2}\,da.                  \tag{12}
$$
对固定点表、充分小的 $t$ 且 $r=R\sqrt t$ 充分大，右端至多 $C_\mu t^{1/12}$。为证，令 $l=r t^{-1/16}$，把各高斯先截在格半径 $l$ 内。去掉的质量至多 $C_\mu e^{-c t^{-1/8}}$。在任一分量加回质量 $b$ 会使 (12) 内的合并损失增加至多 $C_\mu b\log(e/b)$，因增量为总表与新表的两团损失减去该分量与新表的损失，用 (5) 即可。

在各截断窗外取相互不交的半径 $c_\mu R$ 的大盒。写 $Y_k=\sigma\cdot v^k$、$U_k=e^{sY_k}/E e^{sY_k}$。给定所有大盒的边界，盒内条件独立。由有号图样输入，$U_k$ 对该边界的条件均值可写为 $1+e_k$，其中 $E e_k=0$ 且 $\|e_k\|_\infty\lesssim_\mu g_R/g_l$，与强度 $s$ 无关。$\ell$ 只在无穷远读数，故 $\ell(U_k)=\ell(e_k)$，且 $\ell(\prod U_k)=\ell(\prod(1+e_k))$。乘积中至少两枚 $e$ 的余量按上确界为 $O_\mu((g_R/g_l)^2)$。所有边界在同一半径 $C_\mu R$ 的盒中，$\ell$ 的局部一次范数上盖为 $C_\mu/g_R$。分母 $E\prod U_k=1+O_\mu((g_R/g_l)^2)$，而 $\sum|\ell(e_k)|\lesssim_\mu1/g_l$。合并得
$$
   0\le \sum_k q(sv^k)-q(s\sum_k v^k)
            \le C_\mu\min\{s^3g_r^2,\ g_R/g_l^2\}.
$$
第一项用 $q(sh)\ge s(\sum h_i)e^{-s^2 Q(h)/2}$，和窗的方差至多 $C_\mu g_r^2$。故对 $ds/s^2$ 积分至多 $C_\mu(g_r g_R/g_l^2)^{2/3}$。由滑动红外和 $\chi$ 单调，
$$
      g_R/g_l\lesssim(l/R)^{1/2}=t^{7/32},\qquad
      g_r/g_l\lesssim(l/r)^{3/2}=t^{-3/32} .
$$
得到所称的 $t^{1/12}$。本估计不把固定 $R$ 下的格胞尺度以下极限用作连续极限。

先送格距到零。由 (2)，$\Phi_X(\mu,e^v)$ 的二阶导数一致有界。上面的误差配合长度 $t^{1/24}$ 的对数差商，给 $|t H_X(\mu,t)|\lesssim_\mu t^{1/24}$ 于小时间。无穷端用 (5)。这证明 (11)。

## 一侧比较的反号

若两枚切线 $X,Y$ 不在同一正常数倍数类，则存在**同一张**有限点表 $\mu$ 和 $0<t_1<t_2<\infty$ 使
$$
       [H_X(\mu,t_1)-H_Y(\mu,t_1)]
       [H_X(\mu,t_2)-H_Y(\mu,t_2)]<0 .                              \tag{13}
$$
的确，逐对版的恢复证明说明至少有一张表在某个时间的差非零。由 (11)，该差对全部正时间的积分为零，连续性给反号。两处都可取有理时间，点表也可取为等质量、互异的有理点表，由 (5) 扰动实现。若在某个 $t$ 的 $\Phi$ 差为 $\epsilon>0$，则 $H_X-H_Y$ 在 $(0,t)$ 和 $(t,\infty)$ 上的带号积分恰为 $2\epsilon,-2\epsilon$，不只是某处的微小逆序。

因此要得 C，只需对每一对格距列及每张等权点表，能再取共同子列，使在所有有理热时间上的 $H_R-H_S$ 渐近同号，允许方向依赖点表及这对列。对已经分别收敛到场切线的两列，进一步抽取不改变读数极限。尚待证明的是真实格点的同向比较，不能从 $J_R$ 非负推出。
