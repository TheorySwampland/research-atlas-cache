# 两种原格半径在同一白噪声表上的保留量

ising-04，Lacia。使用 [交换稿 (1)–(7)](swap.md) 的原三维最近邻临界模型、两类零场增广图和候选前提。$\gamma_N$ 是 $N$ 对辅助自旋的公平乘积律，$p_N$ 是一份增广图的末端密度。所有极限先沿 [交换稿 (3)](swap.md#两个配分的极限) 的联合子列，
$$
       X_R\Rightarrow Z_1,\qquad X_S\Rightarrow Z_2,\qquad
       X_H\Rightarrow X,\qquad b_\lambda|_{B_j}=L_{Z_\lambda}(f_j).
$$
单位立方记为 $B$，$p$ 遍历 $N=n^3$ 个小立方中心。本文的 $X$ 是未耦合的宏观临界磁切线。

## 识别两份报告

在 $\gamma_N$ 下给每类 $\lambda$ 一份读数
$$
      W_{\lambda,N}(g)=N^{-1/2}\sum_p g(p)\xi_{p,\lambda},
                   \quad g\in C^\infty(\overline B).
$$
在这些变量和 $p_N$ 上取任意固定有限组。其联合极限为两份独立标准白噪声 $W_1,W_2$ 的对应读数和一枚密度 $p_*$。此密度相对于两白噪声的乘积律 $\gamma$，给出
$$
                \big(W_1+\tfrac12 b_1 X,\ W_2+\tfrac12 b_2 X\big),
                                                                    \tag{1}
$$
其中 $X$ 与两份白噪声独立，两个通道共用**同一** $X$。这里 $b_\lambda X$ 只用于有界窗，按磁二点核的二次逼近取值。还有
$$
           \lim E_{\gamma_N}p_N^2
              =E_\gamma p_*^2=\mathfrak Z_X(w),\qquad
                  w=(b_1^2+b_2^2)/4.                              \tag{2}
$$
更明确地，可以用固定有限组上述窗和其上的有界 Lipschitz 函数，在原表和极限表中同时以任意精度在二次范数逼近 $p_N,p_*$。在原表上先给定精度再取足够晚的网格。

为证此言，先用独立公平符号的乘积特征函数，得到 $\gamma_N$ 下任意固定组 $W_{\lambda,N}$ 的白噪声极限。再算 $p_N\gamma_N$ 下的矩母函数。给各叶加实场 $h_i=g_\lambda(p)/\sqrt N$，记 $F_i,C_i,S_i$ 如 [交换稿 (4)](swap.md#积掉叶表)。积分掉辅助自旋后，矩母函数为
$$
        \prod_i\cosh h_i\
             \frac{E\prod_i[C_i+\theta_{\lambda_i}\tanh(h_i) S_i]}
                        {E\prod_i C_i}.
$$
第一项趋于 $\exp(\tfrac12\sum_\lambda\|g_\lambda\|_2^2)$。分母趋于一。对于分子中每一接点给出出现子集的外壳后，减一的条件均值为
$$
            \frac{\tanh(h_i)d_i}{2A c_H}\,m_i
                     +o(1)N^{-1}\rho_i^{-2\beta},
$$
$m_i$ 是中心原站的条件均值，$d_i$ 为该稿的真实格磁荷。偶项误差沿用该稿 (5)。奇项误差至多 $C N^{-1/2}\theta_{\lambda_i}\tau^\gamma d_\rho$，也有这份上盖，因 $\sqrt N/A\to1$，$\tau$ 比 $S$ 的任意逆幂还小。按同一最近距离估计，逐阶替换为单站读数，质量在 $X_H$ 单位是 $\tanh(h_i)d_i/(2A)$。分离核和条带传递给分子极限
$$
                       E_X e^{X((b_1 g_1+b_2g_2)/2)} .
$$
这就得到重权后的所有固定组极限。由 [交换稿 (2)–(3)](swap.md#无场比较)，$E_{\gamma_N}p_N^2=Z_{\rm id}(1)\to\mathfrak Z_X(w)$。极限表的密度及 (2) 可用 [报告内积](../gradient/layer.md) 的有限秩投影证明，具体地在白噪声两槽中令信号算子 $T f=(b_1 f,b_2 f)/2$，则 $T^*T=M_w$。逐阶混沌的平方和正是 $X$ 的磁矩核平方乘每一槽的一份 $w$，按 [位置点过程 (1)](../particle.md) 可和。

对任意固定的有界 Lipschitz 柱函数 $F$，写 $F_N$ 为相同窗和函数在原表的值。两种边际极限和 (2) 直接给
$$
         \lim E_{\gamma_N}|p_N-F_N|^2=E_\gamma|p_*-F|^2.            \tag{3}
$$
柱函数稠密，故得二次逼近。由 (3) 再用有界 Lipschitz 测试即得开头所说的联合收敛。这里没有给不同网格的自旋作先验的共同取样。

## 每对独立交换

以 $\pi_p$ 表只换第 $p$ 对的两枚坐标，记
$$
       T_u=\prod_p[(1-u)\mathbf1+u\pi_p],\qquad
       w_\pm=(b_1\pm b_2)^2/8 .
$$
$\pi_p$ 也指复合到函数上的算子，诸算子自伴且互相交换。$T_{1/2}=\Pi$ 是只见每对无序取值，即只见所有 $\xi_{p,1}+\xi_{p,2}$ 的条件期望。对 $0\le u\le1$，
$$
       \boxed{\quad
         \lim\langle p_N,T_u p_N\rangle_{\gamma_N}
                =\mathfrak Z_X(w_++(1-2u)w_-).
           \quad}                                                   \tag{4}
$$
收敛可取任意固定次数的 $u$ 导数。特别
$$
 \boxed{\begin{aligned}
       \lim\|p_N-\Pi p_N\|_2^2
             &=\mathfrak Z_X(w)-\mathfrak Z_X(w_+),\\
       \lim\sum_p\|p_N-\pi_p p_N\|_2^2
             &=4\,\mathfrak Z_X(w)\ E_w V(w_-).
 \end{aligned}}                                                     \tag{5}
$$
$V(f)=\int f X_1 X_2$，$E_w$ 用 $\exp V(w)$ 归一改权。$w=w_++w_-$。任一行趋零都是完整 C 的等价条件，使用 [交换稿 (1)](swap.md) 的全序列量词。

先证实 $u$ 的 (4)。在 $\gamma_N$ 上给每对独立抽取是否交换，概率为 $u$。原表与交换表的有限组读数联合趋于两对白噪声，二者间的交叉矩阵乘子为
$$
                    \begin{pmatrix}1-u&u\\u&1-u\end{pmatrix}.
$$
确实每对独立，任一固定线性组合的单对幅度为 $O(N^{-1/2})$，求和方差由 Riemann 和得到。用 (3) 在两份表各自逼近，内积极限为两个极限密度在上述联合高斯中的配对。正交改用和、差两个方向后，交叉乘子为 $1,1-2u$，故按同一混沌内积得到 (4)。包括退化高斯端点在内都适用。

说明导数传递。公平符号的第 $k$ 阶 Walsh 空间在各 $\pi_p$ 下不变。其上在联合特征基中，$T_u$ 的本征值为 $(1-2u)^j$，其中 $0\le j\le k$。要在某一对取交换奇性，该对必须恰有一枚坐标出现。由此在任意复 $u$ 紧集上，左端延拓的模至多为
$$
       \sum_{k\ge0} C^k
                    \sum_{|I|=k} |\widehat p_N(I)|^2
                         = Z_{\rm id}(C),
$$
$C\ge1$ 只依赖紧集。末项只用多项式定义，由 [交换稿 (5) 后](swap.md#双份点数与最近距离) 的复参数估计有共同上盖。故由全纯紧性可传导数。在 $u=0$ 微分，使用 $\|\pi_p p_N\|_2=\|p_N\|_2$，得 (5) 第二行。第一行由正交投影直接给出。若 $w_-\ne0$，$E_w V(w_-)>0$，可展开正系数，保留一次 $E[V(w_-)V(w)]$，其核为 $K_X^2$。同理第一行严格正。反之 $w_-=0$ 时两行皆零，故判别成立。

## 同时忘掉所有对的顺序

记 $W_\pm=(W_1\pm W_2)/\sqrt2$，相应的离散读数记 $W_{\pm,N}$。令
$$
      p_+=E_\gamma[p_*\mid W_+],\qquad
           \operatorname{Ent}_\nu(p)=E_\nu[p\log p]\quad(E_\nu p=1).
$$
则
$$
 \boxed{\quad
 \lim\big[\operatorname{Ent}_{\gamma_N}(p_N)
                 -\operatorname{Ent}_{\gamma_N}(\Pi p_N)\big]
      =\operatorname{Ent}_{\gamma}(p_*)
                 -\operatorname{Ent}_{\gamma}(p_+).
        \quad}                                                      \tag{6}
$$
确实 $p_+$ 是白噪声上加入 $(b_1+b_2)X/(2\sqrt2)$ 的报告密度。平方范数为 $\mathfrak Z_X(w_+)$。而 $W_{+,N}$ 的固定窗柱测试在所有交换下不变，故 $\Pi p_N$ 对这些测试的弱极限为 $p_+$。由 (4) 取 $u=1/2$，其二次范数也收敛。仿照 (3) 同时作两种逼近，得到 $(p_N,\Pi p_N)$ 在公平律下联合趋于 $(p_*,p_+)$。由二次界和 $x\log x$ 的增长得到 (6)。

右端非负，若 $b_1-b_2$ 非零则严格正。否则取等会由严格凸性给 $p_*=p_+$，与 (5) 第一式矛盾。故 (6) 左侧的总信息差趋于零也等价到完整 C。该信息差可在原表直接计算，它等于给定全部无序对后，有序记录的条件相对熵对真实无序对边际的积分，参照为公平表的相应条件律。

也由 (3)、(5) 看出 [单通道逼近 (7)](swap.md#作为一次趋于恒等的置换) 对应的精确损失。固定光滑窗 $g$，半胞积分版本 $W_N(g)$ 与 $W_{+,N}(g)$ 在公平律二次范数相差 $O_g(1/n)$。在任意指定联合极限列上，固定有界 Lipschitz 柱函数的极限平方误差下确界恰为
$$
                  \mathfrak Z_X(w)-\mathfrak Z_X(w_+).
$$
因为这就是 $p_*$ 到 $W_+$ 子空间的距离平方。下一页 [单对费用](fair.md) 只在每次条件化中忘掉一对，再累加全部代价。
