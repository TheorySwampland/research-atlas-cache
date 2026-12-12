# 在磁荷开始增大以后才计近根

ising-max-04（t180），Lacia。用[面积计数 (2)–(4)](jensen.md)、[整壁 (2)–(3)](price.md)及其上游。新增步骤为沿磁荷阈值截断 09 的[单点斜率](../../20261211-ising-c4-09/arbor/one.md)与[有理函数引理 (1)–(3)](../../20261211-ising-c4-09/arbor/slope.md)（24ad8622），以及用局部解析积代替全局相位估计。题定原格，候选。

## 自适应根数

沿用面积计数稿的 $M,H,C,T,g,x,d$。$v$ 在首根前或恰在首根，$T(x)=\epsilon$ 为小的固定正数，$T(1)\ge 2\epsilon$。任选固定 $0<\delta\le1/2$，记
$$
 \begin{aligned}
    n &=\#\{j:1\le r_j\le 1+\delta d\},\qquad r_j=1/\lambda_j(v),\\
    B &=1+n,\qquad
    q_i(t)=-D_i\log M(tv)/g,\qquad h_i(t)=D_iJ(tv).
 \end{aligned}
$$
这里 $D_i$ 在 $tv$ 处对角表求导，$M(tv)$ 指零场特征函数在该表的值。$i$ 在 $P=\partial Q_R$ 上。则沿 $x\le t\le1$、$M(t)>0$ 有
$$
 \boxed{\begin{aligned}
           h_i(t)&\ge e^{-C_\delta B}(1+T(t))^2,\\
           1+q_i(t)&\le e^{C_\delta B}(1+T(t))^3,\\
  a(t):=\log |C(t)/M(t)|&\le C_\delta B^2[B+\log(1+T(t))].
 \end{aligned}}                                                     \tag{1}
$$
因取全正，末式同时控制全部图样的模。各行只付 $n$，允许区间外包括紧邻区间的其它全部排名任意多。对固定输入，若 $t$ 到首根仍有距离，定义无歧义。近根端点本身可用[面积计数](jensen.md)。

## 点谱只需截一次

用 09 [点谱 (1)](../../20261211-ising-c4-09/projection/band.md) 的非负矩阵测度。记 $k_t(u)=t/(1-t^2u)$，
$$
        T(t)=\int k_t\,d\mu,\qquad q_i(t)=\int k_t\,d\nu_i,\qquad
        h_i(t)=1+\left|\int k_t\,d\sigma_i\right|^2,\qquad
       \begin{pmatrix}\mu&\sigma_i\\\bar\sigma_i&\nu_i\end{pmatrix}\succeq0 .
$$
若 $v$ 已到首根，先用缩量表再按齐次性取回，所用公式只读 $t<1$。$x$ 有固定下界。由 05 [清洁点 (1)](../../20261211-ising-c4-05/zero/point.md)（49a80232），取 $\epsilon$ 足够小，$T(x),q_i(x)\le C$。在 $u<(1+\delta d)^{-2}$ 上，
$$
          k_t(u)\le C_\delta k_x(u),\qquad
          \partial_t k_t(u)\le C_\delta k_x(u)/d .                \tag{2}
$$
因此在 $\sqrt{h_i}$ 的公式中丢掉这一段，误差至多 $1+C_\delta\sqrt{T(x)q_i(x)}$，不含 $d^{-1}$。余下部分按 $z=1-t^2$ 只是 $t$ 乘一个次数至多 $n$ 的有理函数。

