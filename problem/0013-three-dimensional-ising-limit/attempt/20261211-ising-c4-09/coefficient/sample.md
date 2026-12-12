# 任意缓慢增加的抽样站表与倒根立方和

采用 [稀疏单站稿 (1)](sparse.md) 的记号。原格固定为题定临界自由态。$p_i$ 为光滑紧支概率窗 $f$ 的格胞质量，$U$ 为固定探针方差一的场单位，$X=U\sum_i p_i\sigma_i$。$\mathbb E$ 对自旋取期望，$\mathbf E$ 对独立站表取期望。令 $\xi_1,\ldots,\xi_N$ 独立同分布于 $p$，允许重复。这里 $N$ 与 $U$ 无需任何关系。只要求
$$
                  U^4\sum_{i,j}p_i p_jG_{ij}^2\le C_f .            \tag{1}
$$

## 结论

对固定站表，取
$$
       \theta_j\in(0,\pi/2),\qquad
       \mathbb E \exp\left(\mathrm i\theta_j
                         \sum_{l=1}^N\sigma_{\xi_l}\right)=0,
      \qquad b_j=(U/N)^2\cot^2\theta_j ,
$$
取此区间的全部根并计重数。令 $A_N=\sum b_j$，$C_N=\sum b_j^{3/2}$。则
$$
 \boxed{\quad
       \|A_N-S_2(X)\|_{L^2(\mathbf P)}
                     +\mathbf E|C_N-S_3(X)|
                       \le C_f' N^{-1/2}.
       \quad}                                                      \tag{2}
$$
$S_j(X)$ 是密窗 $X$ 的所有正根的负 $j$ 次幂和。若 $S_2(X)$ 有严格正常数下盖，还得
$$
 \boxed{\quad
 \mathbf E\left|
   \frac{\sum_j\cot^3\theta_j}{(\sum_j\cot^2\theta_j)^{3/2}}
       -\frac{S_3(X)}{S_2(X)^{3/2}}
          \right|\le C_f'' N^{-1/2}.
       \quad}                                                       \tag{3}
$$
空表分式置零，两分式均在 $[0,1]$。在 [t13s 全尺度假设](../../20261211-tangent-uniqueness/higher/bootstrap.md) 下，对任一固定的 $f$，(1) 及所需下盖在所有充分大正实格宽分母 $R$ 上同时成立。

## 实根多项式

置 $a=U/N$，
$$
           B_N(z)=\mathbb E\prod_{l=1}^N (1+a z\sigma_{\xi_l}),
            \qquad Z(z)=\mathbb E e^{zX}.
$$
$B_N$ 偶，系数非负。由 Lee–Yang 因式分解，
$$
                        B_N(z)=\prod_j(1+b_j z^2).                 \tag{4}
$$
直接看 $\mathbb E e^{\mathrm i t\sum_l \sigma_{\xi_l}}
=(\cos t)^N B_N(\mathrm i \tan(t)/a)$。每个有限根由复正切逆转到实 $t$，因为 $B_N(\pm1/a)>0$，而复正切只有 $\pm\mathrm i$ 这两个遗漏值。所属零点由 Lee–Yang 必为实。只有 $t=\pi/2$ 的可能根对应无穷远而不计。$B_N(0)=1$ 即得 (4)。所以
$$
              A_N=[z^2]B_N(z)=a^2\sum_{i<j}G_{\xi_i\xi_j}.
$$
(2) 首项由下面的系数估计得到。

## 固定圆盘的一致二阶矩

记 $c_n=[z^n]Z$，$d_n=[z^n]B_N$。奇数项全零。对 $n=2k\ge2$，
$$
         \|d_n-c_n\|_2
         \le \frac{C n^2}{\sqrt N}\,
                   \frac{C_f^{k/2}}{2^k k!}.                       \tag{5}
$$
确实，$n$ 枚独立站的单项式
$$
          W=U^n\,\mathbb E\prod_{i=1}^n\sigma_{\xi_i}
$$
由 Wick 配对逐项上盖。每份配对在站表上的二阶范数至多 $C_f^{k/2}$，因为使用互异抽样标签且 (1) 成立。因此 $\|W\|_2\le (2k-1)!! C_f^{k/2}$。有 $\mathbf E W=n!c_n$。$n\le N$ 时，$d_n$ 是对全部 $n$ 元标签子集的 $W$ 取算术平均，再乘 $(N)_n/(N^n n!)$。两个独立均匀 $n$ 元子集相交的概率至多 $n^2/N$，不交子集的协方差为零，故平均量的标准差至多 $n\|W\|_2/\sqrt N$。偏差由 $1-(N)_n/N^n\le n(n-1)/(2N)$ 控制。$n>N$ 时 $d_n=0$，同一估计仍成立。

于是任一固定复圆盘上，
$$
            \left\|\sup_{|z|\le R_0}|B_N(z)-Z(z)|\right\|_2
                             \le C_{f,R_0}/\sqrt N .               \tag{6}
$$
进一步在 $0\le t\le1$ 上，
$$
 \mathbf E\left| (A_N-S_2(X))t^2
                           -\log B_N(t)+\log Z(t)\right|
                               \le C_f' t^4/\sqrt N .              \tag{7}
$$
用 (5) 去掉二次项，余差的二阶范数至多 $C_f' t^4/\sqrt N$。对实数 $x,y\ge1$，$|\log x-\log y-(x-y)|\le |x-y|(x+y-2)$。代入 $B_N(t),Z(t)$，前因子的二阶范数至多 $C_f' t^2/\sqrt N$，后因子至多 $C_f' t^2$。由 Cauchy–Schwarz 得 (7)。

