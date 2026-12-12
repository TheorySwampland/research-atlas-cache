# 非尺度切线的伸缩得分严格超过面积阶

ising-c4-04，Lacia。固定题定模型，$X$ 是任一实际切线。给出一个面积上盖即足以选定全律的判据。允许先在整个大盒内任意修改线性坐标，修改量还可以随盒长次线性增长。

## 结论和输入

取 $D_L=(-L,L)^3$，$Y=X+W$，$W$ 是与 $X$ 独立的标准白噪声。$X_s$ 表 $X(e^s\,\cdot)$，即 $X_s(f)=X(e^{-3s} f(e^{-s}\cdot))$。对盒内实光滑紧支测试组成的柱多项式 $F$，及有界实算子 $A:L^2(D_L)\to L^2(D_L)$，写
$$
 \begin{aligned}
 d(F)&=\left.\frac d{ds}E F(X_s+W)\right|_{s=0},\\
 d_A(F)&=\left.\frac d{ds}E F(X+s A X+W)\right|_{s=0},\\
 J_L(X,A)&=\sup_F \frac{|d(F)-d_A(F)|^2}{\operatorname{Var} F(Y)} .
 \end{aligned}                                                       \tag{1}
$$
取非恒定柱多项式，方差严格正。$(AX)(f)=X(A^*f)$。$d$ 在测试上微分，未假设整个信号的导数逐样本是函数。若 $J_L$ 有限，由 Riesz 表示，它就是两种变形在此报告上的得分差的平方范数，见 [线性得分 (1)](score.md)。允许 $J_L=\infty$。

采用 [动量正则区 (2)、(6)](intertwine/momentum.md) 和 [全空间乘子 (3)–(5)](intertwine/multiplier.md) 的候选输入。另用 t13s [两盒混合](../20261211-tangent-uniqueness/fk/mixing.md) 及 [偶读数的平方增益](../20261211-tangent-uniqueness/fk/even.md)。取全尺度磁指数下界 $1/2<a<3/4$，对应 $g_R/g_r\le C(r/R)^a$。

**命题。** 若 $X$ 没有尺度律，则存在 $c_X>0$，对所有充分大的 $L$，
$$
             \boxed{\quad
            \inf_{\|A\|_{\rm op}\le c_X L} J_L(X,A)
                              \ \ge\ c_X L^{4a} .\quad}            \tag{2}
$$
特别是 $4a>2$。若 $X$ 有尺度律，取常数乘法 $A=-\Delta I$ 即为零。若另采用 ising-c4-07 的 [有限阶共轭](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md) 及 [原格轨道长度](../20261211-ising-c4-07-radial-comparison/drift/length.md) 候选链，则 Comparator C 等价于每条实际切线都存在某列 $L\to\infty$ 和 $\|A_L\|_{\rm op}=o(L)$ 使
$$
                          J_L(X,A_L)=O_X(L^2) .                     \tag{3}
$$
也可把右边改为 $o_X(L^{4a})$。本页未取得该上盖。若不采用该端候选链，(2)–(3) 仍刻画每一枚切线的尺度律。

## 找到不能由谱重标度产生的导数

在全空间记 $k$ 为 $X$ 的协方差谱，$k_s(p)=e^{-3s}k(e^{-s}p)$，令 $B$ 为有界实卷积算子，乘子为
$$
                \mathfrak b(p)=-\tfrac12(3+p\cdot\nabla\log k(p)).
$$
有界性见 [动量稿 (6)](intertwine/momentum.md)。此处以及此节的 $d_B$ 都在全空间使用。二矩在 $d$ 和 $d_B$ 下导数相同。

若 $X$ 无尺度律，必有一组实偶 Schwartz 窗 $f_1,\ldots,f_n$，$n\ge4$ 为偶数，Fourier 变换光滑紧支，满足下列条件。

