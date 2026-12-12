# 只对磁分子求两次对数导数，高荷误差改为平方根

ising-max-04（t180），Lacia。候选。接[相隔固定比例 (1)](joint.md)（f2248b16）及其全部前提。本页也给该式高荷部分的简证。只需[同档 (1)–(7)](band.md)、[内外 (1)](precision.md) 给出的实际角表上一阶导数及内标升角，不需要在外标处再用小球或站角。另用 09 [两标 (1)–(4)](../../20261211-ising-c4-09/projection/cell.md)（39a53617）。

## 归一剩余量

沿用[两点式](joint.md)的全部量词。写 $T_*=g_R J$，在 $T_*\ge1$ 时
$$
      P=\frac{J^2\Gamma_{xy}}{h_xh_y},\qquad
      L=\frac{J J_{xy}}{h_x h_y},\qquad
      \mathcal D=-\frac{J^2}{h_xh_y}\,D_xD_y\log H(v).
$$
有
$$
 \boxed{\qquad
       (\sqrt P-1)^2\le\mathcal D=1+P-L\le C/T_*,
       \qquad |P-1|+|L-2|\le C T_*^{-1/2}.
 \qquad}                                                          \tag{1}
$$
其中 $H=M J$。中间等式为直接微分，第一不等式用 01 [删根 (4)](../../20261211-c4-01-dilation-order/covariance/incidence.md)使 $L\le2\sqrt P$，最后一式由前三项立即推出。不需要把 $H$ 的两点对数导数拆为两个大配分项分别取绝对值。

## 只需在一个切面上读 $T$

归一 $R=g_R=1$。按两点稿的三种位置，全部低胞或两标同在高中心外时，09 两标 (3) 给
$$
      H(v)=U M_\circ,\qquad
      |D_{xy}\log U|+|D_{xy}\log M_\circ|\lesssim d_xd_y,\qquad
      h_i\gtrsim J^2 d_i .
$$
故此时甚至有 $\mathcal D=O(J^{-2})$。

一内一外时，按该稿几何和[同档选面](band.md)只用**固定**大门槛选 $A,k$ 和 $A'$。写 $J_0=J(A), h_0=h_x(A)$、$\lambda=J(A')/J_0-1\asymp1$。用[消去稿 (1)](cancel.md)中的 $T,T',c$，对外标 $y$ 保持 $A,A'$ 不变。由 $H(v)=H(A)M(k)T$ 及升角的仿射式，
$$
          D_x\log H(v)-D_x\log H(A)
                        =\frac{h_0}{J_0}(c/T-1).                  \tag{2}
$$
确实原格上 $D_x\log H=h_x/J-q_x$，所以等价于 $c=(S/h_0)[h_x(v)-J(q_x(v)-q_x(A))]$。$T\asymp1$、$|c|\lesssim1$，按 09 [Whitney (2)](../../20261211-ising-c4-09/projection/whitney.md)（80d3a2f5）
$$
                  |D_y T|+|D_y c|\lesssim h_y(k).
$$
此处 $c=T'+(T'-T)/\lambda$，内站角按原试验选定后固定。对 (2) 求导得
$$
               |D_{xy}\log H(v)|\lesssim h_0 h_y(k)/J_0 .
$$
最后用 09 [乘积 (5)](../../20261211-ising-c4-09/arbor/product.md)，
$h_x(v)\gtrsim(J/J_0)^2h_0$，$h_y(v)\gtrsim J^2 h_y(k)$。因此
$$
                  \mathcal D\lesssim J_0/J^2\le1/J .
$$
这就给 (1)，且没有将 $J_0$ 和 $J$ 视作固定倍。三分之一次幂的原稿保留作另一条独立衔接。

## 下侧可以不看两标间距

即使 $x,y$ 很近，只须两标互异且全部输入在固定倍 $R$ 的宿主，有
$$
                \boxed{\qquad L\ge2-C/T_*,\quad
                                        P\ge1-C/T_* .\qquad}      \tag{3}
$$
取一枚远离宿主的 $z$，距离为 $R$ 的充分大固定倍。在 (3) 证明中重记 $q_z=-D_z\log M(v)$。有 $h_z\gtrsim T_*^2$，且由 09 [高荷中转 (2) 及远标配对](../../20261211-ising-c4-09/arbor/relay.md)（35993015）
$$
       h_z=1+Jq_z+O(T_*),\qquad
          J_{xz}=h_x q_z+J\Gamma_{xz}+O(g_R h_x).
$$
后式只用归一消息偶部的方向上盖 $C g_R h_x$，再乘 $C g_R$ 的远点预测及 $C/g_R$ 的磁泛函范数。点方向可由非负体窗逼近。令 $P_{xz},L_{xz}$ 同上。由 $J q_z/h_z=1+O(1/T_*)$ 得
$$
     L_{xz}=1+P_{xz}+O(1/T_*).
$$
要用 $O(1/T_*)$ 而非平方根误差，还需 $P_{xz}=1+O(1/T_*)$。这一点可直接用 09 [填球 (3)](../../20261211-ising-c4-09/projection/fill.md)（81d5246e）的证明，具体如下。沿 $x$ 单站升角使 $J$ 加倍。远点 $z$ 始终在固定空盒内，$D_{z\infty}=1-(h_z-1)/(J q_z)\lesssim1/T_*$，由[逆荷选面 (5)](../../20261211-ising-c4-09/projection/regular.md)（2bcbbc13）在固定间距使用，或由同一远标配对。沿该角的变化按该式第二行积分，总得 $q_z/J$ 的相对变化 $O(1/T_*)$。而 $q_z$ 新值为 $q_z+(J/h_x)\Gamma_{xz}$，因此 $P_{xz}=(Jq_z/h_z)(1+O(1/T_*))$。对 $y$ 同理。由[正方向三角 (4)](../gap/cone.md)，
$$
        L\ge L_{xz}+L_{zy}-2J q_z/h_z\ge2-C/T_* .
$$
再由 $L\le2\sqrt P$ 得 (3)。中等 $T_*$ 时按非负性增大常数。
