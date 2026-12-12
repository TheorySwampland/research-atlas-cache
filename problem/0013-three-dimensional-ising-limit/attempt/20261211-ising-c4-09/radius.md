# 首个 Lee–Yang 零点的三点直径能量上界

本端 ising-c4-09。本文只用有限铁磁 Ising 图、零场二点上盖和几何求和。在 [t13w 的对偶稿](../20261211-scale-rigidity/capacity/dual.md) (4) 中需要的是首根**倒数**的上盖。向实际切线传递与 C 的关系另见[极限稿](limit.md)。此处给出独立的定量证明。本端已另行复核新增步骤，尚未外审。

## 陈述

有限铁磁 Ising 图的站集 $\Lambda\subset\mathbb Z^3$，零场、耦合非负，允许长边或不连通。设

$$
 d(x,y)=1\vee\|x-y\|_\infty,\qquad n(x,y)=\lfloor\log_2 d(x,y)\rfloor,\qquad
 n(x,y,z)=\max\{n(x,y),n(y,z),n(z,x)\}.
$$

给定正数列 $q_j$，$j\ge0$，常数 $B\ge1,\ 0<a\le b<\infty$，假设

$$
 \langle\sigma_x\sigma_y\rangle_0\le B q_{n(x,y)},\qquad
 B^{-1}2^{-2b k}\le q_{j+k}/q_j\le B2^{-2a k}\quad (j,k\ge0).       \tag{1}
$$

对非负权 $f$ 写 $|f|=\sum f_x$，定义

$$
 D(f)^2=\sup_{0\ne h\le f}
       \frac{\sum_{x,y,z} h_x h_y h_z\,q_{n(x,y,z)}}{|h|},
 \qquad D(0)=0 .
$$

令 $M(u)=E_0\exp(i\sum_x u_x\sigma_x)$，令 $F(f)$ 为 $t\mapsto M(tf)$ 的首个正零点的倒数，无根时取零。则

$$
                  \boxed{\ F(f)\le C D(f).\ }                       \tag{2}
$$

更强地，$|u_x|\le f_x$ 允许复数，只要 $D(f)\le\epsilon_0$ 即有 $M(u)\ne0$。常数 $C,\epsilon_0>0$ 只依赖 (1) 的常数。删除任意站或键后，若 (1) 保持则用同一常数。

关键是按距两个端点中较近者的距离**从远到近**加场。二点导数中用远端配新站，近端只负担一个尚未加近场的磁化。这样在每个端点只需累计两端之间的尺度，且同一尺度的指数权不会平方。

## 虚场的三阶比较

以下均指零点附近的形式幂级数。记 $p=-\log M,\ m_x=\partial_x p,\ C_{xy}=\partial_x\partial_y p$。用 $\preceq$ 指多元 Maclaurin 系数逐项比较。需要

$$
 0\preceq C_{xy},\quad 0\preceq m_x,\qquad
           0\preceq \partial_z C_{xy}
             =\partial_x C_{zy}\preceq 2 C_{zy}m_x .              \tag{3}
$$

为说明适用前提，按 [t13t 删图稿 (2)–(3)](../20261211-conformal-locality/choice/magnetic/delete.md) 的记号，$K$ 为零场双流的带端分量，$D=\Lambda\setminus K$，空缺变量取零，令 $p_D=-\log M_D$。有

$$
 C_{zy}(u)=G_{zy}\,E_0^{zy,\varnothing}\exp(2(p(u)-p_D(u))),
             \qquad 0\preceq p-p_D .
$$

$G_{zy}=0$ 时两端不连通，左边也为零。重合端点用两份无源流取该点的分量。上述输入只需有限图版本。对 $x$ 求导，从 $0\preceq m_x-\partial_x p_D\preceq m_x$ 得到 (3)。其中 $m_x$ 系数非负也可由 $C$ 沿射线积分。三阶导数的对称性允许在 (3) 交换任意插槽。

## 势与局部指数矩

下文 $h\ge0$ 视作原子测度，约定 $D(h)\le\epsilon$，其中 $\epsilon$ 待选。$B(x,r)$ 是闭最大范数球。选取 $0\le\varphi\le1$，在半径 $4$ 以内恒为一，半径 $8$ 以外为零，Lipschitz 常数至多一。写