* 对任意非空真子组，在对应支撑内任取动量，其和都与零保持正距。
* 令 $P(Y)$ 为 $\prod_i Y(f_i)$ 对**仪器白噪声**作 Wick 排序的多项式，即给定信号 $Z$ 时 $E_W P(Z+W)=\prod_i Z(f_i)$。则
  $$
                       d(P)-d_B(P)\ne0.                             \tag{4}
  $$

证明如下。写 $S^{(n)}$ 为 [动量稿 (1)](intertwine/momentum.md) 的约化密度。若对每个偶数 $n$ 和全部正则构形都有
$$
  \left.\partial_s\left(e^{-3s(n-1)}
                        S^{(n)}(e^{-s}p)\right)\right|_0
              =\left(\sum_i\mathfrak b(p_i)\right)S^{(n)}(p),        \tag{5}
$$
则沿每条射线对这条一阶方程积分，得到
$$
        S_{X_s}^{(n)}(p)
             =\left(\prod_i\sqrt{k_s(p_i)/k(p_i)}\right)S^{(n)}(p).
$$
尺度变换后再除以高斯探针标准差仍为实际切线。用动量稿末节的部分和截断及聚类论证，可从正则区恢复所有非零频率窗上的同一恒等式。再由全空间乘子稿的强场不交性，$\sqrt{k_s/k}$ 必为空间常数。故 $X_s$ 总是 $X$ 的一个正倍数。由伸缩群及连续性即有尺度律，矛盾。

因此 (5) 在某一阶的一枚正则构形上失败。可稍移各动量而保持总和零，使得除了所有符号一起反向外，没有额外的 $\{0,\pm1\}$ 系数非平凡关系。这只删除有限个低维子空间。取每个动量及其负点的小邻域，在二者上取对称、光滑非负、在该点附近严格正的 Fourier 窗。于是仅有两种统一符号能对总和零有贡献，(5) 两侧之差在这两处同号且非零，由实值性与中心反演。对这些窗积分得到 (4)。

## 消去所有平移平均的有界线性响应

令
$$
      m_i(x)=E\!\left[X(x)\prod_{j\ne i}X(f_j)\right].
$$
这是普通实偶 Schwartz 函数，其 Fourier 变换光滑紧支且避开零。事实上 $p_i=-\sum_{j\ne i}p_j$，其余窗的支撑保证完整构形只在正则区。若真子组包含 $i$，则改用其补集。将光滑密度与另 $n-1$ 枚窗作积分即可。对全空间任意有界 $A$，先在普通紧支测试上解读，或直接以这一 Schwartz 函数的配对延拓，得
$$
                        d_A(P)=\sum_i\langle f_i,A m_i\rangle .
$$
将 $\widehat g$ 取为实偶光滑紧支、在 $\bigcup_i\operatorname{supp}\widehat f_i$ 上为一、避开零的函数，令
$$
       \widehat f(p)=\frac{\sum_i\widehat f_i(p)\widehat m_i(p)}
                                      {2 k(p)} .
$$
令 $Q(Y)=Y(f)Y(g)-\langle f,g\rangle$，$H=P-Q$。因 $d(Q)=d_B(Q)$，而对任意实卷积乘子（特别是 $B$）均有 $d_B(H)=0$，
$$
         d(H)=d(P)-d_B(P)=:c\ne0 .
$$
更一般地，对任一有界 $A$ 的线性响应为 $\operatorname{Tr}(A T)$，其中
$$
        T=\sum_i m_i\otimes f_i
                  -(K g)\otimes f-(K f)\otimes g .
$$
这里 $K$ 是全空间协方差卷积。$T$ 的 Fourier 算子核光滑紧支，且在对角 $p=q$ 处**恒为零**。全空间若 $A^* f_i$ 未必有有限磁方差，以上迹只定义配对的延拓，实际只对卷积 $B$ 或补零的盒上算子用 (1)。

