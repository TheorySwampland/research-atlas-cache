# 从带尾折叠命中到全尺度平方泡界

固定三维最近邻临界零场自由态。沿用[非高斯子列稿 §2–6][paper] 的 $Q_r=[-r,r]^3\cap\mathbb Z^3$、$q(r)=G(re_1)$、$\chi_r=\sum_{Q_r}G$、$B_r=\sum_{Q_r}G^2$、$J_r=r^3q(r)^2$ 与附面集 $A$。$a_r^+$ 表示把盒边界全钉正时的中心磁化。

**结论。** 由[接线单臂](../core/wired.md)、[正障碍](../core/barrier.md)、[多壳预算](../scale/shell.md)、[内点 Harnack](../harnack/local.md)及其合成的[带尾命中 (7)](../core/hit.md)，存在 $C<\infty$ 和 $\eta>0$，使任意整数 $1\le r\le R$ 都满足
$$
 \boxed{\quad B_R\le C J_R,\qquad
         \frac{B_r}{B_R}+\frac{J_r}{J_R}\le C(r/R)^\eta .\quad}       \tag{1}
$$
特别地，$\chi_r/\chi_R\le C(r/R)^{(3+\eta)/2}$，且 $q(R)/q(r)\ge c(r/R)^{(3-\eta)/2}$。本页给出将 §5 中的细点末项换成整盒末项的证明。只在最小盒半径使用单臂输入。单臂常数可依赖选取轮次，带尾命中的指数须与轮次无关。

## 选取一段有下盖的过去

由[全尺度比较][scale]，
$$
 B_{2^j}-B_{2^{j-1}}\asymp J_{2^j}\quad (j\ge1),\qquad
 J_{2^{j+1}}\asymp J_{2^j},\qquad B_1\asymp J_1.                      \tag{2}
$$
反设 $B_R/J_R$ 无上界，取二幂 $R$ 仍如此。固定 $0<\delta<1/4$，称 $m\ge0$ 为记录，若 $2^{-\delta m}B_{2^m}$ 不小于先前全部值。该记录 $r=2^m$ 满足
$$
 B_r\le C\delta^{-1}J_r,\qquad B_{2^j}\le 2^{-\delta(m-j)} B_r
                   \quad(0\le j\le m).
$$
首式从上一次二幂与 (2) 得出。于是记录都满足 $a_r^+\le K_\delta\sqrt{q(r)}$。详细地，令 $T_s=\sum_{u\le s}u B_u/J_u$，只在二幂上求和。[接线单臂 (1)](../core/wired.md)使用的分母 $\chi_u^2/u^3\asymp J_u$，调整常数后给 $a^+_{\lceil C T_s\rceil}\lesssim\sqrt{q(s)}$。由 $q(s)/q(u)\lesssim u/s$ 有 $u/J_u\lesssim s/J_s$。对 $s=2^{-\ell}r\ge1$，
$$
 T_s\lesssim (s/J_s)\sum_{u\le s} B_u
        \lesssim \delta^{-1} (r/J_r)2^{-\delta\ell} B_r
        \lesssim \delta^{-2}2^{-\delta\ell}r .
$$
按 $\delta$ 固定充分大的 $\ell$，得 $\lceil C T_s\rceil\le r$，用单臂单调性与固定倍率比较。$m<\ell$ 的有限批半径可增大 $K_\delta$。

固定本轮 $\delta$，记录后的无记录区间 $(m,m+L]$ 长度 $L$ 无界。否则由 (2) 和记录处的上界可得所有二幂上的一致上界。若记录只有有限个，可在最后一个之后任取长度。选 $n$ 使
$$
    2^{-2\delta(j-m)}J_{2^j} \qquad (m\le j\le m+L)
$$
在 $j=n$ 取最小值。右端点的值至多为 $C 2^{-\delta L}B_r$，而任何固定长度的起始段上均有依赖长度和 $\delta$ 的正倍数 $B_r$ 作下界。故可使 $n-m$ 任意大。取 $R=2^n$，就有
$$
       \frac{J_R}{J_s}\le(R/s)^{2\delta}
                 \qquad(r\le s\le R,\ s\text{ 为二幂}).             \tag{3}
$$
$J_R$ 的绝对大小不受限制。

## 整盒承接稀薄尾部

