# 可积时，能量场是磁场的局域函数

采用[短距界](square.md)及其上游。这里另假定同一磁切线有
$$
                       \int_{0<|z|_\infty\le1} K_X(z)\,dz<\infty .
 \tag{1}
$$
这是关于**连续分离核**的条件。没有假定整列微观能量的归一方差有界，也没有排除微观接触噪声。

**结论。** 在 $\mathbb P_X^0$ 上，
$$
 \begin{aligned}
    \mathcal E_X(f)&=\lim_{h\downarrow0}\int f(z)V_h(z)\,dz
                                   &&\text{于每一有限阶 }L^p,\\
    \mathbb E_X^0\mathcal E_X(f)\mathcal E_X(g)
                 &=\iint f(z)g(w)K_X(z-w)\,dz\,dw,\\
   \frac{d\mathbb P_X^b}{d\mathbb P_X^0}
                 &=\frac{\exp\mathcal E_X(b)}
                        {\mathbb E_X^0\exp\mathcal E_X(b)} .
 \end{aligned}
 \tag{2}
$$
$f,g,b$ 为实有界紧支可测函数，$\mathbb P_X^b$ 是[真实有限强度体温度形变](volume.md)所得的场律。任意两份这样的律相互绝对连续。$\mathcal E_X$ 为平稳、中心化、翻号偶的随机温和分布，其紧支读数是任意支撑邻域内的磁场可测函数，且有全部实指数矩。等式 (2) 只在磁场生成的空间中陈述，对未观测的格点能量不作断言。

## 二阶收敛

由[短距 (3)](square.md)，任意两个平滑半径的协方差在互异点趋近 $K_X$，并在固定盒上由 $C K_X(z-w)$ 上盖，故支配收敛给出 $L^2$ Cauchy 性与 (2) 第二行。分离两点外 $K_X$ 有界于无穷远，来自两端乘积及 $p_{sR}\lesssim p_R$ 对 $s\ge1$ 的估计。协方差型受 $C(\|f\|_1^2+\|f\|_2^2)$ 控制。可按[体温度稿 (7)](volume.md)后的 Hermite 系数平方和构造 $\mathcal S'$ 版本。局域性来自[短距稿 (1)](square.md)的平方读数及其 $L^2$ 极限。

## 不依赖于小半径的指数矩

取大常数 $L$，$\delta=Lh$。对任意网格平移 $v\in[0,\delta)^3$，只在固定盒 $D$ 中取中心 $z\in v+\delta\mathbb Z^3$。对每个固定 $B$，
$$
        \sup_{\substack{v,\ |b_z|\le B\\0<h<h_0(B,D)}}
         \mathbb E_X^0\exp\!\left(\sum_z \delta^3 b_z V_h(z)\right)
                                      <\infty .
 \tag{3}
$$
先取有限次展开的各系数，支撑盒不交。对一份占用 $k$ 个不同位置的项，令 $r_i$ 为该位置距其余占用位置的最小距离，截到一，单独一枚取一。对每个位置给定半径 $c r_i$ 的盒外自旋。取 $L$ 大，所有盒均有足够缓冲，且共同外部下各内盒独立。以下先在格上对固定 $h$ 证明，再传到切线。出现一次的标签，用[短距 (5)](square.md)的条件均值，代价至多 $C A(r_i)$。出现 $m\ge2$ 次的标签，用图样相对混合和 Wick 上盖给条件绝对矩至多 $C^m m! A(h)^m$。对每份固定有限配置，按[输入 (5)](input.md)传递这些积的上界。乘权并除以各重数阶乘后，一个重数至少二的位置的级数至多
$$
     \sum_{m\ge2}(CB\delta^3 A(h))^m
                \le C_{B,L}\delta^6 A(h)^2\le C_{B,L,X}\delta^3 .
$$
最后用 (1) 与[短距 (2)](square.md)。故展开的绝对系数总和受
$$
        1+\sum_{k\ge1} \frac{C^k}{k!}
             \sum_{z_1,\ldots,z_k\ {\rm distinct}}
                         \delta^{3k}\prod_{i=1}^k (1+A(r_i))
 \tag{4}
$$
上盖。各个矩先传递再估计，未在格距极限中交换无限级数。

