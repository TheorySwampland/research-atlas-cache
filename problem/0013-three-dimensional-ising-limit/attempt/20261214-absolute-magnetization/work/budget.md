# 有环图上的端点配额与边响应

沿用[逆映射](endpoint.md)的有限铁磁图和各站配额。下文是对改变耦合这一环节的攻击，最终目标仍是同一张临界格的跨半径比较。设 $h_i>0$，$m_i=\langle\sigma_i\rangle_h$，$\Gamma=\operatorname{Cov}_h(\sigma,\sigma)$，$p_i=h_i m_i$。对任意不同站 $i,j$ 记
$$
 Q_{ij}=\langle\sigma_i\sigma_j\rangle_h,\qquad
 r_{ij}=Q_{ij}-\langle\sigma_i\sigma_j\rangle_0 .
$$
允许 $ij$ 原本没有边。记 $p=\lambda\nu$，$\nu$ 固定严格正，点表示对 $\log\lambda$ 的全导数。令
$$
 K_{ik}=\frac{\Gamma_{ik}h_k}{m_i},\qquad
 \psi_i=\dot{\log h_i},\qquad
 (I+K)\psi=\mathbf1,\quad 0<\psi_i<1 .
$$
最后一式用[树边稿第 1 节](order-budget.md)对所有图的计算。下文的 $P$ 为零场归一的对数配分。

## 从一条边的 GKS 到配额比较

在固定 $p$ 时，
$$
     \left.\partial_{J_{ij}}P(\log h)\right|_{p}
        =r_{ij}-\dot r_{ij}.                                       \tag{1}
