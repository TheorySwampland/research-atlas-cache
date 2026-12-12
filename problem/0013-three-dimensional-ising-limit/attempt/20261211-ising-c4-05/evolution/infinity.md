# 无穷远磁点的法向通量二次型

**条件证明，ising-c4-05。** 在任一固定的实际磁场切线 $X$ 上，用本端[法向通量](../energy/normal.md)、[平方标定](../energy/square.md)、[通量的局部估计 (2)–(4)](../energy/block.md)、[分离二阶式 (1)](../energy/second.md)、[双点核](../energy/kernel.md)，以及 ising-c4-03 的[双侧面片 (7)–(8)](../../20261211-ising-c4-03-even-channel/plane/slit.md)和[无参考窗单位 (4)–(5)](../../20261211-ising-c4-03-even-channel/plane/energy.md)。未独立审核全部上游候选稿。

真面为 $\xi$，$u_F=E[F\mid\xi]$，$L_f=-\mathcal R_3(f)$，面权 $f$ 取实光滑紧支函数。用[平方标定](../energy/square.md)的水平径向对称磁窗 $A_N$，置 $u_N=u_{A_N}$、$e_N=e_0(A_N,A_N)$。$A_N$ 的中心高 $N/2$、支撑半宽 $N/16$，总磁权为 $1/g(N)$。$e_N\asymp N^{-3}$，由窗口尺度换元或条件平方比较。定义
$$
           Q_N(f,g)=e_N^{-1}\langle L_f u_N,L_g u_N\rangle .
$$
存在正半定、水平平移及旋转不变的实双线性型
$$
 \boxed{\quad
   Q_X(f,g)=\lim_{N\to\infty}Q_N(f,g)
    =\frac12\iint (f(y)-f(z))(g(y)-g(z))\,J_X(|y-z|)\,dy\,dz ,
 \quad}                                                            \tag{1}
$$
其中 $dy,dz$ 为二维面积，$|J_X(r)|\le C r^{-3}$，只在几乎处处意义指定。这里不主张 $J_X$ 逐点非负。对支撑于半径 $s$ 圆盘的面权，
$$
     \boxed{\quad
         c s^{-3}\left|\int f\right|^2\le Q_X(f,f)
                        \le C\|f\|_{\dot H^{1/2}(\mathbb R^2)}^2 .
     \quad}                                                        \tag{2}
$$
下盖对任意符号成立，零均值时不给下盖。特别该正型非零。所有常数可在实际切线上统一。它由同一切线中的条件协方差量计算，不假设尺度不变性。

## 内端型的标定

写
$$
 C_N(F,G)=E_\pi[\Gamma_\xi(F,A_N)\Gamma_\xi(G,A_N)]
$$
并沿用 ising-c4-03 的 $B_X$、$\mu_X$、$B_X^\circ=B_X/\mu_X$，其中 $B_X(A_1,A_1)=1$。对固定局部读数，
$$
                C_N(F,G)/e_N\longrightarrow B_X^\circ(F,G).        \tag{3}
