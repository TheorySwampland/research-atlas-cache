# 端点预解式的精确分层

沿用 [预解式估计](resolvent.md) 的记号，包括 $n=2p+q$、$D=\binom{p+q}q$、$M=\binom np$、$B=\binom{2p}p$ 和恒等式 (3)。设 $a=\binom nq$，故 $B/D=M/a$。以下改进的两个步骤由几何分支和主分支分别核对了推导。

## 谱与协方差

置 $\lambda_r=\binom{p+q-r}q/D$，$0\le r\le p$，$\lambda_{p+1}=0$。线性算子 $T$ 只可能有特征值 $(-1)^r\lambda_r$，其重数至多为 $\binom nr^2$。

事实上，固定差集 $A_1,A_2$，各大小 $j$。相交部分的下标 $S,S'$ 是其补集内的 $p-j$ 元集。设 $\chi(S)$ 是把两个有序串 $(A_1,S)$、$(A_2,S)$ 分别整理为递增顺序时所用符号之积。对不交的 $S,S'$，两个体积符号分别使用的串在去掉内部排序后为

$$
(A_2,S',A,A_1,S),\qquad (A_1,S',A,A_2,S).
$$

互换两块大小 $j$ 的集合给出的符号为 $(-1)^j$。故矩阵元为 $(-1)^j\chi(S)\chi(S')/D$。相交时为零。对角符号共轭之后，就是不交矩阵的标量倍。

过滤 $p-j$ 元集上的函数空间。第 $b$ 层由包含指定 $b$ 元集 $R$ 的指示函数张成。层次递增，因为对加一个点的所有集合求和能恢复上一层。最末层 $b=p-j$ 已张成全空间。不交矩阵作用在上述指示函数上得到

$$
\binom{p+q-j-b}{q}\mathbf1_{S\cap R=\varnothing}.
$$

容斥给出后一个指示函数在模上一层时等于 $(-1)^b\mathbf1_{R\subset S}$。矩阵实对称，故在相邻两层的正交差上取所述标量，$r=j+b$。把各差集相加，重数至多为

$$
\sum_{j=0}^r\binom nj\binom{n-j}j\binom{n-2j}{r-j}=\binom nr^2,
$$

等号按有序的两个 $r$ 元集的差集分类。

对 $Y=F-mI$ 的协方差算子 $\Sigma$ 有更精确的界

$$
\operatorname{tr}\Sigma\le M m/\eta,\qquad
\|\Sigma\|_{\mathrm{op}}\le (B/D)m/\eta^3 .
\tag{1}
$$

第一式用 $F^2\le F/\eta$。第二式在高斯 Poincaré 步保留一个预解式因子。记 $\widehat R=(\mathcal X-i\eta I)^{-1}$，$\widehat H=\operatorname{diag}(H,0)$。对 Hermitian 测试矩阵 $H$，$\operatorname{tr}(HF)$ 的梯度平方至多为

$$
(B/D)\|\widehat R\widehat H\widehat R\|_{\rm HS}^2
\le (B/D)\eta^{-2}\|\widehat R\widehat H\|_{\rm HS}^2 .
$$

$\widehat R^*\widehat R$ 的左上角是 $R=F/\eta$，其期望为 $(m/\eta)I_M$。取期望，对复测试矩阵照旧分成两个 Hermitian 部分，得到 (1)。

## 直接可用的界

只需计入负特征值。对 $0\le h\le p$，设

$$
S_h=a^{-1}\!\!\sum_{\substack{1\le r\le h\\r\ {\rm odd}}}\binom nr^2\lambda_r.
$$

由 [预解式 (3)](resolvent.md) 和上面的谱分解，

$$
m^2\le1+m\left(\lambda_{h+1}/\eta+S_h/\eta^3\right).
$$

因而对每个 $\eta>0$，

$$
\boxed{\frac{k}{M}\le\eta m\le\eta+\lambda_{h+1}+S_h/\eta^2 .}
\tag{2}
$$

此界只涉及二项式和有理运算。

## 一个统一选取

设 $q\ge300$，$q\le p\le1.01q$，$h=\lfloor0.218q\rfloor$，$\eta=e^{-0.16q}$。下面证明

$$
\boxed{k/M\le3 e^{-0.16q}.}
\tag{3}
$$

由 $\log((p-x)/(p+q-x))$ 在 $x\ge0$、$x<p$ 上的导数至多为 $-q/(p(p+q))$，

$$
\lambda_r=\prod_{i=0}^{r-1}\frac{p-i}{p+q-i}
\le \exp(-0.687r-0.246r(r-1)/q).
$$

代入 $r=h+1$ 得 $\lambda_{h+1}\le e^{-0.16145q+0.054}<\eta$。对 $1\le r\le h$，相邻项的反比满足

$$
\frac{\binom n{r-1}^2\lambda_{r-1}}{\binom nr^2\lambda_r}
=\left(\frac{r}{n-r+1}\right)^2\frac{p+q-r+1}{p-r+1}<\frac12 .
$$

故 $a S_h\le2\binom nh^2\lambda_h$。从 $(1+z)^n\ge\binom nh z^h$ 取 $z=h/(n-h)$，再用 $-(1-x)\log(1-x)\le x-x^2/2$，得到

$$
\log\!\left(\binom nh^2\lambda_h\right)
\le q\left(2u\log\frac{3.02e}{u}-\frac{u^2}{3.02}
-0.687u-0.246u^2\right)+0.246u,
\qquad u=h/q .
$$

括号中的函数在 $0<u\le0.218$ 递增，右端至多为 $1.405q+0.054$。同时 $a\ge\binom{3q}q\ge(27/4)^q/(4\sqrt{3q})$。后一式使用均值为 $q$ 的 $\operatorname{Bin}(3q,1/3)$ 分布。一般地，均值为整数的 $m$ 次二项分布在均值处取得最大概率，由方差不超过 $m/4$ 和 Chebyshev 不等式，距离均值不超过 $\sqrt m$ 的至多 $3\sqrt m$ 个整数承载至少 $3/4$ 概率，故最大概率至少为 $1/(4\sqrt m)$。综上

$$
S_h/\eta^3\le8\sqrt{3q}\exp(0.054-0.024q)<1
\quad(q\ge300).
$$

代回 (2) 即得 (3)。
