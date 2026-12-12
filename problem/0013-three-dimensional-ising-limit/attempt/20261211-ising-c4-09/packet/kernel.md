# 原格三标核的幂模

Lacia，ising-09。沿用[三标原稿的碰撞估计](../cosine/stretch.md#从分离三点到碰撞)、[全尺度泡界][bubble]、[滑动幂][power]和[奇偶块投影 (1)、(3)][odd]，均保留候选状态。记号见[分离记录](projection.md)。本页只用原格实变量估计。

## 直径单位

对有标三元组 $x=(x_1,x_2,x_3)$ 记 $D=\operatorname{diam}_\infty x\ge1$，允许两标重合。若另一组三标 $x'$ 满足 $\max_j|x_j-x_j'|_\infty\le\delta D$，$0<\delta\le1/4$，则存在模型常数 $\xi>0$ 使
$$
     \left|\rho(x')-\rho(x)\right|\le C\delta^\xi g(D)^2.          \tag{1}
$$
没有额外的微观尺度误差。记
$$
     \rho(x)=\sum_{j<k}G(x_j,x_k)-
            \ell(\sigma_{x_1}\sigma_{x_2}\sigma_{x_3}).
$$
若两站 $v,w$ 相距 $d\ge1$，移动其中一站不超过 $u d$，$u<1/32$，则二点变化至多 $C u^\gamma G(v,w)$。这是[单点奇块 (3)][odd]取盒心为原站，单标磁荷等于一；全尺度泡界使好尺度数给出正幂。零位移时直接取零，非零位移则内半径至少一。以下各处可取同一较小的 $\gamma>0$。

取 $a=\gamma/[2(\gamma+2\beta)]$。$\delta$ 大于固定小常数时由[全几何核上盖](../growth.md)即可，以下缩小该门槛。

* 若最短边至多 $\delta^aD$，用相同的近对标号同时处理 $x,x'$，两组该边均至多 $3\delta^aD$，另两边均可比 $D$。由[偶块估计 (1)][odd]对近对和第三站、远站应用，再除以远端二点送远，$\rho$ 与两条长边二点之和只差 $O(\delta^{a\gamma}g(D)^2)$。近对重合时误差恰为零。两条长边各用单点奇块估计即得 (1)。
* 若每条边均大于 $\delta^aD$，逐次移动一标，沿途点距仍至少 $\delta^a D/2$。每次移动时以该标为内块，另两标和无穷远站为外块，用[奇块 (3)][odd]。先取有限远站足够远再送远，三个自旋乘积的 $\ell$ 变化至多 $C\delta^{\gamma(1-a)}$ 乘移动前的 $\ell$。后者由 Wick 上盖至多 $C\delta^{-2\beta a}g(D)^2$。各二点变化也有相同上盖。总误差至多 $C\delta^{\gamma/2}g(D)^2$。

取 $\xi=\min(a\gamma,\gamma/2)$ 即得 (1)。

## 停胞内的变化

在[外势记号](exterior.md)下，给定 $1$-Lipschitz 半径 $r_i\ge L$，令
$$
  \chi(i,y,z)=\mathbf1_{\{2\operatorname{diam}(i,y,z)\ge\max(r_i,r_y,r_z)\}},
  \qquad
  R_i^\chi=\tfrac12\sum_{y,z}\chi(i,y,z)\rho(i,y,z)\mu_h(y)\mu_h(z).
$$
若 $|i-i'|_\infty\le r_i/10$，写 $e_i=\sup_{s\ge r_i}g(s)Q(h\mathbf1_{B_s(i)})$，则
$$
                     |R_i^\chi-R_{i'}^\chi|\le C e_i^2 .            \tag{2}
$$
直径至多 $4r_i$ 的非零项，两组各自直径均在计入时至少是 $r_i$ 的固定倍，且 $y,z\in B_{4r_i}(i)$。按[磁荷分配 (1)](../cosine/packet.md)，$\mu_h$ 在该球的质量至多为局部荷，故总和至多 $Ce_i^2$。原直径超过 $4r_i$ 时，由半径的 Lipschitz 界两边截断均为一。第 $j$ 组直径介于 $2^jr_i$ 与 $2^{j+1}r_i$ 的变化由 (1) 至多 $C 2^{-j\xi} e_i^2$，求和即得。这里用到了每层的局部荷上界，未要求先令外势趋零。

[bubble]: ../../20261211-tangent-uniqueness/higher/bootstrap.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[odd]: ../../20261211-tangent-uniqueness/higher/odd-projection.md
