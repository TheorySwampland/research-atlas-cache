# 单载体整次幂的统一误差

端名 `atlas-98`，Lacia，2026-12-12。新纸面推导，待复核。由 [单标签迭代](single.md) 的右侧投影比较和 [静态平均](filter.md) 给出随迭代次数的递推改进。新的指数只作上界，不假定达到最优。

## 结论

沿用 [单标签迭代](single.md) 的 $z=a(\beta+i\alpha)$、$V=4a^2\alpha^2/3$ 和 $Z=Z_{a\alpha,a\beta}$。记
\[
 d_*=\frac{\sqrt5-1}{2}.
\]
对任一 $d>d_*$、任意固定的 $\alpha>0,\beta\in\mathbb R$，有
\[
 \boxed{\displaystyle
 \|Z^m-e^{im(Vp-2\beta aV\Omega)}\|_{2,p}
 \le C_{d,\alpha,\beta}\min(1,|p| a^2|m|^d),\qquad m\in\mathbb Z.}
 \tag{1}
\]
对每个 $a>0$ 在几乎处处 $p$ 成立。不要求 $a^3m$ 有界。尤其在 [单标签迭代](single.md) 式 (3) 的时间范围内，无须限制动量带，误差对几乎处处的 $p$ 有 $C_T |p|a^{2-3d}$ 界，$2-3d$ 可以任意接近 $(7-3\sqrt5)/2$。当 $\beta=0,\alpha=1$ 时不再含时间项，正是对 [有序配对](ordered.md) 式 (4) 所用的连续极限平移界的改进。

## 迭代假设

假设对纯虚标签有
\[
 \|Z_{c,0}^n-e^{in V_c p}\|_{2,p}
    \le C |p| c^2 n^\gamma,\qquad n\ge1,\quad 0<\gamma<1 .
 \tag{2}
\]
起始可用任意 $2/3<\gamma<1$。将证明任一
\[
 d>\frac{1+\gamma}{2+\gamma},\qquad d<1
 \tag{3}
\]
都满足 (1)，包括纯虚标签本身。取 $\gamma>d_*$，每次更新到 $\gamma$ 与式 (3) 右端的中点，这个递减序列的极限为 $d_*$。故只需证明一次更新。

## 任意固定层数

取 $k$ 层，$r_i=2^{i-1},\ B_i=r_i+1+i/8$，记
\[
 M=\sum_{i=1}^k r_i=2^k-1,\qquad A=B_k+\gamma r_k.
\]
可以固定充分大的 $k$ 使
\[
 M/2<A<M,\qquad 2A/(M+2A)<d ,
 \tag{4}
\]
因 $A/M\to(1+\gamma)/2$。对任意 $b>0$、充分大 $R$，以 $c_i=b R^{B_i/2}$，$m_i=\lceil R^{r_i}\rceil$ 构造 [静态平均](filter.md) 式 (1) 前的单尺度平均，这里称为 $P_{b,R}$。由 (2) 及乘积望远镜，
\[
 \|1-P_{b,R}\|_{2,p}\le C|p| b^2 R^A .
 \tag{5}
\]

用 [单标签迭代](single.md) 式 (1) 的 $R_b$，此处下标 $b$ 表示标签尺度，与探针参数 $R$ 分开。令 $E$ 将 $b$ 加倍，选充分大的固定 $N$，定义
\[
 F_b=\prod_{i=1}^N\frac{1-2^{-i} E}{1-2^{-i}}\,R_b,\qquad
 D_b=F_b-F_{b/2}.
\]
则
\[
 \|D_b\|_{2,p}\le C|p|/b,\qquad
 \boxed{\displaystyle
 \|P_{b,R} D_b\|_{2,p}
     \le C |p| b^{-1}\sqrt{\log R}\, R^{-M/2}.}
 \tag{6}
\]

第一项由单标签的普通界。第二项只需 [单标签迭代](single.md) 式 (5)–(7) 的同一证明，两个不同尺度的 $F$ 之间共同首项消去，因此没有用到 $J_*$ 的外推阶数限制。具体取 $N=1000(M+1)$。点估计的各层低次参数仍至多 $C R^{-1/16}$，取固定阶 $64(M+1)$ 即可。归一化的 $b^2\iota D_b$ 在穿越展开中任一列表后，其右侧投影在普通二阶范数至多 $C R^{-9N/16}$。列表长 $n\le C R^{r_k}$、最大半径为 $bR^{B_k/2}$。在 [逐动量二次核](radial.md) 式 (5) 后的首槽估计中，截断长度取
$C_N c_j^2((1+n)^6+\log R)$，
可让指数尾项小于任意给定负幂。除去该尾项后，空间平均范数至多
\[
 C b R^{B_k/2}\sqrt{n((1+n)^6+\log R)} R^{-9N/16}
     \le C' b R^{-M}.
\]
左侧截断取 $C_N b^2\log R$ 亦给相同的上界。中间段仍由点估计给 $C b\sqrt{\log R}\,R^{-M/2}$，从而得 (6)。所有截断均可先在空间长度 $b^2$ 缩放成一后进行，所以这里 $b$ 不需有上界。

