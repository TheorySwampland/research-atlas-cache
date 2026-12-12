# 二次测试的矩阵与任意初态转移

**结论**　沿用 [bootstrap.md](bootstrap.md) 的记号，$\langle B,C\rangle=\sum_{a<c} B_{ac}C_{ac}$。对 [#63](../../problem.md) 中的 $H$ 取正宇称谱投影 $P=P_I$。以 $\Gamma_{uv}=i\gamma_u\gamma_v$ 表示坐标二次单项式。范数均为算符范数，$\{A,B\}=AB+BA$。以下给出三条估计。

* 原模型中，取**预先指定**的实反对称矩阵正交归一族 $B_1,\ldots,B_m$，$m\le aN$，写 $Q_j=Q(B_j)$。对 $0<\delta\le1$，$a,b>0$ 固定，以至少 $1-e^{-bN}$ 的概率，对全部 $|I|\le N^{-2}e^{-\delta N}$ 同时成立

$$
 \boxed{\quad
 \left\|\left(\tfrac12 P\{Q_j,Q_k\}P\right)_{j,k=1}^m\right\|
 \le C_{a,b,\delta}.
 \quad}
 \tag{1}
$$

这里取在 $m$ 份物理空间直和上的块矩阵范数，没有先在矩阵指标上取迹。允许预选 $\exp(O(N))$ 族，调整常数即可。

* 若这些 $Q_j$ 两两对易，则在相同的量词下，

$$
 \boxed{\quad
 \left\|\sum_j Q_j P Q_j\right\|\le C_{a,b,\delta}.
 \quad}
 \tag{2}
$$

例如任意预选的互不相交的 $N/2$ 对 Majorana 坐标均适用。等价地，对全部初态 $\psi$，有 $\sum_j\|P Q_j\psi\|^2\le C_{a,b,\delta}\|\psi\|^2$。也等价于 $\|\sum_j Q_j P\psi_j\|^2\le C_{a,b,\delta}\sum_j\|\psi_j\|^2$，允许各项选择不同的向量。[bootstrap.md (1)](bootstrap.md) 在后一种表述中对应 $\psi_j$ 都取同一向量的标量倍数。

* 对**全部**二次单项式，允许在 $H$ 上加任意确定的 Hermitian 背景，$P$ 改为对应的正宇称块谱投影。对任意 $b>0$，以至少 $1-e^{-bN}$ 的概率同时对全部 $1\le L\le N$ 有

$$
 \boxed{\quad
 \sup_{|I|\le N^{-2}e^{-L}}
 \left\|\sum_{u<v}\Gamma_{uv}P_I\Gamma_{uv}\right\|
 \le C_b N^2/L.
 \quad}
 \tag{3}
$$

取 $L=\delta N$ 即得 $C_{b,\delta}N$，此时平均每个二次方向为 $O(1/N)$。这里也没有限制初态所在的能窗。由于可选坐标正交变换，全部方向和不依赖正交基。上述界还没有把平均转移换成一个固定坐标的趋零控制。

## 矩阵微分

先在一般高斯模型中令 $H(x)=H_\circ+\sum_{j,k=1}^m x_{jk}V_{jk}$，其中 $V_{jk}$ 都是 $d$ 维 Hermitian 矩阵，$x$ 是实 $m\times m$ 矩阵。引入

$$
 \Lambda=\sup_{\|u\|=\|v\|=1,\ u,v\in\mathbb R^m}
 \left\|\sum_{jk}u_jv_k V_{jk}\right\|.
$$

这里的速度只测试秩一系数。令 $\nu(p)=\|p\|_{\rm op}$ 为实 $m\times m$ 矩阵 $p$ 的算符范数，对 Fourier 变量使用

$$
 \|f\|_a^2=\int e^{2a\nu(p)}\|\widehat f(p)\|^2\,dp.
$$

$f$ 可取值于 $m$ 份物理空间的直和，可另带任意有限辅助因子。对任意 $s,E\in\mathbb R$，有

$$
 \|e^{is(H-E)}f\|_a\le e^{a\Lambda|s|}\|f\|_a.
 \tag{4}
$$

如 [resolvent.md (2)](resolvent.md) 的连续性方程，流的 $(j,k)$ 分量为 $\langle w,V_{jk} w\rangle$，$w$ 是演化后的 Fourier 向量。$\nu$ 为 Frobenius 距离下的 Lipschitz 函数，在最大奇异值非零且简单处，其梯度是对应的左右奇异向量外积。这样的点有满 Lebesgue 测度，因余集包含于一个非恒零多项式的零集。所以流与 $\nabla\nu$ 的配对绝对值至多为 $\Lambda\|w\|^2$。在权中先截断 $\nu$，用 Lipschitz 函数的弱导数积分，再去掉截断，即得 (4)。

对 $m$ 分量的输入 $f$ 定义

$$
 (\mathscr D f)_j=\sum_k\partial_{x_{jk}} f_k,\qquad
 (\mathscr D^\sharp f)_k=\sum_j\partial_{x_{jk}} f_j.
$$

两个 Fourier 乘子分别为 $ip,ip^{\mathsf T}$，故从权 $a$ 到权 $c<a$ 的范数至多为 $1/(a-c)$。记 $R_t=(I-it(H-E))^{-1}$，在直和上按对角重复，令

$$
 S_t=(R_t V_{jk} R_t)_{jk},\qquad Y_t=S_t^\ast S_t .
$$

由预解算符求导有

$$
 itS_t=\mathscr D R_t-R_t\mathscr D,\qquad
 -itS_t^\ast=\mathscr D^\sharp R_t^\ast-R_t^\ast\mathscr D^\sharp .
$$

故 $a\Lambda t\le1/2$ 时，按 (4) 与 [resolvent.md (3)–(5)](resolvent.md)，

$$
 \|Y_t f\|_c\le \frac{64}{t^2(a-c)^2}\|f\|_a.
 \tag{5}
$$

若 $T\ge t$，令 $C=R_t^{-1}R_T$，也按对角重复。此时 $S_T=C S_t C$，$\|C\|\le1$，故 $Y_T\preceq C^\ast Y_t C$，并且仍有 $\operatorname{Re}C^{-1}\succeq I$。于是 [resolvent.md (7)–(8)](resolvent.md) 的正矩阵乘积证明完全适用。

### 高斯输入

以下 $d\le 2^{N/2}$，$m\le N^2$，$x_{jk}$ 是独立标准实高斯。设 $\Lambda_0\ge\Lambda$，$\Lambda_0>0$，取 $1\le R\le N$ 和 $t_0>0$ 满足

$$
 t_j=t_0 e^{jR/N},\qquad
 a_j=(8\Lambda_0 t_j)^{-1},\qquad
 a_0m+a_0^2\le C_0 N,\qquad
 |\log t_0|+|\log\Lambda_0|\le C_0 N .
$$

则对每个 $b>0$，除概率至多 $e^{-bN}$，对全部 $|I|\le1/t_N$ 同时有

$$
 \boxed{\quad
 \left\|\big(P_I V_{jk}P_I\big)_{jk}\right\|
 \le C_{b,C_0}\frac NR\Lambda_0,
 \qquad P_I=\mathbf1_I(H(x)).
 \quad}
 \tag{6}
$$

确实，取 $g$ 为标准高斯密度的平方根。因 $\nu(p)\le\|p\|_{\rm F}$，初始 $\|g I_{md}\|_{a_0}^2\le md\,e^{O(a_0m+a_0^2)}$。又 $t_j(a_{j-1}-a_j)\ge R/(8N\Lambda_0)$，$a_{j-1}\Lambda_0 t_j\le e/8$。由正矩阵乘积、(5) 及高斯输入，固定 $E$ 时

$$
 \mathbb E\|Y_{t_N}\|^{2N}
 \le e^{O_{C_0}(N)}\left(C(N/R)^2\Lambda_0^2\right)^{2N}.
$$

若 $\|x\|_{\rm F}\le C_b N^2$，则 $\|H(x)-H_\circ\|\le\Lambda_0\|x\|_{\rm tr}\le C_b N^3\Lambda_0$，其中 $\|\cdot\|_{\rm tr}$ 是核范数。按 [resolvent.md (10) 后的盖网](resolvent.md)，以间距 $1/t_N$ 围绕条件背景的本征值盖网，所需网点为 $\exp(O_{b,C_0}(N))$ 个。对任意有能级的目标窗可选中心 $E$，使 $\|R_{t_N}^{-1}P_I\|\le\sqrt5$。在两个端点各乘一次 $P_I R_{t_N}^{-1}$，即有 $\|(P_I V_{jk}P_I)_{jk}\|\le 5\|Y_{t_N}\|^{1/2}$。Markov 不等式和并集即得 (6)，高斯范数例外可用增大 $C_b$ 吸收。

## 用二次反对易子选取四次方向

记

$$
 A_{jk}=\tfrac12\{Q_j,Q_k\}-\delta_{jk}I=\Gamma(B_j\wedge B_k).
$$

把 $B_j$ 视为其上三角系数对应的二形式，$\Gamma$ 按 [source.md](source.md) 对四形式作线性延拓。此式由重合一个标签时反对易、重合两个标签时贡献内积直接得到。线性映射 $x\mapsto \sum_{jk} x_{jk} B_j\wedge B_k$ 的欧氏算符范数至多为 $\sqrt6$。因 $B_j\otimes B_k$ 正交归一，只需检验从两个二形式的张量积到四形式的外乘。每个基四元组对应六种有序拆分，不同四元组所用坐标互不相交，故得此界。

因此可把一个独立四次样本写成

$$
 G=G_\circ+\frac1{\sqrt{6M}}\sum_{jk}x_{jk} A_{jk},\qquad M=\binom N4,
 \tag{7}
$$

其中 $x$ 为独立实高斯方阵，$G_\circ$ 是独立的高斯余项，用协方差补齐即可。下文的两种应用都先给定余项。这种分解不要求各 $A_{jk}$ 线性独立。

### 全二次空间

先取 $m=\binom N2$ 个坐标方向 $Q_j$。对 $u,v\in\mathbb R^m$ 的单位向量，写 $Q_u=\sum_j u_jQ_j$。用实反对称矩阵的标准形，$\|Q_u\|\le\sqrt{N/2}$，所以

$$
 \left\|\sum_{jk}u_jv_k A_{jk}\right\|
 =\left\|\tfrac12\{Q_u,Q_v\}-\langle u,v\rangle I\right\|\le C N.
$$

在 (7) 的系综加任意确定背景，取 $\Lambda_0=C N/\sqrt{6M}$，$t_0=N^2$，$R=L$。此时 $a_0=O(N^{-1})$，$m=O(N^2)$，满足 (6) 的条件。乘回 $\sqrt{6M}$，恢复标量对角，得到

$$
 \left\|\left(\tfrac12 P\{Q_j,Q_k\}P\right)_{jk}\right\|
 \le C_b N^2/L .
 \tag{8}
$$

加入块交换子 $(\tfrac12 P[Q_j,Q_k]P)_{jk}$ 后得到 Gram 矩阵 $(P Q_j Q_k P)_{jk}$。交换子在一行中至多有 $2(N-2)$ 个非零块，均为范数至多一，列也相同，故块矩阵范数至多为 $2(N-2)$。这个 Gram 矩阵来自横排算符 $(Q_j P)_j$，所以范数等于 $\|\sum_j Q_j P Q_j\|$。由 $L\le N$ 即得 (3)，同时性用整数 $L$ 的网向下取整。

### 预选的至多线性维子空间

现令 $m\le aN$，在原模型中用 [bootstrap.md 一步缩窗](bootstrap.md) 的分解。取 $L_1=\delta N$，$L_0=L_1/2$，$l=L_1-L_0$，$\alpha=N^{-10}e^{-(L_0+L_1)/2}$，$H'=\sqrt{1-\alpha^2}\,H_0+\alpha G$，其中 $H_0,G$ 为独立的原样本。由该文 (1)，除概率至多 $e^{-(b+2)N}$，对 $H_0$ 的全部宽度不超过 $N^{-2}e^{-L_0}$ 的谱块 $P_0$ 有

$$
 \sup_{\|u\|=1}\|Q_uP_0\|\le K,\qquad K=C_{a,b,\delta}\ge1.
$$

因此在这些块中有

$$
 \sup_{\|u\|=\|v\|=1}
 \left\|P_0\sum_{jk}u_jv_k A_{jk}P_0\right\|\le K^2+1 .
 \tag{9}
$$

固定好的 $H_0$，取 (7)，在 $\operatorname{ran}P_0$ 上对 $H_{\rm eff}=P_0 H'P_0$ 用 (6)。由 (9) 可取 $\Lambda_0=\alpha(K^2+1)/\sqrt{6M}$，$t_0=N^2/\alpha$，$R=l/4$，此时 $a_0=O(1)$。给定 $G_\circ$ 后，(6) 的估计与之无关。对至多 $D(D+1)/2$ 个 $P_0$ 取并集，$D=2^{N/2-1}$，并乘回 $\sqrt{6M}/\alpha$，以条件失败概率至多 $e^{-(b+2)N}$ 有

$$
 \left\|\left(P_{\rm eff} A_{jk}P_{\rm eff}\right)_{jk}\right\|
 \le C_{a,b,\delta},\qquad
 P_{\rm eff}=\mathbf1_J(H_{\rm eff}),\quad |J|\le \alpha N^{-2}e^{-l/4}.
$$

在 $\|G\|\le C_b\sqrt N$ 上，按 [bootstrap.md (6)](bootstrap.md)，对每个所需的 $P'=\mathbf1_I(H')$ 可选 $P_0$ 和 $P_{\rm eff}$，使 $\|(1-P_{\rm eff})P'\|\le C_b(e^{-l/2}+N^{10}e^{-l/4})$。因 $\|(A_{jk})_{jk}\|\le C mN$，换成 $P'$ 的块压缩只需增加 $o(1)$。再加回对角项，使用 $H'$ 与 $H$ 同分布，即得 (1)。这些步骤只使用了原样本的高斯分解及 (9)，没有在给定主体后再作旋转。若所有二次式彼此对易，(1) 的矩阵已经是 Gram 矩阵，所以也证得 (2)。

