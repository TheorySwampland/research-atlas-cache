# 第一参数趋近单位圆的 Macdonald 能量估计

2026-12-12 UTC，端 `atlas-81`。将 [Whittaker 算子界](whittaker.md) 推广到一般第二参数。本稿用第一 Macdonald 差分算子在单位根处分辨行增量，正向与反向两次使用同一个消失条件。对角势任意接近单位圆仍保留平方根消失，给出薄层且角荷差无界时的原指标估计。

## 定理

记 $P_\lambda=P_\lambda(Z;v,t)$ 为首单项归一化的 Macdonald 多项式，稳定自配对 $1/b_\lambda$ 如 [两半径](pieri.md) (3)。取 $|t|=e^{-\beta}=T,\ 0<\beta\le1,\ |v|<1$。在 $b_\lambda^{1/2}P_\lambda$ 坐标上使用标准 $\ell^2$ 范数。以 $T_m(D)$ 表示幂和 $\mathfrak p_m$ 从次数 $D$ 到次数 $D+m$ 的乘法。存在绝对常数 $C$，使
\[
  \|T_m(D)\|_{2\to2}\le
       K_\beta^m\sqrt{|1-v^m|(D+m)},\qquad
  K_\beta=C\beta^{-C}\exp\{\pi^2/(2\beta)\}.                    \tag{1}
\]
对 $D\ge0,m\ge1$ 同时成立。投影到有限行仍成立。这里 $C$ 的精确数值未优化，$1/\beta$ 的系数用于下文。证明不需要求复权下的正定性。

## 正反方向的零点

