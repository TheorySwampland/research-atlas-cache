# 小荷累计上界的相位与轮廓改进

2026-12-12 UTC，端 `atlas-81`。这里直接估计完整原系数。记 $j(a)=2(a_1+a_2+a_3)+3a_4$，定义
\[
 C_+(h)=\limsup_{N\to\infty}N^{-2}\log
 \left(1+\sum_{a\in C\cap\mathbb Z^4,\ j(a)\le hN^2}|c_N(a)|\right),
 \qquad C=\{a:a_i,a_i+a_4\ge0,\ i\le3\}.
\]
证明
\[
 \boxed{\quad
 \limsup_{h\downarrow0}\frac{C_+(h)}{h^{5/4}}
 \le\frac45\left(\frac{\pi^4}{5760}\right)^{1/4}.
 \quad}                                                        \tag{1}
\]
[第一单元的原估计](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/7e217b75d228674f55c8ca08fc08243a9a9679dd/research/n4-sym-index-dressed-entropy/work/cumulative-fredholm-upper-41.md) 在 $h=6a$ 时给 $6\pi a^{5/4}/30^{1/4}$。本稿改进常数，保持全整数秩和全部四个物理系数。思想是以电势近共振的频率来改变两个辅助特征值圈的半径。该改变能单独压制协方差产生的最坏正实部。

## 固定高度的精确还原

用 [秩展开](shell.md) 的 (3)–(4) 与记号。在 $j$ 分级，$G_N^{(m)}$ 起于至少 $2m(N+m)$。直接从双行列式用 Cauchy 恒等式提取
\[
 \det(V/U)^{N+m}\prod_{i,j}(1-v_j/z_i)^{-2}
\]
与两个 Vandermonde 概率测度，这里行列式比为 $\prod v_i/z_i$，圆的模长因子计入此比。整体转动全部 $v_i$，只有 $\gamma_k\sum_i z_i^k\sum_j v_j^{-k}/k$ 可以贡献负的中心次数 $-k$，它的物理高度至少 $2k$。这就给出起始次数。因此只有 $m/N\le h/2$ 需要估计。$I_\infty^{SU}$ 在任何严格模长的 Wiener 范数有限，卷积时其高度 $hN^2$ 前缀的绝对系数和为 $\exp(o(N^2))$。确实在任意 $\tau>0$ 的物理分级半径上先估出上率 $\tau h$，再令 $\tau\downarrow0$。$j$ 有界的锥内格点数只有多项式量级。故只需对每个 $m$ 的全部前缀系数分别取 Cauchy 上界，最后取最坏项即可，不需固定模长上的无穷 Fredholm 求和。

令
\[
 |x_i|=e^{-2\tau},\quad |p|=|q|=e^{-3\tau},\quad
 0<\kappa<2,\quad 0<A<3,\qquad C_*=\frac{\pi^4}{192}.
\]
以下要证在取 $N\to\infty$、再 $\tau\downarrow0$ 时，$G_N^{(m)}$ 的模长具有上界
\[
 \begin{split}
 \log |G_N^{(m)}|
 &\le -\kappa\tau mN+
   \max\left\{0,\frac{m^2}{\tau^3}(C_*+o(1))-A\tau mN\right\}
 +o(\tau)mN + o_\tau(N^2).
 \end{split}                                                     \tag{2}
\]
具体地，最后一项可对固定的辅助参数取秩极限消去。其余小量以 $\tau\downarrow0$ 理解。下文按任意趋零的 $\tau$ 和任意四相位序列取子列证明，一切 Cauchy 估计使用的均是**规范积分后的原指标展开项**。局部选择的轮廓只用于估计一次积分值，不在物理系数积分中对参数作非全纯换元。

## 近共振的频率

