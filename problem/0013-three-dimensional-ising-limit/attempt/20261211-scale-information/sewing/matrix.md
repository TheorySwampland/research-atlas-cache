# 线性记忆的行列式费用

ising-04，Lacia。沿用[记忆稿](memory.md)中 $Z_j,K,\pi,L_j,\xi_j,c,H$ 的有限可逆链。此页记录的是一个 $d$ 维实向量，因而不按离散记录估计它的熵。用**条件二阶矩的对数行列式**代替。以下为有限维直接证明。

## 可逆的线性更新

令 $V_0$ 为独立的平方可积随机向量，$Q_0=E[V_0 V_0^\top]\succ0$。每步只按当前状态更新
$$
       V_j=A_j(Z_j)V_{j-1},\qquad F=f(Z_n)^\top V_n .
$$
矩阵 $A_j(z)$ 实可逆，可任意时变，不需为压缩。记
$$
  Q_j(z)=E[V_jV_j^\top\mid Z_j=z],\qquad
  D_{\rm mat}= E\log\det Q_n(Z_n)-\log\det Q_0
                             -2\sum_{j=1}^n E\log |\det A_j(Z_j)|.
$$
$Q_j$ 为未中心化二阶矩。$D_{\rm mat}$ 总是非负，且
$$
 \boxed{\qquad
   \left|E\left[H F\sum_j\xi_j\right]\right|
       \le C(c)\|F\|_2\,
                   (\|h_0\|_2+\|h_0\|_\infty \sqrt{D_{\rm mat}}),
          \qquad h_0=E[H\mid Z_0] .
         \qquad}                                                    \tag{1}
$$
$C(c)$ 与维数无关。特别在每步行列式模一时，
$$
                  D_{\rm mat}\le
          d\log\!\left(\frac{E|V_n|^2}{d}\right)-\log\det Q_0 .     \tag{2}
$$
只要能控制最终状态的真实二次矩，途中的坐标大小和逐表乘积范数都不必另付。初值若为确定向量 $v$，可另在零时加一份独立的中心噪声，协方差 $\delta^2 I$，则 $Q_0=vv^\top+\delta^2 I$。给定整链及各时钟后，输出的均值仍为确定初值的输出。(1) 左边保持不变，右边的 $\|F\|_2$ 必须保留噪声对输出的影响。

## 双侧二次损失

固定第 $j$ 步，省略 $j$，写 $Q_z=Q_{j-1}(z)$，$\bar Q_y=E[V_{j-1}V_{j-1}^\top\mid Z_j=y]=\sum_z K(y,z)Q_z$。求和 $\int$ 表对 $(z,y)$ 用 $\pi(z)K(z,y)$。取
$$
 \begin{aligned}
   Q_z r_z &= E[H V_{j-1}\mid Z_{j-1}=z],&
   \bar Q_y\bar r_y&=E[H V_{j-1}\mid Z_j=y],\\
   u_y^\top V_{j-1}
      &=E[F\mid Z_j=y,V_{j-1}].
 \end{aligned}
$$
末式用未来独立和线性选择 $u_y$，即对从本步更新到终端输出的随机行向量取给定 $Z_j$ 的期望。由于转移是 Markov，过去 $H$ 可一直换成 $h_0(Z_0)$，故 $\bar r_y^\top \bar Q_y\bar r_y\le\|h_0\|_\infty^2$。令 $|v|_Q^2=v^\top Q v$，记
$$
    a_j=\int |r_z-\bar r_y|_{Q_z}^2,\qquad
    b_j=\int |u_y-(Ku)_z|_{Q_z}^2 .
$$
则
$$
  \sum_j a_j\le\|h_0\|_2^2,\qquad
  \sum_j b_j\le\|F\|_2^2,\qquad
       \int |u_y-u_z|_{Q_z+Q_y}^2\le2c^{-1}b_j .                    \tag{3}
$$
第一项用 $\bar Q_y \bar r_y=\sum_z K(y,z)Q_zr_z$ 展开，得到本步前后 $r$ 的加权范数平方之差。更新 $A_j(y)$ 可逆，系数左乘逆转置即保持此范数，故可以连续求和。第二项同理，$(Ku)_z$ 正是上一步完成后的预测系数，$u_y$ 已包含本步线性更新。末项照[停步 (3)](memory.md)，先在固定 $z$ 的 $Q_z$ 内积中估计，再交换端点。

记 $\lambda_j(z,y)=L_j(z,y)/K(z,y)$，无边处取零。按[边差 (4)](memory.md)，
$$
    E[HF\xi_j]
       =-\tfrac12\int\lambda_j(z,y)
                       (Q_y r_y-Q_z r_z)^\top(u_y-u_z).
