# 同秩规范电荷的谱比较

## 结论

全程固定 $m>0$，常数在 $m$ 的正紧区间可统一。以 $H=H^{\rm amb}_{n,m}$ 表示题定相对哈密顿量在未施加 Gauss 条件时的算符。$Z^s_n$、$\mathscr N^s_n(E)$ 分别表示原始全 singlet 配分函数及能量至多 $E$ 的带重数计数。$\lambda$ 表示总色表示的 $U(n)$ 最高权，$\sum_i\lambda_i=0$，令

$$
b(\lambda)=\tfrac12\sum_i|\lambda_i|,\qquad
\mathsf b|_{\lambda}=b(\lambda)I,\qquad L=\log(en).
$$

$\mathscr N_\lambda(E)$ 计入整个位型空间，包括表示维数。以下三个结论均由[全纯矩阵字](holomorphic-word.md)和[能量转移](spectral-band.md)导出，不需要旧稿的增秩恢复或全空间红外热迹上界。

1. 固定 $E_*>0$，存在 $c_*,C>0$，使 $E\le E_* n^2$、$1\le b=b(\lambda)$、$b^{3/4}L^3\le c_* n$ 时
   $$
   \mathscr N_\lambda(E)
   \le \exp(C\sqrt n\, b^{3/4} L^3)
       \mathscr N_n^s(E+C n b^{3/4} L^3).
   \tag{1}
   $$
   $b=0$ 有恒等式。能量使用原有零点。
2. 对任意 $I=[\beta_-,\beta_+]\Subset(0,\infty)$，存在 $K,c>0$，使所有充分大的 $n$ 及 $\beta\in I$ 满足
   $$
   1\le
   \frac{\operatorname{Tr}_{\rm amb}\exp[-\beta(H+K n L^3\mathsf b^{3/4})]}
        {Z_n^s(\beta)}
   \le 1+e^{-c n}.
   \tag{2}
   $$
   因而任意有限能量的环境态 $\rho$ 满足
   $$
   S(\rho)-\beta\operatorname{Tr}\rho H
   \le \log Z_n^s(\beta)+\beta K n L^3(\operatorname{Tr}\rho\mathsf b)^{3/4}+e^{-c n}.
   \tag{3}
   $$
3. 记总 Gauss Casimir 为 $\mathcal C$，用题卡归一化 $C_{\rm ad}=2n$。任意 $0\le a<1/3$、$c_0>0$、$\beta\in I$，
   $$
   0\le \frac1{n^2}\log
   \frac{\operatorname{Tr}_{\rm amb}e^{-\beta(H+c_0 n^{-a}\mathcal C)}}{Z_n^s(\beta)}
   \le C_{m,I,c_0} n^{-1+3a}L^{12}.
   \tag{4}
   $$
   右侧对所有整数秩成立，可放大常数涵盖小秩。$\mathsf b,\mathcal C$ 仅用于比较，两者在物理空间上都为零。

## 表示和产生算符

选择八对实 Majorana 作复振子，费米空间成为八份复伴随表示之和的外代数。实伴随作用保持此复结构，外代数实现与物理旋量作用的无穷小生成元只可能差一个标量，伴随生成元迹为零且 $\mathfrak{su}(n)$ 完美，故两者相同。玻色和费米的色作用均经共轭，扩张为中心平凡的 $U(n)$ 作用。$H$ 与此作用强对易。因而每个出现的 $\lambda$ 都是递减整数列且总和零。

设 $V_\lambda$ 为对应不可约表示，$M=\operatorname{End}(\mathbb C^n)$。取等距交织 $\iota:V_\lambda\hookrightarrow M^{\otimes b}$。其存在性可由最高权直接看到。令正部的分拆为 $\lambda^+$，反序负部取反得 $\lambda^-$，两者大小均为 $b$。在 $(\mathbb C^n)^{\otimes b}$ 内取前者的 Schur 表示，在对偶张量幂内取后者的对偶，两个最高权向量的张量积给出最高权 $\lambda$。于是 $\dim V_\lambda\le n^{2b}$，给定 $b$ 出现的不同最高权数亦至多 $n^{2b}$。

