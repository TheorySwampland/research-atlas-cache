# 交叉配对与奇维端点的核维数

本次推导。用随机变量作代数秩的见证，无需模拟。以下上界作用于真实外乘矩阵，已计入同一系数在不同位置的重复。它没有给出核模掉入射边界后的精确消失。

## 定理

设 $p,q\ge1$，$n=2p+q$，$M=\binom np$，$D=\binom{p+q}p$。令 $r$ 是一般 $C\in\Lambda^q\mathbb C^n$ 下 $C\wedge-:\Lambda^p\to\Lambda^{p+q}$ 的核维数。置

$$
\rho=\frac{1}{D^2}\sum_{j=0}^{\min(p,q)}
\binom qj\binom pj\binom{p+j}p
\le \left(1-\frac{pq}{(p+q)^2}\right)^q.
$$

对任意整数 $l\ge1$ 及 $b_i=\binom{l+i+1}{2i+1}/(l+1)$（$0\le i\le l$），有

$$
\frac rM\le\frac1{l+1}
+\rho\sum_{i,j=0}^l b_i b_j
\left((i+j)!-\frac1{i+j+1}\binom{2i+2j}{i+j}\right).
\tag{1}
$$

特别地，当 $p/q$ 处于 $(0,\infty)$ 的任一固定紧子区间、$q\to\infty$ 时，

$$
r/M=O(\log(q)/q).
\tag{2}
$$

这包括 $p=q+1$、$n=3q+2$。在 $q$ 为奇数时，端点上同调的维数还要从 $r$ 减去入射秩。例如 $p=q+1$、$q\ge3$ 时需减去 $n$，因为两个支撑不交的 $q$ 维体积形式之和对一次外幂的乘法已单射。

## 路径展开

固定体积，借楔配对把靶空间认作 $(\Lambda^p)^*$。行列均以 $p$ 元子集编号。取 $C_A$ 为独立的标准圆对称复高斯变量，按 $q$ 元子集 $A$ 编号。矩阵 $X$ 的 $(I,J)$ 元在 $I\cap J=\varnothing$ 时是 $\pm C_{[n]\setminus(I\cup J)}$，否则为零。$X^\mathsf T=(-1)^p X$。称 $[n]\setminus(I\cup J)$ 为该边的标记。从一个顶点 $I$ 出发，每个可用标记唯一决定另一端，一共有 $D$ 个标记可用。

设 $T=X^*X/D$，$m_j=M^{-1}\mathbb E\operatorname{tr} T^j$。下面证明

$$
|m_j-\mathrm{Cat}_j|\le (j!-\mathrm{Cat}_j)\rho,\qquad
\mathrm{Cat}_j=\binom{2j}j/(j+1).
\tag{3}
$$

展开迹得到长度 $2j$ 的闭路。共轭和非共轭矩阵元交替出现。每条路径的高斯期望是把奇位置与偶位置配成对且配对标记相同的方案数乘以路径的符号。这也可由每个独立变量满足 $\mathbb E z^a\bar z^b=\mathbf1_{a=b}a!$ 直接得到。共有 $j!$ 种位置配对，配对间不要求标记互异。

若某对在圆周上相邻，它必贡献一次折返。折返两步的符号乘积为 $+1$，在给定起点时有 $D$ 种选择，因而恰好消去一个归一化因子。反复删除所有这类对。恰好非交叉配对能删空，每个归一化贡献为 $1$。任一非交叉配对的弦内含偶数位置，故其端点奇偶性不同。其数目为 $\mathrm{Cat}_j$，可按首条弦将其分割成两个非交叉配对得到 Catalan 递推。

一旦仍有弦，给剩余圆周选定起点。从均匀的 $p$ 元子集出发，首次遇到一对时均匀抽取当前可用标记，再次遇到时必须使用已记下的标记。标记不可用或末步不能闭合即失败。若还有 $a$ 对，每条允许的路径的概率为 $1/(M D^a)$，所以这份配对的绝对贡献至多为成功概率。

