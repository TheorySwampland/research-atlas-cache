# 保持相对横坐标的权重变化

沿用[全自旋展开 (1)–(2)](expansion.md)的同一物理切线及候选输入，另用 02 [内部质量型 (1)][form]和[任意横窗 (1)][profile]、07 [自旋约定 (2)][spin]、[内部自旋的双对易子 (1)][internal]、[乘子递推 (1)][product]在 t16w [奇空间的图核说明][odd]和[移槽 (1)–(3)][move]中的版本，及 10 [一次转动 (4)][rotation]的单磁预解波取值。这里保留同一增广网和所需的共同测试图稠密性。

## 一个交换子差

令 $D=(1+M^2)^{1/2}$，$H=M^2$，$\mathcal J=MS$。此处静止自旋的号与 07 的 $\mathcal J=bN+kB-aG$ 一致。确实普通动量 $p=(p^0,p^1,k)$，$a=(p^0+p^1)/\sqrt2,\ b=(p^0-p^1)/\sqrt2$ 时，$N,G$ 的轨道部分为 $i(k\partial_b+a\partial_k),\, ib\partial_k$，故 $(N-G)/\sqrt2$ 对壳动量的主动作用为 $\dot p^1=-k,\ \dot k=p^1$。静止处内部部分为 $\mathcal J/M$，即[反向稿标架](reverse.md#标架)的号。下文不再用 $N$ 表示生成元。

记 $G_f=\mu(f)$。取 $g\in C_c^\infty(\mathbb R)$ 实且 $\int g=0$，置
$$
         T_g(x)=xg(x)-2\int_{-\infty}^x g(s)ds,\qquad
          L_g=[\mathcal J,G_g]-\tfrac12[H,G_{T_g}] .
$$
于是 $T_g$ 紧支，$T_g'=xg'-g,\ T_g''=xg''$。$L_g$ 在下文只用于指明的向量和型。对 $U_y=I[(m^2+y^2)^{-1}]$，$y$ 留在任一正紧段，有
$$
     \boxed{\quad
        \|D^{-r}L_g\,\partial_y^k U_y\|\le C_{r,k,g},
       \qquad \beta-\tfrac12<r<1,\qquad k=0,1,2,\ldots .
           \quad}                                                   \tag{1}
$$
这是关于物理质量的负图阶，因 $\beta<3/4$，可以取 $r<1/4$。两个交换子单独没有从此得到同一上盖。

确实 $[H,G_{T_g}]U_y=(H+y^2)(G_{T_g}-T_g(0))U_y$ 在质量型反对偶中成立。用 $(H+y^2)U_y=I1$，$G_{T_g}I1=T_g(0) I1$。后一式可用[磁端点源 (4)](ims.md)的支撑在 $\Lambda\le1/n$ 的近似，$|G_{T_g}-T_g(0)|\le C\Lambda^2$ 由质心零给出，磁波普通范数只按 $n^{\beta-1/2}$ 的上盖增长。$\mathcal J U_y=0$。因此在 $L\le M\le2L$ 上由[全自旋展开 (2)](expansion.md)，
$$
 \begin{aligned}
       L_g U_y
           &=\mathcal J B_g(y)-\tfrac12 H B_{T_g}(y)
                     -\tfrac{y^2}2 (G_{T_g}-T_g(0)) U_y .
 \end{aligned}                                                       \tag{2}
$$
这里 $\mathcal J g''(2S/M)/2=H T_g''(2S/M)/4$，消去了没有高阶图上盖的 $\Lambda^2 U_y$。对每个固定阶 $y$ 导数，(2) 在此质量段的二次范数至多 $C_\epsilon L^{\beta-1/2+\epsilon}$。低端 $M\le2$ 用 02 任意横窗估计的 $D^{-r_0}\mathcal J$，其中任取 $1/3<r_0<1$，不除以 $M$。按二幂求和得 (1)。式 (2) 先在有限自旋、正质量紧段求出，再用全自旋展开撤截断，未用这两项相减前有普通算子域。

## 作为权重导数

将位置概率的联合谱写为 $p$，$G_f=p(f)$。对任一光滑实柱函数 $F$，以下按一阶链式定义 $\mathcal R_g F$，
$$
 \boxed{\qquad
     \mathcal R_g G_f=p(f)p(g')-p(fg')+p(f')p(xg') .
        \qquad}                                                     \tag{3}
$$
剖面 $f$ 取光滑实紧支。这个导数先令每个位置的权重乘 $e^{-t g'(x)}$，再用总质量归一，最后减去新的质心。对 $t=0$ 求导正得 (3)。同一份样本中任意两点的距离在此变化下不动。

以 $d\pi_y(p)$ 记 $U_y$ 给出的未归一位置谱，$F_0=F(\delta_0)$。有
$$
   \boxed{\qquad
        \int\mathcal R_g F\,d\pi_y
                        = 2\Re\langle F U_y,L_g U_y\rangle .
         \qquad}                                                    \tag{4}
$$
理由是 $[G_f,L_g]=\mathcal R_g G_f$。自旋项的[双对易子][internal]为 $p(xf'g'-(fg)')+p(f')p(g)+p(g')p(f)$。质量项扣掉 $p(f'(xg'-g))-p(f')p(xg'-g)$，正得 (3)。对 $F$ 按[乘法稿][product]递推，作用在预解波上用 t16w 的奇空间移槽与 02 的任意横窗条件。具体地 $U_y,G_f U_y,G_g U_y$ 都在 $\operatorname{Dom}D\cap\operatorname{Dom}(D^{-1}\mathcal J)$，递推只在该图与质量图反对偶中使用。质量项按 (1) 的点源和通常乘法型即可。两个内层交换子均斜 Hermitian，给出 (4)。

设 $F=\Psi(p(f_1),\ldots,p(f_n))$，$d_F=\sum_i\Psi_i f_i'$。对于 $\beta-1/2<r<1$，
$$
 \boxed{\begin{aligned}
   \left|\int\mathcal R_g F\,d\pi_y\right|
      \le C_{r,g}\|F\|_{L^2(\pi_y)}^{1-r}
       \left(|F_0|^2+
                \int [F^2+p(d_F^2)-p(d_F)^2]\,d\pi_y\right)^{r/2}.
       \end{aligned}}                                               \tag{5}
$$
按质量双对易子，$\|(H+y^2)^{1/2}F U_y\|^2$ 正好为
$|F_0|^2\langle I1,U_y\rangle+\int[p(d_F^2)-p(d_F)^2]\,d\pi_y$。
点源项与 (1) 同理，有限光滑柱函数与其零端值之差为 $O(\Lambda^2)$。用谱 Hölder 插值和 (1) 即得 (5)。常数不需要 $F$ 的更高阶导数。

(5) 控制的是这份含磁波的单次谱积分，未证明联合谱在任意有限重标下等价，也未证明真实长度约化单磁空间。

[form]: ../../20261211-ising-c4-02-entropy/review/internal.md
[profile]: ../../20261211-ising-c4-02-entropy/pencil/profile.md
[spin]: ../../20261211-ising-c4-07-radial-comparison/commutator/spin.md
[internal]: ../../20261211-ising-c4-07-radial-comparison/commutator/internal.md
[product]: ../../20261211-ising-c4-07-radial-comparison/commutator/power.md
[odd]: ../../20261211-conformal-locality/midpoint/direction.md#转动的支撑性质
[move]: ../../20261211-conformal-locality/marginal/rotation.md#乘子波的自旋图
[rotation]: ../../20261211-ising-c4-10-replica-coupling/orbit/rotation.md#如何在极限以前移槽
