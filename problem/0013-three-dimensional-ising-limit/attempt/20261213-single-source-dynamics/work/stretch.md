# 降温零场正相的拉伸指数矩

沿用[降温正支](ordered.md)的记号、温度和全部候选前提。增加 t1 的[磁场解析传播](../../20261212-ising-cft-independent/propagate.md)、[有平面时的混合](../../20261212-ising-cft-independent/planes.md)（只取无钉扎）、[稀有事件 (3)](../../20261212-ising-cft-independent/rare.md)。固定实际磁切线的原列，$I\Subset(0,\infty)$，$A<\infty$。对任一 $0<p\le1/3$，存在 $\eta>0,K<\infty$ 使充分大 $R$ 时

$$
  \boxed{\quad
    \sup_{t\in I,\ 0\le s\le A}
     \int e^{\eta |z|_\infty^p}\,(C_R+B_R)(t,s)(dz)\le K .
    \quad}                                                         \tag{1}
$$

$s=0$ 取正相。因而[降温正支 (15)](ordered.md)允许乘上任意固定多项式权。以[热容稿](capacity.md)的同一远端上盖，热热核在单位球外亦然。特别，严格降温一侧不再缺任意固定阶的空间矩。这里没有推得指数质量下界。

困难在于[五点稿 (5)](triangle.md)只给正的热导数的上盖。以下只在远处开启微弱磁场，压低响应。磁场切换过程热磁响应所能损失的量，按对温度积分的五点式计价，只需用**同样远处**的磁磁响应乘微弱场强度来付。空间权的增长率从零开始随降温提高，用来吸收时间端点。

## 1　核与分区加场

格上仍用 $x,y,z$ 标站，写 $r(x)=|x|_\infty/R$，$dx$ 表 $R^{-3}$ 乘计数测度。真实场是 $h_i=u_R s_i/R^3$。对有界非负表 $\mathbf s$，记

$$
 \begin{aligned}
 c_{\mathbf s}(x,y)&=u_R^2 C_{xy}, \qquad
 b_{\mathbf s}(x,z)=\frac{u_R\lambda_R}{3}\sum_{j=1}^3 b_x^{z,z+e_j},\\
 d_{\mathbf s}(x,y,z)&=\frac{u_R^2\lambda_R}3
             \sum_{j=1}^3\partial_{J_{z,z+e_j}} C_{xy},\qquad
 c_t(y)=c_{\mathbf0}(0,y).
 \end{aligned}                                                     \tag{2}
$$

右侧用[五点稿](triangle.md)的未缩放量，温度始终为 $J=\beta_c+t\lambda_R/(3R^3)$。取略扩大后的降温正紧段。令 $U_t$ 为偶的非负核，可取 $Kc_t$ 加上在 $r\le1$ 支撑的 $K u_R\lambda_R p_l g_l$，其中 $l=1\vee |x|_\infty$，$K$ 足够大。于是

$$
 \begin{aligned}
 &0\le c_{\mathbf s}(x,y)\le c_t(y-x),\qquad
   0\le b_{\mathbf s}(x,z)\le U_t(z-x),\\
 & b_{\mathbf s}(x,z)\le K c_{\mathbf s}(x,z)\qquad (r(z-x)>1),\\
 &d_{\mathbf s}(0,y,z)\le
        K[ U_t(z)c_t(y-z)+U_t(z-y)c_t(z)],\\
 &\int(c_t+U_t)\le K .
 \end{aligned}                                                     \tag{3}
$$

第一、二行按[降温正支 (5) 的证明](ordered.md)逐端在小盒内应用，端块上盖允许非齐次有界场，另用 GHS。第三行用[五点稿 (5)](triangle.md)，分母 $u_Rm_z$ 由正相下界与单调性一致离零。最后一行用短距滑动幂和正支总量界。下文只对实表用 (3)。

统一加一层 $v>0$ 底场时，有

