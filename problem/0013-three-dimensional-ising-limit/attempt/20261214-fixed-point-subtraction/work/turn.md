# 有限区间的反向漂移只能经过直扫饱和的固定场

延续[直扫 (1)–(4)](sweep.md)、[接触传递 (1)、(5)](transfer.md)、[条带率 (1)](striprate.md)、[净损失 (1)](net.md)至[两只盘 (1)–(6)](twodisk.md)。保留该长链上全部候选前件。以下不把一个固定起点的经验结论用于任意滑窗。

用 $Y_t$ 表原格长度 $e^t$ 处的归一磁律，$K$ 是实际极限集，$F\subset K$ 是伸缩固定点集。记
$$
 \begin{aligned}
  B(t)&=b(e^t)=s(e^t)-ae^t,\\
  y(t)&=e^t L(e^t),\qquad x(t)=e^t i_{\rm lat}(2e^t),\\
  k(s)&=\tfrac{\alpha}{2}e^{-\alpha|s|},\qquad 0<\alpha<1/2,\\
  A(t)&=\int_{\mathbb R} k(s)B(t+s)\,ds,\qquad
  D(t)=A'(t)=\pi\int k(s)[y(t+s)-x(t+s)]\,ds .
 \end{aligned}
$$
可把固定初时以前的 $B$ 延为常数，$x,y$ 同时置零。此后 $x$ 有界，$y\ge0$，$B\le C$，$|B(t)|+\int_0^t y(s)ds\le C(1+t)$ 对正时刻成立。故 $A$ 有统一上界，$D$ 连续，导数式由 $B'=\pi(y-x)$ 得到。

## 1　单条轨道的条件

记 $g=g_{\rm disk}$ 为接触传递稿的下包络。对任一 $X\in K$，若
$$
                  M_X=\int k(s)g(\sigma_sX)\,ds<\infty ,            \tag{1}
$$
则对几乎每个 $R>0$，
$$
  g(\sigma_{\log R}X)\ \ge\ R c_R\ \ge\ R i_X(2R).
                                                                    \tag{2}
$$
其中 $c_R=\sup_{u>0}d_X(R;u,\infty)/u$。如果两端在几乎每处相等，则 $X\in F$。

说明从净损失稿到此式所换的量词。[单切口 (11)](isolated.md)与[压到零面 (1)](vanish.md)需要的级数对几乎每个首半径有限。将首半径在任一紧正区间上积分，第 $j$ 档至多 $C M_X 2^{-j}4^{\alpha j}$。对[统一费用 (6)](budget.md)中任意固定的 $d_0,d_1$ 有
$$
             \mathcal G_X(\rho)
       \le 1+C M_X\max(\rho^\alpha,\rho^{-\alpha})
                               \sum_{j\ge0} 2^{-j}4^{\alpha j}.
$$
故该稿 (7) 成立。[压短一边 (2)](shortside.md)的误差在 $\epsilon=4^{-n}$ 时为 $O_{X,a}(2^{-(1-\alpha)n})$。同样供[带帽 (5)](guarded.md)、[净损失第 1、3 节](net.md)和[第一段 (4)](tile.md)使用。接触传递 (1) 本来就对单条轨道的几乎每个半径成立。几何方面仍只用每个固定场上删去零测例外，先取可数几何表。因而净损失证明所需的尺度级数及消失误差都成立，得到 (2)。若取等，该稿 (1) 给出[取等稿 (2)](equalrate.md)的趋锥条件。由[第一段](tile.md)至[两只盘](twodisk.md)的余下推导在此枚场上使用即可。

## 2　下降列

有
$$
 \boxed{\quad
   \liminf_{t\to\infty} D(t)\ge0,\qquad
   \liminf_{\substack{t\to\infty\\ \operatorname{dist}(Y_t,F)\ge\delta}}
                      D(t)>0 \quad(\delta>0).
       \quad}                                                       \tag{3}
$$
更精确地，若 $t_j\to\infty$、$Y_{t_j}\to X$ 且 $D(t_j)$ 有界，则
$$
     \liminf_j D(t_j)
        \ge \pi\int k(s)
                     [g(\sigma_s X)-i_{\sigma_s X}(2)]\,ds\ge0 .
