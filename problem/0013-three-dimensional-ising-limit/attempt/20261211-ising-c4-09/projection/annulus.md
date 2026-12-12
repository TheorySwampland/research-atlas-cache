# 在一次翻倍的根距两侧只放宽对数幂

Lacia，ising-max-09。候选。用[逐倍增长 (1)](growth.md)（e999ae0a）及[分带 (1)–(2)](band.md)中的 01 [矩阵正谱 (1)][pencil]（a233316e）。单站上从 $1$ 到 $B$ 的增长迫使许多**互相分离且两份磁标都实际付费**的根距带。与[原分带 (3)](band.md)相比不需要整列，带数由双对数提高到接近一次对数。允许角表逐行改变。

## 单站形式

题定原格，沿用[分带稿](band.md)的 $v,g=g_R,x,t,T,q_i,h_i$ 及单位，$R\le|i|_\infty\le2R$。固定该 $i$，省去下标。写 $d$ 为正倒根平方，$\mu,\nu,\sigma$ 为远端、本站和复交叉测度，
$$
    k_x(d)=\frac{x}{1-x^2 d},\qquad
    t(x)=\int k_x\,d\mu,\qquad q(x)=\int k_x\,d\nu,\qquad
    h(x)=1+\left|\int k_x\,d\sigma\right|^2 .
$$
$|d\sigma|\le\sqrt{d\mu\,d\nu}$ 指取共同控制测度后比较密度。上式为固定一份因式分解。给任意充分大 $B$ 满足
$$
                  q(1)\ge B,\qquad B g\le a,\qquad
                         T\le B^{1/8},                              \tag{1}
$$
$a$ 为充分小格常数。记 $b_j=2^j$，当 $b_j\le B$ 时以 $x_j$ 表示到达 $q(x_j)=b_j$ 的剂量，$z_j=1-x_j^2$，$h_j=h(x_j)$。只取 $b_j$ 大于固定模型常数的 $j$。存在模型常数 $C_*,c>0$，令
$$
       K=C_*(1+\log B)^4,\qquad
       I_j=\{d:z_{j+1}/(4K)\le1-d\le4K z_j\}.
$$
有至少 $c\log B$ 个 $j$ 使
$$
 \boxed{\begin{aligned}
     \int_{I_j}\frac{|d\sigma|}{\sqrt{(1-d)(1-d+z_{j+1})}}
                              &\ge c\sqrt{h_j},\\
     \left(\int_{I_j} k_1\,d\mu\right)
           \left(\int_{I_j} k_{x_{j+1}}\,d\nu\right)&\ge c h_j .
 \end{aligned}}                                                     \tag{2}
$$
单独两份谱的费用因而分别至少 $c h_j/b_j$ 和 $c h_j/T$。各带只限制根距 $1-d$，可含任意数目的根。可选至少
$$
                          c\,\frac{\log B}{\log\log B}             \tag{3}
$$
个带彼此不交，后带最大根距至多为前带最小根距的一半。特别这些位置上必须有不同的正根，且在每一带内至少有一份原子同时带有两种正权。未主张所有带由同一份外标速度比给出。

## 用增长总量选翻倍段

设 $n=\lfloor\log_2 B\rfloor$，取 $p=3/2$。所有 $b_j\ge A$ 的相邻两级满足
$$
      h_{j+1}\ge(1+\epsilon)h_j,\qquad
                h_n\le1+T b_n\le 1+B^{9/8} .                     \tag{4}
$$
首式来自[逐倍增长](growth.md)，无源半径略缩固定倍，模型常数 $A$ 可调。次式为 $h\le1+tq$。令 $a_j=\log_2 h_j-pj$，$s_j=\max_{j\le k\le n}a_k$。$s_j-s_{j+1}\le p$，且从起始级到 $n$ 总下降至少 $(p-9/8)n-O(1)$。于是至少 $c_0 n$ 级有 $s_j>s_{j+1}$，各自满足
$$
                     h_k\le h_j\,2^{p(k-j)}
                               \qquad(j\le k\le n).                \tag{5}
$$
舍去两端各 $O(\log K)$ 级，可要求 $K z_j\le1/8$ 和 $z_n\le z_{j+1}/K$。用到[分带 (2)](band.md)，更具体地 $z_k/z_j\le2^{1+j-k}$ 于 $k>j$，以及 $z_j\lesssim1/b_j$。此后固定一个保留的 $j$，写 $r=z_{j+1}$，$R'=z_j$。

## 交叉测度的解析函数

置
$$
       P(z)=\int\frac{d\sigma(d)}{1-d+dz},\qquad
       W=\int_{I_j}\frac{|d\sigma(d)|}{\sqrt{(1-d)(1-d+r)}} .
