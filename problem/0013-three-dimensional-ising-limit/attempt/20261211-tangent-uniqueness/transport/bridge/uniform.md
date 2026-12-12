# 纯噪声内场下的两点协方差在整胞上一致集中

沿用[局部缺口](deficit.md)的三维原格工作输入，另用 t13v 的[有序边界投影 (1)](../../../20261211-ising-kac-fold/extremal/order.md)与[三点梯度 (3)](../../../20261211-ising-kac-fold/derivative.md)的乘积论证。没有假设有统一的逐记录下界。以下均为有限维高斯估计。

## 所需的一致性

在边长 $k$ 的格胞 $B$ 外留固定 $L k$ 的缓冲。$U$ 为格胞及缓冲内任意观测子集。记 $q_k=g_k^2$，$\chi_k=k^3q_k$，取
$$
       t=\epsilon/\chi_k,\qquad z_x=\sqrt t\,G'_x\quad(x\in U),
                           \qquad Q=\mathcal L(z),
$$
其中 $G'_x$ 是独立标准正态。**只给出纯噪声实场**，没有另加自旋漂移。用 $C_{jl}(z)$ 表原零场格加上该实场后的截断二点，$G_{jl}=C_{jl}(0)$。取胞内所有满足 $|j-l|_\infty\ge c_* k$ 的点对，$c_*>0$ 固定。给定任一固定 $\alpha>0$，有 $c,C,\epsilon_0>0$ 使
$$
 \boxed{\quad
   Q\left(\max_{j,l}
      \frac{|C_{jl}(z)-G_{jl}|}{q_k}>\alpha\right)
                  \le C e^{-c/\epsilon}\quad (0<\epsilon\le\epsilon_0).
 \quad}                                                            \tag{1}
$$
常数可依赖 $L,c_*,\alpha$，不依赖 $k,U$。还记
$$
        P_j(z)=g_k^{-1}\sum_{x\in U}G_{jx} z_x .
$$
则
$$
        Q(\max_{j\in B}|P_j|>u)\le C e^{-cu^2/\epsilon}
                            \quad(u\ge\sqrt\epsilon).               \tag{2}
$$
对任意固定有界的 $k$ 范围，(1) 也允许全部胞内点对，包括 $j=l$，常数相应调整。

## 导数和一个小盒的漂移

任意实场下写 $m_i$ 为均值，$T_{jlx}$ 为三阶累积量。对 $j,l$ 相距至少 $c_* k/2$ 的点对，
$$
 \begin{aligned}
      \partial_x C_{jl}&=T_{jlx},\\
      \partial_x^2 C_{jl}
             &=-2\left(C_{jx}C_{lx}+m_x T_{jlx}\right),\\
      |T_{jlx}|&\le C g_k(G_{jx}+G_{lx}),\\
      |T_{jlx}|&\le C q_k\,g_{1\vee|x-j|_\infty}
                               \quad (|x-j|_\infty\le c_* k/8).
 \end{aligned}                                                      \tag{3}
$$
首两式来自 $\tau_x^2=1$ 及对实场求导。第三、四式的依据是，若 $i,v$ 是三点中最接近的一对，$y$ 为剩余一点，则
$$
             |T_{ivy}|\le C g_{1\vee|i-v|_\infty}(G_{iy}+G_{vy}).
$$
将最近一对分别投影到半径为距离十分之一的两盒之外。中心化预测递增，绝对值至多为 $C g_{1\vee|i-v|_\infty}$，第三点在两盒之外。应用 FKG 给乘积协方差的上盖，再用任意背景的截断二点比较。近邻和重合可直接计算。若 $x$ 离 $j$ 近，$|x-l|_\infty$ 与 $k$ 可比，得到第四式，它蕴涵所需的第三式。$x$ 离 $l$ 近时对称，远离两点则用同一乘积估计。对 $x$ 比格胞远很多，用 $j,l$ 为最近一对，故第三式在整个原格上成立。

