# 分离插入上的局部共形荷

[旧三点读数](../20261215-stress-under-e/three-point.md#额外输入) 需要核对应力对另一应力的伸缩荷。本页用 [磁点对的固定外区极限](fusion.md#固定外区的极限) 和全局共形协变，一次处理平移、转动、伸缩和特殊共形变换。证明只用分离应力核和 [单应力磁 Ward 公式][ward]。

## 陈述

设 $K=\langle\prod_i O_i(x_i)\rangle$，点两两不同。$O_i$ 可任取 $\sigma$ 或 $T_{A_i}$，维数 $d_i$ 分别为 $\Delta$ 或 $3$。取欧氏共形 Killing 场

$$
v(u)=b+Ru+\rho u+2(c\cdot u)u-\lvert u\rvert^2c,\qquad R^{\mathsf{T}}=-R.
$$

记 $e(w)=(Dw+Dw^{\mathsf{T}})/2$，$M^\circ=M-\operatorname{tr}(M)\mathbf{1}/3$，$\omega=\operatorname{div}(v)/3$，$\Omega=(Dv-Dv^{\mathsf{T}})/2$，这里 $(Dv)_{ij}=\partial_j v_i$。取紧支光滑 $\chi_i$，在 $x_i$ 附近为一，在其余各点附近为零。因 $e(v)=\omega\mathbf{1}$，$H_i=e(\chi_i v)^\circ$ 避开全部插入点。定义

$$
Q_i(v)=\int_{\mathbb{R}^3}
 \left\langle T_{H_i(u)}(u)\prod_j O_j(x_j)\right\rangle\,du .
$$

**命题。** 对每个 $i$，

$$
\boxed{
Q_i(v)=\big(v(x_i)\cdot\nabla_{x_i}+d_i\omega(x_i)\big)K
+\begin{cases}
0,&O_i=\sigma,\\
K[A_i\mapsto\Omega(x_i)A_i-A_i\Omega(x_i)],&O_i=T_{A_i}.
\end{cases}}
\tag{1}
$$

右端最后一项表示只替换第 $i$ 个极化。特别地，取 $v(u)=u-x_i$ 围住单个应力，$Q_i(v)=3K$。取常向量则是该插入的位置导数。公式没有让两枚应力接触。

## 磁点及外部应力

先令所有插入都是磁场。取互离的小窗，令 $\chi_i$ 在目标窗上恒为一，在其余窗上恒为零。[无迹接触约定和分离的一致性][ward] 允许把 $e(\chi_i v)$ 换成 $H_i$，再用分离核计算左端。右端仅余目标窗，作用是 $f\mapsto-\operatorname{div}(vf)+\Delta\omega f$。分部积分并利用分离核光滑性即得 (1)。

下面给出可反复使用的步骤。假定目标槽不动，(1) 已对任意数目外部磁点成立，允许另有固定数目的外部应力。要在外部固定的 $y$ 增加一枚应力，选 $\chi_i$ 在 $y$ 附近恒为零。把这枚应力换成 [归一磁点对差](fusion.md#磁点对) $(C_T/\lambda)D_{ef}(r,y)$ 的线性组合。对每个小 $r$，(1) 适用于这些磁点。

对目标位置 $x_i$ 先在 $\chi_i=1$ 的小邻域内乘任意光滑紧支测试并积分，右端的位置导数移到测试和 $v$ 上。所有含 $r$ 的核只需取值，无须求导。左端还对 $u\in\operatorname{supp}H_i$ 积分。$y$ 与这两块紧集均有正距离，故 [固定外区的一致收敛](fusion.md#固定外区的极限) 允许两边通过极限。得到分布等式，再由分离光滑性得到逐点等式。这证明了磁点在任意外部应力背景下的 (1)，也适用于下节的应力目标槽。

## 围住一枚应力

任意分离乘积都有两条和式。第一条为 $\sum_i Q_i(v)=0$。由守恒、对称和无迹性，在各插入点附近不变的紧支速度延拓给出相同积分。把 $\sum_i\chi_i v$ 换成 $v$ 乘以半径 $L$ 的大截断。无迹应变只在 $L\le\lvert u\rvert\le2L$ 上非零，大小为 $O(L)$。对远处的应力插入，取反演中心避开所有固定点，由 [共形协变][primary] 和分离光滑性，核为 $O(\lvert u\rvert^{-6})$。积分为 $O(L^{-2})$。

第二条为 (1) 各右端之和等于零。对 $v$ 的局部一参数 Möbius 变换 $g_t$ 微分 [全局协变公式][primary]。$Dg_t=\lambda_t Q_t$ 在零时满足 $\dot{\lambda}_0=\omega$、$\dot{Q}_0=\Omega$，极化 $Q_t A Q_t^{\mathsf{T}}$ 的导数是 $\Omega A-A\Omega$。这也固定了 (1) 的转动符号。

若乘积中恰有一个应力，其余磁点已满足逐槽等式。两条和式相减就给出该应力槽的等式。保持这枚应力为目标，再按上一节逐个添加外部应力，即得 (1) 的全部量词。

这个推导利用的是有限间距上的局部荷。它既不对缩点的 $o(r^3)$ 余项求导，也不要求已有一般多应力碰撞的 Ward 恒等式。

[ward]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v6/en/paper.tex#L188
[primary]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v6/en/paper.tex#L231
