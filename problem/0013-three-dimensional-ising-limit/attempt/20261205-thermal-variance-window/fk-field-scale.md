# 三场强转折处的零场 FK 簇

写 $X=|C(0)|$ 为零场、无限体积自由 FK-Ising 图中原点簇的体积。以下结论针对剩余分支 $p_*=3/2$。记 $\rho=\min\{n:\sum_{Q_n}G_\beta\ge 3\chi/4\}$，$\beta<\beta_c$。按 $X/\chi$ 对原零场 FK 律 $\phi_\beta$ 加权，得磁化率实际抽取根簇的概率 $\phi_\beta^*$，因为 $\chi=E_\beta X$。则对每个 $\epsilon>0$，
$$
 \phi_\beta^*\{\rho^{9/4-\epsilon}\le X\le\rho^{9/4+\epsilon}\}\to1,
 \qquad
 \phi_c\{X\ge v\}=v^{-1/3+o(1)}.                                    \tag{1}
$$
因此零场中承担磁化率的簇在 $h=\rho^{-9/4+o(1)}$ 处开始受场影响。前文 $H_1=\rho^{-9/4+o(1)}$ 是**已让键图随场重排**的真实磁化转折。下面保留键图重排对非线性损失的精确贡献。[真实磁化的首次下降](response-crossover.md)

## 根簇的体积

