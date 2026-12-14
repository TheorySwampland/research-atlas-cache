# 非固定场的真薄窗条件互信息下界

本篇接[削角估计](notch.md)、[磁薄窗](packet.md)及[射线恢复](ray.md)，采用其逐条候选前件。仍固定三维最近邻单位耦合、精确临界、零场无限体积自由态。$X$ 是任一实际磁切线，$K_X(1)=1$，无原格纯幂振幅前提。所有条件量用同一时空磁网及相同真空。

## 1　结论与几何

对任意非退化 $I=[r_0,r_1]\Subset(0,\infty)$ 和其中的 $r$，令 $D_r$ 为零时面半径 $r$ 的菱形。两窗的坐标为 $(t,\rho n)$，$n=(-\cos\theta,\sin\theta)$。对角轮廓 $f\ge1$，真开窗是
$$
       P_\epsilon(f)=\{0<\rho-t-r<r\epsilon,\
                         0<\rho+t-r<2r(f(\theta)-1)\}.
$$
它紧贴以 $(-r,0)$ 为下顶的光锥的外侧，且在中盘的类空补。取 $a_\lambda=3/2$ 于 $|\theta|\le\lambda$，在 $|\theta|\ge3\lambda/2$ 为一，中间光滑过渡。另一侧取
$$
   b_{\lambda,L}(\theta)=
       \min\big\{L,1+\zeta(\theta/\lambda)
                            (2/(1+\cos\theta)-1)\big\}
$$
如[削角稿](notch.md)。两支有正角距，$L<\infty$。用
$$
       d_\epsilon(r;\lambda,L)=
         d\big(\mathcal M(P_\epsilon(a_\lambda)):
              \mathcal M(P_\epsilon(b_{\lambda,L}))\mid
                                         \mathcal M(D_r)\big)
$$
表[完整中盘、两端有限矩阵上确界](mantle.md)的真量子条件互信息。$\epsilon$ 足够小时两窗互相类空。允许上确界为无穷。不能把条件改成一份事先固定维数的矩阵。

