# 三维临界 Ising 应力张量的唯一性、共形荷与关联函数

* **目标**　从临界最近邻 Ising 模型已有的磁场极限和应力构造出发，研究应力的唯一性、局部共形作用和分离关联。
* **路线**　一条路线把磁点对缩成应力，计算局部共形荷及应力三点。另一条路线直接在固定格点模板上计算二点、接触项和概率涨落。
* **状态**　手算推论。下表列出每项实际使用的输入。原稿已给的结论和本次补出的步骤在各页分开记录。没有在这里重证上游、改 Lean 题面或主张完成 [原题](../../problem.md) 的全部要求。
* **一句话结论**　同一磁场生成的径向空间只有一份具有应力对称性的维三初级多重态，其通量对磁场和应力自身给出共形变换，而这份格点应力的普通随机涨落在连续极限中不紧。

**分题。** Ising III 研究应力张量本身，包括 $C_T$ 的定义和 Ward 归一化。[Ising IV　从临界格点自旋关联提取 CFT 数据](../20261216-ising-iv-lattice-data/ATTEMPT.md) 集中陈述 $\Delta_\sigma,C_T,n_B,n_F$ 的测量。原有 [两条 Lean 声明的分工](../20261216-ising-iv-lattice-data/scope.md#原有两条定理) 单列于 IV。

## 命题与依赖

| 物理问题 | 结论 | 用到的结果 |
| --- | --- | --- |
| [有没有第二份应力](fusion.md#唯一性) | 翻号偶、空间反演偶的维三自旋二初级多重态重数为一。单位平移荷固定其倍数 | 磁径向空间的剪切单重性和非零应力态 |
| [怎样从磁场恢复应力](fusion.md#磁点对) | 磁点对沿正交方向作差，按实际间距的三次幂缩放，系数为 $-3\Delta/(8\pi C_T)$ | 构造中的磁对投影和 $TT,T\sigma\sigma$ |
| [应力对自身如何作用](charge.md) | 任意分离磁场与应力乘积上，围住单个插入的通量给出该插入的完整无穷小共形变换 | 单应力磁 Ward、分离协变与守恒、固定外区磁对极限 |
| [应力三点有几个独立结构](structure.md) | 两种共线极化确定分离的 $\langle TTT\rangle$，伸缩荷固定 $n_B+n_F=C_T/C_T^{\mathrm{free}}$ | 守恒、反射和共形协变。和式另用应力对自身的伸缩荷 |
| [零横向动量与长波响应](covariance.md) | 横面比值为 $\pi/4$ 和 $0$。同一模板的真空二点扣除零阶和二阶局部项后给出横向无迹的 $\pi^2 C_T\lvert k\rvert^3/24$ | 允许移动格点的应力二点极限 |
| [能否把格点应力当作普通随机场取极限](fluctuation.md) | 任意非零无迹对称测试下，这份模板即使减去任意确定性常数也不紧。一般两磁 Ward 实现还有固定剪切下的范数障碍 | 模板的二次自旋形式及有限能。方差上界另用移动二点。一般情形用磁矩不等式和两磁 Ward |

[六自旋反解的原始推导](three-point.md) 留在原路径，作为 [IV 主公式](../20261216-ising-iv-lattice-data/ATTEMPT.md#共同结论) 的计算依据。

[另外的本机结论](candidate.md) 包括实时间应力、应力生成翻号偶部、高自旋守恒流的排除及逐格守恒的阻碍。这些原稿的物理结论和额外依赖分列在该页。

## 共同单位

固定 $\mathbb{Z}^3$ 上单位最近邻耦合、零场、$\beta_c$ 的无限体积自由态 $\nu$。格点期望均在同一原格态取得。记 $X_a(f)=z(a)a^3\sum_x s_x f(ax)$。用 [Ising III 工作稿的磁场单位][magnetic]，$\sigma$ 满足 $\langle\sigma(x)\sigma(y)\rangle=\lvert x-y\rvert^{-2\Delta}$。这里不需要预设原格磁场的纯幂振幅。

记 $A:C=\sum_{i,j}A_{ij}C_{ij}$，$T_A=A:T$，$I_y=\mathbf{1}-2\hat{y}\otimes\hat{y}$。采用 [同一圈格点上的模板][template]，其中 $\ell_D,\ell_F>0$，$i\ne j$ 时

$$
\begin{aligned}
P_i(z)&=\tfrac{1}{2}s_z(s_{z+e_i}+s_{z-e_i}),&
\bar{P}&=\tfrac{1}{3}\sum_iP_i,\\
F_{ij}(z)&=s_zs_{z+e_i+e_j}-s_{z+e_i}s_{z+e_j},\\
B_{ii}(z)&=-\frac{P_i(z)-\bar{P}(z)}{\ell_D},&
B_{ij}(z)&=-\frac{1}{4\ell_F}\sum_{b,c=0}^{1}F_{ij}(z-be_i-ce_j).
\end{aligned}
$$

单次测试取 $\sum_z B(z):H(az)$。分离点取 $a^{-3}B(z)$。这两个约定相差的体积元是 $a^3$。[已有应力定理][stress] 给出单次磁 Ward、分离混合极限、守恒与共形协变，以及对任意对称无迹 $A,C$ 和任意 $ap_a\to y\ne0$，

$$
\lim_{a\downarrow0} a^{-6}\mathbb{E}\big[(A:B(0))(C:B(p_a))\big]
=\langle T_A(0)T_C(y)\rangle
=\frac{C_T}{\lvert y\rvert^6}A:(I_y C I_y),\qquad C_T>0.
$$

[已有 $C_T$ 测量][measure] 消去 $\ell_D,\ell_F$。本次用到径向空间或壳代表之处还要读构造的证明。仅由两个定理的题面不能推出全部表项。

## 原稿定位

* 本仓 [应力目标](../20261215-stress-under-e/ATTEMPT.md) 和 [三点读数](../20261215-stress-under-e/three-point.md) 是这次推导的起点。读取时本仓已有提交为 `6f31ddc8`。
* [Ising III 工作稿][paper] 为本机 `stress-tensor/v6/en/paper.tex`。磁场、模板和应力入口依次为 `sec:input`、`eq:template`、`thm:stress`。单重性、固定外区极限与三点标定可按 `sec:simplicity`、`eq:shell-fusion`、`eq:raw-M` 定位。阅读版本的 SHA-256 为 `c54203ac9e219775dc61bc0e16ac3591cfb6d0696cc0761bb78ee587d26e7064`。
* [应力入口][lattice] 和 [测量入口][measurement] 给出实际 Lean 量词。新增推导是本目录的数学稿。跨仓链接按本机 Research 工作区的相对位置解析。
* [系数复算](check.py) 只用有理数核对三点守恒的线性条件、自由结构投影、Ward 和式及横面积分。运行 `uv run python check.py`。其范围不包括任何极限的证明。

[magnetic]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v6/en/paper.tex#L91
[template]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v6/en/paper.tex#L127
[stress]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v6/en/paper.tex#L174
[measure]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v6/en/paper.tex#L277
[paper]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v6/en/paper.tex
[lattice]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/stress-tensor-lean/output/StressTensor/Comparator/Lattice.lean
[measurement]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/stress-tensor-lean/output/StressTensor/Comparator/Measurement.lean
