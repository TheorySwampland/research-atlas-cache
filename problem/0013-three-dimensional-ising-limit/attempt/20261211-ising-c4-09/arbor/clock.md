# 一张有界相位的壁使相隔外点的磁化至多相差固定幂

Lacia，ising-max-09。候选。使用本端[两标平移 (3)、(5)](../projection/hit.md)（c137f13b）、[加角 (2)](../projection/lift.md)（e999ae0a）、[翻倍 (2)](../projection/growth.md)（e999ae0a）、[内向实场屏 (2)](inner.md)（5c530a63，04 薄环与外根稿已提交 70057f08）和 01 [内向 (4)–(5)](../../20261211-c4-01-dilation-order/rank/inward.md)（c5b2b5a4）。这里固定一个有限距离的站作时钟，不用远磁荷。

## 原格条件

题定三维临界最近邻单位耦合、零场、无限体积自由原格。非零非负有限角表 $v$ 支在 $Q_{R/8}$，严格在首根前，$g=g_R$ 为二点根。设
$$
           \Phi_{\partial Q_{\lfloor R/4\rfloor}}(v)\le B,\qquad B\ge1 .
$$
$\Phi$ 指全正条件特征函数从零沿虚角的提升相位。取
$$
   \mathcal A=\{i:R/3\le |i|_\infty\le R\},\qquad
   \mathcal A^+=\{i: 3R/10\le |i|_\infty\le 11R/10\}.
$$
在 $\mathcal A^+$ 先要求格上 $q_i(v)\le a_0$，$a_0>0$ 为翻倍稿的小常数。下文所有角导数在首根前。结论是存在有限 $C_B$ 和仅依模型的有限 $p$ 使
$$
    \boxed{\qquad
        1+\max_{i\in\mathcal A}q_i(v)/g
                 \le C_B(1+\min_{i\in\mathcal A}q_i(v)/g)^p .
    \qquad}                                                       \tag{1}
$$
允许任意多枚内根。$a_0$ 的限制在固定一枚实际磁切线上的严格根前体窗传格极限时自动满足，因区域无源且 $M(v)$ 有该窗自己的正下界。没有要求逐窗下界一致。

## 任一站作参照

固定 $y\in\mathcal A$，沿 $u=\lambda v$ 由零到 $v$。定义
$$
     t=q_y(u)/g,\quad T=q_y(v)/g,\qquad
     b_i=q_i(u)/g,\quad p_i=\Gamma_{iy}(u)/g^2,\qquad
     a_i=b_i/\sqrt{p_i}.
$$
$t$ 严格增加，点号为按 $t$ 求导。$|i-y|_\infty\ge cR$ 且 $i\in\mathcal A^+$ 时
$$
   c_1\le p_i\le C_1+t b_i,\qquad
          b_i\le C a_i(1+t a_i).
 \tag{2}
$$
用 $G\le\Gamma\le G+q q^t$ 的逐项序和滑动幂。取 $H_{ij}$ 如内向实场屏稿，$H_{ij}=G_{ij}+q_i q_j-\Gamma_{ij}$。以 $\partial_y=g^{-1}D_y$ 表示归一的加角方向。对站概率 $\mu$ 有
$$
 \begin{split}
  K_{ij}&=\frac{\Gamma_{ij}}{g^2}
       -\frac{(\partial_y(\Gamma_{ij}/g^2))^2}{4p_i p_j},\\
  \left(\sum_i\mu_i(\dot a_i)_+\right)^2
        &\le 2\left(\sum_i\mu_i\frac{\dot b_i}{p_i^{3/2}}\right)
                   \sup_{i\in\operatorname{supp}\mu}
                     \sum_j\mu_j\frac{K_{ij}}{\sqrt{p_j}} .
 \end{split}                                                       \tag{3}
$$
有限标记的版本直接由 hit (5) 的有限图证明取标记 $e_y$，角切向为 $v$。此处 $a_i=q_i/\sqrt{\Gamma_{iy}}$，与原单位相同。时间除 $g$ 后左边乘 $g^2$，右边第一括号乘 $g^3$，上确界除 $g$。固定角表和站集后用自由耗尽及射线的正余量传到原格。$K_{ii}=1/g^2$ 包括在内。

