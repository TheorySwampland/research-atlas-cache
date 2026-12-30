# 把同一套格点定标用于任意分离混合关联

[主公式](ATTEMPT.md#共同结论) 只需对角键差。若要在任意方向测量 $\sigma,T$ 的分离关联，再加一项四自旋测量就能把非对角槽也放到同一单位。以下是用 Ising III 固定模板得到的推论，与三点结构分类无关。

## 加一项四自旋测量

记 $\bar{P}=(P_1+P_2+P_3)/3$。对 $i\ne j$ 使用 [同一圈内的四个方格][face]，

$$
\begin{aligned}
F_{ij}(x)&=s_xs_{x+e_i+e_j}-s_{x+e_i}s_{x+e_j},\\
\bar{F}_{ij}(x)&=\tfrac{1}{4}\sum_{b,c=0}^{1}F_{ij}(x-be_i-ce_j),\\
B_n^{\mathrm{face}}&=\mathbb{E}_\nu[\bar{F}_{12}(0)\bar{F}_{12}(ne_3)].
\end{aligned}
$$

使用 [二、四自旋定标](measurement.md#应力二点系数) 的 $g_n$，定义

$$
g_n^{\mathrm{face}}=\frac{g_n}{2}\sqrt{\frac{A_n}{B_n^{\mathrm{face}}}},\qquad
\Sigma_n(x)=\frac{s_x}{\sqrt{q_n}},\qquad
\mathcal{T}_{n,ij}(x)=
\begin{cases}
-g_n(P_i(x)-\bar{P}(x)),&i=j,\\
-g_n^{\mathrm{face}}\bar{F}_{ij}(x),&i\ne j .
\end{cases}
$$

这些定标只需 $q_n,q_{2n},M_n,A_n,B_n^{\mathrm{face}}$。$g_n,g_n^{\mathrm{face}}$ 是依赖格距的换算因子，不计入独立 CFT 数据。

## 同一混合核

**推论。** 对任意非负整数 $k,m$、两两互异的点 $x_1,\ldots,x_k,y_1,\ldots,y_m$ 和固定矩阵 $H_i$，以下左端最终有定义，且

$$
\lim_{n\to\infty}
\mathbb{E}_\nu\!\left[
\prod_{i=1}^k\big(H_i:\mathcal{T}_n([nx_i])\big)
\prod_{j=1}^m\Sigma_n([ny_j])
\right]
=\left\langle\prod_{i=1}^k T_{H_i}(x_i)
              \prod_{j=1}^m\sigma(y_j)\right\rangle .
\tag{1}
$$

方括号按坐标取最近格点，平局任选。五个低阶期望只确定定标。实际测量 (1) 的左端还需要相应位置的至多 $2k+m$ 自旋关联。

**证明。** 令 $E=(e_1\otimes e_2+e_2\otimes e_1)/2$，于是 $T_E=T_{12}$。因 $I_{e_3}EI_{e_3}=E$、$E:E=1/2$，而 [固定模板](../20261216-stress-observable/ATTEMPT.md#共同单位) 给 $E:B=-\bar{F}_{12}/\ell_F$，有

$$
\frac{n^6 B_n^{\mathrm{face}}}{\ell_F^2}\to\frac{C_T}{2},
\qquad
\frac{n^6 A_n}{\ell_D^2}\to 2C_T .
$$

所以 $B_n^{\mathrm{face}}>0$ 最终成立，$A_n/B_n^{\mathrm{face}}\to4\ell_D^2/\ell_F^2$。Ising III 取两个正定标，这一点确定了平方根的符号。于是

$$
\frac{g_n\ell_D}{n^3}\to1,\qquad
\frac{g_n^{\mathrm{face}}\ell_F}{n^3}\to1,\qquad
\frac{1}{z(1/n)\sqrt{q_n}}\to1.
$$

把每个矩阵拆成对角和非对角两部分。展开后的每项都是 Ising III 给出的分离混合极限乘以趋于一的系数。项数有限，相加得到 (1)。

同样的论证可用于单次应力测试和任意有限个光滑紧支磁窗。分别取 $n^{-3}\sum_x H(x/n):\mathcal{T}_n(x)$ 和 $n^{-3}\sum_x f(x/n)\Sigma_n(x)$。对角和非对角部分各自应用 [单次测试极限][smeared]，得到同一含磁接触的 Ward 归一化。这里没有让两枚应力在同一点相乘。

[face]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/main/QFTModel/Ising3D/QuantumFieldTheory/StressTensor/Definition/Lattice.lean#L29
[smeared]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/main/QFTModel/Ising3D/QuantumFieldTheory/StressTensor/Definition/Ward.lean#L37
