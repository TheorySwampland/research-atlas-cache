# 三个倍率的迹符号会同时约束真空、位移与壁磁尾幅

## 1　检验与结论

接[两种背景的相对体迹 (1)、(4)](flamplitude.md)、[低点替代 (4)–(5)](dfield.md)、[正壁秩一 (1)–(3)](drank.md)及候选上游。本页均为纸面候选。$X$ 是任一题定实际切线，$t>0$，$K_X(\rho)$ 为单壁两位移在水平距 $\rho$ 处的协方差。定义
$$
       q_*(t)=\lim_{\rho\to\infty}\frac{H_t(\rho)}{K_X(\rho)},
             \qquad
       Z_c(t,r)=Z(t,r;ct) ,
$$
$Z$ 是前稿 (1) 的两背景体迹差。$q_*$ 为无穷远比值，和低点替代中用有限远窗作的校准不混用。

**单个倍率。** 对某 $c>0$，若存在 $\varepsilon_c\in\{1,-1\}$ 使
$$
              \varepsilon_c Z_c(t,r)\ge0
                     \qquad\text{对一切 }t,r>0 ,                   \tag{1}
$$
则两份量同时沿伸缩非减：
$$
   \boxed{\qquad
      \varepsilon_c\log\frac{q_*(t)}{t^3 g_X(ct)},\qquad
      \varepsilon_c\log[t^6 K_X(t)] .
        \qquad}                                                     \tag{2}
$$
两者都有有限总变差。在一条前向回归的轨道上，二者必须恒定，并且此时有逐点限制
$$
     \varepsilon_c\log
        \frac{(r^2+t^2)^3 H_t(r)}{q_*(t)K_X(1)}\ \ge0 .            \tag{3}
$$
前向回归指有 $s_n\to\infty$ 使 $X[s_n]\to X$。若 $Z_c$ 恒零，则 (2) 恒定且 (3) 取等，**无需回归**。

**三个倍率。** 若 (1) 在 $c=1,2,3$ 分别成立，各自的符号允许不同，则 $g_X(t)$ 在 $0$ 和 $\infty$ 两端皆正则变动，指数可分别为 $-d_-,-d_+$。在每个前向回归点上，
$$
               G(t)=t^{-2d},\qquad
               K_X(t)=C_D t^{-6},\qquad
               q_*(t)=Q_* t^{3-d}                                \tag{4}
$$
其中 $1/2<d<1$，$C_D,Q_*>0$。若三种符号中同时有正和负，则在每个这样的回归点还必有
$$
   H_t(r)=Q_* C_D\frac{t^{3-d}}{(r^2+t^2)^3},\qquad
   m(t)=m_* t^{-d},\qquad m_*=\frac{\pi Q_* C_D}{2d}.              \tag{5}
$$
特别三个 $Z_c$ 都恒零时，(4)、(5) 在整条轨道成立，不用回归，也不用另假设[形状平方](flshape.md)为零。反之把 (4)、(5) 的幂形代入即有 $Z_c=0$ 对一切 $c$。

这些给出真实核上的反向判别。例如真空二点在一条回归轨道上不是纯幂，则三个倍率中至少有一个，原始相对体迹就在不同几何上严格取两号。若 $t^6K_X(t)$ 在回归轨道上不恒定，**每个** $c>0$ 的原始相对体迹都必须取两号。没有假设体迹本身是有序的磁读数。

## 2　无穷远的分离系数

有一致的
$$
 \begin{split}
        q_*(t)&\asymp t^3 g_X(t),\\
        H_t(\rho)&=q_*(t)K_X(\rho)
                 [1+O((t/\rho)^\gamma)]\qquad(\rho\ge 16t).
 \end{split}                                                       \tag{6}
$$
为证，格上对一根在第一内层、另一根在 $\lfloor tR\rfloor$ 层的二点用[秩一 (3)](drank.md)。按[位移稿](dfield.md)的单位，有限格比值与
$\lambda_{\lfloor tR\rfloor}/(\kappa R^3g_R)$ 之比为 $1+O((t/\rho)^\gamma)$，因分母有 $c\rho^{-6}$ 的下盖。这里 $\lambda$ 为单壁秩一系数，常数在规范固定后统一。先固定 $t,\rho$ 送格极限。系数的任意聚点可比 $t^3g_X(t)$，对所有充分大 $\rho$ 满足同一相对误差界。送 $\rho\to\infty$ 即知聚点唯一，得到 (6)。故比值定义的 $q_*$ 连续，且
$$
             q_{*,X[s]}(t)=q_{*,X}(st)/(s^3 g_X(s)).
$$
连续性可在 $t$ 的任意正紧段以有限远比值一致逼近。另有 $|\rho K_X'(\rho)|\le C K_X(\rho)$，由[角向稿第 4 节](flangle.md)同一水平谱估计，两端均取位移。

置
$$
 \begin{split}
  T&=\log t,\quad S=\log\rho,\quad \tau=\tfrac12\log(1+r^2/t^2),\\
  Q_c(T)&=\log[q_*(t)/(t^3g_X(ct))],\qquad
  k(S)=\log[\rho^6 K_X(\rho)] .
 \end{split}
