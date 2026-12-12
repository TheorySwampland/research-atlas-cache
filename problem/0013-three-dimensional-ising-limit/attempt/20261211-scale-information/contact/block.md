# 增加小比例剂量时的对数响应增量

ising-max-04（t180），Lacia。候选。接[局部比值 (2)–(3)](harnack.md)（6fa2cc58）、[任意间距 (1)](extend.md)（cd70f268）、[一层 (1)–(3)](moment.md)及[两点 (1)](joint.md)（f2248b16）、[平方根增量 (3)](cancel.md)（e2a630e2）、05 [逐壳 (1)](../../20261211-ising-c4-05/zero/shell.md)（e366ac3b）、09 [小球 (1)–(2)](../../20261211-ising-c4-09/projection/jump.md)（81d5246e）。本页为单场量词，所有常数允许读题定模型及下述 $A,B,K$。

## 目标

取实际磁切线任意正单位。$u,\nu$ 为非负有界紧支体窗，$u\le A\nu$、$F(u)<1$、$F(\nu)\le A$。$K\ge3$，假设每立方 $P$ 都有
$$
          \int_P h_y(u_P)\,d\nu(y)\le B\nu(KP),\qquad
           u_P=u|_P,\quad h_y=D_y J.                               \tag{1}
$$
令 $v=u/(1+t)$，$t>0$。每立方 $D=Q_R$、$x\in D$，取 $r_j=2^j R$，$j\le1$，写
$$
 \begin{aligned}
       Q_j&=Q_{r_j}(x),\qquad u_j=u|_{D\cap Q_j},
                           \qquad v_j=v|_{D\cap Q_j},\\
       m_j&=\begin{cases}
            \nu(K Q_j),&j\le-1,\\
            \nu(KD),&j=0,1,
             \end{cases}
          \qquad g_j=g(r_j),\quad b_j=g_j m_j .
 \end{aligned}
$$
$K Q_j\subset KD$ 于 $j\le-1$。对每个 $\omega>0$，有 $t_0=t_0(\omega,A,B,K)>0$，对 $0<t\le t_0$ 同时有
$$
        \boxed{\quad
          0\le\log\frac{h_x(u_D)}{h_x(v_D)}
                         \le \omega\sum_{j\le1} b_j^2 .
        \quad}                                                      \tag{2}
$$
式中没有额外的固定常数。每个球的增量由同一个上端假设 (1) 控制；不要求在 $u$ 之上还有任何余量。

由球质量界 $b_j\le C$。由 (1) 和正系数，对 $0\le a\le u_j$ 有
$$
       J(a)\le D_aJ(a)\le C m_j,\qquad
       0\le J(a)-J(a/(1+t))\le Ct m_j .                          \tag{3}
$$
对 $j\le-1$ 用 $Q_j$，其它两级用 $D$。这是选用 $m_j$ 的原因。以下常以 $a=u_j$，或取它的限制。

## 一个辅助点

取同心盒半径 $s$ 及底表 $w$。逐半径加到 $w|_{Q_s(z)}$，写 $j(l)=J(w|_{Q_l(z)})$。同 05 逐壳的余面积公式，以新面上的 $h_y$ 乘新增剂量作 $dj$。将两点式的 $\Gamma_{zy}$ 和 $J_{zy}$ 分别除以 $h_y$ 和 $h_z h_y$，给
$$
 \begin{aligned}
   \log\frac{h_z(w|_{Q_s(z)})}{h_z(w|_{Q_a(z)})}
        &\le C\int_a^s g(l)^2 j(l)\,dj(l),\\
   q_z(w|_{Q_s(z)})-q_z(w|_{Q_a(z)})
        &\le C h_z(w|_{Q_s(z)})\int_a^s g(l)^2\,dj(l).
 \end{aligned}                                                      \tag{4}
$$
这里只用上盖，分母中 $1+g(l)j(l)$ 的增益可以略去。积分可从零开始，固定行在零端用有界体密度。按二幂层求和，右边两个积分分别至多为各层上端 $g(l)^2 j(l)^2$、$g(l)^2 j(l)$ 的和乘常数。

以下 $i<j$，$j-i\le N$，$N$ 先固定，允许 $t_0$ 读它。在 $r_i/8\le|z-x|_\infty\le r_i/4$ 可选一点满足
$$
                q_z(u_j)\le C_N g_i .
$$
确实在该环均匀取点。在半径 $l=2^{-n}r_i$，$n\ge0$，有
$$
      J(u_j|_{Q_l(z)})\le C\nu(Q_{K l}(z)),\qquad
      E_z[g(l)^2\nu(Q_{K l}(z))]
                      \le C g_i 2^{-(3-2\beta)n}.
$$
用 (1)、球质量界和体积平均，$\beta<3/4$。故可同时使第一项的荷乘 $g(l)^2$ 后不超过 $C g_i 2^{-n}$。在比 $r_i$ 更大的至多 $N+2$ 层用 (3) 或 (1) 的球上盖。按 (4) 先得 $h_z(u_j)\le C_N$ 再得所述点值。这里不需 $z\in D$。

## 长度有界的一段只收一次固定费用

记
$$
             H_{i,j}(w)=\log h_x(w_j)-\log h_x(w_i),
                         \qquad w=u,v .
$$
有一个与 $N$ 无关的常数 $C_*$，使当 $0<j-i\le N$ 且 $t$ 充分小（可依赖 $N$）时，
$$
                     H_{i,j}(u)-H_{i,j}(v)\le C_* .               \tag{5}
$$
取上述 $z$。由平方根增量 (3) 及本页 (3)，
$$
     (\sqrt{h_z(u_j)}-\sqrt{h_z(v_j)})^2
          \le [J(u_j)-J(v_j)] [q_z(u_j)-q_z(v_j)]\le C_N t .
