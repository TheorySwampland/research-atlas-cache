# 传播长度比的全部分位有速度界

Lacia，ising-c4-07。沿用[截锥模谱稿 (1)–(8)](spectrum.md)和[内部质量型 (3)–(5)](../../20261211-ising-c4-02-entropy/review/internal.md)、[径向双交换子 (4)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#对数长度上的闭型)的候选前提。$M$ 是内部质量，$H=M^2$，$\Lambda=\sqrt\kappa$ 为真实长度，$J$ 是归一化迹列，$v$ 为单位质量标签，$m$ 为长度乘子。用 $d_0=1$、$d_n(\xi)=\|m(\xi+in)\|^2$，不要求预先排除零长度。

## 结论

沿任意 $N\to\infty$ 取一列子列，使 $d_n(Nx)$ 在 $x>0$ 上对每个整数 $n\ge0$ 弱星收敛。存在单位区间上均匀的随机指标 $\omega$ 及可测函数 $p_x(\omega)$，使
$$
 \boxed{\begin{aligned}
   0\le p_x\le x,\qquad |p_x-p_y|&\le |x-y|\qquad(x,y>0),\\
             d_n(Nx)&\longrightarrow
            \mathbf E[(p_x/x)^{2n}]\quad\text{弱星}.
 \end{aligned}}                                                     \tag{1}
$$
$\omega\mapsto p_x(\omega)$ 可以取分位函数，全部 $x,y$ 使用同一指标。记
$$
                 A_x=\frac{x^2-p_x^2}{2x}.
$$
则[截锥模谱稿 (1)](spectrum.md#结论)在 $\mathcal R_N=N$ 给
$$
 \boxed{\begin{aligned}
     \lim_N\langle\Psi,F(K_N^+/N)\Psi\rangle
          &=\int \mathbf E[F(A_x)]\,d\omega_\Psi,\qquad x=M^2/b,\\
     \tfrac12(1-p_x/x)^2
            &\le\partial_x A_x\le\tfrac12(1+p_x/x)^2
                                    \quad\text{几乎处处}.
 \end{aligned}}                                                     \tag{2}
$$
第一式对所有固定单迹波 $\Psi$ 和有界连续 $F$，极限沿同一子列。故归一的模谱在这些压缩上没有逃往无穷。分位约束对整个分布成立，即使投到标准部分的迹列为零也成立。这里的随机指标只耦合各时刻的边际分布，没有将不同时刻的长度测量认作强交换。

## 从真实长度取得概率

取正半轴任意紧支光滑波 $g$，先设 $\|g\|_2=1$ 且支在 $[a_0,a_1]\Subset(0,\infty)$。固定 $t>0$，在真实波
$$
                 \zeta_N(t)=e^{-iNtH/2}Jg
$$
上测 $\Lambda/N$。令 $l_n(x)$ 是 (1) 所取 $d_n$ 的弱星极限。有
$$
    \lim_N\langle \zeta_N(t),F(\Lambda/N)\zeta_N(t)\rangle
       =\int_0^\infty |g(M)|^2
                      \int_{[0,1]}F(tM r)\,\rho_{tM^2}(dr)\,dM       \tag{3}
$$
对所有有界连续 $F$，其中 $\int r^{2n}\rho_x(dr)=l_n(x)$，暂按几乎处处的可测代表读。

细节如下。先按[高频稿 (7)](../metric/front.md#两次去掉二次相位)换单位，$\Lambda/N$ 的分布对有界测试等于在
$$
             V[e^{iN\lambda^2/(2t)}t^{-1/2}g(\lambda/t)]
$$
上测 $\Lambda$ 的分布加 $o(1)$。这里 $\lambda$ 暂指参考长度，$V=J\mathcal H$。替换波精确支在 $\Lambda\le t a_1$。只对替换波取长度偶矩，用[模谱稿 (6)](spectrum.md#整数高度展开)之前的乘子恒等式，得到第 $2n$ 阶矩为
$$
       \int d_n(\xi)
         \left|\mathcal F_y\left[
           e^{iN e^{2y}/(2t)}e^{(n+1/2)y}t^{-1/2}g(e^y/t)
                                     \right](\xi)\right|^2d\xi .
$$
[模谱稿 (7)](spectrum.md#对整列振幅统一的定相)的定相给
$$
           \int |g(M)|^2(tM)^{2n}d_n(NtM^2)dM+o(1)
                \longrightarrow\int |g(M)|^2(tM)^{2n}l_n(tM^2)dM .
$$
这步未在普通范数逼近上直接取无界矩。

以 $t=1$ 在 $M_0>0$ 附近取一族支撑缩向该点、平方为光滑近似单位的 $g$。在全体 $l_n(M^2)$ 的共同 Lebesgue 点，以上替换波测得的紧支撑概率先送 $N\to\infty$，再送 $g$ 的宽度到零，各可取弱极限。把长度除以 $M_0$ 后，所得概率支在 $[0,1]$，各偶矩正是 $l_n(M_0^2)$。偶多项式在 $[0,1]$ 一致稠密，故概率唯一，亦因各矩可测而可测。在零测例外集上任取常值概率。回到任意固定 $t$ 和 $g$，同一稠密性在 $[0,t a_1]$ 上给出 (3)。

## 局域流的速度

取实 $h\in C_c^\infty(0,\infty)$，$F(l)=\int_0^l h(r)^2dr$，$R=\Lambda/N$。对质量在 $[M_0-\epsilon,M_0+\epsilon]$ 内的单位波 $\zeta\in\operatorname{Dom}\Lambda$，$0<\epsilon<\min(1,M_0/2)$，有
$$
 \boxed{\quad
    \left|\frac N2\, i[H,F(R)](\zeta,\zeta)\right|
          \le M_0\|h(R)\zeta\|^2
                           +C_{M_0,h}(\sqrt\epsilon+N^{-1}) .
       \quad}                                                       \tag{4}
$$
在 (3) 的应用下 $\zeta$ 还在 $\operatorname{Dom}\Lambda$，因为质量波的紧支光滑性和三半阶支撑比较给任意固定 $N,t$ 的长度矩界。以下在这个交域证明 (4)。

记 $\mathfrak m(\xi,\eta)=\langle M\xi,M\eta\rangle$。对 $\kappa$ 的实光滑函数 $J_1$，允许紧支光滑函数加常数，按[内部质量型 (3)–(5)](../../20261211-ising-c4-02-entropy/review/internal.md#交叉型与共轭)及 Fourier 反演有
$$
 \begin{aligned}
    i[H,J_1(\kappa)]&=2\{d,J_1'(\kappa)\},\\
    \tfrac12[J_1(\kappa),[H,J_1(\kappa)]]
                                    &=4\kappa J_1'(\kappa)^2 .
 \end{aligned}                                                       \tag{5}
$$
这里 $\{\cdot,\cdot\}$ 为反交换子，$d=i[H,\kappa]/4$ 是连续型。第一式对指数直接用 $e^{-is\kappa}H e^{is\kappa}=H+4s d+4s^2\kappa$ 和 $e^{-is\kappa}d e^{is\kappa}=d+2s\kappa$。所有交换子只按型在 $\operatorname{Dom}M\cap\operatorname{Dom}\Lambda$ 上读。此处用的 $F(\sqrt{\cdot}/N)$ 在零点邻域常值，故可光滑延拓。

令 $G$ 紧支于正半轴，$G'=1$ 在 $h$ 的支撑邻域。(5) 给
$$
       i[H,F(R)]=h(R)\,i[H,G(R)]\,h(R).
$$
确实 $(\partial_\kappa F)(R)=h(R)^2(\partial_\kappa G)(R)$，且 $[d,h(R)]$ 为乘子，反交换子的两项各移一份 $h(R)$ 时抵消。对任意实参数 $s$，用 (5) 展开 $e^{-isG(R)}H e^{isG(R)}$，二次项为 $s^2 G'(R)^2/N^2$，高次为零。由非负性
$$
        \left|i[H,F(R)](\zeta,\zeta)\right|
                        \le\frac2N\|M h(R)\zeta\|\,\|h(R)\zeta\|.
$$
同一二重交换子给
$$
   \|M h(R)\zeta\|^2
       =\operatorname{Re}\langle h(R)^2\zeta,H\zeta\rangle
                           +N^{-2}\|h'(R)\zeta\|^2
       \le M_0^2\|h(R)\zeta\|^2+C_{M_0,h}(\epsilon+N^{-2}).
$$
合并证 (4)。常数可对 $h$ 的平移族一致，只要支撑仍属开正半轴且 $h,h'$ 一致有界。


## 每一份分位的耦合

在 (4) 中取 $M_0=1$，$g$ 为支撑随 $\epsilon$ 缩向一的上述单位波。在时刻 $t$ 代入 $\zeta_N(t)$。给定 $0<t_1<t_2$，若 $h$ 的支撑在移动过程中不碰零点，则
$$
  \frac d{dt}\langle \zeta_N(t),
          F(R-(t-t_1))\zeta_N(t)\rangle
                     \le C_h(\sqrt\epsilon+N^{-1}).
$$
确实波的导数项不超过 (4) 的右侧，移动阈值正好减掉其首项，$F$ 在负轴补零。反向移动阈值时导数相应有负误差下盖。积分于 $[t_1,t_2]$，先按 (3) 送 $N\to\infty$，再送 $\epsilon\downarrow0$。只须 $t_1,t_2$ 都为所有 $l_n$ 的共同 Lebesgue 点。此时 (3) 在缩窗下的极限分别是 $\rho_{t_j}$ 经 $r\mapsto t_j r$ 推前的概率，记为 $\eta_{t_j}$，由相同的矩逼近即可。

令 $d=t_2-t_1$。取 $h^2$ 依次逼近任意正阈值 $b_0$ 右侧的单位质量，移动到 $b_0+d$。反向从 $b_0+d$ 移到 $b_0$。取极限得
$$
       \eta_{t_2}((b_0+d,\infty))\le\eta_{t_1}((b_0,\infty)),
       \qquad
       \eta_{t_1}((b_0+d,\infty))\le\eta_{t_2}((b_0,\infty)).
$$
对 $b_0=0$ 按单调极限亦成立。取一般化逆分布函数
$p_t(\omega)=\inf\{b\ge0:\eta_t([0,b])\ge\omega\}$，$0<\omega<1$。两式给 $|p_{t_1}-p_{t_2}|\le d$。这是同一满测时刻集内任意两点的估计，无须逐 $\omega$ 去例外。取该集合的可数稠密子集，逐 $\omega$ 唯一连续延拓，得所有 $x>0$ 的共同可测选取。其在原集合上仍是相同分位，证明 (1)。

最后[截锥模谱稿 (1)](spectrum.md#结论)取 $\mathcal R_N=N$。可在每个固定 $x$ 紧段上统一截断 Poisson 尾，并用 (1) 逐项取极限。$d\omega_\Psi$ 的 $x$ 边际相对 $dx$ 绝对连续，故可去紧段。按
$$
     \sum_{n\ge0} P_{qx/2}(n)(p_x/x)^{2n}
                      =e^{-q(x^2-p_x^2)/(2x)}
$$
先证 (2) 对 Laplace 测试成立。对 $e^{-K_N^+/N}$ 用单位区间的多项式逼近，极限没有零点原子，于是可恢复任意有界连续测试。分位导数界直接由 $|p'_x|\le1$ 算得，证 (2)。

## 两个可核验的后果

* $x\mapsto x-p_x(\omega)$ 非减。若某条分位在一个正时刻已经严格小于 $x$，则所有更大的 $x$ 仍严格小于 $x$。相应的 $A_x$ 在该时刻之后严格递增。因此 $\Pr(p_x=x)$ 非增。对二次矩，$x\mapsto x(\mathbf E (p_x/x)^2)^{1/2}$ 是 $1$-Lipschitz，与 03 [逐频损失](../../20261211-ising-c4-03-even-channel/loss.md)用到的平方根速度界相容。这里的分位没有从二次矩上盖推出。
* $\Pr(p_x=x)\ge\|Ev\|^2$。在 $E$ 内，$K_N$ 的谱对任意固定向量一致紧，由[标准部分上的强收敛](../metric/celestial.md#递增图和纵向酉)即得。所以 (2) 的零点概率至少为标准投影分量。具体用 $F(y)=e^{-qy}$，在 $E\Psi$ 上 $F(K_N^+/N)$ 强趋恒等，另一个对角项非负，两交叉趋零。再送 $q\to\infty$，任意 $x$ 窗都可测，先得几乎处处，后由单调性得每个 $x>0$。不排除 $p_x=x$ 还有增长次线性的非标准分量。
