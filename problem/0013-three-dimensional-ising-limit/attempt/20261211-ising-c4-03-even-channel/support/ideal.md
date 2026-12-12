# 任何非零局域左因子都不能恢复复端点

ising-03，Lacia。版本 1，2026-12-12 UTC。固定实际切线。采用[偏轴平面 (1)](plane.md)、[局域模稿 (1)、(4)、(6)](modular.md)、07 [平面可加性 (1)](../../20261211-ising-c4-07-radial-comparison/cone/slice.md#平面可加性)、t13v [中间 I 型因子 (1)](../../20261211-ising-kac-fold/modular/factor.md)与[菱形网 (5)](../../20261211-ising-kac-fold/modular/wedge.md)及相应候选输入。外响应 $H$ 中心化、平移不变，满足相容性及三次球界。翻号与转动对称均不需要。写 $\phi=\mathcal R_H$，以 $\mathfrak A=\bigcup_{R>0}\mathcal A_R$ 表有界局域算子的并，均取同一原点为中心并允许任意大半径。

## 结论

若有任意 $0\ne A\in\mathfrak A$、$r>0$ 与有限 $K$ 使

$$
             \boxed{\quad |\phi(AB)|\le K\|B\Omega\|
                            \qquad(B\in\mathcal A_r),\quad}         \tag{1}
$$

则 $H=0$。两个局域区域可相交或分开。这里加强了[面事件结论](event.md)，代价是另用局部可加性与中间因子。用途是[每一列都发散](column.md)。

## 一个平移参数的解析唯一性

记 $U(x)$ 为时空平移，$\alpha_x(B)=U(x)BU(-x)$，时间平移取 $e^{itD}$ 的符号。对 $A,C\in\mathfrak A$，任一严格未来类时向量 $v$，函数

$$
                         t\longmapsto \phi(A\alpha_{tv}(C))          \tag{2}
$$

在每个有限实区间上都是上半平面内某个连续到边界的全纯函数的边值，邻域宽度可依赖该区间。因而其在一个开区间上消失便在整条实轴上消失。将 (2) 换成它与 $\langle\psi,U(tv) C\Omega\rangle$ 的差仍成立，$\psi$ 为任一固定向量。

证明。写 $U(tv)=e^{itG}$，$0\le G\le c_v D$，两生成元强对易。固定大半圆盘，直径严格包含所需实区间。用[偏轴平面 (1)](plane.md)逐整数 $m$ 选择远端代表，$t_m$ 为高度，$G_m$ 为搬回零时面的读数。选择一个固定 $N>0$ 即可。内球足够大以包含全直径上各乘积的欧氏替身。令

$$
       f_m(z)=\langle\Omega,A e^{izG} C
                                    e^{-izG}e^{-t_mD}G_m\rangle .
$$

最右两个指数合起来计算，$t_m>c_v\Im z$ 时为压缩。故 $f_m$ 在上半圆盘内全纯，连续到边界，模至多 $C2^{6m}$。在直径上它与 (2) 一致相差至多 $C2^{-Nm}$，由局域模稿 (1) 和偏轴平面逼近。这只用到有界局域支撑，不要求 $A,C$ 属于磁乘法生成的小代数。

对相邻差 $f_{m+1}-f_m$ 作两常数估计。直径内的任一紧子段有共同小上邻域，使直径的调和测度始终大于 $1-N/(2(N+6))$。其中相邻差一致至多 $C2^{-Nm/2}$。逐项求和即得 (2) 的连续全纯延拓。谱条件直接给第二项的上半平面延拓。边值为零时用反射和解析唯一性，任取足够长的直径可达任意目标点。证明未将任一固定 $G_m$ 的范数当作一致有界。

因此若

$$
             \phi(A\alpha_x(C))-\langle\psi,U(x) C\Omega\rangle
$$

在实三维时空的一枚非空开集上为零，则在整个时空恒零。取三条线性无关的严格未来类时方向，在该开集内取对应坐标的一个小长方体，依次用一维结论将三个方向伸到整轴即可。

## 从一个小盘推广到全部局域右因子

由 (1) 和真空循环性，存在 $\psi$ 使 $\phi(AB)=\langle\psi,B\Omega\rangle$ 对 $B\in\mathcal A_r$ 成立。任取 $B_1,\ldots,B_n\in\mathcal A_{r/2}$，考虑

$$
                  B(x)=\prod_{j=1}^n\alpha_{x_1+\cdots+x_j}(B_j)
$$

按指标递增相乘。当每个 $x_j$ 充分小时 $B(x)\in\mathcal A_r$。固定除 $x_j$ 外的其它参数，整个乘积可写成 $L\alpha_{x_j}(C)$，$L,C$ 都是固定的局域算子。因此差

$$
                   \phi(A B(x))-\langle\psi,B(x)\Omega\rangle
$$

关于 $x_j$ 正是上节形式，左因子和向量分别换为 $AL,L^*\psi$。依次作 $n$ 次延拓，得到对任意时空参数的等式。

现只取面内平移。任意大盘的代数由其中半径小于 $r/2$ 的小盘代数生成，这正是 07 平面可加性与 t13v 菱形网识别。因此上述等式在大盘中由乘积线性组合的超弱稠密性和局域正规性延拓，得

$$
                    \phi(AB)=\langle\psi,B\Omega\rangle
                                     \quad(B\in\mathfrak A).         \tag{3}
$$

## 投影与空间混合

取 $0\ne P=\mathbf1_{[\varepsilon,\infty)}(AA^*)$，$\varepsilon>0$ 充分小。写 $P=AL$，其中 $L=A^*(AA^*)^{-1}P$ 按截断谱函数定义，是有界局域算子。由 (3) 得 $\phi(PB)=\langle\eta,B\Omega\rangle$，$\eta=L^*\psi$。记 $P_x=\alpha_x(P)$，$\eta_x=U(x)\eta$，$x$ 为面内平移。欧氏替身同移给出 $\phi$ 在面内平移下不变，故 $\phi(P_x B)=\langle\eta_x,B\Omega\rangle$。

当 $|x|$ 足够大，$P$ 和 $P_x$ 对易。将两式用于 $P P_x B=P_x P B$，由真空循环性，

$$
                            P_x\eta=P\eta_x .                       \tag{4}
$$

空间平移混合给 $\eta_x\rightharpoonup\Omega\langle\Omega,\eta\rangle$。另有 $P_x\to\omega(P)I$ 于弱算子拓扑。确实对任意固定有界局域 $B,C$，充分远时

$$
      \langle C\Omega,P_x B\Omega\rangle
                          =\langle B^* C\Omega,U(x)P\Omega\rangle .
$$

用混合后再用真空循环性。因为 $\omega(P)>0$，(4) 迫使 $\eta$ 为 $P\Omega$ 的倍数。因此有 $c\in\mathbb C$ 使

$$
                      (\phi-c\omega)(PB)=0\quad(B\in\mathfrak A).
$$

## 从单侧零配对到双侧

写 $\chi=\phi-c\omega$。$\chi$ 仍具有 (2) 的唯一性，真空项本身有谱条件。给任意局域 $B,C$，对使 $\alpha_x(P)$ 与 $C$ 类空分离的开集中的 $x$，有

$$
                        \chi(C\alpha_x(P B))=0 .
$$

这里用 $\chi(\alpha_x(P)D)=0$ 对所有局域 $D$。其所需的实时间平移不变性证明如下。对 $\phi(\alpha_t(E))$ 的任意固定实时间 $t$，用同一类偏轴平面代表。考察 $\langle\Omega,E e^{-(t_m+iz)D}G_m\rangle$，它在任意预定复圆盘上对充分大 $m$ 全纯，模至多 $C2^{6m}$。在虚径上等于欧氏替身随时间平移后与原远面的配对，故与 $\phi(E)$ 一致相差至多 $C_N2^{-Nm}$。选足够大的 $N$，按两常数定理传播到固定实点，再用偏轴平面识别。由此 $\phi$ 对全部实时间平移不变，与[推进稿 (4) 后](boost.md#外响应在实推进下不变)相同。

对 $C$ 和 $P B$ 用 (2) 的三方向结论，令 $x=0$，得到 $\chi(C P B)=0$ 对全部局域 $C,B$ 成立。任取包含 $P$ 和所测算子的大盘，在该盘代数和更大盘代数间取一个 I 型因子。这个因子内 $P$ 生成的双边理想超弱稠密，因为非零投影的中心支撑为一。也可在矩阵表示中直接左右相乘得到所有秩一矩阵。$\chi$ 的局域正规性给 $\chi=0$ 于整个因子。故 $\phi=c\omega$ 于全部局域代数。由中心化 $c=0$，再用[局域模稿 (6)](modular.md#单个开菱形的复端点)得 $H=0$。

07 平面可加性最近提交为 `9c114f52`，t13v 中间因子为 `dffe9819`，其余输入见[局域模稿](modular.md)。本页未假设一个开菱形的局域正规性足以传至无界区域。所有稠密性论证均先在固定的有界区域应用。
