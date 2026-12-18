# 两个分离小窗的有限 Ward 检验

本页给出[实际步骤 (7)](rigidity-actual.md)与[有限阶固定点 (3)](rigidity-jet.md)中同一矩阵互易性的检验。只用两枚分离小窗和有限多次方向导数。代数消元不需要球面配分函数、点值、正则化积分或任意阶磁矩的 Ward 律。**所需的两个标记是分块微分的中心方向**。普通磁场在取等点已满足的 Ward 律没有直接给出这两个标记。

## 配对

取支撑紧且互离的非负非零光滑实函数 $\chi,\psi$。把 $\phi(x)\theta(y)$ 简记为 $\phi\otimes\theta$，令

$$
     a=\chi\otimes\psi+\psi\otimes\chi,\qquad
              h(x,y)=|x-y|^2 a(x,y).
$$

$K$ 是在下文有限组测试的线性张成上取 $m\times m$ 矩阵的线性泛函。若从双线性配对 $K[\phi,\theta]$ 出发，只需把所有积测试逐项代入。设 $K[P(y,x)]=K[P(x,y)]^{\mathsf T}$。记 $H=K[h]$，它对称。若在基点有

$$
       K_0[\phi,\theta]=H_0\iint |x-y|^{-6}\phi(x)\theta(y)\,dx\,dy
$$

且 $H_0$ 正定，则 $K_0[h]$ 是 $H_0$ 的严格正常数倍。这里只对分离支撑求普通积分。只需 $H$ 接近 $K_0[h]$ 就有统一的正定下界。甚至可以直接取 $H$ 的正定性为输入。

## 十项消元

令 $\lambda_V=\operatorname{div}V/3$，定义

$$
 \mathcal L_V P=V(x)\cdot\nabla_x P+V(y)\cdot\nabla_y P .
$$

取矩阵 $D$，用同一个 $K$ 计算每个测试上的余项

$$
 \mathcal E_V(P)=K[\mathcal L_V P]
               +D^{\mathsf T}K[\lambda_V(x)P]+K[\lambda_V(y)P]D .
                                                                    \tag{1}
$$

这里 $K$ 按源变分的密度约定。若两个槽还各有同一标量权重，令 $D$ 加标量矩阵即可，下面的差不变。取下表的十个欧氏共形生成元。$e_j$ 为坐标单位向量，$1\le j\le3$，转动中 $j<k$。

| $V(z)$ | $\lambda_V(z)$ | $c_V(x,y)$ |
| --- | --- | --- |
| $e_j$ | $0$ | $\lVert x\rVert ^2y_j-\lVert y\rVert ^2x_j$ |
| $z_k e_j-z_j e_k$ | $0$ | $2(x_j y_k-x_k y_j)$ |
| $z$ | $1$ | $\lVert y\rVert ^2-\lVert x\rVert ^2$ |
| $2z_j z-\lVert z\rVert ^2e_j$ | $2z_j$ | $x_j-y_j$ |

**恒等式。** 对任意这样的 $K,D$，

$$
           \boxed{\displaystyle
           \sum_V \mathcal E_V(c_V a)=D^{\mathsf T}H-H D .}           \tag{2}
$$

确实，固定参数 $x,y$，以 $z$ 为变量，直接展开有

$$
   F_{x,y}(z)=\sum_V c_V(x,y)V(z)
      = |z-y|^2(z-x)-|z-x|^2(z-y).
$$

$F_{x,y}(x)=F_{x,y}(y)=0$，而 $D_zF_{x,y}(x)=|x-y|^2\,1$，$D_zF_{x,y}(y)=-|x-y|^2\,1$。因此

$$
    \sum_V c_V\lambda_V(x)=|x-y|^2,\qquad
    \sum_V c_V\lambda_V(y)=-|x-y|^2 .
$$

对恒为零的 $F_{x,y}(x)$ 取 $x$ 的散度，再对恒为零的 $F_{x,y}(y)$ 取 $y$ 的散度，相加给

$$
  \sum_V\big(V(x)\cdot\nabla_x c_V+V(y)\cdot\nabla_y c_V\big)
           =-\operatorname{div}_zF_{x,y}(x)
                -\operatorname{div}_zF_{x,y}(y)=0 .
$$

