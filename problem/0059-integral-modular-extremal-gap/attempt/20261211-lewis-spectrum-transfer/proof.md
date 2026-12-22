# 从 Lewis 的两个谱定理到 Atlas 59

## 结论与依赖

在[题面](../../problem.md)的每手征归一化下，令 $c>1$ 为实数，$n=c-1$，$a=n/12$，并记

$$
s=\frac1{\Lambda_V}
=\frac{\pi^2+4\operatorname{arsinh}^2(1)}{12\pi^2}
=0.10956942035792\ldots,\qquad
\bar\xi=\frac{\operatorname{arsinh}^2(1)}{3\pi^2}=s-\frac1{12}.
$$

常数见 Lewis [式 (1.1)](https://hexagonmath.org/pdf/2612.00849v1#page=4) 与 [`Constants.lean`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Constants.lean#L28-L78)。若以总中心荷 $2c$ 为分母，数值为 $s/2$。本题始终以 $c$ 为分母。

**上界不依赖整数自旋的区间估计。** 接受下文的外部热上界 U 即有 $\gamma_{\mathbb Z}\le\gamma_{\mathbb R}\le s$。

**匹配结论依赖计算机辅助下界。** 再接受外部存在定理 L，包括它所用的[区间估计](audit.md)，便有

$$
\boxed{\gamma_{\mathbb Z}=\gamma_{\mathbb R}=s}.
$$

事实上，两类 $D\in\{\mathbb Z,\mathbb R\}$ 都满足
$$
G_D(c)=s n + A_{\rm opt}n^{1/3}+o(n^{1/3})\qquad(c\to\infty).
$$
这里 $A_{\rm opt}$ 是 Lewis 的第一 Airy 零点系数。确定斜率只用到它是与 $c$ 无关的常数。对这两类离散谱取上确界的论证如下。

## 外部输入

### 热上界 U

Lewis [定理 A.3，第 38 页](https://hexagonmath.org/pdf/2612.00849v1#page=38)直接量化热谱。合用[推论 C.2，式 (C.4)，第 46 页](https://hexagonmath.org/pdf/2612.00849v1#page=46)及[其适用范围](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/modular_bootstrap_gap_proof.tex#L51-L73)，可得 Virasoro 上界，详见补充定理 S8.1、S9.23。取其[逐谱形式](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/FiveTerm/UpperFiveTermPaper.lean#L29-L97) `spinless_spectral_gap`。存在 $C_+>0$ 和 $n_0\ge24$，对每个实数 $n\ge n_0$ 以及每个 [`AdmissibleSpectrum virasoroProblem (n / 12)`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Crossing/Setup.lean#L1452-L1468)，存在一项 $i$ 使
$$
a+t_i < U(n):=P_5(n)+(C_++1)\frac{\log n}{n},\qquad
P_5(n)=sn+A_{\rm opt}n^{1/3}+c_0^*+c_1^{\rm Langer}n^{-1/3}+d_2^*n^{-2/3}.
$$
其中 $+1$ 来自源码把非严格上界写为严格逐谱界。$C_+$ 和 $n_0$ 在谱量词之前选取。

### 整数见证 L

采用[补充定理 S21.5，式 (S21.21) 及证明](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/integrality_lattice.tex#L172-L226)在 $\Omega_0^{\mathbb Z}$ 上的构造部分。它明列[主文定理 L.1](https://hexagonmath.org/pdf/2612.00849v1#page=109)所用的计算前提。[源码的存在形式](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Spin/SpinZL8Corollaries.lean#L153-L161)是 `int6_exists_int_spectrum_of_enclosures`，显式接收 `SpinZAuxEnclosure` 和 `SpinZEnclosures`。对每个固定 $\delta>0$，对所有充分大的实 $c$，存在正测度 $\nu$，满足下列性质。

* [支撑约束](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Spin/Defs.lean#L216-L222)为 $\nu(X^c)=0$，其中
    $$
    X=\{(u,v):u,v\ge0,\ u-v\in\mathbb Z,\ u+v\ge T_\delta(c)\},\qquad
    T_\delta(c)=\bar\xi n+(A_{\rm opt}-\delta)n^{1/3}.
    $$
    [`spinZGapThr`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Integrality/Lattice/LatReserve.lean#L79-L82)度量移位后的能量 $u+v$。
* [`IsIntegerCounting`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Integrality/IntClosed.lean#L42-L48) 给出集合 $B\subset\mathbb R^2$、正整数 $m_p$，使 $\nu=\sum_{p\in B}m_p\delta_p$，且每个紧集与 $B$ 的交有限。
* [`SpinCrossingMeasureOn`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Spin/SpinDDefs.lean#L74-L83) 给出所有正温度下的对角 Laplace 可积性以及[双温交叉](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Spin/Defs.lean#L330-L346)。存在定理还给出所有正实双温的联合可积性。下文把交叉式展开为式 (1)。

这两项是引入的外部结果。只用主文 (5.6) 的整数自旋正测度可能保留连续能量。补充定理 S12.12 的热整数谱缺少角势约束。S16.5 允许连续自旋。三者均不能充当 L。S21.5 同时具备所需的两种整数性。其对称版本也可用，本题无需左右交换对称性。

## 谱与模不变性的对应

这里用 Lewis 补充材料 §S21 的 $E$，等于 [Chang–Liu–Ma 式 (2.2)–(2.4)](https://arxiv.org/html/2609.39930v1#S2.SS1) 的 $\widehat E$，与柱面能量 $\Delta-c/12$ 相差 $1/12$。记 $u=h-a/2$，$v=\bar h-a/2$，$E=u+v$，$J=u-v$。则 $\Delta=a+E$，$J=h-\bar h$。非真空手征阈值恰是 $u,v\ge0$。取按权重对合并的可数支撑 $B\subset[0,\infty)^2$ 和正权 $m_p$，先只假定 $\sum_{p\in B}m_p e^{-tE_p}<\infty$ 对一切 $t>0$ 成立。定义

$$
Q_a(z)=e^{\pi a z}(1-e^{-2\pi z}),\qquad
F(z,w)=Q_a(z)Q_a(w)+\sum_{p=(u,v)\in B}m_p e^{-2\pi(zu+wv)} .
$$

对来自 L 的谱，把[主文 (K.1)–(K.2)](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/spinning_dual.tex#L9-L20)中的真空差项移到左侧，得
$$
\sqrt{br}\,F(b,r)=F(1/b,1/r)\qquad(b,r>0). \tag{1}
$$
这里两项指数积分都可分开求和，因为它们分别受正的对角温度 $\min(b,r)$、$\min(1/b,1/r)$ 控制。真空因子各出现一次。

[比较仓的特征标与配分函数](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/lean/ResearchAtlas/Atlas0059IntegralModularExtremalGap/Integrality/Definition.lean#L35-L51)使用环面指数 $q^\alpha=\exp(2\pi i\tau\alpha)$。代入 $\tau=x+iy$ 后逐项得到
$$
|\eta(\tau)|^2 Z(\tau,\bar\tau)=F(y-ix,y+ix). \tag{2}
$$
确实，非真空项为 $m_pe^{-2\pi yE_p}e^{2\pi ixJ_p}$，绝对收敛。真空为 $e^{2\pi ay}|1-e^{2\pi i\tau}|^2$。所需的 Dedekind 变换律及非零性见本机既有 [`Eta.lean`](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/dcf0ce096949826dd2a836e15c336cef0af234e3/research/modular-bootstrap-conjecture-d-lean-3/output/GapFamily/Analytic/Foundation/Eta.lean#L25-L73)。

**从正实双温恢复整个上半平面。** 这一步对应 Lewis [补充定理 S13.1(a)](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/spinning_foundations.tex#L67-L78)。以下给出只用一元恒等定理的证明。固定 $y>0$，在连通带 $|\operatorname{Im}z|<y$ 上令 $b=y-iz,\ r=y+iz$，考察
$$
H_y(z)=\sqrt{y^2+z^2}\,F(b,r)-F(1/b,1/r).
$$
这里 $b,r$ 及其倒数都在右半平面，且 $\operatorname{Re}(y^2+z^2)=y^2+(\operatorname{Re}z)^2-(\operatorname{Im}z)^2>0$，故可取一个主平方根。带内任一非空紧集上，四个实部有共同正下界 $\sigma$。两级数的每项模均不超过 $m_pe^{-2\pi\sigma E_p}$，从而局部一致绝对收敛，$H_y$ 全纯。

式 (1) 使 $H_y$ 在虚轴段 $z=i t,\ |t|<y$ 上消失，故也在所有实 $x$ 处消失。此时 $b=-i\tau,\ r=i\bar\tau$，施行 $S$ 正好把二者同时取倒数，平方根为 $|\tau|$。由 $|\eta(-1/\tau)|^2=|\tau||\eta(\tau)|^2$ 及 (2) 得 $Z(S\tau)=Z(\tau)$。反向也成立，因为实轴上的消失同样推出全带消失，任意 $b,r>0$ 可取 $y=(b+r)/2,\ z=i(b-r)/2$。只给热对角线 $b=r$ 时，每个带内只知道 $H_y(0)=0$，不能这样使用恒等定理。

**平移。** $T$ 将每个非真空项乘以 $e^{2\pi iJ_p}=1$，真空两手征的平移相位抵消，$|\eta(\tau+1)|^2=|\eta(\tau)|^2$。所以 $Z(T\tau)=Z(\tau)$。这两个论证都没有对谱作交换平均。

## 上界

任取 Atlas 正实重数谱。局部有限性使支撑成为按正整数维数截断的有限集之可数并。任取支撑点，在不超过它的维数的有限非空集上取最小值，就得到全谱最小值。这也说明 [`gap`](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/lean/ResearchAtlas/Atlas0059IntegralModularExtremalGap/Integrality/Definition.lean#L67-L78) 中的 `sInf` 与 $\Delta_1$ 一致。

题面也可把 $Z$ 看成函数，比较仓直接量化谱。两种读法的隙相同。令 $L_Z(\beta)=F(\beta,\beta)-Q_a(\beta)^2$ 和 $e_1=\Delta_1-a$。当 $\beta\to\infty$ 时，
$$
e^{2\pi\beta e_1}L_Z(\beta)=\sum_p m_p e^{-2\pi\beta(E_p-e_1)}
\ \longrightarrow\ \sum_{E_p=e_1}m_p\in(0,\infty).
$$
由 $\beta=1$ 的可和序列支配即得。故 $e_1=-\lim_{\beta\to\infty}\log L_Z(\beta)/(2\pi\beta)$，只由 $Z$ 决定。

以每个不同权重对作一个指标 $i$，取 $t_i=E_i$，$d_i=m_i$。允许不同指标有相同的 $t_i$。题面的严格截断与比较仓的闭截断等价，因为 $\{\Delta\le D\}\subset\{\Delta<D+1\}$，反向只需取子集。有 $d_i>0$，$t_i\ge0>-a$，且 $t_i\le R$ 等价于 $\Delta_i\le R+a$。热和满足
$$
\sum_i d_i e^{-2\pi\beta t_i}
=e^{2\pi\beta a}\sum_i d_i e^{-2\pi\beta\Delta_i}<\infty .
$$
沿 $\tau=i\beta$ 直接由 $S$ 不变性及 (2) 得 $F(\beta,\beta)=\beta^{-1}F(1/\beta,1/\beta)$。这正是 [`virasoroProblem`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Crossing/Setup.lean#L120-L138) 的权一交叉，真空多项式为 $(1-e^{-2\pi\beta})^2$。此时定理 A.3 的总位移为 $1+1=2$，$n\ge24$ 已满足 $n\ge12\cdot 2$。因此 U 的全部假设均满足，包含有 $E_i=0$ 的情形。

由 U 选出的态给出 $\Delta_1\le a+t_i<U(n)$。取上确界时保留弱不等式。$U(n)>0$ 最终成立，故空类的值 $0$ 也在上界内。整数谱包含于本题的离散实重数谱，于是对一切充分大的实 $c$，
$$
0\le G_{\mathbb Z}(c)\le G_{\mathbb R}(c)\le U(n)=sn+A_{\rm opt}n^{1/3}+O(1). \tag{3}
$$

## 下界

取 L 的任一见证。若 $p\in B\setminus X$，则 $\nu(X^c)\ge\nu(\{p\})\ge1$，矛盾。故所有原子都在 $X$。$B$ 与每个闭有界方框的交有限，故可数。$B$ 不可能为空。否则取 $b=r=2$，式 (1) 要求 $2Q_a(2)^2=Q_a(1/2)^2$，而 $a>0$ 时 $Q_a$ 在正实轴上严格递增且为正。

将 $p=(u,v)$ 平移为 $(h,\bar h)=(u+a/2,v+a/2)$，保留 $m_p$。平移单射，阈值与整数自旋成立。维数 $\le D$ 的原子在紧三角形 $u,v\ge0,\ u+v\le D-a$ 内，当 $D<a$ 时为空。每个原子的重数是有限正整数，故计重后仍有限。取 $\beta=t/(2\pi)>0$，
$$
\sum_{p\in B}m_p e^{-t\Delta_p}=e^{-ta}\int e^{-2\pi\beta(u+v)}\,d\nu(u,v)<\infty .
$$
这就给齐了 (1)–(2) 所需的条件。加上单份真空即为 Atlas 谱，非真空两手征均严格为正，且 $S,T$ 均保持配分函数。由支撑下界，对每个固定 $\delta>0$、一切充分大的实 $c$，**存在** $Z_c\in\mathcal U_c$ 使
$$
\Delta_1(Z_c)\ge a+T_\delta(c)=sn+(A_{\rm opt}-\delta)n^{1/3}. \tag{4}
$$
这里用的是 $a+\bar\xi n=sn$。没有假设构造的最小值恰好落在截断处。

反过来，把任意 Atlas 整数谱的非真空点减去 $(a/2,a/2)$ 并按原重数取 Dirac 和，紧集上的总维数有上界，故满足 `IsIntegerCounting`。由 (2) 及上述反向延拓，它满足 (1)。因此在每个 $c>1$、每个 $T>0$，存在 $\Delta_1\ge a+T$ 的 Atlas 整数谱，当且仅当存在满足 L 中三项测度条件、把 $T_\delta(c)$ 换成 $T$ 的见证。这个存在性等价避开了[上游只取正移位阈值的定义](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Spin/SpinIntObstruction.lean#L40-L55)在空集上的约定。实重数对应也要求支撑离散且每个紧集上有限，不能直接换成所有正测度。

## 量词与比较

固定 $\delta=1$ 即足以确定斜率。(3) 的上界及 (4) 的下界分别除以 $c=n+1$ 都趋于 $s$。给定 $\epsilon>0$，有 $C_\epsilon>1$ 使一切实 $c\ge C_\epsilon$ 的每个实重数谱都满足 $\Delta_1/c\le s+\epsilon$，且每个这样的 $c$ 都有整数谱满足 $\Delta_1/c\ge s-\epsilon$。给定任意 $C>1$，取 $c\ge\max(C,C_\epsilon)$ 即兑现原题第二条量词。或者逐次取 $\epsilon=1/k$ 并加上 $c_k\ge k+1$，所得整数谱序列的归一化隙趋于 $s$。无需有效的起始荷数。

于是两类的 $G_D(c)/c$ 实际都有普通极限 $s$。进一步，由 (3)–(4) 可得对每个 $\delta>0$，最终
$$
A_{\rm opt}-\delta\le \frac{G_D(c)-sn}{n^{1/3}}\le A_{\rm opt}+O(n^{-1/3}).
$$
先取上下极限，再让 $\delta\downarrow0$，得到同一个 Airy 项，以及 $0\le G_{\mathbb R}(c)-G_{\mathbb Z}(c)=o(n^{1/3})$。不推出固定 $c$ 的最优值相等，不涉及 OPE 或完整 CFT 的存在。

## 比较仓的候选陈述

记 $I(d)\equiv\exists k\in\mathbb N,\ d=k$，$R(d)\equiv\mathrm{True}$。正性已由 [`Admissible.coefficient`](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/lean/ResearchAtlas/Atlas0059IntegralModularExtremalGap/Integrality/Definition.lean#L55-L65) 单独要求。建议保留原判定对象，取下列**数学目标**，其中 `s` 指上文的精确实数。

```text
slope I = ENNReal.ofReal s
slope R = ENNReal.ofReal s
slope I = slope R
```

用比较仓原命名空间展开主目标，可写成下面的命题类型。常数用上游同名的 Mathlib 函数 $\operatorname{arsinh}$，所需导入见 [`Constants.lean`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Constants.lean#L1-L5)。

```lean
slope (fun d => ∃ k : ℕ, d = (k : ℝ)) =
  ENNReal.ofReal ((Real.pi ^ 2 + 4 * Real.arsinh 1 ^ 2) / (12 * Real.pi ^ 2))
```

上面三个目标的第一行补齐 [`statement.md`](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0059-integral-modular-extremal-gap/statement.md) 尚未指定的答案，第三行正是 [`integral_slope_eq_real_slope`](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/lean/ResearchAtlas/Atlas0059IntegralModularExtremalGap/Integrality/Challenge.lean#L9-L12)。对 $c>1$ 归一化与非空有界谱类的上确界相容，空类在 `ENNReal` 中取底元。也可直接逐谱用 (3) 的上界控制 `iSup`，用 (4) 的见证项控制下界，再取实 $c$ 的 `atTop` 即可。最终有界足够，较小中心荷处不需要把 `∞` 转为实数。

只用当前上游接口时，可转接的**证明类型**为无区间前提的 `slope I ≤ slope R ∧ slope R ≤ ENNReal.ofReal s`，以及以 `(E : SpinZAuxEnclosure) (E' : SpinZEnclosures)` 为参数的 `ENNReal.ofReal s ≤ slope I`。合用上下界给出带同样参数的三个等式。符号 `I`、`R`、`s` 是上述数学简写。本文未在 Lean 中实现这些转接。
