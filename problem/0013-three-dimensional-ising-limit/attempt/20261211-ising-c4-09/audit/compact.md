# 小幅调整各层代价以排除尾部逃逸

本页给[正源变分](../polar/variation.md)一个紧性工具。只要求能对分层的非负量逐层选权，可令全部权任意接近同一常数。所选代价依赖要极大化的函数。结论控制全部近极值列，未解决[顶点化](../vertex.md)的硬端。

## 抽象形式

设非空候选集上给定有界实函数 $F$ 和非负量
$$
            e_0,e_1,\ldots,\qquad
            E=\sum_{j\ge0}e_j\le M<\infty .
$$
任取 $a<b$，在一致范数下考虑非减序列 $a\le w_j\le b$ 组成的完备空间。令
$$
                  F_w=F-\sum_{j\ge0}w_j e_j .
$$
则有稠密的 $G_\delta$ 集合的权满足
$$
 \boxed{\quad
     \lim_{N\to\infty}\lim_{\rho\downarrow0}
       \sup_{F_w(x)>\sup F_w-\rho}\ \sum_{j>N} e_j(x)=0 .
      \quad}                                                       \tag{1}
$$
这里 $a$ 可取正，$b-a$ 可任意小。也可固定 $w_\infty=\lim_j w_j=b$，再在该闭子空间内取稠密的 $G_\delta$。后者允许只用有限段上的微扰来作证明。

把候选映到 $(F,E,e_0,e_1,\ldots)$，取积拓扑下的闭包 $K$。它是紧度量空间，无须原候选集有任何拓扑。各坐标仍用同一字母记。在 $K$ 上
$$
     d=E-\sum_{j\ge0}e_j\ge0,\qquad
     F_w=F-w_\infty E+\sum_{j\ge0}(w_\infty-w_j)e_j .
$$
$d$ 上半连续，$F_w$ 连续，因为末式的级数尾一致趋零。更有
$\|F_w-F_v\|_\infty\le M\|w-v\|_\infty$，可在稠密的原候选像上验证。此处把逃逸部分按极限权计费。

给 $\eta>0$，要求 $K$ 上 $F_w$ 的**每个**极大点都满足 $d<\eta$。这是开条件，因为闭集 $\{d\ge\eta\}$ 若非空，其上最大值与全局最大值有严格间隙。下面证明稠密。

先对任意给定权作任意小改动，使 $w_0>a$，例如向常数列 $b$ 作凸组合。记 $E_*$ 为当前全体极大点中 $E$ 的最大值。由紧性，充分小的权扰动后每个新极大点都有 $E\le E_*+\eta/4$。取满足此条件的任意小 $0<\lambda<w_0-a$。逼近一枚达到 $E_*$ 的旧极大点，得真实候选 $x$ 满足
$$
       F_w(x)>\max_K F_w-\lambda\eta/8,\qquad E(x)>E_*-\eta/8.
$$
因 $d(x)=0$，可取有限 $N$ 使 $S_N(x)=\sum_{j\le N}e_j(x)>E_*-\eta/4$。在 $0\le j\le N$ 把权一律减去 $\lambda$，仍非减，极限权不变。新目标是 $F_w+\lambda S_N$。任一新极大点 $y$ 与 $x$ 比较，得 $S_N(y)\ge S_N(x)-\eta/8$，于是
$$
                   d(y)\le E(y)-S_N(y)<\eta .
$$
这证明稠密。用 Baire 类属定理交 $\eta=1/n$，所得权的每个极大点 $d=0$。在极大点紧集上，连续函数 $E-S_N$ 单调降至零，故一致收敛。固定 $N$ 时连续性和紧性把其上界传到近极值列，得到 (1)。反向由稠密逼近每个极大点也立即成立。

## 分盒磁荷

取一枚实际切线 $X$，允许固定正倍数。对固定立方内非负光滑源 $h$，以 $\mathcal P_j$ 表从整立方开始的二进细分，边长 $r_j=r_0 2^{-j}$，边界作不交分配。记 $h_P=h\mathbf1_P$，
$$
      R_j(h)=\sum_{P\in\mathcal P_j} Q_X(h_P),\qquad
      e_j=R_{j+1}-R_j,\qquad E=|h|-R_0,\qquad |h|=\int h .
