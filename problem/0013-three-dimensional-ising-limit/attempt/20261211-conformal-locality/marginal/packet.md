# 远楔动量相位与全部实验室角窗

Lacia。模型及两楔支撑 $\mathcal T$ 沿用[表示余量 (1)–(5)](residual.md)。用 03 [根号角窗 (3)][root]、[纵相位 (2) 后的真空判别][long]、[局域纵荷 (1)–(5)](../midpoint/local.md)、05 [不变态 (1)][invariant]、07 [共同提升与规范 (1)–(2)][local]及各自的候选输入。用 $2ab=k^2+M^2$，对偶坐标 $(u,v_{\rm lab},y)$，相位 $au+bv_{\rm lab}-ky$。本页处理非线性动量相位。下面的列估计与 03 讨论远楔后的分解相接。

## 一侧算子准备

实变量 $\phi$ 是普通空间转角，$\mathcal J_i$ 为实验室转动的整数生成元，$r(x)=\operatorname{sgn}(x)\sqrt{|x|}$。按 03 根号稿取实 Schwartz 窗 $\chi$，满足 $\sum_{l\in\mathbb Z}|\chi(s-l)|^2=1$。固定 $\eta>0$，记
$$
              L_l=\chi(r(\sqrt2\mathcal J_i)/\eta-l).
$$
算子随网变化。标号 $l$ 可以同时保留任意多项。设 $v=[v_i]$ 能量紧，属于 $s(W_+)$，即可以由右楔中一致有界算子列作用在真空上逼近到每个精度，费用允许依精度。$W_+=\{u<0<v_{\rm lab}\}$。取实光滑动量相位 $\phi_0(P)$，$P=(a,b,k)$，光滑紧支乘子 $p(P)$，在其支撑上
$$
                 \partial_a\phi_0<-c,\qquad
                 \partial_b\phi_0>c                                  \tag{1}
$$
对某个 $c>0$ 成立。只需在支撑邻域给定。第二个符号若反转，须同时反转第一个符号并改用左楔。

另假设 $v$ 的每个固定低实验室角段均消失。把相位值装进一段固定长度的圆周内，不接触切缝，可用正仿射变换改取周期 $2\pi$。对每个 $i,l$ 取任意解析三角多项式
$$
       h_{i,l}(s)=\sum_{m\ge0}c_{i,l,m}e^{ims},\qquad
     \sup_{i,l}\|h_{i,l}\|_\infty\le1,\qquad
       \lim_\omega\sup_l|c_{i,l,m}|=0\quad(m\ge0\text{ 固定}).         \tag{2}
$$
不限制次数和标号之间的关系。每个 $i$ 可只用有限个标号，其余取零。

则能量紧直和超积中的列
$$
             z_i=\big(p(P)h_{i,l}(\phi_0(P)) L_l v_i\big)_l
$$
满足
$$
       \boxed{\qquad b^0[z_i]=0,\qquad
             \langle [z_i],\pi(C)[z_i]\rangle
                      =\|[z_i]\|^2\langle\Omega_X,C\Omega_X\rangle .
               \qquad}                                               \tag{3}
$$
这里局域代数按共同提升逐项作用，$b^0$ 用直和后的局域荷。若 $v\in\mathcal T$ 且 $b>0$，还得
$$
       \boxed{\qquad
         \lim_\omega \sum_l
            \langle L_l v_i,p(P)h_{i,l}(\phi_0(P))L_l v_i\rangle=0 .
                \qquad}                                              \tag{4}
$$
(4) 中使用有正纵动量的输入。不是对一般随 $l$ 变化的动量乘子直接应用局域性。

## 角列交换

取一致有界算子列 $C_i$，要求 $C_i\Omega_i=0$，可在中心半径 $D$ 的菱形内用有界元 $C_{i,D}$ 以算子范数任意逆幂逼近，且两者之差的旋转共轭一阶导数也有同一类上盖。可使用严格负纵频的局域算子卷积，再按小转角作光滑平均。先对纵向位移卷积截尾，再做旋转平均，尾部的角导数只打在固定平均窗上。旋转平均后仍消真空。

写 $U_\theta$ 为原网物理转动，$A$ 为任一右楔算子。$d_l(\theta)$ 是使 $\int d_l(\theta)e^{im\theta}\,d\theta=\chi(r(\sqrt2 m)/\eta-l)$ 的周期核，取一致的归一。置
$$
     A_l=\int d_l(\theta)U_\theta A U_\theta^*\,d\theta,
                 \qquad A_l\Omega_i=L_l A\Omega_i .
$$
积分按弱算子意义。以下用两个上盖。对任一固定光滑角窗 $\zeta$，把核换成 $\zeta d_l$ 得 $A_l^\zeta$，有
$$
 \begin{aligned}
     \left(\sum_l\|A_l^\zeta w\|^2\right)^{1/2}
         &\le C_\zeta\|A\|\,\|(1+|\mathcal J_i|)w\|,\\
     \sup_{\theta\notin U}|d_l(\theta)|
         &\le C_{U,m,\eta}(1+|l|)^{-m}\qquad(m\ge1)
 \end{aligned}                                                       \tag{5}
