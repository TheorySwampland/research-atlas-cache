# 物理传递的正梯度 Doob 变换

**条件证明，ising-c4-05。** 使用[连续正核 (1)–(2)](reveal.md)与[相邻层比值 (1)–(4)](ratio.md)。记 $h_N(i,\xi)=D_i T^N v_i(\xi)$，$h_N(j;i,\eta)=D_j T^N v_i(\eta)$。$T(\xi,d\eta)=\nu_\xi$。取边状态为位置 $i$ 与完整图样 $\xi$，允许记住 $i$ 自身的值。定义概率转移
$$
       P^{N}_{ij}(\xi,d\eta)=
               M_{ij}(\xi,d\eta)
                     \frac{h_N(j;i,\eta)}{h_{N+1}(i,\xi)} .
                                                                    \tag{1}
$$
其总质量为一，由 $D T=M D$。这对应外端在当前位置 $i$ 的正上方 $N+1$ 格，取走第一步。与 t13v 的[反向标记链](../../20261211-ising-kac-fold/modular/path.md)所用的左不变族不同，此处沿远点正响应向前变换。

**结论。** 存在可测的严格正比值 $Q_{ij}(\xi,\eta)=Q_{ii}(\xi,\eta)r_{ji}(\eta)$，其中 $r$ 如[相邻层 (2)](ratio.md)。在每张起始底面 $\xi$ 下，对每个有限 $q\ge1$，
$$
 \begin{split}
 &\left\|\frac{h_N(i,\eta)}{h_N(i,\xi)}
                       -Q_{ii}(\xi,\eta)\right\|_{L^q(\nu_\xi)}
                     \le C_q N^{-\epsilon},\\
 &\left\|\frac{h_N(i,\xi)}{h_N(i,\eta)}
                       -Q_{ii}(\xi,\eta)^{-1}\right\|_{L^q(\nu_\xi)}
                     \le C_q N^{-\epsilon}.
 \end{split}                                                       \tag{2}
$$
$Q_{ii}$ 与倒数有一致的全部有限矩。对固定 $i,j$，同样有 $h_N(j,\eta)/h_N(i,\xi)\to Q_{ij}$ 和倒数收敛。令
$$
             P_{ij}(\xi,d\eta)=M_{ij}(\xi,d\eta)Q_{ij}(\xi,\eta).
$$
对某个 $\epsilon>0$，有
$$
 \boxed{\quad
    \sup_{i,\xi}\sum_j\|P^{N}_{ij}(\xi,\cdot)-P_{ij}(\xi,\cdot)\|_{\rm TV}
          \le C N^{-\epsilon},\qquad \sum_j P_{ij}(\xi,\Omega)=1 .
 \quad}                                                            \tag{3}
$$
$P$ 平移协变，$\Omega=\{\pm1\}^{\mathbb Z^2}$。从当前位置看图样的链是紧空间上的 Feller 链，存在使增量平稳的起始环境律。这里没有把固定起始位置处的真实面律直接当作该平稳律。

## 位置尾的一致控制

以下 $d=1+|j-i|$。对任意 $0<\rho<2p-2$，有
$$
                    P^N_{ij}(\xi,\Omega)\le C_\rho d^{-2p+\rho}.
                                                                    \tag{4}
$$
先设 $d\le N$。由[贴壁 (1)](../wall.md)和清洁 Harnack，
$$
              h_N(j;i,\eta)\asymp h_N(j,\eta).
$$
由[相邻层 (1)](ratio.md)，在 $\nu_\xi$ 中后者的任意固定正阶矩根不超过其均值 $m_N(j,\xi)$ 乘常数。又[连续核 (2)](reveal.md)中 $M_{jj}\ge cT$，所以 $m_N(j,\xi)\le C h_{N+1}(j,\xi)$。记 $K^\xi_{ij}=M_{ij}(\xi,\Omega)=D_i T v_j$。有
$$
         c d^{-D}\le K^\xi_{ij}
              \asymp a_{u_i}^\xi(d)a_{u_j}^\xi(d)
                        \le C d^{-2p},                             \tag{5}
$$
来自[两壁根 (2)](../wall.md)、单站系数、固定倍径及振幅粗下盖。对 $d=1$ 用有限能。用 $M_{ij}\le C H_{ij}T$，取充分大的 $q$，对非负 $V$ 有
$$
 \int V\,dM_{ij}\le
       (K^\xi_{ij})^{1-1/q}(C H_{ij})^{1/q}
                             \|V\|_{L^q(\nu_\xi)}
       \le C_\rho d^\rho K^\xi_{ij}\|V\|_{L^q(\nu_\xi)} .
                                                                    \tag{6}
