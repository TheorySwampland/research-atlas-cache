# 直接数天球能量支撑的点

ising-max-03，Lacia。用[天球代数 (1)](sky.md)、[互补角区](separate.md)及所列逐切线候选输入。只在整锥标准部分工作，$N=E\mathcal M(V_+)E|_E$，$\Omega$ 为标准向量。$U_f=\exp(i\mathcal E(f))$，$\nu$ 表角能量的共同谱测度值，每个谱点是一份正测度。下文 $\#_I$ 数的是 $\operatorname{supp}\nu$ 在弧 $I$ 内的不同方向个数，单点能量无论大小都只算一次。为免外部支撑在端点聚集，统一只数弧的**内部**。整圆照常，$\#=0$ 对应真空。连续能量或无限多方向均读无穷。固定角上的质量在算子意义下为零，故有限个分隔点处的聚集不会把一份无限支撑误当有限支撑。文中允许 $I$ 为有限个闭弧的并，计数沿各弧内部分开。

## 概率保留

对于 $0\le z<1$，在 $N$ 和 $N'$ 上各有保幺、保真空、正规完全正映射 $D_{I,z}$，满足
$$
   \boxed{\qquad D_{I,z}(X)\Omega=z^{\#_I}X\Omega,\qquad
             D_{I,z}D_{I,w}=D_{I,zw} .\qquad}                      \tag{1}
$$
约定 $0^0=1,\ z^\infty=0$。实 $z\uparrow1$ 的极限在真空腿上是投到 $\#_I<\infty$ 的投影，映射为保持真空的条件期望。此处没有断言该投影为一。

取网格趋零的逐次细分，在 $I$ 内的各格独立以概率 $z$ 保留。对 $N$ 或 $N'$，记 $E_K$ 为投到支撑全部在闭集 $K$ 上的代数的条件期望，真空腿为 $P_K$。不同 $K$ 的条件期望可交换，乘积为交的条件期望，用真空腿和分离性即可。取 $K$ 为外部及全部保留闭格。平均等于逐格相乘
$$
        \prod_{B}\big(E_{B^c}+z(1-E_{B^c})\big),                    \tag{2}
$$
此处 $B$ 为网格小弧的开内部。真空腿乘子为 $z^{n}$，$n$ 为能量正的开格数。几乎处处没有能量落在可数分隔点集上，故 $n$ 不降趋于 $\#_I$。有界收敛给真空腿的范数极限。由分离性，算子弱极限唯一，伴随同样成立。保幺和完全正传给极限，正规性由保持忠实真空态得到。实 $z\uparrow1$ 同理。后一映射幂等且保忠实态，Schwarz 不等式在任一固定元及其伴随上必取等，故固定元组成代数并有双模性质。所有这些映射与模群相容。

## 四阶估计

给一般标准对 $(\mathcal A,\Omega)$ 及保持真空的正规条件期望 $F$。要求它在真空腿上由约化模群的投影实施。写
$$
   L(X)=\Delta^{1/4}X\Omega,\qquad
   n_4(X)=\|L(X^*X)\|^{1/2},\qquad j(X)=JXJ .
$$
则
$$
 \boxed{\qquad n_4(FX+z(X-FX))\le n_4(X)
                            \quad (z\in\mathbb C,\ |z|\le1/10).
        \qquad}                                                     \tag{3}
$$
不需要真空态为迹。说明复参数的原因是要从任意多格的 (2) 取同一个固定次数，而逐格估计时不能承担与格数有关的常数。

令 $Y=FX,\ Z=X-Y,\ B=L(Y^* Z+Z^*Y),\ C=L(Z^*Z)$。由 Tomita 公式
$$
    \langle L(A),L(D)\rangle=\omega(A^*j(D^*)),\qquad
       J L(A)=L(A^*).
$$
于是
$$
    h=\langle L(Y^*Y),C\rangle=\|Y j(Z)\Omega\|^2
                                   =\|Z j(Y)\Omega\|^2\ge0 .
$$
$L(Y^*Y)\perp B$ 由双模性。故精确有
$$
               n_4(X)^4=n_4(Y)^4+2h+\|B+C\|^2.
$$
又
$$
  |\langle L(Y^* Z),L(Z^* Y)\rangle|\le h,\qquad
  |\langle B,C\rangle|\le 2\sqrt h\,\|C\| .
$$
第一式是 $Z j(Y)\Omega$ 和 $Y j(Z)\Omega$ 的配对。第二式的一半由 $Z j(Z)\Omega$ 和 $Y j(Z)\Omega$ 配对，另一半取共轭。于是 $\|C\|\le\|B+C\|+2\sqrt h,\ \|B\|\le2\|B+C\|+2\sqrt h$。写 $B_z=L(zY^*Z+\bar z Z^*Y)$，有
$\|B_z\|^2\le |z|^2(\|B\|^2+4h)$。故
$$
    n_4(Y+zZ)^4-n_4(Y)^4
       =2|z|^2h+\|B_z+|z|^2 C\|^2
       \le 2h+\|B+C\|^2
$$
于所取小圆盘成立。还要用
$$
       \|L(A^*D)\|^2
         =\langle D j(D)\Omega,A j(A)\Omega\rangle
         \le n_4(A)^2 n_4(D)^2 .                                   \tag{4}
$$
其中 $n_4(A)^2=\|A j(A)\Omega\|$。内积一律右线性。

## 能以真空二次范数测试的稠密向量

记 $P_{I,k}=\mathbf1_{\#_I=k}$，$k$ 为任意固定非负整数。对 $N'$ 取整模解析有界元 $Y,Z$，模群记 $\sigma_t=\Delta^{it}(\cdot)\Delta^{-it}$，在本节 $\Delta$ 为 $N'$ 的模算子。令
$$
            v=P_{I,j}Y\Omega,\qquad w=P_{I,k}Z\Omega.
$$
则对全部 $A\in N$，
$$
  \boxed{\qquad
      |\langle v,A w\rangle|
       \le 10^{j+k}
       n_4(\sigma_{-i/4} Z)\,n_4(\sigma_{i/4}Y)\,\|A\Omega\| .
           \qquad}                                                  \tag{5}
$$
$Y,Z$ 可取沿模群的 Gaussian 磨光，故这样的 $v,w$ 分别在指定次数的空间中稠密。允许在 $I$ 的补集仍有任意天球支撑。

证明时，在有限表 (2) 取多项式的 $j$ 次系数 $Y_j$ 及 $k$ 次系数 $Z_k$，均属 $N'$，伴随也按相同次数取系数。这些元的算子范数不必一致。每个角条件期望与模群对易，故保整模解析和相应的复模移位。在任一有限表，用 (3) 逐个作用于 $\sigma_{-i/4}Z$ 和 $\sigma_{i/4}Y$，两份独立变量取半径 $1/10$。由 (4) 再对两个圆周系数取积分，得
$$
 \|Z_k^*Y_j\Omega\|
   =\|L((\sigma_{-i/4}Z_k)^*\sigma_{i/4}Y_j)\|
   \le 10^{j+k}n_4(\sigma_{-i/4}Z)n_4(\sigma_{i/4}Y).
$$
等号用了 $\Delta^{1/4}\sigma_{i/4}(B)\Omega=B\Omega$，实模群的号可据此检查。由
$\langle Y_j\Omega,A Z_k\Omega\rangle=\langle Z_k^*Y_j\Omega,A\Omega\rangle$
得有限表上盖。真空腿的次数投影强趋于上述 $P_{I,j},P_{I,k}$。只对固定有界 $A$ 取向量极限就得 (5)。相同证明允许每格另乘常数 $|c_B|\le1$，或在数次投影前先施任意其它角条件期望，此时两个 $n_4$ 的共同上盖不增加。
