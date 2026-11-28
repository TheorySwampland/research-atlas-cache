# 固定类型的 collinear 角动量下界（手征修正版）

父普通类型为 \(\lambda=(9,9,9,0)\)。其分支为
\[
\operatorname{Res}_{\mathrm{Spin}(8)}V_\lambda
=\bigoplus_{r=0}^{9}V_{(9,9,r,0)},
\qquad
\operatorname{Res}_{\mathrm{Spin}(7)}V_\lambda
=\bigoplus_{s=0}^{9}\bigoplus_{t=0}^{s}
(s-t+1)V_{(9,s,t)}.
\]
父表示限制后出现的 Spin(7) 不可约分量总重数为 220；这不是实际 fast–parent Hom 空间的维数。

## 实际快模 fiber

Spin(8) 下每个有向根的一量子因子是
\[
U_\pm=V_8\oplus S_\pm,
\]
而不是将两个半旋量合并的 24 维可约表示。物理 Cartan Clifford 因子贡献两个 \(U_+\) 与两个 \(U_-\)。主占据 fiber 的手征分解为
\[
\begin{aligned}
\mathcal F_P&=U_+^{\widehat\otimes3}\widehat\otimes U_-^{\widehat\otimes3},\\
\mathcal F_{T_+}&=U_+^{\widehat\otimes3}\widehat\otimes U_-^{\widehat\otimes4},\
\mathcal F_{T_-}&=U_+^{\widehat\otimes4}\widehat\otimes U_-^{\widehat\otimes3},\\
\mathcal F_D&=U_+^{\widehat\otimes4}\widehat\otimes U_-^{\widehat\otimes4}.
\end{aligned}
\]
限制到 Spin(7) 后 \(U_+\) 与 \(U_-\) 才都变为 \(1\oplus7\oplus8\)。完整手征 character 和支持函数见 [chirality-resolved-fixed-type-support.md](chirality-resolved-fixed-type-support.md)。

## 必要角动量

父分支 \(V_{(9,9,r,0)}\) 的第一坐标为 9。法向次数 \(l\) 的 Spin(8) 谐波是 \(\mathcal H_l=V_{(l,0,0,0)}\)。用完整 Spin(8) 支持函数而非只用一个坐标，可得
\[
\begin{aligned}
P:&\quad l\ge12+\max(0,r-3),\\
T_+:&\quad l\ge11+\max(0,r-3),\\
T_-:&\quad l\ge\left\lceil11+\max(0,r-\tfrac72)\right\rceil,\\
D:&\quad l\ge10+\max(0,r-4).
\end{aligned}
\]
两个 triangle circulations 均须保留；取较弱者给出原 chirality-blind 界。最高父分支 \(r=9\) 时，\(P,T,D\) 均至少要求 \(l=18,17,15\)。

径向密度酉变换后的逆平方系数为
\[
\frac{(l+3)^2-\tfrac14}{2}\frac{h^2}{\rho^2}.
\]
故最高分支的系数至少为 \(1763/8,1599/8,1295/8\)。

## 解释与限制

这些是权支撑给出的必要次数，不是精确 tensor-product decomposition；最低允许次数未必出现。固定父类型在 collinear stratum 的零阶 trace 确实消失，因为父 Spin(7) 分支的第一坐标为 9，而主快 fiber 的第一坐标至多为 8。其高阶 Taylor jet 必须由法向谐波补足。

下一步必须使用手征分辨的四个真实 fiber，计算
\[
\operatorname{Hom}_{\mathrm{Spin}(8)}
\left(V_{(9,9,r,0)},\mathcal F_j\otimes\mathcal H_l\right),
\]
并施加物理费米宇称、Weyl 识别和实际 Yukawa/bend maps。必要权界本身不证明共同核为空，也不推出辐射或谱结论。
