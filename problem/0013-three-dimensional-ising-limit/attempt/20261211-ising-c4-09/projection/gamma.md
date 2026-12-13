# 同一项的全部插槽，沿任意非负读数按二阶 Gamma 分布混合

Lacia，ising-max-09。候选。接[阶数和位置 (1)](levy.md)（688a480d）、[双位置 (4)](pair.md)（d299ceec）及[磁谱顶序 (1)–(3)](summit.md)（7647bac4）。这里保留每项的经验测度，所说的同一项是磁荷正级数的一项。极限可带逐行选择的微观标签。无需 $e_D\to0$，无需预选有源格。

## 一份共同的标签空间

按[截顶对齐](axis.md#多留一段截顶宽度)（33b250bf）取 $T,t,\rho,\sigma,m$、保留盒及内表，$e=e_D$。这里只用 $0\le d=-\log\rho\le\sigma=o(t)$、$t=o(T)$。$E=D/2$，$h_W=f=w|_P$，$h_Z=f/\rho$，$P$ 的长度和两场单位如[中央选面](levy.md#选盒和切面)。取紧度量空间 $K$，每行把位置 $x\in P$ 按可测标记 $\chi_n(x)$ 映入 $K$。一位额外标记记录是否在 $E$，使中央标签集 $K_0$ 为开闭集。可同时记录原位置及任意可数个有界标签。

使用原格对齐 $h_U$ 的全部正项质量 $\mathrm{wt}_U$。次数 $j$ 的一项记
$$
     r=tj,\qquad
        \theta=\frac1j\sum_{i=1}^j\delta_{\chi_n(x_i)},\qquad
              Y=r\theta .
$$
取有限正测度
$$
     \mathcal X_{U,n}=\frac1e\sum\mathrm{wt}_U
                         (1-\exp(-r))\,\delta_{(r,\theta)} .
$$
符号 $\sum$ 包括各个位置的积分。两侧在 $(0,\infty)\times\mathcal P(K)$ 上共同抽子列，记极限为 $\mathcal X_U$。有
$$
      \boxed{\quad
      \mathcal X_{U,n}\{r<B^{-1}\text{ 或 }r>B\}\lesssim B^{-1/4}
                             \qquad(B\ge1).
       \quad}                                                       \tag{1}
$$
这就是带位置稿 (1) 的阶数边际证明，两侧均可先用原格剂量，在保留盒的选择中对全部二次幂要求该上盖。总质量 $\asymp1$。改用相同物理输入 $f$ 或截顶对齐的 $f/m$，在小侧只给每阶乘 $\exp(-dj)$ 或 $\exp(-\sigma j)$，故 (1) 仍成立且极限相同。

## 任意读数的混合

为对同一极限同时使用所有严格正的连续权 $u$，先在盒选择中对 $r_0=2^{-k}, k\ge1$ 各用[双位置 (4)](pair.md)，给定的例外盒权分成正的可和预算。常数允许读 $k$。取 $u,\phi$ 为 $K$ 上的实连续函数，$u\ge a>0$，$\phi\ge0$，$\phi$ 在 $K_0$ 外为零。写 $Y(u)=\int u\,dY$ 等。定义
$$
      d\mathcal N_{U,u}=
             \frac{\exp(-Y(u))}{1-\exp(-r)}d\mathcal X_U .
$$
总质量可无穷，$Y(\phi)$ 可积。存在有限正测度 $\nu_{U,u,\phi}$，支于 $[0,\|\phi\|_\infty/a]$，有
$$
   \boxed{\quad
      (Y(\phi))_\#\big[Y(\phi)\,\mathcal N_{U,u}\big]
            =\int \operatorname{Gamma}(2,\lambda)\,
                                      d\nu_{U,u,\phi}(\lambda).
       \quad}                                                       \tag{2}
$$
采用尺度参数，$\lambda>0$ 时密度为 $s\exp(-s/\lambda)/\lambda^2$，$\lambda=0$ 约定为零点质量一。实际有
$$
       \nu_{U,u,\phi}([0,\delta])\lesssim_{a,\|\phi\|_\infty}
                         \delta^{1/4}\qquad(0<\delta\le1).
                                                                    \tag{3}
$$
令 $\kappa_{U,u}(\phi)=\max(\{0\}\cup\operatorname{supp}\nu_{U,u,\phi})$。两场的同一组权满足
$$
 \boxed{\quad
            c\kappa_{W,u}(\phi)\le\kappa_{Z,u}(\phi)
                                      \le\kappa_{W,u}(\phi).
       \quad}                                                       \tag{4}
$$
等价地，$\kappa_{U,u}(\phi)^{-1}$ 是
$\int Y(\phi)\exp(zY(\phi))\,d\mathcal N_{U,u}$
在 $z\ge0$ 的收敛上端。此处交换约定 $1/0=\infty$。若 $\phi=\mathbf1_{K_0}$，则两个谱顶都有固定正下盖。权的上下界和所保留的常数固定时下盖统一。

## 把指数读作磁荷

在原格表上用
$$
         v_U=\exp(-t u)h_U,\qquad b_U=t\phi\,v_U
$$
及同样的截顶表，函数均按标签拉回。固定 $z$ 在零附近，直接按项计算，
$$
 \begin{aligned}
      \frac{J_U(v_U+z b_U)-J_U(v_U)}e
       &=\int\frac{\exp(-Y(u))}{1-\exp(-r)}
             \left[\prod_{i=1}^j(1+zt\phi(\chi_n(x_i)))-1\right]
                                                   d\mathcal X_{U,n}\\
       &\longrightarrow
             \int(\exp(zY(\phi))-1)\,d\mathcal N_{U,u}.
 \end{aligned}                                                     \tag{5}
$$
乘积只读 $r,\theta$，其对数与 $zY(\phi)$ 相差 $O_{\phi,z}(tr)$。取 $|z|\|\phi\|_\infty<a/2$，括号模至多 $C r\exp(ar/2)$，因此 (1) 足以传递整个积分。相同论证适用于小侧的截顶对齐。

另一方面 $R_{v_U}^U(b_U)\ge a/\|\phi\|_\infty$，由 $(1+ta)\exp(-ta)\le1$ 和首根单调，零方向无须此商。磁谱除以 $e$ 后的总质量有上盖，由 (5) 一阶项。负端模至多 $F_U(b_U)=O(t)$。因此 (5) 的极限等于一份正谱的分式 $\int z/(1-z\lambda)\,d\nu(\lambda)$，且由紧支唯一性小侧两种对齐所得 $\nu$ 相同。对 $z$ 求导得到 $\int(1-z\lambda)^{-2}d\nu$。由 Laplace 变换唯一性得 (2)，无须给不同 $\phi$ 预设同一个混合参数。

在 (2) 左侧的 $s\le\delta$ 部分，$r\le\delta$ 用 (1) 付 $O(\delta^{1/4})$。$\delta<r\le1$ 用 $C\delta/r$ 乘 $\mathcal X_U$，按二幂档求和仍付 $O(\delta^{1/4})$。$r>1$ 至多付 $C\delta$。对 $0\le\lambda\le\delta$，对应 Gamma 在此段概率有正下盖，故得 (3)。这也给任意 $0<p<1/4$ 的统一负 $p$ 次矩上盖。若读全部中央位置，方向磁谱总质量有正下盖，由[共同位置 (1)](site.md)（197c8cd5）在固定紧阶数段的中央权。同 (3) 合用即给正谱顶下盖。

## 换场

只须核对磁谱顶序 (1) 的位置测度条件。取 $0<r_0\le\min(a,1/2)$ 为二次幂倒数。对 $i\in E$，
$$
   d\mu_U=h_i^U(v_U)\,db_U(i)
       \le \|\phi\|_\infty t h_i^U(\exp(-r_0 t)h_U)\,dh_U(i).
$$
两侧在 $A^W(i,r_0t)>N$ 上的总量均至多 $C e\exp(-cN)$，由预选 (4)。余下位置处两侧 $\mu_U$ 彼此至多相差 $C\exp(CN)$ 倍。确实在 $u$ 有界时，把退步从 $r_0 t$ 加大至 $\|u\|_\infty t$ 至多把每层的角差增大固定倍，由沿删量正规化导数准单减。再用[双位置 (3)](pair.md)和同稿 (6) 前对 $H_i$ 的比较，点态退步夹在两份常数退步之间。因子 $\phi$ 两侧相同。故任一侧质量为 $o(e)$ 的集合在另一侧也为 $o(e)$，先固定 $N$ 再送无穷即可。由 $F_W(b_W)=O(t)=o(T)$，磁谱顶序 (2) 给 (4)。

所有讨论针对同一份 $\mathcal X_Z,\mathcal X_W$。给定标记后，计算连续权的极限不再抽取新的盒。由 (2)，非零读数的正半轴分布在每个开区间都有正质量，其带 $Y(\phi)$ 权密度除以自变量后完全单调。由 (4)，任意严格正 $u$ 和中央非负 $\phi$，若大侧在 $u-z\phi$ 修改后的该项指数矩在 $z$ 右邻域仍有限，则小侧也有限。未给出两场每一项的质量序，也未声称指数矩恰在上端时收敛。
