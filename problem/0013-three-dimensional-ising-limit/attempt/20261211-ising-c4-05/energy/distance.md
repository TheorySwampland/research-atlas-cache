# 逐谱段逼近与轨道的导数

**ising-05，2026-12-12 UTC，条件证明。** 用[零动量 (1)](zero.md)、[环带谱 (1)、(3)、(7)](band.md)、[轨道平均 (1)、(4)](../average.md)和[磁窗平衡 (1)–(2)](balance.md)。设 07 端的非定常伸缩测度 $m$ 存在，按 $\int b_X(1)\,dm=1$ 归一。用 $s,v\in2^{\mathbb Z}$，$\chi$ 为非负二幂分割。结果不要求 $m$ 有限。

## 读出目标配对的半范数

$\Pi_v=\mathbf1_{[1/v,2/v)}(\Lambda)$。对逐段向量 $V=(V_v)_v$，$V_v\in\Pi_v\mathcal K_0$，定义
$$
 \begin{aligned}
   w_v(X)&=v^2\|\Theta_v\|_0,\\
   \mathcal N(V)&=\int\sum_v v^{-1}w_v(X)\|V_v(X)\|_0\,dm(X),\\
   \ell(V)&=\int\sum_v(\Pi_v\Lambda^{-1}\Theta_0,V_v(X))_0\,dm(X).
 \end{aligned}
$$
对任意 $\mathcal N(V)<\infty$，
$$
          |\ell(V)|\le e^2\mathcal N(V).                          \tag{1}
$$
这由 $v\|\Pi_v e^{v\Lambda}\Theta_v\|_0\le e^2 v^{-1}w_v$。逐段向量不要求平方和有限。$\int w_v\,dm$ 一致有界，由轨道平均稿 (4)。记
$$
                V^s_v=\Pi_v\Lambda^{-2} C_s.
$$
每段有 $v^{-1}\|V^s_v\|_0\le C\min((s/v)^\eta,v/s)$，故 $\mathcal N(V^s)$ 有一致上盖。由环带谱稿 (7)，
$$
      \boxed{\qquad
          \ell(V^s)=-\tfrac12\int\sum_u(Z_s,Z_u)_0\,dm(X)
                         =-\frac{\pi}{6}\log 2 .
      \qquad}                                                    \tag{2}
$$
这里负号和 $1/2$ 来自 $\sum_u\Pi_v Z_u=-2\Pi_v\Lambda^{-2}\Theta_0$。第一式右侧仍先在每条切线上对 $u$ 求和。

## 平衡只适用于整组梯度

令 $G_f$ 为[磁窗平衡稿](balance.md)中的整组读数。对 $h>0$，把 $e^{-h\Lambda}G_f$ 当成各段投影。由 $\|G_f\|_0\le C_f$ 有 $\mathcal N(e^{-h\Lambda}G_f)\le C_f'/h$。于是
$$
 \ell(e^{-h\Lambda}G_f)
       =\int dm\int_h^\infty(\Theta_t,G_f)_0\,dt=O_f(h^\delta).
                                                                    \tag{3}
$$
第一式逐段积分，绝对可交换性也由 $e^{-h/v}v^{-1} w_v$ 的统一求和给出。第二式用磁窗平衡稿 (2)，这里 $0<h\le1$。因此
$$
     \boxed{\quad
       \mathcal N(V^s-e^{-h\Lambda}G_f)
          \ge e^{-2}\left(\frac{\pi}{6}\log2-C_f h^\delta\right).
     \quad}                                                       \tag{4}
$$
特别，无论是否使用变动的 $f_h$，只要 (3) 的余项仍为 $o(1)$，就不可能在 $\mathcal N$ 中逼近目标。不能将 $V^s$ 的逆幂直接解释成全空间 $L^2$ 向量，也不能由分段稠密性推出与 (4) 矛盾。

一般若 $a_i(X)$ 是有界可测系数，$M_i$ 是归一磁矩，$G_i$ 是对应单份配平读数，则
$$
   \ell\!\left(e^{-h\Lambda}\sum_i a_i G_i\right)
      =\frac12\int\sum_i a_i\dot M_i\,dm
          +O\left(\sum_i\|a_i\|_\infty C_i h^{\delta_i}\right) .  \tag{5}
$$
因此，若某一列这样的读数逼近 $V^s$ 且右端余项消失，则这些系数必须满足
$$
            \int\sum_i a_i\dot M_i\,dm\ \longrightarrow\ -\frac{\pi}{3}\log2 .
$$
若 $a_i=\partial_i F(\mathbf M)$，左端恒为零。若取单份 $a_i=-\dot M_i$，其贡献直接给 $-\int\dot M_i^2\,dm$，不能用平衡删掉。后一导数本身也是有限个重叠面磁矩的光滑函数，因为可微分确定窗和参考窗。

## 单条切线上的稠密性

固定 $X$，所有上述 $G_P(X)$ 的线性张成在 $\mathcal K_0$ 中稠密。先看不配平的中心化磁积。局部偶读数可以在任意稍扩张的固定盒内用磁窗多项式作二次逼近，因磁窗有指数矩。对差用[零动量稿 (2)](zero.md)即可在 $\|\cdot\|_0$ 中逼近。再将参考窗积 $B$ 两腿同时按 $a\downarrow0$ 收缩，保持各自积分，记为 $B_a$。由同一平移和估计及滑动幂，
$$
       \|B_a/E B_a\|_0\le C a ,
$$
其中仍先中心化。因 $G_{B_a}=(B_a-(E B_a/E B)B)/(E B)$，可见 $B/(E B)$ 属于闭张成。于是每个中心化 $P$ 亦然。

这个结论允许在一个固定谱段上逐条逼近任何目标。它没有给出跨切线的同一标量函数，也没有在高谱端控制 (3) 的费用。缺口是将真空目标写成满足 (4) 所排除的那种逼近，或另行证明其平均符号非负。
