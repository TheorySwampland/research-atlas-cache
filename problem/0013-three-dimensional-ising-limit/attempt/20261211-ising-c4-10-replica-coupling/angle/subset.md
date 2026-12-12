# 子集上的对数协方差梯度

本页只考虑当前后验，不使用标记换测度。基于[任意源相对三阶界](source.md)和[对数协方差半凸性](../clock/tail.md)。它们合起来可以把局部的平方费用从两个响应之比的平方降到比值的对数，并在只用少量位置时保留体积的正幂。

## 模型条件

用[任意倍率的取整](uniform.md)处理粗细两层，位置 $i,j$ 指细胞，体积 $v=S^{-3}$，原站自旋可重复。令 $D_i^e=\operatorname{Cov}(F,\Xi_{i,e})$，其中 $F$ 是任意非负磁源，所用站的响应均正。当前图允许实场任意，键固定。对半径 $h\ge 1/R$ 两层局部单位一致取 $L_h=L_{*,h}$，$\lambda_h=h^3 L_h^2$。令
$$
        d_{ij}=1/S\vee\|x_i-x_j\|_\infty,\qquad
        l_{ij}=L_h[1\vee(h/d_{ij})^b],\qquad
        \alpha=1-2b/3 .
$$
对 $\|x_i-x_j\|_\infty\le C_M h$，在任意再加的实场下，使用
$$
 \begin{aligned}
  0\le K_{ij}^{ef}&=\operatorname{Cov}(\Xi_{i,e},\Xi_{j,f})
                                           \le C_M l_{ij}^2,\\
  |\kappa(F,\Xi_{i,e},\Xi_{j,f})|
                       &\le C_M l_{ij}(D_i^e+D_j^f).
 \end{aligned}                                                      \tag{1}
$$
这些是[全图局部核 (2)](uniform.md)及[任意源 (2)](source.md)的候选前提，只要求竖键密度上界乘 $\lambda_h$ 足够小。也可以直接把 (1) 当作有限图假设。数值常数的几何依赖以下均略去。

## 子集估计

固定站 $i,e$，$J$ 是 $Mh$ 邻域内任意一组细胞，$\delta=h^{-3}\sum_{j\in J}v$。在各 $j$ 选一层 $f_j$ 和标量 $|w_j|\le1$，置
$$
     W_j=w_j\Xi_{j,f_j},\quad D_i=D_i^e,\qquad S_J=\max_{j\in J}
                                            |w_j|D_j^{f_j}.
$$
$J$ 非空时有
$$
 \boxed{\quad
 \sum_{j\in J} v\,|\kappa(F,\Xi_{i,e},W_j)|^2
       \le C\lambda_h \delta^\alpha D_i^2
                          [1+\log^+(S_J/D_i)] .
 \quad}                                                            \tag{2}
$$
约定 $\log^+0=0$，空集左侧为零。进一步，令 $\bar S=h^{-3}\sum_{j\in J}v |w_j| D_j^{f_j}$，则
$$
 \boxed{\quad
 \sum_{j\in J} v\,|\kappa(F,\Xi_{i,e},W_j)|^2
       \le C\lambda_h D_i^2 [1+\log^+(\bar S/D_i)] .
 \quad}                                                            \tag{3}
$$

证明。对任一位于 $J$ 或 $i$ 的位置 $l$，
$$
                 \sum_{j\in J}v l_{lj}^2\le C\lambda_h\delta^\alpha .
                                                                    \tag{4}
$$
因为 $h\delta^{1/3}\ge1/S$，在此距离内按球行和估计得到右侧。更远处用该距离处上盖乘体积，同样成立。$\delta>1$ 时以几何常数吸收。

取实 $u$ 满足 $\sum_{j\in J}v u_j^2=1$，对图加场 $tU$，$U=\sum_{j\in J}v u_j W_j$。用下标 $(t)$ 指这个变化。权 $w_j$ 及 $F$ 在移动期间不变。令
$$
       B=(\lambda_h\delta^\alpha)^{1/2},\qquad
       M(t)=\max\left(D_i(t),\max_{j\in J}|w_j|D_j^{f_j}(t)\right).
$$
由 (1) 与 Cauchy，$|D_i'(t)|\le C B M(t)$。任一 $|w_l|D_l^{f_l}(t)$ 的导数绝对值也有同一上盖。事实上第一项含 $|w_l|D_l^{f_l}$，第二项含 $|w_j|D_j^{f_j}$，另一权的绝对值至多一。由 (4) 取平方根正给所需常数。故
$$
                      M(t)\le M(0)e^{C B |t|} .                     \tag{5}
$$

另一方面，在这条直线上 $\operatorname{Var}_t(U)\le C B^2$，这是 (1)、(4) 与对称核的行和上盖。$D_i(t) Z(t)^2$ 是正测度的 Laplace 变换，$Z$ 为配分。具体地，将两份样本的源差和被标站之差相乘，给定分歧域和同号符号后，该乘积的条件均值由分歧域零场 GKS 非负，而 $U$ 在两份样本的和已经确定。故
$$
                (\log D_i(t))''\ge-2 C B^2 .
$$
将其积分并与 (5) 比较，在 $t$ 与 $(\log D_i)'(0)$ 同号时有
$$
      |t|\,|(\log D_i)'(0)|
               \le \log^+(S_J/D_i)+C B|t|+C B^2t^2 .
$$
取 $B|t|=\sqrt{1+\log^+(S_J/D_i)}$，再对单位 $u$ 取上确界即得 (2)。有限图中只用了全实轴上的 (1)。在无限格的有限支撑场和磁源情形，也可先于有限自由宿主上证明，再在各固定扰动处耗尽，或直接对有限边际使用极限的对数凸性。

若 $\bar S>0$，将 $J$ 分成 $|w_j|D_j^{f_j}\le\bar S$ 和
$$
                  2^n\bar S< |w_j|D_j^{f_j}\le 2^{n+1}\bar S,
                            \qquad n\ge0 .
$$
后者的体积比至多 $2^{-n}$。逐组用 (2)，按 $\sum_n2^{-n\alpha}(1+n)<\infty$ 合并到 (3)。若 $\bar S=0$，所有有效权为零。上述论证可在两个测量分量上分别施用再用平方的二项上盖。

下一页[对调两端](transpose.md)在一种方向的响应较小时利用 (2) 中的体积幂，并在另一种情形将两个位置交换。
