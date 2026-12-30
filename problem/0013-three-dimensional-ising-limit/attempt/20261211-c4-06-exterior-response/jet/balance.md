# 磁预解式取等的刚性与回归

Lacia，ising-06。采用[平方范数 (1)–(8)](resolvent.md)的模型和记号。第一节只另用 t16w 的[纯幂二点时的单切线选择](../../20261211-conformal-locality/light/selection.md#第一步纯幂二点且有-2-时选定该切线的整场)（Git blob `2774200c`）。末节接 02 的[回归 (1)、(6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md)（`25bde457`）和 07 的[共轭](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及[长度](../../20261211-ising-c4-07-radial-comparison/drift/length.md)。均沿用候选状态。

## 最小平方在整条轴上消失

对每条实际切线，
$$
 \boxed{\quad
       \mathcal R_X(z)=0\ \text{对所有 }z>0
                   \quad\Longrightarrow\quad
       X\text{ 的整个磁场律有尺度律}.
       \quad}                                                        \tag{1}
$$
$\mathcal R$ 对参数实解析，故只要求其零集在正半轴内有聚点。该假设让比较参数 $u(z)$ 自由变化，未预先指定磁维数或磁质量谱的密度。

事实上取等给
$$
               Q U=a(z) J f^2+8z J f^3,\qquad a=4u-8.               \tag{2}
$$
用 $U_k=J f^k$，$U_1=U$。在 $Q$ 图中两次微分，得到
$$
 \begin{aligned}
       Q U_2&=-a' U_2+(2a-8)U_3+24z U_4,\\
       Q U_3&=\tfrac12 a'' U_2-2a'U_3+(3a-24)U_4+48z U_5 .
 \end{aligned}                                                      \tag{3}
$$
撇号为 $\partial_z$。此时 $Q U,Q^2 U\in\operatorname{Dom}H$，且 $(H+z)Q U=a U+8z U_2$ 属于 $Q$ 的域。由 $[Q,[H,Q]]=8Q$ 得到如下弱式，在 (2) 下各项实际都是通常的向量，
$$
             2Q(H+z)Q U-(H+z)Q^2U=8Q U .                            \tag{4}
$$
核对时以 $U(w)=J[(m^2+w)^{-1}]$，$w>0$，为另一槽已足够。按[平方范数稿 (5)](resolvent.md#预解式的图域)对截断 $F_L(s)=s\chi_0(s/L)$ 极化。$F_L(Q)U,F_L(Q)^2U$ 及另一槽在质量型域中收敛，平方乘子的收敛证明与该稿 (3) 相同。因此得到二重对易子的配对。加上 $z$ 后本应另有 $-Q^2(H+z)U$，它与测试的配对由该稿 (4) 为零。其余各项移过 $Q,H+z$ 的步骤由 (2)–(3) 允许，无须断言任意两次无界乘积有共同算子核。

将 (2)–(3) 代入，用 $(H+z)U_j=U_{j-1}$，$j\ge2$。左边按 $U,U_2,U_3,U_4$ 展开，系数分别为
$$
                    aa'-4za'',\qquad 8a,\qquad 64z,\qquad 0 .
$$
取测试 $U$ 即得 $aa'=4za''$，无需证明这些波线性无关。以 $t=\log z$ 为变量就是
$$
               \ddot u=(u-1)\dot u,\qquad
               \dot u=\tfrac12(u-1)^2+C.                           \tag{5}
$$

由[粗界 (7)](resolvent.md#计算平方)，$u$ 是全实轴上的有界函数。若非常数，(5) 的单调解必须连接两个不同实根，左端极限为较大的根 $u_->1$。但是平方范数式和 $l=d-u,\ h=2u-d$ 给
$$
   \dot h=l^2-l\ge u-d.
$$
$h$ 有界，所以 $u$ 在 $[-N,0]$ 的均值上极限不超过 $d$ 的均值上极限。又
$$
       d=\partial_t\log(z^3 I(z)),\qquad
       z^3 I(z)\asymp z^{-1/2}K_X(1/\sqrt z).
$$
第二式由[换元 (2)](resolvent.md)与单位尺度 $I(1)$ 的共同上下盖。由严格滑动幂，$d$ 在 $[-N,0]$ 以及 $[0,N]$ 上均值的所有极限点均属于 $[\delta_-,\delta_+]\subset(0,1/4)$。这排除 $u_->1$，故 $u$ 是常数。

现在 $\dot l=l-l^2$，有界全解除常数外只可能从 $0$ 连到 $1$。这与 $d=u+l$ 的两端均值相差不到 $1/4$ 矛盾。又 $l<1$，故 $l=0$，$d=u=\delta$ 是上述区间内的常数。从 $I(z)=C z^{\delta-3}$ 和[七维磁二点 (8)](resolvent.md#仅用欧氏标量读数)得 $K_X(r)=r^{-1-2\delta}$。也可对 $I$ 的 Laplace 表示先后做两次唯一性，得到 $d\rho_X=c m^{2\delta-1}dm$。唯一性只需将测度乘一个固定正参数的指数衰减，再用 $e^{-t}$ 的多项式矩。

由 (2)，在该纯幂磁质量空间上
$$
            Q J f=J\big[-\partial_m^2-(2\delta-1)m^{-1}\partial_m\big] f .
$$
这给出与[参考磁波](../../20261211-ising-c4-02-entropy/scalar.md#参考磁波)的长度平方交织。明确地，对 $z$ 作逆 Laplace，因
$$
    \int_0^\infty e^{-zt} (4\delta t-4m^2 t^2)e^{-tm^2}\,dt
                         =(4\delta-8) f^2+8z f^3 ,
$$
由[图域上盖](resolvent.md#预解式的图域)得到 $QJ[e^{-tm^2}]=J[(4\delta t-4m^2t^2)e^{-tm^2}]$ 于每个 $t>0$，亦于 $\Re t>0$。单切线选择第一步的全部 Gaussian 二次型故取等。由所引轴投影、模期望比较和真实磁场的恢复得 (1)。

## 平衡平均

若完整 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限) 失败，则在这里的候选前提下，实际切线集中有非固定点。取 02 选择的非零伸缩不变 Radon 测度 $m_*$，支于非固定集，可有无穷总质量。以下未写 $z$ 的量均在 $z=1$ 读取。对每个 $0\le\theta<1$，记
$$
                   B_\theta=l-l^2-\theta\mathcal R.
$$
则
$$
   \boxed{\quad
     \int (B_\theta)_+\,dm_*<\infty
       \quad\Longrightarrow\quad
      \int B_\theta\,dm_*=(1-\theta)\int\mathcal R\,dm_*>0 ,
    \quad}                                                          \tag{6}
$$
两边均有限。对 $\theta=1$，在相同可积前提下积分为零。

事实上由 (1) 和实解析性，每个非固定点的 $\int_0^1\mathcal R_{\sigma_s X}(1)ds$ 严格正。由不变性和 Tonelli 得 $\int\mathcal R\,dm_*>0$，可为无穷。由[换元与平方范数](resolvent.md#恒等式)，
$$
      B_\theta=(1-\theta)\mathcal R
                   +\left.\tfrac12\partial_s h_{\sigma_s X}(1)\right|_{s=0}.
$$
所以若 $(B_\theta)_+$ 可积，导数的正部可积。$h$ 有界、Borel、在固定点处连续且轨道上可微，故 02 [弱端点 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md#正性和较弱的端点条件)对负导数适用。导数可积，积分为零。即得 (6)。

## 一个充分条件

因此只要对某个 $0\le\theta<1$，在每枚实际切线上证明
$$
           \boxed{\quad l_X(1)(1-l_X(1))\le\theta\mathcal R_X(1),\quad}   \tag{7}
$$
即可得到完整 C。用 (6) 的平均非正与正部有限也足够。式 (7) 的所有量只需磁二点和分离欧氏迹的一阶调和矩，按[七维变换 (8)](resolvent.md#仅用欧氏标量读数)读其局部对数导数。$\theta=0$ 时即 $l\le0$，此特例也已由 [02 七维末节](../../20261211-ising-c4-02-entropy/ray/seven.md#一阶选择的全频必要条件)和 t16w 的[平滑判据](../../20261211-conformal-locality/escape/length/average.md)得到。新增的是正的平方余量及其刚性。逐尺度用 (7) 时也可允许 $\theta=\theta(X)<1$ 为有界 Borel 函数，证明中保留因子在积分内即可。

若已排除所有非固定点，仍须用 07 的共轭与局部长度排除原格在固定点集内的慢漂移。再按[题面量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)取固定探针方差归一，获得全部正实格距下场律的弱收敛、非零、全部混合矩收敛及任意确定正单位的非零弱切线只差正常数。本页未得到 (7) 或所需平均上界，未证 C。

## 与同期两份预解式的对照

2026-12-12 与 02、05 复核。02 [磁迹 (1)](../../20261211-ising-c4-02-entropy/front/variance.md)和 05 [实预解窗 (1)–(2)](../../20261211-ising-c4-05/energy/virial.md)有同一底式。三个记号的对应为
$$
      I=N_{02}=A_{05},\qquad d=\delta_{02}=d_{05},
           \qquad l=e_{02}=e_{05}/4,\qquad
      \mathcal R=E_{02}-l^2=L_{*,05}/A_{05}.
$$
确实 02 的 $V-c\xi=(H+z)^{1/2}Y_c/4$，最小化后去掉沿 $\xi$ 的分量。另采用 02 [回归 (1)–(4)](../../20261211-ising-c4-02-entropy/front/balance.md)的小幂测度时，$l,E_{02}$ 已绝对可积。由 $|l|<1$，$\mathcal R$ 也可积。故 (6) 对这份测度**无需正部条件**，且对任意固定实 $\theta$ 有等式，严格正号限于 $\theta<1$。其中 $\int\mathcal R>0$ 仍由本页取等刚性给出，不须假定 $l$ 恒非正。
