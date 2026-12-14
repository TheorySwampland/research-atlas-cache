# 真实 Fisher 费用与真空相对范数的联合下界

## 1　有限格片上的定理

采用[局部盒对 (1)](tracebalancecell.md)、[角差 (1)–(5)](tracebalanceangle.md)的候选前提。仍然在题定三维临界原格。记 $\theta$ 为第三轴坐标取反，固定 $L\ge R$，$1\ll m_0\le m\le c_*R$，$c_*>0$ 取充分小的固定常数。考虑
$$
      F=\sum_{u,v\in\mathbb Z^3} K(u,v)\sigma_u\sigma_v,\qquad
      k_x(l)=K(x-l,x+l).
$$
矩阵实对称，只允许整数中点 $x=(z,n)$，$z\in[0,L)^2$，$2R\le n\le3R$，半弦 $m_0\le|l|\le m$。对每个 $x$，$k_x$ 对半弦三坐标独立变号不变，且
$$
                k_x(l)+k_x(\rho l)+k_x(\rho^2l)=0
$$
其中 $\rho$ 为坐标轮换。只要求这份角对称，允许随中心和半弦任意变化，没有径向或横向的平滑假设。$E F=0$。定义
$$
 \begin{split}
   \mathcal E&=(R/L)^2 E[F\,\theta F],\\
   \epsilon&=\inf_{K'}\|G^{1/2}(K+K')G^{1/2}\|,\\
   I&=(R/L)^2\inf_{Z}\operatorname{Var}_\mu(F+Z).
 \end{split}                                                       \tag{1}
$$
$G$ 为真实真空磁协方差。$\mathcal E\ge0$ 为每个横向 $R^2$ 面积的反射响应。$K'$ 遍历有限支撑对称二体系数，允许对角，非对角只在距离 $\le m_0/10$ 的点对上。$Z$ 遍历任意多个局部读数的有限和，每个读数支撑直径 $\le m_0/10$，允许多体和任意幅度。两份费用可独立补偿，$I$ 是补偿后每个横向 $R^2$ 面积的最小真实 Fisher 信息。测的是**长边角差自身**的反射响应，并未用低费用去约束补偿项自身的反射响应。

**纸面候选定理。** 有与表、尺度和横宽无关的 $C$，
$$
 \boxed{\quad
     \sqrt{\mathcal E}\le C
         \sum_{\substack{s\ \mathrm{二幂}\\ m_0/2\le s\le 2m}}
           \min\left\{\epsilon,\left(\frac{s}{R}\right)^{3/2}
                                        \sqrt I\right\}.
       \quad}                                                      \tag{2}
$$
特别若 $\mathcal E\ge a^2>0$，则
$$
 \boxed{\quad
   \epsilon\ge\frac{c a}{1+\log(m/m_0)},\qquad
   I\ge c\left(\frac Rm\right)^3 a^2,\qquad
   I\ge c\left(\frac Rm\right)^3\epsilon^2
                       \exp(ca/\epsilon)\quad (0<\epsilon\le c_1 a).
       \quad}                                                      \tag{3}
$$
在每条非固定切线的实现列上，第一项的对数、第二项的幂以及第三项的**指数而非多项式**费用均可达到，指数中的常数并非最优，见[制备定理](tracebalancecost.md)。特别有限尺度的 $o(1/\log R)$ 相对范数对全部上述实验已足够使反射读数消失。上轮[原格角锥 (4)](modecostlattice.md)的 $O(1/\log R)$ 正在可能保持信号的门槛。

## 2　先控制双盒传递，再求和

按[角差稿第 3 节](tracebalanceangle.md)分二幂半弦和端点小盒，记第 $s$ 档的盒对集合为 $\mathcal I_s$。因 $k_x=\Pi k_x$，$\Pi$ 自伴，原读数恰为其中 $F_i$ 的和。先投影半弦再分小盒是为了保留这个等式。各盒对的物理中心取为两小盒中心的中点，记为 $p_i$。每个边长 $s$ 的三维立方里至多固定数目个第 $s$ 档的中心，由于两端点相距 $O(s)$。故
$$
       |\mathcal I_s|\le C L^2R/s^3 .
$$
同尺度扩大盒对可用固定数目颜色使同色的所有盒彼此留正格距。两盒间距离超过 $m_0/10$，故对每个可用的 $K',Z$ 都能用[局部盒对 (1)](tracebalancecell.md)。得
$$
        \|(b_i)_{i\in\mathcal I_s}\|_2\le
            C\min\{(L^2R/s^3)^{1/2}\epsilon,(L/R)\sqrt I\}.          \tag{4}
$$
不同 $s$ 不要求同时正交。这里必须用真实的两盒条件中心化，直接在真空中把各尺度二体变化当作独立高斯二次型不能推出第二项。

给 $i\in\mathcal I_s,j\in\mathcal I_t$，置 $d_{ij}=|p_i-\theta p_j|\ge c R$。由[角差 (5)](tracebalanceangle.md)，
$$
             |E[F_i\theta F_j]|\le C b_i b_j s^3 t^3 d_{ij}^{-6}.
$$
对固定 $i$ 求 $d_{ij}^{-6}$ 的行和，按 $R$ 以上的二幂距离分段得至多 $C R^{-3}t^{-3}$，列和至多 $C R^{-3}s^{-3}$。故乘上 $s^3 t^3$ 的核的矩阵范数至多 $C(st)^{3/2}R^{-3}$。合并两份 (4)，将 $E[F_i\theta F_j]$ 的绝对值求和再乘 $(R/L)^2$，正好得到 (2) 右边的平方。这也证明了单独零掉任意几档时相应的上盖，只要在费用中仍使用完整 $K$ 和完整 $F$，因为每档的 $b_i$ 原本就是用完整矩阵计算。

(3) 前两式直接求和。设 $B=(m/R)^{3/2}\sqrt I$，将最后上界延长到全部更小档，有
$$
       a\le C\sum_{j\ge0}\min\{\epsilon,2^{-3j/2}B\}
                \le C'\epsilon(1+\log_+(B/\epsilon)).
$$
反解即最后一式。若 $K$ 非零而 $\epsilon=0$，(2) 已直接排除非零信号。

## 3　判别什么

若希望通过微观变化的二体代价得到趋零响应，控制 $\epsilon$ 之外还需明确容许的 $I$。例如只要求 $\epsilon=o(1)$ 且
$$
           \log\!\left(1+(m/R)^3 I\right)=o(1/\epsilon)
$$
就能由 (2) 推出 $\mathcal E=o(1)$。反过来能留下正响应的表，在补偿了任意短程多体作用后，二阶体压力也必承受 (3) 的代价。这个结论不靠假设长边有固定符号，也没有改动临界真空。$I$ 只在零剂量测量，不据此把二次估计外推到固定非零剂量。