$$
故 $h_z(u_j)\le2h_z(v_j)$。在 $u_i$ 和 $u_j$ 上对 $x,z$ 用局部比值 (3)。这两张表在两点各自半宽为两点间距的盒内完全相同；$v$ 一侧亦然。于是每一侧 $h_x(w_j)/h_x(w_i)$ 与 $h_z(w_j)/h_z(w_i)$ 双向可比，常数独立于 $N$。再用 $h_z(v_i)\le h_z(u_i)$ 得 (5)。

## 能量有限的一段之前找空带

给定 $M<\infty,\rho>0$。存在充分大的固定 $N$ 及其后选择的 $t_0>0$，使
$$
         \sum_{j=n-N+1}^n b_j^2\le M
       \quad\Longrightarrow\quad
         H_{n-1,n}(u)-H_{n-1,n}(v)\le\rho .                       \tag{6}
$$
这一段可在任一位置。以下先取大整数 $l$，再取小 $\delta>0$，最后增大 $N$。在段中选 $i$ 满足
$$
            n-N<i,\qquad i+l+2\le n-1,\qquad b_{i+l+1}\le\delta .
$$
这样的 $i$ 存在，只要 $N>l+5+M/\delta^2$。

对 $w=u,v$ 和 $p=n-1,n$ 分别写
$$
           w_p=B_0+C_0+D_0,\qquad
           B_0=w_i,\quad C_0=w_{i+l}-w_i,\quad
           D_0=w_p-w_{i+l}.
$$
删掉 $C_0$ 所损的 $\log h_x$ 至多
$$
      C g_i\int h_y(w_p)\,d C_0(y)
          \le C_{M}g_i\int_{Q_{i+l+1}} h_y(u_{i+l+1})
                                                \,du_{i+l+1}(y)
          \le C_{M,l}\delta .                                      \tag{7}
$$
第一步沿加回 $C_0$ 用任意间距 (1) 的 $J_{xy}/h_x\le C g_i h_y$，及 $h_y$ 单调。第二步中对 $y\in Q_{i+l}$，先在 $Q_{r_{i+l}}(y)$ 开始，表受 $u_{i+l+1}$ 支配。以 $y$ 为心向外用 (4)。每个更大的二幂层的 $g(r) j(r)$ 由 $C b_{j'+1}$ 控制，$r=r_{j'}$，直到 $j'+1=p$；最后固定枚层用 $C b_p$。于是外部增长至多 $e^{C M}$，**不含 $N$**。末步由 (3)。

$B_0,D_0$ 的半径比至多 $2^{-l}$。依 09 小球 (1)–(2) 在 $B_0$ 内对 $x$ 求导，
$$
 \begin{aligned}
      h_x(B_0+D_0)&=h_x(B_0)h_x(D_0)
                   S^{-2}(1+O(2^{-\eta l})),\\
      S&=1-J(B_0)q_x(D_0)(1+O(2^{-\eta l})).
 \end{aligned}                                                      \tag{8}
$$
方向可用体标逼近，$B_0$ 允许为空。$D_0$ 内侧是空的，从 $r_{i+l}$ 用 (4) 及 (3) 得 $h_x(D_0)\le C_M$，$q_x(D_0)\le C_M g_{i+l}$，后者用 $g_j$ 的几何可和。又 $J(B_0)\le C\delta/g_{i+l+1}$。所以 $|1-S|\le C_M\delta$。对 $u,v$ 的两份 $D_0$ 再用平方根增量和 (3)，$h_x$ 的对数之差至多 $C_{M,N}\sqrt t$。先选 $l$、再选 $\delta$，使 (7)–(8) 的全部对数误差之和至多 $\rho/2$，再选 $N,t_0$。两枚 $p$ 的差中 $B_0$ 项相消，即得 (6)。

## 低荷的一步

若 $b_n\le\lambda$ 足够小，$g(s)J(w|_{D\cap Q_s(x)})\le C\lambda$ 于 $r_{n-1}<s\le r_n$。05 逐壳 (1) 适用。对其径向分配 $\mu_w$，$w=u,v$，在 $Q_n$ 内有
$$
       \mu_u\ge\mu_v,\quad \mu_u(Q_n)\le C m_n,\quad
                        (\mu_u-\mu_v)(Q_n)\le C t m_n .
$$
前者由正系数，后两者用 (3) 及径向总质量恒等式。逐壳主项是三标核 $C(x,y,z)/2$ 在 $Q_n^2\setminus Q_{n-1}^2$ 上对 $\mu_w^{\otimes2}$ 的积分。这一域的直径与 $r_n$ 可比，故核至多 $C g_n^2$。由差测度上盖，
$$
        H_{n-1,n}(u)-H_{n-1,n}(v)
                         \le C(\lambda^\gamma+t)b_n^2.             \tag{9}
$$
这里内侧可任意复杂；不能只拿对数增量的粗上盖代替主项的相对精度。

## 合计

先选 $\lambda$ 再限制 $t$ 使 (9) 的系数至多 $\omega$。取 $M>C_*/\omega$，$\rho=\omega\lambda^2$，按 (6) 取 $N$，最后把 $t_0$ 再减到 (5) 同时成立。从 $n=1$ 倒行，若 $b_n\le\lambda$ 按 (9) 记一步。否则看最后 $N$ 枚，和大于 $M$ 就按 (5) 记这 $N$ 步，和不大于 $M$ 就按 (6) 只记一步。每段右端都不超过 $\omega$ 乘本段 $b_j^2$ 之和。各段实际记过的索引不交。固定行向内送至零，$h_x(w_j)\to1$，给 (2)。