$$
事实上对每个固定 $s$，由紧倍率换元及[条带率传递](striprate.md)，$x(t_j+s)\to i_{\sigma_s X}(2)$，而 $\liminf_j y(t_j+s)\ge g(\sigma_s X)$。支配收敛与 Fatou 给第一步且 (1) 成立。第二步由 (2) 及换元 $R i_X(2R)=i_{\sigma_{\log R} X}(2)$。若下极限为零，(2) 取等，故 $X\in F$。结合紧性即证 (3)。

称 $D(t_j)\to0$、$Y_{t_j}\to Q$ 的列为饱和列。则 $Q\in F$，且写 $i_*=i_Q(2)$ 有
$$
 \boxed{\quad
   g(Q)=c_1=i_*,\qquad
   \int k(s)\left(|y(t_j+s)-i_*|+|x(t_j+s)-i_*|\right)ds\to0 .
       \quad}                                                       \tag{4}
$$
首式中 $g(Q)$ 恒定，$Rc_R$ 也恒定，故几乎处处的等式足够。又 $(i_*-y(t_j+s))_+$ 逐点趋零且有界，再用 $D(t_j)\to0$ 即得余项。因此对每个固定 $H<\infty$，
$$
     |A(t_j)-B(t_j)|+
         \sup_{|v|\le H}|B(t_j+v)-B(t_j)|\ \longrightarrow\ 0 .       \tag{5}
$$
第一项用 $\int_{|u|}^\infty k(v)dv=k(u)/\alpha$ 和 $|B'|\le\pi|y-x|$。特别，对任意有界的 $v_j$，平移后的列仍饱和，因 $k(s-v_j)\le e^{\alpha|v_j|}k(s)$。

## 3　如能恢复临界值就足够

在前述候选下有如下只问原格饱和列的充分条件。

> 对任一饱和列，$B(t_j)$ 收敛到有限值，只由其固定极限 $Q$ 决定。

**则 C 成立。** 不要求在非固定切线上定义圆盘绝对熵，不要求一般列上 $B$ 有下界。

证明。反设 C 失败。按 [07 消漂移][end]及上游，有非固定极限。在 [02 回归稿 (3)][ret] 的固定小邻域内取 $d>0$，使 $\{X\in K:\operatorname{dist}(X,F)\le d\}$ 包含于该邻域，且有无穷多个正整数 $n$ 满足 $\operatorname{dist}(Y_n,F)\ge d$。后一点按连续时刻向下取整并对小数部分取极限，必要时缩小 $d$。依次记这些整数为 $n_i$。由紧倍率换元，存在 $\tau\in(0,1/3)$，在每个充分晚的 $[n_i,n_i+\tau]$ 上到 $F$ 的距离至少 $d/2$。由 (3)，这些段上 $A$ 至少上升同一正数 $\eta$。

断言其余间隙 $[n_i+\tau,n_{i+1}]$ 上的净跌幅正部趋零。若非，取一列下跌至少 $\epsilon>0$ 的间隙。由 (3) 长度必趋无穷，且可删去两端各趋无穷但足够慢的长度，剩下的区间仍净跌至少 $\epsilon/2$。在这些中段上，到 $F$ 的最大距离趋零，否则以反例点附近的整数点取极限，将有整条双向整数轨道留在小邻域却非固定，违反 [02 (3)][ret]。用紧倍率换元处理实时间。由同稿的短段直径性质，整段直径趋零，故可取子列使整段趋向同一个 $Q\in F$。

在中段取首次及末次 $D\le0$ 的时刻 $u_i,v_i$，其间仍净跌至少 $\epsilon/2$。由 (3) 两列都是饱和列。由所列充分条件及 (5)，$A(u_i)-A(v_i)\to0$，矛盾。故从某处起每次访问及下一间隙合起来至少上升 $\eta/2$，与 $A\le C$ 冲突。

也可把证明读成一个必要反例。若 C 失败，必有两列趋向**同一个**固定 $Q$，各自满足 (4)–(5)，而前列到后列的圆盘余项下降至少同一正数，且所夹的整段都趋向 $Q$。证明只用这两个序列的差，故充分条件还可减弱为此种成对饱和列的下跌正部趋零。下一篇[直臂饱和](saturate.md)给出两列上已能恢复的熵差。独立的圆盘余项仍未恢复。

[ret]: ../../20261211-ising-c4-02-entropy/balance/return.md
[end]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