$$
 \partial_t c_{\mathbf s}(0,y)=\int d_{\mathbf s}(0,y,z)\,dz,\qquad
 \frac{d}{dq} b_{\mathbf s+q\mathbf1_E}(0,z)
     =\int_E d_{\mathbf s+q\mathbf1_E}(0,y,z)\,dy.                    \tag{4}
$$

此处 $E$ 为任意站集。先固定 $R,v$，由 t1 [解析传播 (2)](../../20261212-ising-cft-independent/propagate.md)局部连接导数与绝对求和可得，短距热二次扣除在磁导数中消失。所用外场表在下文都是常数加有限区改动，正场无限体积也可先在全格齐次正场作有限换律。$v\downarrow0$ 一律在完成不等式后做，不要求第三阶导数到边界有绝对上盖。

## 2　远区正场内的穿透深度

令 $E=\{r>L-H\}$，$2\le H\le L/2$，$0<v\le1$，$0<s\le1$。有

$$
  \int_{r(z)>L} c_{v+s\mathbf1_E}(0,z)\,dz
             \le K s^{-2}(1+L)^3 e^{-c sH}.                       \tag{5}
$$

下证 (5)，常数不依赖底场。考虑 $w$ 在右半平面时的函数

$$
  f(w)=
    \left.\partial_\xi u_R\langle\sigma_0\rangle_
     {v+w\mathbf1_E+\xi\mathbf1_{\{r>L\}}}\right|_{\xi=0}.
$$

实正轴上它正是左端，导数识别如 (4)。由多变量 Lee–Yang，在固定实温度上，被求导函数在 $\Re w>0,\ |\xi|<\Re w$ 内实部为正。具体可在有限自由盒作，再以正规族传递，如 t1 [实键上的磁导数](../../20261212-ising-cft-independent/propagate.md)。基点 $w=1,\xi=0$ 的正实值一致有界，由单调性和齐次正场磁化上盖。对任意固定 $D$，沿 $\xi=0$ 用右半平面 Schwarz，在 $|w|\le D$ 得上盖 $K_D/(\Re w)$，再在 $|\xi|\le\Re w/2$ 上用圆盘 Schwarz，损失至多固定倍。故

$$
                |f(w)|\le K_D(\Re w)^{-2}\qquad (|w|\le D).
$$

存在固定实段 $[W,2W]$，$W>4$，在该段

$$
         c_{v+w\mathbf1_E}(0,z)\le K e^{-c(r(z)-L+H)}
                          \qquad(r(z)>L).                           \tag{6}
$$

说明大场选择。在 t1 [平面混合 (1)–(2)](../../20261212-ising-cft-independent/planes.md)改用小二幂尺度 $l\asymp\epsilon R$，如 t1 [参考正场的选取](../../20261212-ising-cft-independent/propagate.md)。也可精确地在 $R$ 以下的二幂上由小向大，第一次使 $W u_R l^3/(R^3 u_l)\ge1$。按 t1 [单位及滑动幂](../../20261212-ising-cft-independent/input.md)，相邻档比值有界，故 $(v+w)u_R l^3/(R^3 u_l)$ 在固定 $[1,B]$，$B$ 不依赖 $W$。对固定 $W$ 有 $l\asymp_W R$，且 $W$ 充分大后 $l/R$ 可一致任意小。于是 $t\lambda_R l^3/(R^3\lambda_l)$ 可压到该混合稿要求的 $\delta$ 以下。若原单位只沿给定列选取，辅助尺度取同稿允许的可比单位即可。这里局部混合只需图表上的统一比较。

