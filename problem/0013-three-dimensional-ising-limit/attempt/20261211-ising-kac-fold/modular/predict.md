# 多片的联合预测给出全部累积量

取一条最近邻实际磁切线 $X$，本页只在一张零时面 $H$ 上读取。使用[开壳分隔][open]、[有号图样的秩一首项][rank]、[片迹存在][trace]及其全尺度前件。令 $x_1,\ldots,x_n$ 为相异面点，$A_i$ 为以 $x_i$ 为心半径 $h$ 开圆盘内的全部面磁迹。给非空 $I\subset[n]$，写
$$
 \mathcal H_I=L^2(A_i:i\in I),\qquad \mathcal H_\varnothing=\mathbb R1,\qquad
 \mathcal K_I=\mathcal H_I\ominus
                      \overline{\sum_{J\subsetneq I}\mathcal H_J}.
$$
以 $\Pi_I$ 为向 $\mathcal K_I$ 的正交投影。它先取给出所有 $I$ 的联合预测，再减去该预测在任意真子组函数之和上的最佳线性逼近。真子组的函数可以任意非线性。取 $F=X(f)$ 为远离所有点的实面磁窗。用 $\kappa(F;x_I)$ 记 $F$ 和各个 $X(x_i)$ 的联合累积量，点读数只在分离矩核中解释。

**命题。** 对每个 $i$ 选固定非负非零光滑磁窗 $F_i$，支撑远离各中心。则

$$
 \boxed{\quad
 \lim_{h\downarrow0}
     \frac{\|\Pi_{[n]}F\|_2^2}{\prod_i\|\Pi_{\{i\}}F_i\|_2^2}
       = \frac{\kappa(F;x_1,\ldots,x_n)^2}
                {\prod_i E[F_i X(x_i)]^2}.
 \quad} \tag{1}
$$

右侧分母的每个因子都是正数。因而一、二点资料和这些纯 Hilbert 空间的投影长度比，就能从任意一张面恢复整场律。这里的二点资料实际只需磁单位固定后的面协方差。另见[双向局部算子判据](local.md)。

## 一份小片对固定壳的首项

取小而固定的两两分离三维开球壳 $S_i$，各包住相应中心，磁窗 $F,F_j$ 都在各壳之外并有正距。开壳分隔用[球壳稿第二节][sphere]。令 $Z_i$ 为壳记录，$\mu_i$ 为 $A_i$ 边际。取光滑非负概率窗 $\varphi$ 支撑于半单位盘，写 $X_i=X(\varphi_{h,x_i})$，其中面窗按 $h^{-2}$ 换元。令

$$
    d_h=1/g_X(h),\qquad
    \ell_i=\frac{E[F_i\mid A_i]}{E[F_i X_i]},\qquad
    m_i=E[X_i\mid Z_i].
$$

固定物理量下，$d_h\le C h^\alpha$，$\alpha>1/2$。由[任意图样的比较][mix]，$\ell_i$ 中心化，$\|\ell_i\|_\infty\le C d_h$，且 $\|m_i\|_\infty\le C$，后者用 $E|X_i|\le C/d_h$ 及零均值。又 $E[X_i\ell_i]=1$，所以 $\|\ell_i\|_2\asymp d_h$。

有某个 $\eta>0$ 使

$$
         r_i(a_i,Z_i)=\frac{dP(A_i\in da_i\mid Z_i)}{d\mu_i}
                   =1+\ell_i(a_i)m_i(Z_i)+e_i(a_i,Z_i),
       \qquad \|e_i\|_\infty\le C d_h h^\eta .
 \tag{2}
$$

确实，对内端任意函数 $U(A_i)$、$X_i$ 及外端 $V(Z_i)$、$F_i$，按[有号首项][rank]先在原格展开行列式
$$
       \operatorname{Cov}(U,V)E[X_i F_i]
                            -E[U F_i] E[X_i V].
$$
内外首项相同而抵消，误差以 $C d_h^2 h^\eta E|U|\,E|V|\,E|X_i|\,E|F_i|$ 控制。用柱测试传到场，随后按分离密度比较延到任意可积函数。$E[X_iF_i]$ 有正下界，故对非负 $U,V$ 取密度即得 (2)。$r_i-1$ 和 $e_i$ 各自对 $\mu_i$ 积分为零。

## 先作独立分解

置 $\mu=\bigotimes_i\mu_i$，$p=dP(A_1,\ldots,A_n)/d\mu$，$q=p E[F\mid A_1,\ldots,A_n]$。由各壳的分隔，在全部壳给定后，各小片独立，各自只需本壳。远端 $F$ 在壳外。于是