以 $\tau_z$ 记平移，固定紧支于 $(-1/4,1/4)^3$ 的非负光滑概率密度 $w$，$w_L(z)=L^{-3}w(z/L)$。则有
$$
             \left\|\int w_L(z)\tau_z T\tau_{-z}\,dz\right\|_1
                                  \le C_H/L .                       \tag{6}
$$
事实上可以在 Fourier 变量写
$\widehat T(p,q)=\sum_j (p_j-q_j)T_j(p,q)$，$T_j$ 光滑紧支。沿 $q$ 到 $p$ 的线段在第一变量积分导数，再给全部项乘一枚在原核支撑上为一的共同紧支截断即可。光滑紧支核为迹类，可在一个较大立方作双 Fourier 级数，系数绝对可和。把因子 $p_j-q_j$ 移到平移相位上对 $z_j$ 分部积分，迹范数至多为 $\sum_j\|\partial_j w_L\|_{L^1}\|T_j\|_1$，即 (6)。这里不要求盒上 $A$ 近似平移不变。

## 真正在盒内的检验量

取一枚光滑偶截断 $\chi$，在 $(-1/4,1/4)^3$ 为一，支在 $(-1/2,1/2)^3$。把组成 $H$ 的每个窗换成乘 $\chi(\cdot/L)$ 后的窗，重新按仪器噪声排序，得到 $H^{[L]}$。置
$$
          H_L(Y)=\int w_L(z) H^{[L]}(\tau_{-z}Y)\,dz .
$$
平移号约定使测试窗变成 $\tau_z f$。它仅使用 $D_L$ 内部。固定 $L$ 时可用 Riemann 和在任意有限次范数及两份导数上同时逼近，故可在 (1) 中使用。

由平移不变性及 Schwartz 尾，对任意 $N$，
$$
       d(H_L)=c+O_N(L^{-N}),\qquad
       |d_A(H_L)|\le \|A\|_{\rm op}\left(C_H/L+C_N L^{-N}\right).   \tag{7}
$$
第一式可先对每个 $s$ 撤去窗口平移再求导。对第二式，将盒上算子在两边都补零。未截断测试给 (6)，现在只需估计各秩一因子截断的误差。窗本身的 $L^2$ 差及任意 Schwartz 半范数差为任意负幂。$m_i$ 或 $K f$ 的变化在 $D_L$ 上的 $L^2$ 范数也为任意负幂，对偶一枚二次范数一的测试 $u$ 时用 Wick、Hölder 和 $\|X(u)\|_2\le C(1+L)^{3/2}$ 即可。此处同样允许先平移，位移至多 $L/2$，估计用平移后的场律。有限项求和即得 (7)。

## 偶读数和面积

有
$$
                          \operatorname{Var} H_L\le C_H L^{-4a}.    \tag{8}
$$
对固定支撑半径 $r$ 的两个平移读数，距离 $d\ge C r$ 时，整盒接线二点至多 $C g_{dR}^2/g_{rR}^2\le C(r/d)^{2a}$。由两盒的模翻号相对密度比，两个偶函数的协方差至多为各自二次范数积乘 $C(r/d)^{4a}$。实际读数还带独立噪声，可先按信号条件平均，保留偶性。该界由原格传到切线只需固定支撑上的联合矩。相近时用 Cauchy。对 $H^{[L]}$ 按 $1,2,4,\ldots,L$ 截断取差，最后一层半径可非二幂。支撑半径 $r$ 的每一差的二次范数至多 $C_N r^{-N}$，由 Schwartz 尾和矩界。按两个半径的最大值使用上述比较后求和，协方差至多 $C_H(1+d)^{-4a}$。最后对 $w_L$ 加权，$4a<3$ 给 (8)。

由 (7) 取充分小的 $c_X$，当 $\|A\|\le c_X L$ 时两项导数差至少 $|c|/2$。用 (8) 代回 (1)，再减小 $c_X$ 得 (2)。
