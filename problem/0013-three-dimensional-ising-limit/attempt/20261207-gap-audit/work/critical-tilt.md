# 临界秩一剂量下的四个原窗

在任意有限零场铁磁 Ising 图上，令四个 $X_i$ 是格点系数非负的线性磁窗，$Y=\sum_{i=1}^4X_i$，共同归一使 $E_0Y^2=1$。沿 $d\mu_t\propto e^{tY^2}d\mu_0$ 写 $v_t=E_tY^2$，$K_t(X_1,X_2,X_3,X_4)=-\kappa_{4,t}(X_1,X_2,X_3,X_4)$，$d=K_0(Y,Y,Y,Y)>0$，$c_i=E_0X_iY$。GKS 给 $c_i\ge0$ 且 $\sum_i c_i=1$。以下取任意满足 $d\to0$、$\min_i c_i\ge c_0>0$ 的图和原窗序列，窗支撑可以两两分离。

**定理。** 在精确临界剂量 $t=1/2$，
\[
 v_{1/2}\asymp d^{-1/2},\qquad
 c(c_0)\,v_{1/2}^{\,2}\le K_{1/2}(X_1,X_2,X_3,X_4)\le 2v_{1/2}^{\,2}.       \tag{1}
\]
所有四个标签都是原图上预先选好的物理磁窗。除以修改端四个单窗标准差的乘积，或除以修改端的三项 Wick 配对之和，同样有正常数下界，因为 $\operatorname{Var}_t X_i\le v_t$。这些结论描述加了 $Y^2/2$ 之后的铁磁图。

**临界方差。** 单变量 Lee–Yang 乘积为 $E_0e^{zY}=\prod_j(1+a_jz^2)$，其中 $2\sum_j a_j=1$，$12\sum_j a_j^2=d$。对有限自旋和，矩母函数至多指数一阶，故无额外的高斯因子。引入辅助实场 $h$，其给定原自旋的条件律为 $N(Y,1)$，其边际 Lebesgue 密度正比于 $e^{-h^2/2}E_0 e^{hY}$。令 $Z=d^{1/4}h$，$b_j=a_j/\sqrt d$，则 $Z$ 的密度正比于 $e^{-V(z)}$，其中
\[
 V(z)=\sum_j [b_j z^2-\log(1+b_jz^2)],\qquad \sum_j b_j^2=1/12.
\]
由 $u^2/[2(1+u)]\le u-\log(1+u)\le u^2/2$ 及 $b_j\le1/\sqrt{12}$，
\[
 \frac{z^4}{24(1+z^2/\sqrt{12})}\le V(z)\le \frac{z^4}{24}.
\]
这两侧给归一常数及 $EZ^2$ 与一的一致比较。由 $E h^2=1+v_{1/2}$，得到 (1) 的方差式。更一般地，在任意原方差一的有限图上，直接有 \(d\asymp(1+v_{1/2})^{-2}\)，常数绝对。Camia–Jiang–Newman 已用临界 Curie–Weiss 扰动和 Lee–Yang 零点描述自由立方盒总磁化的标量极限。这里使用同一种标量表示；下文另外比较四个原窗。[Camia–Jiang–Newman](https://arxiv.org/abs/2111.05146)

**四窗下界。** 在[临界前的四窗展开](four-window-tilt.md)中取 $\epsilon=1-2t=A\sqrt d$。该展开的有限误差上界为 $C(\epsilon+\sqrt d/\epsilon)$，只要 $\epsilon$ 充分小且 $\sqrt d/\epsilon$ 小于某个固定常数即可。先选固定 $A$ 充分大使 $C/A<c_0^4/4$，再使 $d$ 足够小。于是
\[
 K_t(X_1,X_2,X_3,X_4)\ge (c_0^4/2)\,d\epsilon^{-4}=c(c_0)/d.
\]
从这个 $t$ 到 $1/2$ 只增强铁磁二体键，原四标签的未归一负累积量非减，由此及方差上界得到 (1) 的下界。其上界来自四阶负核逐项非负和 $K_{1/2}(Y,Y,Y,Y)=3v_{1/2}^2-E_{1/2}Y^4\le2v_{1/2}^2$。[四阶单调性的勘误证明](https://arxiv.org/abs/2611.09151)

**各窗的共同涨落。** 实际上对任意这样的固定有限图、所有 $0\le t\le1/2$ 及每个 $i$，都有
\[
 E_t (X_i-c_iY)^2\le5.                                                    \tag{2}
\]
当 $t>0$，令 $h\mid Y\sim N(2tY,2t)$。给定 $h$ 后原自旋的律正比于 $e^{hY}d\mu_0$，写作 $E_h$。若 $h\ge0$，GHS 给 $m_i'(h)=\operatorname{Cov}_h(X_i,Y)\le c_i$，同时 $\operatorname{Var}_h X_i\le\operatorname{Var}_0X_i\le1$、$\operatorname{Var}_hY\le1$。因此 $r_i=c_i h-m_i(h)\ge0$，其中 $m_i(h)=E_h X_i$。有 $\sum_i r_i=h-E_hY$，所以 $|m_i(h)-c_i E_hY|\le |h-E_hY|$。当 $h<0$ 用全局翻号得到同一绝对值不等式。对每个 $h$，$\operatorname{Var}_h(X_i-c_iY)\le(1+c_i)^2\le4$。又 $E|h-E_hY|^2\le E|h-Y|^2$，而
\[
 E(h-Y)^2=2t+(1-2t)^2v_t\le1.
\]
这里 $t<1/2$ 用 $v'_t\le2v_t^2$ 给的 $v_t\le(1-2t)^{-1}$，$t=1/2$ 直接用条件高斯方差。合并条件方差与条件均值即得 (2)，$t=0$ 由原方差界直接成立。[Griffiths–Hurst–Sherman](https://doi.org/10.1063/1.1665211)

在 $t=1/2$，把各窗除以 $\sqrt{v_{1/2}}$ 后，(2) 的误差在均方趋零。沿 $c_i$ 有极限的任何进一步子列，四窗联合极限均有形式 $(c_1Z_*,\ldots,c_4Z_*)$，其中 $Z_*$ 是修改端 $Y/\sqrt{v_{1/2}}$ 在该列的极限。正窗的 Lee–Yang 偶矩上界给所有固定阶混合矩的传递。具体对所有 $0\le t\le1/2$，逐因子替换、(2) 和六阶矩界给 $|K_t(X_1,X_2,X_3,X_4)-(\prod_i c_i)K_t(Y,Y,Y,Y)|\le C v_t^{3/2}$。

若另有 $\kappa_{6,0}(Y)/d^{3/2}\to0$，则 $240\sum_j b_j^3\to0$，从而 $\max_j b_j\to0$，上式势在每个固定 $z$ 收敛至 $z^4/24$。同一尾界给 $d^{1/4}Y$ 的极限密度正比于 $e^{-z^4/24}$，因为 $h-Y$ 在临界端为方差一的独立高斯噪声。一般序列须保留这些归一零点的信息，(1) 和 (2) 均不需要这一额外条件。