$$
                 p(a)=E\prod_i r_i(a_i,Z_i),\qquad
                 q(a)=E\left[F\prod_i r_i(a_i,Z_i)\right].
 \tag{3}
$$

这些期望中壳与壳未独立。把 $r_i$ 写成 $1+(r_i-1)$，按因子分组，写 $p=\sum_I p_I$，$q=\sum_I q_I$。每个 $I$ 项只读相应 $a_i$，且逐个变量中心化。$p_\varnothing=1$，$q_\varnothing=EF$。由 (2) 对每一非空 $I$ 有一致上确界估计

$$
 \begin{aligned}
 p_I&= E\Big[\prod_{i\in I} X_i\Big]\prod_{i\in I}\ell_i
                                    +O(d_h^{|I|}h^\eta),\\
 q_I&= E\Big[F\prod_{i\in I} X_i\Big]\prod_{i\in I}\ell_i
                                    +O(d_h^{|I|}h^\eta).
 \end{aligned} \tag{4}
$$

因为上面的两个矩可将每个 $X_i$ 同时换为 $m_i$，故它们有固定上界。特别地 $\|p-1\|_\infty=O(d_h)$。

记 $Q$ 为独立积测度 $\mu$ 下每个变量都减去自身积分的算子之积。它是 $L^2(\mu)$ 中扣掉各真子组函数之和的正交投影。则

$$
                  Q(q/p)=
         \kappa(F;X_1,\ldots,X_n)\prod_i\ell_i
             +O\!\left(d_h^n(h^\eta+d_h)\right).
 \tag{5}
$$

具体把 $1/p$ 按 $p-1$ 展开到次数 $n$，余项 $O(d_h^{n+1})$。乘 $q$ 后，缺一个变量的项都被 $Q$ 消掉。含全部变量但某个变量出现两次以上，按 (4) 亦至多 $O(d_h^{n+1})$。余下各组恰好分划 $[n]$。代入 (4) 的主项，这些项本已逐变量中心化。带 $F$ 的组出自 $q$，另 $k$ 个非空组出自 $(-1)^k(p-1)^k$，排列给 $k!$。这正是联合累积量的系数，包括 $F$ 单独成组的情形。每个误差的上确界都可乘 $2^n$ 后通过 $Q$。这里必须先作 $q/p$ 再投影，只对 $q$ 取最高项会得到原矩。

## 返回真实联合律

真子组函数的线性和在 $L^2(\mu)$ 与 $L^2(p\mu)$ 中的闭包是同一个向量集合，因为两范数等价。任何函数到此集合的距离在两范数下至多相差 $1+O(d_h)$ 的倍数。因此

$$
    \|\Pi_{[n]} F\|_2
       =(1+O(d_h))\|Q(q/p)\|_{L^2(\mu)}
       =\left|\kappa(F;X_1,\ldots,X_n)\right|\prod_i\|\ell_i\|_2
                                  +O\!\left(d_h^n(h^\eta+d_h)\right).
$$

第一式还用了先投影到全部 $A_i$ 再计算距离。单片分母恰为 $\|\Pi_{\{i\}}F_i\|_2=E[F_iX_i]\|\ell_i\|_2$。取极限并用分离点连续性即得 (1)。它允许右侧为零。

## 从平方识别符号

以 $F$ 逼近另一个远点，则得到所有分离面累积量的平方。两个候选律有同一平方时，同一阶的两个实解析核只能相同或互为相反数。因为有序异点的平面构形空间连通，两个核之和与差的乘积恒零。奇数阶为零。若 $2k$ 阶非零，取同一枚非负光滑窗 $f$ 填入全部槽，其累积量满足 $(-1)^{k-1}\kappa_{2k}(X(f))\ge0$，由[单窗 Lee–Yang 乘积][lee]对格片正权求对数后传到极限。若两个分离核互为相反数，则因 Wick 可积上盖无对角接触，两边同窗累积量都必须对所有非负 $f$ 为零。对非负窗的正线性组合极化，整个核为零，矛盾。故符号也确定。面矩由累积量恢复，指数矩与[单面重建][single]给出完整体场律。

[open]: ../../20261211-tangent-uniqueness/box/markov.md
[rank]: ../../20261211-tangent-uniqueness/higher/signed.md
[trace]: ../../20261211-tangent-uniqueness/fk/trace.md
[sphere]: ../../20261211-conformal-locality/radial/space.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[lee]: ../../20261211-tangent-uniqueness/field/zero.md
[single]: ../../20261211-tangent-uniqueness/fk/single.md
