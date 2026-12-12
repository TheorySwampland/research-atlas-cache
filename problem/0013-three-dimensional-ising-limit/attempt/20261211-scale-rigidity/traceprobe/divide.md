# 去掉一对虚零点后，磁预解是长度循环向量

固定[短长度标量](germ.md)的一枚实际切线及增广网。使用 t16w [磁质量与长度 (1)–(2)][mass]、[无零长度][zero]，02 [内部双交换子 (3)–(5)][internal]，08 [有限静止自旋初值 (1)–(4)][initial]和[普通纤维共线性 (1)][collinear]及各自候选前提。尤其保留 08 共线性稿中磁压缩、横位置的高质量控制、径向型、自由取等后的一维出射及 02 的增广整锥识别。没有假定单磁质量测度有密度。

## 一个长度条件

令 $\mathcal K_1=\operatorname{ran}J$ 为内部单磁空间，$H=M^2$ 为内部质量平方，$E_r=\mathbf1_{\Lambda\le r}$ 为真实长度谱。设 $\mathcal K_1$ 约化 $\Lambda$，写
$$
       U_z=J[(m^2+z)^{-1}],\qquad G_z=(H+z)^{-1},
                  \qquad z>0 .
$$
若存在一枚固定 $z>0$ 使
$$
      \boxed{\qquad
         (1-E_r)G_z E_r\mathcal K_1
                      \subset\mathbb C(1-E_r) U_z
                             \quad(r>0),
             \qquad}                                                \tag{1}
$$
则这枚实际切线的整场伸缩固定。只需在稠密的长度门槛上成立。条件 (1) 只涉及预解从短段到长段的一次作用。

### 从精确 Fourier 带取得 (1)

[精确支撑 (1)](recover.md)足够给出任意 $z>0$ 的 (1)。确实取偶 Schwartz 函数 $h$，其 Fourier 支在 $[-r,r]$。有
$$
                k(m)=\frac{h(m)-h(i\sqrt z)}{m^2+z} .
$$
分子同时在两个虚根处为零，故商是偶整函数。它在复平面有 $C_{h,z} e^{r|\Im m|}$ 的上盖，先除去根附近小圆盘，再用最大模。在实轴上为 $O((1+m^2)^{-1})$，故属 $L^2(d\rho)$。乘一枚 Fourier 支撑在 $[-\epsilon,\epsilon]$、零点值一的偶 Schwartz 窗，取固定窗的伸缩，可用移线得新函数属于 $\mathcal P_{r+\epsilon}^\circ$，并在真实范数中去窗。因此 $Jk\in E_r\mathcal K_1$。已证
$$
        (1-E_r)G_z Jh
                     =h(i\sqrt z)(1-E_r)U_z .
$$
在固定宽度内先取闭包，右侧只需使用一维空间闭。任意 $v\in E_r\mathcal K_1$ 在每个严格较宽带 $s>r$ 的闭包中，故 $(1-E_s)G_z v$ 与 $(1-E_s)U_z$ 共线。若 $(1-E_r)U_z\ne0$，二者强取极限仍共线；若为零，所有 $s>r$ 的右端已为零。由此得 (1)。

## 长度相位的弱极限

对任意 $z>0$，令 $V_t=e^{it\Lambda^2}$。有
$$
         \boxed{\qquad V_t^*G_z V_t\rightharpoonup0
                                \qquad(t\to+\infty).\qquad}         \tag{2}
$$
这一步无需单磁约化。证明只在相隔零端的紧长度段做。由 02 [内部双交换子 (3)–(5)][internal]，在
$\mathcal V=\operatorname{Dom}M\cap\operatorname{Dom}\Lambda$
的共同图上，
$$
     \langle M V_t k,M V_t y\rangle
      =\langle Mk,My\rangle+4t\,d(k,y)
                          +4t^2\langle\Lambda k,\Lambda y\rangle,   \tag{3}
$$
其中 $d$ 是连续型，$V_t$ 保持此域。取任意普通向量 $w$，光滑实窗 $\chi$ 紧支于正开长度轴，令
$$
        y_t=V_t^*\chi(\Lambda)G_z V_t w .
$$
$y_t$ 的普通范数和长度图范数有共同界。其 $V_t y_t$ 在质量图中一致有界，因为 $G_z$ 把普通空间送入质量一阶图，光滑长度乘子在该图有界。由 (3) 和 $|d(k,k)|\le\|Mk\|\,\|\Lambda k\|$ 得 $\|M y_t\|=O(1+t)$。故 $y_t/t$ 在共同图中有界，普通范数趋零，于是在共同图弱趋零。

