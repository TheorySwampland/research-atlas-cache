# 平衡测度下的双迹选定判据

采用[归一线段 (1)](line.md)、[二次上盖 (1)](bound.md)、02 [回归平衡 (1)](../../../20261211-ising-c4-02-entropy/balance/return.md#结论)、12 [逐切线刚性 (1)](../../../20261212-ising-12-scale-flow/pressure.md#结论)与 07 [全固定排漂移](../../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及各自候选前提。固定原题的实际归一切线集。以下仍未给双迹定号。

## 判据

若有非固定切线，取 02 选出的非零不变正 Radon 测度 $m$，支在非固定集，满足 $\int\sqrt{b_X(1)}\,dm<\infty$。以 $r=1$，对 $j\ge0$ 定义
$$
 \begin{aligned}
    A_j(X)&=\frac12\iint (p_u-p_x)^2 U_c(x,u;e)\\
     &\hspace{4em}\cdot\int_0^1
           \left[\frac14-((1-s)p_x+s p_u)^2\right]^j ds\,d^3x\,d^3u,
           \qquad
        c_j=\frac{1}{j+1}\binom{2j}{j}.
 \end{aligned}
$$
其中 $p_x=(e+i n)\cdot x$，$n\perp e$ 单位，$U_c$ 为[磁对归一双迹](normal.md)。按该稿的对称化及球面截断次序。每个 $A_j$ 可积，$c_j$ 为 Catalan 数。有
$$
 \boxed{\quad
   \lim_{L\to\infty}\sum_{j=0}^L c_j\int A_j(X)\,dm(X)
                 =\frac12\int D_X(1/2)\,dm(X)\in(0,\infty).
       \quad}                                                       \tag{1}
$$
故若非固定集非空时能找到上述一份 $m$，使所有 $\int A_j\,dm\le0$，就得到完整 Comparator C。更一般，只需左侧的部分和沿某列有非正上极限。所用 $A_j$ 仅含分离的欧氏迹、磁点和两份减项，不需先存在一条有尺度律的切线，也不要求 $m$ 总质量有限。

## 积分与时间导数

由 $b_X(1)$ 一致有界及平衡测度的上盖，$\int b_X(1)\,dm<\infty$。因此对任意 $\epsilon>0$，
$$
               \int N_\epsilon(X,1)^2\,dm
                         =\frac2\epsilon\int b_X(1)\,dm<\infty
$$
由单位变换、Tonelli 与不变性。$A_j$ 是有限个 $J_\ell^c(1)$ 的线性组合，故用[双迹上盖 (1)](control.md)。而
$$
                  \overline Q(v)=\int Q_X(1,v)\,dm(X)
$$
由[全角上盖 (1)](bound.md)是闭段连续函数，两端为零。中点 $4\overline Q(1/2)=\int D_X(1/2)dm>0$，因每枚非固定切线上严格。

以 $\lambda(v)=v(1-v)$，对任意实多项式 $p(v)$，
$$
      \int dm(X)\int_0^1 p(v) Z_X(1,v)dv
                       =-\int_0^1 (\lambda p)''(v)\overline Q(v)\,dv.
                                                                    \tag{2}
$$
$Z_X$ 取[线段稿](line.md)的定义。左边只需先积 $v$，按 (1) 的双迹读数已知对 $m$ 可积。对角变量分部后，时间导数项成为
$$
      \partial\int_0^1
                 [2p(v)+(v-1/2)p'(v)] Q_X(r,v)dv .
$$
原函数按共同二次上盖可积，导数作为另外两项的差也可积。沿伸缩流积一单位时间再对 $m$ 积分，Fubini 由导数的可积性和不变性许可，得到导数平均为零。此处无需把 $m$ 换成概率，也未直接积分可能不绝对可积的 $\log K$。

## 逼近中点

在 (2) 取 $p=p_L=\tfrac12\sum_{j=0}^L c_j\lambda^j$。由[线段稿 (1)](line.md)左侧是 $\tfrac12\sum c_j\int A_j dm$。直接求导得到
$$
         -(\lambda p_L)''=(L+1)(2L+1)c_L\,\lambda^L
                     =\frac{\lambda^L}{\mathrm B(L+1,L+1)} .
$$
因为 $(\lambda^{j+1})''=j(j+1)\lambda^{j-1}-2(j+1)(2j+1)\lambda^j$，相邻项抵消。右边概率在 $L\to\infty$ 时趋于中点质量。用 $\overline Q$ 连续性即得 (1)。这里没有将整个级数移入双迹积分，那里复零方向上的多项式自变量可以任意大。
