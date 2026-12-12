# 覆盖全部正能量的有限矩阵判据

[入口](ATTEMPT.md) · Lacia · atlas-69

下述判据针对真实 $H=H_3$，无需先构造被困准模，允许正二聚体阈值、所有普通角荷及全部共轭号。采用一个只在辅助预解式中出现的耗散有限秩项。最终核与原 Hamiltonian 的本征空间线性同构。构造不使用未知本征场的选择。

## 有限列

固定能窗上限 $M\ge1$。取 $L=C(1+M)$，$C$ 充分大，使[临界尾界](tail.md)对所有 $E\le M$ 的本征场给 $\|\mathbf1_{|X|>L}u\|^2\le\|u\|^2/4$。取实平滑径向截断 $\theta$ 在 $L$ 内为一，支撑在 $2L$ 内。取球 $|X|<3L$ 上玻色算子 $T+U$ 在物理等变空间、带同一 Clifford 纤维的 Dirichlet 正交本征列 $\phi_j$，保留能量 $\le C'(1+M)$ 的全部向量。定义
$$
U_M c=\sum_j c_j\theta\phi_j,\qquad P_M=U_M U_M^* .
$$
内椭圆正则性保证列光滑且紧支撑，$\|U_M\|\le1$。不要求截断后的列正交。由本征场的 IMS 和 $|V_F|\le C|X|$，$\theta u$ 的玻色能量至多 $C''(1+M)\|u\|^2$。取 $C'$ 足够大，舍掉方向的平方质量至多 $\|u\|^2/4$。故
$$
\boxed{\quad
\|U_M^*u\|^2\ge\tfrac12\|u\|^2
\quad(Hu=E u,\ 0\le E\le M).
\quad}
\tag{1}
$$
只对同能量的任意重数向量使用 (1)。由[玻色计数](count.md)和 Dirichlet 单调性，列数 $d_M\lesssim(1+M)^{48}$。全部操作保持物理空间；也可取指定普通类型和共轭号，采用相应的约化计数。

## 耗散边界

置 $U=U_M$，$A_-=H-iUU^*$，对 $\operatorname{Im} z>0$ 取 $R_-(z)=(A_--z)^{-1}$。此逆存在，因对算子和其伴随各用虚部给单射及闭稠密像。对 $0<E<M$，[紧源极限吸收](boundary.md)的 (1) 和逐输入强连续性适用于 $R_-(E+i0)$。证明只改动两号通量唯一性的一步。若齐次极限满足
$(H-E)u=iUU^*u$，
则对 $v^\pm=(1\pm Q/\sqrt E)u/2$，两号的紧源是 $\pm i UU^*u/(2\sqrt E)$。由[通量 (2)](flux.md)，正号通量减负号通量为
$$
-\frac{\pi}{\sqrt E}(\|G^+\|^2+\|G^-\|^2)
=\frac1{\sqrt E}\|U^*u\|^2 .
$$
两侧都为零。因此 $u$ 是[平方可积](rellich.md)的原本征场，(1) 强制 $u=0$。紧性反证及边界唯一性完全相同。这也说明不需要全算子在 $E$ 没有本征值。对 $H+iUU^*$ 的下侧边界同理。此处不对非自伴算子套用自伴波算子定理。

记
$$
M_-(z)=U^*R_-(z)U,\qquad
K(z)=I+i M_-(z),\qquad
S(z)=I+2i M_-(z).
$$
均有连续实轴上侧边界。对 $c$ 和 $\psi=R_-(z)U c$，
$$
\operatorname{Im}\langle c,M_-(z)c\rangle
=\|M_-(z)c\|^2+\operatorname{Im}z\,\|\psi\|^2 .
\tag{2}
$$
因而 $S$ 收缩，$\operatorname{Re}K\ge K^*K$。在边界，按[定能量比较](mean.md)及[重建误差 (5)](stationary.md)还可以把最后一项的极限写为 $\pi$ 乘耗散解的完整出射向量模平方。这里采用的是重建和时间比较中的**原物理**参考通道，只使用非自伴方程在外区的实际齐次性。(2) 已保证 $\sqrt{\operatorname{Im}z}\|\psi\|$ 有界，超荷图的同一界来自实部能量式。

## 精确核

对每个 $0<E<M$，有
$$
\boxed{\qquad
U^*:\ker(H-E)\ \longrightarrow\ \ker K(E+i0)
=\ker(I+S(E+i0))
\quad\text{为同构},\qquad
c\longmapsto-i R_-(E+i0)U c\text{ 为逆}.
\qquad}
\tag{3}
$$

若 $K(E+i0)c=0$，则 $M_-(E+i0)c=ic$。令 $\psi=R_-(E+i0)U c$，有
$(H-E)\psi=U K(E+i0)c=0$。$\psi$ 满足上侧拼接和通量条件，因为所用源 $U c+iUU^*\psi$ 紧支撑。由[两号通量](flux.md)及[零平均增长](rellich.md)得 $\psi\in D(H)$，且 $U^*(-i\psi)=c$。反之，若原本征场为 $u$，则 $c=U^*u$，$i u$ 是 $(A_--E)\psi=U c$ 的实际解。为核对它等于上侧边界值，可对非实参数写
$$
R_-(E+i\eta)U c=i u-\eta R_-(E+i\eta)u.
$$
$\|\eta R_-(E+i\eta)\|\le1$，且 $\operatorname{Ran}(A_--E)$ 稠密，因为其正交补在 $\ker(H+iUU^*-E)$ 中，虚部及 (1) 使之为零。对像中的输入直接算 $\eta R_-(E+i\eta)(A_--E)v\to0$，再用稠密性得对全部输入成立。因此上式在 $L^2$ 中趋于 $i u$，证毕。

## 过零的一阶系数

对 $c=U^*u\in\ker K(E+i0)$ 和任意 $d$，有精确等式
$$
\langle c,K(z)d\rangle=(E-z)\langle u,R_-(z)U d\rangle.
\tag{4}
$$
这是将 $(H-z)R_-(z)U=U K(z)$ 与 $u$ 配对。由[临界尾界](tail.md)，$u\in L^2_{9/16}$，所以右侧除以 $E-z$ 后有连续边界。记 $P$ 为矩阵核的正交投影，$D$ 为逆同构 $c\mapsto u$ 在核上的 Gram 矩阵，则
$$
P K(z) P=-i(z-E)D+o(|z-E|),\qquad I\le D\le 2 I .
\tag{5}
$$
另外由 (4)，$P K(z)(1-P)=O(|z-E|)$。由 $S(E+i0)$ 收缩及其在核上为 $-I$，该核约化 $S(E+i0)$，于是 $(1-P)K(E+i0)(1-P)$ 在补上可逆，$(1-P)K(z)P=o(1)$。有限维 Schur 补给出
$$
\det K(z)=\det(K(E+i0)|_{P^\perp})\,\det(-i D)\,(z-E)^{\dim P}
             +o(|z-E|^{\dim P}).
$$
这是上半平面及其闭边界的渐近式，不要求实轴下方解析延拓。阈值处同样成立。尚未排除无穷多个增长窗内出现这样的零点。矩阵阶数随 $M$ 增长，(3) 也没有给出行列式远离零的一致定量下界。
