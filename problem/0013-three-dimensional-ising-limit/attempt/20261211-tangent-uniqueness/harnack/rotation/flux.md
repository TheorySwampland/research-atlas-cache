# 二次增长的通量及角向算子

以 t13t [贴面通量 (1)–(5)](../../../20261211-conformal-locality/choice/comparison/flux.md)、[二次权 (1)–(3)](../../../20261211-conformal-locality/choice/comparison/quadratic.md)，c4-05 [有号全表 (1)](../../../20261211-ising-c4-05/oscillation.md)、[实际底面 (7)–(10)](../../../20261211-ising-c4-05/second.md)、[远底面权 (1)](../../../20261211-ising-c4-05/energy/block.md)、[近窗通量 (1)–(2)](../../../20261211-ising-c4-05/energy/profile.md)，c4-03 [切向通量 (7)](../../../20261211-ising-c4-03-even-channel/plane/strong.md)及本组[角向型核](regular.md)为候选输入。单个近面磁窗的分环估计及在远环由相应大高度向下积分的方法已见上述 c4-05、c4-03 两稿。这里给出一般有界读数的版本，应用于无界增长权和角向算子。

设 $J$ 是有界紧支正高度读数，$u_J=E[J\mid\xi]$，$\mathcal R_\nu(f)u_J$ 是减去真空，由 $T_{3\nu}$ 与 $J$ 给定面后的条件协方差定义的通量。$L_f=-\mathcal R_3(f)$。若 $f$ 局部 Lipschitz，满足
$$
       |f(x)|\le C(1+|x|)^m,\qquad
       |\nabla f(x)|\le C(1+|x|)^{m-1}\ \text{几乎处处},
                     \qquad m<5/2 ,
$$
则 $\mathcal R_\nu(f)u_J$ 有**二次空间向量**，每枚分量均成立。对半径 $R$ 的通常平滑截断 $\chi_R$，
$$
     \boxed{\quad
     \|\mathcal R_\nu(f)u_J-\mathcal R_\nu(\chi_R f)u_J\|_2
                                 \le C_{f,J}R^{m-5/2}.
          \quad}                                                        \tag{1}
$$
其中 $R$ 充分大。若 $m=2$，在光滑权上与 t13t 的弱形式一致。没有为单独的真空扣项 $m_g$ 给出二次空间向量。

## 远环的计算

先取光滑 $f_R$ 支在 $R\le |x|\le 4R$，$R$ 远大于 $J$ 的支撑半径，记 $W=\|f_R\|_\infty+R\|\nabla f_R\|_\infty$。记
$$
     B_{\lambda\nu}(t;f_R,J)
        =\int f_R(x)\operatorname{Cov}(T_{\lambda\nu}(x,t),J\mid\xi)\,d^2x.
$$
当 $0<t\le c R$，$c$ 为足够小的固定数，有
$$
        \|B_{\lambda\nu}(t;f_R,J)\|_2
               \le C_J\|f_R\|_\infty
                           R^{-1}(t/R)^{\kappa-1}R^{-3/2}.          \tag{2}
$$

核对从单磁读数到一般 $J$ 的变化。先取格上有界柱函数。给定完整底面以及原点半宽 $c'R$ 的上半盒侧顶面 $S$，$c'$ 小固定，$J$ 变成一份预测，最大振幅记作 $U$，只读盒内底面。则
$$
                        \|U\|_2\le C_J R^{-3/2}.                    \tag{3}
