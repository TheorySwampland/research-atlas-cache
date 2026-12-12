# 远读数预测的两站差

**条件证明，ising-c4-05。** 用[贴壁比较](../wall.md)、[两段相乘及平方 (1)、(9)](../second.md)、[全记录相对影响 (1)](../oscillation.md)和 t13t 的[严格自由壁臂](../../20261211-conformal-locality/surface/arm.md)。让 $\eta$ 是一张真实整面，写 $E_\eta,\Gamma_\eta$ 为上半空间给定它的条件期望和协方差，$u_j=(j,1)$。取 $F$ 读高度至少 $R$、直径至多 $C_0R$ 的有限集 $V$，$\|F\|_\infty\le1$。令
$$
       f(\eta)=E_\eta F,\quad d_j=\operatorname{dist}_\infty((j,0),V),
       \quad w_j=a_{u_j}^\eta(\lfloor c_1 d_j\rfloor).
$$
这里 $c_1$ 是充分小固定常数，小下标取至少一。原格上 $R$ 取充分大。以 $p>1$ 表严格自由壁指数，则在全部图样下
$$
 \begin{aligned}
   |D_j f|&\le C w_j,\\
   |D_jD_k f|&\le C(1+|j-k|)^{-p}(w_j+w_k)\quad(j\ne k).
 \end{aligned}                                                     \tag{1}
$$
从而用[分块稿](block.md)中的记号，对 $0<\theta<2p-2$，
$$
 \boxed{\quad
  E_{\xi\sim\pi} M_{\theta,\nu_\xi}(f)^2\le C_\theta/R .
 \quad}                                                          \tag{2}
$$
$\xi$ 是 $\eta$ 下方一层，$\nu_\xi$ 是 $\eta$ 给定 $\xi$ 的条件律。因此 (2) 实际上是用 $\pi$ 来算 $\eta$ 的平均。

## 两端改场

把 $u_j,u_k$ 两站场在 $[-\beta_c,\beta_c]$ 内改变。侧顶振幅在改场前后统一可比。为说明这一点，取半盒外壁分别给全正和全负，中心根磁化之差记 $a$。改变内站 $v$ 的场时，$\partial_v a$ 是两种图样下根与 $v$ 协方差之差。也可将根与外壁视为两端，研究
$$
  a^h_e(s)\asymp\Gamma_h(e,z_s)/g_s
$$
的[贴壁表示 (1)](../wall.md)，其中 $z_s$ 在清洁区。根及 $v$ 均在第一层。若 $v=e$，单站加场的仿射分式直接给常数。若 $v\ne e$，用以下有限改场比较。对任意两站 $e,z$，协方差是双副本中 $e,z$ 在分歧域同一双倍键 FK 实簇概率的两倍。共同实场只作用于一致域，给定分区后分歧域簇符号公平。有限图内改动两站有界场时，双样本及其给定自旋的局部 FK 键的联合密度有一致正上下界，故协方差保持固定倍数。取自由耗尽时对协方差本身取极限即可。或者对端组接线后的根磁化差使用同一论证，有限场时选前一办法更直接。有限个有界小尺度则用有限能。

$D_j f$ 可把 $\Gamma_h(\sigma_{u_j},F)$ 在单站场段积分再取半值。给侧顶壁后两读数分隔，故有 (1) 首行。对 $D_jD_k f$，在两场矩形积分的被积项是
$$
             E_h[X_j X_k F^\circ],\qquad
 X_i=\sigma_{u_i}-E_h\sigma_{u_i},\quad F^\circ=F-E_h F .
$$
下面均在同一份积分中的场 $h$ 下，振幅最后再换回原图样。

## 近站与远站

设 $d_j\le d_k$，$l=|j-k|$。若 $l\le c d_j$，$c$ 取充分小，给定以 $(j,0)$ 为心、半宽 $4l+4$ 的侧顶壁 $S$。与[正壁升高 (4)](../shift.md)的三项估计相同，FKG 和全协方差公式给
$$
 \begin{split}
 E_h|E_h[X_jX_k\mid S]|
 &\le \Gamma_h(u_j,u_k)
     +C a^h_{u_j}(\rho)a^h_{u_k}(\rho)
 \le C a^h_{u_j}(\rho)a^h_{u_k}(\rho),\qquad
 \rho=\max(1,\lfloor c_2 l\rfloor).
 \end{split}                                                       \tag{3}
$$
条件协方差非负且其平均至多原协方差，因为两条件均值在 $S$ 上递增。条件均值与原均值的差由各根的振幅上盖。末式用[贴壁 (2)](../wall.md)。对有界小 $l$ 可直接用有限能调整常数。

由[全记录影响 (1)](../oscillation.md)，以原点平移至 $j$，令 $n=4l+4$，$t\asymp d_j$ 为足够小的固定倍数，
$$
      |E_h[F^\circ\mid S]|\le C b_h(n,t).
$$
选 $c$ 使两尺度满足所引分离条件。由[两段相乘 (7)–(9)](../second.md)和固定倍径比较，
$$
             a^h_{u_j}(\rho)b_h(n,t)\le C a^h_{u_j}(\lfloor c_1 d_j\rfloor).
$$
另一端 $a^h_{u_k}(\rho)\le C l^{-p}$，由实场差比较、自由半空间贴壁臂，或[半盒振幅 (5)](../../20261211-ising-kac-fold/modular/stripe.md)中同样的赔率论证。给定 $S$ 后 $X_jX_k$ 与 $F$ 条件独立，故得到 (1) 第二行。

若 $l>c d_j$，则 $l\le d_j+d_k+C_0R\le (2+C_0)d_k$。两端取半径为 $c' d_j,c''l$ 的互不相交小半盒，均避开 $V$。给出盒外记录后，两根中心化后的预测绝对值分别由 $C w_j$ 与 $C l^{-p}$ 上盖，$F$ 已定。乘积积分即得 (1)。

最后，$E_\pi w_j^2\lesssim d_j^{-3}$，且 $\sum_j d_j^{-3}\lesssim_{C_0}R^{-1}$。把 (1) 平方后求和，$\sum_{k\ne j}(1+l)^{\theta-2p}<\infty$，证明 (2)。
