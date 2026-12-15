# 远端熵的均匀混合与相对熵下盖

取[熵稿 (1)–(4)](entropy.md)的原格无穷远端 $q=\ell$。支持集在 $[-AR,AR]^3$ 中，$\sum p_i=1$，$0\le p_i\le A/R^3$。前半部分无需正下界。仅在最后的局部谱估计中另取半径 $cR$ 的球，其上 $p_i\ge c/R^3$。只在 $p_i>0$ 的站上计算。$A,c$ 固定，以下常数允许依赖于它们。使用[两团合并 (2)](../../20261211-tangent-uniqueness/defect/merge.md)的相对误差及其原格前提，保留所引输入的核验状态。

写
$$
    K_p(i,j)=-\partial_i\partial_j E_q(p)
        =\int_0^\infty T(sp)_{ij}\,ds,\qquad
    P_p(i,j)=K_p(i,j)p_j .
$$
由熵稿，$P_p$ 是可逆的 Markov 矩阵，在 $L^2(p)$ 上半正定，平稳分布就是 $p$。以下给出在充分大半径上的**同一个严格余量**。

## 定理

存在 $\delta>0$ 及格集 $B$，$p(B)\ge\delta$，使
$$
   \boxed{\quad
        K_p(i,j)\ge\delta\quad(i\text{ 任意},\ j\in B),\qquad
        P_p^2(i,j)\ge\delta^2 p(B) p_j\quad(i,j\text{ 任意}).
   \quad}                                                         \tag{1}
$$
特别地，存在 $\rho<1$，使对任意 $\sum v_i=0$，
$$
  \begin{aligned}
          0&\le-D^2 E_q(p)[v,v]\le\rho\sum_i v_i^2/p_i,\\
   -D^2(\mathcal H-E_q)(p)[v,v]&\ge(1-\rho)\sum_i v_i^2/p_i .
 \end{aligned}                                                     \tag{2}
$$
若 $p,p'$ 都满足同一单站权重上盖，沿整条线段可用同一余量。因此 Jensen 差记作 $\mathcal J_F(p,p')=F((p+p')/2)-(F(p)+F(p'))/2$ 时有
$$
    0\le\mathcal J_{E_q}(p,p')\le\rho\,\mathcal J_{\mathcal H}(p,p').
                                                                    \tag{3}
$$
两端的零坐标由开线段和连续性处理。对平移前后落在同一固定大盒的窗，(3) 对实际熵增严格优于只用 Shannon 熵的上盖。

## 一个远点和一对近点

写 $g_R^2=G(\lfloor R\rfloor e_1)$，由[全宽比较](../../20261211-critical-magnetic-path/paper/scale.tex)有 $g_R^2\asymp\chi_R/R^3$。定义对称核
$$
                       U_{ijk}=-\partial_i\partial_j\partial_k q(0).
$$
逐项非负由 $T_{ij}(t e_k)\ge0$。若 $i,j$ 围成近对，在半径 $r$ 的球内，第三点 $k$ 相隔 $l$，$l\ge C_* \max(r,1)$ 且比例足够大，则
$$
                        U_{ijk}\ge c_* G(i,k).                      \tag{4}
$$
说明从两团公式读出混合项的细节。在第一团放单位点表 $e_i,e_j,e_i+e_j$，第二团放 $e_k$，两团同时乘 $\lambda\downarrow0$。设第一团单位总质量为 $m=1$ 或 $2$。将
$q(\lambda f)+q(\lambda e_k)-q(\lambda(f+e_k))$
除以 $\lambda^3$，主项为 $m(m+1)G(i,k)$，相对误差 $O((\max(r,1)/l)^\eta)$。三次相减取第三张表减去前两张，主系数为 $6-2-2=2$，且剩下的 Taylor 系数恰为 $U_{ijk}$。输入公式中两团的中心可对三张表取同一点，近团用以 $i$ 为中心的公共包围盒即可。$i=j$ 也可直接用 $U_{iik}=2G(i,k)$。

于是对任意 $i$ 及 $j\in B$，
$$
                         \sum_k p_k U_{ijk}\ge c_1 g_R^2 .        \tag{5}
