# 若全律选择失败，必有第二份平移不变的标量外响应

这是直接指向 [Comparator C](../ATTEMPT.md) 的条件归约。采用 t13s 的[热首项][heat]、[单条切线选择][select]和[固定磁窗][pair]，t13t 的[迹点二择][trace]、[平移微分][translation]、[镜奇估计][mirror]以及本目录的[无穷远解析性](infinity.md)。均按上游手稿为前提。**不假设存在共形切线。**

## 结论

写 $\mathcal W(X)$ 为磁切线 $X$ 上下列实线性泛函组成的空间。

* 定义在所有球内的平方可积读数上，相同读数在不同球上给同一值。中心化、翻号偶、平移和 $O(3)$ 不变。
* 对支在 $B_R$ 的 $F$，
$$
                      |H(F)|\le C_H (1+R)^3\|F\|_2 .               \tag{1}
$$
* $H$ 在 $B_R$ 内的读数上能由 $R$ 外侧任一薄球壳读数表示，且能取[逐球相容的代表](infinity.md)。也就是对球内局部函数 $F$，把它先条件到球外资料不改变读数。该条件期望本身可取在球外的任一薄壳中。

热泛函 $\Lambda_X$ 是其中一份，采用[热定标稿][charge]以固定紧支概率窗平方定标为一。若 C 失败，则至少有一枚实际切线 $X$ 满足
$$
               \boxed{\quad 2\le \dim\mathcal W(X)<\infty .\quad}    \tag{2}