固定紧集 $K_0\subset H=\{x_1>0\}$。设其中各点深度介于 $a,b$，$0<a<b$。在稍宽深度区间 $[a/2,2b]$ 上，取[单站壳尾][annulus]与[带尾命中 (7)](../core/hit.md)共同适用的二幂间隔 $D$、$\alpha,c>0$。它们只依赖深度区间和固定壳形。预先令 $D$ 足够大，使距 $RK_0$ 的欧氏距离不超过 $4R/D$ 的点都在这段放大后的深度区间内。令 $s_i=RD^{-i}$，$N$ 是满足 $s_N\ge L_\delta r$ 的最大整数，$L_\delta$ 取足以应用带尾命中、并使 $s_N$ 大于单站壳尾的固定最小半径。也令 $L_\delta\ge 16$。此处及下文带 $\delta$ 的常数也可依赖 $K_0$，所有不带 $\delta$ 的常数均与本轮选取无关。固定 $\delta$ 后 $N$ 可任意大且
$$
                     R/r < L_\delta D^{N+1}.                        \tag{4}
$$

对 $S=A\cap R K_0$ 取 [§5][capacity] 的平衡荷 $e$，其总量为 $\operatorname{cap}_G(S)$，且 $Ge\le C$ 于全格。记 $Y_i(A,x)$ 为除以 $\chi_{s_i}$ 的光滑壳计数，$\widetilde Y_i$ 为 §5 同样的加宽计数，故
$$
 |o-x|_\infty\le r \ \Longrightarrow\
    Y_j(A,o)\le\widetilde Y_j(A,x) \quad(1\le j\le N).               \tag{5}
$$
这里可用欧氏径的原光滑壳，因 $\sqrt3 r\le s_N/4$。对于 $1\le h<N$，将支撑点分为三类。

* 若 $\sum_{j\le h}\widetilde Y_j(A,x)\ge\alpha h$，以该和除以 $\alpha h$ 乘 $e(x)$。交换求和，利用壳不重叠、权至多 $C G(x,w)/J_{s_j}$ 与 $Ge\le C$，得到本类总荷至多 $C|A\cap V_R|/(h\min_{j\le h}J_{s_j})$。$V_R$ 是覆盖所有壳的确定区域，体积 $O(R^3)$，距面 $\asymp R$。
* 若不在首类，取 $i=\min\{j>h:\widetilde Y_j(A,x)\ge\alpha\}$。当该最小值存在时，乘 $\widetilde Y_i(A,x)/\alpha$。这壳的每个贡献站 $w$ 均满足 $\sum_{j<i}Y_j(A,w)<\alpha(i-1)$，由 [§5 壳嵌套式][capacity]。同样交换求和，得到本类在该 $i$ 的总荷至多 $C/J_{s_i}$ 乘 $V_R$ 中如此稀薄的附面站数。
* 余下的支撑点满足 $\sum_{j\le N}\widetilde Y_j(A,x)<\alpha N$。在 $R K_0\cap\mathbb Z^3$ 以固定次序贪心取极大点集，任意两个中心的最大范数距离严格大于 $r$。所取中心 $o$ 的 $Q_r(o)$ 并集覆盖全部候选站。半径 $\lfloor r/2\rfloor$ 的小盒互不交，故中心数至多为 $C(R/r)^3$。每个中心都在原深度区间内，且 $d(o,\Pi)\ge aR$。由 $R\ge D^N L_\delta r$ 可令最后一项所需完整缓冲与其镜像分离，必要时只增大 $L_\delta$。每盒总荷至多 $C/q(r)$，由 $Ge(o)\le C$ 和盒内 $G(o,x)\ge c q(r)$。盒中如有此类荷，必有 $A\cap Q_r(o)\ne\varnothing$，且由 (5) 有 $\sum_{j\le N}Y_j(A,o)<\alpha N$。这两个条件**联合**出现的概率至多 $C_\delta e^{-cN}q(R)/q(r)$，正是[带尾命中 (7)](../core/hit.md)。

前两类用 $\Pr(w\in A)\lesssim q(R)$ 和单站条件壳尾，最后一类用整盒估计。取期望，乘 $q(R)$，由 (3) 得
$$
 \begin{aligned}
 q(R) E\operatorname{cap}_G(S)
 &\le C\left(\frac{D^{2\delta h}}{h}
      +\sum_{i=h+1}^N D^{2\delta i}e^{-c(i-1)}\right)
      + C_\delta\frac{J_R}{J_r}e^{-cN} \\
 &\le C\left(\frac{D^{2\delta h}}{h}
      +\sum_{i=h+1}^N D^{2\delta i}e^{-c(i-1)}\right)
      + C'_\delta D^{2\delta N} e^{-cN}.                            \tag{6}
 \end{aligned}