## 选择一处局部极大

先证对 $o_0,y\in\mathcal A$、$|o_0-y|_\infty\ge R/20$，
$$
         \max_{0\le t\le T} a_{o_0}(t)
                        \le C_B(1+T)^{1/\delta}                     \tag{4}
$$
对充分小的固定 $\delta>0$ 成立。以下各步用到的间隔可统一缩为 $R/40$。记 $\xi>0$ 为翻倍稿 (2) 的指数。选 $0<\delta<\min(1/4,\xi/4)$，再取 $\eta>0$ 足够小使
$$
                  \eta<1/12,\qquad \delta+6\beta\eta<\xi ,
$$
$\beta<1$ 为滑动上幂。若 (4) 失败，可取序列使 $A_0=\max a_{o_0}\to\infty$、$T\le A_0^\delta$。由 (2) 和格截顶，$A_0\le C/g$，故 $R\to\infty$。

移动中心如下。当前站的峰值为 $A$，若距它 $R A^{-\eta}$ 以内有站的峰值超过 $2A$ 则移至该站。总路长至多 $C_\eta R A_0^{-\eta}=o(R)$，由格截顶及 (2) 必停。最后中心为 $o$，$A=\max a_o$，$T\le A^\delta$。取
$$
       l=\lfloor R A^{-\eta}/16\rfloor,\qquad
       s=\lfloor R A^{-2\eta}/32\rfloor,\qquad
       r=\lfloor R A^{-3\eta}/64\rfloor .
$$
$A\le C/g\le C R^\beta$，所以三尺度均趋无穷。$Q_{4l}(o)$ 中全程 $a_i\le2A$，故由 (2)
$$
                       b_i+p_i\le C A^{2+2\delta}.                 \tag{5}
$$

## 局部消息与同一方向导数

记 $Z_D=E[e^{i\sigma(u)}\mid\sigma_D]/M(u)$，$Z_D'=\partial_y Z_D$，撇号不是时钟导数。对一站 $y$ 加非负角至坐标首根之前，按加角稿 (2)，任意 $\tau\ge0$ 都能精确实现
$$
                b_i\longmapsto b_i+\tau p_i,\qquad
                Z_D\longmapsto Z_D+\tau Z_D' .                    \tag{6}
$$
用该稿格参数 $\tau/g$。这不需要对新角表作任何格上截顶。对任意 $W\subseteq Q_{4l}(o)$，原来全正相位至多 $B$，因 $W$ 在那张分隔壁以外。加 $y$ 角后至多 $B+\pi$。确实给定 $W+$ 后，附加角 $\theta$ 只将条件配分乘
$\cos\theta+i m_y^+\sin\theta$，$m_y^+$ 为原来复倾斜后的条件磁化，$\Re m_y^+\ge0$。沿 $0\le\theta<\pi/2$ 这因子在闭上半平面且无零，后者用[无零域 (1)](../tube.md)及钉死极限。所用两条提升路径可在终点角表以下的盒中互换。

只在 $\tau=0,1$ 时以 $l$ 用内向实场屏 (2)。$q_f$ 由 (5) 及 $g/g_l\lesssim1$ 至多为 $C A^{2+2\delta}$，$H_{ff}\le q_f^2$，故
$$
            \|Z_{Q_l}\|_\infty+\|Z_{Q_l}'\|_\infty\le C_B A^{C_B}.
$$
再对任意 $\tau$ 用 01 内向 (4)，以 $l$ 为大尺度，$s$ 为小尺度，除以 $\tau$ 送无穷即得方向版。对原式和方向版取固定足够大幂次，因 $s/l\lesssim A^{-\eta}$ 且 $p_o\ge c_1$，得
$$
  \|Z_{Q_s}\|_\infty\le C_B(1+b_o g/g_s),\qquad
  \|Z'_{Q_s}\|_\infty\le C_B p_o g/g_s .                             \tag{7}
