# 在所有谱序切口上的控制

**结论**　可把[正曲率极限](curvature.md)从切口平均提升到指定切口的一致期望估计。若测试函数在零频至少二次消失，还可把最大值放在期望内。证明在谱序上得到一致连续性，使用四次相互作用的固定阶双根矩，不需要微观能级间距估计。

## 陈述

沿用 [curvature.md](curvature.md) 的 $T_{ij},\omega_{ij},\nu,\nu_+,R_m$，补 $R_0=0$。定义确定的连续函数
$p(u)=\phi(\Phi^{-1}(u))$，端点 $p(0)=p(1)=0$。这里 $m$ 表示切口编号，$0\le m\le D$。有

$$
 \mathbb E\max_m\left|
 R_m(x^2 g(x))-\tfrac12 p(m/D)\nu_+(x^2g(x))\right|\longrightarrow0
 \tag{1}
$$

对每个连续且至多多项式增长的 $g$ 成立。对每个有界连续 $f$，有

$$
 \boxed{\quad
 \max_m\mathbb E\left|R_m(f)-\tfrac12 p(m/D)\nu_+(f)\right|
 \longrightarrow0 .\quad} \tag{2}
$$

对全质量另有
$\mathbb E\max_m(\tfrac12 p(m/D)-R_m(1))_+\to0$。没有证明 $\mathbb E\max_m(R_m(1)-\tfrac12 p(m/D))_+\to0$。

## 逐行矩的平方误差

写 $K=\sqrt N H$，$\nu_i=\sum_j T_{ij}\delta_{\omega_{ij}}$，$\mathscr L=[K,\cdot]$。下面使用每个固定整数 $l\ge0$ 的估计

$$
 \mathbb E\,\frac1D\sum_i
   |\nu_i(x^l)-\nu(x^l)|^2\le C_l/N .
 \tag{3}
$$

