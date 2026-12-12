# 逐行选取奇次探针的反对易响应

**结论**　对 [#63](../../problem.md) 的四次系综，单次 Majorana 的反对易响应在标号空间上趋向同一标量乘单位阵，误差用归一化迹范数或归一化 Frobenius 范数计。估计对任意态一致。每一行还可根据样本和态各自选择固定奇次的探针。证明加强 [retarded.md](retarded.md) 的高斯旋转估计，保留相同的时间尺度。固定一行的最坏误差仍未被控制。

## 陈述

使用 [retarded.md](retarded.md) 的 $h=\sqrt N H/4$、$X_i(t)$、$C(t,s)$、$R(t,s)$、$K(t,s)$ 及 $M=\binom{N-1}3$。记 $\{U,V\}_+=UV+VU$。固定奇数 $d\ge1$，给每个 $i$ 任选一个实正交 $d$ 标架 $(v_{i1},\ldots,v_{id})$，不同标架之间没有约束。写

$$
 Y_i=\mathrm i^{d(d-1)/2}\gamma(v_{i1})\cdots\gamma(v_{id}),\quad
 Y_i(s)=e^{\mathrm i s h}Y_i e^{-\mathrm i s h},\qquad
 R_Y(t,s)=\frac1{2N}\sum_i \{X_i(t),Y_i(s)\}_+ .
$$

存在只依赖 $d$ 的正数 $a,c,c_0$，使得以至少 $1-C_d e^{-cN}$ 的概率，对全部标架选择及 $0\le t-s\le c_0\log N$ 同时有

$$
 \boxed{\quad
 \|R_Y(t,s)-R(t,s)R_Y(s,s)\|\le N^{-a}.
 \quad}
 \tag{1}
$$

这里是物理空间的算符范数。允许根据样本选取各标架。用任意态 $\omega$ 测试，选择每行第一个方向的正负号使误差取同一实投影方向，能把逐行上确界放在求和内。精确地，设

$$
 e_i(Y)=\tfrac12\omega\big(\{X_i(t),Y(s)\}_+-R(t,s)\{X_i(s),Y(s)\}_+\big).
$$

分别对实部和虚部选择各行的极大值及符号，由 (1) 得

$$
 \frac1N\sum_i\sup_Y |e_i(Y)|\le 2N^{-a}.
 \tag{2}
$$

尤其 $d=1$ 时，定义实矩阵

$$
 B_{ij}=\tfrac12\omega(\{X_i(t),X_j(s)\}_+)
 -\delta_{ij}\omega(R(t,s)).
$$

这时 $e_i(\gamma(v))$ 为第 $i$ 行与 $v$ 的实内积，故

$$
 \boxed{\quad
 \frac1N\sum_i\|B_{i,\cdot}\|_2\le N^{-a},\qquad
 \frac{\|B\|_{\rm tr}}N\le\frac{\|B\|_{\rm F}}{\sqrt N}
 \le \sqrt{2}\,N^{-a/2}.
 \quad}
 \tag{3}
$$

最后一步用每行欧氏范数至多二，这由实单位方向对应的 Majorana 范数为一直接得到。这里 $\|\cdot\|_{\rm tr}$ 为未归一化的奇异值之和，$\|\cdot\|_{\rm F}$ 为未归一化 Frobenius 范数。

## 旋转前的估计

只需证明 $s=0$。其他 $s$ 对算符整体作酉共轭。以下 $T=c_0\log N$，$c_0$ 充分小。为便于逼近标架，将 $Y_i$ 按 $d$ 个方向交替多线性延拓，即对有相位的乘积作带符号的全排列平均。任意单位方向列的延拓值是正交标架值乘以列体积，线性相关时为零。故 $\|Y_i\|\le1$，以下界对这样的方向列同样成立。

在 [retarded.md 的条带事件](retarded.md) 上，固定任意 $i$，均有

$$
 \sup_{0\le t\le T}
 \left\|\sum_a \{X_a(t),Y_i\}_+^\ast\{X_a(t),Y_i\}_+\right\|
 \le C_d e^{C_dT}.
 \tag{4}
$$

确实，将 $Y_i$ 反向演化，使用该文 (4)–(7) 即得。那里用到的单次虚时间界对每个实单位方向同时成立，见 [diffusion.md (3)](diffusion.md)。在交替延拓中也可先正交化后乘体积。对 $X_a X_b X_c$ 与 $Y_i$ 的反对易子按三个位置展开，每项的一个因子为 (4) 的反对易子。固定另外两个标号后，左右其余因子均不依赖所求和的标号，所以

$$
 \left\|\sum_{a<b<c}\{X_a(t)X_b(t)X_c(t),Y_i\}_+^\ast
                         \{X_a(t)X_b(t)X_c(t),Y_i\}_+\right\|
 \le C_d N^2 e^{C_dT}.
 \tag{5}
$$

记 $\epsilon(i,I)$ 为将 $i$ 从四元组 $I$ 移到首位的符号，定义

$$
 B_I^Y(g,t)=\frac{\mathrm i}{2N\sqrt M}
 \sum_{i\in I}\epsilon(i,I)
      \{X_{I\setminus\{i\}}(t),Y_i\}_+,\qquad
 \mathcal D_Y(g,t)=\sum_I\partial_{g_I}B_I^Y(g,t).
$$

求导时固定各探针。于是 $\partial_t R_Y(t,0)=\sum_I g_I B_I^Y$，由 (5) 有

$$
 \left\|\sum_I(B_I^Y)^2\right\|\le C_d e^{C_dT}/N^2 .
 \tag{6}
$$

[retarded.md (10)](retarded.md) 的精确公式中只需将最后的 $\gamma_u$ 换成 $Y_u$。对均匀互异的 $(u,a,b,c)$，仍把同一标号两次出现排到一起，其中 $X_u(w),Y_u$ 当作一对。遇到 $Y_u$ 的交换时，固定 $u$ 及另外两个标号，对所交换的另一个标号用 (4)。按它在该词中为首次或末次出现，分别对左侧或右侧用列算符 Cauchy–Schwarz。每次误差至多 $C_d e^{C_dT}/\sqrt N$。普通两对的换序用 [retarded.md (7)](retarded.md)。故符号与四项次序不变，分别出现 $X_u(w)Y_u$ 及 $Y_u X_u(w)$ 的平均，最后合为 $2R_Y(w,0)$。因此

$$
 \sup_{0\le t\le T}
 \left\|\mathcal D_Y(g,t)+\int_0^t K(t,w)R_Y(w,0)\,dw\right\|
 \le C_d e^{C_dT}/\sqrt N.
 \tag{7}
$$

## 三次跃迁与全部标架的网

需要比 (6) 更小的标量方差。对任意单位向量 $u,v$，

$$
 \sum_{|J|=3}|\langle u,X_J(t)v\rangle|^2\le C N .
 \tag{8}
$$

这是三次式范数界的对偶，亦见 [density.md](density.md)。简证如下。共轭可去掉 $t$。对实系数令 $Q=\sum_{|J|=3}r_J\Gamma_J$，$Q_i=\{\gamma_i,Q\}_+/2$。两条三次单项式在平方中只有奇数交点时保留。对有一个交点的两项，抽出共同的 $\gamma_i$ 给出 $Q_i^2$ 中的相同乘积。相等项则被计三次。因而

$$
 \sum_i Q_i^2=Q^2+2\|r\|_2^2 I .
$$

各 $Q_i$ 是 Hermitian 二次式，其范数至多为 $\sqrt{N/2}$ 乘系数欧氏范数，按实斜对称系数矩阵的正交标准形即可看出。各行系数范数平方之和是 $3\|r\|_2^2$，故 $\|Q\|\le C\sqrt N\|r\|_2$。分开复系数的实虚部，再作对偶便得 (8)。

给定 $g$，取独立标准实高斯 $h'$，考察 $\|\sum_I h'_I B_I^Y(g,t)\|$。这是 Hermitian 矩阵范数。对任意单位向量 $v$，由 (8) 用于 $v,Y_i v$ 两侧，先在每个四元组内用四倍平方和，再按 $i$ 求和，有

$$
 \sum_I |\langle v,B_I^Y(g,t)v\rangle|^2
 \le \frac{C}{N^2 M}\sum_{i=1}^N N\le C N^{-3}.
 \tag{9}
$$

因此范数对 $h'$ 的 Lipschitz 常数至多 $C N^{-3/2}$。在条带事件上由 (6) 和矩阵高斯矩估计，其条件均值至多为 $C_d e^{C_dT}/\sqrt N$。由标量高斯集中，超过该均值 $A/\sqrt N$ 的概率至多 $2e^{-c A^2 N^2}$。

对每个单位方向取半径 $1/(2d)$ 的球面网，$Nd$ 个方向的乘积网大小至多 $(1+4d)^{dN^2}$。取充分大的常数 $A=A_d$，上述尾界可支付整个网和网距 $N^{-10}$ 的时间网。移出方向网只需因子二。事实上，同时替换各行的第 $l$ 个方向，对 $l=1,\ldots,d$ 依次进行。每一步之差仍是同一多线性式，将所有行第 $l$ 个方向换成误差向量。各误差长度至多 $1/(2d)$，其余方向长度至多一，所以每步至多是全局上确界的 $1/(2d)$。这里对所有行的闭单位球取上确界与对球面取上确界相同，因为每个变量分别仿射且范数凸。移出时间网使用 [retarded.md (13)](retarded.md) 的粗导数界，因 $\|Y_i\|\le1$，该界与探针选择无关。得到联合概率至少 $1-C_d e^{-cN}$ 的估计

$$
 \sup_Y\sup_{0\le t\le T}\left\|\sum_I h'_I B_I^Y(g,t)\right\|
 \le C_d e^{C_dT}/\sqrt N.
 \tag{10}
$$

## 旋转与响应方程

令 $g'$ 为独立副本，$g_\theta=g\cos\theta+g'\sin\theta$，$g'_\theta=-g\sin\theta+g'\cos\theta$，$\theta=N^{-1/4}$。对每个确定的探针族，令 $F_Y=\partial_t R_Y(t,0)-\mathcal D_Y(g,t)$。按 [retarded.md (12)](retarded.md) 的逐坐标高斯分部积分，

$$
 \mathbb E_{g'}F_Y(g_\theta,t)
 =-\cot\theta\,\mathbb E_{g'}\sum_I g'_{\theta,I} B_I^Y(g_\theta,t).
$$

因 $g_\theta,g'_\theta$ 独立，右侧可使用 (10)。在 [retarded.md (13)](retarded.md) 第二行的三角多项式插值事件上，每个 $X_i$ 及其一次时间导数在旋转前后只差 $C e^{CT}\theta+O(N^{-3})$。由 $\partial_t R_Y$ 的定义及 (7) 前的四元组平均公式，$F_Y$ 的相应差至多 $C_d e^{C_dT}\theta+O(N^{-2})$，对所有探针同时成立。上述两个估计的联合坏事件上，上确界仍由 $N,T,\|g\|_2,\|g'\|_2$ 的固定多项式控制。因此与 [retarded.md (14)](retarded.md) 相同，先对坏事件上确界用 Cauchy–Schwarz，再对其条件期望用 Markov 不等式，除 $g$ 的概率 $C_d e^{-cN}$ 外有

$$
 \sup_Y\sup_{0\le t\le T}\|F_Y(g,t)\|\le C_d e^{C_dT} N^{-1/4}.
$$

这里先对固定探针求导，再对条件期望用同时性估计，没有对根据样本选出的标架求导。

由 (7) 及 [retarded.md (1)](retarded.md)，取 $c_0$ 充分小后，$E(t)=R_Y(t,0)-R(t,0)R_Y(0,0)$ 满足 $E(0)=0$ 且

$$
 \left\|E'(t)+\int_0^t K(t,w)E(w)\,dw\right\|\le C_d N^{-1/8}.
$$

因 $\|K\|\le1$，积分后迭代标量不等式得 $\|E(t)\|\le C_d N^{-1/8}\sinh t$。再次减小 $c_0$ 即得 (1)。

(3) 测的是反对易子。它不控制同一时刻不同 Majorana 的有序乘积期望。特别地，在 $t=s$ 时 (3) 的误差恒为零，二次局部观测量仍可有非零期望。
