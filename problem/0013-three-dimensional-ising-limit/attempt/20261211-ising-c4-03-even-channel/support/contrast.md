# 单点估计的经典预测和换片增益

ising-03，Lacia。版本 1，2026-12-12 UTC。沿用 02 [原格单盘单点 (1)](../../20261211-ising-c4-02-entropy/glide/site.md)和本端[正钉矩阵 (1)–(4)](fidelity.md)。前三节仅为实 Hilbert 空间恒等式。最后回到原格极限时才用该端的两侧逼近输入。

## 实对称估计

原格零面分为盘内 $A$ 与盘外 $B$。真空 $\theta(a,c)=\sqrt{\pi(a\mid c)}$，磁点预测 $v=E[\sigma_+\mid a,c]$，$Y=\theta v$。内侧用计数空间，外侧用 $L^2(\rho)$，$\rho$ 为盘外边际。记

$$
      M_A=\|\operatorname{proj}_{\{L\theta:L^\top=L\}}Y\|^2,
       \qquad
      M_B=\|\operatorname{proj}_{\{\theta K:K^\top=K\}}Y\|^2 ,
$$

均取实有界算子，投影取闭包。令 $N_0$ 为 $Y$ 在 $\ker\theta^\top\otimes\ker\theta$ 内的分量。用 02 原格读数 $B_R$、$q_R=G(2Re_0)$，则

$$
          \boxed{\quad q_R(B_R-1)
                    = M_A-M_B-\|N_0\|^2 .\quad}                    \tag{1}
$$

确实在实 Schmidt 基中非零奇异值为 $s_i$。两枚正指标 $i\ne j$ 对应的 $(i,j),(j,i)$ 坐标上，实反对称 $J\theta$ 的方向为 $(s_j,-s_i)$，$\theta K$ 的实对称方向为 $(s_i,s_j)$，两者正交互补。对角只在后者内。内指标零而外指标正时只在前者内，内正外零时只在后者内，两侧都为零时都不含。因此 $\{J\theta:J^\top=-J\}$ 的投影模平方为 $q_R-M_B-\|N_0\|^2$。双槽图第一块在实波上的二倍期望是内侧对称、反对称两个投影的模平方之和，同[正钉稿 (4)](fidelity.md#实对称与反对称的图)的配方。得到 (1)。

## 盘内增益

记

$$
 \begin{gathered}
   S=\theta\theta^\top,\quad p_a=S_{aa},\qquad
   D=Y\theta^\top,\qquad m_a=D_{aa}/p_a=E[\sigma_+\mid a],\\
   \delta_{ab}=\frac12\big(D_{ab}+D_{ba}-(m_a+m_b)S_{ab}\big).
 \end{gathered}
$$

$S,D$ 正是 02 单点稿的 $\rho,D$，此处用 $S$ 区别于盘外边际。$\delta$ 实对称，且 $\delta_{aa}=0$。设

$$
 \begin{aligned}
  Q_A(L)&=\sum_a\int\left|
       \sum_b L_{ab}\left(\theta(b,c)-\frac{S_{ab}}{p_a}\theta(a,c)\right)
                                      \right|^2d\rho(c),\\
  J_A&=\sup_{L=L^\top,\ L_{aa}=0}
                  \frac{|\sum_{a,b}L_{ab}\delta_{ab}|^2}{Q_A(L)}
                             \qquad(0/0=0).
 \end{aligned}
$$

则

$$
      \boxed{\qquad
               M_A=\sum_a p_a m_a^2+J_A .
             \qquad}                                               \tag{2}
$$

实对称估计先投影到所有对角矩阵的像，得到向量 $m_a\theta(a,c)$。其正交补中一份 $L\theta$ 的行正交化恰为 $Q_A$ 中的括号，对 $Y$ 的配对在 $L$ 对称时恰为 $\sum L_{ab}\delta_{ab}$。取一阶最优配方即得 (2)。也可将分母写成

$$
       \sum_{a,b,d} L_{ab}L_{ad}
                      \left(S_{bd}-\frac{S_{ab}S_{ad}}{p_a}\right).
$$

各个 $a$ 的矩阵都半正定，但本稿没有假设其全部元素同号。

## 盘外及正权

盘外的代数含所有盘外乘法，故同样有

$$
       M_B= E\big[E[\sigma_+\mid c]^2\big]+J_B ,
$$

$J_B$ 为先去掉盘外乘法投影后，对 $\theta K$ 作同一最优配方的非负余量。即使盘外空间无限维，也可在其有限线性张成的实对称核上取上确界，因为有限秩压缩可强逼近任何实对称有界算子且范数不增。故 (1) 精确比较两侧的普通二次预测和两侧的换片增益。

盘内的增益分子只需正权和一枚自旋。记 $m(a,b)=D_{ab}/S_{ab}$，依[正钉稿 (2)](fidelity.md#半空间正配分)这是把负侧改贴 $b$、正侧保留 $a$ 后的正磁点均值。则

$$
          \frac{\delta_{ab}}{S_{ab}}
             =\frac12\big(m(a,b)+m(b,a)-m(a,a)-m(b,b)\big).
                                                                    \tag{3}
$$

这是换片两次的混合差。用于某些图样的真实符号与一般图样的分歧恒等式见[赔率稿](odds.md)。

## 双零块的极限

设 $g_R^2=G(Re_0)$。原格 $N_0$ 与盘内全部 $A\theta$ 正交。沿给出任一实际切线的原格列，$Y/g_R$ 强收敛到 $\psi_1$。由 02 [内部图强逼近](../../20261211-ising-c4-02-entropy/glide/disk.md#原格图的两侧逼近)，连续单位盘代数的每枚 $A\Omega$ 可由原格盘内矩阵的相应真空向量强逼近。该连续代数真空循环，故 $\psi_1$ 到这些向量的距离下确界为零。于是 $\|N_0\|/g_R\to0$。由切线紧性及 $q_R/g_R^2$ 的共同正下盖，整个原格序列都满足 $\|N_0\|^2=o(q_R)$。

因此在 02 单点稿所列候选输入下，完整 C 等价于

$$
       E\big[E[\sigma_+\mid a]^2\big]+J_A
           \le E\big[E[\sigma_+\mid c]^2\big]+J_B+o(q_R).
$$

没有证明上式。单独丢弃盘内 $J_A$ 不提供这一方向的充分性。
