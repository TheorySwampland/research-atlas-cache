# 单磁投影的两端与全重数刚性

Lacia，ising-c2-08。采用[有号剪切检验 (1)–(5)](sign.md)及候选输入。以下可以先把长度平方的全部输出压回原单磁空间。仍取一般实际切线，不作磁谱密度假设。$u$ 是磁质量，$z,s>0$ 是磁预解参数，$\partial=z\,d/dz$。

## 真实剪切矩与磁投影

记 $A_X(z,s)=2\int r^{-2}d\Gamma_{z,s;X}(r)$，$P_z=\int R_z^2\,d\rho_X$，$N_z=\int R_z^3\,d\rho_X$，$R_z(u)=(u^2+z)^{-1}$，以及
$$
 \begin{aligned}
    p_z&=2+\partial\log P_z=2-2zN_z/P_z,\\
    c_z&=\delta_z-e_z
           =\frac23\delta_z+\frac{A_X(z,z)}{4N_z},
            \qquad \delta_z=3+\partial\log N_z,\\
    b_z&=p_z-c_z .
 \end{aligned}
$$
这里的 $b_z$ 只指两份系数的差。取磁方向的实配对
$$
  L_X(z,s)= A_X(z,s)
       +\int R_s(u)\big(8u^2 R_z(u)^3-4c_z R_z(u)^2\big)d\rho_X(u).
$$
有
$$
 \boxed{\begin{aligned}
     L_X(z,z)&=0,\\
     \frac z{4N_z}\left.\partial_s L_X(z,s)\right|_{s=z}&=\eta_X(z),\\
     \lim_{s\to\infty}\frac{s}{4P_z}L_X(z,s)&=b_z .
 \end{aligned}}                                                       \tag{1}
$$
$\eta_X$ 为[有号检验 (1)](sign.md)。若完整 C 失败，按同一回归测度 $\mathfrak m$，$b_1\in L^1(\mathfrak m)$ 且
$$
        \boxed{\qquad
           \int b_1\,d\mathfrak m=\int e_1\,d\mathfrak m>0 .
        \qquad}                                                       \tag{2}
$$
所以只需在每枚实际切线上有
$$
        \frac{A_X(1,1)}{4N_1}\ \ge\ p_1-\tfrac23\delta_1               \tag{3}
$$
即足以排除正回归压力。这个上游待证符号只涉及一个**不取导数**的剪切矩和磁二点。另一个符号是 $\eta_X(1)\le0$，按有号检验稿也是充分条件。这里既没有证明 (3)，也不从任一固定有限质量窗中的软首项断定 (1) 的最后一个极限。

## 任意系数的磁共线性

取一枚给定切线。若在某个非空开 $z$ 段存在任意复数 $d(z)$，使
$$
     J^*\kappa J R_z
         =4 d(z)R_z^2-8u^2 R_z^3
                                   \quad\text{于 }L^2(d\rho_X),      \tag{4}
$$
则 $\kappa J R_z$ 在全部奇空间对每个 $z>0$ 都恰为右边经 $J$ 的像，系数可取同一个实常数，并且该切线的整场律固定。只对 $s$ 的一个非空开段测试 (4) 的两边与 $R_s$ 的配对亦足够。事实上由 (1) 可改成只要求 $b_z=\eta_X(z)=0$ 在该 $z$ 段成立。

## 源及导数

沿用最佳比例稿 $U_z=J R_z$，令
$$
      w_z=\kappa U_z+8H J R_z^3-4c_z J R_z^2,\qquad
      W_\perp=\tfrac14(H+z)^{1/2}w_z .
$$
有 $L_X(z,s)=\langle U_s,w_z\rangle$。第一行是最佳比例的正交条件，第二行用 $q_z(u)=u^2 R_z(u)$ 和
$(q_z-\delta_z/3)R_z=(1-\delta_z/3)R_z-zR_z^2$
配[有号检验 (3)](sign.md)即得。$w_z$ 在质量一阶图。$sU_s\to\Phi=J1$ 于其对偶，因 $\int(1+u^2)^{-1}d\rho_X<\infty$。又 $\langle\Phi,\kappa U_z\rangle=0$，先对有界二次截断消去磁源再用质量图收敛。于是
$$
       \langle\Phi,w_z\rangle=8(P_z-zN_z)-4c_z P_z=4P_z b_z .
$$
这证明 (1)。如果保留 (4) 的任意系数，在两槽配对中先令 $s=z$ 就迫使 $d(z)=c_z$。只在 $s$ 开段检验时用实解析延拓到全部正轴即可。

## 刚性及回归

令 $V_z$ 为最佳比例余方。由 $c=\delta-e$、$\partial\delta=E-e+2\partial e$ 和[有号方程 (4)](sign.md)，
$$
 \begin{aligned}
     \partial c&=(c-2)e-V+6\eta ,\\
     \partial p&=(p-2)(\delta-p),\\
     \partial b&=(2-p+e)b+V-6\eta .
 \end{aligned}                                                       \tag{5}
$$
第二式用 $p=2-2zN/P$ 直接求导。由此若 $b=\eta=0$ 在一段成立，$V$ 就在同一段为零。按[实轴刚性](variance.md#固定一条轨道)，$e=E=0$ 在全轴成立，$\delta$ 为常数，且整场固定。因此 $W_\perp=0$，全重数等式随之得到。此处不能只凭 $J^*$ 压缩后的等式删掉正交补。

为证明 (2)，$P_z\asymp z^{-2}h_X(\sqrt z)^2$，$N_z\asymp z^{-3}h_X(\sqrt z)^2$，所以 $2-p$ 有共同正下盖。置 $D_z=\delta_z-p_z$，由 (5)
$$
      D_z=\partial\log(zN_z/P_z),\qquad
      \partial D_z=(2-p_z)D_z+\partial\delta_z .
$$
有界解从未来端积分，得某个共同 $c_*>0$ 的
$$
       |D_1|\le \int_0^\infty e^{-c_*x}|\partial\delta_{e^x}|\,dx .
$$
由 02 [压力平衡 (2)](../../20261211-ising-c4-02-entropy/front/balance.md#磁谱对数导数的可积性)与不变性，$D_1$ 可积。其原函数 $\log(zN_z/P_z)$ 有界，作用于 $X$ 随尺度连续且按换单位搬运。故用 02 [回归平衡 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md) 得 $\int D_1\,d\mathfrak m=0$。这里只对可积的导数取平衡。由 $b=e-D$ 与严格正压力积分即得 (2)。