考察第一次被迫复用标记的时刻。上次使用同一标记 $A$ 后至此之间恰有 $2b$ 步，$b\ge1$，因为配对位置奇偶相反且圆周上无相邻对。它们全是自由步。自由步的转移矩阵为

$$
P(I,J)=D^{-1}\mathbf1_{I\cap J=\varnothing}.
$$

这是对称随机矩阵，保持均匀分布。条件于首次选中的标记 $A$ 的取值，选定它之后的顶点在 $\mathcal A=\{I:I\cap A=\varnothing\}$ 上均匀。这里“首次”指该对第一次出现，之前的所有自由步仍给出平稳分布。令 $f=\mathbf1_\mathcal A$，再次可以用 $A$ 的概率为

$$
\frac{\langle f,P^{2b} f\rangle}{\langle f,f\rangle}
\le \frac{\|P f\|^2}{\langle f,f\rangle}.
$$

不等式由 $P$ 的特征值在 $[-1,1]$ 中得到。右端为两步后回到 $\mathcal A$ 的概率。第一步从 $A$ 与另外 $p$ 个点的并集中均匀取 $p$ 个，设取到 $A$ 中的 $j$ 个点。第二步避免 $A$ 的可用选法为 $\binom{p+j}p$，在全部 $D$ 种选法中占相应比例。合并得到 $\rho$，故 (3) 成立。

设 $Y=q-j$ 为第一步遗漏的 $A$ 中的元素数。条件成功概率为 $\binom{p+q-Y}p/D\le(q/(p+q))^Y$。$Y$ 的分布等同于从 $q$ 个标记点和 $p$ 个普通点中无放回抽 $q$ 次所得的标记点数。给前者权重 $q/(p+q)$，后者权重 $1$，则权重乘积的期望不超过平均权重的 $q$ 次方。这个初等对称均值不等式可由固定和时任取两权重换成平均数不减初等对称函数得到。于是有定理给出的 $\rho$ 上界。

## 核维数

取二类 Chebyshev 多项式 $U_j(\cos\theta)=\sin((j+1)\theta)/\sin\theta$。设

$$
P_l(x)=\frac1{l+1}\sum_{a=0}^l(-1)^a U_{2a}(\sqrt x/2)
=\sum_{i=0}^l(-1)^i b_i x^i.
$$

后一等式来自递推 $U_{j+1}(t)=2tU_j(t)-U_{j-1}(t)$，以及 $\sum_{a=i}^l\binom{a+i}{2i}=\binom{l+i+1}{2i+1}$。有 $P_l(0)=1$。在概率测度 $2\sin^2\theta\,d\theta/\pi$，$0\le\theta\le\pi$ 下，$x=4\cos^2\theta$ 的 $j$ 次矩为 $\mathrm{Cat}_j$，由展开余弦幂并以 $2\sin^2\theta=1-\cos2\theta$ 积分即得。正弦正交给出 $P_l(x)$ 平方的积分为 $1/(l+1)$。

$T$ 是半正定矩阵，$\dim\ker T\le\operatorname{tr} P_l(T)^2$。最大秩开集的补集是复多项式零集，高斯测度为零，所以左侧几乎必然等于 $r$。取期望并应用 (3) 即得 (1)。

若 $p/q$ 在指定紧区间，则有常数 $c>0$ 使 $\rho\le e^{-cq}$。由 $\sum b_i\le 2^{2l+1}$，(1) 的误差至多为 $e^{-cq}(2l)!\,2^{4l+2}$。取 $l=\lfloor cq/(4\log q)\rfloor$ 并令 $q$ 充分大，误差为 $\exp(-cq/2+o(q))$ 的上界，得到 (2)。

## 尚缺的量级

在 $p=q+1$ 处，先前的[单向系数作用下界](https://github.com/TheorySwampland/syk-r-concentration/blob/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2/work/unified-star-route.md) 允许的端点核上界为 $3q+2+\binom{q+2+s}{s}$，其中 $s=\lfloor q/3\rfloor$ 且 $q\ge7$。它与 $M$ 的比值指数小。(2) 只把比例压到零，不能据此删除下一维的全部非边界类。
