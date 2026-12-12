# 对称的两端路径与任意两源的精确分部积分

`ising-c4-01` · 有限图自含推导，候选。沿用[逐站分解](finite.md)的思路，这里把两个源同时放入站权。得到的新核在根与终点交换下完全相同，可直接处理重复标记。**不用另接弱边**。标记在已经过的站上再访问任意多次都允许。

## 路径权

有限无向图，$J_{ab}=J_{ba}\ge0$，边各计一次。自旋先验取公平概率，配分为
$$
      Z=2^{-|V|}\sum_\sigma e^{\sum_{ab}J_{ab}\sigma_a\sigma_b}.
$$
$E$ 为其 Gibbs 期望，$G_{oi}=E\sigma_o\sigma_i$，$M(h)=E e^{h\cdot\sigma}$。此文 $h$ 是 Laplace 变量。

对每条有向最近边游走 $\gamma=(v_0=o,\ldots,v_n=i)$，$n=0$ 允许，记访问站集 $L$，$l_a=\#\{r:v_r=a\}$。定义下列关于 $\gamma$ 和两张表 $A,B$ 的非负测度，所有走法相加，边的乘积按步计。
$$
 \begin{aligned}
 dW_{oi}={}&Z^{-2}\prod_{r=1}^n J_{v_{r-1}v_r}\,
       \exp\left\{\sum_{ab}J_{ab}(A_aA_b+B_aB_b)\right\}\\
   &\times\prod_{a\in L}
      \frac{(1-t_a^2)^{l_a-1}}{(l_a-1)!}\,\frac{dt_a}{2}
      \prod_{a\notin L}\frac{d\#(A_a)\,d\#(B_a)}{4}.
 \end{aligned}                                                       \tag{1}
$$
在 $L$ 上 $-1\le t_a\le1$ 且 $A_a=B_a=t_a$，其它站的计数测度在 $\{-1,1\}$ 上。故给定路和沿路积分变量后，其余自旋为两份条件独立同律的 Ising 图，边界实场可带号。

## 定理

$W_{oi}$ 总质量为 $G_{oi}$，反转路径给 $W_{io}$。写 $W_{oi}[\cdot]$ 为积分。对任意 $h,g\in\mathbb C^V$，
$$
 \boxed{\quad (\partial_o M)(h)M(g)+M(h)(\partial_o M)(g)=
       \sum_i (h_i+g_i) W_{oi}[e^{h\cdot A+g\cdot B}].\quad}       \tag{2}
$$
取多项式或任意两枚在闭立方上 $C^1$ 的函数 $F,H$，则
$$
 E[\sigma_o F]\,E H+E F\,E[\sigma_o H]=
      \sum_i W_{oi}[\partial_i F(A)H(B)+F(A)\partial_i H(B)] .       \tag{3}
$$
函数在左边按自旋取值。由于对联合多项式可线性延拓，(3) 也给 $E[(\sigma_o+\tau_o)F(\sigma,\tau)]$ 的公式，其中 $\sigma,\tau$ 独立，右端在 $A,B$ 同时作第 $i$ 个偏导。特别地，差表只用一份条件乘积律。

## 证明

先算两个独立自旋图带权 $e^{h\cdot\sigma+g\cdot\tau}$ 时插入 $(\sigma_o+\tau_o)/2$ 的积分。每步有一个活动标记 $z_i$。未访问站上 $z_i=(\sigma_i+\tau_i)/2$，已访问站上 $z_i=t_i$，两份场在此处已经同为 $t_i$。设
$$
                B_* = h_i+g_i + 2\sum_{j\ne i}J_{ij} z_j .
$$
第一次来到 $i$，该站场及边权为 $e^{a\sigma_i+b\tau_i}$，$a+b=B_*$。对两自旋求和精确给
$$
     \tfrac14\sum_{\sigma_i,\tau_i} z_i e^{a\sigma_i+b\tau_i}
       =\tfrac12\sinh B_*
       =\frac{B_*}{2}\int_{-1}^1 e^{t_i B_*}\frac{dt_i}{2}.       \tag{4}
$$
若先前访问了 $m\ge1$ 次，则以 $(1-t_i^2)^{m-1}dt_i/2$ 积分标记 $t_i$。分部积分把幂次增到 $m$，并提出 $B_*/(2m)$。两种情况下，选 $B_*$ 的 $2J_{ij}z_j$ 项就向 $j$ 跳，选 $h_i+g_i$ 项就在 $i$ 停止。原标记有 $1/2$，最后乘二还原。沿路的二因子、边权与各站整数因子恰为 (1)。有限图上长 $n$ 余项的绝对值至多 $C^{n+1}/\lfloor(n-|V|)/|V|\rfloor!$（取 $n\ge |V|$），对任意复紧集可统一取 $C$。因此 (2) 成立。在零处对 $h_i$ 求导即得总质量。反向对称性直接见 (1)。
对 (2) 逐次求导得到多项式版的 (3)。在闭立方上可用多元 Bernstein 多项式同时一致逼近函数及一阶偏导。例如导数是次数降低一的 Bernstein 平均，系数是邻站割线斜率，偏导的一致连续性及二项方差界给出收敛。故 (3) 对所述函数成立。

## 矩与端点

$W_{oi}$ 中所有 $A,B$ 混合单项式的积分非负，因在 (1) 展开每条边，每个单站测度对称。用 $I$ 表有编号的插槽表，可有重复，$\sigma_I=\prod_{r\in I}\sigma_{x_r}$。由 (3) 得
$$
 \begin{aligned}
 E[\sigma_o\sigma_I]
    &=\sum_{r\in I} W_{o x_r}[A_{I\setminus r}],\\
 G_{oi}E\sigma_I-W_{oi}[A_I]
    &=\sum_{r\in I} W_{o x_r}[A_{I\setminus r} B_i]\ \ge0 .
 \end{aligned}                                                       \tag{5}
$$
所以 $W_{oi}[e^{h\cdot A}]\le G_{oi} M(|h|)$ 对实 $h$ 成立。这一版允许删去的站从头至尾取区间值。将 $I$ 取成 $2m+1$ 份 $i$，$W_{oi}[t_i^{2m}]=G_{oi}/(2m+1)$。故归一化后 $t_i$ 和 $t_o$ 各自均匀分布在 $[-1,1]$，一般不独立。

当 $G_{oi}>0$，记归一化为 $P_{oi}$。若 $G_{oj}>0$，取 $m(t)=E_{P_{oj}}[B_i\mid t_j=t]$。由 (3) 对 $F=\phi(\sigma_j),H=\sigma_i$，
$$
 \frac{\phi(1)+\phi(-1)}2-E_{P_{oi}}\phi(A_j)
   =\frac{G_{oj}}{2G_{oi}}\int_{-1}^1\phi'(t)m(t)\,dt .           \tag{6}
$$
因此 $m$ 有奇且非减的版本，在 $(-1,1)$ 中 $A_j$ 的分布为 $G_{oj}\,dm/(2G_{oi})$。因 $A_j$ 落在开区间当且仅当路径访问 $j$（忽略零测端点），
$$
           P_{oi}(j\in L)=\frac{G_{oj}}{G_{oi}}m(1-).              \tag{7}
$$
给定路径及其它站的变量时，$t_j$ 的密度正比于 $(1-t^2)^{l_j-1} e^{Bt}$，$|B|\le2\sum_k J_{jk}$。故在总入射强度有界时，$P_{oi}(j\in L)$ 与 $1-E_{P_{oi}} A_j^2$ 双侧可比。下界用未倾斜时 $1-Et^2\ge2/3$ 与倾斜的有界比。

## 衔接

在[切线稿](limit.md)中改用 (3) 给完全一样的极限恒等式，且格上即无一阶 Taylor 余项。具体用 $G(o,j)^{-1}W_{oj}$ 上的区间值代替置零的两份配置值，先自由耗尽、再送根到无穷，最后取格距极限。归一化核 (1) 和[旧核](finite.md)不要求相同。新核与均匀配对的双电流有[精确的计数关系](pair.md)。
