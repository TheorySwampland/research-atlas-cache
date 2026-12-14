# 单站总剪切的大值概率分辨孤立尺度与持续运动

## 1　原格定理

继续[共同因子稿](rootband.md)与[内圈稿](rootspread.md)，采用其中全部候选条件以及[逐样本稿 (3) 后的选择输入](onewall.md)。这里只测量原格真面上一个实随机变量的**无条件分布**。写
$$
  T(u)=e^{2u}\pi\{|Z|>e^u\},\qquad
  e_j=E_\pi B_{2^j}^2,\qquad \mu_j=E_\nu\log W_{2^j}.
$$
$Z$ 是[单站 (1)](solverange.md)的终值，$\nu$ 是同稿 (14) 的平方重权。$T$ 一致有界。下列结论均为纸面候选。

* 即使不对偏离的频率作任何假设，也有
$$
 \boxed{\quad {\rm C}\quad\Longleftrightarrow\quad
           \lim_{u\to\infty}\sqrt u\,T(u)=0 .\quad}                \tag{1}
$$
  右侧为 $o(1/(K^2\sqrt{\log K}))$ 的尾上盖，这一条件允许尾积分发散，反过来一般随机变量有有限二阶矩也未必满足这个逐点上盖。这里的等价使用了原格的方向信息。
* 对任何固定 $\delta>0$、$D<\infty$，所有充分大 $u$ 有
$$
 T(u)\ \ge\ \frac{c_{\delta,D}}{\sqrt u}
        \#\{j:|\mu_j-u|\le D\sqrt u,\ e_j\ge\delta\}
                                   -C e^{-c u}.                    \tag{2}
$$
  因此每次固定强度的偏离都会在对应对数振幅附近留下宽 $\asymp\sqrt j$ 的整段尾下盖。
* 进一步有
$$
 \boxed{\quad
 T(u)\to0
 \quad\Longleftrightarrow\quad
 \frac{1}{\sqrt m}\sum_{|j-m|\le\sqrt m}e_j\longrightarrow0 .
 \quad}                                                            \tag{3}
$$
  更精确地，沿任一给定 $u_l\to\infty$，左侧趋零当且仅当每个固定 $D>0$ 的 $|\mu_j-u_l|\le D\sqrt{u_l}$ 窗内能量之和为 $o(\sqrt{u_l})$。若全部实际切线都非固定（特别包括简单周期分支），则 $\liminf T>0$。这里没有从稀疏偏离推出这个更强结论。

## 2　先定全带

