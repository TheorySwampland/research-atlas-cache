# 原格约化动量磁矩的局部强收敛

ising-c4-04，Lacia。采用[动量稿](momentum.md)中实际切线的输入。以下原格只用[原格时间面正传递](../../20261211-tangent-uniqueness/scale/plane.md)、[严格滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)、Wick 上盖与固定 Schwartz 窗的混合矩收敛。证明不在原格上假设 OS 连续谱锥。

## 陈述

为避免任意平移格胞引入相位，原格用格点
$$
           X_P(f)=A_P^{-1}\sum_{i\in\mathbb Z^3}\sigma_i f(i/P),
   \qquad A_P^2=E\left(\sum_i\psi(i/P)\sigma_i\right)^2,
                 \qquad \psi(x)=e^{-|x|^2}.
$$
$P>0$ 可以是实数。取 $n\ge2$，在动量总和为零的超平面记 $p_n=-\sum_{i<n}p_i$，定义
$$
 \begin{split}
 \mathcal U_n=\{(p_i)_{i<n}:\
     &\left(\sum_{i\in I}p_i\right)\cdot e\ne0\\
     &\text{对每枚坐标轴 }e\text{ 和每个非空真子集 }I\subset\{1,\ldots,n\}\}.
 \end{split}
$$
$\mathcal U_n$ 在[动量稿](momentum.md)的 $\mathcal O_n$ 内满测。用 $\widehat f(p)=\int e^{-ipx} f(x)\,dx$，则约化动量分布为
$$
 S_P^{(n)}(p_1,\ldots,p_{n-1})=
  \frac{P^3}{(2\pi)^{3(n-1)}A_P^n}
   \sum_{i_1,\ldots,i_{n-1}\in\mathbb Z^3}
       E[\sigma_0\sigma_{i_1}\cdots\sigma_{i_{n-1}}]\,
                          e^{i\sum_{j<n}p_j\cdot i_j/P}.             \tag{1}
$$
右侧是周期分布。在所有 $\widehat f_i$ 支于同一固定有界域时，$P$ 足够大即有
$$
            E\prod_i X_P(f_i)=
                   \left\langle S_P^{(n)},\prod_i\widehat f_i(p_i)\right\rangle .
$$
这是在末站作平移求和，只剩总动量为零。其它总动量属于 $2\pi P\mathbb Z^3\setminus\{0\}$，不碰当前支撑。

沿 $X_P\Rightarrow X$ 的任一全矩收敛列，对 $\mathcal U_n$ 的任一紧集 $K$ 有
$$
             \boxed{\quad S_P^{(n)}\longrightarrow S_X^{(n)}
                         \quad\text{在 }K\text{ 上按全部阶导数一致} .\quad} \tag{2}
$$
准确地说，在 $K$ 的一个固定邻域内，各个充分大的 $P$ 都有光滑密度。此处不声称原格的解析半径一致。

## 沿一枚坐标轴的差分

固定原格坐标轴，依此将动量写作 $(s_i,q_i)$。在 $P^{-1}\mathbb Z$ 上取时间 $t$，横向 Schwartz 窗 $h$ 的面磁读数为
$$
            Z_{P,t}(h)=\frac P{A_P}
                       \sum_{y\in\mathbb Z^2}\sigma_{(Pt,y)} h(y/P).
$$
对任意固定有限阶 $l$，有 $\|Z_{P,t}(h)\|_l\le C_l p(h)$，$p$ 是固定 Schwartz 半范数。例如先用绝对权取二次矩，用 $A_P\asymp P^3g_P$ 后，归一化面核上盖于
$C[1+(P^{-1}\vee |x-y|/P)^{-2b}]$，$2b<2$。取 $p(h)=\sup_x (1+|x|)^4 |h(x)|$ 即可。高阶由 Wick 给出。

令 $t_n=0$，$H_P(t)=E\prod_j Z_{P,t_j}(h_j)$。若有不含 $n$ 的非空子集 $I$ 和 $l>0$，使 $t_i-t_j\ge l$ 对所有 $i\in I,j\notin I$ 成立，记 $\Delta_I H(t)=H(t+P^{-1}\mathbf1_I)-H(t)$。则
$$
       |\Delta_I^m H_P(t)|\le C_{m,n}
                    (1+P l)^{-m}\prod_j p(h_j).                    \tag{3}