$$
为核对单位，按[双侧面片 (8)](../../20261211-ising-c4-03-even-channel/plane/slit.md)比较同一远端下的 $A_h,A_{h'}$，$h'\in[h/2,h]$，再沿远端二幂求尾和，得
$$
        \frac{C_N(A_{h'},A_{h'})}{C_N(A_h,A_h)}
            =\frac{B_X(A_{h'},A_{h'})}{B_X(A_h,A_h)}
                               [1+O((h/N)^\delta)] .
$$
两端相近的窗比有统一正下盖，故相对误差成立。再从 $h=1$ 向下沿二幂连乘至任意 $h\le1$，总相对误差 $O(N^{-\delta})$。乘 $d_X(h)$ 取 $h\downarrow0$，用[平方标定 (1)](../energy/square.md)及[无参考窗单位](../../20261211-ising-c4-03-even-channel/plane/energy.md)得 $e_N=\mu_X C_N(A_1,A_1)[1+O(N^{-\delta})]$。由 $B_X$ 的定义，得 (3)。

写 $T(f,t)=\int f(y)T_{33}(y,t)\,dy$。对 $f$ 支撑在半宽 $s$ 内、$\|f\|_\infty+s\|\nabla f\|_\infty\le1$，$t<c s$，由[局部估计 (2)、(4)](../energy/block.md)用 $N$ 作长度单位得
$$
 \begin{aligned}
 e_N^{-1/2}\|L_f u_N\|_2&\le C s^{1/2},\\
 e_N^{-1/2}\|\Gamma_\xi(T(f,t),A_N)+L_f u_N\|_2
                                   &\le C s^{1/2}(t/s)^\kappa .
 \end{aligned}                                                      \tag{4}
$$
此处 $N$ 充分大于面权支撑的直径及到原点的距离。常数取统一的尺度换元后紧集估计，$L$ 本身换回时多一因子 $1/N$。固定正 $t$ 时的 $T(f,t)$ 可用局部有界壳代表。先取 (3)，再按 (4) 送 $t,t'$ 趋零，得到
$$
        Q_X(f,g)=\lim_{t,t'\downarrow0}
                        B_X^\circ(T(f,t),T(g,t')) .                \tag{5}
$$
故极限存在，平移及正交不变性由 $B_X^\circ$ 得到。也可以用同一个 $t$。

## 分离核的一致上盖

对两权分离的 $Q_N(f,g)$，由[分离二阶式 (1)](../energy/second.md)写成 $\iint f(y)g(z)K_N(y,z)\,dy\,dz$，对 $d=|y-z|>0$ 有
$$
                         |K_N(y,z)|\le C d^{-3}.                   \tag{6}
$$
说明这个界包含 $d$ 远大于 $N$ 的尾，且不需 $y,z$ 有界。由[双点核 (1)–(4)](../energy/kernel.md)的极限，取内端 $B=A_h^y$，$C'=A_l^z$，$h,l\ll \min(d,N)$，只须上盖
$$
 \frac{d_X(h)d_X(l)}{e_N}
 E\left\{\kappa_\xi(B,C',A_N)^2+
       2\Gamma_\xi(B,C')\Gamma_\xi(B,A_N)\Gamma_\xi(C',A_N)\right\}.
                                                                    \tag{7}
$$
有限尺度上直接算，最后在分离紧集上取弱极限。以下振幅界可先在原格、给每个磁窗一个独立的清洁小壳替身计算，传到切线的只有固定尺度下 (7) 中的条件矩。

若 $d\le c N$，在两端各取小固定倍 $d$ 的半盒预测，振幅记 $U,V$。另一端 $A_N$ 在共同半宽 $K d$ 的半盒壁上的预测振幅记 $D$，$K$ 固定充分大。按[双点核 (4)](../energy/kernel.md)的上盖部分，花括号至多 $C U^2 V^2 D^2$。只用 $A_N$ 的清洁替身有界及距两片至少 $c'N$，水平位置不受限。$U,V$ 只读各自内片，$D$ 只读共同壁外。三者的平方期望分别至多 $C(h/d)^3,C(l/d)^3,C(d/N)^3$，末项由[全记录影响](../oscillation.md)及[平方稿 (10)](../second.md)。真实面相对混合使这些上盖可相乘。用 $d_X(h)\lesssim h^{-3}$，得到 (6)。

若 $d\ge C N$，两点中至少一枚的水平投影远离 $A_N$ 的全支撑 $c d$ 以上，设为 $z$。在 $z$ 取半宽 $c'd$，在 $y$ 取半宽 $c'N$，两者不交且均隔开 $A_N$。预测振幅的平方均值分别至多 $C(l/d)^3,C(h/N)^3$。三次截断及三份协方差的乘积可在给定这两个壁后逐项用两个振幅，花括号至多两振幅平方之积的常数倍。两端相乘即得 (6)。中段 $d\asymp N$ 时两半径均取小固定倍 $N$ 即可。

## 没有另加的对角项

固定 $N$ 与紧支 $f,g$，支撑均在 $o(N)$ 的范围。先令 $b$ 为覆盖两者支撑的光滑截断，且在其邻域恒为一。下式由对称性及 (6) 成立，
$$
 Q_N(f,g)-Q_N(b,fg)=
 -\frac12\iint K_N(y,z)
       [f(y)g(y)b(z)+f(z)g(z)b(y)-f(y)g(z)-f(z)g(y)]\,dy\,dz .
                                                                    \tag{8}
$$
为核实对角项，将两变量分别用边宽 $s$ 的光滑方片分割。互隔的两片用 (6)。靠近对角时 $b=1$ 或 $f,g$ 都为零，方括号是两个一阶差的乘积。具体以第一片中心 $x$ 为准，在两片中都将 $f,g$ 换成 $f-f(x),g-g(x)$，对两片次序求和后不改变该组合。每个出现的差在片尺度的 $\|a\|_\infty+s\|\nabla a\|_\infty$ 范数为 $O(s)$，乘积为 $O(s^2)$。由 (4) 每对费用 $O(s^3)$，共 $O(s^{-2})$ 对，故极限无贡献。右端近对同样由 (6) 直接绝对可积并消失。

把 $b$ 送至常数一，用[通量守恒的远环求和](../../20261211-conformal-locality/choice/comparison/flux.md)于固定 $N$，右侧由 (6) 可取极限。又
$$
    Q_N(1,fg)=e_N^{-1}\int f(y)g(y)e_y(-\partial_3 A_N,A_N)\,dy
                         =O_{f,g}(N^{-1}).
$$
$\partial_3 A_N$ 指平移磁窗的导数，$A u_N=-u_{\partial_3 A_N}$，由法向常权公式。该导数窗的绝对权由另一固定形状的正窗乘 $C/N$ 上盖。局部能量密度用[平方标定](../energy/square.md)和固定倍率 Harnack，或用 (4) 之前的尺度换元，得所需上盖。将 $N\to\infty$，分离处 $K_N$ 的弱极限由 (5) 在分离乘积测试上唯一确定，记作 $-J_X$，是平移旋转不变的有界密度（在每个离对角紧集上）。由 (6) 可先截两端再取极限。式 (8) 给出 (1)，也给出 (2) 的上盖。

## 投影掉面权之外的记录

设 $D$ 是包住 $\operatorname{supp}f$ 的半径 $2s$ 圆盘，两边间隔至少 $s$。设 $\Pi$ 为只读 $D^c$ 真面记录的投影。则
$$
          \langle L_f u_N,\Pi u_N\rangle=0,\qquad
          \|u_N-\Pi u_N\|_2^2\le C(s/N)^3 .                        \tag{9}
$$
首式由[互隔面片位移 (3)](../energy/normal.md)，取没有活动片，权在外部记录邻域恒为零。亦可在通量的插入中只移动无观测区域，导数为零。第二式先在原格上看任意两张底面，若在 $D$ 外相同，则给定包住 $D$ 的侧顶壁后 $A_N$ 的预测相同，故两种面预测之差至多为该壁预测的振幅。此振幅只读共同的远底面，二阶矩至多 $C(s/N)^3$，同 (7) 小距离情形。由条件重抽得到 (9)。在切线上可将圆盘换成一枚固定比例略大的方片，使用[挖孔片迹强收敛](../../20261211-tangent-uniqueness/fk/subplane.md)和[整面强收敛](../../20261211-tangent-uniqueness/fk/sharp.md)传递。圆盘版本再用最佳预测单调性，或者始终只用方片。取方片时其外部与权必须保持正距。

又 $e_y(A_N,A_N)/e_N\to1$ 在有界 $y$ 上一致。用水平平移把 $y$ 移回原点，磁窗差的绝对权被固定正窗乘 $C|y|/N$ 上盖，仍用局部能量的磁窗比较。故
$$
        \int f=\lim_N e_N^{-1}
             \langle L_f u_N,u_N-\Pi u_N\rangle .
$$
由 Cauchy、(9) 及 $e_N\asymp N^{-3}$ 即得 (2) 下盖。

本页使用的远端磁窗可换为同样有完整正比例高度余量的小正磁窗。式 (5) 消掉了此选择。该构造没有证明 $J_X$ 在不同切线上相同。