先固定趋零序列，抽出使 $x_i$ 各自趋于 $\omega_i$ 且 $p\to e^{i\varphi}$ 的子列。记
\[
 \mathcal R=\{k\ge1: \omega_i^k=1\ \text{对三个 }i\text{ 均成立}\}.
\]
它或为空或为某个正整数的全部正倍数。非共振的每一固定 $k$ 都有 $\tau^3\gamma_k\to0$。在共振频率上再抽子列，设 $x_i=e^{-2\tau}\omega_i e^{2i\tau\lambda_i(\tau)}$，选趋零的小相位，令 $\lambda_i(\tau)$ 在扩充实数中有极限 $\lambda_i$。有
\[
 \lim_{\tau\downarrow0}\tau^3\gamma_k=
 \frac{1-\cos(k\varphi)}{4k^3}\prod_{i=1}^3 (1-i\lambda_i)^{-1}
 \qquad(k\in\mathcal R).
\]
某一 $\lambda_i$ 无穷大时乘积解作零。写 $\theta_i=\arctan\lambda_i$，乘积实部为 $\cos(\sum_i\theta_i)\prod_i\cos\theta_i$。在余弦和为负时，对 $\log\cos$ 用凹性得此实部不小于 $\cos(3\theta)\cos^3\theta$，其中 $\theta=(\sum\theta_i)/3$。后者为 $4u^3-3u^2$，$u=\cos^2\theta$，故下界为 $-1/4$。

对辅助角 $\theta=(\theta_j)_{1\le j\le2m}$，沿用 $d_j=1$ 对应 $z$、$d_j=-1$ 对应 $v$，令
\[
 D_k=\frac1m\sum_j d_j e^{ik\theta_j},\qquad |D_k|\le2.
\]
第 $k$ 个模式在尺度 $m^2/\tau^3$ 的极限实部至多为
\[
 w_k |D_k|^2,\qquad
 w_k=\frac{1-\cos(k\varphi)}{16k^4}\,\mathbf1_{\mathcal R}(k).
\]
并有 $4\sum w_k\le C_*$。实际上
$\sum_{k\ge1}(1-\cos(k\varphi))/k^4=\varphi^2(2\pi-\varphi)^2/48$
在 $[0,2\pi]$ 上成立，由二次 Bernoulli 多项式的余弦级数积分两次得到。

## 同时变形两个辅助圈

对固定 $K$，集合 $J=\mathcal R\cap[1,K]$。记 $r=\max_{k\in J}|D_k|$，空集取零。给定 $\varepsilon>0$，可取光滑实函数 $b_\theta(s)$，满足
\[
 |b_\theta|\le A/2,\qquad
 \frac1m\sum_j d_j b_\theta(\theta_j)\ge (A/2)r-\varepsilon .       \tag{3}
\]
若 $J$ 为空，取零。否则在有限个 $(A/2)\cos(ks-\xi)$ 中选，$k\in J$，$\xi$ 取足够密的固定网格。各函数与带符号测度的积分称为分数。以 $\exp(M\cdot\text{分数})$ 归一化后作凸组合，与最大分数之差至多为候选数对数除以 $M$。取充分大的固定 $M$ 即得 (3)。此构造对 $s$ 的导数一致有界，关于任一 $\theta_j$ 的系数导数为 $O_{K,\varepsilon}(1/m)$。

用实参数 $0\le u\le1$ 作变形
\[
 y_j=\exp\big(i\theta_j+\tau[u b_\theta(\theta_j)-
                                      \kappa\mathbf1_{d_j=-1}]\big).       \tag{4}
\]
起点合法。任何同种比值的对数模长差至多 $A\tau<3\tau$，不会触及同种极点。异种极点只在比值等于 $1$ 或纯电单项式及其倒数处。在角差为零处两者的高度差恰为 $\kappa\tau$，不会相等。其余异种极点如可能被碰到，只涉及 $\sum_i a_i\le(A+\kappa)/2$ 的 $x^a$ 或其倒数。对这些有限单项式，相应角差趋于 $\arg\omega^a$ 或其相反数。每个候选谐波在该极限平移下不变。故在这些角差邻域，$b_\theta$ 之差可统一取小于 $(2-\kappa)/2$，从而无极点。对空集的零变形同样成立。这些分离还给所有可能的有限低次分母一个 $c\tau$ 下界，离开角差邻域时可用正常数下界。由 (4) 的导数界和行列式逐行估计，变形的对数微分 Jacobian 代价至多 $O_{K,\varepsilon}(m)$。完整被积形式在同伦上全纯，Stokes 定理保证值不变。由 (3)，秩幂的实对数至多为
\[
 -\tau mN(\kappa+(A/2)r-\varepsilon).
\]