记 $a(r)=1+\sup_{r\le s\le1}A(s)$，与 $1+A(r)$ 可比。把最近距离分成最近先前和最近后续两种，记为 $r_i^-,r_i^+$，都截在一。为避免错用平方根，注意 $a(\min(r_i^-,r_i^+))$ 至多为 $a(r_i^-)a(r_i^+)$，因为二者都至少为一。Cauchy 及倒序对称性把 (4) 的内和上盖为相同计数测度下 $\prod_i a(r_i^-)^2$ 的积分。给定前 $j-1$ 点后，最后一点的该因子积分至多
$$
       C_{D,r}+C j\sum_{\substack{s\le 2r\\s\ {\rm dyadic}}}
                                              s^3 A(s)^2
                  \qquad(0<r<1/4).
$$
在 $r$ 外用有界性，内侧对每个先前点分壳，低于格网间距的壳没有不同点。选 $r$ 足够小，可使 $j$ 的系数任意小，故 (4) 有限。对固定 $h$ 的实网格和，先对双曲余弦用单调收敛控制偶数阶级数，再由 $e^{|x|}\le2\cosh x$ 得到 (3)，无需预设指数可积。

对网格平移 $v$ 均匀平均，$b_z=f(z)$ 给出 $S_h(f)$，Jensen 给相同上界。结合二阶收敛，得到每个有界紧支读数的全部有限阶收敛与任意固定实指数矩收敛，对固定盒、固定幅度的 $\mathcal E_X(f)$ 也有一致指数矩界。

## 接触项的识别

给任意紧支磁窗单项式 $F$。互异热点上的 $J_X(z_1,\ldots,z_n;F)$ 在紧盒可积。确实由[体温度 (3)](volume.md)的逆匹配展开，
$$
  J_X(\mathbf z;F)=\sum_{\mathcal P}
           \prod_{ij\in\mathcal P}K_X(z_i-z_j)\,
                 \mathcal J_X(\mathbf z_{\rm free};F).
 \tag{5}
$$
匹配的正、负号相消即证，$\mathcal J_X$ 已有局部 $L^{1+\delta}$ 上界，$K_X$ 各用不同变量，故 (1) 足够。若热测试 $b_i$ 支撑互隔正距离，则
$$
      \mathbb E_X^0\!\left[F\prod_i\mathcal E_X(b_i)\right]
            =\int J_X(\mathbf z;F)\prod_i b_i(z_i)\,d\mathbf z
 \tag{6}
$$
由[分离插入 (4)](input.md)与上节收敛成立。若支撑为互不相交的小格胞，各在其胞内向内截断，再用协方差积分及指数矩得相同结论。

为去掉分离条件，将固定盒分为细胞 $C_j$，令 $W_j=\mathcal E_X(b\mathbf1_{C_j})$。则
$$
                \sum_j W_j^2\longrightarrow0
                         \quad\text{于每个有限阶 }L^p .
 \tag{7}
$$
一阶来自 (2) 的协方差和 (1)。高阶一致可积性可取独立公平符号 $\epsilon_j$，条件于场后 $\sum W_j^2=E_\epsilon(\sum\epsilon_jW_j)^2$，Jensen 和上述一致指数矩即够。对 $\mathcal E_X(b)^n$ 的格胞展开用容斥。至少一次重复的和是有限个 $\prod_l \sum_j W_j^{m_l}$ 的线性组合，其中至少一枚 $m_l\ge2$。此因子绝对值至多 $(\sum W_j^2)^{m_l/2}$，一次因子为 $\mathcal E_X(b)$。故乘上 $F$ 后期望仍趋零。右侧用 (5) 的可积性。于是 (6) 对同一 $b$ 成立，再极化即可。这一步排除了对角线上的额外项。

将 (6) 与 (5) 按阶数作指数生成函数，由 (1)、(3) 和[体温度 (4)](volume.md)的整级数得
$$
  \mathbb E_X^0[F e^{\mathcal E_X(b)}]
       = \exp\!\left(\tfrac12\iint b(z)K_X(z-w)b(w)\,dz\,dw\right)
                    D_X(b;F).
$$
除以 $F=1$ 的式子即得 (2)。两方磁柱矩均确定分布，一方用临界 Wick、Cauchy 与 (3)，另一方用[体温度整函数](volume.md)。支撑互异测试的正协方差和一次热响应显示该场非零，且确实改变磁场读数。
