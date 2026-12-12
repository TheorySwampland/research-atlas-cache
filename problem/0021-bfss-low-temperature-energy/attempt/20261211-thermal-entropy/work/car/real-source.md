# 负 Casimir 背景上的多迹微扰

在一个 $U(n)$ 节点上取 $d$ 个完整复伴随矩阵 $c_a$，已经除以 $\sqrt n$。设 $\mathcal N_a$ 为各自粒子数，$\mathcal C$ 为总色 Casimir。本节考虑
$$
 H_n=-\kappa\mathcal C/n+\sum_{a=1}^d\omega_a\mathcal N_a+n^2 g,
 \qquad \kappa>0,
\tag{1}
$$
其中 $g$ 为固定自伴偶多迹，按[热平衡方程](equation.md)的指标方向，不另用色转置，且与粒子能之和对易。所有这些迹与总色群对易。若 $\omega_a=0$ 则没有粒子数约束。固定任意 $\kappa,\beta>0$ 和可出现的有限个单项式，存在严格正的系数半径，使 (1) 的普通压力有全秩极限。半径可依赖 $\beta,\kappa,d$ 和单项式，但无需依赖实粒子能。$g$ 的各项之间不要求对易。证明是本次 `macro` 子代理的实外场方法。

## 正的实外场积分

记 $T=2\beta\kappa$，$\delta_j=(n+1-2j)/2$。在实特征值 $x_1,\ldots,x_n$ 上取密度正比于
$$
 \exp\!\left(-\frac{n}{2T}\sum_i x_i^2\right)
        \prod_{i<j}(x_i-x_j)\det[e^{\delta_j x_i}]_{ij}.
\tag{2}
$$
指数行列式等于 $\prod_{i<j}2\sinh((x_i-x_j)/2)$，故此权非负。对任意整数最高权 $\lambda$，有
$$
 \mathbb E_{(2)}\chi_\lambda(e^x)
 =\dim V_\lambda\,e^{T\mathcal C_\lambda/(2n)}.
\tag{3}
$$
由 Weyl 公式只需将行列式的 $\delta_j$ 换成 $\delta_j+\lambda_j$。Vandermonde 写成幂行列式，用行列式积分恒等式（展开两个置换求和即可），得到一维高斯指数积分及其逐阶导数的行列式。每列抽出 $\exp[T(\lambda_j+\delta_j)^2/(2n)]$ 后，剩余各行是该变量的连续次数多项式，首项系数与 $\lambda$ 无关，故其比值为 Weyl 维数比。指数比由 Casimir 的平方差公式给出。

令 $J_{ii}$ 为对角色生成元，$L(x)=\sum_i x_iJ_{ii}-\beta\sum_a\omega_a\mathcal N_a$。则 (1) 的迹为
$$
 \mathbb E_{(2)}\exp(n^2 F_n(x)),\qquad
 F_n(x)=n^{-2}\log\operatorname{Tr}\exp(L(x)-\beta n^2 g).
\tag{4}
$$
因为在每个等型分量上只需用 (3)。对称函数 $F_n$ 对 $x$ 的经验概率测度为 $2d$-Lipschitz，度量为一阶 Wasserstein 距离，直接由 $\|J_{ii}\|\le2dn$ 和 Gibbs 原理得到。$F_n(x)-F_n(0)$ 至多线性增长，增长常数与 $g$ 无关。特别地外场无须作复延拓。

## 外场只需固定紧集

把 $F_n-F_n(0)$ 等 Lipschitz 延拓到实概率测度，沿子列在二阶矩有界的各个集合上取一致极限 $\mathcal F$，由一阶 Wasserstein 紧性和对角选择得到。可同时使 $F_n(0)$ 收敛。设
$$
 K(x,y)=\log|x-y|+\log|2\sinh((x-y)/2)|,\quad
 J(\mu)=-\int\frac{x^2}{2T}\,d\mu(x)
               +\frac12\iint K(x,y)\,d\mu(x)d\mu(y).
$$
那么 (4) 的归一化对数沿此子列趋于
$$
 \lim_n F_n(0)+\sup_\mu(\mathcal F(\mu)+J(\mu))-\sup_\mu J(\mu).