为此考虑
$G_l=M^{-1}\sum_{|S|=4}\Gamma_S\mathscr L^l(\Gamma_S)$。
其能量对角元为 $\nu_i(x^l)$。给出固定矩的计数以核对误差，并说明用到的[旧单元输入](https://github.com/TheorySwampland/syk-r-concentration/blob/411fd04ba45ef1d7f078fe6322e1879fbd144ae1/research/syk-strong-subsystem-eth/work/dynamical-limit.md)。

展开一次对四元组 $I$ 的交换子，只有与当前 Clifford 支撑奇交的项非零，每次翻转支撑 $I$ 并贡献绝对系数 $2\sqrt{N/M}$。按标准高斯 Wick 配对。对每一对的第一次出现，必须使用一个当前活跃指标。若只用这一个旧指标和三个全新指标，就有 $\binom{N-O_l(1)}3$ 种新指标选择。若用了至少两个已出现的指标，只有 $O_l(N^2)$ 种选择。与每对的 $4N/M=O(N^{-3})$ 相乘，至少出现一次后一种情形的所有项合计为 $O_l(1/N)$。每个幸存的新三元组在计入归一化后贡献 $16+O_l(1/N)$。固定个数的词、配对、活跃位置使常数只依赖于 $l$，所有末端迹的模长至多一。

对单个起始单项式，这给出
$\mathbb E\tau G_l=\nu(x^l)+O_l(N^{-1})$。
具体地，第一次出现只引入单个旧指标的词构成以各个初始指标为根的森林。每条边第二次出现时必须先让三个子分支回到各自的起始 Majorana，因为闭合后每个子分支只能在内部继续，非零交换子不可能把非平凡 Clifford 单项式变成恒等。未闭合边的对称差不可能为空，取最深的一条就有新的叶子留下。因此每个根先作三个可交错的完整子历程，闭合后再作一个根历程。不同根之间可任意交错，无相交支撑的交叉配对不产生负号。该计数正是旧稿 (8)–(10) 的单根矩递归及四重卷积。奇矩为零。

对于 $\mathbb E\tau G_l^\dagger G_l$，先独立均匀取两个四元组 $S,S'$。交叠的比例为 $O(1/N)$，每对起始集合的绝对矩贡献按上段计数一致有界。对不交集合，从内至外依次展开两个交换子历程，两个起始集合均预先标为用过。若 Wick 有横跨两个历程的配对，在第二个历程中第一次遇到这种配对时，其四元组只含第一个历程的指标，与当前活跃支撑不交，交换子为零。这里假定所有首次出现都引入三个全新指标，因而两个森林在此之前没有合并。故主项只能分别在两个历程内配对，变量互不交叠，且相位和计数分别相乘，避开先前使用的固定个数指标只损失 $O_l(1/N)$。于是
$\mathbb E\tau G_l^\dagger G_l=\nu(x^l)^2+O_l(N^{-1})$。
相减并压到能量对角即得 (3)。

## 二次及以上偶次权

取 $l=2r-1$，$r\ge1$。奇性使同侧项抵消，精确地有

$$
 R_m(x^{2r})=\frac{\sqrt N}{D}\sum_{i\le m}\nu_i(x^{2r-1}).
 \tag{4}
$$

定义 $q_{N,r}$ 为在 $m/D$ 上取这些值的分段线性插值。由 (3)、(4) 和 Cauchy–Schwarz，

$$
 |q_{N,r}(u)-q_{N,r}(v)|
    \le Z_{N,r}\sqrt{|u-v|},\qquad
 Z_{N,r}^2=\frac ND\sum_i|\nu_i(x^{2r-1})|^2,\qquad
 \mathbb E Z_{N,r}^2\le C_r .
 \tag{5}
$$

这也可由分段导数的 $L^2$ 范数直接得到。对于 $r=1$ 还可核对
$R_m(x^2)=-N(1-\kappa_4)D^{-1}\sum_{i\le m}\lambda_i$，
其中 $\kappa_4=1-8[\binom{N-4}{3}+N-4]/M$ 是四次共轭通道作用于四次单项式的本征值，因一次或三次相交时反号。于是 $N(1-\kappa_4)\to32=\nu(x^2)/2$。

令 $F_N$ 为经验分布函数。则 $q_{N,r}(F_N(y))$ 就是能量切口 $y$ 对应的值。对固定紧支撑 Lipschitz 函数 $b$，

$$
 \int_{\mathbb R} b(y)\,q_{N,r}(F_N(y))\,dy
 =\frac1D\sum_{i<j} T_{ij}\omega_{ij}^{2r}
    \operatorname{avg}_{[\lambda_i,\lambda_j]} b .
$$

把每段平均换成两端点的均值，绝对误差的期望为 $O_{r,b}(N^{-1/2})$，因为每段长 $|\omega_{ij}|/\sqrt N$，而 $2r+2$ 阶平均矩有界。换后为 $(2D)^{-1}\sum_i b(\lambda_i)\nu_i(x^{2r})$，由 (3) 与高斯全局律得极限为 $\tfrac12\nu(x^{2r})\int b(y)\phi(y)\,dy$，收敛在 $L^1$ 中。

由 (5) 可把积分左侧的 $F_N$ 换成 $\Phi$，因为 $\sup_y|F_N(y)-\Phi(y)|\to0$ 依概率成立且有界。取 $b(y)=\phi(y)l(\Phi(y))$，其中 $l$ 为 $(0,1)$ 上紧支撑 Lipschitz 函数，再令 $u=\Phi(y)$，就得到 $q_{N,r}$ 对这些测试的 $L^1$ 弱积分极限 $\nu(x^{2r})p(u)/2$。对有限网点取小邻域的光滑概率密度，再由 (5) 控制网点及网点之间的误差，端点值均为零。故

$$
 \mathbb E\sup_{0\le u\le1}
 \left|q_{N,r}(u)-\tfrac12 \nu(x^{2r})p(u)\right|\to0 .
 \tag{6}
$$

## 一致性和零频

将正测度 $R_m$ 乘以 $x^2$ 后，(6) 给出一致的全部偶次矩控制。为证 (1)，若失败，取坏子列，再取子列使全部这些矩的最大误差几乎必然同时趋零。对这样的固定样本序列，可任意选取 $m_N$，再取子列使 $m_N/D$ 收敛。测度紧性及更高矩界使任一弱极限都具有 $x^2\nu_+(dx)$ 的相应常数倍的全部偶次矩。旧稿 (6)–(7) 给出 $\nu$ 在零附近的有限指数矩，故把测度等分到正负轴后由矩唯一性可知弱极限唯一，包含质量为零的情形。更高阶矩还保证对至多多项式增长的连续 $g$ 积分收敛。取达到最大误差的 $m_N$ 即知 (1) 中的随机变量依概率趋零。由 (5) 对更高矩给出的二阶界可得一致可积性，完成 (1)。

现在用 (1) 处理零频以外的正权重，令 $0\le\chi\le1$ 连续，原点邻域内为零，$\nu_+(\chi)$ 任意接近一。可如此选择是因 $\nu$ 没有零原子。于是
$\mathbb E\max_m|R_m(\chi)-\tfrac12 p(m/D)\nu_+(\chi)|\to0$。
另一方面，Ky Fan 正切口公式给出

$$
 \mathbb E R_m(1)=-\frac1{2D}\mathbb E\sum_{i\le m}\lambda_i .
$$

按 $r=1$ 的精确式子和 (6)，右侧与 $p(m/D)/2$ 之差一致趋零。因此
$\limsup_N\sup_m\mathbb E R_m(1-\chi)
\le\tfrac12\|\phi\|_\infty(1-\nu_+(\chi))$。
这证明了 (2) 及 (1) 后所述的单侧上确界结论。

特别地，对任意确定 $\eta_N\downarrow0$，
$\max_m\mathbb E R_m(\mathbf1_{[0,\eta_N]})\to0$。
切口可以预定成任意谱序，但此式没有给出对所有依样本选取的切口的期望上界。它也没有给出消除 $j-i$ 权重所需的指数精度。[一阶逆能隙判据](bending.md)尚未闭合。