先取 $l>D+m+1$ 个变量。记
\[
         a_{\mu\lambda}(v,t)=[P_\mu](\mathfrak p_m P_\lambda),\qquad
         s_j=\mu_j-\lambda_j .
\]
只有 $s_j\ge0,\ \sum s_j=m$ 才有贡献。使用 [两半径](pieri.md) (5) 的竖条公式。它的分母在 $|v|\le1,\ |t|<1$ 非零。为了在 $v$ 为单位根时仍有合法的 $P_\lambda$ 基，可从 $\prod_j e_{\lambda'_j}$ 逐列使用竖条。首项 $P_\lambda$ 的系数为一，因为取得占优序最大的形状必须每步从首行连续加格。其余形状均更小，所以有限次数内可按三角关系反解。这给出首项为一的解析基。

设 $\zeta$ 的阶为 $d\mid m$。由 [Borodin–Corwin, Definition 2.2.8 与 Proposition 2.2.9](https://arxiv.org/pdf/1111.4408#page=42)，第一差分算子
\[
     \sum_{i=1}^l\left(\prod_{j\ne i}\frac{tZ_i-Z_j}{Z_i-Z_j}\right)
                    f(Z_1,\ldots,vZ_i,\ldots,Z_l)
\]
在 $P_\lambda$ 上的特征值为 $\sum_i t^{l-i}v^{\lambda_i}$。当 $v=\zeta$ 时它与乘 $\mathfrak p_m$ 交换。因此若某个 $s_i$ 不是 $d$ 的倍数，$a_{\mu\lambda}(\zeta,t)=0$。先对一般 $t$ 比较特征值多项式，再按解析性延拓到全部 $|t|<1$。

若所有 $s_i$ 均为 $d$ 的倍数，但首个增加的行 $i>1$，则相邻间隙 $\lambda_{i-1}-\lambda_i$ 要减少至少 $d$。把 $\mathfrak p_m$ 按初等函数的乘积展开，每条合法竖条路径都要在这个间隙从 $h$ 到 $h-1$ 时穿过一个 $d\mid h$。这一步的相邻 Pieri 因子有 $1-v^h$，故也消失。汇总得
\[
       a_{\mu\lambda}(\zeta,t)=0\quad\text{若 }s_1=0.             \tag{2}
\]

对同一大矩形取补分拆 $\lambda^c=(M-\lambda_l,\ldots,M-\lambda_1)$，$\mu^c$ 类同。有限配对自值为 $d_{l,\lambda}=D_{l,\lambda}/b_\lambda$，$D_{l,\lambda}$ 见 [两半径](pieri.md) (3)。有
\[
 a_{\lambda^c\mu^c}
     =a_{\mu\lambda}\,\frac{d_{l,\mu}}{d_{l,\lambda}} .           \tag{3}
\]
事实上 $P_{\lambda^c}(Z)=(\prod Z_i)^M P_\lambda(Z^{-1})$，由有限配对的正交性和首项的占优序三角性可见，先在实参数验证再延拓。补分拆映射将占优序保序，且同次的占优序下项仍在同一矩形内。配对同时反演两组变量不变。把 $\mathfrak p_m$ 移到另一侧即得 (3)。反向增量始于原最后一个增加行的反射位置，必大于一，所以反向无条件适用 (2)。令 $l\to\infty$ 后 $D_{l,\mu},D_{l,\lambda}\to1$，故
\[
 |T_m(D)_{\mu\lambda}|=
       \lim_{l\to\infty}|a_{\mu\lambda}a_{\lambda^c\mu^c}|^{1/2}. \tag{4}
\]
以下对两方向分别作与 $l$ 无关的估计。反向补分拆的总次数可能非常大，估计只用相邻间隙以及原行位置。

## 有限距离的展开

采用 [两半径](pieri.md) (9)–(11) 的按距离截断法。为完整记录导数与支撑，给出加权形式。在活动行 $j$ 上，把先前不活动行的 $F(g,d)$ 相乘，$g=\lambda_{j-d}-\lambda_j\ge1$。首项只留至距离一，再用距离 $r$ 和 $r-1$ 的截断之差，$2\le r\le j-1$。首行用 $r=1$ 的常数项。若增加不合法，按直接前驱判定，整项给零。每个活动行指定 $r$ 后只读 $I_{j,r}=[\max(1,j-r),j]$ 上的状态和活动标记。用
\[
       U_d=\frac{(1+T^{d-1})(1+T^{d+1})}{(1-T^d)^2},
       \qquad A_\beta=\prod_{d\ge1} U_d .
\]
各 $F$ 至多 $U_d$。有
\[
 \log A_\beta\le
  2\sum_{d\ge1}\log\coth(d\beta/2)+\log2
   \le \pi^2/(2\beta)+\log2,                                    \tag{5}
\]
由望远镜比和递减函数积分得到。对 $r\ge2$，截断差多出
\[
 F(g,r)-1
     =\frac{-(v-t)(1-t)v^{g-1}t^{r-1}}
             {(1-v^g t^r)(1-v^{g-1} t^r)} .
\]
故活动行权可取 $A_\beta B_r$，$B_r=C\beta^{-C}e^{-\beta(r-1)/2}$。若在所读区间内全部行差至多 $G$，对 $v$ 求一阶导数的权可取 $(1+G) A_\beta B_r$。这是因为
$|\partial_v F(g,d)|\le C(1+g)\beta^{-C}T^{d-1}$，用上式求导即得，指数为零的幂的导数直接取零。对其它因子先乘各自的 $U_d$，不除以可能消失的因子。求和引起的常数只是 $\beta^{-1}$ 的固定幂，已纳入 $B_r$。

指定全部活动行的截断半径。按读区间相交关系分成连通分量，每个分量给一个字母，支撑为所读区间之并，次数为活动行数，数值权 $w_\gamma$ 为各活动行权之积。不相交的字母可交换，合并为同一个竖条内独立分量。由 [Whittaker](whittaker.md) (3) 的词类逆式，幂和可展开为有唯一极小字母的词类，所带数值乘子为极小字母次数。所有字母的支撑之并连通，包含所增加的全部行。

设 $L$ 是一个词类中所有读取区间的长度之和，按重复次数计。对任意给定行 $i$，所有覆盖它、总次数为 $m$ 的这类词的数值权，额外乘 $e^{c\beta L}$ 后求和，至多
\[
                         (C\beta^{-C} A_\beta)^m .               \tag{6}
\]
给出细节。取 $c=1/64$，在单行权中先加入 $e^{2c\beta |I|}$。对给定行，所有覆盖它的区间的单行权乘 $z e^{2c\beta|I|}$ 的和至多
\[
 z A_\beta\sum_{r\ge1}(r+1)B_r e^{4c\beta(r+1)} .
\]
可取 $z=\beta^{C_0}/(C_0 A_\beta)$ 使该式至多 $c\beta/4$。用 [两半径](pieri.md) (9) 的有根树估计，含指定行的连通分量加入 $e^{c\beta|I_\gamma|}$ 的和也至多 $c\beta/4$。再用该文 (10) 的逐点删除归纳，或直接对数值负权的独立集多项式使用同一归纳，得到指定极小字母 $\gamma$ 的词类总权至多
$z^{r_\gamma}w_\gamma e^{2c\beta L_\gamma}e^{c\beta|I_\gamma|}$。这里 $L_\gamma$ 指分量内各区间长度之和。确切地，把含唯一极小字母 $\gamma$ 的词去掉此字母，余词的每个极小字母必须与 $I_\gamma$ 相交。其正权级数是删去 $I_\gamma$ 后的负权独立集多项式除以原多项式，由极小字母子集消去得到。归纳在复圆盘内成立，故也控制在正 $z$ 的全级数。于是极小字母覆盖固定行的所有词有上述界，标记乘子至多 $m$。若固定行只被词的另一字母覆盖，任选极小字母的一行，它到固定行距离至多 $L$。保留 $e^{c\beta L}$ 并用另一个 $e^{c\beta L}$ 吸收这些距离的几何和，额外代价为 $O(1/\beta)$。这证明 (6)。

## 消失与能量的合并

置 $\delta=|1-v^m|$。把各方向的矩阵元按起始行 $i=\min\{j:s_j>0\}$ 分类，即使反向估计也用此**原行**标号。固定原输入或原输出之一，记这一个分拆的间隙为 $n_j$，$n_j=0$ 于 $j\ge l$。置
\[
       S_{i,L}=\sum_{\substack{j\ge1\\ |j-i|\le L+1}} n_j .
\]
正向词的读区间在原行上，反向词则反射回原行，均包含 $i$。全部用到的行差不超过 $S_{i,L}+m$。因为补分拆内部行差等于反射的原行差，且中间每一行总共只加至多 $m$ 格。当 $i>1$ 时，$S_{i,L}\ge1$，输入在第 $i-1$ 处有间隙，输出在最后一次增加的行与下一行之间有间隙。这里最后一次增加的行指原行号最大的那一行。固定一个端点，每个词类至多给出一个另一端点。

当 (2) 适用且 $\delta\le1/2$，取 $|v-\zeta|\le2\delta/m$ 的 $m$ 次单位根。在**完整矩阵元**上减去零值，再把这个差展开到每个词。由上面的一阶导数估计和至多 $m$ 个活动位，该词的差由其数值权乘
\[
          C\min\{1,\ \delta(1+m+S_{i,L})\}
\]
控制。无需每个词在 $\zeta$ 消失。$\delta>1/2$ 时用原词亦有同一界。

对 $i>1$，正反方向均成立。固定 $L$，把上式只对 $S_{i,L}>0$ 的 $i>1$ 求和，至多为
\[
         C(L+3)(m+2)\sqrt{\delta(D+m)} .                        \tag{7}
\]
确实 $\sum_{i>1} i S_{i,L}\le C(L+3)^2(D+m)$，因间隙 $n_j$ 被读至多 $2L+3$ 次且 $i\le(L+2)j$。按 [Whittaker](whittaker.md) (7) 后的填充界，即得 (7)。用 (6) 在每个 $i$ 处控制指定 $L$ 的权，再对 $L$ 求指数衰减的和，只损失 $\beta^{-1}$ 和 $m$ 的固定幂。因此两方向的绝对行和及列和在首行以外均至多 $(C\beta^{-C}A_\beta)^m\sqrt{\delta(D+m)}$。这里对反向矩阵只累加来自指定原始两个次数块的项，补矩形的宽度 $M$ 对整个块一致选择。

$i=1$ 时 (6) 直接给正向界 $(C\beta^{-C} A_\beta)^m$。反向因 (2) 始终成立，且所有 $S_{1,L}\le D+m$，另有因子 $C\delta(D+m)$。在 (4) 按 $i=1$ 与 $i>1$ 分组用 Cauchy–Schwarz，得到所需的行和及列和。对每个固定次数只有有限多个端点，可以先在 $l$ 上统一估计再取极限。由 Schur 检验及 (5) 得 (1)。

## 全指标上的角荷一致推论

沿用 [两半径](pieri.md) (3) 的精确配对，$t=x_1,u=x_2,z=x_3,v=y$，$T,U,R,V$ 为各自模长，$q=tuz/v$。假设 $T=e^{-\beta},\ 0<\beta\le1,\ 0<U<1,\ 1/2\le V<1,\ R\le1/4$。在 (1) 的坐标中，乘以幂和分拆 $\lambda=(m_1,\ldots,m_k)$，$m_i$ 非降，初始次数 $D=|\nu|$，有
\[
 \sum_\kappa |a_{\lambda,\nu}^{\kappa}|^2 |b_\nu/b_\kappa|
 \le\prod_{i=1}^k K_\beta^{2m_i}|1-v^{m_i}|
                         m_i(D+i).
\]
这里 $D+\sum_{j\le i}m_j\le m_i(D+i)$，有限秩投影只减小正范数。令
\[
 W=\sum_{m\ge1}K_\beta^{2m}|g_m(1-v^m)|,\qquad
 g_m=\frac{z^m(1-t^m)(1-u^m)(1-(tu/v)^m)}
             {(1-v^m)(1-q^m)}.
\]
计入幂和分拆的 $1/z_\lambda$ 和各 $k$ 的多项式定理，固定输入 $\nu$ 给出的和至多为
\[
 \sum_{k\ge0}\binom{D+k}{k}W^k=(1-W)^{-D-1}.
\]
有限自配对差因子 $D_{N,\kappa}$、$H_N$ 及平凡表示扣除只花依赖固定严格模长的常数，见该文 (4)。故 $W<1-U$ 保证全指标随秩有界，余下输入和由 $\sum_\nu (U/(1-W))^{|\nu|}$ 收敛。此论证先对独立的源次数逐项成立，在上述域绝对收敛，保持物理平衡关系。

由 $W\le16\sum_{m\ge1}(2K_\beta^2 R)^m$，可取
$R=(1-U)/(100K_\beta^2)$，令 $K_\beta\ge1$。对
\[
          \alpha=(a,b,z_0,d_0),\qquad
           b\ge a\ge z_0>0,\qquad d_0\ge0,
\]
按原窗口提取后令 $V\uparrow1$，没有秩一致趋近角边界的要求。得到
\[
 s_+(\alpha)\le \beta a-b\log U+
         z_0\left(\frac{\pi^2}\beta
                 +C(1+\log(1/\beta))+\log\frac1{1-U}\right).
\]
取 $U=e^{-z_0/b}$，$\beta=\min(1,\pi\sqrt{z_0/a})$，得绝对常数 $C'$ 使
\[
 \boxed{\quad s_+(a,b,z_0,d_0)\le
         2\pi\sqrt{a z_0}+C' z_0(1+\log(b/z_0)).\quad}            \tag{8}
\]
当 $\beta=1$ 时将额外的固定倍数 $z_0$ 并入误差。对 $d_0<0$ 可交换两角，三个电荷各加 $d_0$ 后重新排序。这里的上界在 $d_0$ 任意大时保持同一个误差，因而与 [两半径](pieri.md) 的固定荷比改进互补。可与 [角荷上界](spin.md) 及其它原窗口上界取最小。

若 $z_0\downarrow0$ 而 $a$ 固定、$b$ 为不超过 $1/z_0$ 的固定幂的增长量，$d_0$ 任意非负，上界为 $2\pi\sqrt{a z_0}+o(\sqrt{z_0})$。例如 $b\to\infty$ 且角荷差超过引力的角着装阈值时，[角平台](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/828d71544ae58b10d80b2173f877876fa168d886/research/n4-sym-index-dressed-entropy/work/spin-dressing-chiral-bound-30.md) 上最小正根 $s$ 满足
\[
       s(a+b+z_0+1/2-2s)^2=ab z_0,\qquad
       S=2\pi\sqrt{s(a+b+z_0+1/2-3s)} .
\]
此时 $s\sim a z_0/b$，故 (8) 的领先上界等于引力首项。这里没有证明同阶的系数下界，也没有由领先界推回任何固定点的等式。
