# 在同一张临界格上分离跳长和探测长度

令 $\sigma$ 为原格临界零场自旋，$e=e_1$。所有 $i\in\mathbb Z^3$ 同时给出一份报告
$$
    U_i=\sigma_i-\sigma_{i+ke}+u^{-1/2}\xi_i,\qquad
    B_{k,u}(j)=E\operatorname{Cov}(\sigma_0,\sigma_j\mid U),
       \qquad \chi_k(u)=\sum_j B_{k,u}(j).
$$
$\xi_i$ 独立标准正态。取 $k\to\infty$，$u=u(k)>0$。仍记 $g_k^2=G(ke),\ \mathcal C_k=k^3g_k^2$。使用[三跳稿](tripod.md)、[厚板分离](slab.md)、[窗口预测](atomic.md)的候选输入以及[全格距固定端候选][C]。设 $Q$ 为单位距规范的固定端，$b_*=\int B_{Q,1}^{\,w}$ 为[格边稿](edge.md)的白报告常数，$J=I(P_1)>0$ 为[全频稿](filter.md)的单跳常数。

## 主式

只要 $u\mathcal C_k\to0$，有
$$
          \boxed{\displaystyle
                u^3\mathcal C_k^2\,\chi_k(u)\longrightarrow b_*/J
                                       \ \in(0,\infty) .}           \tag{1}
$$
此外取首个整数 $R$ 满足 $u^3\mathcal C_k^2\mathcal C_R\ge1$，则
$$
 \begin{aligned}
     \frac1{\mathcal C_R}\sum_j B_{k,u}(j)\delta_{j/R}
                   &\Longrightarrow B_{Q,J}^{\,w},\\
     \limsup_{k\to\infty}\frac1{\mathcal C_R}
         \sum_j e^{c(|j|/R)^\theta} B_{k,u}(j)&<\infty
 \end{aligned}                                                       \tag{2}
$$
对某些 $c,\theta>0$ 成立。因此所有固定次矩同时传递。第一尺度 $k$ 决定总量，第二尺度 $R$ 决定空间形状。

确实 $\mathcal C_R\to\infty$，相邻比趋一，所以 $u^3\mathcal C_k^2\mathcal C_R\to1$。由严格滑动幂，$\mathcal C_R/\mathcal C_k\to\infty$ 强制 $R/k\to\infty$。由[三跳稿 (2)](tripod.md)，$J_k\to J$。给定有限组跳报告后，后验只增加正键与实场，故 $B_{k,u}\ge0$，可按鞅收敛到全格。由[窗口预测](atomic.md)，卷积测试收敛。按[格边稿 (2)](edge.md)使用一张正窗得任意紧集质量有界，故有紧支测试的收敛。再用[厚板稿 (1)](slab.md)及[分割窗证明 (1)](site.md)，得 (2) 的第二行。确实宽 $R$ 的两个非负磁窗相距 $mR$，以其四次矩配合两端总变差，平均条件协方差上盖 $C\exp(-c m^\theta)$。按 $R$ 的整数平移分割单位，位置核非负，故加权求和即可。

由固定端的尺度律，$\int B_{Q,J}^{\,w}=b_*/J$，所以 (2) 给 (1)。这些都是实际先验的平均条件协方差，没有把探针振幅设为常数。

## 一个预先给定的精度

取 $u=k^{-3}$，此时 $u\mathcal C_k=g_k^2\to0$。写 $p=3-2\Delta$。则
$$
       k^{2p-9}\chi_k(k^{-3})
                   \sim\frac{b_*}{J}(k^\Delta g_k)^{-4}.             \tag{3}
$$
若再采用[扩充极限](limit.md)的前件，左边有扩充非负极限。纯幂成立当且仅当任一无穷列上左边有正常下界和有限上界。若该极限为 $d\in(0,\infty)$，则所有正探针 $f$ 的纯幂系数同为
$$
          \lim_{R\to\infty} R^\Delta Z_R(f)
                          =\left(\frac{b_*}{Jd}\right)^{1/4}
                                  \|Q(f)\|_2 .
$$
(3) 与[最近邻三方向报告 (2)](site.md)有一个区别。最近邻的总量中磁振幅消去，单站非线性量还能看见它。增长跳长时，总量本身已经保留振幅，且取倒数四次幂。现有估计没有独立给出 (3) 左边的正有限双侧界。

[C]: ../../20261214-absolute-magnetization/work/result.md