$$
原始 GKS 只给右边首项非负。我们考察的猜想是所有 $r_{ij}(\lambda\nu)/\lambda$ 都非增。按 (1) 这恰好补回因重新调节场而付出的第二项。[森林上的严格号](order-budget.md#定向删边量)已有直接推导。

对有环的有限连通图，使用同题[实场删键导数 (1)](../../20261211-ising-c4-09/deform/real.md)和[正实半平面表示 (7)–(8)](../../20261211-ising-c4-09/deform/transport.md)的候选结果。两者对
$$
       b_{ij}(h)=r_{ij}(h)/m_i(h)
$$
分别给出 $\partial_{h_k}b_{ij}\ge0$，以及 $b_{ij}(sh)/s$ 在 $s>0$ 上为 $(1+s^2x)^{-1}$ 的非负有限混合。$r_{ij}>0$，因为在零场矩展开中两标 $i,j$ 的系数给严格正的方差项。实射线上 $b_{ij}(sh)$ 在正无穷有界，混合因而在 $x=0$ 无原子。置
$$
     T_{ij,k}=h_k\partial_{h_k}\log b_{ij},\qquad
     \epsilon_{ij}=1-\sum_k T_{ij,k}.
$$
则 $T_{ij,k}\ge0$，$\epsilon_{ij}>0$。由 $r_{ij}=m_i b_{ij}$ 有
$$
   \boxed{\quad
     \frac{\partial_{J_{ij}}P|_{p}}{r_{ij}}
       =\psi_i-\sum_k T_{ij,k}\psi_k
       =\epsilon_{ij}\psi_i+\sum_k T_{ij,k}(\psi_i-\psi_k).
   \quad}                                                          \tag{2}
$$
可以任选一个端点作为 $i$。因此在**任意有限连通图**，所有接触 $\psi$ 最大站的边都给严格正号。更一般地，只需 $\psi_i>(1-\epsilon_{ij})\max_k\psi_k$。这包括有共同传递群的图与均匀配额，即使只改一条边，其他所有站点的剂量也按配额调整。

对总量不太大的窗可量化余量。若 $\widehat\mu$ 为上述混合在 $s=1$ 以 $(1+x)^{-1}$ 重权后的概率，则
$$
        \epsilon_{ij}=2\int\frac{x}{1+x}\,d\widehat\mu(x).
$$
设最大 $\psi$ 在 $i_0$。如果一条边给出负号，两个端点都要满足
$\psi_{i_0}-\psi_i>\epsilon_{ij}\psi_{i_0}$。再选一枚 $j$ 为每个 $i$ 的邻居，按 $T_{ij,k}$ 定义非负矩阵 $T$，其行和严格小于一。给定任意严格正站权 $q$，解 $w=(I-T^\top)^{-1}q$，则 $w$ 严格正。把每个有向选择的边耦合以 $w_i/r_{ij}$ 的速度同时增加，重合无向边将速度相加，有
$$
      \left.\partial_{\rm path}P\right|_p=\sum_i q_i\psi_i>0.         \tag{3}
$$
这给一类允许全图不同配额的合成增键方向。在原格上自然膨胀的方向并不由 (3) 自动实现。

## 更强的矩阵问题

作为整个 $p$ 向量的函数，$Q_{ij}(p)$ 是否联合凹？若是，则 (1) 的非负号成立，因为沿每条正射线 $Q_{ij}(0)$ 是零场值。这里有一个无需做数值微分的精确二次型。写 $D_v=\operatorname{diag}(v)$，并置
$$
   A=D_m+D_h\Gamma,\quad F=\sigma_i\sigma_j,\quad
   z=A^{-\top}\operatorname{Cov}_h(\sigma,F),\quad
   W= F-\sum_l z_l h_l\sigma_l .
$$
$A$ 可逆，因为 $AD_h=D_p+D_h\Gamma D_h$ 正定，且 $z=\nabla_p Q_{ij}$。用 $\kappa_h$ 表倾斜场的联合累积量，有
$$
 \boxed{\quad
  -A^\top \nabla^2_p Q_{ij}\,A
       = D_z\Gamma+\Gamma D_z
                 -\big(\kappa_h(W,\sigma_l,\sigma_k)\big)_{lk}
       =:M .
 \quad}                                                            \tag{4}
$$
事实上，沿 $h$ 的直线求两次导数，$p_l$ 的二次导数由 $h_l$ 乘第三累积量及求一次 $h_l$ 的两个交叉项组成。将 $\sum z_l \partial_h^2p_l$ 移到另一边即得 (4)。又由 $\operatorname{Cov}_h(W,\sigma_l)=z_l m_l$ 以及 $\sigma_l^2=1$，
$$
      M_{ll}=2z_l,\qquad
      M_{lk}=(z_l+z_k)Q_{lk}
                 -\left.\partial_{J_{lk}} Q_{ij}\right|_{p}
                          \quad(l\ne k).                           \tag{5}
$$
第二式由固定配额求导 $A\,\partial_{J_{lk}}h=-D_h\operatorname{Cov}_h(\sigma,\sigma_l\sigma_k)$。式 (4) 等价于给定配额时的计数协方差变化
$$
   \left.\partial_{J_{ij}}\operatorname{Cov}^{\star}(N)\right|_{p}
             =-D_h M D_h .                                        \tag{6}
$$
可直接对 $D_p+D_h\Gamma D_h$ 求导，也可用 $\partial_{J_{ij}}P^*|_p=-r_{ij}$ 及 Hessian 求逆。故矩阵猜想要求每次增加一条边时，在平均端点表始终相同的条件下，**任意有号线性计数的方差都不增**。这比只比较总计数强。

一个简单的障碍是 $M$ 一般不具有统一的非对角符号，不能逐元当作图 Laplace 矩阵。比如取三点，$1,2$ 以正耦合相连，$3$ 独立，考察 $F=\sigma_1\sigma_3$。令 $h_3$ 固定正，$h_1=h_2=t\downarrow0$。则 $Q_{13}=m_1m_3$。若 $g=\tanh J_{12}$，在 $1,2$ 块有
$$
     t(z_1,z_2)^\top\longrightarrow
        \frac{m_3}{4(1+g)}(2+g-g^2,\ g+g^2)^\top .
$$
这是把 $A/t$ 的二阶块极限 $\left(\begin{smallmatrix}2+g&g\\g&2+g\end{smallmatrix}\right)$ 作用于未知向量后得到 $m_3(1,g)^\top$。在 (4) 中 $W$ 有界，故 $M_{12}\to+\infty$；而 $M_{13}=-\Gamma_{11}\Gamma_{33}<0$，因为无场条件下此处只用两个独立分块，有场时它们也独立。由连续性，补一条足够弱的连接边仍有两种符号。一般图的半正定性在本稿尚未获证。
