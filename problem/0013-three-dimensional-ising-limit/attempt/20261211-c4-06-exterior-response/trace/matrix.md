# 只用有限矩阵的全体尺度律判据

本端 `ising-c4-06`。采用[共线点导数](point.md)和[径向估计](radial.md)的全部条件输入。本页把未知上盖写成一列有限维不等式。每个固定阶数的最坏值有限。尚未证明沿任何无界子列有多项式上盖。

## 一张递增表

每个偶数 $n\ge2$ 固定一组点 $z_{ni}=t_{ni} e_1$，例如

$$
          t_{ni}=5+2^{-n-6}\left(1+\frac{i}{n+1}\right),
                         \qquad 1\le i\le n .
$$

这些数全部互异。记 $\mathbf z_n=(z_{n1},\ldots,z_{nn})$，$L_n=\sum_{j=1}^3(\sum_i\partial_{z_{ij}})^2$。第 $N$ 组矩阵的行取 $\lambda=(n,\beta)$，$2\le n\le N$ 为偶数，$\beta$ 为 $3n$ 维多重指标，$|\beta|\le N$。取 $N\ge2$。对 $X\in\mathcal K$，

$$
 \begin{aligned}
    p_\lambda(U)&=
      \left.\partial^\beta L_n E\left[U\prod_{i=1}^n X(z_i)\right]
                                                        \right|_{\mathbf z_n},\\
    q_\lambda&=
      \left.\partial^\beta
          \left\langle\Theta(0)\prod_{i=1}^n X(z_i)\right\rangle
                                                        \right|_{\mathbf z_n}.
 \end{aligned}
$$

$U$ 只读 $B_1$。$p_\lambda$ 由[点壳及平移微分](point.md)在该球的二次空间连续。每一阶的多项式算子 $\partial^\beta L_n$ 独立，因为 $L_n$ 非零，故[点稿的独立性](point.md#有限阶的独立性)无需再删行。令 $P_N(X)$ 为所有 $p_\lambda(U)=q_\lambda$ 的最小二次范数，$P_N=\sup_X P_N(X)$。这里按[径向稿末节](radial.md#逐阶表与限制)取递增表，与只含某个固定 $q$ 所需模板的较小表区分。

在 $B_1$ 内固定一列光滑紧支实磁窗积 $Y_j$，含常数，线性张成在每个实际切线的局部二次空间稠密。可用可数测试窗的有理线性组合及任意有限乘积。局部指数矩及柱读数稠密性给出所需性质。若还要每个乘积内部各腿分离，先在张量窗中切去碰撞薄带，再用分离矩形上的张量逼近，误差在二次范数下由 Wick 可积平方上盖控制，见[远球稿](../audit/patch.md)。

对前 $m$ 项定义实矩阵

$$
    G_{ij}=E[Y_iY_j],\qquad
    A_{\lambda j}=p_\lambda(Y_j),\qquad
    K_{N,m}= A(G+m^{-1}I)^{-1} A^{\mathsf T}.
$$

各量均按 $X$ 取值。给 $G$ 加 $m^{-1} I$ 只为避免给内窗强加线性独立要求。$A$ 和 $G$ 用本条切线的磁矩及固定位置偏导。$q$ 还需同一条切线的分离应力迹矩，采用 t13t [单胞导数](../../20261211-conformal-locality/stress/cell.md)和[分离插入](../../20261211-conformal-locality/stress/separated.md)构造。没有把该输入省略成只需一枚二点数值。

## 有限逼近的等式

约定 $K_{N,m}$ 不满秩时下式括号中的数为 $+\infty$。则

$$
     \boxed{\displaystyle
        P_N^2=\inf_{m\ge1}\sup_{X\in\mathcal K}
               \left(q^{\mathsf T}K_{N,m}^{-1}q\right)<\infty .} \tag{1}
$$

先固定 $N$。每条切线的行泛函独立，故某个有限 $m$ 已经满行秩。矩阵元在紧集 $\mathcal K$ 上连续，理由同[点稿的有限批上盖](point.md#有限批的共同上盖)，故存在共同的 $m_0$，使 $m\ge m_0$ 时对全部 $X$ 满秩。此时括号中的数连续，且等于

$$
        \min_{A c=q}
        \left(\left\|\sum_{j=1}^m c_jY_j\right\|_2^2
                                            + m^{-1}|c|^2\right).
$$

这是带正定二次型的最小范数公式。增大 $m$ 时可补零坐标，旧的正则项系数只会变小，所以对每条切线这个数非增。

在固定 $X$ 下，极限等于 $P_N(X)^2$。一侧由可行性立即得到。反向先用有限内窗逼近最小实现，行配对误差随二次误差趋零。用前 $m_0$ 项的固定右逆对配对误差作精确校正，校正的二次代价也趋零。得到任意接近最优的有限组合后固定其系数，让 $m$ 继续增加以消去正则项。最后，任取 $a>P_N^2$，上述连续数严格小于 $a$ 的开集随 $m$ 递增且覆盖 $\mathcal K$。紧性给同一个 $m$ 覆盖全体。由此证明 (1)，无需先假设极限函数连续。

## 判据

在所引候选输入下，全部实际切线各有尺度律，等价于存在有限常数 $C,k$ 以及某个无界整数子列，在这列的每个 $N$ 可选某个有限 $m=m(N)$，使所有实际切线同时有 $K_{N,m}\succ0$ 且

$$
             \boxed{\qquad
                  q q^{\mathsf T}\preceq C N^k K_{N,m}.
                       \qquad}                                    \tag{2}
$$

若全部有尺度律，$q=0$。若 (2) 成立，则 $P_N\le \sqrt C N^{k/2}$，由[径向稿 (1)](radial.md)和该稿的递增表结论即得反向。若存在非尺度律切线，则 $P_N$ 比任意多项式增长得快，尽管每一项都有限。这里不需要对内窗数 $m(N)$ 的增速作额外限制。判据没有解决该上盖，亦未直接解决尺度律成立后的场律选择。
