# 逐槽修正的强入口

**条件推导。** 本页将[单环稿 (1)](annulus.md)的弱收敛加强为强收敛，并补上同时缩小到高度尺度的中心圆盘。沿用上述稿的输入，加 [03 曲线稿 (1)–(2)](../../20261211-ising-c4-03-even-channel/curve.md)、[05 法向块](../../20261211-ising-c4-05/energy/block.md)与 [03 的磁点通量估计 (7)](../../20261211-ising-c4-03-even-channel/plane/strong.md)。所需额外输入未独立复核。

## 结论

设 $P_t=e^{-tA}$ 为物理正时间传递，$u_t^x$ 是正高度磁点 $X(x,t)$ 的预测，$\xi$ 是零层真磁迹，$L_q$ 是扣除真空后的法向生成元。给 $q_x(y)=|y-x|^2$，按二幂截断取极限，则
$$
        C_t(f)=\int f(x)L_{q_x}u_t^x\,d^2x,\qquad
 \boxed{\qquad \frac{C_t(f)}{2t}\longrightarrow V(f)
                         \quad\text{于 } L^2(\pi),\quad t\downarrow0 .}
                                                                    \tag{1}
$$
$f$ 可为任意实 Schwartz 窗。$V$ 是[逐槽稿 (1)](velocity.md)的随机向量。$t$ 与单环稿的 $\epsilon$ 对应为 $2t=\epsilon$，这里直接在正高度取磁点。$L_{q_x}$ 只按此类预测上的强极限使用。

## 单环

先用原单环的宽度 $\epsilon$ 及归一磁窗 $A_\epsilon^x$。固定单位环带，$q_x$ 在本节为单环的 $q_{1,x}$。固定 $s>0$ 充分小，将
$$
  Z_\epsilon(x)=\frac{g(\epsilon)}\epsilon L_{q_x}u_{A_\epsilon^x}
    \quad\text{换成}\quad
  Z_{\epsilon,s}(x)=-\frac{g(\epsilon)}\epsilon
                 \Gamma_\xi(A_\epsilon^x,T_{33}(q_x,s)).
$$
若 $f$ 有界紧支，则
$$
        \left\|\int f(x)[Z_\epsilon(x)-Z_{\epsilon,s}(x)]\,d^2x
                \right\|_2 \le C_f s^\kappa .                       \tag{2}
$$
这是[单环稿 (4)](annulus.md)取高度差的同一估计。具体地，将 $x$ 支撑分成固定有限枚直径小于 $1/8$ 的片，每片上两个中心 $x,x'$ 的侧顶振幅均远离两份通量，使用同一外权 $U_xU_{x'}$。两高度差按守恒各只积分 $0<r<s$ 的梯度权层。于是 (4) 的右边多乘 $(\int_0^s r^{\kappa-1}dr)^2$。片间用三角不等式即得 (2)。

固定 $s$ 时，$T_{33}(q_x,s)$ 可在正距高度用统一上界的分离壳代表，对 $x$ 的小改动代价为 $C_s$ 乘位移长度。分片替换 $x$ 为片中心的费用，在两个归一协方差之积上也可直接用
$$
   |\Gamma_\xi(A_\epsilon^x,F)|\le C_s w_\epsilon(x)\|F\|_\infty
$$
估计。这里只需在测试紧集上离零面和近端固定正距，使用[点标记比值](../../20261211-ising-c4-03-even-channel/mark.md)。于是由曲线稿的真面二次收敛，$\int f Z_{\epsilon,s}$ 在 $\epsilon\to0$ 时强收敛。送 $s$ 趋零并用 (2)，证明单环的二次强收敛。

