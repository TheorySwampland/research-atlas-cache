# 正键环带上的角响应与全律选择

使用[接线 (5)](wire.md)、[弯曲正窗 (1)–(3)](curve.md)、[弱减键 (1)–(2)](bond.md)及所列候选输入。无须独立副本，所有图只改动同一张原格的有限条最近邻边，零场，键强可全取严格正。下文给出完整 C 的一个等价检验，其中排除慢漂移的方向用 07 端[球面共轭稿](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)与[全格距换算](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)的候选前提。**待证的是角响应的次线性上界。**

## 真实二点

对任何只作上述局部改动的图 $G$，$W_G$ 为相对于临界原格的归一密度。取站镜 $x_3=0$，$T_0=(\sigma_{e_3}-\sigma_{-e_3})/2$。记
$$
       M_G=\ell(\sigma_0 W_G),\quad
       D_G=\ell(T_0 W_G),\quad
       N_G=\mathcal D_3(T_0 W_G).
$$
$N_G$ 只在 $G$ 关于站镜对称时用。例如 $D_G$ 是改图上中心两邻点与同一远点的二点半差，除以原格的中心远点二点后令远点趋无穷。$N_G$ 用原格对应的竖向二点半差作分母，远点取正竖轴。$M_G$ 是通常磁二点的远端倍率。没有对改图重新定义临界点。

每个环带取一种图，另配一对上下弯曲的版本。

* $H$ 取[正磁窗的接线图](wire.md)。用一枚固定非负非零面窗 $f$，支撑避开中心，取幅度充分小使 (5) 中 $n_0(H_0)>0$。未弯曲图的接线在真面，另外两张图取高度 $\pm\delta|z|^2$。$z$ 为该环的物理水平坐标。每个模板均只在固定紧环带内改动。
* $C$ 取[方片减键](bond.md)，$u=\delta^2$，另外两张图中的每条边移到自己的抛物型高度。这里字母 $C$ 只用来标记减键环。

取给出同一实际切线的任一原格半径列。在该列上选接线段数缓慢趋于无穷，使[接线 (5)](wire.md)的三个收敛成立，允许先取子列。对每个固定小 $\delta$，再为减键环取子列使三个有界量收敛。记两类单环的极限为
$$
         (m_i,n_i,a_i)=\lim_R\left(
              M_{G_i},N_{G_i},
              -\frac{R}{4\delta}(D_{G_i^+}-D_{G_i^-})\right),
                   \qquad i=H,C .
$$
这里 $m_H,n_H$ 与 $\delta$ 无关。写
$$
           \theta_i=n_i/m_i,\qquad
           \lambda_i=a_i/(n_i-m_i).
$$
有 $0<\theta_H<1$，$\theta_C-1\asymp\delta^2$，两枚 $\lambda_i$ 对小 $\delta$ 一致有界。$\lambda_H$ 趋于[正窗 (3)](curve.md)。$\lambda_C$ 依子列而定，但给定 $\delta$ 可对有限多枚正窗用同一减键子列和同一极限。

## 各连续段均保持可比

给定长为 $l$ 的词 $i_1,\ldots,i_l$，按从内到外取互离环带，半径 $R_1<\cdots<R_l$ 来自上述共同列。设 $G$ 为同时作各处未弯曲改动的图。$G_j^\pm$ 只把第 $j$ 处改动换成它的弯曲版本，所有配分均由各自的图归一。定义
$$
                 A_G=-\sum_{j=1}^l
                        \frac{R_j}{4\delta}(D_{G_j^+}-D_{G_j^-}).
                                                                    \tag{1}
$$
$\delta$ 在这一式中固定。前因子 $R_j$ 来自格上的二次位移 $|w|^2$ 除以该环的竖向差商步长 $\delta R_j$。设 $\mathop{\rm Lim}$ 为先送最外半径、逐次到最内半径的迭代极限。令 $p_0=1$，$p_j=\prod_{k\le j}\theta_{i_k}$。则
$$
 \boxed{\begin{aligned}
        \mathop{\rm Lim} M_G&=\prod_j m_{i_j},&
        \mathop{\rm Lim} N_G&=\prod_j n_{i_j},\\
        \mathop{\rm Lim}\frac{A_G}{M_G}
             &=\sum_{j=1}^l \lambda_{i_j}(p_j-p_{j-1}).
 \end{aligned}}                                                      \tag{2}
$$

