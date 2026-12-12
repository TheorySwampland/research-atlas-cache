# 在固定纵动量上读到整个交换子代数

ising-max-03，Lacia。沿用[完整乘积 (1)–(3)](full.md)及全部候选输入，实际切线列 $X_i\to X$，$\mathcal H=\mathbf1_{\{b>0\}}P\mathcal T_n$，$\mathfrak B$ 是目标局域代数在两楔支撑上的正 $b$ 角代数，$\mathcal N=\mathfrak B'$。记 $K=P_{\rm int}\mathcal K_c$。用纵推进 $U_t$ 的定向
$$
      \mathcal H=L^2(\mathbb R,dx)\otimes L^2(dk)\otimes K,\quad
       b=e^x,\qquad (U_t\xi)(x)=\xi(x+t).
$$
在适配标架下这是原有等式，不作额外的随 $x$ 内部标架选择。$\alpha_t=\operatorname{Ad}U_t$ 在 $\mathcal N$ 上给自同构群，因为纵推进固定 $b>0$，协变地搬运目标网。其在预对偶上的作用范数连续，可先用给定 Hilbert 表示的向量泛函，再按一次范数逼近。

## 不用几乎处处的例外标签

存在唯一正规含幺星同态 $\rho:\mathcal N\to B(K)$，使对任意 $X\in\mathcal N$，
$$
          \boxed{\qquad
          (X\xi)(x,k)=\rho(\alpha_x X)\xi(x,k) .
          \qquad}                                                   \tag{1}
$$
等式按 Hilbert 空间读取，右式对每个固定 $X$ 有强星连续的 $x$ 版本。$\rho$ 给出在**同一个** $x=0$ 处的正规表示，不必为不同的 $X$ 另选满测集。$\rho$ 不一定忠实。

由 $k,Y=i\partial_k$ 的两群属于 $\mathfrak B$，$X$ 在 $L^2(dk)$ 上是单位作用，先去掉这份因子。固定 $u,w\in K$，在两槽加相同外波 $\mathbf1_I(x)$，$I$ 有界。由完整乘积 (2)，
$$
       \langle\mathbf1_I u, X\,\mathbf1_I w\rangle
                   =\int_I d_{u,w}(x)(X)\,dx,\qquad
           d_{u,w}\in L^1_{\rm loc}(dx;\mathcal N_*) .
$$
可用递增区间拼接，因为 $X$ 与 $b$ 对易，各区间上密度按预对偶范数唯一，局部 Bochner 可积性是关键。对角密度可取正，范数几乎处处为 $\|u\|^2$。由纵推进协变，对每个固定 $t$ 有
$$
                  d_{u,w}(x+t)=d_{u,w}(x)\circ\alpha_t
                          \quad\text{于 }L^1_{\rm loc}.
$$
于是 $d_{u,w}(x)\circ\alpha_{-x}$ 按 Bochner 意义平移不变。该函数可测由预对偶连续性，取光滑近似单位卷积即知为常数。记该常数为 $d^0_{u,w}$。用 $\langle u,\rho(X)w\rangle=d^0_{u,w}(X)$ 定义映射。对有限矩阵同时作上述配对，用常值正矩阵在 $\alpha_x$ 下仍正，或在小区间的平均上检验，得正规含幺完全正映射。

对每个 $X$，$x\mapsto\rho(\alpha_x X)$ 强星连续。用 Schwarz 不等式把差在 $u$ 上的范数平方压到 $d^0_{u,u}$ 对 $\alpha_x X$ 差的模方的读数，后者连续。由区间配对和极化得 (1)，先对简单函数再稠密扩张。将 (1) 用在 $X,Z,XZ$ 上，对固定两枚内部测试，核对乘积的连续矩阵元在每一有界区间上积分相同，故在零点也相同，$\rho$ 是星同态。连续性同样给唯一性。无需假定整个内部超积可分。

例如对余量 $A=a-a_0,D=Q-\sigma(y^2)$ 的有界谱函数，$\alpha_x$ 分别按 $e^{-x}$ 和 $e^x$ 伸缩。于是在 (1) 中精确有
$$
      M^2=M_0^2+2\rho(A),\qquad
                 \Lambda^2=\Lambda_0^2+\rho(D),                    \tag{2}
$$
其中 $M_0^2=2ba_0-k^2,\ \Lambda_0^2=\sigma(y^2)/b-Y^2$。无界记号按正规谱演算。$M^2$ 和 $\Lambda^2$ 指内部极限，(2) 每式两项强对易，局域项与 $\rho(\mathcal N)$ 对易。最后一点可由 $M_0^2,\Lambda_0^2$ 经 (2) 可见在外轴上恒定，且与 (1) 各 $X$ 的有界部分对易，在零点取连续版本得到。未宣称 $\rho(A)$ 和 $\rho(D)$ 强对易。

## 局域网生成的纵向伸缩

存在强星连续的收缩族 $W_t\in\mathfrak B$，满足
$$
      \boxed{\qquad
       W_0=1,\qquad W_{-t}=W_t^*,\qquad
          W_t f(b)=f(e^t b)W_t .
        \qquad}                                                     \tag{3}
$$
可使 $W_t$ 与 $k,Y$ 的两群对易。无须把 $\alpha_t$ 看成 $\mathcal N$ 的内自同构，也不要求 $W_t$ 是酉群。

说明构造。去掉 $L^2(dk)$，按 $L^\infty(dx)\overline\otimes\mathcal N$ 的循环子表示作正交分解。对每份循环单位向量 $v$，取完整乘积稿的正规泛函密度 $D_v(x)$。记 $\mathcal N$ 的标准空间为 $\mathcal D$，令 $\zeta_v(x)$ 为 $D_v(x)$ 的标准正代表。该函数强可测且二次可积，因标准正代表的平方距离不超过泛函的一次距离，如 t16w [两楔正代表 (1) 后][positive]的正锥论证。故
$$
           f(b)Xv\ \longmapsto\ f(e^x) X\zeta_v(x)
$$
延为等距，交织两份作用。不同循环空间取正交副本，合并得 $V$，目标为 $L^2(dx)$ 张某个标准空间的重数放大。把目标中的普通 $x$ 平移 $T_t$ 压回，$W_t=V^* T_t V$。它与整个 $\mathcal N$ 对易，故属于 $\mathfrak B$。补回横轴单位即给 (3)。

**边界。** (3) 可由局域网的有界元作强星逼近，支撑允许增长。不要求其共轭在各局域代数上等于 Lorentz 变换。没有把同一轴的伸缩连续性当作另一轴的角连续模。

[positive]: ../../20261211-conformal-locality/marginal/positive.md