$$
两个函数都有界，亦是在 $X[t]$ 或 $X[\rho]$ 上读出的连续量。对[两背景稿 (4)](flamplitude.md)的 $h_c$，(6) 给
$$
   h_c(T,\tau)=Q_c(T)+k(T+\tau)+O(e^{-\gamma'\tau}),\qquad
                         \tau\to\infty .                            \tag{7}
$$
误差一致于 $T$。确实 $r=t e^\tau\sqrt{1-e^{-2\tau}}$，由 $K_X$ 的对数导数界可将 $K_X(r)$ 换成 $K_X(te^\tau)$，相对误差 $O(e^{-2\tau})$。

## 3　先送半径，再送高度

前稿 (4) 给任意 $l>0,\ \tau>l/2$，
$$
   \varepsilon_c[h_c(T+l,\tau-l/2)-h_c(T,\tau)]
          =\varepsilon_c\int_0^l Z_c\big(e^{T+v},
                    r_{e^{T+v}}(\tau-v/2)\big)\,dv\ \ge0.          \tag{8}
$$
右端可在不含零的有限段积分，$\tau=l/2$ 时按连续性取极限。

固定 $T,l$，送 $\tau\to\infty$。由 (7) 得
$$
    \varepsilon_c[Q_c(T+l)-Q_c(T)]
          +\liminf_{S\to+\infty}\varepsilon_c[k(S+l/2)-k(S)]\ge0 .
$$
下极限至多为零，否则以 $l/2$ 为步长累加会违背有界性。因此 $\varepsilon_c Q_c$ 非减，有左右端极限。

其次固定任意 $S,l$，取 $\tau=S-T$ 并送 $T\to-\infty$。两个 $Q_c$ 的差趋零，(7)、(8) 给
$$
                  \varepsilon_c[k(S+l/2)-k(S)]\ge0 .
$$
这是对任意有限 $S$ 的结论，不只是在远端渐近成立。故得 (2)。如果 $X[s_n]\to X$，连续性及伸缩律使 $Q_c(T+\log s_n)\to Q_c(T)$，$k(S+\log s_n)\to k(S)$。两个非减有界量都只能恒定。此时沿特征线将 (8) 从 $(T-l,\tau+l/2)$ 积至 $(T,\tau)$，$l\to\infty$，由 (7) 得 $\varepsilon_c[h_c-Q_c-k]\ge0$，即 (3)。如果 $Z_c$ 恒零，则正负两号同时适用，故两份量直接恒定，(8) 处处取等，得 (3) 取等。

## 4　排除变动磁幅需要的倍率

$c=1,2,3$ 时，各 $Q_c$ 均有两端极限，因此
$$
       \log[g_X(ct)/g_X(t)]= Q_1(\log t)-Q_c(\log t)
$$
对 $c=2,3$ 有极限，亦有有限总变差。对 $2^j3^k$，$j,k\in\mathbb Z$，固定次数望远镜给出两端极限。真空水平反射正传递和滑动幂给 $|tG'(t)|\le C G(t)$，证明同 $K_X$ 的导数界。故上述对数比关于 $\log c$ 一致 Lipschitz。由 $\log 2/\log 3$ 无理，在全部正数上得连续极限，局部一致；极限在乘法下相加，必为 $-d_\pm\log c$。滑动幂给 $1/2<\alpha\le d_\pm\le\beta<1$。

在回归轨道上各比值本已恒定，故 $g_X(t)=t^{-d}$，(2) 又给 (4)。若有两种不同的号，(3) 不含 $c$，故必取等，得 $H_t$ 的式子。再用 $b(t)=\int H_t=-m'(t)$ 和 $m(\infty)=0$ 得 (5)。三个 $Z_c$ 恒零时同一证明直接适用。

## 5　任意两个物理尺度都允许比较时

另有更强的变差结论。假设 $\varepsilon Z(t,r;a)\ge0$ 对三个变量的全部正值成立，定义 $d_*=\sup_{a>0}\varepsilon g(a)$，$g(a)=aG'(a)/(2G(a))$。则
$$
           \int_0^\infty[d_*-\varepsilon g(t)]\,\frac{dt}{t}
                        \le 2\sup_{T,\tau}|h_1(T,\tau)| .           \tag{9}
$$
事实上 (8) 中 $c=1$ 时被积函数至少为 $d_*-\varepsilon g(e^{T+v})$。对每个有限区间取足够大的初始 $\tau$ 即得。故 $t^{-\varepsilon d_*}g_X(t)$ 在正轴两端均有有限严格正极限，两个指数相同。此处用到了允许任意两物理尺度的共同符号，不能只凭三个倍率推出 (9)。

仍未得到 C。固定端上的零已由[固定端边界公式](dboundary.md)保证。一般轨道上的符号未证，若仅有同一个号，(3) 仍允许体磁点在中间角度偏离端点形状。即使 (4)、(5) 全部成立，也还需控制高阶磁矩及不同固定端间的慢漂移。

