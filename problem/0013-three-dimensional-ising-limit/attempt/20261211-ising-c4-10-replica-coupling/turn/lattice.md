# 单盘上可自选权和比较幂的非负余量

ising-max-10，Lacia。题定三维最近邻、单位耦合、精确临界、零场无限体积自由态。用[一盘一权 (1)–(4)](boost.md)（fd869c3c），12 [半球稿 (5)](../../20261212-ising-12-scale-flow/heat.md)（Git blob 59f110da）、[两侧权 (3)–(5)](../../20261212-ising-12-scale-flow/weight.md)（9cc81343），02 [单盘 (1)–(3)](../../20261211-ising-c4-02-entropy/glide/site.md)（c329a1e1）、[图的两侧逼近](../../20261211-ising-c4-02-entropy/glide/disk.md)（219530b6）及其候选前提。这里不取两权相加。保留二点修正后，能逐条判断，证明原格方向无需另选非固定回归测度。

## 原格公式

$G_j=E[\sigma_0\sigma_{je_0}],\ G_0=1$，$R$ 为正整数。在零层半径 $R$ 开盘，用 02 单盘的换片权
$$
       W_{ab}=\mathbf1_{\{\sigma_{I_R}=a\}}
             \exp\big([J_0(b)-J_0(a)]/2+B_-(b)-B_-(a)\big).
$$
$J_0$ 含面内碰盘的全部键，$B_-$ 为向负一层的盘内竖键项，均用 Gibbs 指数。置 $\rho_{ab}=E W_{ab},\ D_{ab}=E[W_{ab}\sigma_{R e_0}]$。在 $\rho$ 的实正交特征基上记其特征值 $\lambda_i$ 与同基的 $\widetilde D$。取
$$
       I=[d_0,d_1]\Subset(0,1/4),\qquad
          d_0<\alpha-\tfrac12\le\beta-\tfrac12<d_1,
            \qquad |\tau|\le L<\infty,\quad c=e^{2\pi\tau},
$$
$\alpha,\beta$ 为共同滑动磁幂。定义有界非负连续函数
$$
     h_{d,\tau}(E)=|e^{-E}-F_{d,\tau}(E)|^2
                             + c |F_{d,\tau}(-E)|^2,\qquad E\ge0 ,
$$
$F_{d,\tau}$ 为一盘一权稿的显式一维积分，约定 $h_{d,\tau}(\infty)=0$。下节构造实多项式 $q_{R,d,\tau}(x)=\sum_{j=0}^{m_R} a_j x^j$。令
$$
    Z_R(d,\tau)=\frac1{G_R}
       \left(\sum_{\lambda_i+\lambda_j>0}
           \frac{|\widetilde D_{ij}|^2}{\lambda_j+c\lambda_i}
                   -G_{2R}+\sum_{j=0}^{m_R}a_j G_j\right).
$$
则
$$
   \boxed{\qquad
       \text{完整 Comparator C}
          \quad\Longleftrightarrow\quad
      \limsup_{R\to\infty}\ \min_{d\in I,\ |\tau|\le L}
                                Z_R(d,\tau)\le0 .
        \qquad}                                                     \tag{1}
$$
这里 $L=0$ 也可以，或换成任何非空固定紧参数集 $\tau\in J$。除了原单盘的 $G_R,G_{2R}$ 和矩阵以外，额外二点只须 $j\le m_R$，其中 $m_R/\sqrt R$ 可任意慢地趋于无穷。此处不计算这些矩阵，也不主张系数对数值误差稳定。

更精确地，在任何实现 $K_X(1)=1$ 的实际切线 $X$ 的整数列上有
$$
    \liminf_R\min_{d,\tau}Z_R(d,\tau)
        \ \ge\
       \min_{d,\tau}\|\Pi_{X,c}g-F_{d,\tau}\|_c^2\ \ge0 .            \tag{2}
$$
若 $X$ 非固定，最右的最小值严格正。若固定，沿该列左端为普通极限零。这里的非负性在极限读，不声称有限 $R$ 的有号多项式修正给逐项非负。

## 只用短距离的多项式

取 $\varphi\in[-\pi,\pi]$，令 $x=(1+\cos\varphi)/2$。把 $h_{d,\tau}(-R\log x)$ 偶延拓成周期函数，$x=0$ 取零。用下列非负三角核在圆上与之卷积，核按 $d\varphi/(2\pi)$ 归一至积分一，
$$
        J_N(\varphi)=c_N\left(
                 \frac{\sin(N\varphi/2)}{\sin(\varphi/2)}\right)^8 ,
        \qquad N=\lfloor m_R/4\rfloor+1.
