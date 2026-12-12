# 窄带穿孔方差的局部能量上盖

使用 05 [分带总量 (1)–(4)][packing]、[一层 Poincaré 界][layer]、[条件协方差核 (1)][kernel]、[两段比较 (1)、(5)、(7)–(10)][two]、[相对影响 (1)][osc]、07 [格点质量 (1)][mass]、t16v [片迹收敛 (2)][trace]及[小时条件矩 (3)–(4)](clock.md)的候选输入。全在题定原格及其任一实际磁切线上。以下用垂直于真面的坐标表示物理时间，$z=(x,y)$ 是真面位置。$P_s=e^{-sA}$，$\Pi_T$ 表给出开矩形 $T$ **以外**的全部面记录后的条件期望。取严格壁臂指数 $1<p<3/2$。

## 结论

取有限多矩形 $T_a=(x_a-d,x_a+d)\times I_a$，$I_a$ 为任意有界开区间，$|x_a-x_b|\ge2d$。记
$$
        W(z)=\sum_a (1+\operatorname{dist}(z,T_a)/d)^{1-2p}.
$$
则 $W$ 有共同确定上盖。存在固定 $C_1,C$ 使得 $s\ge2C_1 d$ 时
$$
 \boxed{\quad
    \sum_a\|(1-\Pi_{T_a}) P_s F\|_2^2
       \le C\int_0^{C_1d}
                  E_\pi\!\int W(z)\,|D_z P_{s-r}F|^2 M(dz)\,dr .
 \quad}                                                            \tag{1}
$$
$F$ 任意真面二次向量。特别可只取一个矩形，位置权按离矩形的距离衰减。抹去位置权并延长时间积分到 $s$ 即得[分带总量 (1)][packing]的原上盖。证明中的 $1-2p$ 还可换成 $1-\gamma$，$2<\gamma<4p-2$。不需矩形内的单站热浴隙。

## 只在原格展开两层条件投影

每单位长度 $R$ 个格距，$l=\lfloor dR\rfloor$，$N=\lfloor sR\rfloor$，只需 $R$ 足够大。按[分带总量 (3)][packing]在每一条带内以宽度同阶的胞分块，固定个相邻胞并成重抽块 $D$。对删带的均方误差，只需上盖各块删去后的均方误差之和。块直径至多 $C_0 l$，每条带的任一半径 $L\ge l$ 圆盘内至多 $C L/l$ 个块心，固定个边缘截块亦可。$C_0$ 取足够大固定数。取整数 $n_0=\lfloor C_1 dR\rfloor$，$C_1$ 足够大使下文的壁全在 $1$ 至 $n_0$ 层。

先给定零层 $\xi_0$。在任一 $D$ 上改任意记录，对半宽 $4C_0 l$ 的上半盒侧顶壁使用[分带总量 (4) 前的密度][packing]。改变前后的预测差为
$$
            E_0[(K_D-1)F(\xi_N)] ,
$$
$E_0$ 为原上半空间条件期望。$K_D$ 只读该壁的自旋，$E_0 K_D=1$，$0\le K_D\le C$，且可依赖零层和选定改法。以下把这两者固定，直到对这一差的平方取得统一上盖。$F$ 暂为 $N$ 层上的有界局部读数。

上半空间由面序列 $\xi_n$ 按真实原格转移 $\mathcal T$ 给出。令 $\mathcal F_n$ 为前 $n$ 层及零层，刚进入第 $n$ 层时另从近向远依次揭示
$$
            B_j=B_{A_0 2^j l}(o_D),\qquad j\ge0 ,
$$
$o_D$ 为块心，$A_0$ 取足够大固定数。写 $\Delta_{n,j}$ 为给定 $\mathcal F_{n-1}$ 后第 $j$ 个环所产生的条件平均差，首项从未读本层到读完整 $B_0$。各 $D$ 可有不同的格序。它们不需相互正交，以下只对单个 $D$ 内的增量用正交。

令
$$
 \begin{aligned}
   A_{D,j}&=\sum_{n=1}^{n_0} E_0|\Delta_{n,j} K_D|^2,\\
   B_{D,j}^F&=\sum_{n=1}^{n_0} E_0|\Delta_{n,j} F(\xi_N)|^2 .
 \end{aligned}
