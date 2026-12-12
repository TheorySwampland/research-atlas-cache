# 共同约定与依赖

以下均在固定三维最近邻、单位耦合、精确临界、零场、无限自由态的同一枚实际磁切线 $X$ 上。按轴距一二点规范，$g(s)=\sqrt{E[X(0)X(se_3)]}$，记号用分离核。$P$ 为 $t=0$ 的真平面，$\xi$ 是其磁迹，$\pi$ 为迹的律。$u_J=E[J\mid\xi]$，$\Gamma$ 和 $\Gamma_3$ 分别为同一条件下上半空间的协方差与三阶累积量。$F,G$ 为有界、支撑紧且离开平面的正高度读数，允许在清洁小盒壳上作有界替换的磁窗。$A$ 为真面平移的非负生成元。约定 $f,g_0$ 是水平光滑实紧支权，以 $g_0$ 与 $g(s)$ 区分。

## 输入表

按工作稿的条件和核验等级使用，未重证每项上游输入。本地 t13s、t13t 基准版本见 [README](README.md)。在写作时 t15g 和 t15j 仍在更新，采用 UTC 2026-12-12 04:21 已见的正文。

* t13s [任意实场赔率](../../20261211-tangent-uniqueness/box/posterior.md)、[相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)、[整面条件强极限 (7)](../../20261211-tangent-uniqueness/fk/sharp.md)。给定底面后，实际宏观紧域中彼此隔开某固定正比例的几组资料对各自边际积有双向密度上盖。对给定的底面记录作任意改动而仅看远处时用带实场的版本。
* t13t [点壳代表](../../20261211-conformal-locality/local/point.md)、[分离二点](../../20261211-conformal-locality/stress/kernel.md)、[应力分隔及守恒](../../20261211-conformal-locality/stress/separated.md)、[贴面偶块 (1)–(2)](../../20261211-conformal-locality/choice/comparison/block.md)、[贴面通量 (1)–(8)](../../20261211-conformal-locality/choice/comparison/flux.md)。令
  $$
       T_f(s)=\int_P f(y)T_{33}(y,s)\,dy,\quad
       m_f(s)=u_{T_f(s)},\quad
       L_f u_F=-\lim_{s\downarrow0}\Gamma(T_f(s),F).
  $$
    固定正高度 $s$ 时，$T_f(s)$ 以适合全部远端测试的有界壳代表之积分实现。通量极限在 $L^2(\pi)$，误差 $O_F(\|\nabla f\|_\infty s^\kappa)$，$\kappa>0$。有 $L_1=A$。
* t15j [振幅与平方 (1)–(10)](../../20261211-ising-c4-05/second.md)、[全记录振幅 (1)](../../20261211-ising-c4-05/oscillation.md)、[固定面半环 (1)–(2)](../../20261211-ising-c4-05/annulus.md)。在原格给定底面 $\xi$，把宏观半径换成格半径后取整。记
  $$
       b_y(h,l)=\Gamma(X_h^y,X_l^y),\qquad
       X_h^y=\sigma_{(y,h)}/g_h
  $$
    为原格两站的条件协方差，$g_h$ 在该式指格上轴距 $h$ 的二点平方根。$h\ll l$ 时，$E b_y(h,l)^2\asymp(h/l)^3$，$b_y(h,l)$ 可比于只读 $y$ 附近半宽 $cl$ 底面的非负函数，也可比于只读 $y$ 附近半宽 $Kh$ 以外底面的非负函数。两个版本分别用于剥离近端与远端。改变固定倍率只付常数。分开三个尺度时可乘，即 $b_y(h,L)\asymp b_y(h,l)b_y(l,L)$。任一半宽 $h$ 的有界读数先投到半宽 $l$ 的侧顶壁，振幅至多 $C b_y(h,l)$ 乘原上确界。这些均指格上逐底面陈述。通过到场时，只传有固定几何和实测试的最终估计。
* t15g [重权混合](../../20261211-ising-c4-03-even-channel/mixing.md)、[有号端点及平均秩一 (1)–(7)](../../20261211-ising-c4-03-even-channel/annealed.md)。近端可在给定整面的上半空间使用同一远端系数，允许有号外读数，且外读数可以依赖外端的底面记录。
* t15j [真面法向能量 (1)–(2)](../../20261211-ising-c4-05/energy/normal.md)、[平方标定 (1)](../../20261211-ising-c4-05/energy/square.md)、[随机测度 (1)、(4)、(6)](../../20261211-ising-c4-05/energy/measure.md)、[链式 (1)](../../20261211-ising-c4-05/energy/chain.md)。用同文的非负光滑磁平均 $A_h^y$，探测窗直径与离面高度均为 $h$ 的固定倍，除以 $g(h)$。令 $d(h)\asymp h^{-3}$ 为同文平方标定。固定空间权下
  $$
  \begin{aligned}
    M_f(F,G)&=\lim_{h\downarrow0}d(h)\int f(y)
                \Gamma(A_h^y,F)\Gamma(A_h^y,G)\,dy,\\
    E[\psi(u_{G_1},\ldots,u_{G_n})L_f u_F]
       &= E\sum_i(\partial_i\psi)(u_{G_1},\ldots,u_{G_n}) M_f(F,G_i).
  \end{aligned}
  $$
    首式是二次极限，后式对有界预测值域上的光滑函数成立。各正高度壳读数先固定，未假设这些极限对随 $h$ 改变的另一端一致。
