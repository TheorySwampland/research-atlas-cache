# 高度为热长度固定倍数的自由薄膜已有序

记 $\mathbb S_H=\mathbb Z^2\times\{-H,\ldots,H\}$，膜顶和膜底均自由。$\mathcal T_R=R^3p_R$。采用[自由盒下界](box.md)的全部输入。给定固定 $\tau>0$，存在 $C_\tau,c_\tau>0$，使 $H\ge C_\tau R$ 时，齐次 $\beta=\beta_c+\tau/\mathcal T_R$ 的薄膜满足
$$
 \boxed{\quad
      \inf_{j\ge1}G_{\mathbb S_H,\beta}^{\rm f}(0,je_1)
                             \ge c_\tau q_R .
 \quad}
 \tag{1}
$$
从而薄膜全正相在中心层有非零自发磁化，至少 $c'_\tau g_R$。这里全正相固定的是无穷远水平方向的边界。全自由有序态自身的单点均值仍为零。周期短边模型可先在同宽自由膜上补回周期键。

## 在横向一维的线族上继续传播

先取 $R$ 大二幂，$H$ 为 $R$ 的整倍数，$0<\tau\le \tau_0$。只在[相隔中心](cold.md#在相隔的中心增强)按参数 $0\le\theta\le\tau$ 增键，其余保持临界。允许只改膜内完整的中心盒，保留全部水平粗格对称。在中层定义 $h_\theta(n)=G^{\rm f}_\theta(0,nRe_1)/q_R$，$n\ge1$。$h_\theta$ 依赖 $H,R$，水平轴向非增，且 $h_\theta(1)\le C$，由两个互离的临界角点盒。由[自由盒 (1)](box.md)，对任意预先指定的大常数 $n_0$，只要 $H\ge A n_0 R$ 就有
$$
                 h_{\tau/2}(n_0)\ge b_\tau>0
 \tag{2}
$$
且 $b_\tau$ 与 $n_0$ 无关。

用[自由盒角度估计 (3)](box.md)的格线，这次只让 $w_2$ 在 $[-n/64,n/64]$ 变化，令 $w_3=0$。每个格边选择其上方的完整粗胞。沿两个水平方向有[反射比较](surface.md#反射比较)。故对 $n\ge256$，令
$$
      u_n=\lceil 9n/16\rceil,\qquad v_n=\lfloor 13n/16\rfloor .
$$
每一点至少一枚腿达到 $h_\theta(u_n)$，两端较远腿至多为 $h_\theta(v_n)$。有 $c n$ 条平行线，且标记二点不超过 $h_\theta(v_n)$ 乘 $q_R$。由[单胞比较](cell.md)的增键版，先有限水平方盒求导再自由耗尽，得
$$
  \log\frac{h_{\theta_2}(n)}{h_{\theta_1}(n)}
       \ \ge\ c n\int_{\theta_1}^{\theta_2}
              h_\theta(u_n)
                    \log\frac{h_\theta(u_n)}{h_\theta(v_n)}\,d\theta .
 \tag{3}
$$
该式只需膜内选用的中心有完整临界缓冲。水平耗尽时不用对有序相本身微分。

## 怎样补偿少一个横向方向

水平轴上的粗步序列对数凸。关于粗格站或相邻粗点中间面的条件反射为正型，因 $R$ 偶，都是穿站面。故对 $2\le u<n$，
$$
         h_\theta(n)\ge h_\theta(u)
             \left(h_\theta(u)/h_\theta(1)\right)^{(n-u)/(u-1)}.
 \tag{4}
$$
因此只要 $h_{\theta_1}(u_n)\ge b_\tau/2$，(3) 的左侧就有一个与 $n,H,R$ 无关的上界。单调性再给
$$
   h_{\theta_2}(v_n)
          \ge h_{\theta_1}(u_n)
                 \exp\!\left(-\frac{C_\tau'}{n(\theta_2-\theta_1)}\right).
 \tag{5}
$$
确实当 $h_{\theta_2}(v_n)$ 已较大时自动成立，否则可用整个区间内的固定下界来估计对数。

取 $n_{j+1}=\lceil 4n_j/3\rceil$，于是 $u_{n_{j+1}}\le v_{n_j}$。从 (2) 的 $\theta=\tau/2$ 起，第 $j$ 步只增加 $n_j^{-1/2}$。在规定膜厚之前，先选 $n_0$ 使 $\sum_{j\ge0} n_j^{-1/2}\le\tau/2$ 且 $C'_\tau\sum_{j\ge0} n_j^{-1/2}<\log2$。由 (5) 归纳，每一步的起点都保留 $b_\tau/2$，总改动不超过 $\tau$。送 $j\to\infty$ 即得周期中心模型在各粗距的下界。齐次增键由 GKS 给同一结论，任意水平距离由反射非增补齐，任意更大厚度由增域补齐。一般实 $R$ 和固定强度用[质量稿末节](mass.md#其余方向与任意固定强度)的定倍换尺，或先缩小增量。对中层两处取独立的、水平宽度趋无穷的分隔内盒，由极端边界夹逼得到所述自发磁化下界。