## 双向尺度的静态平均

置 $b_j=2^j a$，$j\in\mathbb Z$。沿这条网格，(1) 的既有较弱展开，即 [单标签迭代](single.md) 式 (1)，给出
$F_{b_j}\to F=2i\beta\Omega$ 于条件 $L^{9/8}$ 当 $j\to-\infty$，且误差范数沿此方向可和。由逆级数得到
\[
 R_a-F=\sum_{j\in\mathbb Z} d_j D_{b_j},\qquad
 d_j=1\ (j\le0),\qquad |d_j|\le C 2^{-j}\ (j>0).
 \tag{7}
\]
事实上逆多项式级数系数 $q_i$ 由部分分式分解为有限个几何列的线性组合，即 $q_i=\sum_{l=1}^N c_l 2^{-li}$，因为各根不同。系数和为一。对 $R_a=\sum_{i\ge0} q_i F_{b_i}$ 的每一项展开 $F_{b_i}-F=\sum_{j\le i}D_{b_j}$，得 $d_j=\sum_{i\ge\max(0,j)}q_i$。正方向用普通条件二阶界，负方向用上段的 $9/8$ 阶界，足以绝对求和。

选择
\[
 2/M<\kappa_-<2/A<\kappa_+<4/M
\]
由 (4) 这是可行的。对任意充分大的 $R$，取 $R_j=R\,2^{-\kappa_-j}$ 当 $j\le0$，以及 $R_j=R\,2^{-\kappa_+j}$ 当 $j>0$。用全部 $R_j$ 大于某个固定充分大常数的指标，构造乘积
\[
 P=\prod_j P_{b_j,R_j}.
\]
其余指标按恒等处理。由 (5) 有
\[
 \|1-P\|_{2,p}\le C|p| a^2 R^A .
\]
因为 $2-\kappa_- A>0$，负方向的尾部可和，故该乘积在条件二阶及几乎处处均存在，正方向用 $2-\kappa_+ A<0$。另外由 (6)–(7)，
\[
 \boxed{\displaystyle
 \|P(R_a-2i\beta\Omega)\|_{2,p}
      \le C |p|a^{-1}R^{-M/2}\sqrt{\log R}.}
 \tag{8}
\]
事实上负方向归一后的因子为
$2^{(\kappa_- M/2-1)j}$，其和可吸收来自 $\log R_j$ 的额外多项式。正方向因子为 $2^{(\kappa_+ M/2-2)j}$，也可和。未加平均的正方向尾项用 $2^{-2j}$，合计至多 $C R^{-2/\kappa_+}\le C R^{-M/2}$。这里没有单独要求 $P\Omega$ 与未乘平均的频率有二阶差。

## 整次幂

用 $q=|p|a^2,\ n=|m|\ge1$。对有界的 $n$ 可直接用
$\|Ze^{-iVp}-1\|_{2,p}\le C q$
及
$\|e^{-2i\beta m aV\Omega}-1\|_{2,p}\le C q n^{2/3}$。
当 $n$ 大，先设 $q n^d\le1$，否则 (1) 由平凡界得到。令 $w=Ze^{-iVp}$，$u=2\beta aV\Omega$。在 (8) 将 $R_a$ 换为 $e^{iVp}R_a$ 的额外代价至多 $C q |p|/a$，因为 $\|R_a\|_{2,p}\le C |p|/a$。由 [单标签迭代](single.md) 最后一节的整次幂不等式及 (8)，
\[
 \|(\bar w)^m-e^{imu}\|_{2,p}
 \le C \left[q R^A+nq R^{-M/2}\sqrt{\log R}
                  +n q^2+q n^{1/3}\right].
\]
最后一项是 $\|\min(2,C n a^6\Omega^2)\|_{2,p}$ 的尾积分界，在 $|\Omega|=n^{-1/2}a^{-3}$ 剖分即可。第三项 $nq^2\le q n^{1-d}\le q n^d$。取
$R=n^{2/(M+2A)}$，由 (4) 还有余量吸收对数。取共轭即得 (1)。

## 余相位的尾

令 $E_z=\operatorname{Arg}\big(Z e^{-i(Vp-2\beta aV\Omega)}\big)$，对 $0<s\le1$ 有
\[
 \boxed{\displaystyle
 \Pr_p(|E_z|\ge s)\le C_d\min(1,p^2a^4 s^{-2d}).}
 \tag{9}
\]
在 $1\le m\le \lceil 8/s\rceil$ 平均 (1) 的平方，在 $s\le |x|\le\pi$ 时 $|e^{imx}-1|^2$ 的该平均至少为一，由几何和的模上界 $1/|\sin(x/2)|$ 得到。故 (9) 成立。该式给小角度处条件尾的控制，未对其下一个非平凡极限或另一时间指数提出假设。