$$
选 $0<\epsilon'\ll\epsilon\ll r\ll1$。先由权重上盖取 $r$ 使任一半径 $rR$ 的球至多有一半质量。把支撑按直径至多 $\epsilon'R$ 分成固定数目的小格，取质量最大的一格中有正权重的站为 $B$。若 $|i-j|\le\epsilon R$，让 $k$ 在距 $j$ 至少 $rR$ 处移动，$\epsilon/r$ 取充分小。若 $|i-j|>\epsilon R$，让 $k$ 在 $B$ 中移动，$\epsilon'/\epsilon$ 取充分小，用 $j,k$ 作近对。每种选择都有固定正质量，涉及的远距均与 $R$ 可比。

## 由一个系数给出一段强度

令 $s=t/g_R$，$Z=E e^{s\sigma\cdot p}$，$\mu_i=\langle\sigma_i\rangle_{sp}$，$a_i=\partial_i q(sp)$。对 $0\le t\le1$ 有
$$
     Z\le C,\quad Z-1\le Ct^2,\quad 0\le\mu_i\le C g_R t,\qquad
       0\le a_i\le1 .
$$
用 Wick、GHS、$G p\lesssim g_R^2$ 即可。再写
$$
   b_{ij}(t)=\lim_{z\to\infty}
     \frac{\operatorname{Cov}_{sp}(\sigma_i\sigma_j,\sigma_z)}{G(0,z)}
                      =\mu_i a_j+\mu_j a_i-T(sp)_{ij}.
$$
它介于零和 $C g_R t$，前者由 GKS，后者由 GHS。这里有一个避免有号 Taylor 误差的办法。$Z\mu_i$ 和 $Z^2 b_{ij}$ 都是非负系数奇幂级数，$Z^2 a_i$ 是非负系数偶幂级数。前者的磁化用零场展开，其余用[双副本公式 (3)](pressure-entropy-feedback.md)。取远端极限对固定有限支撑可逐项做，因为源的任意幂只有同一有限张图样。于是用 $t=1$ 的总上界支付从第三次项开始的全部余项，
$$
  \mu_i=\mu_i'(0)t+O(g_R t^3),\qquad
  a_i=1+O(t^2),\qquad
  b_{ij}(t)=b_{ij}'(0)t+O(g_R t^3).
$$
撇号此处是对 $t$ 求导。由上面的恒等式，
$$
            T(tp/g_R)_{ij}
               =\frac{t}{g_R}\sum_k p_k U_{ijk}+O(g_R t^3).        \tag{6}
$$
即使 $i,j$ 重合或非常近，上盖也一致。由 (5) 在固定小强度段内得到 $T\ge c g_R t$，用 $ds=dt/g_R$ 积分得 (1) 首式。

对第二式，将中转站限制到 $B$ 内并用对称性。$P_p^2$ 去掉常数行 $\delta^2 p(B)p$ 后仍为非负，余下的行和为 $1-\delta^2p(B)$，可逆性给零均值空间的算子范数上盖。因此 $P_p$ 在该空间范数至多 $\sqrt{1-\delta^2p(B)}\le\rho<1$。用[熵稿 (3)](entropy.md)和 $w_i=v_i/p_i$ 得 (2)，沿线段积分即得 (3)。

## 逐站的收缩

在正支撑上定义
$$
                  d_i(p)=\exp(-1-\partial_i E_q(p)).
$$
由[熵稿 (1)](entropy.md)，$d_i(bp)=b d_i(p)$。它的几何平均及对数导数分别是
$$
       \prod_i d_i(p)^{p_i}=e^{-E_q(p)},\qquad
            \partial_{\log p_j}\log d_i(p)=P_p(i,j).              \tag{7}