$$
其中 $U$ 为零角任一邻域。第一式先固定输入整数角 $j$。在输出角 $n$ 上只乘核的 $n-j$ 次系数，该系数列二次范数由 $\zeta$ 的 Fourier 系数一次范数控制。输出角正交，再将输入各角按一次范数求和。第二式是离散分部。主段 $|m|\asymp_\eta l^2$ 且符号匹配处，$s$ 阶差分的绝对和至多 $C_{s,\eta}(1+|l|)^{1-s}$，因为一次导数代价 $O_\eta((1+|l|)^{-1})$，宽度按 $r(\sqrt2 m)/\eta-l$ 的 Schwartz 尾算是 $O_\eta(1+|l|)$。其余段可用绝对和的任意幂下降，零角附近的有限次移位也在其中。

当 $x=(u,v_{\rm lab},y)$ 在右楔内、$|x|\le C t,\ -u,v_{\rm lab}\ge c' t$，$t\ge1$ 时，选在零点为一的固定光滑小平台 $\zeta$。则
$$
 \left(\sum_l
              \|C_i e^{iP\cdot x} A_l^\zeta\Omega_i\|^2\right)^{1/2}
                        \le C_m t^{-m}\|A\|\qquad(m\ge1).             \tag{6}
$$
将 $C_i$ 平移 $-x$。平台支撑充分小，使半径 $\epsilon t$ 的菱形移到 $-x$ 后落在每个对应旋转右楔的对楔内。$\epsilon$ 也取充分小。把 $C_{i,\epsilon t}$ 的这一平移与 $A_l^\zeta$ 交换。移过之后的真空腿为
$$
          e^{-iP\cdot x} C_{i,\epsilon t}\Omega_i
           =e^{-iP\cdot x}(C_{i,\epsilon t}-C_i)\Omega_i .
$$
普通范数及一次角图均任意幂小。转动导数打到位移时还要一次平移动量图，故另要求 $C_{i,D}-C_i$ 的一阶平移导数也有任意幂小的算子范数。上述测试可先用固定小时空卷积再截纵向核，满足这个条件。用 (5) 第一式。另一项即移过前的探测器尾，用同式在真空上给出的列上盖即可。这样不会把普通范数误差乘以标号数。

## 逐段消去和撤去制备

固定低角消失和窗尾给一条足够慢的 $H_i\to_\omega\infty$，使 $|l|\le H_i$ 的输入列总范数趋零。去掉这组标号。用右楔算子 $A_i$ 的真空腿先在普通范数内逼近 $v_i$，再将每个 $L_l A_i\Omega_i$ 换为 $A_{i,l}^\zeta\Omega_i$。第一步对最后的 $z_i$ 只付 $\|p\|_\infty$ 乘逼近误差，第二步在固定制备费用下为 $o(1)$，因 (5) 第二式的尾部平方可和。此处必须在 Fourier 合成**之前**把大角部分直接删去，不按每个时间重复付费。

$t\ge1$ 时 $p(P)e^{it\phi_0(P)}$ 的逆 Fourier 核可以限在 (6) 的区域，所删一次范数对 $t$ 任意幂小，保留部分一次范数至多多项式。由 (1)，区域外的相位梯度至少为 $c''(t+|x|)$，逐次分部即可。故由 (5)–(6)
$$
   \left(\sum_l
          \|C_i p(P)e^{it\phi_0(P)} A_{i,l}^\zeta\Omega_i\|^2\right)^{1/2}
                     \le C_m' t^{-m}\|A_i\| .
$$
对 $t=0$ 也有固定常数上盖。用 $|c_{i,l,t}|\le 1$ 及 (2) 沿非负整数求和，得到 $\lim_\omega\|(C_i z_{i,l})_l\|=0$，最后让右楔制备误差趋零。这里始终只用一侧制备。负号的相位通过反向几何和左楔取得，未把任意有界乘子的正、负频部分分别当成一致有界。

## 局域纵荷

对固定紧局域元取共同有界提升，按上面做严格负纵频测试。可先用任意小的平移和旋转光滑卷积，保持消真空。撤去磨光只需在共同能带输入上给定精度，按 07 [局部正规 (2)][local]对提升差的真空腿使用即可，非紧纵向核先截在固定大段再撤。因 $z_i$ 在共同能量带内，所得向量态消去一切局域元的严格负纵频读数。用伴随也消去正频，所以态沿纵平移不变。非零时归一化，如 03 [负转移检验][test]的逆否方向，先按标量分量用 05 [不变态 (1)][invariant]。具体地，对可数稠密局域测试族用上述列的**平方**均趋零，按每个分量的范数平方抽样，对角选择可令任一违反真空态的正份额产生一条同样消去全部负频的单位列。故全列态也只能是真空。直和情形下局域纵荷的酉仍在共同提升生成的弱闭包中，因固定能带内的应力逼近是算子范数估计，见 03 [联合读数][spatial]的固定窗步骤。故与真空在该表示中给出相同向量泛函的波也被局域纵荷消去，得 (3)。

当 $v\in\mathcal T$ 且 $b>0$ 时，按 03 [角标号稿 (3)][root]，$(L_l v_i)_l$ 在直和中有 $b^0=b>0$。该稿对 $\chi$ 窗在固定低角附近所用的平顶修正可先取随列慢增的低端，按本页低角假设不改变向量。与 (3) 正交即得 (4)。

[test]: ../../20261211-ising-c4-03-even-channel/cone/detect.md
[spatial]: ../../20261211-ising-c4-03-even-channel/cone/spatial.md
[root]: ../../20261211-ising-c4-03-even-channel/cone/root.md
[long]: ../../20261211-ising-c4-03-even-channel/cone/long.md
[invariant]: ../../20261211-ising-c4-05/sector/invariant.md
[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