$\mathcal L_V$ 落到 $a$ 上时系数本就为零，故 $\sum_V\mathcal L_V(c_V a)=0$。把这三式代入 (1) 得 (2)。各 $c_V$ 在每个变量分别至多二次，因而 (1) 的测试只需把每个窗乘至多二次的单项式，再按所列生成元微分或乘局部尺度因子。没有把依赖 $x,y$ 的 $F$ 直接当作同一个全局 Ward 变换。

## 传到一步

设 $\tau=\log b$。若 $B=e^{\tau D}$，则

$$
 H B-B^{\mathsf T}H
       =\int_0^\tau e^{sD^{\mathsf T}}
               (H D-D^{\mathsf T}H)e^{(\tau-s)D}\,ds .              \tag{3}
$$

由 $e^{sD^{\mathsf T}}H e^{(\tau-s)D}$ 求导得。矩阵 $B$ 充分靠近恒等时，可直接令 $D=(\log B)/\tau$。在[实际步骤](rigidity-actual.md)中取 $r_i=\|q_{i+1}-q_i\|$，若上述 $D_i$ 有界、$H_i=K_i[h]$ 有一致的正定下界与上盖，则只需要

$$
        \left|\sum_V\mathcal E_{V,i}(c_V a)\right|
                         +|(K_{i+1}-K_i)[h]|\le C r_i .            \tag{4}
$$

可以分别给十个余项上盖，也可只控制总和。这就给出 $|H_i B_i-B_i^{\mathsf T}H_i|+|H_{i+1}-H_i|\le C' r_i$。$B_i$ 也可只满足 $|B_i-e^{\tau D_i}|\le C r_i$。读出 $L_i$ 与 $B_i$ 要用同一坐标，具体见[实际步骤 (7)](rigidity-actual.md)。

在[有限阶固定点](rigidity-jet.md)的 $R_n$ 上，(2) 仍是线性恒等式。若 $B_n$ 常数项为恒等，则 $\log B_n$ 由有限和给出。(1) 的十个余项为零时，$H_nD_n=D_n^{\mathsf T}H_n$，逐次乘幂得 $H_nB_n=B_n^{\mathsf T}H_n$，不需矩阵积分。只在常数项用 $K_0[h]$ 正定。

## 若从旧的源流取得标记

说明 (1) 的号数以及它与[旧源流](../../20261211-ising-c4-07-radial-comparison/sphere/change.md)的关系。以下是对已有输入的条件推论。假定有球面上的形式泛函 $W$ 及源流 $B_t$，其生成元为 $\beta$，且

$$
                W(u)=W(B_{\log\Omega_g}(u\circ g))
$$

对球面 Möbius 变换成立。设在 $R_n$ 中取到 $\beta(c)=0$ 的常源 $c$。若只有 $B_\tau(c)=c$ 且 $\beta$ 无一次项，这也给出 $\beta(c)=0$。确实 $B_\tau(c)-c=(\int_0^\tau DB_s(c)\,ds)\beta(c)$，括号内常数项为 $\tau$ 倍恒等。令 $D=D\beta(c)$。由于源变换固定 $c$，其微分为 $e^{(\log\Omega_g)D}$。对分离测试求混合二次导数，变换本身的二次项同点相乘而为零，故只剩 $D^2 W_c$ 的两个一阶标记。对无穷小变换即得 (1) 余项为零，暂以球面局部尺度因子计算。

为在欧氏坐标使用上表，从立体投影 $\kappa$ 写 $\kappa^*ds_{S^3}^2=k(x)^2 dx^2$。把欧氏测试 $\phi(x)$ 在球面上写成 $\widetilde\phi(\kappa x)=e^{-(\log k(x))D}\phi(x)$，避开投影极点。无穷小尺度因子是 $\lambda_V+V\log k$，多出的部分和微分 $\widetilde\phi$ 的部分相消。因此 $K[\phi,\theta]=D^2 W_c[\widetilde\phi,\widetilde\theta]$ 的矩阵满足欧氏 (1)。基点二点密度为 $|x-y|^{-6}$ 乘内积，来自[插入 (1)](../../20261211-ising-c4-07-radial-comparison/sphere/insertion.md)。这给 (2)–(3) 的固定环版本。仍需由实际图表得到相容的两个标记，或接上[固定环 (6)](rigidity-jet.md)的条件。十项消元本身没有证明这种相容性。
