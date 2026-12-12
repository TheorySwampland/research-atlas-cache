# 高斯报告的生成元、逐次收缩与磁荷的随机展开

ising-06 内部 selection，Lacia，2026-12-12 UTC。原格条件证明。采用[任意实场的树界](cluster.md)以及[真实报告 (1)–(9)](report.md)。只用真实报告边际，允许单站精度之和很大。本页把各阶误差写成二点行和的幂。下一页[薄表](thin.md)另把每档精度小而行和未必小的情形分离。

## 两种张量

固定一份先验，按支撑在内盒 $I=Q_R$ 的实场 $h$ 倾斜。用 $P(h)$ 表对数矩母函数，$\phi(h)$ 表外部递增函数 $F$ 的倾斜均值，$F$ 的支撑和宿主图如[树界](cluster.md)。对非空标号表 $A$ 置

$$
        C_A=\partial_A P,\qquad B_A=\partial_A\phi/u_* .
$$

$u_*>0$ 是固定常数。还允许直接取零场原格及 $\phi=c$ 为远端磁荷，$u_*=1$。此时 $B_i=b_i$ 对一切有限实场介于零与一。以下 $C_{ij}$ 是倾斜协方差，$m_j=C_j$。采用树界稿的 $H(A),K(A)$，有

$$
          |C_A|\le C_n K(A),\qquad
          |B_A|\le C_n H(A)\sum_{i\in A}B_i,\qquad |A|=n.          \tag{1}
$$

第一式在 $n=1$ 时由 $|m_i|\le1$ 得到。