用到两条已证的空间输入。$G_c(x)=(1+|x|)^{-3/2+o(1)}$，而有线 FK 盒的中心一臂概率 $w(R)=\phi^1_{Q_R,c}(0\leftrightarrow\partial Q_R)$ 至多 $R^{-3/4+o(1)}$。后一条来自有线一臂等于正边界磁化以及仓内 $w(R)\le C R^{-3/4} B_c(R)^{9/4}$，$p_*=3/2$ 给 $B_c(R)=R^{o(1)}$。无限体积的临界自由一臂 $\pi(R)$ 亦有 $\pi(R)=R^{-3/4+o(1)}$。上界用有线边界支配。反向，对 $0$ 和 $3Re_1$ 取互离半径 $R$ 的盒。连通两点需要两个盒内各有一臂。条件于远盒外配置，其一臂概率至多 $w(R)$，故 $G_c(3Re_1)\le\pi(R)w(R)$。[仓内正边界磁化界，式 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/boundary-marginal.md) · [FK 域马尔可夫性及边界比较，命题 2.11–2.12](https://arxiv.org/html/2510.23423v1#S2.SS2)

令 $N_R=|C(0)\cap(Q_R\setminus Q_{R/2})|$。则 $E_cN_R=R^{3/2+o(1)}$，且 $\phi_c(N_R>0)\le R^{-3/4+o(1)}$。对任何 $b<3/4$、$b>0$，有 $E_\beta N_R^2\le C_b R^{6-3b}$，一致于 $\beta\le\beta_c$。事实上，要使环带内的 $x,y$ 与零点同簇，在原点须有一条长 $cR$ 的臂，在 $x,y$ 各须有一条长 $c|x-y|$ 的臂，$c>0$ 取小以使三盒互离。在各自盒外依次条件化，三个上界可以相乘。对靠得很近的 $x,y$，其短臂因子用常数，亦包括 $x=y$。于是三点同簇率至多 $C_b R^{-b}(1+|x-y|)^{-2b}$，在 $x,y$ 上求和即得。这里始终使用单个原 FK 图的联合事件。

为证临界体积尾的上界，取 $R=\lceil v^{4/9}\rceil$。由离盒概率及盒内体积的一阶矩，
$$
 \phi_c(X\ge v)\le \pi(R)+v^{-1}\sum_{Q_R}G_c\le v^{-1/3+o(1)} .
$$
反向固定小 $\epsilon>0$ 并取 $v\le R^{9/4-\epsilon}$。有 $E_c[N_R;N_R<v]\le v\phi_c(N_R>0)=o(E_cN_R)$。在余下事件上用 Cauchy–Schwarz 和刚证的二阶矩上界，得 $\phi_c(X\ge v)\ge\phi_c(N_R\ge v)\ge R^{-3/4-o(1)}$。这里可先固定 $b<3/4$，最后令 $b\uparrow3/4$。代入 $R=\lceil v^{1/(9/4-\epsilon)}\rceil$，再令 $\epsilon\downarrow0$，得 (1) 的体积尾。

亚临界时 $r=\lceil\xi_{\exp}\rceil$。已知 $\chi=r^{3/2+o(1)}$，指数加权二点和 $\sum e^{c|x|/r}G_\beta\le C\chi$ 给 $\rho\le C'r$，而 $u_\rho\ge3\chi/4$ 给 $\rho=r^{1+o(1)}$。临界体积尾和热单调性给
$$
 E_\beta[X;X\le v]\le E_c[\min(X,v)]\le v^{2/3+o(1)} .
$$
在 $v=\rho^{9/4-\epsilon}$ 时除以 $\chi=\rho^{3/2+o(1)}$ 就得到 (1) 的小体积端。大体积端需要同温二阶矩。在 $T=\lceil r(\log r)^2\rceil$ 内，对上述二幂环带用 $L^2$ 三角不等式，得 $E_\beta|C(0)\cap Q_T|^2\le C_b T^{6-3b}$。计算 $E_\beta X^2$ 时，若 $L\le\max(|x|,|y|)<2L$、$L\ge T$，三点同簇只可能在较远点与零点连通时发生。至多 $C L^6$ 个格点对各以 $C e^{-cL/r}$ 上盖。对二幂壳求和给 $o(1)$。所以 $E_\beta X^2\le\rho^{15/4+o(1)}$，即 $E_\beta^*X\le\rho^{9/4+o(1)}$。Markov 不等式给大体积端。[同温二点的指数尾](thermal-four-point.md)

## 外场改变了哪一项

给有限自由图均匀加场 $h$。先对每簇的颜色求和，未着色键图相对零场按 $\prod_C\cosh(h|C|)$ 重加权，原点的条件磁化为 $\tanh(hX)$。合并两簇会将这个重加权因子乘以 $1+\tanh(h|C_1|)\tanh(h|C_2|)\ge1$，由零场 FK 的正相关性得 $m_\beta(h)\ge E_\beta\tanh(hX)$。固定亚临界温度耗尽自由盒，零场根簇几乎必有限，右端有界收敛。现在写
$$
 F_\beta(h)=\frac{E_\beta\tanh(hX)}{h\chi}
       =E_\beta^*\frac{\tanh(hX)}{hX},\qquad
 T_\beta(h)=\frac{m_\beta(h)-E_\beta\tanh(hX)}{h\chi}\ge0 .
$$
这两个量与前文的真实损失 $L(h)=1-m_\beta(h)/(h\chi)$ 满足
$$
 L(h)+T_\beta(h)=1-F_\beta(h)\ge(1-\tanh1)\,\phi_\beta^*(hX\ge1).
                                                                    \tag{2}
$$
$F_\beta$ 从 1 严格减至 0。由 (1)，$h\le\rho^{-9/4-\epsilon}$ 时 $F_\beta(h)\to1$，$h\ge\rho^{-9/4+\epsilon}$ 时 $F_\beta(h)\to0$。令 $s_\beta$ 满足 $F_\beta(s_\beta)=1/2$，则 $s_\beta=\rho^{-9/4+o(1)}$。在这个由原零场簇确定的剂量上有精确等式
$$
                          L(s_\beta)=\tfrac12-T_\beta(s_\beta).       \tag{3}
$$
若沿子列 $s_\beta/h_0$ 有界，且 $T_\beta(s_\beta)\le1/2-\eta$，其中 $\eta>0$ 固定，则 $A$ 有正下界，因 $L(s)\le (s/h_0)^2 A/6$。原临界非高斯见证随即成立。若 $A\to0$ 而 $s_\beta/h_0$ 有界，同一实际磁化计算反而强制 $T_\beta(s_\beta)\to1/2$。所以 (1) 的体积指数与场强指数相合，仍留下键图在真实场中的重加权，(3) 给出必须补上的准确差额。

## 同一温度下，键图重排最多能抵消多少三阶响应

在自由盒 $\Lambda$ 中令 $Y=\sum_C |C|^2$。给定键图后各簇符号独立，故条件方差为 $Y$，条件四阶累积量为 $-2\sum_C |C|^4$。全方差及四阶矩公式给
$$
 D_\Lambda= \frac{2}{|\Lambda|}E\sum_C |C|^4
                    -\frac{3}{|\Lambda|}\operatorname{Var}Y .
$$
每站第一项趋于 $2E_\beta X^3$。在固定 $\beta<\beta_c$，可将根限制在远离边层的位置，先截断另外三端直径再取极限，下述可和上盖控制尾项。于是 $0<D/(2E_\beta X^3)\le1$ 是原模型三阶响应在键图重排后保留的比例。它也等于 $\lim_{h\downarrow0}L(h)/(1-F_\beta(h))$，因为 $\tanh u=u-u^3/3+o(u^3)$ 且 $0\le u-\tanh u\le u^3/3$。

这个比例有计入抵消后的定量下界。在任意近临界高温态有
$$
 E_\beta X^3\le C r^3\chi^2(1+\log r)^3,\qquad
 \frac{D}{2E_\beta X^3}\ge\frac{c g}{(1+\log r)^3}.                 \tag{4}
$$
为证首式，在 $X^3$ 中求三外端与根同簇的概率。在 $Q_J$ 内，该事件使四标号在每个 FK 簇内均有偶数个，因此其概率至多为零场自旋四点矩，重合标号亦适用。用三对 Wick 划分作上界，每种划分的空间和至多 $|Q_J|\chi^2$。取 $J=\lceil C_0 r(1+\log r)\rceil$，其余最大根距在 $[L,2L)$ 的三端至多 $C L^9$ 组，每组至多 $e^{-cL/r}$（必须连到最远点）。$C_0$ 取足够大，外侧二幂壳和为 $O(1)$。最后代入 $D=r^3\chi^2 g$。同样，对每个固定 $\lambda>0$，$1-F_\beta(\lambda h_0)\le (\lambda h_0)^2E_\beta X^3/(3\chi)$，前文对真损失有 $L(\lambda h_0)\ge c_\lambda(\lambda h_0)^2 D/\chi$，故
$$
 \frac{L(\lambda h_0)}{1-F_\beta(\lambda h_0)}
       \ge \frac{c_\lambda g}{(1+\log r)^3}.                         \tag{5}
$$
在 $p_*=3/2$ 时，$g=r^{o(1)}$，两式都排除了键图重排将损失再缩小一个固定幂次的可能。在正则对数分支，(4)–(5) 的保证均至少为 $c_\lambda z^2/(1+\log r)^4$。这些比例仍可趋零，尚不足以在 $h_0$ 读到常数缺口。[实际均匀磁化损失及反泡图输入](cubic-response.md)
