# 三维临界 Ising 二点函数的严格红外幂隙

**目标**　在原格上判定轴向二点函数的下对数指数 $p_*$ 能否等于 Coulomb 值 $1$。

**路线**　在 Coulomb 尺度选择定理给出的同一列半径上，用格点二点上界控制平方泡，再把平方泡代入原磁窗的四阶累积量下界。

**状态**　下端点排除是下列两项仓内手稿结果的推论。证明使用二阶与四阶矩，允许二点函数的对数斜率随尺度振荡。

**结论**　$p_*>1$，故存在 $\delta>0$ 和 $C<\infty$，使三维临界二点函数在整个格上满足 $G(x)\le C(1+\|x\|_\infty)^{-1-\delta}$。

## 模型与观测量

取 $\mathbb Z^3$ 上单位耦合、最近邻、零场铁磁 Ising 模型在 $\beta_c$ 的无限体积自由态。令 $G(x)=\langle\sigma_0\sigma_x\rangle$，$q(r)=G(r e_1)$，其中 $r$ 为正整数。记

$$
Q_R=[-R,R]^3\cap\mathbb Z^3,\qquad
\chi_R=\sum_{x\in Q_R}G(x),\qquad B_R=\sum_{x\in Q_R}G(x)^2,\qquad
p_*=\liminf_{r\to\infty}\frac{-\log q(r)}{\log r}.
$$

固定一个非负 $f\in C_c^\infty(\mathbb R^3)$，使它在某个立方体上有严格正下界。令 $M_R(f)=\sum_x f(x/R)\sigma_x$。零场对称性给 $\langle M_R(f)\rangle=0$，故方差归一的四阶缺口为

$$
d_R(f)=\frac{-\kappa_4(M_R(f))}{\operatorname{Var}(M_R(f))^2}
      =3-\frac{\langle M_R(f)^4\rangle}{\langle M_R(f)^2\rangle^2}.
$$

## 同一列半径上的矛盾

已有红外界给 $p_*\ge1$。反设 $p_*=1$。Coulomb 尺度选择定理给出整数 $R_j\to\infty$、$\varepsilon_j\downarrow0$ 以及场强因子 $b_{R_j}>0$。沿这列半径，$b_{R_j}M_{R_j}(f)$ 的二、四阶矩分别趋于 $v_f$、$3v_f^2$，其中 $v_f$ 是归一化无质量 GFF 在 $f$ 上的方差。其协方差核为 $c/|x-y|$，故 $v_f>0$。场强因子在矩比中相消，于是 $d_{R_j}(f)\to0$。[尺度选择定理与指数范围](https://github.com/TheorySwampland/ising-model-cache/blob/a6dd9582e5b939c889a9ac647d4af1374411c236/research/critical-3d-ising-lorentzian/work/coulomb-scale-selection.md#L3-L17) · [极限协方差与归一化](https://github.com/TheorySwampland/ising-model-cache/blob/a6dd9582e5b939c889a9ac647d4af1374411c236/research/critical-3d-ising-lorentzian/work/coulomb-scale-selection.md#L44-L60)

这个定理同时在每个 $R=R_j$ 给出覆盖整个 $Q_R$ 的格点估计，包括 $z=0$。以下 $C$ 均可取为与 $j$ 无关的常数。[同列点态界，式 (6)](https://github.com/TheorySwampland/ising-model-cache/blob/a6dd9582e5b939c889a9ac647d4af1374411c236/research/critical-3d-ising-lorentzian/work/coulomb-scale-selection.md#L62-L71)

$$
G(z)\le C\frac{\chi_R}{R^3}
       \left(\frac{R}{1+\|z\|_\infty}\right)^{1+\varepsilon_j}.
$$

立方壳 $\{z:\|z\|_\infty=k\}$ 至多含 $C(1+k)^2$ 个格点。把上式平方并逐壳求和，对充分大的 $j$ 有 $0\le\varepsilon_j\le1/4$，故

$$
\begin{aligned}
B_R
&\le C\frac{\chi_R^2}{R^6}\,R^{2+2\varepsilon_j}
       \sum_{k=0}^R (1+k)^{-2\varepsilon_j}\\
&\le C'\frac{\chi_R^2}{R^6}\,R^{2+2\varepsilon_j}R^{1-2\varepsilon_j}
 = C'\frac{\chi_R^2}{R^3}.
\end{aligned}
$$

积分比较中的因子 $(1-2\varepsilon_j)^{-1}\le2$，所以第二行的 $C'$ 对整列有效。另一方面，四点反泡图下界适用于同一无限体积自由态中的固定磁窗 $f$，对每个充分大的整数 $R$ 给出下式，其中原稿的 $u_R$ 即上文的 $\chi_R$。[反泡图下界，式 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/a6dd9582e5b939c889a9ac647d4af1374411c236/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md#L10-L14) · [从有限图到固定磁窗](https://github.com/TheorySwampland/ising-model-cache/blob/a6dd9582e5b939c889a9ac647d4af1374411c236/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md#L48-L50)

$$
d_R(f)\ \ge\ c_f\,\frac{\chi_R^2}{R^3 B_R}.
$$

取 $R=R_j$ 得 $d_{R_j}(f)\ge c_f/C'>0$，与上述四阶矩极限矛盾。因此 $p_*>1$。

## 对原题的含义

任取 $0<\delta<p_*-1$。由下极限的定义，一切充分大的整数 $r$ 都有 $q(r)\le r^{-1-\delta}$。MMS 比较 $G(x)\le q(\|x\|_\infty)$ 将此界推广到全格，有限个小半径吸收到常数中。若轴向临界指数由 $q(r)=r^{-1-\eta+o(1)}$ 定义且存在，则 $\eta=p_*-1>0$；若另有磁尺度维数满足 $2\Delta_\sigma=1+\eta$，则 $\Delta_\sigma>1/2$。[原格的 MMS 比较](https://github.com/TheorySwampland/ising-model-cache/blob/a6dd9582e5b939c889a9ac647d4af1374411c236/research/critical-3d-ising-lorentzian/work/coulomb-scale-selection.md#L17)

磁化率也得到严格的指数界。设 $\rho=\limsup_{R\to\infty}\log\chi_R/\log R$，$\ell=\liminf_{R\to\infty}\log\chi_R/\log R$。按壳使用 $q(r)$ 的上界，并在实现 $p_*$ 的子列上用 $\chi_R\ge c R^3q(R)$，得 $\rho=3-p_*<2$。再代入 Atlas 同题已推得的 $\ell\ge 2\rho/(2\rho-1)$，便有 $\ell>4/3$。[二点指数与磁化率的对应](https://github.com/TheorySwampland/ising-model-cache/blob/a6dd9582e5b939c889a9ac647d4af1374411c236/research/critical-3d-ising-lorentzian/work/coulomb-scale-selection.md#L17) · [磁化率指数约束及证明](https://github.com/TheorySwampland/research-atlas-cache/blob/95d878bbcc8906874c60999968e04a98f879742b/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/susceptibility-exponent-constraint.md#L3-L21)

结合已有上界，现有范围是 $1<p_*\le3/2$。当 $p_*<3/2$ 时，反泡图手稿已推出至少一条非高斯场子列。$p_*=3/2$ 仍可能成立，本推论在该端点留下非高斯性问题。临界指数的存在与数值、固定振幅、全尺度场极限及其 Möbius 协变性仍属原题的开放部分。[非高斯子列判据](https://github.com/TheorySwampland/ising-model-cache/blob/a6dd9582e5b939c889a9ac647d4af1374411c236/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md#L50-L61) · [问题 0013](../../problem.md)
