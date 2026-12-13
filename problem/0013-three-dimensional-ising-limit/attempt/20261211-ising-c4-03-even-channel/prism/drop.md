# 严格降频把反序估计改为衰减

ising-max-03，Lacia。用[反序 (1)–(4)](back.md)、[一次预解 (2)](invert.md)（`4a806eb5`）及 t16w [严格负转移 (1)][negative]（blob `d1bd4aa55cda`）的同一三维实际切线与候选输入。这里不交换软频率和未磨光的点场。

## 两种尺度

对任意 $0<\lambda<(1-\beta)/2$ 及 $\chi\in C_c^\infty(\mathbb R\times(0,\infty))$，当 $L\ge1$ 时，
$$
 \boxed{\quad
    |\langle A(y-Ld,-Ld),\chi\rangle|+
    |\langle C(y-Ld,-Ld),\chi\rangle|+
         L^2|\langle G(y-Ld,-Ld),\chi\rangle|\le C_\chi L^{-\lambda}.
      \quad}                                                      \tag{1}
$$
$y$ 为应力动量平方，$d$ 为无量纲正变量。改单位并以 $\epsilon=1/L$ 记小参数，得
$$
 \boxed{\quad
    \epsilon|\langle A(\epsilon y-d,-d),\chi\rangle|+
    |\langle C(\epsilon y-d,-d),\chi\rangle|+
    |\langle G(\epsilon y-d,-d),\chi\rangle|
                                      \le C_\chi\epsilon^\lambda .
      \quad}                                                      \tag{2}
$$
$A,C$ 是应力两标量，不是斜率。按联合测试读，允许 $y=0$ 在支撑内部。更精确地 (1) 右边可取 $C_{\chi,\eta} L^{-1/2+\eta}g_X(1/\sqrt L)$，$g_X=\sqrt{K_X}$，$\eta>0$ 任取。

## 反序的转移

保持反序稿最后一节里的 $q_u$ 正紧段、应力动量紧盒及 $e$ 正紧。故对 $V(q,-Le n)$ 的反序共轭读数，磁输入窗可取
$$
       F_L(u,v,x)=l(u)L h(Lv)j(x),\qquad
       \operatorname{supp}\widehat l_+\subset[-C,-c],
       \quad \operatorname{supp}\widehat h_+\subset[c,C].
$$
原因是磁场转移动量恰为 $Le n-q$，强制 $\Delta a=-q_u$，可以用这样的测试在所需盒上乘一。于是 $D_L=\phi(F_L)T(g)$ 的伴随真空腿仍严格为零。$T(g)\Omega$ 在普通固定能量带。令 $P_0$ 为该带，$L$ 足够大时
$$
      \left\|\phi(F_L)P_0\right\|
                        \le C_\eta L^{-1/2+\eta}g_X(1/\sqrt L).    \tag{3}
$$
在 t16w 严格负转移 (1) 交换两轴，以 $v$ 平移将零面 $v=0$ 的公式用于每个 $v$，再用 $\int L|h(Lv)|dv\le C$。实际输出 $b\asymp L$，故只需覆盖有限个二幂带；卷积保留转移结论可先夹两端谱窗，再按紧转移支撑去掉外带。横窗 $j$ 的 Schwartz 尾按单位位置分割，位置任意的平移不影响该式。原稿在其 (2) 取 $r=L^{-1/2}$ 和 $g_X(r)$，到取滑动上幂的最后一步以前保留原值即为 (3)。这一步不使用 $a$ 为负的**输出**。

调用[反序稿 (2)](back.md)时要避免固定紧支截断破坏负转移。取小 $\nu>0$，将全部测试在原坐标空间光滑截到半径 $L^\nu$，在更小固定比例的球上不改。所删尾对任何指定阶测试半范数和两个真空腿代价均为任意 $L$ 逆幂。具体地所有 $F_L,g$ 先按单位盒分片，$F_L$ 有常数 $L$ 次幂乘任意位置快降，$g$ 有共同快降。由两场能量界及 (2) 中的定位多项式，任一盒在外时可求和至所需精度。因而**先**用原始非局域测试的 (3) 和伴随腿精确零，**再**取截断及 (2)，只另付 $C L^{\nu\beta}$。两种任意小损失可先按目标选足够小。对固定紧盒内的 $q,e$ 作张量展开，仍只付有限阶导数，故得到 (1) 前两项。最后一项同原稿用平移荷式，$G$ 的系数是 $-L^2d^2/2$。有界 $L$ 用共同温和界。

为核对 (2)，若小端切线为 $X$，先在 $U=X^{[\sqrt\epsilon]}$ 用 (1)，则 $U^{[\sqrt L]}=X$。用[换单位 (2)](invert.md)，$A_U(Lr,Lz)=L^{-1}A_X(r,z)$，$C_U(Lr,Lz)=C_X(r,z)$，$G_U(Lr,Lz)=L^{-2}G_X(r,z)$，即得 (2)。

[negative]: ../../20261211-conformal-locality/marginal/negative.md

