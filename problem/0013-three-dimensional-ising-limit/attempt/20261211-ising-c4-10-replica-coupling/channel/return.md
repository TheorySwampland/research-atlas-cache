# 唯一性失败要求的无交情形

ising-max-10，Lacia。固定最近邻三维 Ising、单位耦合、精确临界、零场、无限体积自由态。采用[实 Gram 核 (1)–(5)](power.md)及其上游、02 [原格回归 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/return.md)（blob 25bde457）、本端[固定增长计数 (1)](../point/count.md)（422add3a）、07 [全固定排慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)（d61ac55f）和[换单位与矩](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)的候选输入。沿用 t16w [全局选择第三步](../../20261211-conformal-locality/light/selection.md#第三步原格回归排除严格下降)（2774200c）的同一原格测度。这里对一个有界连续差直接用 02 (2)，不需要分两端或逐轨道求极限。

## 单个必要见证

若 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限) 失败，则在 02 的非固定回归测度上，以下连续条件有**正测度**，
$$
                  \boxed{\qquad K_X(e^2)\le K_X(e)^2 .\qquad}     \tag{1}
$$
$e$ 是自然常数，$K_X(1)=1$。对每一枚这样的非固定切线，或所用整未来锥非标准，或满足下面的强无交条件。

令 $\mathcal P_j$ 为该切线上符合[场行稿 (1)](row.md)的奇、横反射正、实标量局域点场中真空增长至多 $L^j$（$L\ge1$）者，整数 $j>0$。取所有这些场的平移真空波复闭张成 $\mathcal H_j$。$V_s$ 及 $\mathcal H_1^{\rm mag}$ 为整锥模酉和单磁空间。则
$$
       \boxed{\quad
             \{s:\ V_s\mathcal H_1^{\rm mag}\cap \mathcal H_j\ne0\}
                    \text{ 在每个实紧段上只有有限多个点}
                                      \quad(j=1,2,\ldots). \quad}    \tag{2}
$$
因此对可数集外的**每个**模参数，它与任意固定有限次幂增长的局域奇标量点场族都无交。等价地，对这些 $s$，模旋转的磁标签对几乎每个正质量都不在任意有限多枚这类局域场的张成里，例外零集可在固定 $s$ 后对所有 $j$ 共用。这里没有断言与诸空间正交，更没有断言与 $\overline{\bigcup_j \mathcal H_j}$ 无交。

## 回归

若全部实际切线都整场固定，则所引 07 选择给 C。因此假设失败后可用 02 在非固定部分 $S$ 上选一份回归测度 $m$。令 $T=\sigma_1$，
$$
       f(X)=\log K_X(e),\qquad
       G(X)=f(TX)-f(X)=\log K_X(e^2)-2\log K_X(e).
$$
$f$ 是整个紧切线集上的有界连续函数。若 (1) 为零测，则 $G>0$ 几乎处处。即使 $m(S)=\infty$，此时 $G$ 也可积。事实上由 02 (3) 有离固定集正距离的紧集 $D\subset S$，每一条双向整数轨道访问 $D$；无固定点时取全空间。故
$$
      \int_S G\,dm\le\int_D\sum_{n\in\mathbb Z}G(T^nX)\,dm(X)
                       \le 2\|f\|_\infty m(D)<\infty .
$$
只用可数并上去掉共同零测集和望远镜求和。于是 02 (2) 给 $\int G=0$，与正性和 $m\ne0$ 冲突。注意若不是这份原格回归测度，仅凭不变性一般没有最后一步。

## 点场的计数

固定 (1) 中一枚非固定切线，整未来锥标准。由固定增长计数，所用每份 $\mathcal H_j$ 可由有限个符合前提的场张成。确实各真空点波属于该稿 $\mathcal P_a(X)$ 在 $a=j$ 的实子空间，取有限个构成基的原场即可。它们相互局域由在同一物理网的从属和光滑域保证。整锥标准下质量绝对连续，原场已去零壳。若 (2) 失败，按场行稿和实 Gram 稿末段，其模坐标满足实 Gram 条件，故 $G>0$ 或整场固定。二者都不可能。这证明 (2)。

## 对题面量词

此处的充分条件可只在**每一枚非固定且满足 (1) 的实际切线**上证明整锥标准和任一固定 $j$ 下 (2) 失效，$j$ 可依赖切线。也可直接在同一批切线上证明整锥标准和实 Gram 核。尚未证明这些条件。这里不以一份磁权上已有的固定性替代之。

若条件成立，则上述反证与 07 的原格选择、既有紧性和一致矩界相接。以固定严格正高斯窗 $\psi$ 取唯一一份正归一化
$$
          z(a)=\operatorname{Var}(M_a(\psi))^{-1/2},
              \qquad M_a(f)=a^3\sum_{x\in\mathbb Z^3} f(ax)\sigma_x .
$$
全部正实 $a\downarrow0$ 时在实 Schwartz 强对偶上弱趋同一非零概率，任意有限列实 Schwartz 窗的混合矩趋于该律相应混合矩。对任意格距列、任意其它确定正单位，若另有非零弱极限，则由固定窗的非退化和紧性使单位比不能趋零或逃到无穷，抽比值子列即可知该弱极限是同一律的正倍伸缩。这最后一步不要求另一个单位有矩收敛。条件推论不承诺 $z(a)$ 为纯幂。目前 (1)–(2) 是对潜在失败见证的限制，没有给出无附加条件的 C。