$$
 \begin{aligned}
 H_j(x;h)&=h(B(x,2^{j+7})),\qquad c_j(x;h)=\sqrt{q_j}\,H_j(x;h),\\
 p_j(x;h)&=q_j\left(\sum_z\varphi(2^{-j}(z-x))h_z\right)^2,\qquad
 P_x(n;h)=\sum_{j=0}^n p_j(x;h),\\
 E_x(n;h)&=\exp(A P_x(n;h)).
 \end{aligned}
$$

$A$ 为待选的大常数。以下用 $C$ 表只依赖 (1) 和固定截断函数的常数，值可随行变。对固定 $A$，只要 $A\epsilon^2$ 足够小，以下估计的 $C$ 与 $A$ 无关。把 $h$ 限制到半径 $2^{j+7}$ 的球，在球内三点的直径至多 $2^{j+8}$，用 (1) 即有

$$
  0\le p_j(x;h)\le c_j(x;h)^2\le C\epsilon^2,\qquad
                      c_j(x;h)^2\le C p_{j+7}(x;h).               \tag{4}
$$

若 $\|z-x\|_\infty\le2^{j+1}$，$n\ge j$，则

$$
  P_z(n;h)\le P_z(j;h)+P_x(n;h)-P_x(j;h)+C\epsilon^2 .             \tag{5}
$$

确实每个 $k>j$ 的两权平方差乘 $q_k$ 后至多 $C 2^{j-k}c_k(x;h)^2$。这里保留了远层势的系数一。

还需要

$$
   \sum_{\|z-x\|_\infty\le2^{j+1}}h_z E_z(j;h)\le C H_j(x;h).       \tag{6}
$$

固定 $j$，取 $27$ 套平移的二分立方网格，最上层边长 $2^{j+6}$，每一坐标的平移可取最上层边长乘 $0,1/3,2/3$，各层沿用同一平移。对 $0\le k\le j$，在边长 $2^{k+6}$ 的层上三组边界按该边长的三分之一等距。直径 $2^{k+4}$ 的支撑盒可被至少一套网格的该层半开盒包含。因此 $P_z(j;h)$ 被各套网格的

$$
 U(z)=\sum_{I\ni z}a_I,\qquad a_I=q_k h(I)^2
              \quad(\operatorname{side}(I)=2^{k+6},\ 0\le k\le j)
$$

相加上盖。每套内任一盒 $L$ 都满足

$$
        \sum_{I\subseteq L}a_I h(I)\le C\epsilon^2 h(L).
$$

实际对每组三点，将同时包含它们的盒的 $q_k$ 求和，由 (1) 几何求和及固定层偏移至多为 $C q_{n(x_1,x_2,x_3)}$。再用 $h{\bf1}_L$ 的能量定义。于是在一枚最上层盒 $L$ 中

$$
    \int_L U^m\,dh
       \le m!\!\!\sum_{I_m\subseteq\cdots\subseteq I_1\subseteq L}
                    a_{I_1}\cdots a_{I_m} h(I_m)
       \le m!(C\epsilon^2)^m h(L).
$$

重合盒允许出现。展开 $\exp(27A U)$，在 $27CA\epsilon^2\le1/2$ 时积分至多 $2h(L)$。所有触及 $B(x,2^{j+1})$ 的同套最上层盒不交，且并集在 $B(x,2^{j+7})$ 内。对 $27$ 套取凸平均即得 (6)。

## 逐阶上盖

用 $[N]$ 标记至多总次 $N$ 的 Taylor 截断。固定 $K_0=2B$。要对所有非负 $h$ 满足 $D(h)\le\epsilon$ 及所有 $x,y$ 同时证明

$$
          C_{xy}^{[2N]}(h)
                \le K_0 q_n E_x(n;h) E_y(n;h),\quad n=n(x,y).       \tag{7}
$$

$N=0$ 是 (1)。假定 $N-1$ 已证。后续先固定 $A$ 充分大，再取 $\epsilon$ 充分小，固定一个 $0<\eta<a/2$，令 $CA\epsilon^2\le\eta\log 2$，对下文所需的有限个 $C$ 同时成立。

若 $0\le w\le h$ 在 $d(x,u)<2^j$ 的所有 $u$ 上为零，则

$$
 m_x^{[2N-1]}(w)
        \le C K_0\sum_{l\ge j} q_l 2^{\eta(l-j)} H_l(x;h).          \tag{8}
$$