取任意非负站精度 $t_j$。沿[真实报告路径](report.md#真实观测的微分)读出至时间 $s\le1$ 的后验场 $h_s$，令 $I_j(s)$ 为实际创新布朗运动的坐标。即

$$
      dh_{s,j}=t_j m_j(h_s)\,ds+\sqrt{t_j}\,dI_j(s),\qquad
      \mathcal D=\sum_j t_j(\tfrac12\partial_{jj}+m_j\partial_j),
                       \qquad L_j=\sqrt{t_j}\partial_j .
$$

$h_0$ 可为给定的实场，实际自旋按含 $h_0$ 的先验抽样。本页的 $I$ 与 $I_j(s)$ 由有无时间参数区分。$I_j$ 是创新，因而其全体终值独立标准正态，一般不等于原仪器噪声。

自旋平方为一给出 $\partial_{jj}P=1-m_j^2$，$\partial_{jj}\phi=-2m_j\partial_j\phi$。磁荷版本可先取远站再传极限。逐标号求导得到精确公式

$$
 \begin{aligned}
    \mathcal D C_A
       &=-\tfrac12\sum_j t_j
         \sum_{\varnothing\ne S\subsetneq A}C_{jS}C_{j,A\setminus S},\\
    \mathcal D B_A
       &=-\sum_j t_j
         \sum_{\varnothing\ne S\subseteq A}C_{jS}B_{j,A\setminus S}.
 \end{aligned}                                                     \tag{2}
$$

$jS$ 表加入一枚新标号，哪怕其站位已出现。两式的内和均按标号子集，故自动包含重复次数。一般乘积的交叉项为 $\sum_j(L_j U)(L_j V)$。

## 每次加一标号的费用

置 $\rho_j(A)=\sum_{i\in A}g_{ij}$，$g_{ij}=g_{1\vee|i-j|}$。有

$$
      H(jA)\le C_n H(A)\rho_j(A),\qquad
      K(jA)\le C_n K(A)\rho_j(A).                                  \tag{3}
$$

在任一生成树中取 $j$ 的最近邻 $a$，用从 $a$ 指向 $j$ 其余邻居的边替代相应边。这些距离至多扩大两倍，由滑动幂，旧权至多为新权乘 $C_n$。去掉 $ja$ 得第一式。直径不减给第二式。

把 $C_A$ 的基准量取为 $K(A)$，$B_A$ 的取为 $H(A)$。在 (2) 中，一项的两个树相交于新标号 $j$，合起来是 $jA$ 的树。第二式还有一笔 $g_{D_{jS}}\le C\rho_j(A)$。第一式有两笔直径权，其中一组的直径至少为 $D_A/2$，另一笔同样至多 $C\rho_j(A)$。所以在 (2) 中每个 $j$ 的新基准量至多为原基准量乘

$$
                         C_n t_j\rho_j(A)^2.                        \tag{4}
$$

对乘积的交叉项用 (3) 两次也有同样结论，$A$ 可取全部旧标号。故对

$$
       \epsilon=\max_{i\in I}\sum_{j\in I} t_j g_{ij}^2
$$

每次生成元求和只付 $C_n\epsilon$。每次单独的 $L_j$ 则只付 $C_n\sqrt{t_j}\rho_j(A)$，平方后求和同样付 $C_n\epsilon$。若只添加 $J\subset I$ 上的报告，单步的 (4) 可直接在 $J$ 上求和，不必取全行最大值。

例如，固定任意有限实场作为起点，新增 $J$ 上的真实报告前后以 $'$ 和 $''$ 区分。对于 $U=C_A$，或 $U=B_A$ 且为原格远端磁荷，分别记基准量为 $w_U=K(A),H(A)$。由 (1)–(4)，任一固定 $p\ge2$ 有

$$
     \boxed{\quad
       \|U''-U'\|_p\le C_{n,p}w_U(\sqrt e+e),\qquad
              e=\sum_{j\in J} t_j \rho_j(A)^2 .
     \quad}                                                        \tag{5}
$$

这里不要求 $\epsilon$ 小，也不限制已给出的场。证明只须积漂移，再对鞅用二次变差。可在给定所有旧报告后使用，因为远端情形下 $B_i\le1$ 对每张固定实场成立。

## 任意固定阶的展开

设 $U$ 是有限个上述张量的乘积，或再乘若干固定标号的 $B_i$ 的实幂、对数的非负整数幂。后一情形要求初值 $B_i$ 在固定正区间内，且对所需任意有限矩阶有

$$
        \sup_{0\le s\le1}\max_{i\in I}
                 E(B_i(h_s)^p+B_i(h_s)^{-p})\le C_p .              \tag{6}
$$

可在[报告稿](report.md)的相对先验下取 $u_*$ 为一枚初始响应，其余初值由相对可比性控制。对零场原格远端磁荷则在 $F=\sigma_y$ 下取 $u_*=G(0,y)$ 后送远。两种情形对任何预定的有限多阶均只要求 $\epsilon$ 依这些阶充分小。在没有幂和对数时只需相应的正次矩。以下 $w_U$ 为各张量基准量之积，单标号的幂和对数计作一。

对每个固定 $l\ge0$，

$$
         E U(h_1)=\sum_{r=0}^l\frac{\mathcal D^r U(h_0)}{r!}
                             +O_{l,U}(w_U\epsilon^{l+1}).          \tag{7}
$$

还可保留逐样本的随机展开。把 $\mathcal D$ 作为时间字母，权二，$L_j$ 作为创新字母，权一。由 $U$ 开始，每步用 Itô 公式将被积函数写为初值加时间积分和创新积分，直至所取字的总权第一次达到或超过 $m+1$。则总权至多 $m$ 的项是初值处按字组成的算子作用在 $U$ 上，乘以相应次序的迭代积分。所有剩余项的 $p$ 阶范数之和，先对同一字母类型的坐标指标求和再取范数，至多

$$
                       C_{m,U,p} w_U\epsilon^{(m+1)/2}
                        \qquad(\epsilon\le1).                      \tag{8}
$$

为核实，每步将乘积和复合函数展开。幂和对数仅引入更多单标号幂和对数以及固定常数。对每一张固定指标表，用 (1)、(6) 和 Hölder 控制张量乘积的 $p$ 阶范数，再以 (3)–(4) 倒序删最新标号。时间步按绝对值求和，创新步先平方再求和开根。每个时间积分可用 Minkowski，每个创新积分的 $p$ 阶范数可用 $C_p$ 乘各坐标被积函数 $p$ 阶范数的平方积分和之根，取 $p\ge2$ 即可。这一倒推亦适用于带有所有旧标号的新项，因总阶预先固定。这样每个时间字母付 $O(\epsilon)$，每个创新字母付 $O(\sqrt\epsilon)$。求期望时只剩纯时间积分，直接迭代期望的生成元公式即得 (7)。固定有限表上涉及对数可先停在有界区内。由 (6) 及导数公式相应随机积分在满区间可积，或直接用有限指数和在有界时间的高斯尾去停时。

## 真空下的首个随机项

取零场原格 $h_0=0$，用远端磁荷。定义

$$
 \begin{gathered}
    e_i=\sum_j t_j G_{ij},\qquad
    d_i=\sum_{j,k}t_jt_k G_{ij}G_{jk},\qquad
    T_{ijk}=-\partial_i\partial_j\partial_k c(0),\\
    V_{il}=\sum_{j,k}t_jt_k T_{ijk}T_{ljk},\qquad N_j=I_j(1).
 \end{gathered}
$$

这里的 $N$ 来自同一份真实报告路径。由 (8) 取 $m=3$，

$$
  \boxed{\quad
    b_i(h_1)=1-e_i-\frac12\sum_{j,k}\sqrt{t_jt_k}\,T_{ijk}
                                (N_jN_k-\delta_{jk})
                       +O_{L^p}(\epsilon^2).
  \quad}                                                           \tag{9}
$$

确实 $b_i$ 是偶函数，$\mathcal D$ 保持奇偶而 $L_j$ 改变奇偶，所以总权一和三的初值均为零。时间项由 (2) 直接求出，二重创新项按 $j,k$ 交换后合并。该式亦适用于 $\log b_i(h_1)$，只去掉常数一。

取 (7) 到二次，还有

$$
 \begin{aligned}
     E b_i(h_1)&=1-e_i+d_i+O(\epsilon^3),\\
     -E\log b_i(h_1)&=e_i-d_i+\tfrac12 e_i^2+\tfrac14 V_{ii}
                                                   +O(\epsilon^3),\\
     \operatorname{Cov}(\log b_i(h_1),\log b_l(h_1))
                         &=\tfrac12 V_{il}+O(\epsilon^3).
 \end{aligned}                                                     \tag{10}
$$

具体地，$\mathcal D^2 b_i(0)=2d_i$，因 (2) 中 $C_{ij}$ 与 $b_j$ 的交叉项在零场消失，两份漂移贡献由交换 $j,k$ 相等。$\sum_j t_j(\partial_j b_i)^2$ 在零点值和梯度全为零，生成元作用后在零点为 $V_{ii}$。套复合函数公式得第二式。最后一式用 (9)、$V_{ii}\le C\epsilon^2$ 与高斯二次积矩即可。

(7)–(10) 的误差不随点数和总精度变化。未得到让阶数一并趋于无穷的收敛级数，也未证明两种格宽上的张量相同。故仍未解决 Comparator C。

## 版本

[树界](cluster.md)及[真实报告](report.md)的 Git blob 前缀依次为 `818bbf32281b`、`552e831daba9`。写作时 atlas 缓存 HEAD 为 `58740585244e2cd52c579b87e398ef7a5ff0420e`。
