# 正源的反复微观替换使所有固定排名倒根的平方平移

本端 ising-c4-09。用 t13w [短距阵列 (5)](../20261211-scale-rigidity/zero/ultraviolet.md)和[实轴复合 (4)](../20261211-scale-rigidity/capacity/envelope.md)、t13v [小胞替换 (4)–(7)](../20261211-ising-kac-fold/extremal/capacity.md)、01 端[有号传递 (6)–(8)](../20261211-c4-01-dilation-order/rank/transfer.md)和本端[变分 (2)](polar/variation.md)所列的同题候选前提。不要求二点先是纯幂。本页处理每个固定 $p$ 次倒根和都可能无界的窗族。没有证明这些窗实现了全排名的最坏比。

## 结论

$X,Y$ 为两条实际切线的正倍数，沿同一列 $r\downarrow0$ 以 $c_r=\sqrt{K_X(r)}$ 归一，有
$$
        X(r\,\cdot)/c_r\Longrightarrow U,\qquad
        Y(r\,\cdot)/c_r\Longrightarrow V
$$
且两极限均非零。固定非负光滑紧支概率窗 $p$，令
$$
   Q_W(s p)=s-A_W s^3+B_W s^5+O(s^7),\quad W=U,V .
$$
$A_W>0$ 由[三标荷 (2)](limit.md)及所引三点能量比较。令 $g$ 为另一枚非零非负光滑紧支窗，$L>0$。存在一列共同的非负光滑紧支窗 $g_n$，质量等于 $|g|$，支撑在 $\operatorname{supp}g$ 的趋零邻域内，弱收敛为测度 $g\,dx$。对 $(Z,W)=(X,U),(Y,V)$ 同时有
$$
 \boxed{\begin{aligned}
       Q_Z(s g_n)&\longrightarrow
             Q_Z\left(\frac{s\,g}{\sqrt{1+2 A_W Ls^2}}\right)
                                       &&(s\ge0),\\
       \lambda_{j,Z}(g_n)^2&\longrightarrow
                      \lambda_{j,Z}(g)^2+2 A_W L
                                       &&(j=1,2,\ldots).
 \end{aligned}}                                                     \tag{1}
$$
$\lambda_j$ 为按从大到小排列的正根倒数。实轴公式在每段正紧区间连同对数参数的任意有限阶导数成立。对与 $\operatorname{supp}g$ 有正距的固定非负光滑概率探针 $f$，第一式的 $Q_Z$ 可换成 $b_Z(\cdot)[f]$ 或 $m_Z(\cdot)[f]$，保持同一列。若 $p$ 在有限枚分离同尺寸立方内严格正、外为零，则同一列还可使
$$
     \lim_n Q_Z(+\infty\,g_n)
                    =Q_Z\left(g/\sqrt{2 A_W L}\right).              \tag{2}
$$
这里 $Q_Z(+\infty\,w)=\lim_{s\to\infty}Q_Z(s w)$，每个 $n$ 内先送场强。

特别地，对所有 $0<d<\infty$，
$$
   \lim_n\frac{\sum_{j\ge1}\lambda_{j,Z}(g_n)^d}
                        {\lambda_{1,Z}(g_n)^d}=\infty, \qquad
   \lim_{j\to\infty}\lim_n
      \frac{\lambda_{j,X}(g_n)}{\lambda_{j,Y}(g_n)}
                 =\sqrt{\frac{A_U}{A_V}}.                          \tag{3}
$$
第一式允许分子本来就是无穷。第二式也可同时令 $n,j$ 趋无窮，只要 $j$ 相对于所选列趋得充分慢。特别是，若全排名最坏比恰等于某列共同短距极限和模板上的三次损失比平方根的上确界，此类逃逸确实可以达成。只排除有界方差或任意固定阶倒根和有界的极值列，都不会自动排除这种情况。

## 一次替换