同证可将 $A_\epsilon^x$ 换为 $X(x,\epsilon/2)/g(\epsilon)$。说明归一系数与极限相同。预先以共同小壳和宽度 $\delta\epsilon$ 的概率磁窗逼近点，$0<\delta<1/16$。给定底面时，窄窗及原正窗到固定半盒的振幅由清洁 Harnack 双向比较。近侧上盖 (4)、远侧 (5)、(2) 所用的全部代价对 $\delta$ 一致。在 (2) 右端的固定 $s$ 近似中，用 [07 强入口 (2)](../../20261211-ising-c4-07-radial-comparison/shell/entrance.md) 辨认点端积分。取一个 $y$ 离 $f$ 支撑正距，改用动参考 $H_x$，记两份归一未除均值的权
$$
     W_\epsilon^*(x)=\frac{g(\epsilon)}{\epsilon}\,
               \Gamma_\xi(B_\epsilon^x,H_x),
$$
其中 $B_\epsilon^x$ 为上述两种窗之一。由分离的两点核一致收敛，
$$
 \int h(x)\frac{g(\epsilon)}{\epsilon}
             D_y B_\epsilon^x\,d^2x
   =\int h(x) k(x,y) W_\epsilon^*(x)\,d^2x+o_{L^2}(1)
$$
对固定光滑 $h$ 支于测试紧片内成立。对点端左侧正是 $B_{\epsilon/2}[h]\,(y)/\epsilon$ 的动参考版本，故由强入口稿收敛到 $\int h(x)k(x,y) M_1(dx)$。对普通窗由曲线稿亦然。$k$ 在该片有确定的正下盖及连续模，$W_\epsilon^*$ 的总质量二次有界。对任意固定光滑 $f$，用固定光滑分割在各小片分别以片心值替代乘子 $1/k(x,y)$，费用一致趋零，即得两种归一权积分的极限相同。各片再乘固定 $D_xF$ 的证明一样。若 $f$ 仅有界紧支，先用光滑窗在二次面积中逼近，按单环上盖和曲线稿的可积二点上盖去误差。于是 (2) 中固定 $s$ 的极限相同，证明点和原窗逐环的强极限相同。这里 $k(x,y)$ 与 $D_y$ 在 $y$ 端的值均取相对梯度的连续版本。两点核一致性对窄端仍由 [05 两点核证明](../../20261211-ising-c4-05/energy/kernel.md#双端取极限)给出，只须以窄端的侧壁预测除以相应分母，仍为一致有界的外读数。

## 中心圆盘

取分割和为一的二幂环，只留 $d\ge Kt$ 的环，$K$ 充分大。余权 $q_{*,x}$ 支于 $|y-x|\le C Kt$，尺度范数至多 $C_Kt^2$。有
$$
 \left\|\frac1{2t}\int f(x)L_{q_{*,x}}u_t^x\,d^2x\right\|_2
                         \le C_K t\,g(t)\|f\|_{L^2(d^2x)} .       \tag{3}
$$
确实换到 $t=1$，各单点二次上盖由[通量 (2)](../../20261211-conformal-locality/choice/comparison/flux.md)在正高度的壳代表上给出。在 $|x-x'|=R$ 大于固定倍 $K$ 时，按[单环稿 (5)–(6)](annulus.md)的分离二阶公式和两半盒投影得配对绝对值至多 $C_K R^{-2p}$。这里 $X(x,1)$ 与权支撑上的贴底小窗虽然可共水平坐标，但有固定竖直间隙。先取磁点的固定小清洁壳代表，范数有界，故只保留两枚贴底窗振幅的各自平方，用各 $O(l^3)$ 的二次矩。近簇的两个中心化量仍可作为有界乘积从固定尺度传至半宽 $R/8$ 的壁，费用 $O_K(R^{-p})$。这给可积行和，缩回即得 (3)。没有给单点中心盘的二次范数附加小幂。

对 $d\ge Kt$ 的各环，单环稿两式 (2) 给与 $t$ 无关的二幂可和上盖，固定环则已证强收敛。加上 (3) 趋零，即得 (1)。固定 $t$ 先取无穷面截断时，对紧支窗用上述证明，或对单点在大环上用[磁点通量 (7)](../../20261211-ising-c4-03-even-channel/plane/strong.md)的法向版本，费用至多 $C g(t) d(t/d)^{3/2}$，可和。换成 Schwartz 窗按支撑半径二幂分割，用单环稿的可和上盖即可。
