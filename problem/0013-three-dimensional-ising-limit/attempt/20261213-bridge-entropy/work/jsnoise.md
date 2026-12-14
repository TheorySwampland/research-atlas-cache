# 高斯观测下把球面二阶形变送到任意指定的长弦

## 1　结果及极限次序

[原格形变 (2)](jsshape.md)的混合项已经消掉了单站二阶跳跃。[近壁响应 (4)](jsmicro.md)按绝对值消掉幂长以内的全部双站。现在换用同一临界原格上的**辅助高斯观测**表示极限二阶形变，可以任意预先指定一列 $\delta_N\downarrow0$，只保留格距离超过 $\delta_N N$ 的站对。例如，可以只用距离至少 $N/\log\log N$ 的双站。所需观测强度依赖这列阈值。结论针对实际球面预测的分布二阶导数，不把硬揭示的原始双站差逐项等同于辅助观测的双站差。

采用[格球形变](jsshape.md)、[磁二点及预测][in]、[任意实场差 (1)](gsigned.md)、[强核](quotient.md)及其候选前提。格站 $i\in\mathbb Z^3$ 的物理坐标为 $x_i=i/N$。令 $g_N$ 是磁二点的正平方根，$m_N=(N^3g_N^2)^{-1}$。在固定相对距离紧区间内，$\langle\sigma_i\sigma_j\rangle\asymp g_N^2$，且对 $1\le L\le N$ 有 $g_L/g_N\le C(N/L)^\beta$，$\beta<3/4$。

考虑球心 $a$、半径 $r$ 的参数紧窗，$r$ 有正下盖。内端 $F_N$ 是固定内支撑的磁窗有界连续柱，沿实现列到 $F$，支撑和所用各内球有固定正缓冲。下文的绝对估计也适用于任意支撑相同的原格二次单位输入。写
$$
        Q(r,a)=\|E[F\mid\text{半径 }r\text{、中心 }a\text{ 的球面}]\|_2^2 .
$$
取固定宽度 $b>0$ 和光滑非降 $u$，在 $(-\infty,0]$ 为零，在 $(0,\infty)$ 正，在 $[b,\infty)$ 为一。取固定的空间紧支非负窗 $\chi$，在参数紧窗内所有 $r\le |x-a|\le r+b$ 的点上恒为一。它不随球心移动。令
$$
  d_i=|x_i-a|,\quad n_i=(x_i-a)/d_i,\qquad
  w_i=\chi(x_i)u(d_i-r),\qquad w'_i=\partial_{d_i}w_i,
  \qquad \lambda_i=\Lambda m_N w_i .
$$
只用 $d_i>0$ 的活跃项。对每站作独立噪声报告
$Y_i=\sqrt{\lambda_i}\sigma_i+Z_i$，$Z_i$ 为独立标准实高斯，与自旋独立。给定报告的后验量为
$$
  p_i=\operatorname{Cov}(F_N,\sigma_i\mid Y),\quad
  \Gamma_{ij}=\operatorname{Cov}(\sigma_i,\sigma_j\mid Y),\quad
  K_{ij}=\operatorname{Cum}(F_N,\sigma_i,\sigma_j\mid Y).
$$
三阶累积量即三份减去各自后验均值后相乘的条件期望。

取 $\Lambda_N\to\infty$ 足够慢，使 $\Lambda_N^2\delta_N^{5-4\beta}\to0$。横线表示在 $[\Lambda_N,2\Lambda_N]$ 以 $d\Lambda/(\Lambda\log2)$ 平均。则在 $(r,a)$ 的分布意义下，
$$
 \boxed{\begin{aligned}
  (\partial_r^2-\Delta_a-2r^{-1}\partial_r)Q
   =\lim_N\overline{\ \Lambda^2m_N^2
        \sum_{|i-j|>\delta_N N}
        (1-n_i\cdot n_j) w'_i w'_j\,
                 E[K_{ij}^2-2p_i p_j\Gamma_{ij}]\ } .
 \end{aligned}}                                                    \tag{1}
$$
沿所选实现列取极限。左侧即[硬球 (2)](jsshape.md)的极限。恢复三壳二阶差按该稿 (6)，先涂参数。由于外缘用与参数无关的空间窗截断，所有 $w'_i w'_j$ 均非负。唯一可能为负的部分来自 $p_i,p_j$ 同号的响应。

## 2　精确微分

记 $q_N=E[E(F_N\mid Y)^2]$。把观测强度逐个作参数，有
$$
       \partial_{\lambda_i}q_N=E p_i^2,\qquad
       \partial_{\lambda_i}\partial_{\lambda_j}q_N
                   =E[K_{ij}^2-2p_i p_j\Gamma_{ij}] .               \tag{2}
$$
给出一个推导。再对 $j$ 作强度 $t$ 的新报告，取连续观测 $dY(t)=\sigma_j\,dt+dB(t)$。高斯充分统计量把它和旧报告合并为 $\lambda_j+t$。条件均值 $\widehat A$ 的微分为
$d\widehat A=\operatorname{Cov}(A,\sigma_j\mid\text{当前资料})\,dW$，其中 $dW=dY-\widehat\sigma_jdt$ 是创新布朗增量。直接对未归一后验密度因子 $\exp(\sigma_jY(t)-t/2)$ 及其归一化相除即得，创新是二次变差为 $dt$ 的连续鞅。由乘法公式，$p_i$ 的扩散系数为 $K_{ij}$，漂移为 $-p_j\Gamma_{ij}$。先对 $\widehat F_N^2$ 再对 $p_i^2$ 取漂移得 (2)。报告只涉及有限个站，二阶式在零强度有相同右极限。