$$
末项的比例正是 $(R/r)^3 q(R)^2/q(r)^2$，第二步用了 (4)。只知道整盒命中概率而没有同时的壳尾，会在 $J_R\asymp J_r$ 时失去这一步的消失性。

## 同一列上的能量矛盾

用 $K_p=[1/p,p]\times[-p,p]^2$ 穷竭 $H$。第 $p$ 轮对 $K_p$ 固定 $D,\alpha,c$ 后，取 $\delta_p<1/p$ 小到 $2\delta_p\log D<c/2$，并使 (6) 前两项之和小于 $1/p$，例如先置 $h=\lfloor\delta_p^{-1/2}\rfloor$ 再缩小 $\delta_p$。接着固定 $K_{\delta_p},L_{\delta_p},C'_{\delta_p}$，在无记录区间内选 $r_p,R_p$ 使 $N>h$、$R_p/r_p\ge p$，末项也小于 $1/p$，且 $R_p$ 严格递增。由容量单调性，对每个固定紧集 $K_0\subset H$ 同时有
$$
                 q(R_p) E\operatorname{cap}_G(A\cap R_p K_0)\to0.  \tag{7}
$$

[§6 逆协方差能量][energy]用到的另一个输入，是在固定 $|k|\ge1$ 后对 $\chi_{R_p/|k|}/\chi_{R_p}$ 作下估。因 $R_p/r_p\to\infty$，由 (3) 和固定倍率比较，对每个固定 $k$ 最终都有
$$
       \chi_{R_p/|k|}/\chi_{R_p}\ge c |k|^{-3/2-\delta_p}.
$$
常数与 $k,p$ 无关。这已给出该节所需的高频下界，毋须对 $1\le s<r_p$ 作 (3) 式的估计。其余谱紧性、截断和原格校正界只用[全尺度比较][scale]。沿子列取频谱极限 $s(k)$，有 $c|k|^{-3/2}\le s(k)\le C|k|^{-1-\eta_0}$ 于 $|k|\ge1$ 的开卦限，$\eta_0>0$。由 (7) 与该节的奇延拓恒等式、删点变分，逆协方差形式 $\mathcal E$ 对每个实 $\ell\in C_c^\infty(H)$ 必满足 $\mathcal E(\ell_-)\le\mathcal E(\ell_+)$。但固定非零横频坐标后，$1/s$ 关于法向频率的平方是完全 Bernstein 函数，以上界限使它无界、次线性，故积分部分非零。对非负非零法向窗与其反射，该部分的交叉项严格为负，常数和局部二阶项为零。乘任意非零实光滑紧支横窗即得 $\mathcal E(\ell_-)>\mathcal E(\ell_+)$，与前式矛盾。具体的谱积分与稠密化均按 [§6][energy]，其中用 (7) 代替原容量引理。

所以 $B_R/J_R$ 一致有界。由 (2) 得 $B_{R/2}\le(1-c)B_R$ 于二幂 $R\ge2$。迭代并用 $B_R\asymp J_R$ 和固定倍率比较，证明 (1)。

## 直接推论

* [接线单臂](../core/wired.md) 中 $T_R\lesssim R$，故无限自由臂和正边界臂均在全尺度与 $\sqrt{q(R)}$ 可比。[带尾命中 (3)、(5)](../core/hit.md) 可在任意盒半径使用同一个常数。
* [分离概率](power-fusion.md) 和[奇源投影](odd-projection.md) 中的好尺度数现在可取全部二幂。因此每个 $[r,R]$ 的指数因子均可用固定幂 $C(r/R)^\gamma$ 上盖。
* [非高斯子列稿 §7–8][paper] 的四阶缺口所用泡比在所有半径有界。因此任意方差归一的收敛子列都继承非高斯性。以上结果尚未比较两个不同子列的场律。

[paper]: ../../20261211-critical-magnetic-path/ATTEMPT.md
[scale]: ../../20261211-critical-magnetic-path/paper/scale.tex
[annulus]: ../../20261211-critical-magnetic-path/paper/annulus.tex
[capacity]: ../../20261211-critical-magnetic-path/paper/capacity.tex
[energy]: ../../20261211-critical-magnetic-path/paper/energy.tex