$$
将括号里的两个 $r$ 都换成 $\bar r_y$，这部分记为 $W_j$。由
$$
      |Q_y v-Q_z w|_{(Q_y+Q_z)^{-1}}^2
                    \le |v|_{Q_y}^2+|w|_{Q_z}^2
$$
及停步下盖，剩余向量在 $Q_y+Q_z$ 逆矩阵下的二次费至多 $(1+c^{-1})a_j$，与[记忆余项 (5)](memory.md)相同。故
$$
  \left|E\left[H F\sum_j\xi_j\right]-\sum_j W_j\right|
          \le \sqrt{(1+c^{-1})/(2c)}\,\|h_0\|_2\|F\|_2 .           \tag{4}
$$

## 矩阵的三角差

需要下列维数一致估计。置 $\psi(x)=x-1-\log x$。任取正定 $P,Q$，只假定 $Q\preceq c^{-1}I$，则
$$
 \operatorname{Tr}\big((P-Q)(P+Q)^{-1}(P-Q)\big)
        \le C(c)\big(\operatorname{Tr}\psi(P)
                                 +\operatorname{Tr}\psi(Q)\big).    \tag{5}
$$
不要求 $P,Q$ 交换。

令 $S=P+Q$，左边为 $\|S^{-1/2}(S-2Q)\|_{\rm HS}^2$。在左侧乘 $S$ 的谱投影 $E=\mathbf1_{[1,\infty)}(S)$。把 $S-2Q$ 写成 $S-2I+2(I-Q)$，分别上盖两份范数平方。第一份用 $s\ge1$ 上 $(s-2)^2/s\lesssim\psi(s/2)$。第二份用 $\|E S^{-1/2}\|\le1$，以及 $0<x\le1/c$ 上 $(x-1)^2\le C(c)\psi(x)$。对另一投影 $I-E$，有
$$
     \|(I-E)S^{1/2}\|\le1,\qquad
     \|S^{-1/2}Q\|\le\|S^{-1/2}Q^{1/2}\|\,\|Q^{1/2}\|
                                               \le c^{-1/2}.
$$
故仅付 $C(c)\operatorname{rank}(I-E)\le C'(c)\operatorname{Tr}\psi(S/2)$。由 $-\log\det$ 的凸性将 $\operatorname{Tr}\psi(S/2)$ 按两端的平均上盖，即得 (5)。

在固定终点 $y$ 上令
$$
     P=\bar Q_y^{-1/2}Q_z\bar Q_y^{-1/2},\qquad
     Q=\bar Q_y^{-1/2}Q_y\bar Q_y^{-1/2} .
$$
由于 $K(y,y)\ge c$，有 $Q\preceq c^{-1}I$。按 $K(y,z)$ 对 $z$ 求平均时 $E_z P=I$。故
$$
 \begin{aligned}
   \sum_z K(y,z)\operatorname{Tr}\psi(P)
       &=\log\det\bar Q_y-\sum_z K(y,z)\log\det Q_z=:d_j(y)\ge0,\\
   \operatorname{Tr}\psi(Q)&\le c^{-1} d_j(y).
 \end{aligned}                                                       \tag{6}
$$
最后一行直接保留上一行的停步项。利用 $|\bar Q_y^{1/2}\bar r_y|\le\|h_0\|_\infty$，把 (5) 用在 $P,Q$ 上，得到
$$
   \int |(Q_y-Q_z)\bar r_y|_{(Q_y+Q_z)^{-1}}^2
            \le C(c)\|h_0\|_\infty^2 \sum_y\pi(y)d_j(y).
$$
与 (3) 作 Cauchy 估计 $W_j$。因为 $Q_j(y)=A_j(y)\bar Q_y A_j(y)^\top$，(6) 求和望远镜得 $\sum_{j,y}\pi(y)d_j(y)=D_{\rm mat}$。再用 (4) 即证 (1)。式 (2) 用几何平均不超过算术平均并对对数用 Jensen。

上述证明同样适用于一般可逆状态空间，要求各步使用的矩阵与逆均有界，界可依赖步数和程序，且初始二次矩正定。此时积分仍用平稳边测度，各步谱最小值有正下界，故 (6) 可积。亦可将 (1) 直接用于[原格测试 (9)](test.md#原格记忆的代价)。若目标输出方差和均值平方之和为 $O(h^{2\eta})$ 且有相同的时钟配对下盖，就需要 $D_{\rm mat}\gtrsim h^{-2\eta}$。并未对全部固定次数局部表造出低费用的线性更新。