为保留 (6) 两枚端点的 $g_R$ 因子，取原点半径 $\epsilon' R$ 的小盒 $Q$，$\epsilon'$ 固定充分小。按 t1 [稀有事件 (3)](../../20261212-ising-cft-independent/rare.md)，自 $z$ 到原点的分歧实连接概率至多 $K g_R$ 乘从 $z$ 到 $Q$ 的实连接概率。后者分成正负两种分歧色。给两份自旋后，正路可用独立取边随机数实现，对第一份递增、第二份递减。因此把 $Q$ 在第一份全钉正、第二份全钉负可上盖正路概率，负路交换。钉后各自未接 $Q$ 的分歧实簇仍公平着色，故正路至 $z$ 的概率等于两种钉扎下 $z$ 的磁化之差的一半。这一步可先在有限盒进行。$z$ 周围半径 $(r(z)-L+H)R/2$ 内为共同齐次强正场且不见 $Q$，由刚选的平面混合单站版，磁化差至多 $K g_l e^{-c(r(z)-L+H)}$。有界距离也可用小盒投影。由 $g_l\asymp_W g_R$ 和原协方差为分歧实连接概率的两倍得 (6)。

因此实段上 $|f|\le K(1+L)^3 e^{-c H}$。取 $D>4W$，在 $\Re w>s/2,\ |w|<D$ 中挖去这条实段。从 $w=s$ 看，实段的调和测度至少为 $c s$。例如在以 $s/2$ 为中心半径二的右半圆内，先到达圆弧中央三分之一的概率至少为 $c s$，用圆盘 Poisson 核作奇延拓即可。该弧到实段的命中概率有一致正下界，可在较小固定域内比较。两常数定理给 (5)。特别，这里无需把零场视为全纯区内点。


## 3　热磁尾换成磁磁尾，只退让一个缓冲宽度

记 $F_t(L)=\int_{r>L} c_t$，$B_t(L)=\int_{r(z)>L} b_{\mathbf0}(0,z)\,dz$。有固定 $K,j,c,H_0$，使 $H_0\le H\le L/2$ 时

$$
     F_t(L+H)\le K B_t(L)+K(1+L)^j e^{-cH^{1/2}} .                 \tag{7}
$$

细化[降温正支 (10)](ordered.md)。沿用 t1 [磁化率 (3)–(6)](../../20261212-ising-cft-independent/susceptibility.md)的粗胞 $B_i$、五倍胞 $B_i^*$、分歧实簇 $C$、同号连壁簇 $G$ 与 $w_C(i),w_C^*(i),w_G(i)$，$k$ 为该稿固定的大数。由该稿 (4) **证明中的连通集事件**和[连壁控制 (1)](../../20261212-ising-cft-independent/animal.md)，对任一根胞，除概率 $K e^{-c n^{1/2}}$ 外，其每个 $n$ 胞连通集 $\mathcal A$ 同时满足

* 对一切分歧实簇，$\sum_{i\in\mathcal A} w_C(i)\le K n$。
* 至多 $n/4$ 个胞有 $w_G(i)<m_*/2$，至多 $n/4$ 个胞过薄。

此处把原稿指数 $1/4$ 换成 $1/2$，仅改连壁控制稿的填洞计数。在其[有限洞证明](../../20261212-ising-cft-independent/animal.md)中，大小在 $[q,2q)$ 的坏星分量连洞体积由原粗界 $Cq^3$ 改用 $C q^{3/2}$，见 t1 [偏差稿的投影证明](../../20261212-ising-cft-independent/droplet.md)。若连通集命中至少 $\delta n$ 个扩大坏点，则某一二幂档命中不同分量的填洞至少 $j=\lceil c_0\delta n/q^2\rceil$ 个，否则合计不超过 $C c_0\delta n\sum_q q^{-1/2}$，矛盾。原计数给
$$
  [C(1+n/j)^3 q^3(C_0^2\zeta)^q]^j\le e^{-c q j}
$$
因为 $n/j\le C_\delta q^2$，可预选 $\zeta$ 充分小。$qj\ge c_\delta\max(q,n/q)$，求和给出新指数。其余误差本为普通指数。

过薄沿用该稿定义。各事件都在固定根的全部连通集上取并，故可对下述随机选择使用。