\tag{5}
$$
给出极限理由。$K\le C+C|x|+C|y|$。实二阶矩大于 $A$ 的积分可先留一半高斯权供积分，再以 $\exp[n^2(C-cA)]$ 控制其余因子，积分用的高斯只多 $e^{O(n\log n)}$。有界二阶矩内，将 $K$ 从下截断，补上对角，按经验分布的紧性及正规化体积 $e^{o(n^2)}$ 作上界。连续截断核的积分依一阶矩连续，负二阶矩上半连续，故可按紧性再移走截断。下界对紧支有界密度的乘积测度作 Jensen，经验分布按一阶矩收敛，单点测度成本 $O(n)$。有限 $J$ 的一般测度先截紧再平滑。两点核在紧集是 $2\log|x-y|$ 加连续函数，对每点加独立宽 $\epsilon$ 的均匀扰动，平均对数至少 $\log|x-y|-C$，且在不同点处收敛。此下界由按 $|x-y|\le4\epsilon$ 和补集缩放得到，因此可取 Fatou 下界。对分母同样应用即得 (5)。

上述两个上确界都可限制到 $[-A_0,A_0]$，$A_0$ 只依赖 $d,T$。最大化测度有统一二阶矩上界，由二次束缚、线性增长和在 $[-1,1]$ 均匀分布处的下界可见。将 $|x|>A_0$ 的质量换成等质量的 $[-1,1]$ 均匀部分，因 $\inf_y\int_{-1}^1 K(x,y)dx>-\infty$，目标改变量至少
$$
 \int_{|x|>A_0}\left(\frac{x^2}{2T}-C_{d,T}(1+|x|)\right)d\mu(x).
$$
原来的尾部与其余部分及尾部自身的配对分别用核的线性上界和二阶矩界，$\mathcal F$ 部分用 Lipschitz 界。故 $A_0$ 大时尾部只能为零。

## 实外场中的收缩

固定任意 $x_i\in[-A_0,A_0]$，令经验分布收敛。为证明 $F_n(x)$ 有唯一极限，在[小参数证明](small.md)中将 $g$ 作为微扰，把 $L$ 完整保留。所用矩为
$$
 \operatorname{tr}_n(D_1 c_{a_1}^{\#_1}\cdots D_j c_{a_j}^{\#_j}),
$$
其中 $\#$ 表示矩阵本身或伴随，$D_j$ 是 $x$ 上的对角相位 $e^{\mathrm i m\pi x/B}$，$m$ 任取整数，周期参数 $B>2A_0+1$。可任意相乘，空环由给定经验分布确定。各 $D_j$ 的范数一。实外场对单个字母矩阵元 $A_{ij}$ 给 $[L,A_{ij}]=a_{ij} A_{ij}$，其中 $a_{ij}$ 是 $x_j-x_i$ 和相应实粒子项的带号和。求解普通 Gibbs 恒等式得到
$$
 \omega(A_{ij}U)=p_{ij}\omega(\{A_{ij},U\})
       -(1-p_{ij})\omega\!\left[
                ((e^{\beta\operatorname{ad}_{n^2g}}-1)A_{ij})U\right],
 \qquad p_{ij}=(1+e^{-a_{ij}})^{-1}.
\tag{6}
$$
这里 $[L,g]=0$，故把两种演化分开是精确的。$p_{ij},1-p_{ij}$ 各有绝对可和的 Fourier 乘积表示
$\sum_l b_l e^{\mathrm i l\pi x_j/B}e^{-\mathrm i l\pi x_i/B}$，$\sum|b_l|\le C_{A_0}$。对差变量在 $[-2A_0,2A_0]$ 外用光滑截断再作周期延拓即可，二阶导数界对任意实平移一致。因此在迹中它们只相当于首边两端再插入相位，按绝对和支付固定常数。求和时可先截有限个频率，余项用此绝对和及矩阵范数控制。

此后收缩的一切估计同[小参数递推](small.md)，以基本费米字母数计长度。跨环误差对相位一致，保留的长环不因插入相位变短，空环只作为绝对值至多一的已知系数。选长度权底数 $W$ 和微扰系数和 $b_g$，收缩常数上界为
$$
 C_{A_0}\left[ C/W^2+
          C\sum_{r\ge1}(C \beta b_g W^{D})^r\right],
$$
$D,C$ 只由固定单项式列表决定。故先取足够大的 $W$ 再取足够小的 $b_g$ 可保证全秩矩唯一。此结论对 $u g,\ 0\le u\le1$ 同时成立。$u=0$ 的对数热迹是独立复费米模式的 $\log(1+e^{x_i-x_j-\beta\omega_a})$ 之和，按经验分布收敛。沿 $u$ 对 $-\beta\omega(g)$ 积分即得 $F_n(x)$ 的唯一极限。因 (5) 只用该紧集，证完 (1) 的全秩压力收敛。

这个全温命题允许背景 Casimir 任意强度，但所取符号与物理规范罚项相反。正号版本见[群角的确定控制](charge.md)，那里只有特定的额外正扰动。这里没有将两种符号经复参数解析延拓互换。
