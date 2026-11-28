# 固定类型的 collinear 角动量下界

本 note 把父表示分支与实际 BFSS 快模 fiber 接起来。目标是修正一个容易混淆的点：父表示限制中出现 220 个 Spin(7) 不可约分量，并不意味着实际 fast–parent intertwiner 有 220 维；后者必须用真实快模表示计算。

## 实际 fiber 的 Spin(8) 表示

令 (G_0=mathrm{Spin}(8)) 固定 collinear 长轴，(H=mathrm{Spin}(7)) 再固定一个法向方向。取 (G_0) 正交最高权坐标。单个有向根的一量子空间是
[
U=V_8oplus S_+oplus S_-,
]
其中 (V_8) 的最高权为 ((1,0,0,0))，两个半旋量的最高权为
((	frac12,	frac12,	frac12,pm	frac12))。因此
[
max{	ext{第一正交权坐标 of }U}=1.
]

物理 Cartan Clifford 模块不是可丢弃的 spectator。按主仓实际分解，它是四个 (U) 因子的 graded tensor product；等价地，单个 Cartan (mathrm{Cl}_{16}) 模块在 (G_0) 下的 character 是 (44oplus84oplus128)，其最大第一正交权坐标为 2。故完整主占据 fibers 为
[
mathcal F_Psimeq U^{widehatotimes6},qquad
mathcal F_Tsimeq U^{widehatotimes7},qquad
mathcal F_Dsimeq U^{widehatotimes8}.
	ag{1}
]
这与主仓的完整 Cartan 因子计数一致；不能先删掉 Cartan 再做分支。

于是实际 fiber 的第一最高权坐标满足
[
oxed{
maxmu_1(mathcal F_P)le6,quad
maxmu_1(mathcal F_T)le7,quad
maxmu_1(mathcal F_D)le8.
}
	ag{2}
]
这些上界由所有因子取向量最高权的张量达到，故是 sharp 的 fiber 支撑上界。

## 与固定父类型的精确接合

对 (lambda=(9,9,9,0))，
(mathrm{Spin}(9)downarrow G_0) 的 interlacing 给出
[
operatorname{Res}_{G_0}V_lambda
=igoplus_{r=0}^{9}V_{(9,9,r,0)}.
	ag{3}
]
每个父分支的第一坐标都是 9。

在 collinear 法向 Cartesian Taylor 展开中，次数 (l) 的齐次谐波是 (G_0) 表示
[
mathcal H_l=V_{(l,0,0,0)}.
]
其与快 fiber 相乘时，第一最高权坐标至多增加 (l)。因此任何在该父类型中非零的平滑 collinear 系数，必须满足
[
9le l+maxmu_1(mathcal F_j).
]
由 (2) 得到必要条件
[
oxed{
lge3quad(P),qquad
lge2quad(T),qquad
lge1quad(D).
}
	ag{4}
]
这是由实际 Spin(8) 快 fiber 与父分支推出的必要角动量下界；不把它误称为每个 (l) 都出现，也不声称这些最低阶必然存在。第二、第三、第四最高权坐标的约束还可能把实际最低阶进一步提高。

## 对径向算子的影响

固定普通类型的 collinear 约化中，法向谐波 (l) 的精确主奇异径向项为
[
-rac{h^2}{2}left(
partial_ho^2+rac7hopartial_ho
-rac{l(l+6)}{ho^2}
ight).
]
径向密度酉变换后为
[
rac{h^2}{2}left[
-partial_ho^2+
rac{(l+3)^2-	frac14}{ho^2}
ight].
]
因此固定 ((9,9,9,0)) 下三个主占据至少承受
[
egin{array}{c|c|c}
	ext{occupation}&l_{min}&(l+3)^2-	frac14\
P&3&143/4\
T&2&99/4\
D&1&63/4
end{array}
	ag{5}
]
的逆平方系数。完整角动量仍由父与快 fiber 的对角 Spin(8) 作用
[
C_8(T)=C_8(S^{\rm fast})+C_8(J^\lambda)
-2\sum_A S_A^{\rm fast}\otimes(J_A^\lambda)^t
]
决定；(5) 是其谐波分块后的必要下界，不可把父 Casimir 单独代入取代它。

## 研究含义

这给出了固定诊断类型下一个真实的、不可通过标量 seed 投影绕开的几何障碍：三种主占据的 collinear trace 都必须消失到正阶，且 triangle 至少二阶、long pair 至少三阶。此前用固定方向 coherent packet 证明的局部转换概率不能直接转成该固定父类型的下界；必须先在完整 intertwiner/radial 系统中传播这些最低允许谐波，并保留 Yukawa、Berry、简并和相干返回。

下一步的决定性任务不是再算一次父表示 branching，而是构造 (3) 与 (1) 的实际 tensor-product 分解，确定每个允许 (l) 的
\[
\operatorname{Hom}_{G_0}
\left(V_{(9,9,r,0)},\mathcal F_j\otimes\mathcal H_l\right)
\]
及 crossing 矩阵元。其后才可判断固定类型径向矩阵系统是否有可用的全局逃逸或是否存在精确暗通道。

**范围：** 这是精确最高权支撑与径向必要条件。它没有证明实际矩阵系统的传播、辐射单射、嵌入本征态或谱上界；不使用数值。
