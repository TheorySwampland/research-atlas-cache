# 两束波的中间尺度因子化

取[窄波包 (1)](narrow.md)和[角尾稿](angular.md)的设定。仍用伸缩不变概率。只论 $q=r=0$，在各时间壳上真空波和局部化都有直接意义。附加使用 [08 的低能估计 (5)](../../20261211-ising-c4-08-even-spectrum/screen.md)及 [02 的角窗估计](../../20261211-ising-c4-02-entropy/review/cap.md#局域一侧)。以下为候选推导。

## 结论

令 $A_T,\widetilde A_T$ 来自正 $x$ 方向，$B_S,\widetilde B_S$ 来自反向，取各自固定的光滑归一化时间窗及空间波包，可以不同，$\delta=1/J$，$J\ge2$。设
$$
             J^\eta\le T,S\le J^{2-\eta},\qquad 0<\eta<1 .
$$
记 $P_0$ 为实际真空直积分的投影，即在每条切线上取真空分量。无须两时间的符号或横向位置假设，有
$$
 \boxed{\displaystyle
  |\langle (1-P_0) A_T^*\widetilde A_T\Omega,\,
                           B_S^*\widetilde B_S\Omega\rangle|
       \le C_\eta J^{-c_\eta}\,\delta^2(TS)^{-1/2},\qquad c_\eta>0 .} \tag{1}
$$
特别若同向一组的两枚时间窗在同个正紧段，另一组亦在正紧段，两个方向的场作[角尾稿](angular.md#较大的时间乘积)中的类空交换后有
$$
 \|A_T B_S\Omega\|^2
   =\int\|A_{T,X}\Omega_X\|^2 \|B_{S,X}\Omega_X\|^2\,d\pi(X)
                      +O_\eta\!\left(J^{-c_\eta}\delta^2(TS)^{-1/2}\right).
                                                                    \tag{2}
$$
同时取负时间亦可。此处是先在每条切线取真空再积分，未将两项的平均乘积换成两个平均的乘积。

## 固定尺度上的小零动量

在以 $x$ 为轴的坐标中 $p_\pm=(p^0\pm p_x)/\sqrt2$。先取两枚时空 Schwartz 测试 $F,G$，写 $Z=(1-P_0)\Theta(F)^*\Theta(G)\Omega$。对于 $0<\varepsilon<1$，
$$
             \|\mathbf1_{p_+\le\varepsilon}Z\|
                     \le C\,p(F)p(G)\varepsilon^{c}                 \tag{3}
$$
其中 $p$ 是固定阶 Schwartz 半范数，$c>0$。证明为将两窗同时截在以原点为中心的时空半径 $\varepsilon^{-1/8}$，快速误差由两次能量估计。截后在 $H\le\sqrt\varepsilon$ 上用上述 08 估计，半径比 $O(\varepsilon^{3/8})$。须说明它适用于此乘积。可在包含两枚测试的整个大菱形的 Tomita 图中按下面的论证处理。

令 $D$ 为共同区域的代数，取任意 $C\in D'$。$C\Omega$ 在两种顺序的自然乘积域，且乘积作用后等于 $C$ 乘原向量，因各窗的闭包从属，$C$ 保持各自定义域，原来两种乘积作用于真空均存在。同样适用于相反顺序的伴随乘积。故对
$x=\Theta(F)^*\Theta(G)\Omega$ 和 $x^\flat=\Theta(G)^*\Theta(F)\Omega$，
$$
             \langle x,C\Omega\rangle
                         =\langle C^*\Omega,x^\flat\rangle .
$$
用 $D'\Omega$ 是对楔或该区域交换子 Tomita 算子的核，得到 $(x,x^\flat)$ 在原 Tomita 图中。于是 $(x+x^\flat)/2,(x-x^\flat)/(2i)$ 是局域实向量，平移光滑且翻号偶。扣去各自真空后，08 的估计可用于这两枚实向量，各自范数由两次能量上盖控制。该论证逐纤维使用，不对两个可能无界的算子取无条件乘积闭包。

在 $H>\sqrt\varepsilon$ 上，$p_+\le\varepsilon$ 使物理空间方向落在 $-x$ 附近长 $O(\varepsilon^{1/4})$ 的弧内。按 02 的角窗估计，用原 $Z$ 和一次空间转动导数得到 $C\varepsilon^{1/8}$，转动导数只作用于两枚原窗。合得 (3)，可取更小固定 $c$。将两窗一起平移任意距离不影响左端。

## 缩回一枚角片

按[窄波包推进](narrow.md#窄窗推进)作动量层 $L_1,L_2$ 的分割，先看正 $x$ 两窗，取
$$
                   L_1,L_2\le J^{\eta/4}.
$$
其余部分的二次波范数为 $O_N(J^{-N})$，由该页任意次的层衰减给出。在 $(p_+,Tp_-,\sqrt T p_y)$ 的变后坐标，两枚窗各为 $T^{-1/2}$ 乘一份
$b(p_+,p_-,p_y/\gamma)$，$\gamma=\sqrt T/J$。此时支撑还满足 $p_+\ge c_0>0$，因为原空间频率第一分量在正紧段，而时间频差 $O(J^{\eta/4}/T)$。这里及下文可以只取充分大 $J$。将这两枚变后窗分别按物理横向位置单位宽分割成 $F_i,G_j$，保留[横轴四点](narrow.md#横轴四点)中各块的系数 $\gamma(1+\gamma|i|)^{-N}$。该分割没有改变 $p_+$ 方向的支撑，所以 $\Theta(F_i)^*\Omega=0$。

若 $|i-j|$ 大，$\Theta(F_i)^*\Theta(G_j)\Omega$ 在扣除各自系数后为任意次幂小。确实用刚才的真空消失将其写作交换子，在每个中心截到间距的 $1/10$ 倍，截后类空分离，误差由能量界给出。另由 (3)，把两窗同时平移到 $i=0$ 后，小 $p_+$ 端至多多付 $1+|i-j|$ 的固定多项式。取两界的平方根乘积，并把 $|i-j|$ 的衰减预取足够多，得
$$
 \|\mathbf1_{p_+\le\varepsilon}(1-P_0)\Theta(F_i)^*\Theta(G_j)\Omega\|
  \le C\,\varepsilon^{c/2}\gamma^2
            (1+\gamma|i|)^{-2}(1+|i-j|)^{-2},
$$
这里略去动量层的[可和半范数系数 (4)](narrow.md#窄窗推进)。对两位置求和只花 $O(1/\gamma)$。因伸缩推进不改变 $p_+$，乘回 $T^{-1}$ 并求和得
$$
       \|\mathbf1_{p_+\le\varepsilon}(1-P_0) A_T^*\widetilde A_T\Omega\|
               \le C \delta T^{-1/2}\varepsilon^{c/2}
                                                   +O_N(J^{-N}).   \tag{4}
$$

另一方面，负向波的单应力真空输入满足 $p_+\le C(L/S+k_y^2)$。两枚负向波可先将 $|k_y|>J^{-1+\eta/8}$ 的部分删去，误差任意幂小，因对 $h(Jk_y)$ 的自身归一化参数仅使用有限次导数及任意次衰减。两层也只保留 $L_1,L_2\le J^{\eta/4}$。于是 $B_S^*\widetilde B_S\Omega$ 除任意幂小的余项外支在 $p_+\le C J^{-3\eta/4}$，这里两份薄层的转移都用绝对值。将此值代入 (4)，用[窄窗二次上盖](narrow.md)即得 (1)，从而也得 (2)。

## 失效项

本页只控制在两份乘积**可以实际类空交换以后**出现的交叉项。不同时间符号的交叉范数未必允许这样的交换。又在 $T$ 有界或 $T\gtrsim J^2$ 的端段，证明所用的统一正幂会失去。因此尚不能从 (2) 中直接扣去每个二幂块上的两份真空范数。