$$
第一式只对概率表，第二式对任意正表。故 $d_i$ 对每一站保序。若 $p,p'$ 有相同正支撑且 $\sum_i\min(p_i,p'_i)\ge b>0$，用逐站几何插值
$p_i(s)=p_i^{1-s}(p_i')^s$。总质量至多一，且至少为 $b$，故归一后整条路仍可用 (1) 的同一较小常数。设 $\operatorname{osc}$ 为最大值减最小值，得
$$
   \boxed{\quad
     \operatorname{osc}_i\log\frac{d_i(p')}{d_i(p)}
        \le (1-\delta_*)\operatorname{osc}_i\log\frac{p_i'}{p_i},
                      \qquad \delta_*>0 .\quad}                    \tag{8}
$$
事实上每行都包含同一份质量至少 $\delta_*$ 的子概率，沿路积分即可。这里的量化收缩对半径一致。它比较同一张图上的两张输入表，尚不能把两格距的转移矩阵视作相同。

## 站对不能集中在稀疏集

记 $\pi_p(i,j)=p_i p_j K_p(i,j)$，它的两边缘都等于 $p$。对任意站对集合 $D$ 有
$$
        \pi_p(D)\le C[(p\otimes p)(D)]^{3/7}.                     \tag{9}
$$
这里只在改善指数时使用[正场稿 (1)](../../20261211-tangent-uniqueness/field/positive-field.md)和全尺度 $B_R R^3/\chi_R^2$ 有界。若仅用 $G p\lesssim g_R^2$ 与远端上盖，指数可换为 $1/3$。

确实，以 $s=t/g_R$ 分开低剂量及其余部分。$t\le1$ 时由 (6) 之前的上盖，$T(sp)_{ij}\lesssim g_R t$。$t\ge1$ 时，以站场上界 $C t/(R^3g_R)$ 的全空间磁化控制全部 $\mu_i$，故 $T(sp)_{ij}\lesssim g_R t^{1/3}$。在 $t\le L$ 积分，$L\ge1$，给 $C L^{4/3}(p\otimes p)(D)$。在 $t>L$，直接对所有站对求和，得
$$
        \sum_i p_i\partial_i q(Lp/g_R)
                   \le (g_R/L) q(Lp/g_R)\le C/L
$$
由凹性和远端局部上盖成立。平衡两项即得 (9)。若只用 $T\lesssim g_R t$，平衡 $C L^2 (p\otimes p)(D)+C/L$ 即得弱版。

特别地，取每格直径至多 $\epsilon R$ 的任意分区，站对落在同一格的概率至多 $C(\epsilon+1/R)^{9/7}$。这比只知道连续极限不含对角原子更强，分区可随 $R$ 任意改变。

## 向内限制后的谱

本节另取一枚半径 $cR$ 的正球，且 $p_i\ge c/R^3$ 于球内。对其同心半径 $cR/4$ 的子球 $B$，把 $P_p$ 压缩到 $L^2(p|_B)$，对任意固定 $r>4/3$ 有
$$
          \sum_k\lambda_k^r\le C_r,                               \tag{10}
$$
$\lambda_k$ 是该非负压缩的特征值。这里使用与 (9) 强版相同的输入。证明中低剂量 $0\le t\le1$ 的迹已由上面的逐项界控制。对 $t\in[L,2L]$ 记贡献为 $A_L$，$L=1,2,4,\ldots$。由 $T(sp)_{ii}=2\mu_i a_i$，大剂量的迹至多
$$
   C L^{1/3}\int_L^{2L}\sum_i p_i\partial_i q(tp/g_R)\,dt
                     \le C L^{1/3},
$$
这里用 $g_R q(tp/g_R)\le C$。另一方面，$B$ 内每一行的总质量至多 $C/L$。为看出这一点，固定 $i\in B$，取球心为 $i$、半径 $cR/8$ 的格球，记它的均匀概率为 $u$。对该球中任意 $j$，把 $p$ 平移 $j-i$ 以后仍然逐站支配 $b u$，其中 $b>0$ 一致。由 GHS 和平移，
$$
    \partial_i q(Lp/g_R)
       \le\partial_j q(L b u/g_R).
$$
以 $u$ 平均右端，得至多 $g_R q(L b u/g_R)/(L b)\le C/L$。左端正是原站从 $L$ 到无穷的行质量。故 $A_L$ 的算子范数至多 $C/L$，用 $\operatorname{Tr} A_L^r\le\|A_L\|^{r-1}\operatorname{Tr}A_L$ 及 Schatten 范数的三角不等式作几何求和得 (10)。这里没有声称同一谱界一直保持到输入窗的零边界。