$$
将两组各自投到最近的分割时间面，由最近邻 Markov 性，式中只有中间时间传递的步数改变。两端向量的二范数由上面的面窗界与 Hölder 控制。原格传递算子 $T$ 是正自伴压缩，故中间项由
$\sup_{0\le x\le1}x^{\lceil Pl\rceil}(1-x)^m\le C_m(1+Pl)^{-m}$
控制。若 $t_i-t_j\le-l$，则改沿负向作差。没有对其它间隙或组内各点要求。

取横向频率有界开盒中的一般光滑紧支测试 $\zeta(q_1,\ldots,q_{n-1})$。先对乘积窗 $\prod_{i<n}\widehat h_i(q_i)$，在末槽用一枚固定 $\widehat h_n$，使它等于一于所有可能的 $-\sum_{i<n}q_i$，支在较大固定紧盒内。把 (1) 对横向变量测试，得到的关于 $s=(s_i)_{i<n}$ 的分布为
$$
       (2\pi P)^{-(n-1)}
          \sum_{t\in (P^{-1}\mathbb Z)^{n-1}} e^{i s\cdot t}H_P(t).
                                                                    \tag{4}
$$
横向约化的格频率求和同样只保留零总和。对一般 $\zeta$ 用[动量稿 (3) 后](momentum.md)的 Fourier 级数展开，每个乘积因子附光滑截断，故 (4) 仍成立，$H_P(t)$ 改为相应线性组合。在 (3) 中用 $C_n\|\zeta\|_{C^N}$ 代替面窗半范数乘积即可，$N$ 与差分阶 $m$ 无关，因为面窗界的阶数不依赖 $m$。

## 对长间隙分部求和

取 $s$ 在一个固定紧盒内，满足所有 $|s_I|=|\sum_{i\in I}s_i|\ge\epsilon>0$，其中 $\varnothing\ne I\subset\{1,\dots,n-1\}$。将 (4) 的时间变量按 $\max_i|t_i|$ 在一以下和尺度 $l=2^k\ge1$ 的光滑二幂带分开。对每一带用固定有限个缩放后的光滑截断细分，使各片有一枚不含 $n$ 的子集 $I$ 和一个方向，沿该方向本组时间比另一组至少多 $c_n l$。因为 $t_n=0$，最大相邻空隙至少为 $\max_i|t_i|/(n-1)$，在单位带上取有限开覆盖与从属分割即可。截断的 $k'$ 阶导数代价是 $C_{k'} l^{-k'}$。

对 (4) 的一片先求任意 $s$ 导数 $\partial_s^\alpha$，插入 $(it)^\alpha$。对当前 $I$ 沿选定方向分部求和 $m$ 次。时间差分作用在截断、多项式和 $H_P$ 上，合起来至多
$$
          C_{m,\alpha}(Pl)^{-m} l^{|\alpha|}\|\zeta\|_{C^N},
$$
由离散 Leibniz 公式与 (3)。只需 $Pl$ 大于只依 $m,n$ 的常数，使差分所遇点的间距仍至少 $c_n l/2$。有限个更小的带直接以原始界处理。代价分母为 $|1-\exp(i s_I/P)|^m$，在固定 $s$ 盒及充分大 $P$ 上倒数至多 $C_{\epsilon,m}P^m$。因此整片至多
$$
                   C_{m,\alpha,\epsilon}\,
                         l^{n-1+|\alpha|-m}\|\zeta\|_{C^N}.
$$
取 $m>n-1+|\alpha|$ 求和，得沿本组法向频率的全部阶光滑性，任一阶上盖只用同一个横向分布阶 $N$。

## 三轴合并

在 $\mathcal U_n$ 的小直积盒内，三根坐标轴都给上一节的估计。故对每个标量坐标 $j$ 与任意完整紧支测试 $\eta$，
$$
         |\langle\partial_j^m S_P^{(n)},\eta\rangle|
                                      \le C_m\|\eta\|_{C^N}.
$$
用一个固定光滑截断乘上 $S_P^{(n)}$，在最大 Fourier 分量上分部积分即得 $C_m(1+|\xi|)^{N-m}$ 上盖，$\xi$ 是约化动量变量的 Fourier 对偶。这证明局部光滑性及所有阶的一致上盖。于是每一子列都可再抽到局部光滑收敛，极限用乘积 Fourier 窗的原格混合矩收敛识别。末槽可取在其余槽负和上恒为一的截断，故已足以确定整个局部分布。由此得 (2)。