由[内圈 (7)](rootspread.md) 知 $\mu_j$ 上下线性增长，相邻差有界，隔开 $k$ 档的增量在 $[ck-C,Ck+C]$。对大 $u$ 取
$J=\lfloor a u\rfloor,\ N=\lceil b u\rceil,\ I=[J,N]\cap\mathbb Z$，$a$ 充分小、$b$ 充分大。可使任意固定 $D$ 的中心窗终究落在 $[2J,N/2]$。由[单站 (12)](solverange.md)，$j<J$ 部分的总上确界至多 $C2^{J/2}<e^u/4$，$j>N$ 的绝对和一阶矩至多 $Ce^{-\gamma' N}$。后一部分超过 $e^u/4$ 的概率乘 $e^{2u}$ 后仍指数小。因此[共同因子 (3)](rootband.md)给
$$
           \sqrt u\, T(u)\le C \sum_{j=J}^N e_j+C e^{-c u}.         \tag{4}
$$
C 时 $\sum_j e_j<\infty$，见[逐样本稿第 2 节](onewall.md)。这给 (1) 的正向。

## 3　反向不会因同一图样被计多次而失效

取 (2) 的指标集 $\mathcal J$。沿用共同因子稿的 $A_j,B_I,M,m_2$。每个 $j\in\mathcal J$ 由[该稿 (8)](rootband.md)满足
$$
   E_\pi[C_j^2 1_{a_\delta C_j\le |Z_I|\le b_\delta C_j}]
           \ge c_\delta .
$$
把 $Z_I$ 换为 $C_J B_I$，只需稍放宽常数并付指数小误差，因为在误差超过 $a_\delta C_j/2$ 的集合，$C_j^2$ 的积分由共同因子稿 (1) 控制。$C_j$ 又逐图样等于 $C_J A_j$ 乘 $1+O(e^{-cJ})$。并且由条件 Jensen 和[内圈 (7)](rootspread.md)，
$$
 E_\pi[M A_j^2(m_2+\log A_j-\mu_j)^2]
   \le E_\pi[C_J^2 A_j^2(L_J+\log A_j-\mu_j)^2]\le Cj .
$$
因此有只读 $\mathcal E$ 的事件
$$
 G_j=\{a'_\delta A_j\le |B_I|\le b'_\delta A_j,\
           |m_2+\log A_j-\mu_j|\le D_\delta\sqrt j\}
$$
使 $E_\pi[M A_j^2 1_{G_j}]\ge c'_\delta$。所有 $G_j$ 都在共同因子稿 (4) 的 $G$ 内，只需把该式的参数调为依赖 $\delta,D$ 的固定数。

在测度 $d\rho=M B_I^2 d\pi$ 下，每个 $G_j$ 的质量至少为 $c''_\delta$。对两指标，
$$
     \rho(G_i\cap G_j)\le C_\delta E_\pi[M A_i A_j]
         \le C'_\delta E_\pi[C_i C_j]\le C''_\delta e^{-c|i-j|}.
$$
最后一步用单站 (7)。于是 $\int(\sum_{j\in\mathcal J}1_{G_j})^2 d\rho\le C_\delta|\mathcal J|$。Cauchy 不等式给 $\rho(G)\ge c_\delta|\mathcal J|$，代回共同因子稿 (4)，再撤全带截断，得 (2)。若 C 失败，[逐样本稿第 2 节](onewall.md)给无穷多个 $e_j\ge\delta$。取 $u=\mu_j$ 即得 (1) 的逆向。

## 4　去掉远离中心窗的档

这里不能把 (4) 的全带直接缩到 $\sqrt u$ 宽。用 $w_i=W_{2^i}$ 在 $\nu$ 下的访问数。由[内圈 (8)](rootspread.md)，任意单位区间 $U$，从 $\log w_i\in U$ 的停时开始，$k$ 档后仍在 $U$ 的条件概率至多 $Ce^{-ck}$。故全程访问数二次矩有共同上界，先在首次访问停下即得一阶界，按有序两次访问求和得二阶界。

记 $m$ 为 $\mu_m\ge u$ 的首次指标。$\mu_m=u+O(1)$，$m\asymp u$。置 $l=m-\lfloor A\sqrt u\rfloor,\ h=m+\lfloor A\sqrt u\rfloor$。对任意固定 $B$，
$$
 \limsup_{u\to\infty}\nu\{\exists i\notin[l,h]:
                  |\log w_i-u|\le B\}\le C/A^2 .                  \tag{5}
$$
事实上由内圈 (7)，除概率 $O(A^{-2})$ 外，$\log w_l\le u-c'A\sqrt u$，$\log w_h\ge u+c'A\sqrt u$。若 $l$ 以前访问，按首次访问停时分解，用 (8) 到 $l$ 得回落这么多的概率指数小。$h$ 以后则从 $h$ 出发用 (8) 并将所有末档求和。与访问数的二次矩合用，在固定窗的外部指标上，预期访问数的上极限为 $O_B(1/A)$。

现在用 $\pi$。对外部指标中 $|\log w_i-u|\le B$ 的任一次访问，按[单站 (14)](solverange.md)换测度，乘 $e^{2u}$ 后的概率上极限至多 $C_B/A$。$\sup_i w_i>e^{u+B}$ 的相应上盖为 $Ce^{-2B}$，用首次过线和同一换测度。最后 $w_i<e^{u-B}$ 的全部项可用[单站稿第 3 节](solverange.md)的访问数估计。具体地，第 $k$ 档 $e^{u-k-1}\le w_i<e^{u-k}$ 的访问数超过 $e^{k/2}$ 的概率乘 $e^{2u}$ 后至多 $C e^{2k}\exp(-c e^{k/2})$。其余情形 $k\ge B$ 的 $|Q_i|$ 总和至多 $C e^{u-B/2}$，因为 $|Q_i|\le C w_i$。取 $B$ 为充分大整数即可。

因此对 $Z_{[l,h]}$ 用[共同因子 (3)](rootband.md)，有
$$
 \limsup T(u)\le C\limsup\frac1{\sqrt u}\sum_{i=l}^h e_i
             +C_B/A+o_{B\to\infty}(1)
$$
沿任意指定序列成立。先定 $B$，再增大固定的 $A$。这与 (2) 及 $e_i\le C$ 合用证明逐列断言。用 $\mu_j$ 的增量界，任意固定倍数的 $\sqrt m$ 窗可由有界多个单位倍数窗覆盖，得 (3)。

若所有切线都非固定，由[空间平方 (11)](squarefield.md)同一档的平方极限为非负核在该带的积分，对任一极限严格正，故 $\liminf e_j>0$。再用 (2) 得到最后的全阈值结论。

## 5　可用的缺口

这将[单站稿 (4)](solverange.md)的二次矩门槛推到一个不需要对大值概率积分的上盖。举例说，若能对这个**带符号的终值**证明 $T(u)=O(u^{-0.51})$，就足够排除最稀疏的偏离。仅用 $|Q_j|\le Cw_j$ 则连 (3) 左侧也得不到，下一页的[正振幅比较](rootpositive.md)给出同一原格内的原因。这里未得到所需的有号上盖。
