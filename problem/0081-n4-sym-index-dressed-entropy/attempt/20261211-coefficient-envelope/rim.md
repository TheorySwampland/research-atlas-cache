# 秩生成函数的分拆边界公式

2026-12-12 UTC，端 `atlas-81`。这里把 [Huang 的单和秩变换](https://arxiv.org/pdf/2610.18452#page=16) 和 Macdonald 配对接起来。在两个电势 $t,u$ 上同时分离秩极点，不需要在物理同阶缩放下逐个截断原单和。给出三项结果。

* 完整的带符号指标由一个分拆和给出。每项的秩生成函数是分拆外缘上各 $1-\zeta t^i u^j$ 的倒数之积，权由一次稳定 Macdonald 对角系数决定。
* 在 $p^P q^Q$ 横截面，$w=x_3=pq/(tu)$，除两条坐标轴以外的极点只需 $ij\le P+Q$，在一般 $t,u$ 处均为简单极点。此处 $P,Q$ 可任意大。混合极点的系数只读取包含 $i\times j$ 矩形而不含右下角下一格的分拆。
* 对 [物理分级的秩展开](shell.md) 中每个仅含一或两个电权的秩单项式，合并所有 Fredholm 阶以后，所乘秩多项式为常数。相应极点确实存在，下面还给出它在 $q=0$ 时的首项。

这里没有声称全部极点都在这个二维集合中。第三个电权与角权的秩幂在相应横截面的秩充分大后不可见。分拆系数在相反模长的两个参数下还含强相消，指数规模须另估。

[第一单元的 Ward 迹](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/33376a4b3bda68de4b436852ad561b9177514cca/research/n4-sym-index-dressed-entropy/work/ward-gaussian.md) 已在一般活动变量下给出了同一格子乘积的修正 Macdonald 谱表达。修正基在幂和上的对角换元与本文的代入算子交换。将该稿两个格子参数取 $u,t$，代入活动取 $-g_m$，其对角迹正是下文的 $\sum a_\lambda E_\lambda$。这里给出由 Huang 变换出发的另一证明，并做物理平衡的全部系数还原、秩主部识别及 [两组积分](pair.md) 的衔接。不把格子谱本身列作本次独有的结果。

## 记号

先不施加 $pq=tuw$。以 $Z_N$ 表示原题去掉平凡表示扣除后的 $U(N)$ 指标，即保留 $\mathfrak p_k\mathfrak p_{-k}$ 而非减一，并规定 $Z_0=1$。用
\[
 \mathcal Z(\zeta)=\sum_{N\ge0}\zeta^N Z_N(t,u,w;p,q),\qquad
 Z_\infty=\prod_{m\ge1}
       \frac{(1-p^m)(1-q^m)}{(1-t^m)(1-u^m)(1-w^m)}
\]
表示秩生成函数和稳定级数。原 $SU(N)$ 指标为 $Z_N\operatorname{PE}[-f]$，秩比 $Z_N/Z_\infty$ 与 [秩展开](shell.md) 完全一致。最后做物理系数提取须恢复该乘子。

写
\[
 g_m=1-\frac{(1-p^m)(1-q^m)}{1-w^m},\qquad
 c=\prod_{m\ge1}(1-g_m).
\]
在稳定对称函数上令 $\mathcal A_g$ 为 $\mathfrak p_m\mapsto g_m\mathfrak p_m$ 的代数同态。取首一 Macdonald 基 $P_\lambda(\,\cdot\,;u,t^{-1})$，令
\[
        a_\lambda=[P_\lambda]\mathcal A_g P_\lambda .           \tag{1}
\]
这是代数对角项，不取复共轭。按次数完成时 $\sum_\lambda a_\lambda=c^{-1}$，因为在幂和分拆基上可直接求迹。记
\[
 \begin{split}
 E_\lambda(\zeta)&=\prod_{(i,j)\in\lambda}
           \frac{1-\zeta t^{i-1}u^{j-1}}{1-\zeta t^i u^j},\\
 {\cal B}_\lambda&=
 \{(i,j)\in\mathbb Z_{\ge0}^2:
      (i=0\ \text{或}\ j=0\ \text{或}\ (i,j)\in\lambda),
                   \quad(i+1,j+1)\notin\lambda\}.
 \end{split}                                                    \tag{2}
\]
分拆从第一行第一列编号。$\mathcal B_\lambda$ 是从竖轴无穷远沿分拆边界走到横轴无穷远的格点集，步子向下或向右。空分拆给两条坐标轴的并。用 $h_N[\mathcal B_\lambda]$ 表示字母表 $\{t^i u^j:(i,j)\in\mathcal B_\lambda\}$ 上的完全对称函数。

## 变换

有
\[
 \boxed{\begin{split}
 \mathcal Z(\zeta)
   &= \frac{c}{(\zeta;t)_\infty(\zeta u;u)_\infty}
                      \sum_\lambda a_\lambda E_\lambda(\zeta)\\
   &= c\sum_\lambda a_\lambda
              \prod_{(i,j)\in\mathcal B_\lambda}
                         (1-\zeta t^i u^j)^{-1},\\
 Z_N&=c\sum_\lambda a_\lambda h_N[\mathcal B_\lambda].
 \end{split}}                                                   \tag{3}
\]
$(z;t)_\infty=\prod_{i\ge0}(1-zt^i)$。这些等式按 $p,q,w$ 的每一固定多次数成立，每次只有有限个分拆。此时对一般 $0<|t|,|u|<1$ 把 $\zeta$ 看作亚纯变量，先在 $\zeta=0$ 展开即可。各系数中的可去参数奇点按整和延拓。特别地，$\mathcal A_g$ 中若仅有 $g_m=p^m$，则 $a_\lambda=p^{|\lambda|}$，得到 $q=w=0$ 的无混合符号的边界权。在 $0<p<1$ 时 $(p;p)_\infty p^{|\lambda|}$ 是分拆上的概率权。

### 证明

先用 $t$ 为 Hall–Littlewood 参数。记
\[
 b_m=1-\frac{(1-u^m)(1-w^m)}{(1-p^m)(1-q^m)},\quad
 B=\prod_{m\ge1}(1-b_m)^{-1}=\frac{c}{(u;u)_\infty}.
\]
原字母 $f_m=t^m+(1-t^m)b_m$。令 $d_\mu$ 为代入 $\mathfrak p_m\mapsto b_m\mathfrak p_m$ 在 Hall–Littlewood 基 $P_\mu(\,\cdot\,;0,t)$ 的对角项。由 [Huang, §2.3–2.7，尤其 (2.24)–(2.32)、(2.58)–(2.60)](https://arxiv.org/pdf/2610.18452#page=9)，
\[
 \begin{split}
 Z_N&=\sum_{\ell(\mu)\le N}
                         \frac{d_\mu}{(t;t)_{N-\ell(\mu)}},\\
 J(\zeta)&=(\zeta;t)_\infty\mathcal Z(\zeta)
                     =\sum_\mu \zeta^{\ell(\mu)}d_\mu,\\
 J(t^{-k})&=B\, (t^{-1};t^{-1})_k\,
                            Z_k(t^{-1},p,q;u,w),\qquad k\ge0 .
 \end{split}                                                    \tag{4}
\]
说明三式的归一化。第一式是有限 Hall–Littlewood 自配对与稳定自配对之比，再乘纯 $t$ 轴的质量。第二式来自对剩余零行数求和。第三式是该文对角长度算子的 $k$ 次幂迹，扭曲权为 $t^{-k\ell(\mu)}$，两侧的稳定迹和对偶有限质量分别给 $B$ 与 $(t^{-1};t^{-1})_k^{-1}$。对偶字母满足 $1-\widehat f_m=(1-t^{-m})/(1-b_m)$。一般代入变量 $b_m$ 的公式未用平衡约束。因此即使 $|t^{-1}|>1$ 也可逐次用有理延拓，不能把末式理解为直接在原圈积分。

再对 (4) 的右端用第一参数 $u$、第二参数 $t^{-1}$ 的有限 Macdonald 配对。这里
\[
 1-\widehat f_m=\frac{1-t^{-m}}{1-u^m}(1-g_m).
\]
稳定 Cauchy 核在一侧施加 $\mathcal A_g$，有限正交性只留下 (1) 的对角项。由 [两半径 (3)](pieri.md) 的质量和稳定范数比，
\[
 (t^{-1};t^{-1})_k Z_k(t^{-1},p,q;u,w)
      = \frac{(u;u)_\infty}{(t^{-k}u;u)_\infty}
                 \sum_\lambda a_\lambda E_\lambda(t^{-k}).     \tag{5}
\]
当 $\ell(\lambda)>k$，第 $(k+1,1)$ 格使 $E_\lambda(t^{-k})=0$，故可以不截断长度。其余分拆的每格正是范数比中的一个因子。可先在 $|t^{-1}|<1$ 推导 (5)，再逐 $u,w,p,q$ 总次数作有理延拓。

固定 $u,w,p,q$ 的任意单项式。$J(\zeta)$ 的相应系数是 $\zeta$ 的多项式。将 (5) 前的 $B$ 也乘入，并将 $t^{-k}$ 作为变量 $\zeta$，其右侧该系数仍是多项式。理由是 $a_\lambda$ 只有 $|\lambda|\le\deg_{w,p,q}$ 的有限多项，作为 $u$ 的函数在零处正则，后一点由 $u=0$ 的 Hall–Littlewood 三角基或稳定标量积变基即得。$E_\lambda$ 的分母及 $(\zeta u;u)_\infty$ 的所有非常数项都带正 $u$ 次数。两个多项式在无穷多个 $\zeta=t^{-k}$ 相等，故恒等。这给出 (3) 第一式。固定 $p,q,w$ 次数后，对 $u$ 由小圆盘解析延拓至给定严格点，所有分拆仍有限。将 (2) 中每个分子同其左上角的分母配对，或同基底两轴乘积配对，未消掉的分母恰是 $\mathcal B_\lambda$。其余两式得证。

这个插值使用的是秩的**普通生成变量** $\zeta$。它没有把单和内按横向次数收敛的无穷秩变换改成按物理总高度逐项截断。

## 物理横截面

恢复 $w=pq/(tu)$，保留 $t,u,p,q$ 四个独立变量。设 $P,Q$ 为非负整数。对应原荷
\[
  [t^{a_1-a_3}u^{a_2-a_3}p^P q^Q],\qquad
              P=a_3+a_4,\quad Q=a_3 .                            \tag{6}
\]
取 $p^P q^Q$ 时，每个 $g_m$ 至少消耗 $m$ 次，故 (3) 只用 $|\lambda|\le P+Q$，而且 $c$ 和各权只在 $t,u$ 引入有限负次或有理分母。对固定一般 $t,u$，各 $t^i u^j$ 互异。于是每个秩极点都是简单的。对于 $a,b>0$，$\zeta=(t^a u^b)^{-1}$ 出现在某个分拆项的必要充分条件为
\[
                    \lambda_a\ge b,\quad \lambda_{a+1}\le b .
\]
特别地，若 $P+Q<ab$，整个该截面的此处极点可去。两轴也有简单描述。$a=0,b>0$ 要求 $\lambda_1\le b$，$b=0,a>0$ 要求 $\ell(\lambda)\le a$。原点标号 $(0,0)$ 只用空分拆。

设 $a,b\ge0$，$r=t^a u^b$，记 $C_{a,b}$ 为 $\mathcal Z/Z_\infty$ 在该点的 $1/(1-r\zeta)$ 系数。则作为 $p,q$ 的形式级数有
\[
 C_{a,b}=(t;t)_\infty(u;u)_\infty
     \sum_{\lambda:\,(a,b)\in\mathcal B_\lambda}
           a_\lambda
        \prod_{\substack{(i,j)\in\mathcal B_\lambda\\(i,j)\ne(a,b)}}
                      (1-t^{i-a}u^{j-b})^{-1}.                  \tag{7}
\]
特别地 $C_{0,0}=1$。当 $a,b>0$，取 $q=0$，由唯一可用的最小分拆 $\lambda=(b^a)$ 得
\[
       [p^{ab}q^0] C_{a,b}
         =\frac{(t;t)_\infty(u;u)_\infty}
                    {(t^{-1};t^{-1})_a(u^{-1};u^{-1})_b
                     (tu^{-b};t)_\infty(ut^{-a};u)_\infty}.     \tag{8}
\]
此式需要检查边界路径的转角。矩形边界由竖轴 $(i,0)$、$i\ge a$，底边 $(a,j)$、$1\le j\le b$，右边 $(i,b)$、$0\le i<a$，以及横轴 $(0,j)$、$j>b$ 组成。除去共同的转角后，两条有限边各给一个倒向有限积，两条无限尾给 (8) 最后两个因子。该值在一般点非零。

在任意固定横截面还有
\[
 [p^P q^Q]\frac{Z_N}{Z_\infty}
    =\sum_{a,b\ge0}(t^a u^b)^N [p^P q^Q] C_{a,b}.               \tag{9}
\]
混合部分只有有限项。轴上的无限和先按以下共同圆周截断。记 $r_t=-\log|t|,r_u=-\log|u|$。可取 $R\to\infty$ 使 $\log R$ 离开 $r_t\mathbb Z$ 和 $r_u\mathbb Z$ 至少一个固定正距离，这是因为两格在长区间中的平均点数有界。在 (3) 各个有限分拆项上取 $|\zeta|=R$，两条无穷尾中至少 $c_1\log R$ 个因子的分母大于 $\sqrt R/2$。靠近模长一的有限个分母有正下界，其余小于 $1/2$ 的字母乘 $\zeta$ 后的模长之和有界，有限个混合分母最终也都大于一。因此各项在大圈的界是 $\exp(-c_2(\log R)^2)$。对 $\zeta^{-N-1}$ 乘上该横截面取留数，围入的标号为 $a r_t+b r_u<\log R$，得 (9)。这个处方避免了单独一条轴贴近另一条轴时的小分母。

## 接回物理秩展开

说明 (7) 对应的确是 [秩展开 (1)](shell.md) 在一般物理点的系数，特别是其中不会再有正次的 $N$。先取一般的 $t,u$，两者模长小于某个绝对小常数。再取足够小的 $p,q$，保持 $w=pq/(tu)$ 也小，包含 $p=q=0$ 的情形。

在该邻域上，[Fredholm (3)](shell.md) 中取 $\rho=1/4$。只要五个基本模长都小于充分小的 $\delta$，便有
\[
            |G_N^{(m)}|\le C^m \rho^{mN}e^{-c_3 m^2}.            \tag{10}
\]
事实上对 Cauchy 行列式用两个 Vandermonde，分别按球面行列式界估到 $m^{m/2}$ 及 $m^{m/2}\rho^{m(m-1)/2}$，分母费用为 $(1-\rho)^{-m^2}$。取平方并计入对数微分的 $\rho^m$ 及 $(m!)^{-2}$，得到 $(\rho/(1-\rho)^2)^{m^2}e^{O(m)}$。余下的协方差指数损失至多 $C\delta m^2$，因为 $|\Gamma(\mathbf X^k)-1|\le C\delta^k$，逆幂和每阶只增 $\rho^{-k}$。这证明 (10)。此时形式恒等式也在该小邻域解析成立。对每个有界秩圆盘只需有限个 $m$ 的移圈，其余的秩生成和一致全纯。

对这有限多个 $m$，在 $p=q=w=0$ 先做 [秩生成函数的有限移圈](shell.md)，用稍大于目标秩圆盘的严格余量。每个经过的规范变量比值模长都在固定紧环带上，移圈树有限。因而只需考虑有限多个 $t,u$ 单项式及其倒数，在所用的自由中心半径上避开各极点。取 $p,q$ 更小，任何另带一个 $p,q,w$ 的极点或其倒数仍在这些环带之外。这样的选取可沿有限树逐步进行，原来消去的潜在极点也可预先保留。故所有终项中未进入全纯余项的秩幂只可能是 $(t^i u^j)^N$，主部系数在 $p,q=0$ 附近联合全纯，秩极点阶有统一有限界。秩生成函数从 $N=0$ 或 $N=2$ 开始只差多项式。

现在在每个这样的秩极点取 Laurent 系数，再取 $p,q$ 的 Taylor 系数，二者可交换。(3) 与 (7) 说明所有高于一阶的极点均消失，一阶系数由 (7) 给出。故在开邻域内
\[
 \boxed{\quad
     \sum_{m=1}^{a+b}P_{m,(a,b,0,0)}(N;\mathbf X)
                           = C_{a,b},\qquad a+b>0 .\quad}        \tag{11}
\]
这里右边约定按 $1/(1-r\zeta)$ 取系数，故对应的秩幂系数不差符号或 $r$。由 [秩展开](shell.md) 中固定 $m$ 主部沿一般点的延拓和 $m\le a+b$，(11) 的左侧在整个严格物理室的一般点仍与 $N$ 无关，同时给出 (7) 的相应亚纯延拓。特别是 [秩展开 (2)](shell.md) 的 $(a+b)^2$ 起点适用于这个完整延拓在一般严格点的径向展开。由 (8) 及轴上空分拆首项，这些秩幂都不是恒零的。置换三个电权即得其它两个坐标面。

(11) 在先固定极点后取横截面得到。(9) 若改为先让 $t,u$ 也随物理总高度缩放，再逐项取 Taylor 系数，需要另外证明交换。高阶横截面的 $t,u$ 负次以及碰到的参数极点会改变这一点，不能把 (9) 当成物理径向排序下只含两种电荷的答案。
