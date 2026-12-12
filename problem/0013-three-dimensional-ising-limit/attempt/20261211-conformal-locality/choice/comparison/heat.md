# 每个分离偶磁积的热系数都有正下界

沿用[逐构形稿](point.md)的 $n$ 个分离磁点，记 $A=\prod_j\sigma_{x_j}$。在全格令 $P(r,s)$ 为[双臂准乘稿](../../../20261211-tangent-uniqueness/thermal/product.md)的热尺度，$L$ 为[热秩一稿](../../../20261211-tangent-uniqueness/thermal/rank.md)的原格线性泛函，满足 $L(\sigma_x\sigma_{x+e_i})=1$。则在 $R$ 充分大时
$$
 \boxed{\qquad L(A)\asymp_{n,c_0,C_0}
                    \frac{g_R^n}{P(1,R)} .\qquad}                    \tag{1}
$$
$P$ 的非整数半径可先取整。这里引用[热正锥](../../../20261211-tangent-uniqueness/thermal/cone.md)和[正锥判别 (3)](../../../20261211-tangent-uniqueness/thermal/contraction.md)。只须在固定倍径上排除正消息完全退化，这一点可从磁场切线的分离解析性直接看出。

## 投影非退化

以一枚 $x_j$ 为中心，$r_i=D^i$ 为正锥稿的标准面半径。取 $i$ 使 $r_i$ 是 $R$ 的足够大而有界的倍数，全部标记在其半宽一半内。令
$$
         X_i=g_R^{-n}E[\mathcal I A\mid\Sigma_i],\qquad
         \mathcal I A=(A(\sigma)-A(\tau))/\sqrt2 .
$$
则 $X_i\in\mathscr C_i^+$，$\|X_i\|_\infty\le C$。确实，按域标展开差，非零项恰在分歧站数为奇数时出现，系数非负，一致站数也为奇数。投影前可给每枚磁点保留半径 $cR$ 的独立完整缓冲，单点有号条件均值至多 $C g_R$。

有固定 $c>0$ 使
$$
                         \|T_{i,i+2} X_i\|_2\ge c.                    \tag{2}
$$
否则取 $R\to\infty$ 的反例列，令 $\mathbf x/R$ 平移后收敛到一组互异点 $\mathbf z$，并按 $g_R^{-1}$ 取一条磁场切线。由 (2) 的反设，$A/g_R^n$ 与任意两枚更远的分离磁点之积除以 $g_R^2$ 的协方差趋零。具体地，两外点取在一对固定开小球中，距离第 $i+2$ 面、彼此距离均至少为固定倍数 $R$。将外积的 $\mathcal I$ 投影到该面，按两个小缓冲得统一二阶范数，故可用 Cauchy。取极限得
$$
        S_{n+2}(\mathbf z,u,v)-S_n(\mathbf z) S_2(u,v)=0
$$
在两个开球乘积内成立。由[分离解析性](../../stress/kernel.md)及互异构形的连通性，它在 $u,v$ 互异且避开 $\mathbf z$ 时恒成立。取 $u\to z_1$、$v\to z_2$。右项有界，左项中的 $S_{n+2}$ 由 GKS 下盖于
$$
              S_2(z_1,u)S_2(z_2,v)\, S_{n-2}(z_3,\ldots,z_n).
$$
约定 $S_0=1$。前两项由滑动幂发散，最后一项由配对严格正，矛盾。这证明 (2)。

## 归一化方向

用正锥判别中的 $S_{i,i+2}=(\rho_{i+2}/\rho_i)T_{i,i+2}$，终点 $N\gg i$，两步的归一因子有统一正上下界。于是
$$
     c'\le\|S_{i,i+2} X_i\|_2
       \le \epsilon\|X_i\|_2+C_\epsilon\ell_i^N(X_i).
$$
固定足够小的 $\epsilon$，得 $c\le\ell_i^N(X_i)\le C$，上界由归一泛函的范数界给出。对起面标准内窗乘积 $A_i$ 与末面标准外窗乘积 $B_N$，有
$$
    \ell_i^N(X_i)
       =\frac{\operatorname{Cov}(A/g_R^n,B_N)}
                      {\operatorname{Cov}(A_i,B_N)} .
$$
可将 $B_N$ 与热秩一稿一样作格对称平均。分母与 $P(r_i,r_N)$ 可比，而 $\operatorname{Cov}(\sigma_{x_1}\sigma_{x_1+e_1},B_N)\asymp P(1,r_N)$，由[双臂分离](../../../20261211-tangent-uniqueness/thermal/separation.md)。相除、用准乘，再对固定 $A$ 送 $N\to\infty$，即得 (1)。

## 很远的另一对磁点

令 $H/R$ 充分大，$u,v$ 到 $x_1$ 的距离和彼此距离均可比于 $H$。则
$$
             \operatorname{Cov}(A,\sigma_u\sigma_v)
                      \asymp g_R^n q_H P(R,H),\qquad q_H=g_H^2.       \tag{3}
$$
将 $A$ 先投到半径 $O(R)$ 的包围面，所得函数 $F$ 满足 $\|F\|_\infty\le Cg_R^n$，且 $L(F)=L(A)$，因为对任意充分远的外窗与原积有同一协方差。把外点对也分别用两小盒投影，积有 $C q_H$ 上盖。按[热秩一 (1)](../../../20261211-tangent-uniqueness/thermal/rank.md)，协方差等于
$$
     L(A)\operatorname{Cov}(\sigma_{x_1}\sigma_{x_1+e_1},\sigma_u\sigma_v)
                +O\big(g_R^n q_H P(R,H)(R/H)^\zeta\big).
$$
用 (1)、双臂分离和准乘，首项有 (3) 的正下界，取大固定 $H/R$ 门槛即得。