$$
由于 $K_D$ 在 $n_0$ 层前全部可读，按条件平方鞅的正交差，
$$
       |E_0[(K_D-1)F(\xi_N)]|
                        \le\sum_{j\ge0} A_{D,j}^{1/2}(B_{D,j}^F)^{1/2}.
                                                                    \tag{2}
$$
下文对 $A_{D,j}$ 使用与改法无关的上盖，$B_{D,j}^F$ 本来就不随改法变化。

## 有界壁读数的远环

有
$$
 \boxed{\qquad
            A_{D,j}\le C\,2^{(2-4p)j},\qquad j\ge0 .
 \qquad}                                                           \tag{3}
$$
首档直接用总方差。对 $j\ge1$，令 $K_n=E[K_D\mid\mathcal F_n]$。在已给前 $n-1$ 层及本层 $B_{j-1}$ 后，剩余本层满足[一层 Poincaré 界][layer]。因此
$$
       E_0|\Delta_{n,j} K_D|^2
             \le C\sum_{i\notin B_{j-1}} E_0 |\partial_i K_n|^2 .
$$
$\partial_i$ 是本层站 $i$ 正负值之半差，前各层保持不动。此时 $K_n$ 是有界壁读数的未来预测，另有已经读到的壁记录充当参数。对 $i$ 距块心 $L\ge A_0 l$，参数不读 $i$，剩余壁记录在半宽 $C_2 l$、高至多 $C_2 l$ 的半盒里。按[小时条件矩 (3)](clock.md)的两端壁比较，在原格有
$$
      |\partial_i K_n|
         \le C a_i^*(c n)\,(n/L)^p (l/L)^p,\qquad 1\le n\le n_0 .
                                                                    \tag{4}
$$
这里 $a_i^*(c n)$ 为从本层上方的第一站至半宽 $\max(1,\lfloor c n\rfloor)$ 侧顶壁的磁化振幅，$c$ 充分小。半差只改变第一站外场，故可用该站与剩余有界读数的截断相关。先将第一站投到近壁，再从这张壁向 $c' L$ 传递；另一枚有界读数从 $C_2 l$ 向 $c' L$ 作同样传递。两份近端给 $a_i^*(c n)$ 和常数，两次长段各用任意共同实场赔率与严格自由壁臂，见 [05 两段 (5) 的证明][two] 及 [全记录估计][osc]。两张最外壁可取互离。$A_0$ 远大于 $C_1,C_2$，固定倍的取整不影响估计。本层已经读到的壁点在此计算中视作底面参数，不对它们取协方差。

$a_i^*(c n)$ 只读本层半宽 $c n$ 邻域。无条件平方均值至多 $C n^{-3}$，由 [05 贴壁根 (6)][two]。给定零层全部记录后仍有同一上盖，由 [t16v 相对表 (4)][mix]，因为距离为 $n$，$c$ 充分小。小的固定 $n$ 用振幅有界即可。因此
$$
 \begin{aligned}
     A_{D,j}
        &\le C l^{2p}\sum_{n=1}^{n_0} n^{2p-3}
                            \sum_{|i-o_D|\gtrsim 2^j l}|i-o_D|^{-4p}\\
        &\le C l^{2p} l^{2p-2}(2^j l)^{2-4p}.
 \end{aligned}
$$
得 (3)。这里不向连续切线传递侧顶壁随机变量。

## 预测读数的本层近片

记 $v_n=\mathcal T^{N-n} F$。给出 $\mathcal F_{n-1}$ 后第 $n$ 层的条件律记为 $\nu$。对任意有限片 $B$ 及本层读数 $v$ 有
$$
 \boxed{\quad
  \operatorname{Var}_{\nu}(E_\nu[v\mid\xi_n|_B])
         \le C\sum_i\sum_{k\in B} H_{ki}\,E_\nu|\partial_i v|^2,
             \qquad H_{ki}=(1+|k-i|)^{-2p}.
 \quad}                                                            \tag{5}
$$
证明先用[条件层 Poincaré][layer]，右边只须估计 $\sum_{k\in B}E_\nu|\partial_k E_\nu[v\mid B]|^2$。给出 $B\setminus\{k\}$，剩余层的协方差满足[正梯度核 (1)][kernel]。以站自旋 $\xi_n(k)$ 作第一读数，方差有有限能正下盖。故
$$
  |\partial_k E_\nu[v\mid B]|
         \le C\sum_i H_{ki}\,
                       E_\nu[|\partial_i v|\mid B\setminus\{k\}] .