## 大实参数的逐项替换

关键是允许 $a t>1$。这时下列插入不一定为正的自旋权，故不能把它当作实外场。对任意由非负站权线性型组成的因子表
$$
             W=\exp\{\sigma(H)\}\prod_l(1+\sigma(w_l)),
                      \qquad H,w_l\ge0
$$
仍有 $\mathbb E W\ge1$，且
$$
 \begin{aligned}
      0\le \mathbb E[\sigma_i W]/\mathbb E W&\le L_i,\\
      0\le \mathbb E[\sigma_i\sigma_j W]/\mathbb E W
                                            &\le G_{ij}+L_i L_j,\qquad
          L_i=\big[G(H+\sum_l w_l)\big]_i .
 \end{aligned}                                                     \tag{8}
$$
逐项展开，零场磁矩均非负。对含标记 $i$ 的偶数阶磁矩，用单次 Wick 拆分
$$
        \mathbb E[\sigma_i\sigma_I]\le
                  \sum_{s\in I} G_{i,x_s}\mathbb E\sigma_{I\setminus s}.
$$
这是 [t13s 严格 Rayleigh 稿 (4)](../../20261211-tangent-uniqueness/field/rayleigh.md#把所有标签放在宏观互异的位置) 前的单次换源，亦可由在一份带全部标签的流上添真空流，$i$ 总与某个其余标签相通，按该标签换源再去掉连接要求。允许标签重合。被命中的是指数因子时，次数抵消分母的阶乘。命中线性因子时，去掉该因子，其余期望不会增加。再拆一次标记 $j$，或两标直接配对，即得 (8)。

取 $c=a t$，$\rho=\sum_i p_i\sigma_i$。从 $(1+c\rho)^N$ 开始，依次把前 $n$ 枚换成 $1+c\sigma_{\xi_n}$，对每一步取期望的对数差。给定前 $n-1$ 枚，用 $W$ 表这一步除当前因子外的全部因子。写 $m_i=\mathbb E[\sigma_i W]/\mathbb E W$，$\bar m=\sum p_i m_i$。对数差为
$$
        c(m_{\xi_n}-\bar m)+\epsilon_n,\qquad
              |\epsilon_n|\le\tfrac12 c^2(m_{\xi_n}^2+\bar m^2).
$$
由 (8) 和 (1)，$\mathbf E m_{\xi_n}^2\le C_f' c^2N^2 U^{-4}$。故鞅差合计的二阶范数至多 $C_f't^2/\sqrt N$，误差的绝对期望总和至多 $C_f't^4/N$。

再将 $(1+c\rho)^N$ 和 $e^{Nc\rho}$ 作确定性比较。一次更换中令
$$
                  A(s)=\mathbb E[W e^{s\rho}],\qquad 0\le s\le c ,
$$
其中 $W$ 为其余线性及指数因子的乘积。由 (8)，
$$
  0\le A'/A\le Nc\,V/U^2,\qquad
  0\le A''/A\le V/U^2+(Nc\,V/U^2)^2,\qquad V=\mathbb E X^2 .
$$
所以 $\log A(c)$ 与 $\log(A(0)+cA'(0))$ 相减的模至多 $C c^2[V/U^2+(Nc\,V/U^2)^2]$。求和得到
$$
              \mathbf E|\log B_N(t)-\log Z(t)|
                   \le C_f'\big(t^2/\sqrt N+t^4/N\big).            \tag{9}
$$
这里 $c$ 可任意大，不依赖单站场无零带。

## 积分和归一

由 [倒根三次公式 (3)](fraction.md#正窗上四阶以内的凸性)，(4) 给
$$
      C_N-S_3(X)=\frac3\pi\int_0^\infty
          [(A_N-S_2(X))t^2-\log B_N(t)+\log Z(t)]\,\frac{dt}{t^4}.
$$
零到一用 (7)，一到 $\sqrt N$ 用 (9) 及 (2) 首项。余下只用 $0\le\log B_N(t)\le A_N t^2$ 及 $Z$ 同式。这三段的绝对期望均至多 $C_f'/\sqrt N$。证明 (2)。因 $0\le C_N\le A_N^{3/2}$，在 $A_N\ge S_2(X)/2$ 时用 (2) 与反幂在该区间的 Lipschitz 性。其余事件的概率由 (2) 控制，便得 (3)。

## 对选定切线的意义

任意选整数函数 $N(R)\to\infty$，允许比预定的任意发散函数更慢。在 [根熵稿 (2)](root.md#结论) 所列输入下，Comparator C 等价于对每枚概率窗 $f$，(3) 第一项的站表期望在全部实 $R\to\infty$ 有极限。也可要求随机站表读数依概率趋于一个确定值。这里的角表由**没有磁单位的**原格单自旋和直接给出。每个 $N$ 有限时只需有限自旋矩，最大阶至多 $N$。

(6) 还是一条所有正根的近似公式。沿任一所取切线格列和 $N(R)\to\infty$，$B_N$ 依概率在复紧集上一致趋于切线正窗矩母函数。任意固定排名的正根由 $\sqrt{b_j}$ 的倒数依概率逼近，按由小到大排序即可。没有要求宏观位置先相隔很远，也不需要 $N\asymp U^{3/2}$ 或站表与格宽一起按固定幂增长。后一种搭配只用于 [未去自项的两尺度比较](sparse.md)。

尚缺的步骤是比较不同 $R$ 的稀疏角表。没有从 (2) 的同一 $R$ 内逼近推断不同的 $R$ 已有共同极限。