$$
由[相邻层 (2)](ratio.md)，
$$
       h_{N+1}(j,\xi)/h_{N+1}(i,\xi)
                 \asymp a_{u_j}^\xi(d)/a_{u_i}^\xi(d).
$$
若 $N/d$ 有界则直接由固定倍 Harnack。把 $V=h_N(j;i,\eta)$ 代入 (6)，合 (5) 除以 $h_{N+1}(i,\xi)$ 后至多为 $C_\rho d^\rho a_{u_j}^\xi(d)^2$，证明 (4)。

若 $d>N$，两端分开，用[贴壁估计](../wall.md)及高度 $N$ 处的清洁磁化上盖，得到
$$
          h_N(j;i,\eta)\le C a_{u_j}^\eta(d)\,g_N.
$$
$d$ 有界时增大常数。右侧振幅与 $h_d(j,\eta)/g_d$ 可比。因此其 $\nu_\xi$ 下 $q$ 次矩根至多 $C_q a_{u_j}^\xi(d)$，这里指单独的振幅，仍用 $m_d\le C h_{d+1}$。另有 $h_{N+1}(i,\xi)\asymp a_{u_i}^\xi(N)g_N$。用 (5)–(6) 及 $a_{u_i}^\xi(d)\le a_{u_i}^\xi(N)$，同样得 (4)。

## 除去行归一化

写 $b_N(i,\xi)=h_{N+1}(i,\xi)/m_N(i,\xi)$。对任意 $K$，
$$
 \begin{split}
 b_N(i,\xi)
   &=\sum_{j:\,d\le K}\int M_{ij}(\xi,d\eta)
         \frac{h_N(i,\eta)}{m_N(i,\xi)}
         \frac{h_N(j;i,\eta)}{h_N(i,\eta)}
                  + O(K^{-\zeta} b_N(i,\xi)),\\
 &\hspace{35mm}\zeta=2p-2-\rho>0 .
 \end{split}                                                       \tag{7}
$$
这是 (4) 求和。取 $K$ 大固定并用[相邻层稿](ratio.md)的 (1)–(2)，得 $b_N\le C$，有限小 $N$ 用有限能。对角给 $b_N\ge c$。

现在对 $N'\ge N\ge C K$ 比较 (7)。$d\le K$ 时，两个比值分别在 $L^1(\nu_\xi)$ 和上确界范数内有极限，后者上盖为 $C K^D$ 且误差为 $C K^D(K/N)^\gamma$。由 $M_{ij}\le C H_{ij}T$ 及行和，
$$
           |b_{N'}-b_N|\le C\{K^{D'}N^{-\epsilon_0}+K^{-\zeta}\}.
$$
取 $K=\lfloor N^\tau\rfloor$，$\tau>0$ 充分小，得一致幂速度趋于某个 $b_\infty(i,\xi)\in[c,C]$。因 $h_{N+1}(i,\xi)/h_N(i,\xi)=1+O(N^{-\gamma})$，代入[相邻层 (1)](ratio.md)便得到 (2)，$Q_{ii}=Z_i/b_\infty$。在同一 $K$ 内，(7) 的两比值乘积对 $M_{ij}$ 积分时，即使在各项先取绝对差也有 $O(K^{D'}N^{-\epsilon_0})$ 上盖。因而连同 (4) 的尾即得 (3)。固定 $i,j$ 的跨点版本由 $r_{ji}$ 的收敛得出。

## 从所在位置看环境

令 $(\tau_j\eta)_k=\eta_{j+k}$，定义
$$
             \mathscr P f(\xi)=
                  \sum_j\int P_{0j}(\xi,d\eta) f(\tau_j\eta).
$$
$M_{ij}$ 由[连续核 (4)](reveal.md)及半空间条件核的连续性给 Feller 性。每个有限 $N$ 的 (1) 在固定 $i,j$ 时也保持连续性，位置和由 (4) 一致逼近。故 (3) 给 $\mathscr P$ 保持连续性。紧性下任意起始律的前 $n$ 步分布 Cesàro 平均的弱极限点为不变概率。取其一作起始，保留每步的 $j$ 作带标记的转移输出，所得位移具有平稳增量。该过程没有假设独立增量、遍历性或极限位置分布的唯一性。(4) 的可和尾未给单步一阶矩。