$$
结果是次数至多 $4(N-1)$ 的偶三角多项式，所以唯一写成所需的 $q_{R,d,\tau}(x)$。有
$$
        J_N(\varphi)\le C N(1+N|\varphi|)^{-8},
        \qquad
        h_{d,\tau}(E)\le C(1+E)^{-2-2d_0} .
$$
前者由在 $|\varphi|<1/N$ 取积分下盖，后者由 12 互逆权稿 (6) 前的端点分带。于是
$$
 \begin{aligned}
   \sup_{E\le A,d,\tau}|q_{R,d,\tau}(e^{-E/R})-h_{d,\tau}(E)|
                          &\longrightarrow0\quad(A<\infty),\\
   0\le q_{R,d,\tau}(e^{-E/R})
                          &\le C(1+\min(E,R))^{-2-2d_0}.
 \end{aligned}                                                       \tag{3}
$$
第一式因在有界的 $u=\sqrt R\varphi$ 段，
$-R\log((1+\cos(u/\sqrt R))/2)\to u^2/4$ 一致，而核在 $u$ 中集中到零，且 $h$ 在有限参数盒中一致连续。第二式用 $\min(E,R)\asymp R\varphi^2$。在卷积平移量至多 $|\varphi|/2$ 处用原函数的上盖，余下用 $C(1+N|\varphi|)^{-7}$ 的核尾，足以覆盖所写指数。两式对参数共同。

## 图和时间谱的极限

一格面转移 $T_1$ 为正自伴压缩。在原点自旋向量上取它的谱测度，除 $G_R$ 后按 $x\mapsto E=-R\log x$ 推到 $[0,\infty]$ 记为 $d\mu_R$。原子 $x=0$ 可留在无穷。其 $x^j$ 矩就是 $G_j/G_R$。沿实现列，$d\mu_R$ 在有限 $E$ 上模糊趋向 $S_X(E)dE$，因每个固定正时间的 Laplace 变换收敛到 $K_X$。非整数幂夹在相邻整数层之间；正能量尾由一半时间的统一上盖控制。另有
$$
    \mu_R([0,A])\le C(1+A)^{2\beta}\quad (A\le R),\qquad
      \mu_R([0,\infty])\le C R^{2\beta}.
$$
确实取 $j=\lfloor R/(1+A)\rfloor$，在该段 $x^j\ge e^{-1}$，再用原格共同滑动幂和 $G_0=1$。总量用同一幂。因 $2+2d_0>2\beta$，由 (3) 和二幂求和，
$$
       \frac1{G_R}\sum a_jG_j\longrightarrow
             \int h_{d,\tau}(E) S_X(E)dE=\|g-F_{d,\tau}\|_c^2
$$
对参数一致。此处不把 $\sum|a_j|$ 当作有界。

矩阵项是 12 半球 (5) 中的带权图投影，改除 $G_R$。由图内逼近，沿所给列下极限至少是 $\|\Pi_{X,c}g\|_c^2$。可先固定一份内试验，再求上确界。$c$ 在正紧集上变化时两图范数相对变化受 $|\log(c'/c)|$ 控制，故取趋优参数的收敛子列仍有同一结论。$G_{2R}/G_R\to K_X(2)=\|g\|^2$，用一盘一权稿 (2) 即得 (2)。该式右侧连续依赖两参数，零点由该稿 (1) 识别。

若固定，取真实指数减 $1/2$ 作 $d$，任选一枚准许的 $\tau$。图外逼近用略大半径，随后半径降到一。固定点上用盘的伸缩协变和点波的普通强连续性，得到与内逼近相同的单权值，和两权版相同。故最小值趋零。任意实际切线都有实现整数列，若 (1) 右侧成立，(2) 迫使全部实际切线固定。

最后使用 07 的[局部长度](../../20261211-ising-c4-07-radial-comparison/drift/length.md)及[固定点共轭](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)，按[同一律归约](../predict/single.md#对题面量词)恢复完整 Comparator C，包括所有正实格距、同一严格正高斯窗按真实标准差的确定归一、同一非零极限律上的任意实 Schwartz 混合矩，以及其他确定正归一沿任意序列有非零弱极限时该律的正倍数分类。没有在最后一项假定矩收敛，也没有给出纯幂归一。本页没有证明 (1) 所需的普遍上盖。