对固定 $k\in\mathcal V$，(3) 取 $y=y_t$，除以 $t^2$。左侧为 $O_k(1/t)$，右边第一项同样，第二项由共同图弱收敛趋零。因此 $\langle\Lambda k,\Lambda y_t\rangle\to0$。这里 $\Lambda^2 y_t$ 有共同界且支在远离零的固定紧段，$\mathcal V$ 稠密，故 $y_t\rightharpoonup0$。由[无零长度][zero]，可按紧段穷尽测试槽，证明 (2)。

## 不同长度段的消去

设 $w\in\mathcal K_1$ 正交于所有有界 Borel 长度乘子作用到 $U_z$ 的向量。对任意不交的有序长度区间 $I<J$，用 (1) 于两者之间，有
$$
              \langle E(J)w,G_z E(I)w\rangle=0 .
$$
端点相接时用一侧取极限，$E(I)=\mathbf1_{\Lambda\in I}$。反向用自伴。于是对每个 $t$，
$$
                 \langle V_t w,G_z V_t w\rangle
                                   =\langle w,G_z w\rangle .
$$
事实上先用模一的区间阶梯相位，非对角块全消去，再强逼近 $V_t$。分点可全取在 (1) 成立的稠密集。由 (2) 得 $\langle w,G_z w\rangle=0$，$G_z$ 正且单射，故 $w=0$。结合约化便得
$$
             \boxed{\qquad
           \overline{\{f(\Lambda)U_z:f\text{ 有界 Borel}\}}
                                         =\mathcal K_1 .
                   \qquad}                                         \tag{4}
$$
这个推导没有从非对角核直接忽略长度对角上的算子。

## 从循环性到全场固定

$\mathcal K_1$ 本身是 08 [初值 (1)][initial]所需的闭空间，只有静止自旋零；$\Lambda^2 U_s\in\mathcal K_1$ 对每个 $s>0$ 成立，由单磁约化与预解的长度图上盖。因此 08 [普通纤维共线性][collinear]的前提成立。该稿所用 $C$ 的任一紧长度截断都在 $\mathcal K_1$，因为它是 $U_s$ 经归一化、长度截断后的强极限。记
$$
       w_0(r)dr=d\|E_r C\|^2,\qquad
       p(r)dr=d\|E_r U_z\|^2 .
$$
由[初值][initial]、[长度密度 (1)](../lacunary/density.md)及 08 共线性稿的正参数密度输入，前者与 Lebesgue 测度等价，后者对它绝对连续。由 (4)，在 $\mathcal K_1$ 的长度表示中每个非零纤维都是一维。故 $U_z=g(\Lambda)C$，其中 $g\in L^2(w_0\,dr)$。具体以 $U_z$ 为循环向量把 $\mathcal K_1$ 写成 $L^2(p\,dr)$，紧段上 $C$ 的代表 $c$ 满足 $|c|^2p=w_0$，故可取 $g=1/c$。这给 08 [普通纤维共线性 (1)][collinear]的等号。该稿把普通共线性提升为自由变分取等，再由[取等与固定 (1)](../lacunary/saturation.md)推出整场固定。

## 实际模型的判据

故对全部实际切线，[短长度标量 (1)](germ.md)是完整 C 的充分必要条件。正向依次用该稿、[精确支撑](recover.md)、本页 (1)–(4)，再由 07 [消漂移][drift]和原题[格距与混合矩量词][mesh]。反向由 C 给每条切线固定，该稿末段已得所需偶解析。这一判据无需预定维数、质量密度或纯幂归一。实际的局部偶解析仍待证。如果只假设光荷约化单磁，还缺 (1) 或其它足以推出循环性的条件。

[mass]: ../../20261211-conformal-locality/light/scalar.md
[zero]: ../../20261211-conformal-locality/midpoint/exclude.md
[internal]: ../../20261211-ising-c4-02-entropy/review/internal.md
[initial]: ../../20261211-ising-c4-08-even-spectrum/rotation/initial.md
[collinear]: ../../20261211-ising-c4-08-even-spectrum/charge/collinear.md
[drift]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[mesh]: ../../20261211-tangent-uniqueness/transport/mesh.md