现在取以 $j_0$ 为中心、半宽 $r$ 的格盒 $D$。任意固定盒外实场，内场初始为零。仅在 $D\cap U$ 上加入方差 $v\le t$ 的纯噪声。用 $E_v$ 表对此噪声取平均，$\rho_x$ 表 $x\in D$ 到盒外的格距，$\rho_x\ge1$。若 $t\chi_r\le c$，则
$$
                    E_v|m_x|\le C g_{\rho_x}\quad(x\in D).         \tag{4}
$$

先列出两个求和界，最大范数距离下记 $g_{xy}=g_{1\vee|x-y|_\infty}$。有
$$
       \sup_{x\in D}\sum_{y\in D}G_{xy}g_{\rho_y}
                        \le C\chi_r g_r,\qquad
       \sup_{x\in D}\sum_{y\in D}g_{xy}g_{\rho_y}
                        \le C\chi_r .                              \tag{5}
$$
事实上，在距 $x$ 为 $h$ 的固定倍二幂壳中，每个给定 $\rho_y\le h$ 至多有 $C h^2$ 个点，且 $\sum_{u\le h}g_u\le C h g_h$。其余点 $g_{\rho_y}\le C g_h$。故单壳分别支付 $C h^3g_h^3$ 及 $C h^3g_h^2$。用滑动幂上端 $b_0<3/4$ 求和得 (5)。

初始 $|m_x|\le C g_{\rho_x}$，由接线臂。高斯 Poincaré 与[局部缺口 (3)](deficit.md)给
$$
       E_v|m_x-E_vm_x|\le
               \left(v\sum_{y\in D}G_{xy}^2\right)^{1/2}
                        \le C\sqrt{t\chi_r}\,g_r .
$$
对纯噪声方差求导，$\partial_y^2 m_x=-2m_y C_{xy}$，所以
$$
       \left|\frac{d}{dv}E_vm_x\right|
                           \le\sum_{y\in D}G_{xy} E_v|m_y| .
$$
令 $K=\sup_{x\in D,0\le v\le t} E_v|m_x|/g_{\rho_x}$。由 (5) 和 $g_r\le C g_{\rho_x}$，有 $K\le C+C t\chi_r K$，吸收末项即为 (4)。整个论证允许紧贴盒外有很大实场。

设 $r\le c_* k/20$，$j$ 在 $D$ 的中间半盒，$l$ 离 $j$ 至少 $c_* k/2$。用 $C_{jl}^{\rm out}$ 表撤去 $D$ 内全部场的值。对任意固定的盒外实场，
$$
 \begin{aligned}
     |E_t C_{jl}-C_{jl}^{\rm out}|&\le C q_k t\chi_r ,\\
     \Pr\{|C_{jl}-E_t C_{jl}|>u q_k\}
                &\le 2\exp[-c u^2/(t\chi_r)] .
 \end{aligned}                                                      \tag{6}
$$
第一式用 (3) 第二、四式，对 $x\in D$ 求和并以 (4)、(5) 估计，再对噪声方差积分。第二式用 (3) 第四式，标准高斯变量上的 Lipschitz 常数至多 $C q_k\sqrt{t\chi_r}$。这里及下文的高斯尾界可直接由布朗运动给出。以标准高斯向量为单位时间末值，考察 Lipschitz 函数的逐时条件均值鞅，热平均的梯度范数仍不超过该 Lipschitz 常数，故用指数鞅即可。

## 撤场后比较两个近端