$$
还可选与热无关的 $H$，使[下文 (5)](#小球的热项剔除)在全部小球上成立。每个非零 $H$ 都在**任意一枚**开球内被有限阶分离磁点积检出，且该内球上 $H(e^{X(h)})/E e^{X(h)}$ 对任意小非负实源的值决定整个 $H$。没有证明第二份响应必然由两磁点检出。

在有尺度律的分支，若有一条实际切线符合该前提而 C 失败，可直接在此切线上取第二个能量不大于三的径向态，得到上述结论，见[无穷远坐标][infinity]和[径向投影][projection]。若全部切线都有尺度律，按[一维消漂][phase]实际有至少两个能量恰为三的偶极标量，连同热方向给出至少三个线性无关的外响应。下面主要说明没有一枚共形切线时的替代论证，以及跨尺度相容时如何剔除热项。

## 从非共形迹取得传递下界

按[迹点二择][trace]，没有一枚共形切线时所有实际切线 $X$ 满足
$$
             \langle\Theta(0)\Theta(x)\rangle\asymp |x|^{-6}.
$$
记 $A_r$ 为固定非负径向概率窗在相对半径 $1/8$ 内的磁窗平方，按半径 $r$ 的轴距二点单位读并中心化。设 $l_X(r)=\Lambda_X(A_r)$，定标取 $l_X(1)=1$。按[热定标][charge]、[热双臂][wedge]和准乘性，若 $r\le R$，
$$
 \begin{split}
   c(R/r)^{1+\delta_0}\le l_X(R)/l_X(r)&\le C(R/r)^\beta,
                                      \qquad\beta<3,\\
   |\Lambda_X(F)|&\le C l_X(r) E|F| \quad(F\text{ 读 } B_r).
 \end{split}                                                       \tag{3}
$$
在相同单位下换切线与探针只乘一个正定标因子，$\ker\Lambda_X$ 的限制不变。所用下界来自热增长严格快过两磁腿及 $2\alpha>1$，上界也可取[热两端推导][wedge]中的 $\beta\le 2\gamma+1<3$。

写 $\mathcal U_r$ 为 $B_r$ 内中心化、翻号偶且 $O(3)$ 不变的二次空间。设
$$
       a_X(r,R)=\sup |E[F G]|,\qquad
       F\in\mathcal U_r\cap\ker\Lambda_X,\quad
       G\in L^2(\mathcal E_R),\quad\|F\|_2,\|G\|_2\le1 .
$$
取 $F$ 为 $r^3\Theta(0)$ 在 $B_r$ 内的[有界代表][point]，至多需除一常数。此代表位于热核中，因为它对尺度 $U\gg r$ 的远端单位磁窗平方的配对为 $O((r/U)^3)$，而标准近窗的相应协方差至少 $c(r/U)^\beta$，见[固定窗稿 (3)][pair]。测试近窗和远窗在这里各自按自身尺度定标，等价性也可直接用[两端热公式][heat]。取 $G$ 为 $R^3\Theta(2R e_1)$ 的分离小壳代表，亦除一常数。由迹点下盖，
$$
                      a_X(r,R)\gtrsim(r/R)^3 .
$$

## 在大球上逐层配平

选切线 $X_n$ 与无界的二幂 $R_n$，记 $a_n=a_{X_n}(1,R_n)$，使对任一固定二幂 $u\ge1$ 在充分大 $n$ 时有
$$
                   a_{X_n}(u,R_n)\le C u^3 a_n .                   \tag{4}
$$
若所有 $R^3a_X(1,R)$ 一致有界，由上一下盖任取即可。否则在长区间里最大化 $R^3a_X(1,R)$，按倍率闭性换单位即可。选外端 $G_n$ 中心化、翻号偶、$O(3)$ 不变，二次范数一，对某个上述内端配对绝对值至少 $a_n/2$。对称性可通过群平均取得。

以下暂省切线下标。定义在固定有界区的泛函
$$
        H_n(F)=a_n^{-1}\Big(E[G_n F]- E[G_n A_1]\,\Lambda_X(F)\Big).
$$
因此 $H_n(A_1)=0$ 及 $\|H_n|_{B_1}\|_{2\to\mathbb R}\ge1/2$。为在 $B_R$ 给出上盖，不能直接用 (4) 处理 $F-\Lambda_X(F)A_1$，那会多损失 $l_X(R)$。对二幂 $R=2^k$、$\|F\|_2\le1$，先用 $A_R$ 配平，剩余写成
$$
 \begin{split}
 a_n H_n(F)= {}&E[G_n(F-\Lambda_X(F) A_R/l_X(R))]\\
  &+\Lambda_X(F)\sum_{j=1}^k E\left[G_n
       \left(\frac{A_{2^j}}{l_X(2^j)}
                      -\frac{A_{2^{j-1}}}{l_X(2^{j-1})}\right)\right].
 \end{split}
$$
可先对 $F$ 作对称平均和中心化。每个括号都在相应尺度的热核内，故
$$
 |H_n(F)|\le C R^3+C\sum_{j=1}^k 2^{3j}
                                l_X(R)/l_X(2^j)\le C' R^3
$$
由 (3) 的 $\beta<3$。此估计只须 $R_n>2R$。

对固定球先在两倍球内取 $H_n$ 的二次代表，给定原球的外侧交资料，所得二次范数仍至多 $C R^3$。这确实保留原球内的配对，因为每份 $H_n$ 都由任一固定球外的远端给出，热泛函也有此性质，因其是远端归一配对的极限。按[有向响应稿的取极限](shear.md)可传到一枚实际切线 $X$ 上，得非零相容外响应 $H$，满足 (1) 且 $H(A_1)=0$。关键是大一层内代表的二次范数有统一上盖，可与本层内端用固定报告分开，故单位球上的非零性不会在弱极限中消失。对称平均的相容性先在有界柱读数上取极限后延拓。平移不变性与有向响应稿相同，中心反演偶使偶测试的位移导数自动为零，奇测试先在大半径获得额外的 $R^{-1-2\alpha}$，再微分一次即可。至此得到 (2) 的下界。

## 小球的热项剔除

对任意 $H\in\mathcal W(X)$，存在实数 $c_H$ 和模型常数 $\eta>0$ 使
$$
       |H(F)-c_H\Lambda_X(F)|
             \le C'_H\, l_X(r) r^\eta E|F|,
                     \qquad F\text{ 读 } B_r,\quad 0<r\le1/8.     \tag{5}
$$
确实用固定大球外代表及[热秩一][heat]在单位球中比较。先在磁柱函数上把原格估计传到连续场，再由相对密度和 $L^1$ 逼近延拓。对 $G$ 读 $B_1$ 外，$F$ 翻号偶，结果是
$$
 \left|\operatorname{Cov}(F,G)
        -\frac{\Lambda_X(F)}{l_X(t)}\operatorname{Cov}(A_t,G)\right|
       \le C t^\eta l_X(t) E|F| E|G|,\qquad
                            F\text{ 读 }B_t,\quad t\le1/8 .
$$
这是将两枚热配平后的差作为内读数，适用同一份热余量。故 $H(A_t)/l_X(t)$ 在相邻二幂上的差为 $O_H(t^\eta)$。令其极限为 $c_H$，求尾和得 (5)。在 (2) 中以 $H-c_H\Lambda_X$ 取代原 $H$，不破坏非零性，且其新的 $c_H$ 为零。

## 维数与检测

有限维性由[面积上盖][area]反向使用即可。对固定整数个线性无关的响应，取足够大起始球使代表在球面上已线性无关。以后每一层从外向内的传递 Hilbert–Schmidt 范数至多固定 $A$。若有 $m$ 个独立方向，$k$ 段二幂从外向内的体积上盖为 $(A^m/\sqrt{m!})^k$，外端体积至多常数乘 $2^{3mk}$。故 $m$ 有统一上界。

对 $H\ne0$，若它在某一枚开球内全部分离磁窗积上为零，由[无穷远解析性](infinity.md)延拓到任意构形，Wick 及固定支撑上的二次连续性允许舍去碰撞薄带。由局部指数矩与稠密性 $H$ 必为零，矛盾。对小的非负实源有了归一响应和已知的 $X$ 后，乘回分母，用各阶偏导和极化即可恢复同一批检验。

[heat]: ../../20261211-tangent-uniqueness/thermal/rank.md
[select]: ../../20261211-tangent-uniqueness/shell/selection.md
[pair]: ../../20261211-tangent-uniqueness/shell/pair.md
[trace]: ../../20261211-conformal-locality/trace/compact.md
[translation]: ../../20261211-conformal-locality/local/translation.md
[mirror]: ../../20261211-conformal-locality/fold/vector.md
[point]: ../../20261211-conformal-locality/local/point.md
[charge]: ../../20261211-tangent-uniqueness/thermal/charge.md
[wedge]: ../../20261211-tangent-uniqueness/thermal/wedge.md
[infinity]: ../../20261211-conformal-locality/choice/beta/coordinate.md
[projection]: ../../20261211-conformal-locality/choice/beta/projection.md
[phase]: ../../20261211-conformal-locality/choice/drift/secant/phase.md
[area]: ../../20261211-conformal-locality/local/number.md