$$
事实上在给定任意底面后，$J$ 的支撑在固定大小近壁盒中。由[有号全表 (1)](../../../20261211-ising-c4-05/oscillation.md)的**联合表密度**版本，近盒和 $S$ 的整表相对边际积密度与一之差上盖于 $C b_h(n,t')$，其中内尺度 $n$ 取容纳近盒的固定物理宽度，外尺度 $t'$ 取 $R$ 充分小的固定倍，两者在原格中都乘每物理单位格距数。条件于 $S$ 的近盒分布遂给预测振幅 $\le C_J b_h(n,t')$。按[实际二阶 (10)](../../../20261211-ising-c4-05/second.md)，其二次范数至多 $C_J R^{-3/2}$。这里只需原格上盖，不预设这些极端边界传递到切线。

将给壁的预测减去最小值并除以 $U$，$U=0$ 时置零。所得读数有界于一，只读 $S$ 及远离应力块的底面。其条件协方差乘 $U$ 即是原协方差。把远环分成固定数目面块，按[近窗通量 (2)](../../../20261211-ising-c4-05/energy/profile.md)的证明，用[远底面权 (1)](../../../20261211-ising-c4-05/energy/block.md)对每块取外权 $U^2$，得 (2)。原理为每个宽 $O(t)$ 的应力小格面积积分有上确界 $C/t$ 的翻号偶壳代表，整块求和的额外衰减为 $(t/R)^\kappa$。固定 $t$ 和全部几何时，用原小格读数、$J$ 及两者的乘积作整面强收敛，故只须把上盖整体传给切线。

远环与 $J$ 在水平方向始终分离。故 $B_{3\nu}$ 满足该环的分离守恒式
$$
 B_{3\nu}(cR;f_R,J)-B_{3\nu}(t;f_R,J)
    =\sum_{a=1}^2\int_t^{cR} B_{a\nu}(r;\partial_a f_R,J)\,dr .
$$
此处可以越过 $J$ 所在的高度，所有插入点都离 $J$ 水平正距，读原面的一项也仅在正高度使用。由 (2) 右侧对 $r$ 可积，$B_{3\nu}$ 从 $cR$ 一直到零的范数上盖为
$$
                             C_J W R^{-5/2}.                         \tag{4}
$$
若只在与 $R$ 无关的一个小高度对 (2) 作绝对值估计，会损失 $R^{1-\kappa}$。将远环二幂和求完得 (1)。在固定紧集，光滑化局部 Lipschitz 权后，先固定小正高度取极限，再用[贴面通量 (1)](../../../20261211-conformal-locality/choice/comparison/flux.md)及一致 Lipschitz 界到达零；远环则用 (4)。$J$ 的有界二次逼近同理。故 (1) 是强极限，按每环的 (4) 还可用同一估计交换高度极限与无穷远截断。

## 权能量的高矩

对任一有限 $q\ge1$ 及有界正高度读数 $J$，有
$$
           \left\|\int(1+|x|)^m |b_J|^2 M(dx)\right\|_{L^q(\pi)}
                              <\infty\qquad (m<1+2p).               \tag{5}
$$
取正参考小磁窗 $H_R$，中心 $(0,0,2R)$，半宽 $R/10$，按该尺度归一。在 $R\le |x|\le 2R$ 上有 $|b_J(x)|\le C R^{-p} b_{H_R}(x)$。确实先在原格以 $A_h^x$ 检验，在近原点半宽 $c R$ 的半盒内对 $J$ 做 (3) 所用投影，这次只用严格自由壁臂的逐图样振幅 $C_JR^{-p}$。$A_h^x$ 端的半盒取半宽 $cR$，振幅由[贴壁 (1)](../../../20261211-ising-c4-05/wall.md)和固定步清洁 Harnack 逐站上盖于 $C\Gamma_\xi(A_h^x,H_R)$。给两壁后独立即得比较。传极限及[单梯度方向](../../../20261211-ising-c4-05/energy/rank.md)给所需不等式。由同稿 (3) 的尺度换元及[随机测度高矩 (5)](../../../20261211-ising-c4-05/energy/measure.md)，$M^{H_R}$ 在该环的质量各阶范数至多 $C_q/R$。故环上费用至多 $C_{J,q} R^{m-1-2p}$，可和。紧集内直接用高矩。

## 角向算子恒等式

取 $f_\ell(x)=\operatorname{dist}(x,\ell)$。角向生成元在所有有界正高度紧支预测上满足
$$
             \boxed{\quad u_J\in\operatorname{Dom} L_\ell,\qquad
                     L_\ell u_J=-\mathcal R_3(f_\ell)u_J .\quad}      \tag{6}
$$
更一般，取 $u=(u_{J_i})$，$\Phi$ 在预测值域附近 $C^2$。则 $\Phi(u)\in\operatorname{Dom}L_\ell$ 且
$$
      L_\ell\Phi(u)=\sum_i \partial_i\Phi(u)L_{f_\ell}u_{J_i}
                -\sum_{ij}\partial_{ij}\Phi(u)
                          \int f_\ell b_{J_i}b_{J_j} M(dx).           \tag{7}
$$
确实 (1)、(5) 使每项属于二次空间。对光滑紧支权，c4-05 [链式法则 (1)](../../../20261211-ising-c4-05/energy/chain.md)给上述右侧与任意 $W\in\mathcal C$ 的配对为 $\int f D W\sum_i\partial_i\Phi\, b_{J_i}d\mu$，取测试 $W\partial_i\Phi$ 即可。由 (1)、(5) 允许 $f\to f_\ell$。同[角向型核 (2)](regular.md)，对 $\Phi$ 的乘积及光滑函数可用带权增量和一致可积性，或在值域上作函数及一阶偏导的一致多项式逼近。故该配对就是角向型与 $\Phi(u)$ 的混合项。$\mathcal C$ 的型核性质给 (6)–(7)。

对 $g(x)=|x|^2/2$，(1)、(5) 和同一链式配对也给 $\mathcal C$ 上稠密对称非负的 $L_g$，有 Friedrichs 实现且在 $\mathcal C$ 上满足相应的 (7)。这是减去真空后的法向算子。t13t [二次权 (3)](../../../20261211-conformal-locality/choice/comparison/quadratic.md)所需的单独真空泛函 $m_g$ 仍未获得二次上界。