$$
对已给站将对应项置零，亦可保留其非负上盖。$H$ 的行和有共同上盖，故平方、取均值再求和即得 (5)。该论证允许 $v_n$ 读整层，见[正梯度核的无限层证明][kernel]。

第 $j$ 环的预测增量平方均值至多是给完整 $B_j$ 的条件方差。按马尔可夫性用 $v_n$ 及 (5)，
$$
       B_{D,j}^F\le C \sum_{n=1}^{n_0}
                  \sum_i\sum_{k\in B_j} H_{ki}\,E_0|\partial_i v_n|^2 .
                                                                    \tag{6}
$$

## 求和及传递

在 (2) 中作 Cauchy，按 (3) 取 $\gamma=2p$，有 $\sum_j 2^{\gamma j} A_{D,j}\le C$，故预测差的平方至多 $C\sum_j2^{-\gamma j}B_{D,j}^F$。对各改法按给定块外后的条件律抽样，再对零层平均，预测差的平方均值给出对应重抽方差的两倍。对一条带的所有 $D$ 及 $j$ 求和，对每个 $k$，
$$
       \sum_{D\text{ 在第 }a\text{ 带}}
                  \sum_{j\ge0}2^{-\gamma j}\mathbf1_{\{k\in B_j(D)\}}
                         \le C (1+\operatorname{dist}(k/R,T_a)/d)^{1-\gamma}.
$$
第 $j$ 档至多有 $C 2^j$ 个块心，并且必须 $2^j l$ 达到所需距离的固定倍。结合[分带总量 (3)][packing]和 (6)，左侧各删带误差的格上和有上盖
$$
                 C\sum_{n=1}^{n_0}\sum_i
                     \left(\sum_k H_{ki}W(k/R)\right) E|\partial_i v_n|^2 .
                                                                    \tag{7}
$$
这里已经使用无条件的层平稳性。$W$ 有界因为 $\gamma>2$ 且各带的 $x$ 中心间隔至少 $2d$。

固定所用的有限几何、$s,d$，取高度 $s$ 上有界紧支连续面柱。对 $W$ 的离散卷积可换成 $W(i/R)\sum_k H_{ki}+o(1)$，误差对 $i$ 一致，因为 $H$ 一次可和，$W$ 有界一致连续。$R\sum_i E|\partial_i v_n|^2\le C_{s,d}\|F\|_2^2$ 在 $1\le n\le n_0$ 一致，直接由 [05 热浴 (1)][layer]第一行、有限能和 $\mathcal T$ 的正压缩谱得出。故可在 (7) 中忽略这一卷积误差，$W$ 亦可作紧截断，因给定有限多个有界矩形后 $W$ 在无穷远趋零。

对每个 $r\in[0,C_1d]$ 取 $n/R\to r$，由 [07 格点质量 (1)][mass]，
$$
             R\sum_i W(i/R) E|\partial_i v_n|^2
                \longrightarrow c_*\ E_\pi\int W |D P_{s-r}F|^2\,dM
$$
有固定正标定 $c_*$。若需把时刻从任意取整换为所引稿的固定方式，两份预测的差用刚才的热浴估计，因 $s-r\ge s/2$，$\mathcal T$ 的谱算术给 $R\sum E|\partial_i(v_n-v_{n'})|^2\to0$ 当 $|n-n'|=o(R)$。以 (7) 的一致上盖按层作积分极限。左侧删带预测据[片迹强收敛][trace]传到真面，固定端点可取保持开矩形的内取整，同[分带总量][packing]。一般二次读数按连续柱逼近，两端均连续，右侧只用 $s-r\ge s/2$。这证明 (1)。

[packing]: ../../20261211-ising-c4-05/evolution/packing.md
[layer]: ../../20261211-ising-c4-05/layer.md
[kernel]: ../../20261211-ising-c4-05/evolution/kernel.md
[two]: ../../20261211-ising-c4-05/second.md
[osc]: ../../20261211-ising-c4-05/oscillation.md
[mass]: ../../20261211-ising-c4-07-radial-comparison/review-heat/mass.md
[trace]: ../../20261211-tangent-uniqueness/fk/subplane.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