由 $m_x(0)=0$ 沿 $tw$ 积分，用归纳和 (3) 上盖为 $\sum_u w_u K_0 q_{n(x,u)} E_x(n(x,u);w) E_u(n(x,u);w)$。在 $l=n(x,u)\ge j$ 上，$P_x(l;w)\le C\epsilon^2(1+l-j)$，因为 $k<j-3$ 的权均零，其余用 (4)。当 $j=0$ 允许 $u=x$。$E_u$ 换为 $h$ 的上盖，用 (6) 求和，得 (8)。

固定要估计的端点 $x,y$。将 $h_z$ 按 $j=\min(n(x,z),n(y,z))$ 递减依次加入，可在同层逐站线性加入。每站归到距离较近的端点，平局任选。当前已经加入的场 $w$ 满足 (8) 的空区条件，对两个端点都成立。若 $z$ 归到 $x$，则

$$
       \partial_z C_{xy}^{[2N]}(w)
               \le 2 C_{zy}^{[2N-2]}(w) m_x^{[2N-1]}(w) .          \tag{9}
$$

这里是 (3) 的系数不等式，偶次 $C$ 和奇次 $m$ 的最低次数分别为零和一。因而无须预先假设在目标点处收敛。令 $l'=n(z,y)$。由三角不等式 $|l'-\max(n,j)|\le1$。

### 近层

对 $0\le j\le n$，用归纳、(4)、(5) 和 $w\le h$ 得

$$
 C_{zy}^{[2N-2]}(w)
       \le C K_0 q_n E_y(n;h) E_z(j;h)
                          \exp\{A(P_x(n;h)-P_x(j;h))\}.
$$

在 (9) 里用 (8) 并逐站积分。把 $x;h$ 省略在 $H,c,P$ 中，按 (6) 对 $z$ 求和。除以 $q_n E_x(n;h)E_y(n;h)$ 后，归到 $x$ 的全部近层贡献至多

$$
 \begin{aligned}
 & C K_0^2\sum_{j=0}^n e^{-A P(j)}
          H_j\sum_{l\ge j} q_l 2^{\eta(l-j)} H_l\\
 &\qquad\le C K_0^2 \sum_{j=0}^n e^{-A P(j)}
          c_j \sum_{l\ge j} 2^{-(a-\eta)(l-j)}c_l
       \le C K_0^2 (A^{-1}+\epsilon^2).                            \tag{10}
 \end{aligned}
$$

为证末步，$l>n$ 的部分由 (4) 及两次几何求和得 $C\epsilon^2$。对 $j\le l\le n$，用 $2c_jc_l\le c_j^2+c_l^2$，且 $e^{-A P(j)}\le 2^{\eta(l-j)}e^{-A P(l)}$。两部分求和都至多为常数乘 $\sum_{j=0}^n e^{-A P(j)} c_j^2$。由 (4) 该和至多

$$
 C\sum_{k=0}^{n+7} p_k e^{-A P(k)}
     \le C\int_0^\infty e^{-A t}\,dt=C/A .
$$

偏移七层的指数代价有固定上盖。这个望远镜估计允许 $P(n)$ 无统一上界。

### 远层

对 $j>n$，仍在归到 $x$ 的站上，(7) 的归纳假设给

$$
             C_{zy}^{[2N-2]}(w)\le C K_0 q_j E_z(j;h),
$$

因为 $w$ 在两端的半径 $2^j$ 开球内均为零，故 $P_y(j+1;w)\le C\epsilon^2$。同样 (8)、(9)、(6) 给该层总贡献至多

$$
 C K_0^2 q_j c_j\sum_{l\ge j} 2^{-(a-\eta)(l-j)} c_l
                 \le C K_0^2 q_j\epsilon^2 .
$$

对 $j>n$ 的和至多 $C K_0^2 q_n\epsilon^2$。归到 $y$ 的站交换两端作相同估计。加上零场初值，(7) 右边常数只需 $B+C K_0^2 (A^{-1}+\epsilon^2)$。依次选 $A$ 足够大、$\epsilon=\epsilon_0$ 足够小，使其不超过 $K_0$。这完成了归纳，选择与 $N$ 和图的大小均无关。

## 无零域

对每个有限图，(7) 给所有 $C_{xy}$ 的非负系数级数在 $h$ 处的有限和。两次积分可知 $p$ 在 $|u_x|\le h_x$ 绝对收敛，且连续到闭多圆盘。由原点附近恒等式 $M(u)=\exp(-p(u))$，沿 $tu$ 的一元解析延拓与连续性即得整个闭多圆盘无零。取 $h=\epsilon_0 f/D(f)$ 得 (2)。这个末步不要求预先知道零点在实轴上。
