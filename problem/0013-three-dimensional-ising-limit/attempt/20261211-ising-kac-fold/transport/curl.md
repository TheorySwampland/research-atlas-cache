# 末端响应的热方程与旋度项

只用[正鞅稿 (1)–(4)](../martingale.md)的有限记录。以下给出该稿末值密度在**噪声方差**下的方程。磁响应的源与矩阵势一起并入一个反对称通量。进一步给出该稿 (5) 的重叠量所对应的 Hellinger 导数，保留正负两项。尚未得到重叠下盖。

## 单层方差时间

沿用正鞅稿的 $Y_t,H_t,m,c,C,b,S$，但用 $p^o_t$ 表原稿中 $Y_t$ 的密度。置
$$
 s=1/t,\qquad x=Y_t/t,\qquad
 p_s(x)=t^d p^o_t(tx),\qquad
 v_s(x)=E[H_t/t\mid Y_t=tx],\qquad R_s=p_s v_s .
$$
$d$ 为表的有限维数。$p_s$ 是 $X+\sqrt{s}\,G$ 的密度。以 $\partial_i$ 表对报告第 $i$ 坐标的偏导；下面的通量不涉及三维空间坐标的微分。则
$$
 \boxed{\begin{aligned}
   -\operatorname{div}R_s&=p_s(x)(b(tx)-ES),\qquad
                      \int R_s\,dx=c(0),\\
   \partial_s R_{s,i}
      &=\tfrac12\Delta R_{s,i}
        +\sum_j\partial_j\big[p_s(\partial_i v_{s,j}
                                     -\partial_j v_{s,i})\big].
 \end{aligned}}                                                       \tag{1}
$$
特别
$$
       \frac d{ds}E_{p_s}\|v_s\|^2
       =-E_{p_s}\|\nabla v_s\|_{\rm HS}^2
                +E_{p_s}\|\nabla v_s-(\nabla v_s)^{\mathsf T}\|_{\rm HS}^2 .
 \tag{2}
$$

证明。暂回到原时间及坐标 $y$，写 $u_t(y)=E[H_t/t\mid Y_t=y]$，$\delta_p z=-p^{-1}\operatorname{div}(p z)$。则 $\delta_{p^o_t} u_t=(b-ES)/t$。求空间导数，并用 $-\nabla^2\log p^o_t=I/t-C$，得
$$
       \frac{c_i}t+\big((C-I/t)u_t\big)_i
                      =\delta_{p^o_t}(\partial_i u_t).
$$
由原稿 (3) 以 $t\phi_t$ 除掉带权密度后，
$$
   \partial_t u_{t,i}=\tfrac12\Delta u_{t,i}
         -(y/t)\cdot\nabla u_{t,i}+\delta_{p^o_t}(\partial_i u_t).
$$
固定 $x$ 令 $y=tx$ 恰好消去一阶移项。由 $dt/ds=-t^2$ 得
$$
       \partial_s v_{s,i}=-\tfrac12\Delta v_{s,i}
                                   -\delta_{p_s}(\partial_i v_s).
$$
再用 $\partial_s p_s=\tfrac12\Delta p_s$，乘积展开即得 (1)。对 $|R_s|^2/p_s$ 作分部积分有
$$
 \frac d{ds}\int p_s |v_s|^2
      =-\sum_{ij}\int p_s(\partial_j v_{s,i})^2
          -2\sum_{ij}\int p_s(\partial_j v_{s,i})
                                  (\partial_i v_{s,j}-\partial_j v_{s,i}),
$$
即 (2)。有限表的正时间紧区间内，给定末值后取普通布朗桥，可逐次微分原稿的常微分方程。所得函数及空间导数有界，时间导数只另有多项式增长。高斯尾允许分部。

## 两份分开的噪声强度