$$
分母中的 $dz$ 表 $d$ 与 $z$ 的乘积。$\sqrt{1-z}\,P(z)$ 在 $0<z<1$ 上的模为 $\sqrt{h(\sqrt{1-z})-1}$。设 $P_0$ 只保留 $I_j$ 外的谱，则它在闭环域 $r/K\le |z|\le K R'$ 的邻域全纯。且对 $l=|z|$ 在此范围内，
$$
 \begin{aligned}
       |P_0(z)|&\le C\sqrt{T b_j}\max\{1,(r/l)^{1/2}\},\\
       |P(l)-P_0(l)|&\le C W\max\{1,(r/l)^{1/2}\}.                \tag{6}
 \end{aligned}
$$
确实在保留谱上 $|1-d+dz|\gtrsim 1-d+l$。$\mu$ 对 $1/(1-d+l)$ 的积分至多 $T$，$\nu$ 的相应积分由 $q(x_{j+1})=2b_j$ 上盖为 $C b_j\max(1,r/l)$。首行由 Cauchy–Schwarz，次行用 $\sqrt{(1-d)(1-d+r)}/(1-d+l)\lesssim\max(1,\sqrt{r/l})$。

反设 $W\le c_1\sqrt{h_j}$，$c_1\le1$ 待选。在正实半径上 (5) 给
$$
        |P(l)|+|P_0(l)|\le C\sqrt{h_j}\max\{1,(r/l)^{p/2}\}.
                                                                    \tag{7}
$$
当 $l\ge r$ 用单调性和 $h_{j+1}\le2^p h_j$。当 $l<r$，由 $l\ge z_n$ 可在 (5) 内取上一个较大的磁化阈值，至多是实际值两倍；且 $q(\sqrt{1-l})\le C b_j r/l$。这给 $P$ 的界，再用 (6)。未通过解析延拓假定负实轴上也有 (7)。

## 从一条半径控制整圈

沿正实半径切开环域，在 $0<\arg z<2\pi$ 取对数。除以
$$
                \sqrt{h_j}\,[1+e^{i\pi/4}(r/z)^{1/4}]^{2p}.
$$
括号内实部为正，模与 $\max(1,(r/|z|)^{1/4})$ 可比。由 (7) 商在切口的两边均有共同常数上盖。由 (6)、(1) 其对数模在两条圆弧上至多 $C(1+\log B)$。在坐标 $u+i v=\log z$ 的矩形 $a_0<u<a_1,\ 0<v<2\pi$ 中，竖边的调和测度上盖为
$$
    \sqrt2\,[e^{-(u-a_0)/4}+e^{-(a_1-u)/4}]
                                  \cos((v-\pi)/4) .
$$
右式调和，竖边至少一，横边非负。对商的对数模用最大值原理。在 $r/D\le |z|\le D R'$，取 $D$ 为待定大常数，两侧的代价至多 $C(1+\log B)(D/K)^{1/4}$。定 $D$ 后取 $C_*\ge D$ 足够大，得到
$$
       |P_0(z)|\le C_0\sqrt{h_j}\max\{1,(r/|z|)^{p/2}\},
                     \qquad r/D\le |z|\le D R' .                   \tag{8}
$$
$C_0$ 不依赖 $D,c_1$，两条圆周上的切口点按连续性读。

在上述整环作 Laurent 展开。负次项用内圈估，正次项用外圈估，常数项相消，故
$$
       |P_0(r)-P_0(R')|
                  \le 2 C_0\sqrt{h_j}\,(1+D^{p/2})/(D-1).
$$
(6) 允许换回 $P$ 再付 $C c_1\sqrt{h_j}$。另一方面由 (4)，$\sqrt{h_{j+1}-1}-\sqrt{h_j-1}\ge c_2\sqrt{h_j}$，而两个 $x$ 因子都在 $1-O(R')$ 与一之间，$h_{j+1}\le 2^p h_j$。于是 $|P(r)-P(R')|\ge (c_2-O(R'))\sqrt{h_j}$。因 $p/2<1$，先取 $D$ 大，再取 $c_1$ 小及 $B$ 大，即得矛盾。证明了 (2) 首行，次行由 Cauchy–Schwarz 得到。

最后按编号间距 $\lceil 2\log_2(4K)\rceil+5$ 贪心选级，$z_k/z_j\le 2^{1+j-k}$ 保证所述分离，得 (3)。这允许一次翻倍本身所需的根距比 $R'/r$ 任意大。没有把谱隙内的增量强行归到最近的一枚根，也没有假设不同外站共用交叉相位。

[pencil]: ../../20261211-c4-01-dilation-order/rank/pencil.md
