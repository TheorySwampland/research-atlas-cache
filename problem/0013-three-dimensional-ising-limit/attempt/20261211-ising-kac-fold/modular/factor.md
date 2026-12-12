# 圆盘的交换子与中间 I 型因子

沿用[乘积分解](split.md)，允许在 $\mathcal M(O)$ 中对任意边界面积为零的有界开片 $U\Subset V\Subset O$ 使用重采样投影。参考律仍为给定 $V\setminus U$ 后的迹律。特别允许圆盘。则对任意 $0<R<S$，有

$$
 \begin{gathered}
   \mathcal M(D_R)\subset\mathcal N\subset\mathcal M(D_S),\qquad
                            \mathcal N\text{ 为 I 型因子},\\
   I(\mathcal M(D_R):\mathcal M(D_S)')\le C\,\frac{R}{S-R}
                                      \qquad(R<S\le2R).
 \end{gathered}
 \tag{1}
$$

[远距上界](decay.md)对交换子也成立。无需先知道 Haag 对偶。

## 交换子局部化

把[乘积分解](split.md)中的外半径改为 $S_0=(S+R)/2$，保留记号 $u,e,r,f,v$，其中 $v$ 读 $D_{S_0}^{\mathrm{out}}$。远距时用[远距稿](decay.md)改过的缓冲。两种情形都使 $w=(u,e,r)$ 为一个开圆盘的记录，$f$ 是其边缘直到 $S_0$ 的圆环。考虑 $\mathcal M(D_S)'$ 中的 $B$。

再将 (3) 的空间按 $f$ 分解。用 $\eta_f(dw)=\pi(dw\mid f)$，$\rho_f(dv)=\pi(dv\mid f)$，有等距变换

$$
 L^2(\pi)\longrightarrow
  \int^\oplus L^2(\eta_f)\otimes L^2(\rho_f)\,\pi(df)
$$

即乘 $\sqrt{d\pi(dw,dv\mid f)/d(\eta_f\otimes\rho_f)}$。它与[乘积分解 (3)](split.md)之差只是一项 $(w,f)$ 上的底测度换算。这是因为两个参考测度在给定 $w,f$ 时均取 $\rho_f$。在这个表示上，$\mathcal M(D_S)$ 包含 $(w,f)$ 的所有乘法，也包含将 $w$ 纤维投到常数的算子，后者取更新域为 $w$ 所在圆盘、参考域为 $D_{S_0}$。因此 $B$ 在每个 $f$ 上必为 $1\otimes B_f$。具体可用 $(w,f)$ 的有界函数左右乘该投影，得到 $w$ 纤维的所有矩阵单位，作可测 Gram–Schmidt 和截断即可。故

$$
                  \mathcal M(D_S)'\subset\mathcal B .
 \tag{2}
$$

另一方面 $\mathcal M(D_{S_0}^{\mathrm{out}})$ 也在 $\mathcal B$。此论证允许 $\mathcal M(D_S)'$ 比外部严格大。由[乘积稿](split.md)及[远距稿](decay.md)对扩大代数的证明，互信息上界成立。$S_0$ 与 $S$ 至多差二倍，固定倍半径的二点均匀可比。

## 空间分解

间隔资料 $r$ 给出的重数空间 $L^2(\pi(dr\mid e,f))$ 几乎处处为可分无穷维。确实，在 $r$ 中有一固定小圆片与 $e,f$ 正距。该片给定 $e,f$ 后的律与其边际律等价。片中可放任意多枚两两正距的小窗，联合律对边际乘积等价，由[片迹条件比较][subplane]逐枚应用。每一枚的线性磁读数有严格正方差，故每枚至少给两个正概率事件，其联合产生任意高维的 $L^2$。

于是可测选取各个重数空间到同一个 $\ell^2$ 的酉，由可数稠密柱函数逐纤维正交化即可。再用 $\pi(de,df)$ 与 $\pi(de)\pi(df)$ 的等价性，得到真正的 Hilbert 空间分解

$$
 \mathcal H\simeq\mathcal H_A\otimes\mathcal H_B\otimes\ell^2,
 \quad
 \mathcal H_A=\int^\oplus H_e\,\pi(de),\qquad
 \mathcal H_B=\int^\oplus K_f\,\pi(df).
$$

$\mathcal A,\mathcal B$ 分别只作用于头两个因子。因此取 $\mathcal N=B(\mathcal H_A)\otimes1\otimes1$，它包含 $\mathcal A$ 并与 $\mathcal B$ 对易。由 (2) 即有 (1)。

## 包含的互信息差

每个 $\mathcal M(D_s)$ 都由内部严格较小的同心圆盘代数生成。选择半径递增到 $s$ 的序列，在相邻代数间插入 (1) 的因子，就得到递增的 I 型因子生成同一代数。对相隔正距的嵌套圆盘 $D_1\subset D_2\Subset D_3\subset D_4$（下标为标签，圆心可异），记 $M_i=\mathcal M(D_i)$，则有

$$
       I(M_2:M_3')-I(M_1:M_3')
                      \ge I(M_2:M_4')-I(M_1:M_4')\ge0 .
 \tag{3}
$$

确实可先在 $D_2$ 外取略大的同心盘仍紧含于 $D_3$，得所需有限互信息及乘积表示。随后按 [Kudler-Flam，命题 2 的证明][increase]，先把 $M_1$ 换成其内部的含单位 $n$ 阶矩阵因子 $N$，分解 $M_2=N\bar\otimes(N'\cap M_2)$。互信息的链式法则把 (3) 两差之差变成

$$
 I(N\vee M_3':N'\cap M_2)-I(N\vee M_4':N'\cap M_2).
$$

有限矩阵因子的互信息至多 $2\log n$，故项均有限，单调性给非负。可分 I 型因子由递增的含单位矩阵因子生成，例如把无穷维可分 Hilbert 空间识别为固定参考向量的二能级不完全无穷张量积。先沿此逼近，再沿上一段的内部 I 型因子逼近，即得 (3)。这里是零时面的代数结论，尚未用洛伦兹变换改变圆盘方向。

[subplane]: ../../20261211-tangent-uniqueness/fk/subplane.md
[increase]: https://arxiv.org/pdf/2610.40874#page=6