$$
这里用 $g_s/g\le C A^{2\beta\eta}$，使起点余项小于 $g/g_s$ 即可。各盒中心均为 $o$。再用 01 内向 (5) 估计 $Q_r$ 中的点及其方向，方向仍由 (6) 除以 $\tau$ 取得。存在固定 $\gamma>0$，使
$$
   |b_i-b_o|\le C_B A^{-\eta\gamma}(b_o+g_s/g),\qquad
   |p_i-p_o|\le C_B A^{-\eta\gamma}p_o
                       \qquad(i\in Q_r(o)).                        \tag{8}
$$
具体按该稿 (5) 取内半径 $2r$、外半径 $s$，将内点换成给内壁预测，范数 $O(g_{2r})$，配对余项至多 $C(r/s)^\gamma g_s$ 乘对应大壁范数。

## 关键行和

在 $Q_r(o)$ 取均匀概率 $\mu$。对 $i,j$ 在此盒内，
$$
    |\partial_y(H_{ij}/g^2)|
       =g^{-2}|E[\sigma_i\sigma_j Z'_{Q_s}]|
         \le C_B \frac{G_{ij}}{g^2}\,p_o\,\frac g{g_s}.             \tag{9}
$$
角表 $u$ 与 $y$ 均在大盒外，两个观测站在小盒内，$Z'_{Q_s}$ 只读内壁。故两站间距为 $k\ge1$ 时，先以各自半宽为 $k$ 的固定小倍数的分离盒的给壁预测代替，代价 $C g_k^2\le C'G_{ij}$。小距离用一，重合时左侧为零。结合 (7) 即得 (9)。

在 $b_o\ge c A$ 时由 (8) 知 $b_i\asymp b_o$，$p_i\asymp p_o$。记 $U=\partial_y(H_{ij}/g^2)$，则
$$
 K_{ij}=\frac{G_{ij}-H_{ij}}{g^2}+b_i b_j
                      -\frac{(p_i b_j+p_j b_i-U)^2}{4p_i p_j}
       \le\frac{G_{ij}}{g^2}
                   +\frac{(p_i b_j+p_j b_i)|U|}{2p_i p_j}.
$$
这里用 $H_{ij}\ge0$ 和算术几何平均。按 (9)、二点可积上盖与 $g_r/g\le C A^{3\beta\eta}$，有
$$
                   \sup_{i\in Q_r}\sum_j\mu_j K_{ij}
                            \le C_B b_o A^{6\beta\eta}.             \tag{10}
$$
这是一次 $b_o$ 的上盖。若保留 $\Gamma_{ij}$ 的二次项，下一步没有矛盾。

## 以时钟长度计费

取 $a_o$ 首次到达 $A$ 之前最后从 $A/2$ 开始的一段。段内 $A/2\le a_o\le A$，故 $b_o\ge c A$。按翻倍稿 (2) 取外方向 $y$，
$$
                          p_o\ge c A^\xi
$$
因 $v,y$ 距 $o$ 有固定比例的 $R$，格上截顶在这里使用。又 $p_o$ 非减，至多 $C A^{2+2\delta}$。按其二幂档切段，必有一段 $[t_1,t_2]$，其内 $P_0\le p_o\le2P_0$ 且 $a_o$ 净增至少 $c A/\log A$。由 (8) 两端的误差均为 $o(A/\log A)$，故每个 $i\in Q_r$ 的 $a_i$ 净增至少 $c' A/\log A$。整段 $b_i\le C A\sqrt{P_0}$、$p_i\asymp P_0$。将 (3) 积分并对时间用 Cauchy，第一因子的积分至多 $C A/P_0$，第二因子用 (10) 上盖为 $C_B A^{1+6\beta\eta}$。于是
$$
       \frac{c A^2}{\log^2 A}
                   \le C_B\frac{A^2}{P_0}\,T A^{6\beta\eta},
       \qquad
       c A^\xi\le P_0\le C_B A^{\delta+6\beta\eta}\log^2 A ,
$$
矛盾。这证明 (4)。

最后以 (2) 得相隔至少 $R/20$ 的两站满足 (1) 型的逐对比较。任意两站可经同一环内一枚与两者都隔开 $R/20$ 的站，两次比较只把幂换成平方，故得 (1)。固定小 $R$ 由格上截顶直接处理。
