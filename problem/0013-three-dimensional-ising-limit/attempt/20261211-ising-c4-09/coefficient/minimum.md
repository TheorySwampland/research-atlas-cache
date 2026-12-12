# 正实场下任意虚部的磁化实部下界

任意有限零场铁磁二体 Ising 图，键有限。写 $Z(z)=E_0 e^{z\cdot\sigma}$，$a_i(z)=\partial_i\log Z(z)$，$\Gamma_{ij}(z)=\partial_j a_i(z)$。对 $h\ge0$、$u$ 任意实向量，若 $Z(h+\mathrm i u)\ne0$，则
$$
                   \boxed{\quad
        \Re a_i(h+\mathrm i u)\ge a_i(h)\quad(i\in G).
                   \quad}                                         \tag{1}
$$
没有首根限制。尤其对固定任意 $u$，
$$
                     h\longmapsto
             |E_h e^{\mathrm i u\cdot\sigma}|
      \quad\text{在非负锥上逐坐标非减}.                             \tag{2}
$$
本稿沿用 [相位比较中的增键二阶算子](../tube.md#切向二阶公式)，证明本身只需多变量 Lee–Yang 的两条有限图输入及零场正关联。

## 归纳与一枚实场

在连通图上，若 $\Re z\ge0$ 且至少一站实部严格正，则 $Z(z)\ne0$ 且 $\Re a_i(z)\ge0$。见 [Lee–Yang 输入](../tube.md#有限图输入)。按站数和实场非零坐标数归纳，各分量分别证明。全零实场时两边均零。记 $m_i(h)=a_i(h)$。连通、键及场均有限时 $\Gamma_{ij}(h)>0$。例如双流删图在实场下给出严格正项之和，见 [删图式 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md)，零场 $G_{ij}>0$ 只需一条正键路径。同站是单自旋方差。

实场仅在 $j$ 上非零。置 $s=\tanh h_j$，$M=E_0\cos(u\cdot\sigma)$，$H_l=E_0[\sigma_l\sin(u\cdot\sigma)]$，$P_{ij}=E_0[\sigma_i\sigma_j\cos(u\cdot\sigma)]$。有
$$
 \Re a_i(h+\mathrm i u)
       = \Re\frac{\mathrm i H_i+s P_{ij}}{M+\mathrm i s H_j}
       = s\,\frac{M P_{ij}+H_i H_j}{M^2+s^2 H_j^2},
 \qquad m_i(h)=sG_{ij}.                                            \tag{3}
$$
$s=1$ 对应钉正 $j$，余图每分量均得一枚正实场，故分母非零。若 $i=j$，钉正磁化为一。否则由小图归纳，(3) 在 $s=1$ 时至少为 $G_{ij}$。分子括号非负，减小 $s$ 只使分母变小，故 (1) 成立。单站也由此处理。

## 两枚实场与增键

设 $h_j,h_k$ 严格正，$j\ne k$。固定其余实场，使键 $J_{jk}=t$ 从原值 $t_0$ 非减，可以从零开始。记
$$
        D=m_i(h)-\Re a_i(h+\mathrm i u).
$$
反设有某初始实场和虚部给 $D>0$。在 $\{t\ge t_0,\ h_j,h_k\ge0\}$ 及全部相位 $u$ 上优化。磁化对各相位均为 $\pi$ 周期，可在紧的环面上取值。下面说明可截到一个紧盒，使初始值的一半以上的最大点避开所有边界，唯可在 $t=t_0$。

* $h_j$ 或 $h_k$ 到零时用实场支撑归纳。若全部实场趋零，$\Re a_i\ge0$，而 $m_i(h)\le\sum_l h_l$，故 $\limsup D\le0$。此时无需在零点定义磁化。
* 若有实场坐标趋于 $+\infty$，钉正所有这样站。在 $t$ 有界时直接归结到小图。否则先按下面的合并说明理解该极限。删去钉站后的每一余分量均邻接钉站，故余分量实际配分非零。
* $t\to\infty$ 时合并 $j,k$，它们的实部相加，虚部也相加。合并图的站数严格减少。有无穷大实部的站同时钉正。若无钉站且实场未全趋零，合并图连通且有正实部，实际配分仍非零。

为核对多个参数同时无穷的极限，可把未归一自旋和乘 $e^{-t-h_j-h_k}$。自旋表逐项收敛，不满足合并或钉正要求的项趋零，其余按有限的旧键和余下场取值。取子列使全部相位收敛，余图配分非零保证两份磁化均收敛。故除全零实部的特殊情形外，各边界上有 $D\le0$ 或 $\limsup D\le0$。初始正值的一半以上的超水平集因而包含在某个有限盒 $t_0\le t<T,\ \eta<h_j,h_k<R$ 内，其中 $\eta>0$。下文在其闭盒优化。

## 二阶公式

对当前点取
$$
       r=\Gamma_{ik}(h)/\Gamma_{ij}(h)>0,\qquad
       L=\tfrac12(r\partial_{jj}-2\partial_{jk}+r^{-1}\partial_{kk}),
$$
偏导对实场求，$r$ 在该点视为常数。直接由配分对 $t$ 的导数和 $\sigma_j^2=\sigma_k^2=1$，
$$
 (\partial_t+L)a_i
      =(a_k-r a_j)\Gamma_{ij}
                +(a_j-r^{-1}a_k)\Gamma_{ik}.                      \tag{4}
$$
实际上 $(\partial_t+L)\log Z$ 除去与场无关的常数后为 $a_j a_k-(r a_j^2+r^{-1}a_k^2)/2$，再对 $i$ 求导。$i=j$ 或 $i=k$ 也适用。由 $r$ 的选择，(4) 对实场参考侧为零。

在 $D$ 关于相位取极大点处，$\Im\Gamma_{ij}(h+\mathrm i u)=\Im\Gamma_{ik}(h+\mathrm i u)=0$。设 $x_l=\Re a_l(h+\mathrm i u)$，$d=(x_k-r x_j,x_j-r^{-1}x_k)$，$\nabla$ 只取 $j,k$ 两个实场坐标。此时 (4) 给
$$
                    (\partial_t+L)D=d\cdot\nabla D,                \tag{5}
$$
因为 $d\cdot\nabla m_i=0$。在上述有限闭盒上 $r$ 有正下界及有限上界，$d$ 有界。故可取 $K>0$ 使 $\psi=e^{K h_j}$ 满足 $L\psi-d\cdot\nabla\psi>0$。

取充分小 $\epsilon>0$，$D+\epsilon\psi$ 在闭盒的最大点只可能碰到 $t=t_0$ 这一面，各相位仍在极大点。此时 $(\partial_t+L)(D+\epsilon\psi)\le0$，包括右导数，且 $\nabla(D+\epsilon\psi)=0$。由 (5) 同一左边等于 $\epsilon(L\psi-d\cdot\nabla\psi)>0$，矛盾。完成归纳。

## 推论

对 $\log|E_h e^{\mathrm i u\cdot\sigma}|$ 求实场偏导正是 (1) 的两边之差。沿非负锥内的有序线段积分，先使所有坐标严格正，再取连续极限即得 (2)，允许端点配分为零。对固定有限支撑窗按自由耗尽传递，再对实 Schwartz 站窗沿题定磁单位传至实际切线，使用有限维整函数和一阶导数的共同收敛。在 (1) 只在极限分母非零处取值。由 (2) 和正实部 Hurwitz，在任一非负非零方向 $h$ 上，若考察的虚部 $u$ 允许被 $h$ 的正常数倍支配，则分母不为零。具体可在 $Z(z h+w u)$ 的实部严格处于这两方向生成的正锥内部的连通域中使用 Hurwitz，域内含纯实倾斜，排除恒零情形。

## 有号实场的模上盖

对任意两枚实背景 $H\ge |h|$ 逐站成立，任意实虚窗 $u$，有
$$
        \boxed{\qquad
               |E_h e^{\mathrm i u\cdot\sigma}|
                     \le |E_H e^{\mathrm i u\cdot\sigma}| .
               \qquad}                                            \tag{6}
$$
实场与虚窗各自允许任意符号。加一枚自由鬼站，以非负键 $(H-h)/2$ 接到原图，并在原图加非负实场 $(H+h)/2$。鬼站的实场取零，虚部 $s$ 自由。鬼站两条件的未归一贡献正比于
$$
               e^{\mathrm i s} Z(H+\mathrm i u),\qquad
               e^{-\mathrm i s} Z(h+\mathrm i u).
$$
若两者同为零，结论已得。否则选 $s$ 使两者同相，零项无须考虑。此时分母非零。鬼站的复磁化实部就是两模之差除以两模之和，(1) 给其至少为 $(Z(H)-Z(h))/(Z(H)+Z(h))$。清分母即得 (6)。按自由耗尽及格胞积分传至原格和实际切线的指数倾斜，保持逐点模序。取 $u=\epsilon w$ 后令 $\epsilon\to0$ 得到实倾斜协方差的矩阵序，参见 [t13s 谱稿](../../20261211-tangent-uniqueness/scale/spectrum.md) 对该二阶结论的既有推导。

## 全虚部的 Rayleigh 下界

在 (1) 中取 $h=t e_j$，若 $M(u)\ne0$，在 $t=0$ 两边同为零。取右导数得到
$$
           C_{ij}(u):=\Gamma_{ij}(\mathrm i u)\ \ge\ G_{ij} .
$$
这里是逐项不等式。乘分母平方并连续延拓到零点，得
$$
        \boxed{\quad M(u)P_{ij}+H_i H_j\ge G_{ij} M(u)^2 .\quad}     \tag{7}
$$
其中 $P_{ij},H_i$ 见 (3)。此式对两枚非负探测窗作线性组合后也可直接传至实际切线。若为两站单边图、$u=(\pi/2,\pi/2)$，有 $C_{11}=C_{22}=1$ 且 $C_{12}=1/G_{12}$，故不能把整个虚部空间的结论加强到矩阵序。另在 $M(u)=0$ 时 (7) 的右边为零，不能取代 [严格 Rayleigh 稿](../../20261211-tangent-uniqueness/field/rayleigh.md) 的正下界。