**纸面候选定理。** 若 $X$ 非伸缩固定，则存在 $c>0,\ \lambda_0>0$，使得对每个 $0<\lambda<\lambda_0$ 可取一个有限 $L\ge2$ 及 $I$ 中 Lebesgue 测度至少 $c$ 的可测集 $E$，在其上对所有充分小的 $\epsilon$，
$$
 \boxed{\qquad
        d_\epsilon(r;\lambda,L)\ \ge\
           \frac{c\lambda}{n_X(\epsilon^2)\log^3(e/\epsilon)}
          \ \ge\ \frac{c'\lambda\,\epsilon^{2\delta_+}}
                                {\log^3(e/\epsilon)} ,
        \qquad n_X(v)=\sqrt v K_X(\sqrt v).
       \qquad}                                                       \tag{1}
$$
$L$ 可取充分大的整数，厚度阈值可依赖 $X,I,\lambda,L$，在 $E$ 上共同选取。$\lambda$ 和 $\epsilon$ 是**两个**参数，先固定角宽，再取法向厚度趋零。检出已在一枚固定角宽和一个有限截止完成。不再需要另给圆盘模反射差的上盖，也无需先找支撑所有移动点的不变概率。

相反，若 $X$ 伸缩固定且有[平面上盖](transfer.md)的 $g(X)<\infty$，对固定 $\lambda,L$ 有
$$
              d_\epsilon(r;\lambda,L)=o_{\lambda,L,X}(\sqrt\epsilon).
                                                                    \tag{2}
$$
这是[厚度稿 (2)](thickness.md)的同一证明。只对一个极点外的固定有界轮廓用反演、横向仿射和推进，故允许任意固定 $L$，伸缩协变给同一 $r$ 结论。该稿同样给 $\sum_j2^j d_{4^{-j}}<\infty$。于是这个正和式在有有限平面上盖的固定点收敛，在非固定点的 (1) 各档连单项也不趋零。一般固定点不预设有限 $g$，另有[双向等号](arc.md)对全部固定点的精确扣除。

## 2　保留有厚度的弱配对

取[射线恢复 (1)–(2)](ray.md)的实测试 $\psi$，频带 $[-V,V]$，$Z_1,Z_2$ 及子段 $I'$。以下全用居中盘坐标，$Z_j(r,\nu)$ 由射线稿测试向量平移回去。普通能量 $H$ 及对 $r$ 的一阶导数上盖一致。不妨将射线稿 (2) 下盖写成 $8a>0$。

用 $p=e^{2\pi\nu}$，记
$$
 \begin{aligned}
    B_r(\nu)&=R_C(r,p)-R_{N_{\lambda,L}}(r,p),\\
    J_{\lambda,L}(r)&=\int_{-V}^V
       \Big(\|(1+H)^\gamma B_r(\nu) Z_1(r,\nu)\|\\
       &\hspace{42mm}+
          p^{-1/2}\|(1+H)^\gamma B_r(-\nu) Z_2(r,\nu)\|\Big)d\nu .
 \end{aligned}
$$
选 $\delta_+/2<\gamma<s/2,\ s<1/2$。由[削角 (1)](notch.md)和 Cauchy，
$$
           \|J_{\lambda,\infty}\|_{L^2(I')}
                           \le C\lambda^{1-\gamma/s}.
$$
先固定 $\lambda$，再将 $L$ 取到充分大，有
$$
             \|J_{\lambda,L}\|_{L^2(I')}
                        \le 2C\lambda^{1-\gamma/s}.                  \tag{3}
$$
被积量可测。模预解关于半径按序变化，关于 $\nu$ 连续。先截断 $H$ 再单调取极限即可。在 $I'$ 上，用[磁薄窗 (2)](packet.md)的负阶估计，
$$
 \int_{-V}^V
  |\mathcal T_{C_r}(\nu;\xi_{\lambda,\epsilon})
               -\mathcal T_{N_{\lambda,L}(r)}(\nu;\xi_{\lambda,\epsilon})|
                    \,d\nu\le C_1\lambda^{-1/2}J_{\lambda,L}(r).
                                                                    \tag{4}
$$
这一步将角支撑的代价只付在**已取差**的普通预解测试上，不对单个完整截锥施加角导数。右端对 $\epsilon$ 一致，二次范数趋零，因为 $1/2-\gamma/s>0$。故 $\lambda$ 充分小时，可在 $I'$ 的测度至少 $3|I'|/4$ 的集上使 (4) 右端不超过 $a$。

完整截锥的真窗与射线配对之差，在同一 $\nu$ 段的绝对值积分也可以控制。由[磁薄窗 (4)](packet.md)的 $b$ 图及[射线稿第 4 节](ray.md)，当 $\lambda,\epsilon\to0$ 时这项趋零，一致于 $r\in I'$。具体先以共同幂上盖截去 $b$ 两端，在有限带上角平移、厚度相位和 $r$ 的变化在紧参数上一致连续。负阶相位恢复使用的是完整截锥的显式模作用，此处无需 (3) 的 $H$ 图。故对充分小的 $\lambda$ 及充分小的 $\epsilon$，该误差不超过 $a$。结合 (4)，在所选集 $E$ 上保留
$$
          \int_{-V}^V|\mathcal T_{N_{\lambda,L}(r)}
                         (\nu;\xi_{\lambda,\epsilon}(r))|\,d\nu
                           \ \ge\ 6a .                               \tag{5}
$$

## 3　图差由真实条件量支付

(5) 中的 $\xi_{\lambda,\epsilon}$ 是**实**磁体窗真空波，属 $D_r$ 交换子实空间。故[射线稿 (1)](ray.md)给 $\mathcal T_{D_r}(\nu;\xi_{\lambda,\epsilon})=0$。在 (5) 各槽将预解换成 $R_{N_{\lambda,L}}-R_D$。正压缩的平方不超过自身，$Z_j$ 有界，且紧 $\nu$ 段上 $d\nu$ 与 $dp/(1+p)$ 可比。用 Cauchy 即得
$$
                 \mathcal E_{\lambda,L}(\xi_{\lambda,\epsilon};r)
                             \ge c_0>0 .                            \tag{6}
$$
$c_0$ 与所取小角宽、大截止及厚度无关。这里的下盖是**整个磁窗**的普通图差，不需选某个发散的单点后再除它的方差。

由[磁薄窗 (2)](packet.md)，当 $0<d_\epsilon<1/4$ 时，
$$
        d_\epsilon\log^3(e/d_\epsilon)
                          \ge c_1 \lambda/n_X(\epsilon^2).
$$
零值由 (6) 排除。对小 $x$，$x\log^3(e/x)$ 严格递增。设 $y=c_1\lambda/n_X(\epsilon^2)$，代入 $x=c_2 y/\log^3(e/y)$，小的绝对 $c_2$ 使左端小于 $y$。由两侧滑动幂，对固定 $\lambda$ 及充分小 $\epsilon$，$\log(e/y)\le C\log(e/\epsilon)$，$C$ 可取与 $\lambda$ 无关，缩小厚度阈值即可。大 $d_\epsilon$ 自然满足相同下盖。证完 (1)。

## 4　现在什么上盖够用

若 C 失败，按 07 [所有切线固定后的选择][end]等候选有一枚非固定实际切线。故只须在一个共同的 $I$，对每枚实际 $X$、任意充分小的二幂角宽和每个有限整数 $L\ge2$，几乎每个半径上有
$$
               \liminf_{\epsilon\downarrow0}
           n_X(\epsilon^2)\log^3(e/\epsilon)\,
                               d_\epsilon(r;\lambda,L)=0            \tag{7}
$$
即可推出完整 Comparator C。可以逐枚、逐半径依赖不同的厚度列。特别沿列的 $O(\sqrt\epsilon)$ 上盖足够。已在有有限平面代价的固定端证明 (2)。也可以绕过信息，直接使 (6) 左侧对全部这些实波有沿列小量。这里的薄窗法向尺度、截锥半径和[大半径增量](band.md)中的参数有不同的物理含义。

**尚缺**实际未固定分支上的 (7) 或相应的平均估计。[平面直臂的正和](curvature.md)只给两臂在同一张平面上都短时的好界。本文需要把光向长度保留为正。直接把 (1) 的两端都投影到零时面会失去厚度幂。用[固定点反演](inversion.md)作这种压缩须先有整场伸缩律，不能循环引用。没有从 (1) 单独推出非固定场不存在。

[end]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