对另一层用 $q_t,u_t,T_t=q_tu_t$ 表相同方差坐标量。这里 $s,t$ 均为方差，不再用原稿的时间。两层取零场，正外站响应及其位移密度均为偶函数。第二层翻号以后，差末值的卷积可以写成和。对非负位置权 $w_i$ 及正的 $h_X,h_Y$ 取原稿 (5) 的规范，记
$$
 \begin{aligned}
  P_i&=\tfrac{w_i}{h_X}(R_{s,i}*q_t),&
  Q_i&=\tfrac{w_i}{h_Y}(p_s*T_{t,i}),\\
  A_{ij}&=\tfrac{w_i}{h_X}
             ([p_s(\partial_i v_{s,j}-\partial_j v_{s,i})]*q_t),&
  B_{ij}&=\tfrac{w_i}{h_Y}
             (p_s*[q_t(\partial_i u_{t,j}-\partial_j u_{t,i})]).
 \end{aligned}
$$
将 $w_i=0$ 的项略去。$P_i,Q_i$ 是位置和末值的两份联合概率密度。令 $\tau=s+t,\ \theta=s/\tau$。则
$$
 \begin{array}{ll}
 \partial_\tau P_i=\frac12\Delta P_i+\theta\,\operatorname{div} A_i,
       & \partial_\tau Q_i=\frac12\Delta Q_i+
                                      (1-\theta)\operatorname{div} B_i,\\
 \partial_\theta P_i=\tau\,\operatorname{div} A_i,
       & \partial_\theta Q_i=-\tau\,\operatorname{div} B_i .
 \end{array}                                                         \tag{3}
$$
这是 (1) 与卷积求导。注意 $A_{ij}/w_i,B_{ij}/w_i$ 在正权坐标间反对称。先保留全部坐标、不乘位置权时它们是完整的反对称张量。因此对 $\partial_i F/w_i$ 类的可用梯度，分配噪声的改变不影响配对。具体地若 $F$ 对零权坐标恒定，则
$$
      \partial_\theta\sum_{i:w_i>0}
               \int\frac{\partial_i F}{w_i}(P_i-Q_i)=0 .
$$
亦可直接由单层弱导数和 $p_s*q_t$ 只依赖 $\tau$ 得出。因而[正鞅稿 (6)](../martingale.md)可用任意 $0<\theta<1$ 的重叠给出同一端点读数的上盖。

## 末值 Hellinger 导数

定义
$$
      H=\sum_i\int\sqrt{P_i Q_i},\quad
      \ell_i=\log(P_i/Q_i),\quad
      a_i=A_i/P_i,\quad b_i=B_i/Q_i .
$$
共有质量 $J=\sum_i\int\min(P_i,Q_i)$ 满足 $H^2/2\le J\le H$。由 (3) 对两个变量分别微分，
$$
 \boxed{\begin{aligned}
 \partial_\tau H&=\tfrac18\sum_i\int\sqrt{P_iQ_i}
       \big[|\nabla\ell_i|^2+
                2\nabla\ell_i\cdot(\theta a_i-(1-\theta)b_i)\big],\\
 \partial_\theta H&=\tfrac{\tau}{4}\sum_i
              \int\sqrt{P_iQ_i}\,\nabla\ell_i\cdot(a_i+b_i).
 \end{aligned}}                                                       \tag{4}
$$
第一行热核项来自两次分部积分，通量项用
$\nabla\sqrt{Q_i/P_i}=-\tfrac12\sqrt{Q_i/P_i}\nabla\ell_i$。本题每个被读站与本层外站可用正键路径接通，所以 $c_i(0)>0$。对给定末值 $x$ 的布朗桥，在原时间 $0\le l\le c/(1+|x|)$ 内，桥以统一正概率落在 $c_i$ 有正下盖的原点邻域。这里常数可依赖有限表及两份方差所在的正紧区间。由正速度下盖 $U_{l,i}\ge c_i(Y_l)$，得 $v_{s,i}(x)\ge c'/(1+|x|)$，另一层同样。结合有界导数与高斯混合尾，各卷积密度除以 $p_s*q_t$ 也有同类下盖，因给定和的高斯混合条件一阶矩为 $O(1+|x|)$。这保证 (4) 中各次分部积分合法。

若在某点分配导数为零，第一行中的 $\theta a_i-(1-\theta)b_i$ 在积分意义下可换成任意 $r a_i-(1-r)b_i$，$r$ 为同一个常数。这仍未给出 $\partial_\tau H$ 的符号或可积上盖。只保留正的热核项并不能控制 $H$ 在 $\tau\downarrow0$ 时的下限。
