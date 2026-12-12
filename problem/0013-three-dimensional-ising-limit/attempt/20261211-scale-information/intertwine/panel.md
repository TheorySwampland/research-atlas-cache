# 沿厚板法向变化的相位

ising-c4-04，Lacia。使用[厚板 Gram (2)](slab.md)与[正交校正 (1)–(3)](rotation.md)。本页给定同一时刻两层的随机核，在整张动量球面附近校正布朗增量。以下估计不需要两层独立。

## 目标

用上两稿记号。取参考半径 $l$，两层参数 $t_Z,d_Z$ 使
$$
    H_Z(z,p)=e^{ip\cdot z}A_Z(z,p),\qquad
          E |H_Z(z,p)|^2=1\quad (|p|=l),\qquad
    G=\sum_{Z=X,Y} d_Z^{2+\delta}(1+r_{t_Z})^3 .
$$
取 $D$ 为长度 $2^N$、横截面边长 $R$ 的大块，按第一轴套叠二分。在各子块以 $\Gamma_R(l)$ 及两种符号的列
$$
                 R^{-1}H_Z(z,p_l^\pm(q))
$$
作[正交校正 (3)](rotation.md)。选择变换时均以当前子块中心为各列相位的原点，即将 $(X,Y)$ 两列同乘一个相位。共轭成对使这一步满足实形式的要求。记最后得到的 $L^2(D)$ 正交变换为 $T_D$，可复化作用。

