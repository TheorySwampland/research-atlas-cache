# 首行界的最小反例

本节继续[通用复形与 Veronese 的等价性](veronese.md)。记 $E=\operatorname{Sym}^q U$，$S=\operatorname{Sym}U$，$\mathfrak m=S_{>0}$，$H_{d,r}$ 为该文式 (1) 的同调。取稳定的多项式函子，具体计算可令 $\dim U\ge dq+r+1$。写 $X_I$ 为 $E$ 的单项式基，$\epsilon_I,\iota_I$ 为外因子上的左乘和对偶收缩。Koszul 微分是 $D=\sum_I X_I\iota_I$。定义子函子

$$
J_{d,r}=
\ker\left(H_{d,r}\xrightarrow{\sum X_I\otimes\iota_I}
          E\otimes H_{d-1,r}\right)
\cap
\operatorname{im}\left(\operatorname{Sym}^{q-1}U\otimes H_{d,r-q+1}
           \longrightarrow H_{d,r}\right).
\tag{1}
$$

第一箭头的 $X_I$ 是保留在张量因子中的基向量，第二箭头按多项式相乘。这里 $D\iota_I+\iota_I D=0$，故第一箭头有意义。

**缩减定理。** 对固定奇数 $q\ge3$，全维数 RC 等价于只在 $J_{d,r}$ 的 Schur 分量上检验首行界 $\lambda_1\ge2r-q$。若首行界有反例，可以同时要求

$$
p=\lambda_1-r,\quad N=\lambda_1,\qquad
2p+q+1\le N<q(p+1),\qquad
d\le\binom Np-1 .
$$

## 稳定零化子

被 $\mathfrak m$ 消去的稳定同调类恰为 $\mathfrak m^{q-1}H$。一向由 $D\epsilon_I+\epsilon_I D=X_I$ 得到。反向取一条多重齐次循环 $f$，选一个它未使用的变量 $z$。若 $z f=Dg$，则可取 $g$ 的 $z$ 权恰为一。于是唯一分解

$$
g=z a+\sum_{\theta}\epsilon_{z\theta} b_\theta ,
$$

其中 $\theta$ 遍历不含 $z$ 的 $q-1$ 次单项式，$a,b_\theta$ 的外因子和多项式因子都只用旧变量。比较 $Dg$ 中外因子含 $z\theta$ 的项，得 $Db_\theta=0$。余项给 $f=D a+\sum_\theta\theta b_\theta$，即为所求。多重权分解保持零化子，且每条权只涉及至多 $dq+r$ 个变量。这是稳定范围内的结论，在小维数上可能没有未使用变量。

## 极值选择

若[首行界](veronese.md)失败，按该文的等价性取最小的物理次数 $p$ 有低侧泛型失败。在这个次数取最大的失败维数 $N$。它存在，因为 $N\ge q(p+1)$ 时取 $p+1$ 个不交的 $q$ 维体积形式之和，每块上同调最低在一次，故张量积的 $p$ 次为零。其余变量可以旁观。

此时通用复形在 $p$ 处的非零同调无挠。取最小系数次数 $d$ 有非零同调。若出射矩阵的泛型秩为 $b$，可在一个非零 $b$ 阶子式上对非主元列逐一消元，清分母后得一组次数 $b$ 的齐次多项式循环，在分式域张成整个核。至少一个不能是边界，故 $d\le b\le\binom Np-1$。

令 $r=N-p$。在整个 $H_{d,r}$ 中取该次数对应的一个 Schur 副本 $S_\lambda$，由转置对应有 $\lambda_1\le N$。若严格小于 $N$，就会给物理次数更小的反例。这里使用[无挠证明](veronese.md)，因为更低次的所有泛型消失已经成立。所以 $\lambda_1=N$。

总收缩的像若非零，则 Pieri 规则给出 $H_{d-1,r}$ 中的分拆 $\mu\subseteq\lambda$。其首行不超过 $N$，仍违反首行界。首行更小违背 $p$ 的选择，相等则违背 $d$ 的选择。故该副本被所有收缩消去。

乘一次变量后只可能出现首行长度 $N$ 或 $N+1$ 的分拆。前者在 $r+1$ 处会给出物理次数 $p-1$ 的失败，后者给出次数 $p$ 但维数 $N+1$ 的失败。两个次数的无挠性都由较低次数的正合性保证。因此稳定的变量乘法在此副本上为零。由稳定零化子结论，该副本包含于 (1)。反向由 $J_{d,r}\subset H_{d,r}$ 即得。

## 每个可移角都必须出现

对被总收缩消去的一个 Schur 副本 $S_\lambda$，还有如下必要条件。设 $x_1,\ldots,x_n$ 是 $U$ 的基，对循环代表 $f$ 选 $h_I$ 使 $D h_I=\iota_I f$，置

$$
\beta_b=\partial_b f+\sum_I(\partial_b X_I)h_I .
$$

微分只作用于多项式系数。直接由 $Df=0$ 得 $D\beta_b=0$。若 $E_{ab}$ 是 $\mathfrak{gl}(U)$ 的矩阵单位，同时作用于多项式和外因子，则

$$
x_a[\beta_b]=E_{ab}[f].
\tag{2}
$$

因为 $D(\sum_I\epsilon_{x_a\partial_b X_I}h_I)=\sum_I x_a(\partial_b X_I) h_I-\sum_I\epsilon_{x_a\partial_b X_I}\iota_I f$，后一项恰为外因子上的作用，带负号。特征零下，可用等变分裂选此副本的循环代表及整个总收缩的原像，不需要逐个 $I$ 单独作等变选择。

令 $\eta:H_{d,r-1}\to U^*\otimes H_{d,r}$ 由 $g\mapsto\sum_a e^a\otimes x_a g$ 给出，其中 $e^a$ 是对偶基。于是 (2) 表明 $\eta\beta$ 在 $U^*\otimes S_\lambda$ 上为

$$
e^b\otimes f\longmapsto\sum_a e^a\otimes E_{ab} f .
$$

它是混合 Casimir 的负值。对每个可移角 $i$，在 $S_{\lambda-\square_i}$ 上为 $\lambda_i+n-i>0$。例如取二次 Casimir $\sum E_{ab}E_{ba}$，最高权 $\nu$ 上的值为 $\sum_i\nu_i(\nu_i+n+1-2i)$，由最高权向量上交换升降算子直接得到。将 $\lambda-\square_i,\lambda$ 和 $U^*$ 的值代入张量积展开即得上述标量。因此每个可移角的 $S_{\lambda-\square_i}$ 均在 $H_{d,r-1}$ 中出现，且通过乘一次变量可返回原副本。

这些条件仍未排除 (1) 中的全部低首行分拆。
