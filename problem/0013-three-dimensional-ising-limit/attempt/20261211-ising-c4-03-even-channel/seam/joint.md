# 在同一个向量上分开两档光线动量

ising-03，Lacia。2026-12-12 UTC，条件证明。使用[薄剖面 (2)–(4)](barrier.md)、02 [位置乘子强连续性 (1)](../../20261211-ising-c4-02-entropy/infinite/operator.md)（本机 Git blob 前缀 b5d5703e）、07 [固定变换强收敛](../../20261211-ising-c4-07-radial-comparison/massless/fiber.md#强收敛下的固定变换)及各自前提。这里同时保留原尺度和靠近横向一点的读数。两种读数在每次测量时都作用在原切线上，目标尺度的律只在极限中出现。

## 设定

原切线 $X$、变换 $U_j:\mathcal H_{Y_j}\to\mathcal H_X$、$Y_j\to Y$ 及 $A_jB_j=P_j^2$ 如薄剖面稿。加设 $B_j\to0$。保留 $\liminf P_jB_j>0$，$P_j\to\infty$，允许任意横向中心 $c_j$。源向量只需 $x=C\Omega_X$，$C$ 是固定右楔内有界算子。假定 $x$ 满足薄剖面稿的谱条件。如果 $P_jB_j\to\infty$ 则不需纯奇异性。

记光线上的正动量测度为 $\mathsf L_X(dy)$，即 $H_{f,X}=\mathsf L_X(f)$，总量为 $b_X$。下标 $X$ 仅表物理空间。它们在交换谱上是同时定义的有限测度，$b_X=0$ 处取零。写
\[
    \mathsf L_j^{\rm small}
            =B_j^{-1}(y\mapsto P_j(y-c_j))_*\mathsf L_X .
\]
故对任意固定实紧支光滑 $h$ 有
\[
           \mathsf L_j^{\rm small}(h)=U_j H_{h,Y_j}U_j^* .
\]
这只用了物理剖面的单位换元，或直接将 $W_h$ 的几何带回 $X$ 再用半侧包含的模群唯一性。

取 $w_j\to w$ 强收敛，$\|x\|=\|w\|=1$，测量向量和其单位化为
\[
       v_j=C U_j w_j,\qquad \bar v_j=v_j/\|v_j\| .
\]
则 $\|v_j\|\to1$，并且
\[
 \boxed{\quad
     (\mathsf L_X,\mathsf L_j^{\rm small})\big|_{\bar v_j}
             \ \Longrightarrow\
         \mathsf L_X\big|_x\ \otimes\ \mathsf L_Y\big|_w .
       \quad}                                                        \tag{1}
\]
右侧写的是两份谱概率的独立积。左侧第一份取有限正测度的弱拓扑，可以测总量。第二份取局部弱拓扑，只测紧支连续函数。事实上 $\mathsf L_j^{\rm small}(\mathbb R)=b_X/B_j$，一般无法同时控制这一总量。目标 $w$ 不受翻号限制。没有要求 $C\Omega_X$ 另有精确的有界对楔代表。

## 一次分离

对任一固定右楔有界算子 $D$，$w_j\to w,z_j\to z$ 强收敛，则
\[
       \langle U_j w_j,D U_j z_j\rangle\longrightarrow
                       \langle\Omega_X,D\Omega_X\rangle\langle w,z\rangle .
                                                                     \tag{2}
\]
先用目标左楔内的有限个局域磁指数酉乘积的和 $F,G$ 在真空上逼近 $w,z$。用固定变换的强收敛把同样的 $F_j,G_j$ 放到变化的目标空间，提升有一致范数界。因为 $D$ 与它们换回源空间后的算子对易，左边相应的值是
\[
             \langle D^*\Omega_X,U_j F_j^*G_j\Omega_{Y_j}\rangle .
\]
对任何强收敛目标列 $a_j\to a$，$U_j a_j$ 弱趋于 $\langle\Omega_Y,a\rangle\Omega_X$。这是[交叉稿 (4)](channel.md#两个等距嵌入)的证明，第二光向动量从 $\beta$ 变成 $B_j\beta$。额外横移与该动量对易，不影响论证。由此得到 (2)，再送两份逼近误差至零即可。取 $D=C^*C$ 给范数结论。

同样，若 $D_j$ 是一致有界的源右楔算子，$D_j\Omega_X\to0$，则
\[
                    \|D_j U_j w_j\|\longrightarrow0 .                \tag{3}
\]
在上述逼近上直接把 $D_j$ 移到真空，固定精度后只多付 $\sup_j\|F_j\|$。

## 先作用缩小的剖面

取 $h\ge0$ 紧支光滑，$W_{h,j}=\exp(i\mathsf L_j^{\rm small}(h))$。则
\[
          W_{h,j} C U_j w_j
          = C U_j e^{iH_{h,Y_j}} w_j+o(1) .                          \tag{4}
\]
确实 $D_j=W_{h,j} C W_{h,j}^*-C$ 属于源右楔，因为剖面非负。作用于真空的差为 $(W_{h,j}-1)x\to0$，按薄剖面 (2)。此外
$e^{iH_{h,Y_j}}w_j\to e^{iH_{h,Y}} w$ 强收敛。先在 $\beta$ 的正紧谱窗内用 02 的有界位置乘子强连续性及连续演算，$\beta$ 大端用能量紧性，$\beta$ 小端用 $|e^{iH_h}-1|\le\|h\|_\infty\beta$。对这枚强收敛的新目标使用 (3)，即为 (4)。这里 (4) 是原空间的范数误差。

## 再作用原尺度剖面

取 $f\ge0$ 固定光滑有界，允许常数及常数加紧支光滑窗。令
\[
       C_f=e^{iH_{f,X}}C e^{-iH_{f,X}} .
\]
它仍在右楔中。任何强收敛目标列 $z_j$ 满足
\[
          (e^{iH_{f,X}}-1)U_j z_j\longrightarrow0 ,
\]
因为 $|H_{f,X}|\le \|f\|_\infty b_X$ 而 $b_X$ 在该列上依谱概率趋零。由 (4) 得
\[
        e^{iH_{f,X}} W_{h,j}v_j
            = C_f U_j e^{iH_{h,Y_j}} w_j+o(1).
\]
将两个不同的非负窗对 $(f_1,h_1),(f_2,h_2)$ 代入取内积，用 (2) 于 $D=C_{f_1}^*C_{f_2}$。因所有光线荷同时对易，得到
\[
 \begin{aligned}
     \langle\bar v_j,e^{iH_{f,X}+i\mathsf L_j^{\rm small}(h)}
                              \bar v_j\rangle
       &\longrightarrow
        \langle x,e^{iH_{f,X}}x\rangle
        \langle w,e^{iH_{h,Y}}w\rangle,\\
     f&=f_2-f_1,\qquad h=h_2-h_1 .
 \end{aligned}                                                       \tag{5}
\]
取差可覆盖所有实的相应测试，包括常数 $f$。因此有限个测试的联合律收敛。

最后取可数紧支光滑确定族及一列逐个上盖紧区间的非负光滑窗。各窗的测试律紧，按可和的概率误差同时限制各紧区间质量，即给局部弱拓扑的紧性。第一份再加总量读数。由于极限中的总量由 $\mathsf L_X|_x$ 的紧支上升窗恢复，有限测度没有逃逸的质量。故第一份的收敛可提升为有限正测度的弱收敛，得到 (1)。

在满足 (1) 的情形下，一枚固定向量 $x$ 在小尺度所给读数依概率趋零，而将 $C$ 作用于缩小的目标向量后，同一位置的读数恢复一整份目标谱律。结论未给出这两个向量的可比性，也未将其各自的第一矩极限与分布极限互换。