对一枚给定的当前窗 $h$ 和 $\eta>0$，按[变分稿的保质量替换](polar/variation.md#保留总质量的小胞代换)取
$$
      h_r(x)=\frac{\eta}{c_r}\sum_{l=1}^{N_r}r^{-3}
                     p((x-x_l)/r),\qquad
      \frac{\eta}{c_r}\sum_l\delta_{x_l}\Longrightarrow h(x)\,dx .
$$
可将总质量误差用共同的趋一因子改正。中心距离至少为 $c_{h,\eta}c_r^{-1/3}$，均在原支撑的趋零邻域内。替换后实源 $s h_r$ 的效果趋于 $q_{W,\eta}(s)h$，其中
$$
       q_{W,\eta}(s)=\eta^{-1}Q_W(\eta s p).
$$
对分离探针，变分稿同时给两种读数。无穷强度时，每一份 $p$ 的支撑可先由略内缩和原立方夹住。按[固定硬钉连续](../20261211-ising-kac-fold/extremal/capacity.md)和[移动面 (4)](../20261211-tangent-uniqueness/box/fixed.md)得到收缩后每枚硬钉的有效磁荷乘 $c_r$ 趋于 $Q_W(+\infty\,p)$。再用小胞替换 (4)–(5)，比较外界面和同中心小软源，得到 $s=\infty$ 时同一结论。这里只须对总磁荷作比较。实轴正紧区间的导数由[变分稿的完全单调性](polar/variation.md#近极值的两个导数)给出。具体地，$b$ 及 $Q/\sqrt t,m/\sqrt t$ 在输入为 $\sqrt t\,h$ 时都是完全单调函数，在正紧区间上取值有共同上盖，任意固定阶导数亦有。故逐点收敛给任意固定阶的局部一致收敛。

虚源方面令
$$
     j_{W,\eta}(s)=\eta^{-1}J_W(\eta s p),\qquad
      0\le s<1/(\eta\lambda_{1,W}(p)),
$$
$J_W$ 为远端正弦磁荷除以特征函数。它从零严格递增至无穷，由[有号相位 (1)–(5)](../20261211-scale-rigidity/zero/phase.md)。设 $y_{j,Z}=1/\lambda_{j,Z}$。则
$$
       y_{j,Z}(h_r)\longrightarrow
                            j_{W,\eta}^{-1}\big(y_{j,Z}(h)\big)      \tag{4}
$$
对每个固定 $j$ 成立。事实上取一个右端略超过右边目标值、仍在小窗首根以前且像点尚未到下一宏观根的闭区间。其复邻域内，各小窗配分均不为零，阵列整配分除以小窗配分的积后趋于 $M_Z(j_{W,\eta}(s)h)$。实根性、严格穿越和局部一致收敛即可。此处不必在小窗自身的首根之后数根。

## 反复代换

固定正整数 $N$ 和 $\eta=\sqrt{L/N}$，对当前窗从 $g$ 开始共做 $N$ 次代换。每次均用宏观的同一对 $X,Y$ 取任意短距，微观对总可取同一 $U,V$。**不要求** $U,V$ 自身有共同回返。先把最细一次送到极限，再依次向外，得到
$$
         s\longmapsto q_{W,\eta}^{\circ N}(s),\qquad
         y\longmapsto (j_{W,\eta}^{-1})^{\circ N}(y)
$$
分别作用于实剂量与各现有正根。实输入为无穷时，第一次复合后变成有限正数。每层在前层几何固定后再选，故即使支撑很细，下一层仍可取极小。不要求多重极限有统一收敛速度。

在有界正区间及零点附近，这两个单步映射均为
$$
                x\mapsto x-A_W \eta^2 x^3+O(\eta^4).
$$
因此在正紧区间上一致，平方倒数的换元可直接写为
$$
          x_{\rm new}^{-2}=x^{-2}+2 A_W\eta^2+O(\eta^4).
$$
余项在 $0<x\le B$ 上也一致，因为五次项为 $O_B(\eta^4 x^5)$。两映射都保正且不增大输入。求和并送 $N\to\infty$，得 (1)。也可读为方程 $\dot x=-A_W x^3$ 在时间 $L$ 的解。

实轴从无穷开始时改写为 $\eta q_{W,\eta}^{\circ N}(+\infty)=z_N$，其中 $z_1=Q_W(+\infty\,p)$ 且 $z_{m+1}=Q_W(z_m p)$。因三次损失严格、实轴磁荷凹且导数至多一，$z_m$ 单调下降到零。故 $z_{m+1}^{-2}-z_m^{-2}\to2A_W$，得到 (2)。每个 $N$ 只须有限枚实输入和有限多个排名，误差可任意小。同步加密实轴取值、增加排名、控制质量和支撑并对角取列，得到所称真实窗。分离探针可先按正距和支撑分成可数类，每类取非负概率窗的可数 $L^1$ 稠密表，再由 $b\le1$ 及分离探针处的磁化一致上界延拓。由各有限排名的共同正下盖和 $\lambda_j(g)\to0$，得 (3)。

## 一个次项

同样的替换允许对固定 $N$ 先取 $\eta=1$。记 $q(s)=Q_W(s p)$，$j(s)=J_W(s p)$，$A=A_W,\ B=B_W$。对固定 $y>0$ 有
$$
 \begin{aligned}
        (q^{\circ N}(\infty))^{-2}
            &=2A N+\frac{3A^2-2B}{2A}\log N+O(1),\\
        ((j^{-1})^{\circ N}(y))^{-2}
            &=2A N-\frac{3A^2-2B}{2A}\log N+O_y(1).
 \end{aligned}                                                      \tag{5}
$$
第一行有限正初值也可。后一行的逆函数始终取首根前一支。五次逆展开为 $j^{-1}(x)=x-Ax^3+(3A^2-B)x^5+O(x^7)$。换为 $z=x^{-2}$，每步为 $z\mapsto z+2A\pm(3A^2-2B)/z+O(z^{-2})$。两列都趋无穷，先得 $z_n\sim2An$，再得 $z_n=2An+O(\log n)$，代回求和即得 (5)。两列的对数次项符号相反。

## 对变分值的直接限制

沿用[变分稿](polar/variation.md)的 $M_t$，将质量代价系数 $\delta$ 额外标成 $M_t(\delta)$。令 $c=A_V/A_U$。对 $0<a<b<1/\sqrt c$，
$$
 \boxed{\qquad M_a(\delta)\ \ge\
   M_b\left(\delta\sqrt{\frac{1-c a^2}{1-c b^2}}\right).\qquad}     \tag{6}
$$
取 $2A_U L=(b^2-a^2)/(1-c b^2)$，把任一测试 $g$ 先乘 $\sqrt{1+2A_V L}$，再用 (1) 近似。$X$ 表实剂量 $1/a$ 的有效倍数为 $1/\sqrt{a^2+2A_U L}$，$Y$ 表实剂量一的有效倍数为 $1/\sqrt{1+2A_V L}$。支撑可留在给定开集，质量正好付所示因子。于是取上确界即得。可先固定 $a,b$ 后在全部共同短距极限和全部概率模板中取 $c$ 的下确界。也可送 $a\downarrow0$ 得到 $M_{0+}$ 的对应下界。

单独用 (1) 还说明一个障碍。即使 $g_n$ 的质量固定、支撑统一有界、硬端总荷有共同正下盖，实剂量 $s\to\infty$ 的磁荷差也未必比 $s^{-2}$ 大一个无界因子。确实先送 $n$ 再送 $s$，其差为
$$
 \frac{DQ_Z(g/\sqrt{2 A_W L})[g]}{2(2 A_W L)^{3/2}}s^{-2}
       +O(s^{-4}).
$$
系数严格正。可沿双对角列实现。这只排除了不含近极值条件的一致下界，未判断 (6) 在真实近极值列上是否有严格改进。