将磁磁尾的起点在第零胞平均。终点所在胞的中心物理半径大于 $L+H-O_k(1)$。对每个命中第零胞的 $C$，将其命中胞中**中心半径大于 $L+H/3$** 的部分分成最近邻连通分量。只保留触及上述终点范围的分量。每个分量大小 $n\ge c_k H$，且有一枚根胞在内截面外 $O_k(1)$ 的壳中，因为 $C$ 还命中第零胞。这样的根至多 $K(1+L)^2$ 枚。对满足上面两项的分量，每个胞都有 $C$ 走出其五倍胞的路径，故至少一半的胞同时有 $w_C^*(i)\ge\epsilon_0,\ w_G(i)\ge m_*/2$。于是

$$
   \sum_{i\in\mathcal A}w_C(i)
              \le K\sum_{i\in\mathcal A} w_C^*(i) w_G(i).
$$

乘 $w_C(0)$，加总、取期望，如磁化率稿 (5)–(6) 逐胞改为热磁协方差。所有用到的胞中心都在 $L+H/3$ 外，平移损失只有 $O_k(1)$，大于 $L$ 的限制保留。此处 $b_{\mathbf0}(0,z)$ 是把键放在 $z$，原稿将键放在原点，两者平移后仅差位移取负。

异常分量按大小 $n$ 处理。它们全部落在中心半径 $O_k(1+L+n)$ 内。此范围对所有 $i$ 的 $\sum_C w_C(0) w_C(i)$ 之和有 $L^2$ 范数至多 $K(1+L+n)^3$，仍用磁化率稿 (5) 之前的条件公平符号估计。由根数并界、Cauchy 及对 $n\ge c_k H$ 求和，得 (7) 的余项。特别无需假设切出的分量与第零胞读数独立。

## 4　时间加权的局部损失

对 $[a,b]$ 在扩大紧段内，$w(t)\ge0$ 为 $C^1$ 非减函数，令 $G_t(L)=\int_{r>L}(U_t*c_t)$，卷积用 $dx$。则