若 $j,j'$ 同在上述盒的中心附近，$d=1\vee|j-j'|_\infty\le c r$，取 $j_0=j$，则
$$
       |C_{jl}^{\rm out}-C_{j'l}^{\rm out}|
                   \le C(d/r)^\gamma q_k                            \tag{7}
$$
某个 $\gamma>0$。给出 $\tau_l=\pm1$ 时，对围住 $j$ 半宽可取 $r/2$ 的壳作有序耦合。给出这张壳，内部无场。为了使用[边界投影 (1)](../../../20261211-ising-kac-fold/extremal/order.md)而不损失 $1/g_d$，先将 $\tau_{j'}$ 换成在半宽 $d$ 的本地小盒边界上的条件预测。它的零场一次范数至多 $C g_d$，远端系数仍为一，支撑在 $j$ 周围半宽 $2d$ 内，且对外壳的预测与原来完全一样。小 $d$ 可直接用原站。于是对任一对有序外壳，令 $M_j,M_{j'}$ 为两站的较大壳值与较小壳值下的均值之差，有
$$
                |M_{j'}-M_j|\le C(d/r)^\gamma M_j.
$$
再对壳耦合取平均，乘以 $\operatorname{Var}(\tau_l)/2$，得到 (7)，用到了 $C_{jl}^{\rm out}\le G_{jl}\le C q_k$。此步要求无场的区域只在 $D$ 内，不在 $D$ 外。

## 逐级控制网格

先看任一固定分离对。由 (3) 第三式及 $4b_0<3$，$C_{jl}/q_k$ 对标准高斯的 Lipschitz 常数至多 $C_L\sqrt\epsilon$。其在纯噪声下的均值离 $G_{jl}/q_k$ 至多 $C_L\epsilon$。事实上无其它场时均值 $m_x$ 关于高斯翻号奇，故 $E_v|m_x|\le C_L\sqrt\epsilon g_k$，把 (3) 第二、三式从 $v=0$ 积到 $t$，用二点行和与平方行和即得。故固定分离对有 (1) 的尾界。$k$ 固定有界时可直接对所有点对用有界导数。

对一端移动的两个分离对，设 $|j-j'|_\infty\le h k$，$hk\ge1$，$h$ 足够小。取 $r=\lfloor\sqrt h\,k\rfloor$，有 $t\chi_r\le C\epsilon h^\beta$，$\beta=(3-2b_0)/2>0$。先给出 $D$ 外的纯噪声。对这两个近端分别用 (6)、(7)，外部无需任何好事件。固定
$$
                   0<\eta<\min(\gamma/2,\beta/2).
$$
缩小 $h$ 的固定上限后，有
$$
  Q\big(|C_{jl}-C_{j'l}|>h^\eta q_k\big)
        \le 4\exp[-c h^{-(\beta-2\eta)}/\epsilon].                 \tag{8}
$$
$G$ 本身用 (7) 已有确定的同阶振荡界。移动另一端同理。

给 $B$ 作逐级二分，半宽比较尺度记为 $h_n=2^{-n}$，每个非空小胞选一枚格点作代表，到每胞至多一站为止。任一格点的代表链相邻距离至多固定倍 $h_n k$，若 $h_n k$ 小于单位则已不需再移动。对两端分别这样作。选择起始层 $n_0$ 充分大，使代表点对及逐个移动其中一端时仍相距至少 $c_*k/2$，且从 $n_0$ 开始所有振荡上盖 $C h_n^\eta$ 之和小于 $\alpha/2$。起始层只有固定多个代表，对其用固定对的尾界。每一后续层需用 (8) 的对数至多 $C h_n^{-6}$，故总失败概率为
$$
       C e^{-c/\epsilon}
        +C\sum_{n\ge n_0} h_n^{-6}
                  e^{-c h_n^{-(\beta-2\eta)}/\epsilon}
                        \le C' e^{-c'/\epsilon}.
$$
这证明 (1)，尤其没有乘上 $k$ 的正幂。

最后，对 $P_j$ 用[二点相对梯度](../../higher/fusion.md)，当 $|j-j'|_\infty\le hk$ 时有
$$
       \sum_{x\in U}(G_{jx}-G_{j'x})^2
                   \le C_L k^3 q_k^2 h^{3-4b_0}.
$$
近处用半径 $C hk$ 的平方行和，远处每档 $v\ge C hk$ 由相对梯度多得 $(hk/v)^2$，求和同样受控。故 $P_j$ 方差至多 $C_L\epsilon$，相邻代表差的方差至多 $C_L\epsilon h^{3-4b_0}$。按上述代表链从固定粗层开始，每层取阈值 $c u h_n^{\eta'}$，$0<2\eta'<3-4b_0$，$c$ 使阈值之和小于 $u/2$。对一层的 $C h_n^{-3}$ 个差求和，得 (2)。