## 余项一致性

不能直接在变形圈上使用 (3) 式 Fredholm 指数中的全部 Fourier 级数。改用 [秩展开](shell.md) (4) 的乘积，将 $j(\nu)\le 6$ 的非零单项式及 Cauchy 因子先分离。这些有限个因子用上面的分母下界及分子上界，代价 $O(m^2(1+|\log\tau|))$。同种碰撞的零点只会降低模长。将 $B^{2m}$ 另按固定 $\tau$ 的 $O_\tau(m)$ 计入。余下部分的协方差为
\[
 \gamma_k^{>}=\sum_{j(\nu)>6} c(\nu)X^{k\nu}.
\]
因 $A+\kappa<5$，此时全部余下比值可绝对展开。由每个高度的绝对重数为 $O((j+1)^2)$，
\[
 \frac{\tau^3}k|\gamma_k^{>}|\exp((A+\kappa)k\tau)\le C/k^4 .
\]
可直接分 $k\tau\le1$ 及 $k\tau>1$ 求几何级数。固定 $k$ 时所删有限项不影响 $\tau^3\gamma_k$ 的极限，(4) 中的模长修正对归一化幂和为 $O_k(\tau)$。加回双和的对角线花费 $O_\tau(m)$。因此对任意给定误差 $\varepsilon>0$，先选充分大的 $K$，在上述子列上当 $\tau$ 足够小时，除秩幂和 $o_\tau(N^2)$ 之外的对数上界为
\[
 \frac{m^2}{\tau^3}\left(\frac{C_*}{4}r^2+\varepsilon\right).
\]
界对任意 $m$ 及任意角配置统一。固定 $\tau$ 下还可对极限相位取一个小邻域使用相同轮廓，或直接选使已积分 $G_N^{(m)}$ 最大的一列相位。对后一做法，每个固定 $\tau$ 先沿秩子列取相位极限和 $m/N$ 极限，再按 $\tau$ 抽子列。对有限频率的极限系数按顺序取极限，分离裕量和尾界在相应邻域统一。这样没有把两个极限交换。

关于 $r$ 的二次上界在 $[0,2]$ 的最大值取于端点。严格说误差可取 $\varepsilon(m^2/\tau^3+\tau mN)$，取完固定辅助参数的极限后令 $\varepsilon\downarrow0$，这给出 (2) 在下述尺度上的含义。

## 优化

对每个固定 $h$，先选最坏前缀系数和一个最坏 $m$，再抽秩子列使 $m/(hN)\to\mu\in[0,1/2]$。此选择与估计该单项所用的半径无关。对任何 $h\downarrow0$ 的序列再取使 $\mu$ 收敛的子列，仍用 $\mu$ 表示极限。取 $\tau=b h^{1/4}$，系数提取代价至多 $\tau h N^2$。先后取秩、$h$ 的极限，放开误差，令 $\kappa\uparrow2,\ A\uparrow3$。所得上界对任意固定 $b>0$ 均成立，故
\[
 \limsup_{h\downarrow0}\frac{C_+(h)}{h^{5/4}}
 \le\sup_{0\le\mu\le1/2}\inf_{b>0}
  \max\{(1-2\mu)b,\ (1-5\mu)b+C_*\mu^2/b^3\}.
\]
当 $\mu>0$ 直接取 $b=(C_*\mu/3)^{1/4}$ 两式相等。$\mu=0$ 时令 $b$ 趋零。函数 $(1-2\mu)\mu^{1/4}$ 在 $\mu=1/10$ 取最大，得到 (1)。作为比较，省去轮廓变形、仅计算协方差实部和逐项选半径，会得到 $4C_*^{1/4}/5^{5/4}$，大于 (1)。

固定 $\alpha$ 的窗口正好落在 $j/N^2\le j(\alpha)+9\epsilon$ 的前缀内。因此 (1) 也约束局部上率。对任意固定内部射线，几何熵的起始幂为 $h^{3/2}$，故即使在此改进下仍没有严格分离或匹配下界。
