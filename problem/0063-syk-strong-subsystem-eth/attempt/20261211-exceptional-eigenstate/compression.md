# 四次 Clifford 通道在低秩矩阵上的收缩

**范围。** 这是无需能隙假设的有限维估计，包含 [bending.md](bending.md) 的非对角转移权。论证允许在观察样本后选择任意低秩矩阵，控制一次作用、任意次迭代以及重复压缩。秩相对整个自旋维数有固定指数亏损就有严格收缩。以下是纸面证明，尚待独立复核。它未控制一阶逆能隙处的全部通量，原题仍有缺口。

## 通道

令 $N$ 为偶数，$N\ge4$，$M=\binom N4$，取 [#63](../../problem.md) 的 Majorana 算符。全自旋维数记作 $D_0=2^{N/2}$。在复矩阵空间取未归一化 Hilbert–Schmidt 范数 $\|X\|_2=(\operatorname{Tr} X^\ast X)^{1/2}$ 和迹范数 $\|X\|_1$。写

$$
 \Phi(X)=\frac1M\sum_{|S|=4}\Gamma_S X\Gamma_S,\qquad
 \Gamma_S=-\prod_{i\in S}^{\uparrow}\gamma_i .
$$

正宇称上的矩阵都可在另一宇称补零，$\Phi$ 保持其支撑。记 $R(X)=\|X\|_1^2/\|X\|_2^2$，对 $X\ne0$ 有 $1\le R(X)\le\operatorname{rank}X$。置

$$
 I(u)=\frac{(1+u)\log(1+u)+(1-u)\log(1-u)}{2},
 \quad 0\le u\le1,\qquad I(1)=\log2.
$$

有绝对常数 $C$ 使所有这样的 $X$、所有 $0\le u\le 1$ 和整数 $k\ge1$ 同时满足

$$
 \|\Phi X\|_2
 \le C\left(\frac{1+\log R(X)}{N}\right)^2\|X\|_2, \tag{1}
$$

$$
 \frac{\|\Phi^k X\|_2}{\|X\|_2}
 \le \left(u^4+\frac C N\right)^k+
        \sqrt{2R(X)}\,\exp\big(-N I(u)/4\big). \tag{2}
$$

尤其对 $a_0=(\log 2)/2$ 和固定 $0<\alpha<a_0$，若 $R(X)\le e^{(a_0-\alpha)N}$，可取 $u<1$ 使 $I(u)>2(a_0-\alpha)$。于是存在只依赖于 $\alpha$ 的 $0<\theta<1$ 和 $b>0$ 使得在充分大 $N$ 下

$$
 \|\Phi^k X\|_2\le (\theta^k+e^{-bN})\|X\|_2 .
 \tag{3}
$$

这里没有将输出重新限制到低秩矩阵。

## 证明

按 $X\mapsto |X\rangle=\sum_{a,b}X_{ab}e_a\otimes e_b$ 向量化，则 $X\mapsto \gamma_i X\gamma_i$ 对应 $U_i=\gamma_i\otimes\overline{\gamma_i}$。$U_i$ 是彼此对易的 Hermitian 对合。令

$$
 K=\sum_{i=1}^N U_i,\qquad
 P_4(x)=\frac{x^4-(6N-8)x^2+3N(N-2)}
             {N(N-1)(N-2)(N-3)}.
$$

向量化的 $\Phi$ 恰为 $P_4(K)$。事实上 $\Phi$ 是所有四个不同 $U_i$ 的乘积的平均，对同时本征值 $\sigma_i\in\{\pm1\}$，用 $\prod_i(1+t\sigma_i)$ 的四阶系数或 Newton 恒等式即得该多项式。特别地在 $K$ 的谱上 $|P_4|\le1$。在整个 $[-N,N]$ 上还有

$$
 |P_4(x)-(x/N)^4|\le C/N,\qquad
 |P_4(x)|\le C\left(x^4/N^4+N^{-2}\right).
 \tag{4}
$$

第二个不等式用 $x^2/N^3\le(x^4/N^4+N^{-2})/2$。

将 $K$ 在 $|X\rangle/\|X\|_2$ 上的谱测度记为 $\mu_X$，记第二个张量因子的矩阵转置为 $T_2$。利用 $U_i$ 对易，先展开指数，再转置第二个因子，得到

$$
 \begin{aligned}
 (\cosh(tK))^{T_2}
 &=(\cosh t)^N
   \sum_{\substack{S\subseteq[N]\\ |S|\ {\rm even}}}
    (-1)^{|S|/2}\tanh(t)^{|S|}
    \gamma_S\otimes\gamma_S\\
 &=(\cosh t)^N\operatorname{Re}
     \prod_{i=1}^N\left(I+\mathrm i\,\tanh(t)\,
                         \gamma_i\otimes\gamma_i\right),
 \end{aligned}
$$

其中 $\gamma_S=\prod_{i\in S}^{\uparrow}\gamma_i$ 不带相位，$\mathrm i=\sqrt{-1}$，实部指 Hermitian 部分。第一行的符号来自 $\gamma_S^\ast=(-1)^{|S|(|S|-1)/2}\gamma_S$。第二行中每个因子都是 $\sqrt{1+\tanh(t)^2}$ 乘酉算符，故

$$
 \|(\cosh(tK))^{T_2}\|_{\mathrm{op}}\le (\cosh 2t)^{N/2}.
$$

另一方面，$(|X\rangle\langle X|)^{T_2}$ 的迹范数为 $\|X\|_1^2$。用奇异值分解化到 Schmidt 基，若 $X$ 的奇异值为 $s_i$，则该偏转置的非零谱由 $s_i^2$ 和各对 $i<j$ 的 $\pm s_i s_j$ 给出。对迹配对两边同时作偏转置不改变其值。因此

$$
 \int\cosh(tx)\,d\mu_X(x)\le R(X)(\cosh 2t)^{N/2}.
$$

由 $\cosh(tx)\ge e^{t|x|}/2$（$t\ge0$），取 $2t=\operatorname{arctanh}u$，端点取极限，得到

$$
 \boxed{\displaystyle
 \mu_X\{|x|\ge Nu\}\le 2R(X)e^{-NI(u)/2}.}
 \tag{5}
$$

用 $|x|\le Nu$ 处的 (4) 第一式及其余谱上的 $|P_4|\le1$，对 $\int |P_4(x)|^{2k}\,d\mu_X(x)$ 开方即得 (2)。又 $I(u)\ge u^2/2$，故 $|x|^2/(4N)$ 在此测度下的尾概率至多 $\min(1,2R(X)e^{-s})$，这里 $s$ 为尾阈值。以 $\log(2R(X))$ 分段积分得到 $\int |x|^8\,d\mu_X\le C N^4(1+\log R(X))^4$。用 (4) 第二式得到 (1)。

## 谱序压缩

给定任意正宇称正交本征基，写 $P_j=|\psi_j\rangle\langle\psi_j|$，令

$$
 T_{jk}=\operatorname{Tr}(P_j\Phi(P_k))
      =\frac1M\sum_{|S|=4}|\langle\psi_j,\Gamma_S\psi_k\rangle|^2 .
$$

$T$ 对称、逐项非负且每行和为一。若 $J$ 是任意 $r$ 个谱序的集合，$P_J$ 为相应子空间的投影，则

$$
 \|T_{\cdot,J}\|_{\ell^2\to\ell^2}\le q_N(r),\qquad
 \|\Phi(P_J X)\|_2\le q_N(r)\|P_J X\|_2,
 \tag{6}
$$

其中 $q_N(r)$ 定义为 $1$、(1) 的系数和 (2) 在 $k=1$ 时的系数关于 $u$ 的最小值这三者的最小值，两处 $R(X)$ 都用 $r$ 替代。第二式只用到 $\operatorname{rank}(P_J X)\le r$。第一式取 $X=\sum_{j\in J}x_jP_j$，再压到能量对角，此投影在 Hilbert–Schmidt 范数下收缩。对 $X P_J$ 同理。任意秩 $r$ 投影都有第二式，不要求由谱序选出。

若每一步施加 $\Phi$ 前都将矩阵左侧或右侧投影到秩至多 $r$ 的子空间，经过 $k$ 步后范数至多是原来的 $q_N(r)^k$ 倍，允许中间插入任意 Hilbert–Schmidt 收缩和每步选择不同的投影。对 $T$ 的各步输入限制到任意 $r$ 个指标同理。此处每一步的秩限制是实际假设，单次低秩输入直接迭代应使用 (2)。

还有对整个谱序条带的界。令 $T^{[r]}_{jk}=\mathbf1_{|j-k|\le r}T_{jk}$，则

$$
 \|T^{[r]}\|_{\ell^2\to\ell^2}\le 2q_N(2r).
 \tag{7}
$$

把指标顺序分成长度 $r$ 的连续块，末块可短。每个带内指标对都落在某两个相邻块的并内。把相邻块的并按左端块的奇偶性分成两族，每族内部互不相交。每族相应的主子矩阵直和由 (6) 控制，逐项非负性使带内算符范数不超过两族范数之和。若只有一块，直接用 (6)。对任意给定能量宽度 $\eta$，若每个长度 $\eta$ 的闭区间都至多含 $r$ 个能级，则 $|\lambda_j-\lambda_k|\le\eta$ 的转移矩阵也有 (7)。

例如，固定 $0<\varepsilon<1$ 和某个固定偶阶单项式 $A$。取整个正宇称谱内所有 $|\langle\psi_j,A\psi_j\rangle|>\varepsilon$ 的指标组成 $J$。由[条件球面尾界](source.md)、单谱和旋转不变性，$\mathbb E|J|\le 2D_0 e^{-(N-O(1))\varepsilon^2/2}$。所以以趋一概率 $|J|\le e^{(a_0-\alpha)N}$，这里可取任意 $0<\alpha<\min\{a_0,\varepsilon^2/2\}$。由 (6)，$T_{J,J}$ 有严格小于一且与 $N$ 无关的算符范数上界。若 $J$ 非空，从该集合均匀起步的链在随后 $k$ 步均不离开该集合的概率至多为 $q_N(|J|)^k$，由 $|J|^{-1}\mathbf1_J^{\mathsf T}T_{J,J}^k\mathbf1_J$ 即得。

## 补集通道与相干项的充分条件

固定一个局部非空偶阶坐标单项式 $A=\pm\Gamma_S$，$|S|=d$ 固定。下面把 [multiplicity.md](multiplicity.md) 的异常计数用在相干项上。令 $L=N-d$，只用 $S$ 的补集定义

$$
 \Phi_\perp(X)=\binom L4^{-1}
      \sum_{\substack{|I|=4\\I\cap S=\varnothing}}\Gamma_I X\Gamma_I .
$$

这里 $\Phi_\perp(A)=A$ 恰好成立。前面 (1)–(7) 仍适用，只需将通道公式中的 $N$ 换为 $L$。证明只用所选的 $L$ 个 Majorana 的反对易关系，不需要它们在当前空间上不可约。

在整个正宇称谱中定义

$$
 \begin{aligned}
 \mathcal D_H(A)&=\sum_j P_j A P_j,\qquad a_j=\operatorname{Tr}P_j A,\\
 T^\perp_{jk}&=\operatorname{Tr}(P_j\Phi_\perp(P_k)),\\
 c_j&=\operatorname{Tr}\big(P_j\Phi_\perp(A-\mathcal D_H(A))\big)\\
    &=\binom L4^{-1}
     \sum_{\substack{|I|=4\\I\cap S=\varnothing}}\sum_{k\ne l}
       (\Gamma_I)_{jk} A_{kl}(\Gamma_I)_{lj}.
 \end{aligned}
 \tag{8}
$$

这里 $c_j$ 是实数，只用到 $A$ 的非对角矩阵元。$T^\perp$ 逐项非负且行和为一，所以有

$$
 a=T^\perp a+c,\qquad
 u_J\le T^\perp_{J,J}u_J+(c_J)_+,\qquad
 u_j=(a_j-t)_+,\quad J=\{j:a_j>t\}
 \tag{9}
$$

对每个固定 $0<t<1$ 成立。第二式按分量理解。$J$ 的定义用全谱，避免将从带外转入的项省掉。

**条件结论。** 对每个所需固定偶阶的一个预定坐标单项式取两个符号，并对每个固定 $0<t<1$，若存在确定数 $\delta_N\ge0$ 满足 $N\delta_N\to0$ 及

$$
 \frac1N\log\left(1+\sum_{j\in J}(c_j-\delta_N)_+^2\right)
     \xrightarrow{\Pr}0 ,
 \tag{10}
$$

则原题成立。特别地，在 $J$ 中可容许次指数个无控制的 $c_j$，只要其余的 $c_j$ 不超过 $\delta_N$。式 (10) 仍待证。

为证明，按前面的球面尾界有固定 $\alpha>0$ 使得 $|J|\le e^{(a_0-\alpha)N}$ 以趋一概率成立，其中 $a_0=(\log 2)/2$。因为 $L=N-O(1)$，可在同一事件上对充分大 $N$ 取固定 $q_t<1$ 使 $B=T^\perp_{J,J}$ 满足 $\|B\|_{\ell^2\to\ell^2}\le q_t$。空集情形自动成立。令 $e_j=(c_j-\delta_N)_+$，由 $B\mathbf1\le\mathbf1$，对 $k=\lceil C_t N\rceil$ 次迭代有

$$
 u_J\le B^k u_J +k\delta_N\mathbf1+
          \sum_{\ell=0}^{k-1}B^\ell e_J,\qquad
 \left\|\sum_{\ell=0}^{k-1}B^\ell e_J\right\|_{\ell^2}
     \le \frac{\|e_J\|_{\ell^2}}{1-q_t}.
 \tag{11}
$$

选 $C_t$ 充分大，则首项的最大范数至多 $q_t^k\sqrt{D_0}=o(1)$，第二项也是 $o(1)$。故每个固定 $\eta>0$ 及充分大 $N$，在上述事件上皆有

$$
 \#\{j:a_j\ge t+\eta\}
 \le\frac{4}{\eta^2(1-q_t)^2}
       \sum_{j\in J}(c_j-\delta_N)_+^2 .
 \tag{12}
$$

这里对左侧每个指标，(11) 最后一项都至少为 $\eta/2$。由两种符号和 (10)，任意固定正阈值以上的绝对值见证在整个正宇称谱都只有次指数个。[多重性等价条件的第 3 条](multiplicity.md) 排除原题失败。若只对某一阶验证，使用同文的固定阶标架与计数论证即可得到该阶结论。

反过来还有一个定量必要条件。若原题失败，某固定阶、符号、$t,\eta,\beta>0$ 及无穷子列上，(12) 左侧至少为 $e^{\beta N}$ 的事件有正的概率下界。在 (11) 中取 $\delta_N=\eta/(4k)$，其前两项之和仍小于 $\eta/2$，故 (12) 仍成立。由 $|c_j|\le2$，在同一子列上，至少 $e^{\beta N/2}$ 个指标同时满足 $a_j>t$ 和 $c_j\ge c_*/N$ 的事件也有正的概率下界，其中 $c_*>0$ 仅依赖于所选常数。这里没有要求这些新的指标仍在原带内。

相干项 (8) 的条件不含能隙倒数，使用方式与 [一阶逆能隙判据](bending.md) 不同。收缩估计只控制留在高阈值集合内的转移。由于 $c=a-T^\perp a$，仅凭收缩本身无法证明 (10)，还须用真实四次相互作用控制相干项的正向贡献。
