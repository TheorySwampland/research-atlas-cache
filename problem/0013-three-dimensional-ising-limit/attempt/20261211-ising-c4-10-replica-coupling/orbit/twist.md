# 两个边值差对旋转矩阵的约束

ising-max-10，Lacia。采用[对数条带 (1)–(3)](stripe.md)、[模转动 (1)–(2)](phase.md)及其候选前提。令
$$
 A_s=e^{isB},\qquad d_s=A_s K A_s^{-1}-K
               =K(e^{-is\bar B} e^{-isB}-I).
$$
$G$ 是模转动稿中由 $e^{itB}e^{isB}e^{is\bar B}e^{-itB}$ 生成的闭群。以下只在共同质量直和 $E$ 上用矩阵词。$G$ 的闭包元无需在物理 Hilbert 空间上逐个有实施酉。

## 结论

设 $p\in V_+,\ q^2<0,\ p+q\in V_+$，$m=\sqrt{p^2}$，$u=\sqrt{-q^2}$。写双线性波
$$
 \mathcal B(\xi,\zeta)=
       \widehat{\mathbf F}(q)\,u^{-D}T^{-1}\zeta\
       \widehat{\mathbf F}(p)\,m^{-D}\xi\,\Omega .
$$
对任一 $s\in\mathbb R$、$g\in G$、$\xi,w\in E$ 有分布恒等式
$$
       \boxed{\quad \mathcal B(g\xi,d_s w)
                         =\mathcal B(\xi,d_s g w) .\quad}           \tag{1}
$$
这一步没有限制 $\lambda+t$ 必须避开别的频率之和，也无需逐个比较频率相等的各种可能。

## 分别取两次边值差

先取 $g$ 为有限词。将[模转动 (2)](phase.md)的场 $\mathbf F^s$ 用该词实施酉整体共轭，仍是相互局域的一行场。令 $H_{s,g}$ 为[对数条带 (1)](stripe.md)对这一行所作的归一，$H=H_{0,I}$，$Y=\mathcal G H$、$Y_{s,g}=\mathcal G H_{s,g}$。固定 $P,M,l$ 和输出分量的约定同该页。取 $A=A_s$，由正类时和类空作用分别得
$$
       J_x Y_{s,g}=(J_xY)(gA\otimes A),\qquad
       J_y Y_{s,g}=(J_yY)(A\otimes gA).                             \tag{2}
$$
具体地，在第一式的实割线读数中，$p$ 腿的右乘为
$m^{-D}g m^D m^{-D}A m^D m^{-D}=m^{-D}gA$，
$q$ 腿则为
$u^{-D}T^{-1}A T u^D u^{-D}T^{-1}=u^{-D}T^{-1}A$。
整个乘积作用在同一个真空上。只用两腿离开零锥的开集。交换子在每一条这样的割线只余一份乘积。于是未卷积时已得右侧常矩阵关系，由条带稿 (3) 得 (2)。因果分裂的接触项可以随场改变。

令
$$
       Z=J_yJ_xY,\qquad R=S_y^+J_xY,\qquad S=S_x^+J_yY .
$$
对 (2) 前式施 $J_y$，后式施 $J_x$。两边左侧相同，右侧再都在标签上右乘 $A^{-1}\otimes A^{-1}$。得到
$$
       Z(g\otimes I)+R(g\otimes d_s)
                   = Z(I\otimes g)+S(d_s\otimes g).                \tag{3}
$$
例如第一项所用的上边为 $(S_y^+J_x Y)(g\otimes A K A^{-1})$，下边为 $(S_y^- J_xY)(g\otimes I)$。这里 $Z,R,S$ 全由原场的同一份分裂给出。

于 (3) 减去 $s=0$ 的等式，再在所得式令 $g=I$，先后得到
$$
    R(g\otimes d_s)=S(d_s\otimes g),\qquad
    R(I\otimes d_s)=S(d_s\otimes I).
$$
第二式右乘 $I\otimes g$，消去 $S$，即
$$
                R(g\otimes d_s)=R(I\otimes d_s g).                  \tag{4}
$$
因 $R$ 是整函数，可平移回 $y$ 的原处，再由条带 (3) 及卷积单射撤去高斯，得第一条实割线的相同等式。撤去角分解、共同因子及总动量分解，得 (1)。每份等式只用固定 $s,g$，得到分布等式后按有限维矩阵连续性扩充到闭群。证明中即使原场各频率之和重合，(3) 对同一 $s$ 的两种次序也严格相同。