## 交换子的精确余项

对一般正交归一族，定义从正宇称空间到 $N$ 份负宇称空间直和的列

$$
 X_j=\big(\sum_c (B_j)_{ac}\gamma_c\big)_{a=1}^N,\qquad
 F=(\gamma_1 P,\ldots,\gamma_N P).
$$

则有

$$
 X_j^\ast X_k=2\delta_{jk}I+\tfrac12[Q_j,Q_k],\qquad
 \left\|\sum_j Q_j P Q_j\right\|
 \le \left\|\left(\tfrac12P\{Q_j,Q_k\}P\right)_{jk}\right\|
     +2+2\left\|\sum_c \gamma_c P \gamma_c\right\|.
 \tag{10}
$$

确实，$X_j^\ast X_k$ 的二次系数来自 $B_j^{\mathsf T}B_k=-B_j B_k$ 的反对称部，故等于 $2\delta_{jk}I+iQ([B_j,B_k])$。用 $[Q(B),\gamma(v)]=2i\gamma(Bv)$ 即得 $[Q_j,Q_k]=2iQ([B_j,B_k])$。横排算符 $(X_j P)_j$ 分解为先施加系数矩阵 $j\mapsto ((B_j)_{ac})_{a,c}$ 再对每个 $a$ 施加 $F$，前者的范数是 $\sqrt2$。所以 $(P X_j^\ast X_k P)_{jk}$ 的范数至多为 $2\|FF^\ast\|$。将其代入完整 Gram 矩阵即得 (10)。

反之，取 $Q_j=i\gamma_1\gamma_j$，$2\le j\le N$，则

$$
 \left\|\sum_{j=2}^N Q_jP Q_j\right\|
 =\left\|\sum_{j=2}^N \gamma_j P\gamma_j\right\|.
$$

这些 $Q_j$ 两两反对易，(1) 的块矩阵恰为 $I_{N-1}\otimes P$。要把 (2) 扩展到一般预选的 $O(N)$ 维二次空间，由 (10) 和这个例子，剩余条件恰可归结为 $\|\sum_c\gamma_c P\gamma_c\|=O(1)$。这会控制一次方向平均的最坏初态转移，仍不是固定单项式的对角 ETH。