把受限到能量 $\le E$ 的一个交织算符写作

$$
T:V_\lambda\to \mathbf1_{(-\infty,E]}(H)\mathscr H^{\rm amb}.
$$

这里取全部交织算符组成的线性空间，范数用 HS 范数。把[迹方向的九个振子](spectral-band.md)置于频率 $m$ 的归一基态，记其能量为 $e_c=9m/2$。这一步是等距映射，像在 $\mathcal H$ 的 $\le E+e_c$ 谱带内，调用谱带估计时相应放大固定的 $E_*$。再按频率一做 Bargmann 变换，对各 $v\in V_\lambda$ 得 $T(Z)[v]$，值在相对费米空间中。每个 HS 单位向量 $T$ 所对应的

$$
F(Z)[U]=T(Z)[\iota^*U],\qquad U\in M^{\otimes b},
$$

满足全纯引理的 (1)。确实，因 $\iota$ 等距，$F$ 范数为一，而 $\mathcal H$ 的形式界给总频率一振子数期望 $\le C_{m,E_*} n^2$。按单项式积分，$\int |Z|^2\|F\|^2d\gamma=(9n^2+\langle\mathcal N\rangle)/n$。频率变换只改变基态在该全纯空间的展开，谱带能量仍由 $\mathcal H$ 定义。

对字组 $\boldsymbol w$ 形成

$$
J_{\boldsymbol w}T(Z)=F(Z)[w_1(Z)\otimes\cdots\otimes w_b(Z)] .
\tag{5}
$$

这是物理不变向量。具体地，交织性给
$T(gZg^{-1})[\lambda(g)v]=U_F(g)T(Z)[v]$，而 $\iota^*$ 后的字张量满足相同输入协变性。代入即给 $J_{\boldsymbol w}T(gZg^{-1})=U_F(g)J_{\boldsymbol w}T(Z)$。矩阵字作用于完整玻色产生算符，费米子无删减。按全纯收缩后余下的费米波函数随矩阵而变，其 norm 是原 Hilbert 范数。

## 取低能投影后仍单射

令
$$
n^h=n^{-1/4} b^{3/8},\qquad
n^d=n^{1/2}b^{-1/4},\qquad
D=\lceil C n^d\log^2 n\rceil,\qquad
B_*=\sqrt n\, b^{3/4}L^3 .
$$

当 $1\le b\le n^{4/3}$ 时，$-1/4\le h\le1/4$，$d=(1-2h)/3$。有 $n^{1+2h}=\sqrt n\,b^{3/4}$，$bD\log n\le C' B_*$，并有 $b\log n\le B_*$。把 (5) 堆叠到所有字组的直和得线性映射 $J$。由全纯引理，所有 $T$ 满足

$$
\|JT\|\ge e^{-C_1 B_*}\|T\| .
\tag{6}
$$

取 $\ell=2bD$，$k=\lceil C_2 B_*\rceil$，$\Delta=C_3\sqrt n\,B_*$。选取 $c_*$ 足够小即可确保 $\ell+k\le n^{3/2}$。对所有输出分量取 $\mathcal H$ 能量 $>E+e_c+\Delta$ 的投影 $R$。由[谱带估计 (4)、(5)](spectral-band.md)，存在与 $C_2,C_3,c_*$ 无关的 $C_4,C_5$ 使

$$
\|RJT\|\le e^{C_4 B_*}
\left(\frac{C_5(\ell+k)\sqrt n}{\Delta}\right)^k\|T\|.
\tag{7}
$$