参数 $r$ 对 $w_i$ 的微分等于 $-\partial_{d_i}$。由 (2) 及三维球心 Laplace 的径向项，
$$
   (\partial_r^2-\Delta_a)q_N
        = 2\sum_i\frac{\partial_r\lambda_i}{d_i} E p_i^2
           +\Lambda^2m_N^2\sum_{i,j}
                  (1-n_i\cdot n_j) w'_i w'_j\,
                      E[K_{ij}^2-2p_i p_j\Gamma_{ij}].              \tag{3}
$$
空间窗 $\chi(x_i)$ 保留在固定格点，因此球心微分也只作用在 $u$ 上。这里不能将外缘改成与球心同移而半径固定的另一张球面。

## 3　短弦的两项分别有界

对任一站集 $J$，在该主子阵上有
$$
      -C\Gamma\preceq K\preceq C\Gamma,\qquad
                      pp^\top\preceq C\Gamma .
$$
若 $F_N$ 有界，这就是条件三阶矩和 Cauchy。若只知 $\|F_N\|_2\le1$，先将 $F_N$ 预测到一张有固定缓冲、不到报告层的中间壳，用[近壁稿 (3a)](jsmicro.md)所用分离赔率给统一有界代表。所有后验混合矩对它的依赖都只有一次，报告与被测自旋在该壳外，故替换有效。只对观测层里的站使用上述矩阵式。

于是
$$
       \sum_{i,j\in J}\big(K_{ij}^2+|p_i p_j\Gamma_{ij}|\big)
                   \le C\operatorname{tr}(\Gamma_J^2).
$$
确实在 $\Gamma$ 的本征基中写 $K=\Gamma^{1/2}B\Gamma^{1/2}$，$\|B\|\le C$，用 $2\gamma_i\gamma_j\le\gamma_i^2+\gamma_j^2$ 给平方和界。$pp^\top$ 同理，再对逐项积用 Cauchy。给定报告只给 Ising 增加实场，因此 $0\le\Gamma_{ij}\le\langle\sigma_i\sigma_j\rangle$，由[实场差](gsigned.md)及 FKG。当 $J$ 在边长 $O(L)$ 的盒内，按磁滑动幂分环相加，
$$
        \operatorname{tr}(\Gamma_J^2)
               \le C L^3\sum_{k\le C L} k^2 g_k^4
               \le C L^6 g_L^4
$$
用 $4\beta<3$，对角的 $O(L^3)$ 亦在此界内。

取 $L=\lfloor\delta N\rfloor$，$0<\delta<1$。若 $L=0$ 只剩对角，角权为零。否则用 $O((N/L)^3)$ 个略扩大的小盒盖住所需全部近对。几何权 $1-n_i\cdot n_j\le C(L/N)^2$，因此 (3) 双站项中 $|i-j|\le\delta N$ 的逐项绝对值和至多
$$
      C\Lambda^2 m_N^2 (L/N)^2 (N/L)^3 L^6g_L^4
                          \le C\Lambda^2\delta^{5-4\beta}.          \tag{4}
$$
这在给定任意报告下已经成立，无需对正负两类项先求和。

## 4　恢复锐边界并排除平滑层的残项

对于任何 $\Lambda\to\infty$ 的实现列，$q_N\to Q$。上盖由内球外的完整记录和球壳强预测收敛给出。下盖取 $r<|x-a|<r+b$ 的开环带内有限个固定的光滑磁窗。以对应格权 $f_i/(N^3g_N)$ 对 $Y_i/\sqrt{\lambda_i}$ 求和，新增噪声方差为
$$
             \frac{1}{\Lambda N^3}\sum_i f_i^2/w_i=O_f(1/\Lambda),
$$
因为窗支撑紧含在 $w>0$ 的开集。因而用这些窗的有界连续函数作二次投影的变分测试，在极限能得到实际场开环带预测范数平方。内球面从环带一侧可恢复，故下盖达到 $Q$。参数紧窗上 $q_N$ 一致有界，遂可传入分布，横线平均也可传入。

接着证明 (3) 的第一项平均后趋于 $2r^{-1}\partial_r Q$。确实 $\partial_r q_N\le0$，在参数紧集内的总变差一致有界。在内缘距 $r$ 小于 $\varepsilon$ 的地方将 $1/d_i$ 换成 $1/r$，以该总变差支付 $O(\varepsilon)$。在离内缘至少 $\varepsilon$ 的部分，$|w'_i|\le C_\varepsilon w_i$，故绝对误差至多 $C_\varepsilon\Lambda\partial_\Lambda q_N$。平均后为
$$
     C_\varepsilon\big(q_N(2\Lambda_N)-q_N(\Lambda_N)\big)/\log 2
                                      \longrightarrow0 .
$$
于是可先取格极限再送 $\varepsilon\downarrow0$。换掉分母后的量即
$2r^{-1}\partial_r\overline{q_N}$。将这些结果和 (4) 代回 (3)，即证 (1)。

## 5　保留的困难

(1) 的意义在于保留任意慢趋零的相对截断，同时允许所有近对的分离估计只用未加场磁二点的平方。它不提供固定正相对距离的截断，也不使远对的有号组合消失。尤其壳间倍率固定时，观测强度与格距联合选取。不能先把 $\Lambda$ 送到无穷，再在原格逐个双站应用 (4)。分布恒等式用于实际内端固定测试。把这个结果直接加强到未留缓冲的任意尖锐内壳向量，或在右侧逐项撤掉 $\Lambda$ 平均，都还需要额外估计。

[in]: ../../20261212-ising-cft-independent/input.md

