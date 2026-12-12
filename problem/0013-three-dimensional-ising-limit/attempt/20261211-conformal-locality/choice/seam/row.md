# 跨面信息在所有贴壁高度的必要质量

沿用[镜面稿](opposite.md)的 $H,\theta,X_R$ 和 $c_R$。假设 $0\le t\le\beta_c$ 是整面同一键强，可以依赖 $R$。对整数 $s\ge1$ 定义
$$
   \chi_t^{\rm opp}(s,N)
        =\sum_{|v|_\infty\le N}G_t((0,s),\theta(v,s)),
                 \qquad v\in\mathbb Z^2 .
$$
对任意固定非负非零内窗 $f$ 和 $L\ge L_0(f)$，$1\le s\le c_f R$，有
$$
 \boxed{\quad
         c_R\le C_f L^{-2\alpha}
             + C_f L^2 (s/R)^{2\kappa}
                           \frac{\chi_t^{\rm opp}(s,4 L R)}{s^2 q_s} .
        \quad}                                                      \tag{1}
$$
$\alpha>1/2$ 为全格滑动磁幂，$\kappa>0$ 为[自由半空间臂](../../surface/arm.md)的增益。特别地，若 $\liminf c_R>0$，则存在固定 $C,c>0$ 使
$$
      \chi_t^{\rm opp}(s,CR)\ge c s^2 q_s (R/s)^{2\kappa}
                       \qquad(1\le s\le c_f R) .                    \tag{2}
$$
这要求每个层次都有严格超过自由面行和的幂增长。只要单站层的截断面磁化率是 $o(R^{2\kappa})$，就有[镜面稿 (2)](opposite.md)，从而得到整个联合场的自由分离。此处只需截断量。

## 两次穿过分隔面

固定 $x,y$ 在 $f$ 的格窗内。将整图改成 $Q_{\lfloor LR\rfloor}$ 自由子图 $B$。对两点 $x,\theta y$，由 GKS、钉正外层后 GHS 及全格正臂上盖，
$$
        G_t(x,\theta y)\le G_{B,t}(x,\theta y)+C q_{LR}.
$$
具体先把外邻层接为一个点，按翻号可取全正。未截断二点的增加至多是两份全正磁化之积，因为截断协方差由撤掉外场后的自由子图二点上盖。$t\le\beta_c$ 使这两份磁化各至多 $C g_{LR}$。

在高度 $s$ 取分隔面并划分为直径 $\le\delta s$ 的方块 $W_i$，$\delta$ 充分小且固定，$s$ 很小时逐站。取格点中心 $z_i$，选择规则使这些中心在任意半径 $s$ 的盒中数目有统一上盖。令 $H_s=\{x_3\ge s\}$，记 $m^G_W$ 为图 $G$ 中给定 $W$ 全正的磁化。由[分块 Simon–Lieb (2)](../../../20261211-tangent-uniqueness/scale/boundary.md)，
$$
    G_{B,t}(x,\theta y)
             \le\sum_i m^{B\cap H_s}_{W_i}(x)\,
                                   m^{B,t}_{W_i}(\theta y).
$$
首因子至多 $Cg_R(s/R)^{1+\kappa}$。先从 $x$ 传至一枚半宽 $cR$ 的完整盒面，付 $Cg_R$，再用贴壁臂控制这张面在给出 $W_i$ 之前和之后的相对密度变化。子图可先由 GKS 补齐上方半空间。第二因子补为完整的有接缝图，再用[单盒去接线](../../../20261211-tangent-uniqueness/harnack/extension.md)，至多 $C G_t(z_i,\theta y)/g_s$。这里 $\delta$ 先取足够小，高度 $s$ 保证 $z_i$ 处完整缓冲，逐站情形直接成立。

为了避免补为无限图后再次求和，第一次在上式中只保留 $B$ 内的 $W_i$，但处理第二因子时可以只把 $B$ 增大到 $Q_{\lfloor 3LR/2\rfloor}$。该有限图已有完整的局部去接线缓冲。在此有限图对 $G(z_i,\theta y)$ 再用镜像的分块不等式，第二次的末因子才补为完整有接缝图。于是
$$
   G_{B,t}(x,\theta y)
       \le C q_R (s/R)^{2+2\kappa} q_s^{-1}
                         \sum_{i,j} G_t(z_i,\theta z_j').
$$
$z_j'$ 为另一张分隔面方块中心反射后的点，高度同为 $s$，水平坐标均在 $2 L R$ 内。

## 面积与行和

每个 $z_j'$ 在其高度的 $c s$ 小方片上可由[内点 Harnack](../../../20261211-tangent-uniqueness/harnack/extension.md)作平均，另一端相距至少 $2s-1$。这些小方片的重叠数有统一上盖。故对每个 $i$，
$$
                  \sum_j G_t(z_i,\theta z_j')
                      \le C s^{-2}\chi_t^{\rm opp}(s,4 L R).
$$
有界小 $s$ 增大常数。$i$ 的数目至多 $C(LR/s)^2$。代入前式，按 $x,y$ 的窗权积分并利用 $q_{LR}/q_R\le C L^{-2\alpha}$，得到 (1)。在正下界假设下先选 $L$ 使第一项小于下界的一半，即得 (2)。横向不平移不变时，可将行和换成所有起点同一半径的最大截断行和。

## 仍未消去的幂

若 $t=\beta_c+u$ 且 $u<0$，取[稀疏环稿](ring.md)的 $r_*$。对 $r_*\le s\ll R$，以高度 $s$ 的格站为中心，先给出完整小盒的外层，再从包住小盒的贴面盒向半径 $R$ 的外层传递。按该稿 (1)，所费至多 $C g_R(s/R)^\rho$。两端取分离缓冲后再按距离求和，减小 $\rho$ 使 $2b+2\rho<2$，得
$$
                 \chi_t^{\rm opp}(s,R)
                      \le C R^2 q_R (s/R)^{2\rho}.
$$
因此 (2) 所允许的区间仍可能非空。需要把幂增益推得更高，或独立地控制某一层的面磁化率。
