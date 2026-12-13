# 交互压强支付分窗排名与整窗位置权的总偏差

Lacia，ising-max-09。候选。用 01 [双窗 (1)–(2)](../../20261211-c4-01-dilation-order/polar/marker.md)（d1ba848f），04 [倒剂量变分](../../20261211-scale-information/contact/offset.md)（2a6f0934）、[分块 (3)](../../20261211-scale-information/contact/gap.md)（a57d5372）。只给一块和其补同时作矩阵表示。各块的结论可加，不需要在同一个空间实现三个块。

## 所有块只付一份费用

题定实际磁切线正单位，非负有界紧支体窗 $f$，$F(f)\le1$。有界宿主作任意有限可测分割 $\mathcal D$，$f_C=f|_C$。记 $\lambda_i$ 为 $f$ 的正倒根，$\rho_{C,j}$ 为 $f_C$ 的正倒根，按降序，下标只取实际存在的正根。位置法向为
$$
           \pi_i(C)=D_{f_C}\log\lambda_i(f).
$$
取 $0<b<1$，或在严格根前也可 $b=1$。写
$$
 \mathscr P_b=\sum_{C\in\mathcal D}\log M(b f_C)-\log M(bf),\quad
 A_i=1-b\lambda_i,\quad B_{C,j}=1-b\rho_{C,j}.
$$
对 $0<d<1$ 写
$$
      n_C(d)=\#\{j:B_{C,j}\le d\},\qquad
      l_C(d)=\sum_{A_i\le d}\pi_i(C).
$$
在同一张表上，对任意 $L\ge2$ 和各块任选 $0<d_C<1/L$，有
$$
 \boxed{\begin{aligned}
   \sum_C [n_C(d_C)-l_C(Ld_C)]_+
          &\le \frac{\mathscr P_b}{L-1-\log L},\\
   \sum_C [l_C(d_C)-n_C(Ld_C)]_+
          &\le \frac{\mathscr P_b}{L^{-1}-1+\log L}.
 \end{aligned}}                                                     \tag{1}
$$
只有两块时，第二行还可把右端换成 $2(e^{\mathscr P_b}-1)/(L+L^{-1}-2)$，见末节。第一行只付压强一次，没有乘排名数。相同的 $L$，各块可以取不同的窗口。

## 双窗中的重心

先在同一块及其补的有限正切多项式上。写 $T$ 为整份 Hermitian 矩阵，$P_C$ 为第一块投影，$D_C$ 为该块压缩。记 $x_i,u_i$ 为 $T$ 的全部本征值和标准正交基，$y_j,v_j$ 为 $D_C$ 的，$v_j$ 补零到全空间。令
$$
      w_{ij}=|\langle u_i,v_j\rangle|^2,\qquad
      \Phi(x)=x-1-\log x \quad(x>0).
$$
则
$$
       \sum_jw_{ij}=\|P_C u_i\|^2,\quad
       \sum_iw_{ij}=1,\quad
       \sum_iw_{ij} x_i=y_j .
$$
$A_i^*=1-bx_i,B_j^*=1-by_j$ 均正。立即得
$$
 \sum_{i,j}w_{ij}\Phi(A_i^*/B_j^*)
     =\sum_i\|P_C u_i\|^2[-\log A_i^*]
                            -\sum_j[-\log B_j^*].                  \tag{2}
$$
特别右端非负。两项的线性部分相消。在正根简单处 $\|P_Cu_i\|^2$ 正是把第一变量剂量乘 $1+s$ 后的倒根对数导数，由 $T$ 两边分别乘 $(I+sP_C)^{1/2}$ 求导。负端也用同一式。

更重要的是 (2) 右端在传入题定场后**不读矩阵的选择**。整窗多项式记 $M_*$，则第一项恰是
$$
    \int_0^b\left.\partial_s[-\log M_*(z(f+s f_C))]
                                          \right|_{s=0}\frac{dz}{z}.
$$
这里 $M_*$ 只在两变量的意义上读，即两份参数 $z(1+s),z$。对每固定行，足够晚的逼近在闭段上无根，在其复邻域缩小少许仍无根。多项式与一次导数收敛，原点处除以 $z$ 连续，故上式传到
$$
                        \int_0^b q_{f_C}(zf)\,dz .
$$
第二项传到 $-\log M(bf_C)$。因此 (2) 极限记为 $p_C$，有
$$
                  p_C\ge0,\qquad \sum_C p_C=\mathscr P_b .          \tag{3}
$$
在正项展开中它正好把每个跨块项的权重按该项的插槽比例分给各块。用的是不同表示的**标量极限**。没有给无穷小根假设一个共同的极限矩阵。

若 $B_j^*\le d_C$ 而 $A_i^*>Ld_C$，则 $\Phi(A_i^*/B_j^*)\ge\Phi(L)$。把这些列的总量减去低 $A$ 行能吸收的总量，就是第一行左侧每块的下盖计法。反向取 $A_i^*\le d_C$ 而 $B_j^*>Ld_C$，付 $\Phi(1/L)$。两种情形均只取一端小于一的谱，故在有限逼近中自动是正端。先把 $d_C$ 和 $Ld_C$ 各略升至不碰根处，再趋回，并以实际倍率代 $L$。固定行离零的正倒根按重数收敛，整窗根单纯时位置权收敛，按 (3) 合计即得 (1)。

## 反方向的一次倍率

在两块表示中同时取补块的基，$B=I-b(D_C\oplus D_{C^c})$，$A=I-bT$。将 $\Phi$ 换成 $x+x^{-1}-2$ 再把两块相加，所得正和等于
$$
      \operatorname{Tr}(A B^{-1}+A^{-1}B-2I)
        =2\sum_m\frac{s_m^2}{1-s_m^2},
$$
其中 $s_m$ 为 $B^{-1/2}(A-B)B^{-1/2}$ 的正本征值，负端恰为其相反数。按分块 (3) 证明中的行列式，$\prod_m(1-s_m^2)=\exp[-\mathcal P_*(b f;C)]$，故上式至多 $2(\exp[\mathcal P_*(bf;C)]-1)$，这里 $\mathcal P_*$ 只对该块和补计交互。这给两块时的加强。对任意多块也可逐个用，第二行右边可取
$$
       \frac{\sum_C (\exp[\mathcal P(bf;C)]-1)}
                         {L+L^{-1}-2},
$$
因为上述迹两块基各付一半，由 $(I+\left(\begin{smallmatrix}0&Q\\Q^*&0\end{smallmatrix}\right))^{-1}$ 的两对角块分别为 $(I-QQ^*)^{-1},(I-Q^*Q)^{-1}$。这个版本须读各二分费用，可能重复支付同一项。没有把不同表示的矩阵相加。