$$
由 GHS 次可加性，$R_j$ 非减，且 $R_j\le |h|$。对每个固定源，$R_j\uparrow |h|$。确实设 $m_P=|h_P|>0$，$v=h_P/m_P$。由[斜率式 (2)](../slope.md)沿 $sv$ 积分两次，
$$
       0\le m_P-Q_X(h_P)\le m_P^2\sqrt{K_X(v,v)}
               =m_P\sqrt{K_X(h_P,h_P)} .
$$
有界截断窗用近对角可积和 $L^1$ 逼近传递，最后的二次型平方根一致趋零，因为 $h$ 固定有界且 $K_X(r)\le C r^{-2\beta}$，$\beta<3/4$。零质量胞直接略去。不需要对变化的 $h$ 预设一致性。

在 $|h|\le M$ 上应用 (1)。紧化时可同时把 $|h|,R_j$ 加作坐标，此时 $d=|h|-\lim_j R_j$。任意有界目标 $F$ 加上上述权的代价后，所有近极值列 $h_n$ 满足
$$
   \boxed{\quad \lim_{j\to\infty}\limsup_n
        \sum_{P\in\mathcal P_j}\big(|h_{n,P}|-Q_X(h_{n,P})\big)=0 .\quad}    \tag{2}
$$
记 $\Delta_j=w_j-w_{j-1}$，则在真实候选上精确地有
$$
     F_w=F-w_\infty |h|+w_0 R_0+\sum_{j\ge1}\Delta_j R_j.             \tag{3}
$$
若本来就有线性质量代价且只想加正的分盒磁荷奖励，可把 $R_0$ 也当作首个增量，使 $E=|h|$，再把固定的 $w_\infty |h|$ 加回 $F$。此时奖励系数总和至多 $b-a$。使用[变分目标](../polar/variation.md)时，$t,\delta>0$ 固定，取 $h=g/t$，有 $J_t(g)\le1-\delta t|h|$。若奖励系数总和小于 $\delta t/2$，可先限制 $|h|\le 4/(\delta t)$，外面目标严格低于零源。故截断不会约束近极值列的小扰动。对两个表同时取 (2)，可把两组非负增量相加后用同一权。

## 从分盒损失到三次能量

这一节附加活跃点条件。设每个 $h_n$ 在其源测度几乎处处满足 $DQ_X(h_n)\ge\zeta>0$，意思是沿任意 $0\le v\le h_n$ 有 $DQ_X(h_n)[v]\ge\zeta |v|$。由 GHS，任意这样的 $v$ 都有 $Q_X(v)\ge\zeta |v|$。记 $m_P=|h_{n,P}|$，$K_j=K_X(r_j)$。由[合并损失 (1)](../../20261211-scale-rigidity/capacity/loss.md)，
$$
 e_j(h_n)\ge c\zeta^3 K_j
     \sum_{P\in\mathcal P_j}
          \left(m_P^3-\sum_{P'\in\mathcal P_{j+1},\ P'\subset P}m_{P'}^3\right).
$$
确实逐个合并同一父胞的子胞，使用 $(s+t)^3-s^3-t^3=3st(s+t)$。原格合并式的磁荷除以格胞单位 $u$ 后二点因子为 $u^2 q$，对固定源、固定层按[切线传递](../../20261211-scale-rigidity/capacity/continuum.md)取极限即可。

写 $A_j=\sum_{P\in\mathcal P_j}m_P^3$。固定 $n$ 时 $A_j\to0$。由严格滑动幂 $\sum_{l=j}^s K_l\le C K_s$，故
$$
     \sum_{l\ge j}K_l A_l
       \le C\sum_{s\ge j} K_s(A_s-A_{s+1})
       \le C'\zeta^{-3}\big(|h_n|-R_j(h_n)\big).                   \tag{4}
$$
同一结论适用于只在子源 $\widetilde h_n\le h_n$ 上有活跃点下盖时的子源能量。因为每胞质量减磁荷随源非减，可直接用原源的 (2) 控制子源的 (4)。直径至多 $r_j$ 的三点能量由 (4) 左边的常数倍上盖。按直径所在层分组，三点所在同层格胞互为有界邻胞，每组三胞质量积用三枚质量立方的平均控制即可。

这给出积分意义的三次能量尾。它没有给出每个支撑点上一致的势尾，也不自动把 (3) 的线性质量项变为满足单站调和方程的代价。
