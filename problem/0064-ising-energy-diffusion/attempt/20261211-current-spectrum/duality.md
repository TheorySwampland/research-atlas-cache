# 电流对偶的最优值与长时极限

2026-12-12 UTC。纸面证明。沿用 [固定权重定理](weight.md) 与 [分层估计](coercivity.md)。以下给出最优残差、普通与形式像、统一局域对偶、有限权重传播的关系。$N\ge2$ 固定，所有无限权重极限另写。

## 残差

记 $\mathcal H_{\le N}$ 为权重至多 $N$ 的涨落子空间，用锚定 Pauli 字将不同动量纤维等距识别。令
$$
A_k=\delta_k|_{\mathcal H_{\le N}}:\mathcal H_{\le N}\to\mathcal H_{\le N+1},
\qquad
\mathcal D_k=\ker A_k^\dagger,\qquad
\mathcal T_k=\mathcal D_k\cap j(k)^\perp .
$$
本文 $A_k,\mathcal D_k,\mathcal T_k$ 均依赖 $N$。记 $B_k=Q\delta_kQ|_{e^\perp}$，$Q$ 压去 $e=e(k)$。定义
$$
r_N(k)=\inf_{a\in\mathcal H_{\le N},\ a\perp e}\|j-B_k a\|_k,\qquad
p_N(k)=j-\operatorname{Proj}_{\overline{A_k(e^\perp\cap\mathcal H_{\le N})}}j .
\tag{1}
$$
生成元切换 $Y$ 宇称，$j$ 为奇、$e$ 为偶。故只需取偶 $Y$ 的 $a$，此时 $B_k a=\delta_k a$。因 $\delta_k e=(1-e^{ik})j$，若 $k\ne0\bmod 2\pi$，则 $j\in\operatorname{ran} A_k$，但原像 $e/(1-e^{ik})$ 被正交条件排除。在零动量，
$$
p_N(0)=\operatorname{Proj}_{\mathcal D_0}j,\qquad
r_N(0)=\|p_N(0)\|_0 .
$$
[权重定理式 (8)](weight.md#对联合极限的约束) 给 $\inf_k r_N(k)>0$。

$k\mapsto p_N(k)$、$r_N(k)$ 连续。上半连续的残差界来自取一个近优 $a$ 并在邻近 $k$ 投掉 $e(k)$。反向，令 $k_n\to k_*$，取近优偶 $Y$ 向量 $a_n\perp e(k_n)$，则 $A_{k_n}a_n$ 有界。若 $k_*\ne0\bmod 2\pi$，由 [固定权重强制估计](coercivity.md) 知 $a_n$ 有界。若 $k_*=0$，$k_n a_n$ 有界，每个弱聚点都属于 $\ker A_0$ 且垂直于 $e(0)$，故为零。这里 $A_k$ 是有界算子的三角多项式。于是零点情形有
$$
(A_{k_n}-A_0)a_n\rightharpoonup0 .
$$
在零点 $A_0a_n=A_0Q_0a_n$。两种情形中，任何近优像的弱聚点都落在 (1) 对应的闭包里。范数弱下半连续给出反向界，最近点唯一且范数收敛给出强收敛。这同时证明了两个连续性断言。

## 形式原像的逼近

若 $b\in\mathcal H_{\le N+1}$ 有权重至多 $N$ 的同动量形式原像 $a$，即 $\delta_k a=b$，则
$$
b\in\overline{\operatorname{ran} A_k}.
\tag{2}
$$
非零动量下，[分解式 (3)](coercivity.md#结论) 直接给出 $a\in\mathcal H_{\le N}$。零动量下只需处理 $\delta_0\mathcal C_r c$，其中 $r\ge2$ 且 $c$ 的离散梯度平方可和。排序后取 $m=r-1$ 个非负间距 $d$。每条单间距边都可由同时挪动该间距右侧的一组位置实现，取有限步且重数有界，故 $c$ 作为 $\mathbb N_0^m$ 上的函数也有平方可和梯度。

设 $U_R=\{R\le\max d_i\le2R\}$，$m_R$ 为 $c$ 在 $U_R$ 的均值。取关于最大坐标的截断 $\psi_R$，在 $R$ 内为一，$2R$ 外为零，线性过渡。令 $c_R=\psi_R(c-m_R)$。在 $U_R$ 有
$$
\sum_{U_R}|c-m_R|^2
\le C_m R^2 \sum_{\text{两端都在 }U_R\text{ 的边}}|\nabla c|^2 .
$$
确实，$U_R$ 是 $m$ 个矩形盒的并，盒 $i$ 规定 $R\le d_i\le2R$，余坐标在 $[0,2R]$。各盒用逐坐标的一维差分 Poincaré 不等式，任意两盒交叠体积与单盒同阶，故比较交叠区均值可合并各盒的方差界。$m=1$ 只用一个区间。由截断差分的乘积法则，$\nabla(c-c_R)$ 范数趋零。排序后对称延拓时，每条原位置边至多变动两个间距，边重数有界。由 [极化公式 (5)](coercivity.md#极化与碰撞)，$\delta_0\mathcal C_r c_R\to\delta_0\mathcal C_r c$，而前者有有限跨度原像。这给出 (2)。

因而 $\mathcal D_k$ 中有限跨度的向量稠密。若 $b$ 垂直于所有这些向量，则 $A_k$ 的任何有限行关系也被 $b$ 满足。在有限行张成的空间上按行号赋值为 $b$ 的对应坐标，再线性延拓到所有有限支撑行，即得形式原像。由 (2) 完成正交补论证。这里不要求该形式原像的范数有限。

## 单个局域见证可同时逼近所有动量的最优值

令 $\mathcal Z$ 为绝对位置上有限支撑、权重至多 $N+1$ 且 $P_{\le N}\delta v=0$ 的观测量。用 $v(k)$ 表示动量像。则
$$
\overline{\{v(k):v\in\mathcal Z\}}=\mathcal T_k .
\tag{3}
$$
包含于右边由 $A_k^\dagger v(k)=0$ 与连续性方程得到。对 $k\ne0\bmod 2\pi$ 先得 $\langle j,v\rangle_k=0$，再用局域性延到零点。

反过来，设 $b$ 垂直于左侧。把 $b$ 提升到绝对位置数组 $\beta$，即每个锚定坐标在首点 $x$ 处乘 $e^{-ikx}$。绝对位置下有限行关系与 $\mathcal Z$ 等价，故有形式数组 $\alpha$ 满足 $\delta\alpha=\beta$，权重至多 $N$。注意这里并未预设 $\alpha$ 的平移性质。因 $T\beta=e^{ik}\beta$，由 [形式守恒分类](weight.md#结论)，
$$
(T-e^{ik})\alpha=\sum_n d_n F_n .
\tag{4}
$$
若 $e^{ik}\ne1$，可从 $\alpha$ 中减去右侧除以 $1-e^{ik}$，得到同动量原像，用 (2) 即可。

若 $k=0$，先说明 $d_n=0$ 对 $n\ge2$ 成立。重复 [分层估计](coercivity.md#分层估计) 的段数递降，在第 $r\ge2$ 层假设更高的 $d_n$ 已为零。对任一槽 $(S_i-I)A$ 是残差 $\beta$ 各行的有限移位组合，这由有限跨度消元直接给出，完全不需要 $A$ 预先平移不变。于是 $(\prod_i S_i-I)A$ 在远隔区是平移不变的锚定 $\ell^2$ 数组。若 $2r\le N$，取 $r$ 个任意远隔的 $ZZ$，由 (4) 该差等于常数 $d_r$，故 $d_r=0$。若 $2r>N$，本来就没有此项。在该区域，低阶 $F_n$ 也全部为零，所以 $A$ 已平移不变。现在可照原分层证明减去平移不变的 $\mathcal C_r\widetilde c$ 与平方可和误差，进入下一层，保留 (4) 和右端源的锚定平方可和性。$L=1$ 时先用实际可能的最大段宽 $\max(2,L)$ 作为槽大小，无关坐标补零。归纳结束。

因此 $(T-1)\alpha=d_1 F_1$。绝对位置形式数组 $p=-\sum_x xq_x$ 有 $(T-1)p=F_1$，$\delta p=-\sum_x b_x^q$。$\alpha-d_1p$ 平移不变，对其应用 (2)。在零动量，$b^q=j+\delta[(gX+hZ)/2]$，故 $b$ 属于 $\overline{\operatorname{ran} A_0}+\mathbb C j$，即 $\mathcal T_0^\perp$。这证明 (3)。

对 [局域恒等式 (1)](weight.md#结论) 的所有有限支撑解 $w$，均有 $w(k)$ 垂直于 (1) 的像空间且 $\langle j,w\rangle_k=s(k)$。反之，满足这两个纤维条件的任意向量与某个 $w(k)$ 之差属于 $\mathcal T_k$。因此最小范数目标向量为
$$
w_{\rm opt}(k)=s(k)p_N(k)/r_N(k)^2 .
$$
对任意 $\epsilon>0$，存在同一个局域解 $w$ 使
$$
\sup_k\|w(k)-w_{\rm opt}(k)\|_k<\epsilon .
\tag{5}
$$
证明时固定一个局域解 $w^0$，用 (3) 在每个 $k$ 逼近 $w_{\rm opt}(k)-w^0(k)$。由连续性在邻域内仍可逼近。取有限子覆盖、连续单位分解，再以三角多项式一致逼近每个系数函数。多项式对应有限个平移，保持 $\mathcal Z$。加入 $w^0$ 即证。取奇 $Y$ 投影不增误差。若需实系数，再对 $k\leftrightarrow-k$ 的共轭对称性作平均。

## 零动量不变流

固定 $N$ 的最小残差严格正，且
$$
r_N(0)^2
=\frac{\chi^2}{\displaystyle\inf_w\|w(0)\|_0^2},
\qquad
\lim_{N\to\infty}r_N(0)^2=\|P_{\ker\delta_0}j\|_0^2 .
\tag{6}
$$
第一式的 $w$ 为上节权重至多 $N+1$ 的绝对位置局域解。第二式来自逐渐增大的原像空间。它们的并包含全部有限跨度向量，后者是生成元的核域。具体地，跨度至多 $R$ 上生成元的作用范数至多 $C(R+1)$ 且每步至多增加一格，故有限字向量为解析向量，可用解析向量定理。零动量去掉能量分量不改变像。于是闭像的正交补就是 $\ker\delta_0$。

因此一族这样的**严格局域、严格满足逐层方程**的见证若在零动量范数一致有界，便反驳扩散，反之有非零不变流投影时也必有一致有界的见证族。这里未证有界或发散。即使证得发散，也只是排除弹道分量。