再给任意测试半径 $h$，$h,l$ 同处一个固定正紧区间。取横向频率可测集 $J$，存在开集 $J'$，含 $\overline J$，其闭包在两半径的开圆盘内。设
$$
    |\sqrt{h^2-|q|^2}-\sqrt{l^2-|q|^2}|\le \alpha\qquad(q\in J'),
                         \qquad 0\le \alpha\le1 .
$$
令 $dq_*=(2\pi)^{-2}dq$。则
$$
 \boxed{
 \begin{split}
   \limsup_{R\to\infty} \ \frac{1}{|D|}\sum_\pm\int_J
      E\big\| H_X(\cdot,p_h^\pm(q))-T_D H_Y(\cdot,p_h^\pm(q))
                                              \big\|_{L^2(D)}^2\,dq_*
      \le C_\delta G (\alpha+2^{-N}).
 \end{split}}                                                       \tag{1}
$$
极限在每个固定 $N$ 作，常数不依赖 $N$ 和各频集的厚度。这里 $T_D$ 只按参考球面的列选择，测试球面不需另配时。

## 任一层的块常数系数

记 $U_B^Z$ 为各子块 $B$ 的参考列算子，为方便比较都用同一总原点定相位。取某一固定层 $j\le N$，长 $L=2^j$。各该层子块 $B$ 上给定对角矩阵 $a_B$，任意复数项，$\|a_B\|\le A$。令 $W_Z$ 为把各 $U_B^Z a_B$ 按块叠成的大块列算子。则
$$
          \limsup_{R\to\infty}
                 |D|^{-1} E\| W_X-T_D W_Y\|_{\rm HS}^2
                                  \le C_\delta A^2 G/L .            \tag{2}
$$
确实，若只变换到第 $j$ 层，用[正交校正 (3)](rotation.md)和[厚板 (2)](slab.md)逐块相加即得。以下说明再往后的代价。对每个 $B$，将 $U_B^Y$ 替换成 $\sqrt{L}$ 乘等距嵌入 $S_B$，仍右乘 $a_B$，合并为 $\widetilde W_Y$。由[正交校正 (1) 的证明](rotation.md#一步)，替换的一次总费用也满足 (2) 右侧的平方上盖。比较两种变换作用于 $W_Y$ 的差时，替换误差只须支付两次，因两种变换均为正交算子。

在任一长度 $K>L$ 的大子块 $B'$ 内，$\widetilde W_Y$ 的限制有算子范数至多 $\sqrt K A$。这是因为 $K/L$ 枚不交小块的平方范数相加，各块上界为 $L A^2$ 乘输入平方。经过前面所有尚未出 $B'$ 的正交变换，这个上界不变。故在长度 $K$ 的一层应用 $Q_{B'}-I$ 的 Hilbert–Schmidt 费用平方至多为 $K A^2\|Q_{B'}-I\|_{\rm HS}^2$。由[正交校正 (3)](rotation.md)第二式，除以 $|B'|$ 取期望，再令 $R\to\infty$，上盖为 $C_\delta A^2 G/K$。各层的平方根沿二幂求和即得 (2)。这一步允许不同小块的各列系数都不同。

## 从参考半径移到测试半径

先对 $q\in J'\cap(2\pi/R)\mathbb Z^2$ 作离散比较。大块中心取零，以下超出 $J'$ 的列全部置零。用
$$
       \beta_q^\pm = \pm\big(\sqrt{h^2-|q|^2}-\sqrt{l^2-|q|^2}\big)
$$
表示法向频差。把测试列 $R^{-1} H_Z(z,p_h^\pm(q))$ 换成
$$
             R^{-1} e^{i\beta_q^\pm x}H_Z(z,p_l^\pm(q)).
$$
按单层行的一阶位移二次矩，$E|A_Z(z,p)-A_Z(z,p')|^2\le C d_Z^2 r_{t_Z}^2 |p-p'|^2$。因此上述替换的预期 Hilbert–Schmidt 误差平方除以体积至多 $CG\alpha^2$，这里列数至多 $CR^2$，$R$ 足够大。

对每一列的相位 $a(x)=e^{i\beta_q^\pm x}$，记 $a_j$ 为长度 $2^j$ 的区间平均。分解
$$
               a=(a-a_0)+\sum_{j=0}^{N-1}(a_j-a_{j+1})+a_N .
$$
第一项上界为 $\alpha$，只用两边原列的期望平方即可。最后一项用 (2) 和 $A=1$。中间每一项在第 $j$ 层分块常数，$A\le C\min(1,\alpha 2^j)$。由 (2) 平方根求和，有
$$
    \sum_{j=0}^{N-1}\min(1,\alpha 2^j)\,2^{-j/2}\le C\sqrt\alpha .
$$
故若 $V_Z$ 为上述离散测试列算子，已经得到
$$
         \limsup_{R\to\infty}|D|^{-1}E\|V_X-T_D V_Y\|_{\rm HS}^2
                            \le C_\delta G(\alpha+2^{-N}).          \tag{3}
$$

## 离散与连续的横向测试

写 $Q_R=[-R/2,R/2]^2$，对 $\nu\in(2\pi/R)\mathbb Z^2$ 记
$$
         b_\nu(q)=R^{-1}\int_{Q_R}e^{i(q-\nu)\cdot y}\,dy .
$$
按横向 Fourier 级数，$\sum_\nu|b_\nu(q)|^2=R^2$。对每个固定 $\zeta>0$，$R^{-2}\sum_{|\nu-q|>\zeta}|b_\nu(q)|^2\to0$，对 $q$ 一致，由两个一维 $\operatorname{sinc}$ 的平方尾和直接得。并且视 $b_\nu$ 为 $q$ 的函数，它们在 $L^2(\mathbb R^2,dq_*)$ 正交归一。

对每个固定 $N$ 及每层、每种符号，作替换
$$
 H_Z(z,p_h^\pm(q))\ \longmapsto\
     \sum_{\nu\in J'\cap(2\pi/R)\mathbb Z^2}
           b_\nu(q)R^{-1} H_Z(z,p_h^\pm(\nu)).
                                                                    \tag{4}
$$
预期 $L^2(D)$ 平方误差除以体积在 $R\to\infty$ 时趋零，对 $q\in J$ 一致。说明如下。在给定 $x$ 的横截面中，去掉横向波 $e^{iq\cdot y}$ 后的随机行记作 $a_Z(x,y;q)$。全部 $q$ 的两两协方差及均值均不依 $y$，由单层平移不变性。用同一联合分布的一份随机行 $a_Z(x;q)$ 代替，只计算平方误差的期望时不改变结果。故对 $y$ 作 Parseval 后，横截面平均误差恰为
$$
      R^{-2}\sum_\nu |b_\nu(q)|^2\,
              E|a_Z(x;q)-{\bf1}_{J'}(\nu)a_Z(x;\nu)|^2 ,
$$
在 $J'$ 外第二项取零即可。$|x|\le2^{N-1}$ 固定有界，单层行的位移矩给 $a_Z$ 在 $\overline {J'}$ 上的二次一致连续性，且 $\overline J$ 到 $(J')^c$ 有正距，由尾和得所说收敛。无须把横向场周期化。

两层均作 (4)，$T_D$ 的正交性使替换误差不放大。对 (4) 右侧的两份差在 $q\in J$ 积分，用 $b_\nu$ 的正交性上盖到全平面的积分，即 (3) 的离散平方费用。于是得到 (1)。
