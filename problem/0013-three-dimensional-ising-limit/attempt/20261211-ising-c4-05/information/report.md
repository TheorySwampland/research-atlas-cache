# 三份公平报告的条件交互信息

**ising-05，条件推导。** 采用[三点核 (2)–(5)](../energy/triple.md)、[条件协方差 (1)–(4)](../energy/kernel.md)与[条件能量测度 (1)、(4)–(5)](../energy/measure.md)，均限于同一实际切线。无需先取报告强度趋零。

令 $\xi$ 为真面，取三个在面上两两分离的位置 $x_i$，$A_i=A_{h_i}^{x_i}$ 为[三点稿](../energy/triple.md)的磁窗，以 $d_i=d(h_i)$ 标定。在每个磁窗外、同尺度的严格正高度清洁小壳上，先以有界预测 $A_i^*$ 代替。上确界一致有界，联合条件矩中每个插槽只出现一次时完全相等。令 $Y_i\in\{-1,1\}$ 在给出整场后独立，条件均值为
$$
        \lambda_i (A_i^*-u_{A_i}),\qquad 0<\lambda_i\le\lambda_* .
$$
$\lambda_*$ 只须小到使每份均值的绝对值至多 $1/2$。每份报告给定 $\xi$ 后公平。置
$$
   J_3= I(Y_1:Y_2\mid\xi)-I(Y_1:Y_2\mid\xi,Y_3),\qquad
   \gamma_{ij}=\Gamma_\xi(A_i,A_j),\quad
   c=\kappa_\xi(A_1,A_2,A_3).
$$
互信息用自然对数，已对 $\xi$ 平均。定义 $\int$ 三点时总用三份面面积元。

在互异点的任一紧集上，以下误差一致于三份强度及各半径相对大小，
$$
 \boxed{\begin{aligned}
 \frac{2d_i d_j}{\lambda_i^2\lambda_j^2} I(Y_i:Y_j\mid\xi)
        &=d_i d_j E\gamma_{ij}^2+o(1)\longrightarrow
                              j_X^\circ(|x_i-x_j|),\\
 \frac{2d_1d_2d_3}{\lambda_1^2\lambda_2^2\lambda_3^2}J_3
        &=d_1d_2d_3 E[2\gamma_{12}\gamma_{23}\gamma_{31}-c^2]+o(1)
                             \ \rightharpoonup\ N(x_1,x_2,x_3).
 \end{aligned}}                                                     \tag{1}
$$
第二行末箭头是对位置的弱收敛，未主张逐点收敛或 $N$ 定号。第一行取 $h_i,h_j\downarrow0$，第二行取全部半径趋零。故[位移与条件对数的配对](pair.md)中出现的 $2j_X^\circ$ 也能用两份报告定标后测出。

## 有限表与余项

取 $\varepsilon_i$ 为独立公平符号，$\chi_S=\prod_{i\in S}\varepsilon_i$。三表联合条件律相对独立公平律的密度为 $1+Z$，
$$
 Z=\sum_{i<j} a_{ij}\chi_{\{i,j\}} + b\chi_{\{1,2,3\}},\qquad
 a_{ij}=\lambda_i\lambda_j\gamma_{ij},\quad b=\lambda_1\lambda_2\lambda_3 c .
$$
记 $\mathcal D(Z)=E_\varepsilon(1+Z)\log(1+Z)$。条件交互信息是
$$
            J_3=E\left[\sum_{i<j}\mathcal D(a_{ij}\chi_{\{i,j\}})
                                  -\mathcal D(Z)\right].
$$
幂级数从二次起的系数为 $(-1)^n/(n(n-1))$。二次给 $-b^2/2$，三次给 $a_{12}a_{23}a_{31}$。

给出统一估计。取 $w_i=\Gamma_\xi(A_i,H)$，$H$ 为同一枚固定正高度正参考磁窗。在此紧集有
$$
    |\gamma_{ij}|\le C w_iw_j,\qquad |c|\le C w_1 w_2 w_3,\qquad
    w_i\le C h_i^p,\quad E\prod_{i=1}^3 w_i^2\le C\prod_i h_i^3
                                                                    \tag{2}
$$
及相同的两项版本。前两式用给定底面下的分离半盒振幅，最后的矩先在原格把各振幅换成只读各自分离小片的版本，再用相对混合与二次矩，见三点稿 (4) 及两点核稿 (4)。故半径充分小时幂级数绝对收敛。展开后，只用同一对的项恰好扣去，剩余项要有非零符号平均，每个标签都须出现正偶数次。$n\ge4$ 至少有八个插槽，提出 $\prod_i(\lambda_i w_i)^2$ 后，余下至少 $2n-6$ 个因子。用 (2) 的逐点上盖求和，再用其矩估计，归一后三阶以上余项至多 $C(\max_i h_i)^{2p}$。二表的论证相同。于是由两点核稿 (3) 与三点稿 (5) 得 (1)。

## 与一次条件能量的联系

不必缩小前两窗。设 $F,G$ 为两份固定正高度紧支有界实读数，$\gamma=\Gamma_\xi(F,G)$。只将第三枚窗缩到 $z$，$Y_1,Y_2$ 改用 $F,G$ 各自的条件中心化版本。取光滑紧支实面权 $f$，则
$$
 \boxed{\quad
 \lim_{h_3\downarrow0}
 \lim_{\lambda_1,\lambda_2\downarrow0}
      \int f(z)\frac{2d_3 J_3}{\lambda_1^2\lambda_2^2\lambda_3^2}\,d^2z
   =E\int f(z)\,[2\gamma b_F(z)b_G(z)-c_{FG}(z)^2]\,M(dz).
 \quad}                                                            \tag{3}
$$
这里 $b_F$ 是[相对梯度](../energy/rank.md)，$c_{FG}=b_{FG}-u_F b_G-u_G b_F$。对固定 $0<\lambda_3\le\lambda_*$，内层极限直接用上节幂级数。每个因子至少含有前两标签之一，而取极限时这两个标签必须各恰好出现两次。因此四阶及以上只有 $a_{13}^2 a_{23}^2$ 可留下。该项给内层极限一个额外的 $-\lambda_3^2 d_3 E[\Gamma_\xi(F,A_3)^2\Gamma_\xi(G,A_3)^2]$。由 (2) 的单点版本和 (3) 所用紧集上的 $|\Gamma_\xi(A_3,F)|\le C w_3$，此项 $O(h_3^{2p})$。把三次条件截断写为 $\Gamma_\xi(A_3,FG)-u_F\Gamma_\xi(A_3,G)-u_G\Gamma_\xi(A_3,F)$，用能量测度 (1) 和极化取极限，得 (3)。

这一步只用条件公平与条件乘积，不把可调的二值报告当作整个物理面层。与整层的接合见[移动真面](motion.md)。
