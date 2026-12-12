# 惰性可逆传递中，偏时钟的代价由记录消耗的信息上盖

ising-04，Lacia。有限表的直接证明，不用临界输入。与 10 端[逐层收缩 (1)](../../20261211-ising-c4-10-replica-coupling/boundary/operator.md)不同，下文允许记录有损、允许辅助随机数，右侧只付**真实末次方差**和各步的条件互信息。记录给定整层后的概率可为零。

## 模型及结论

令 $Z_0,\ldots,Z_n$ 为有限状态平稳可逆 Markov 链，边际为 $\pi$，转移 $K$ 满足 $K(z,z)\ge c>0$。删去边际概率为零的状态。每步附有 $|\xi_j|\le1$，给定过去及 $Z_{j-1}=z$，$(\xi_j,Z_j)$ 的联合核只依赖 $z$，满足
$$
    E[\xi_j\mid Z_{j-1}=z]=0,\qquad
    L_j(z,y)=E[\xi_j\mathbf1_{Z_j=y}\mid Z_{j-1}=z],\qquad
          \pi(z)L_j(z,y)=\pi(y)L_j(y,z).
$$
$\xi_j$ 可以是改动转移偏差的得分。特别是[时钟稿](clock.md)中 $Z_j$ 为完整的两枚当前格层，$K=K_0$，$L=\partial_t K_t|_0$，$c=1/2$，$\xi_j$ 取 $0,1,-1$。

$H$ 由初始端和过去给出。有限记忆 $M_0$ 可随机初始化。此后 $M_j$ 只用 $(M_{j-1},Z_j)$ 及新的独立随机数更新，允许时变。实际应用只提供 $Z_j$ 中面上的差表，也不主动告知哪一端走了四格。令 $F$ 为任一 $M_n,Z_n$ 的函数，$h_0=E[H\mid M_0,Z_0]$。记
$$
       I_j=I(M_{j-1};Z_{j-1}\mid Z_j),\qquad
       D=\sum_{j=1}^n I_j,\qquad C_c=\sqrt{(1+c^{-1})/(2c)} .
$$
在原概率律下，互信息用自然对数。有
$$
  \boxed{\quad
   \left|E\left[H F\sum_{j=1}^n\xi_j\right]\right|
        \le C_c\sqrt{\operatorname{Var} F}\,
                   (\|h_0\|_2+2\|h_0\|_\infty\sqrt D).
         \quad}                                                     \tag{1}
$$

若在初始记忆与状态中 $H$ 已完全给定，$h_0=H$。在只从空记忆开始、$H$ 是一枚负高度的平滑磁窗时，$h_0$ 是它在起点层的投影。两种情形所需上盖可以不同。

## 两侧的能量

固定步 $j$，将 $M_{j-1}$ 的某个取值记为 $m$，写
$$
 \begin{aligned}
  p_z(m)&=P(M_{j-1}=m\mid Z_{j-1}=z),&
  r_z(m)&=E[H\mid M_{j-1}=m,Z_{j-1}=z],\\
  \bar p_y(m)&=P(M_{j-1}=m\mid Z_j=y)=\sum_z K(y,z)p_z(m),&
  \bar r_y(m)&=E[H\mid M_{j-1}=m,Z_j=y],\\
  u_y(m)&=E[F\mid M_{j-1}=m,Z_j=y].
 \end{aligned}
$$
零概率处相应条件均值取零。以下 $\int$ 在本节和下一节表示对 $m$ 用计数、对 $(z,y)$ 用 $\pi(z)K(z,y)$，统一省去 $m$。以
$$
       A_j=\int p_z(r_z-\bar r_y)^2,\qquad
       B_j=\int p_z(u_y-(Ku)_z)^2
$$
为一步费用。则
$$
      \sum_j A_j\le\|h_0\|_2^2,\qquad
      \sum_j B_j\le\operatorname{Var} F,\qquad
      |r_z|,|\bar r_y|\le\|h_0\|_\infty .                             \tag{2}
$$
确实 $(M_{j-1},Z_{j-1})\to(M_{j-1},Z_j)\to(M_j,Z_j)$ 依次构成 Markov 传递。第一步对过去 $H$ 的条件均值的二次矩损失为 $A_j$，第二步损失非负。对未来 $F$ 的条件均值，沿两步的二次矩均非减，第一步增加 $B_j$，首值至少 $(E F)^2$。上确界由条件期望得到。

由停步的原子下盖，
$$
       \int(p_z+p_y)(u_y-u_z)^2\le 2c^{-1} B_j .                     \tag{3}
$$
先利用可逆性只保留 $2p_z$。给定 $z,m$，在 $K(z,\cdot)$ 下，$u_y$ 可写成以概率 $c$ 取 $u_z$ 的混合。因此 $E[(u_y-u_z)^2]\le c^{-1}\operatorname{Var}(u_y)$，这是把余下分量的均值差平方按 Cauchy 控制。$c=1$ 时两边为零。若 $p_z=0$ 则不使用该行估计。