证明只用[格环传递 (3)–(4)](ring.md)的单层版。对任一已固定、均值一的内图密度 $F$，新外环密度 $W$ 无论是否已弯曲，$E[FW]\to1$ 由相对混合及非负性。故各自归一与乘积归一的差异趋零。对未弯曲外环，$\ell(\sigma_0 FW)$ 和 $\ell(T_0 FW)$ 分别趋于内图的 $M,D$ 乘 $m_i$。只需把局部奇读数 $\sigma_0 F,T_0 F$ 分别投到新环内壳，用有号首项。即使某个内环弯曲，此步仍成立。内外均未弯曲时，镜奇首项又给 $N$ 的乘法。最后，若内图未弯曲而新环弯曲，$T_0 F$ 的内壳投影是 $N_F$ 倍 $T_0$ 的投影加 $o_F(g_R/R)$，故
$$
       R\ell(T_0 FW)-N_F R\ell(T_0 W)\longrightarrow0 .
$$
误差在外壳配对时只付 $O(1/g_R)$ 和 $E W=1$，因而允许接线密度的峰值很大。以上各收敛在乘积归一后仍成立，最后一式因为所归一的量已有一致上界。于是旧 $A$ 乘 $m_i$，新贡献为旧 $N$ 乘 $a_i$，归纳即得 (2)。各固定词只取有限次极限。内表也可在面旁有厚度，使用镜奇首项时只要求未弯曲密度关于站镜为偶。

取下述确定词。若 $p_{j-1}\ge1$，令 $i_j=H$，否则令 $i_j=C$。则
$$
         \theta_H\le p_j\le\theta_C .
$$
故**任意连续子词单独作图时**，其 $N/M$ 的迭代极限在 $[\theta_H/\theta_C,\theta_C/\theta_H]$ 内。给定 $l$，可同时为所有连续段选实际半径满足放宽一倍的上下界，且每次选取可超过由已取半径给出的任意有限下限。并未要求 $M,N$ 各自有与 $l$ 无关的上下界。

## 精确的增长门槛

记 $S_l=\sum_{j:i_j=H}(p_{j-1}-p_j)$。对上述词，(2) 恰为
$$
              \mathop{\rm Lim}\frac{A_G}{M_G}
                   =(\lambda_C-\lambda_H)S_l+\lambda_C(p_l-1).
                                                                    \tag{3}
$$
设 $k$ 为 $H$ 的个数。由 $k\log\theta_H+(l-k)\log\theta_C=\log p_l=O_f(1)$ 得 $k\asymp_f l\delta^2$，条件为 $l\delta^2$ 足够大。每次下降量在固定正常数之间，故 $S_l\asymp_f l\delta^2$。

在该条切线上有尺度律，当且仅当对每个充分小正窗及上述子列选择，
$$
   \boxed{\qquad
        \limsup_{\delta\downarrow0}\limsup_{l\to\infty}
                  \frac1{l\delta^2}
              \left|\mathop{\rm Lim}\frac{A_G}{M_G}\right|=0 .
         \qquad}                                                     \tag{4}
$$
正向由[弱减键 (2)](bond.md)、[正窗 (1)](curve.md)及单层公式在共形提升下的反向得 $\lambda_H,\lambda_C\to\lambda$，代入 (3)。反向若无尺度律，必有两枚固定正窗使 $\lambda_H$ 的极限相异。对全部小 $\delta$ 用同一减键极限，至少一枚与 $\lambda_C$ 相差固定正数。取使同一枚满足此事的 $\delta\downarrow0$ 子列，(3) 即给相反的严格正下界。具体地，对这些 $\delta$ 及每个充分大 $l$，可在任意拉开的原格环上得到
$$
                              |A_G|\ge c_f l\delta^2 M_G ,
$$
同时保持所有连续段的可比性。这里“任意拉开”指允许预先指定递增半径的任意有限下限，随后在共同列上由内到外逐个选充分晚的项。

因而在本页所列输入下，对每条实际切线证明 (4) 就得到完整 Comparator C。反过来若已有 C，则全律的网格换算给出尺度律，故 (4) 也成立。若只想使用充分方向，可去掉[弱减键稿](bond.md)中关于共形提升的全部步骤，甚至可不要求 $\lambda_C$ 对小 $\delta$ 有界，只须每个固定 $\delta$ 下有限，使 (3) 最后一项在 $l\to\infty$ 时可丢弃。

## 尚差的比较

单独上盖每项只能得到 $O_f(l\delta^2)$。真正需要的是两种弯曲贡献相消。比较中的图关于站镜对称，求差商时只在一处破坏该对称，且未弯曲的每个连续段都保持两种磁增益可比。已得到的正图单调性给出静态增益的方向，没有给出这种相消。