这里逐分量展开 $\iota^*$，至多有 $n^{2b}\dim V_\lambda$ 项，系数绝对值至多一。输出字组数至多 $9^{b(D+1)}$，每个全纯字展开的系数绝对和至多 $2^{bD/2}$，还有原始的 $(C\sqrt n)^\ell$。这些因子合计均在 $e^{C_4 B_*}$ 内。取 $C_2$ 足够大，再取 $C_3$ 令括号至多 $e^{-1}$，最后定 $c_*$。于是 (7) 小于 (6) 下界的一半。

故 $(1-R)J$ 在整个交织空间上单射。交织空间维数乘 $\dim V_\lambda$ 恰为 $\mathscr N_\lambda(E)$。目标有至多 $9^{b(D+1)}$ 个全 singlet 副本。迹方向的振子能量下限为 $e_c$，且在该能窗内至多有 $(1+C_{m,E_*} n^2)^9$ 个迹态，因为相对哈密顿量有 $-C_m n^2$ 下界。将迹振子从计数中移走时，剩余 singlet 能量至多 $E+\Delta$。所有维数因子均被 (1) 的指数吸收。这也说明构造中没有假定投影后任一单独字组具有良好的条件数。

## 完整热迹

先取 $E_*$ 足够大。按 (1) 的振子形式下界（[谱带估计](spectral-band.md)），$\operatorname{Tr}_{\rm amb}e^{-\beta H/2}\le e^{C_{m,I}n^2}$。由频率一的相对不变高斯和费米 Fock 真空组成的 singlet，Jensen 不等式给 $Z_n^s(\beta)\ge e^{-C'_{m,I}n^2}$。试探态的四次项期望为 $9(n^2-1)$，由每一坐标方差 $1/(2n)$、$\sum f_{abc}^2=2n(n^2-1)$ 及 36 对空间指标得到，动能及质量能均为 $O_m(n^2)$。故 $E>E_*n^2$ 的全环境热迹至多 $e^{-n^2}Z_n^s$，加正罚项仍成立。若 $b^{3/4}L^3>c_*n$，(2) 中的罚项至少 $Kc_*n^2$，取足够大的 $K$，即使用整个环境配分函数估计，此部分也至多 $e^{-n^2}Z_n^s$。

在剩余窗口对每个非平凡表示，用非负积分
$e^{-\beta x}=\int_x^\infty\beta e^{-\beta E}dE$。
对 $x\le E_* n^2$ 的截断左侧计数，在 $E>E_*n^2$ 处以截止点的 (1) 和右侧单调性延拓。因而该表示的低能热迹至多

$$
\exp(CB_*+\beta C n b^{3/4}L^3)Z_n^s.
$$

把每个 $b$ 的表示数量上界 $n^{2b}$ 一并计入，取 $K$ 更大，求和的损失至多 $\sum_{b\ge1}\exp(-c n b^{3/4}L^3)\le e^{-c'n}$。平凡表示恰给 $Z_n^s$，证得 (2)。由 Gibbs 变分原理和 $x^{3/4}$ 的凹性即得 (3)，若右侧电荷期望发散则仅作平凡界。

最后 $\mathcal C$ 在 $\lambda$ 上等于 $\sum_i\lambda_i^2+\sum_{i<j}(\lambda_i-\lambda_j)$。此式由在最高权向量上对每对升降算符对易一次得到，对角总和为零。把正分量与其余分量间的差求和已得 $n b$，故 $\mathcal C\ge n\mathsf b$。对 $x\ge0$，

$$
K n L^3 x^{3/4}-c_0 n^{1-a}x
\le \frac{27K^4}{256c_0^3} n^{1+3a} L^{12}.
$$

所有罚项与 $H$ 强对易，代入 (2) 即得 (4)。

## 范围

(4) 是同一秩的比较。旧的[异秩筛选](../../20261027-gibbs-confinement/work/heat-improved-screen-recovery.md)需要额外颜色，且适用 $a<19/63$。这里的构造绕过了额外颜色和法向管，给出 $a<1/3$。代价依赖 $m$，没有把 $m$ 固定时获得的 $o(1)$ 用于对角质量路径。比较仍允许两个压力序列同步振荡。
