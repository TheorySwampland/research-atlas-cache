# 低秩外乘与一般系数的关联

关键在于秩分层的切空间受两个核的乘积控制。当两个核的余维很小时，对补集分拆的粗计数有损失。下文用两个不交集合的联合概率把损失压到足以排除低秩循环的量级。

## 切空间的约束

令 $E^j=\Lambda^j U$，$\dim U=n$，$p+q\le n$，$l=n-p-q$。记 $m=\binom np$、$a=\binom nq$、$b=\binom nl$。假设对一般 $\beta\in E^q$ 存在非零 $\alpha\in E^p$，使

$$
\alpha\beta=0,\qquad \operatorname{rank}(\alpha\wedge-:E^q\to E^{p+q})=t .
$$

在秩等于 $t$ 的射影分层上，核空间维数为 $a-t$。取该分层中使关联投影支配 $E^q$ 的一个不可约分支，记其仿射锥（去掉零点）为 $Y$。由纤维维数计数 $\dim Y\ge t+1$。此处可以等价地假设满足条件的 $\beta$ 稠密，因为分层和分支只有有限多个。对一般光滑点 $\alpha$，记

$$
L=\ker(\alpha\wedge-:E^q\to E^{p+q}),\qquad
R=\ker(\alpha\wedge-:E^l\to E^{p+l}).
$$

由完美配对，二者余维均为 $t$。局部延拓 $L$ 中任一向量为随 $\alpha$ 变化的核截面，微分 $\alpha L=0$ 再乘以 $R$，得到

$$
(T_\alpha Y)LR=0,\qquad
t+1\le\operatorname{codim}_{E^{n-p}}(LR).
\tag{1}
$$

固定以各指标互异的二进制权定义的单项式序，取 $L,R$ 各自的主项集。若两主项不交，对应元素之积的主项就是两者的并，因为权重可加且首项乘积非零。令 $\mathcal D,\mathcal E$ 分别为 $L,R$ 的主项所遗漏的 $q,l$ 元子集，各有 $t$ 个。令 $\mathcal F$ 为满足下述性质的 $p$ 元子集 $P$ 的全体。对每个分拆 $[n]\setminus P=Q\sqcup J$，$|Q|=q$、$|J|=l$，均有 $Q\in\mathcal D$ 或 $J\in\mathcal E$。则

$$
|\mathcal F|\ge\operatorname{codim}(LR)\ge t+1.
\tag{2}
$$

均匀随机分拆 $[n]=P\sqcup Q\sqcup J$ 时记 $x=|\mathcal F|/m$。直接的并集界给出 $x\le t/a+t/b$。

**已有的起点。** 若 $n=2p+q+1$ 且 $0\le p<q$，则 $l=p+1$，$a\ge b$，$m/b=(p+1)/(p+q+1)\le1/2$。故并集界与 (2) 矛盾。由此得到一般系数的乘法在该 $p$ 单射。这一段复用[上游第 46 项](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-rank-stratum-injectivity.md)的主项计数，列出推导供下文独立使用。

## 小集合的联合界

现取 $n=2p+q$，$q\le p\le1.001q$，故 $l=p$。在每个坐标上独立按 $p/n,q/n,p/n$ 的概率随机着三色，形成三个随机集。任取两种颜色的指示变量 $X,Y$。每个 Bernoulli 变量的两原子概率都不小于 $1/4$，其相关系数的绝对值为

$$
\sqrt{\frac{\Pr(X=1)\Pr(Y=1)}
{\Pr(X=0)\Pr(Y=0)}}\le p/(n-p)<0.51.
$$

令 $r=7/4$。对这对单点变量和任意非负实函数有

$$
\mathbb E f(X)g(Y)\le \|f\|_r\|g\|_r.
\tag{3}
$$

以下给出证明。对单个变量的非负函数 $f$，取 $u=f-\mathbb E f$，$f_t=\mathbb E f+t u$。可先为 $f$ 加一正数再取极限。对 $0\le t\le1$，求两次导数并舍去非负的平方项得

$$
\frac{d^2}{dt^2}\|f_t\|_r^2
\ge2(r-1)\|f_t\|_r^{2-r}\mathbb E(f_t^{r-2}u^2)
\ge 2(r-1)4^{-(2-r)/r}\operatorname{Var}(f).
$$

第二个不等式用了 $f_t\le4^{1/r}\|f_t\|_r$。初始一阶导数为零，积分后得 $\|f\|_r^2\ge(\mathbb E f)^2+c\operatorname{Var} f$，$c=(3/4)4^{-1/7}>0.51$。两个 Bernoulli 变量各自的中心化函数空间都是一维，所以 $|\operatorname{Cov}(f(X),g(Y))|\le0.51\sqrt{\operatorname{Var}f\operatorname{Var}g}$。对均值与标准差用二维 Cauchy–Schwarz 即得 (3)。

(3) 适用于任意坐标数的独立乘积。固定其余坐标，先在一坐标上应用 (3)，再对所得两个 $r$ 范数函数用归纳假设。逐项的 $r$ 次幂和正好相乘积累。

三组大小恰为 $(p,q,p)$ 的概率至少为 $1/(n+1)^2$。依次取第一组和第二组的大小时，各次都是均值为所需整数的二项分布，均值为众数。条件于这三个大小，分拆均匀。应用 (3) 的乘积形式于集合族的指示函数，注意每个单族在独立着色下的概率不超过其在相应固定大小层上的密度，得到

$$
\begin{aligned}
x
&\le \Pr(P\in\mathcal F,\ Q\in\mathcal D\mid\text{大小固定})
+\Pr(P\in\mathcal F,\ J\in\mathcal E\mid\text{大小固定})\\
&\le(n+1)^2 x^{4/7}\big((t/a)^{4/7}+(t/m)^{4/7}\big).
\end{aligned}
\tag{4}
$$

## 排除低秩循环

写 $s=p-q$。由 $m/a\le3^s$（逐次使用 $\binom n{i+1}/\binom ni=(n-i)/(i+1)$），将 (2) 的 $x\ge t/m$ 代入 (4) 后得

$$
\boxed{
\frac tm\ge 2^{-7}(n+1)^{-14}3^{-4s}.
}
\tag{5}
$$

对每个不满足 (5) 的 $t$，相应投影的闭包都是真闭集。因此一般 $\beta$ 上每个非零实际循环 $\alpha\in E^p$ 都满足 (5)，无须预先指定 $\alpha$。这里的秩是原始乘法秩，结论没有把模 $\beta$ 的低秩误认为原始低秩。
