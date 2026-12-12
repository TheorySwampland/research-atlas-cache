# 预解差导数在磁权下的符号

核验 05 的[实预解窗 (1)–(6)](../../20261211-ising-c4-05/energy/resolvent.md)、[原点极限 (1)–(5)](../../20261211-ising-c4-05/energy/origin.md)及[预解差 (1)、(5)、(6)](../../20261211-ising-c4-05/energy/transfer.md)。本页采用这些稿的候选输入，并采用[磁权平均 (1)–(2)](../light/magnet.md)、02 的[Mellin 平方差 (1)–(2)](../../20261211-ising-c4-02-entropy/mellin.md)。这里只复算单磁压缩一侧，未从原格重证真面梯度和高频极限。

## 微分的号

固定实际切线 $X$。用 $A_X=J_X^*\Lambda_X^2 J_X$、$d_q=N^2+q$、$f_q=d_q^{-1}$、$q>0$，写
$$
 \begin{aligned}
      B_X(q,N)&=-8N^2 f_q-d_q^2 A_X f_q,\\
      D_X(q)&=\int |\partial_N f_q|^2\,d\rho_X
                               -\|\Lambda_X J_X f_q\|^2,\\
      I_X(q)&=\int f_q^3\,\partial_q B_X(q,N)\,d\rho_X .
 \end{aligned}
$$
导数作用于 $B_X$，不作用于其前的权。直接有
$$
 \boxed{\quad
      I_X(q)=8\int N^2 f_q^5\,d\rho_X
                 -\langle f_q^2,A_X f_q\rangle
             =-\tfrac12 D_X'(q).
 \quad}                                                            \tag{1}
$$
确实微分 $-d_q^2 A_X f_q$ 给 $-2d_q A_X f_q+d_q^2 A_X f_q^2$，乘权后两项用一次对称性。微分 $D_X$ 则用闭图上的 $J_X f_q$ 及其导数。按[磁谱系数的图估计](../light/wave.md#收敛和解析性)，在 $q$ 的正紧段每一固定阶导数的所需范数均一致有界，可以在磁权积分下微分。$I_X(1)\le0$ 正是 05 的充分条件之一，原点稿的 (5) 则对应 $D_X(1)\le0$。由同一伸缩及 $D_X(\infty)=0$，前一条件若在每条实际切线上成立，确实可得后一条件。

## 精确的平均

令 $\pi$ 为任一磁权概率，量纲 $d=1/2+\delta$，$0<\delta<1/4$。令 $\mathcal D(\xi)$ 为[磁权稿](../light/magnet.md)中增广网上的 Mellin 损失。则有
$$
 \boxed{\begin{aligned}
       \int D_X(q)\,d\pi &= C_\pi q^{\delta-3},\\
       \int I_X(q)\,d\pi &= \frac{3-\delta}{2}\,C_\pi q^{\delta-4},\\
       C_\pi &= c_d^2\int_\mathbb R \mathcal D(\xi)
            \left|\Gamma\left(\frac{1+\delta-i\xi}{2}\right)
                  \Gamma\left(\frac{3-\delta-i\xi}{2}\right)\right|^2
                                       \frac{d\xi}{2\pi}\ \ge0 ,
 \end{aligned}}                                                     \tag{2}
$$
$c_d$ 采用 02 的[参考磁波 (2)](../../20261211-ising-c4-02-entropy/scalar.md#参考磁波)规范，即单磁谱平均为 $c_d^2 N^{2\delta-1}dN$。若 $\pi$ 支撑中有不按 $d$ 伸缩的切线，则 $C_\pi>0$。所以在这类支撑上，两项的平均符号都与待证的非正上界严格相反。此处是条件判断，不知道这类支撑是否存在。

证明。由[参考长度变换 (3)](../../20261211-ising-c4-02-entropy/scalar.md#参考磁波)，预解窗的参考长度波去掉 $c_d$ 后为
$$
         F_q(r)=\int_0^\infty e^{-qa}(2a)^{-\delta}
                                  r^{d-1} e^{-r^2/(4a)}\,da.
$$
其 $r^2$ 权范数平方为 $\int |\partial_N f_q|^2 N^{2\delta-1}dN$。例如先对热时 $a,b$ 的两波用 Gaussian 积分得到两边同为 $4ab\int N^2e^{-(a+b)N^2}N^{2\delta-1}dN$，再按预解参数叠加。真实长度波用同一嵌入，是各 $J_X f_q$ 的直积分，见[磁权稿的单向支撑](../light/magnet.md#单向支撑与涂抹)。故可对 $F_q$ 用 02 的 Mellin 平方差。其系数是
$$
 \int_0^\infty r^{1/2-i\xi} F_q(r)\,dr
      =2^{-i\xi}\Gamma\left(\frac{1+\delta-i\xi}{2}\right)
                \Gamma\left(\frac{3-\delta-i\xi}{2}\right)
                        q^{-(3-\delta-i\xi)/2}.
$$
先在 $\xi=0$ 取绝对值上盖即可换序。代入平方差给 (2) 首行及末行，微分并用 (1) 给次行。两个 Gamma 因子在实轴上均不为零。所说支撑条件下，02 的[对数下界 (1)](../../20261211-ising-c4-02-entropy/mellin.md)在增广网成立，或直接用[无零点稿 (2)](../midpoint/multiplier.md)，故为严格正。

## 如何质疑该符号

(1) 的符号不能通过将 $A_X$ 当作正算子直接取得。即使还能在磁质量上把它写成某个非负二阶微分算子，仍须证明它的导数系数不比参考值小。[两份径向变量的例子](spectator.md)保留长度双重对易子及位置剖面双重对易子，并有相同形式的原点高频极限，却给 $I(q)>0$。它未构造真面条件响应及其梯度。因而这只是对所用一组抽象输入的反例，不质疑 05 端从该符号到 Comparator C 的条件推理。