$$
\begin{aligned}
  \int_a^b w(t) F_t(L+H)\,dt
  &\le K s\, w(a) F_a(L-H)\\
  &\quad+K s\!\int_a^b
           [w'(t) F_t(L-H)+ w(t) G_t(L-H)]\,dt\\
  &\quad+K(1+L)^j\left(e^{-c H^{1/2}}+s^{-2}e^{-c sH}\right)
                                    \int_a^b w(t)\,dt .
\end{aligned}                                                       \tag{8}
$$

取 $v>0$，$0\le q\le s$，场为 $\mathbf s=v+q\mathbf1_E$，$E$ 同 (5)。对固定 $y$，由 (4) 得

$$
   -\int_{r(z)>L}d_{\mathbf s}(0,y,z)\,dz
    =-\partial_t c_{\mathbf s}(0,y)
        +\int_{r(z)\le L}d_{\mathbf s}(0,y,z)\,dz .
$$

乘 $w(t)$ 在 $t$ 上积分。第一项分部积分，舍去非正的终点，余下以 (3) 的零场磁磁核上盖。第二项用 (3) 的正向上盖，再扩大 $z$ 到全体。将 $y$ 限于 $E$ 并积分，最后对 $q$ 积分，用 (4) 左边正好给出

$$
 \int_a^b w(t)\int_{r(z)>L}
      [b_{v}(0,z)-b_{v+s\mathbf1_E}(0,z)]\,dz\,dt .
$$

右侧是 (8) 的头两行，常数可调。新场项用 (3)、(5)。原场项令 $v\downarrow0$，逐点极限及 (3) 支配即可。最后用 (7)。关键是在 $y$ 上先保留远区限制，若一开始加齐次场，第一行与 $w'$ 项就会损失位置权。

## 5　从零开始增长的空间权

分两轮做，第一轮只取 $p=1/10,\ s=L^{-2p}$，第二轮取 $p=1/3,\ s=L^{-p}$，均用 $H=L^{1-p}$。以下 $L\ge L_0$ 足够大。(8) 最后一行系数至多 $K e^{-cL^p}$，因为两轮都有 $H^{1/2},sH\ge L^p$，必要时缩小 $c$。取 $0<\alpha\le1$ 充分小使 $\alpha(b-a)<c/2$，$T=\alpha(t-a)$，$N>L_0$。写

$$
   \begin{aligned}
   P(r)&=(r\wedge N)^p,\\
   V(t)&=1+\int e^{T P(r(y))}c_t(y)\,dy,\\
   Y(t)&=\int P(r(y)) e^{T P(r(y))}c_t(y)\,dy .
   \end{aligned}
$$

对每个 $L\in[L_0,N]$ 用 (8)，取

$$
   w(t)=w_L(t)=\partial_L(L^p e^{TL^p})
       =p L^{p-1}(1+TL^p)e^{TL^p}.
$$

在 $L$ 上积分。左侧至少为 $c\int_a^b Y(t)\,dt-K$。确实若终点半径为 $r$，令 $L_+$ 由 $L_++L_+^{1-p}=r$ 确定，在有效区间 $L$ 的上端为 $N\wedge L_+$，其 $p$ 次幂与 $P(r)$ 相差有界。$N\wedge L_+$ 对有贡献的充分大 $r$ 也与 $r\wedge N$ 可比。下限的固定费用由总量上盖吸收。右侧出现的 $L_-$ 由 $L_--L_-^{1-p}=r$ 给出，在 $L\ge L_0$ 的大根上同样只差有界的 $p$ 次幂。故

$$
 \begin{aligned}
 \int_{L_0}^N\mathbf1_{\{r>L-H\}} s w_L(t)\,dL
       &\le K\,[e^{TP(r)}+\ell(r)],\\
 \int_{L_0}^N\mathbf1_{\{r>L-H\}} s\,\partial_t w_L(t)\,dL
       &\le K\alpha [1+P(r)e^{TP(r)}].
 \end{aligned}
$$

第一轮 $\ell=0$，第二轮 $\ell(r)=\log(2+r)$。第一轮可将指数提出，用 $s=L^{-2p}$ 积掉第一项的 $pL^{p-1}$，而含 $T$ 项直接由 $\partial_L e^{TL^p}$ 上盖。第二轮的第一项在 $TL^p\le1$ 时积掉 $K/L$，其余均由 $K\partial_L e^{TL^p}$ 上盖。第二式用 $s\partial_t w_L\le2\alpha w_L$。第一轮结束后在略扩大紧段上已得 $p=1/10$ 的结论，故第二轮中 $\ell$ 对 $c_t,U_t$ 及其卷积的积分均一致有界。于是 (8) 的起始项一致有界。卷积项用 $e^{TP(r)}$ 的次乘性和 $U_t$ 的形式，至多 $K\int_a^b V(t)^2\,dt$。余项一致可积。得到

$$
   \int_a^b Y(t)\,dt \le K+K\alpha\int_a^b Y(t)\,dt
                                  +K\int_a^b V(t)^2\,dt .           \tag{9}
$$

常数取为对 $\alpha\le1$ 一致，选 $\alpha$ 小吸收。另一方面[降温正支 (12)](ordered.md)给

$$
        V(b)\le V(a)+\alpha\int_a^b Y(t)\,dt
                                  +K\int_a^b V(t)^2\,dt.
$$

用时变权时可先在齐次正场以有限 $N$ 求导，再依 (3) 总量界令正场下降至零。由 (9)，$V(b)\le K_1+K_1\int_a^b V(t)^2\,dt$，$K_1$ 与区间起点、终点、$R,N$ 无关。每个固定 $N$ 时 $V$ 有界可测，比较标量积分方程即得 $b-a\le(2K_1^2)^{-1}$ 时 $V(b)\le2K_1$。对目标紧段中每个 $b$，都向左退同一个小正长度取 $a$，送 $N\to\infty$，再用 (3) 即得 (1)。

本证明的两个损失分开出现。式 (7) 用了填洞后的连通集计数，式 (5) 在正场趋零时损失线性的指数率。即使改善前者，若只知道 (5) 的绝对值上盖，缓冲宽度仍要增长。要逼近普通指数矩，值得寻求正场对进入远壳的分歧事件的**相对**抑制。