## 只剩记忆概率的一阶差

置 $\lambda_j(z,y)=L_j(z,y)/K(z,y)$，无边处取零。由假设它对称、绝对值至多一且行均值为零。过去与未来分开后，逐步得到
$$
 \begin{aligned}
  E[HF\xi_j]
     &=\int p_z r_z\lambda_j(z,y)u_y\\
     &=-\tfrac12\int\lambda_j(z,y)
                    (p_y r_y-p_z r_z)(u_y-u_z).
 \end{aligned}                                                       \tag{4}
$$
这里的条件预测 $u_y$ 只用现有记忆和这一步的终点，故不再直接使用 $\xi_j$。定义
$$
        W_j=-\tfrac12\int\lambda_j(z,y)
              (p_y-p_z)\bar r_y (u_y-u_z).
$$
则
$$
 \boxed{\quad
   \left|\sum_j E[HF\xi_j]-\sum_j W_j\right|
             \le C_c\|h_0\|_2\sqrt{\operatorname{Var}F}\, .
        \quad}                                                       \tag{5}
$$
事实上
$$
 \int\frac{(p_y(r_y-\bar r_y)-p_z(r_z-\bar r_y))^2}{p_y+p_z}
 \le \int p_y(r_y-\bar r_y)^2+A_j
 \le (1+c^{-1})A_j .
$$
零分母处取零。最后一步将第一项对 $z$ 求和，只剩 $\pi(y)p_y$，而 $A_j$ 的对角项就至少有它的 $c$ 倍。用 (3) 对 (4) 剩余项作 Cauchy，再用 (2) 求和，即为 (5)。

对于 $W_j$，注意
$$
 \begin{aligned}
     I_j &=\int p_z\log(p_z/\bar p_y),\\
     \int(\sqrt{p_z}-\sqrt{\bar p_y})^2 &\le I_j,\\
     \int\frac{(p_z-p_y)^2}{p_z+p_y}
       &\le 4\int\big((\sqrt{p_z}-\sqrt{\bar p_y})^2
                           +(\sqrt{p_y}-\sqrt{\bar p_y})^2\big)
        \le 4(1+c^{-1}) I_j .
 \end{aligned}                                                       \tag{6}
$$
首式按离散相对熵的惯例，第二式是 $x\log x-x+1\ge(\sqrt x-1)^2$，末步又只需第二式左端的停步部分。合用 (2)、(3) 得 $|W_j|\le 2C_c\|h_0\|_\infty\sqrt{B_j I_j}$。用 Cauchy 求和及 (5) 即得 (1)。也可只保留
$$
      D_{\rm w}=\sum_j\int \lambda_j^2\bar r_y^2
                          \frac{(p_z-p_y)^2}{p_z+p_y}
$$
而把 (1) 的第二项连同 $C_c$ 换成 $\sqrt{D_{\rm w}/(2c)}$。故只需计及实际移动边及该边上的根预测。不要求 $\bar r_y$ 在每条边都大。

## 条件熵的望远镜

写 $\mathsf H$ 为 Shannon 熵。有
$$
 \begin{aligned}
  D={}&\mathsf H(M_n\mid Z_n)-\mathsf H(M_0\mid Z_0)\\
       &+\sum_j\big(\mathsf H(M_{j-1}\mid Z_j)-\mathsf H(M_j\mid Z_j)\big).
 \end{aligned}                                                       \tag{7}
$$
这是 Markov 性给出 $I_j=\mathsf H(M_{j-1}\mid Z_j)-\mathsf H(M_{j-1}\mid Z_{j-1})$ 后相加。若各次更新对每个给定的 $Z_j$ 都是同一有限记忆字母表上的双随机矩阵，则每项括号非正，$D\le\log |\mathcal M|$。更一般地，若 $M_j$ 带固定严格正参照律 $\omega_j$，每个更新核对每个 $Z_j$ 都把 $\omega_{j-1}$ 送到 $\omega_j$，则
$$
          D\le E\,\mathrm{KL}(P(M_0\mid Z_0)\Vert\omega_0).
                                                                   \tag{8}
$$
把 (7) 中每个条件熵换成负的条件相对熵，等式不变，因为同一时刻对 $\log \omega_j(M_j)$ 的期望会相消。再用相对熵在 Markov 核下收缩即可。这里的 $|\mathcal M|$ 是字母表大小，不是时刻数。一般的有损更新若不保持参照律，不能免费删去 (7) 的括号。

(1) 计量任一给定程序在真概率下的费用。即使输出只取二值，若历史记忆曾记录过许多相关信息，右端也不一定有界。