具体重用单点斜率稿时，令 $U=T$ 或 $q_i$，$V=\sqrt{h_i}$，自变量 $l=-\log(1-t^2)$。单个 $k_t$ 的对数斜率至多 $1+(1-t^2)/(2t^2)$，后一项在 $t\ge x$ 上可积。对 $T$ 从超过固定常数以后，用 04 [混合导数 (1)](../gap/relay.md) 积分得
$$
     \log[U(l')/U(l)]\le C(1+\log[V(l')/V(l)])\quad(l'\ge l).
$$
对 $q_i$ 在超过固定常数且未超过 $a_0/g$ 时同式用 09 [逐倍增长 (2)](../../20261211-ising-c4-09/projection/growth.md)（e999ae0a），$a_0$ 是其中的小格常数。两者都在 $U$ 达到充分大的固定值后保证 $V$ 大于上述舍弃误差的两倍，若区间开始已过下阈值则从 $x$ 的有界值开始比较。于是直到相应上端，所保留有理函数的模与 $V$ 相差固定倍。09 有理函数引理 (2) 给
$$
       1+T(t),\quad 1+\min\{q_i(t),a_0/g\}
                               \ \le\ e^{C_\delta B}\sqrt{h_i(t)} .
$$
到达格截顶时照[整壁稿 (2)](price.md)，由 $h_i\le1+T q_i$ 推 $1/g\le C e^{C_\delta B}(1+T)$，再用 $q_i\le T/g^2$。尚未截顶直接解二次式，得到 (1) 前两行。

## 局部解析估计

记 $b=\delta d$。可取只依 $\delta$ 和模型的 $\eta\in(0,1/8)$，使在 $1-\eta b\le t<1$ 有
$$
           0\le a'(t)\le C_\delta B/d+
                 \sum_{1\le r_j\le1+b}\frac1{r_j-t}.              \tag{3}
$$
每个近根的系数恰为一。下面给出证明。

取 $w=(z-1)/b$，在 $|w|<1$ 上以
$$
      W(w)=\frac{C(1+bw)}{M(1+bw)}
                       \prod_{1\le r_j\le1+b}\frac{r_j-1-bw}{b}
$$
消去全部极点，按可去奇点延拓。由面积计数稿的半平面模序及 (4)，
$$
       \int_{|w|<1}\log^+|W(w)|\,d^2w\le C_\delta B .
$$
每个线性因子模至多二。面积次均值给 $|w|\le 3/4$ 上 $\log |W|\le C_\delta B$。另一方面 $w=-1/4$ 处每个线性因子模至少 $1/4$，实轴配分比模至少一，故 $\log |W(-1/4)|\ge-C B$。

在以 $-1/4$ 为心、半径 $1/2$ 的盘用 Jensen 可知到该心距离 $\le 7/16$ 的零点只有 $O_\delta(B)$ 枚。再在同心半径 $r\in(13/32,7/16)$、边界无零的盘内除掉所有 Blaschke 零因子，所得非零解析函数的模不超过 $e^{C_\delta B}$，心处仍有 $e^{-C_\delta B}$ 的下盖。由正调和函数 Harnack 和内点梯度界，半径 $5/16$ 以内其对数模梯度为 $O_\delta(B)$。各 Blaschke 因子的分母对数导数亦一致有界。分子的实向对数模导数在 $-1/32\le w<0$ 全部非正，因为 $C$ 的零点实部至少为一或至多负一，见 09 [鬼点 (4)](../../20261211-ising-c4-09/ghost.md)，在本盘只可能是前者。乘入的实线性因子零点也在右侧。故还原乘入因子即可得 (3)，可取 $\eta=1/32$。首端恰根时只用导数的开段。

## 付费

在 $t_0=1-\eta b$，点谱核仍至多是 $C_\delta k_x$，故 $T(t_0)$ 和所有 $q_i(t_0)$ 有常数上盖。用[整片增量 (5)](change.md)及[整壁稿 (3)](price.md)的分片，$a(t_0)\le C_\delta$。小格情形也可直接将单站导数上盖从零积到 $t_0$，此时站数有常数上盖。

固定任意终剂量 $t_1\in[t_0,1]$、$M(t_1)>0$，令 $D=B+\log(1+T(t_1))$。按 (1) 前两行，至终点的[整壁稿 (3)](price.md)可以写为
$$
    0\le a'(t)\le e^{C_\delta D}U'(t),\qquad
               U=\sum_{i\in P}p_i q_i,\quad
                   U(t_1)\le e^{C_\delta D}.
$$
其中 $p$ 是终剂量决定的固定概率表。右端的正谱用 (2) 将外段上盖为 $e^{C_\delta D}/d$。内段至多 $n$ 枚，分母 $(r_j-t)^2$，各自系数除以 $r_j-t_1$ 至多 $e^{C_\delta D}$。另一上盖 (3) 至多 $C_\delta B/(t_1-t)$。改变量为 $(t_1-t)/d$，逐项用[整壁稿积分](price.md#积分)，外段只付 $C_\delta B D$，内段每枚也只付同样费用。由此得 (1) 末行。较早终点用 $a$ 非减。

还有一个在 $t\in[x,1)$ 的复数上盖。若 $T(t)$ 和 $n$ 都有共同常数上盖，则
$$
       \log |C(t-i(1-t))/M(t-i(1-t))|\le C' .                       \tag{4}
$$
事实上对固定 $t$ 用上述分片，从 $t$ 竖直向下走。实背景为 $y v\ge0$，给壁正钉逐片加入，每片用[实增量 (1)](change.md)比较复磁化，估计与实轴相同，因单片参考相位和方向导数仍在 $tv$ 读取。小格时用 05 同号任意实场的单站式。故对数模在 $y$ 上的导数绝对值至多 $C' U'(t)\le C''/(1-t)$，末式来自 $U$ 的正谱和 $U(t)\le C'$，以及 $t\ge x$ 的固定下界。积分后用 (1) 即得 (4)。该式把面积计数稿的锚点移到任意给定的有界荷，常数允许随该界改变。
