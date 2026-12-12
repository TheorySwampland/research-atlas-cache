# 最小系数次数的反例恰好差一格

继续使用[Capelli 子式](minor.md)的符号，$q$ 为奇数。取固定 $q$ 的所有首行反例中最小的系数次数 $d$。设 $S_\lambda$ 为该次数的一个反例，写

$$
N=\lambda_1,\quad p=N-r,\quad g=2r-q-N,\quad k=\ell(\lambda).
$$

**结论。** [因子分解](minor.md)在 $k$ 维评价后所需的末因子中，至少有一个分拆 $\nu$ 满足

$$
\nu_1=N-t,\qquad g=1,\qquad 1\le t\le2 .
\tag{1}
$$

此外还得到系数次数严格较小、首行恰为 $N-1$ 的端点分拆。证明保留通用系数环，不对高物理次数的同调取分式域。下面对物理变量的零化子所作降次来自本次尝试的递推分支。

## 两类乘法的对照

对 $a<d$，$s>0$ 考虑

$$
T_{a,s}=\operatorname{coker}(U\otimes H_{a,s-1}\to H_{a,s}).
$$

设其稳定分解中有 $S_\nu$，记 $n=\nu_1$，$j=n-s$。在物理空间 $V=\mathbb C^n$ 上，记 $\mathcal H^j_a(V)$ 为[通用外乘复形](veronese.md)在系数次数 $a$、物理次数 $j$ 处的同调。那么必有非零类

$$
[\alpha]\in\mathcal H^j_a(V),\qquad V\wedge[\alpha]=0 .
\tag{2}
$$

说明乘法方向。对稳定的多项式函子先以符号表示转置，再取相应空间的线性对偶。在 $\Lambda^a\operatorname{Sym}^q U\otimes\operatorname{Sym}^s U$ 上这把外因子微分变为[等价证明](veronese.md)中拆出一个 $q$ 元集的箭头。多项式因子的乘一次变量同样变成从末尾的 $s$ 元集拆出一个元素的箭头。具体在多线性权中，把这一个元素从有序余集的第 $i$ 位移到首位，符号为 $(-1)^{i-1}$，若还需跨越所有整块则另差统一符号。故后一箭头是
$\Lambda^s V^*\to V^*\otimes\Lambda^{s-1} V^*$
的标准拆分。张量公共因子 $\det V$ 后正是 $u\mapsto\sum_i e^i\otimes(e_i\wedge u)$，至多差总符号。有限维评价和取对偶在这些多项式表示上都是正合的。$\nu^\mathsf t$ 在 $n$ 维仍不为零，故余核的转置对偶给 (2)。这一步用的是物理变量，不是通用系数的乘法。

## 通用的零化子界

由 $d$ 的最小性，任意维数 $m$ 和任意系数次数 $b<d$ 均满足

$$
2l<m-q\ \Longrightarrow\ \mathcal H^l_b(\mathbb C^m)=0.
\tag{3}
$$

这直接来自[等价证明](veronese.md)的逐次数分拆对应。现证 (2) 只能在

$$
n+q-2j\le3
\tag{4}
$$

时成立。若左边至少为四，设 $x=\sum_i z_i e_i$，$z_i$ 是一组新独立不定元，$C$ 是实际通用 $q$ 次形式。由 (2) 存在关于 $z$ 齐次一次的 $\beta_1$ 使

$$
x\alpha=C\beta_1 .
$$

物理次数为 $j+1-q$，系数次数为 $a-1$。若相应项越界即取零。先证明 $x\beta_1$ 为边界。局部化使 $z_1$ 可逆，取 $x,e_2,\ldots,e_n$ 为基。$C$ 的坐标只经可逆线性变换，模 $x$ 后仍是 $n-1$ 维通用系数加上独立参数。$\beta_1\bmod x$ 是循环，并且

$$
2(j+1-q)\le n-q-2<(n-1)-q .
$$

故 (3) 给 $\beta_1=C\delta+x\eta$，所以 $x\beta_1$ 是局部化后的 $C$ 边界。原来它就是 $C$ 循环，其类属于 $\mathcal H^{j+2-q}_{a-1}(V)\otimes\mathbb C[z]$。该模对 $z_1$ 无挠，故局部化前已为边界。这里不需要同调模对 $C$ 的系数无挠。

写 $x\beta_1=C\beta_2$，依次构造

$$
x\beta_i=C\beta_{i+1},\qquad
\deg_{\rm phys}\beta_i=j-i(q-1),\quad
\deg_C\beta_i=a-i,\quad \deg_z\beta_i=i .
$$

$i\ge2$ 时 $x\beta_i$ 为 $C$ 循环，且 $2(j+1-i(q-1))<n-q$，由 (3) 得下一步。次数终会越界，此时 $x\beta_i=0$。因 $n+q-2j\ge4$ 及 $0\le j\le n$，所有 $i\ge1$ 的物理次数均低于 $n$。$x$ 外乘是变量 $z_1,\ldots,z_n$ 的 Koszul 上链复形，除顶次外正合。因此从末端开始，若 $\beta_i=-C\delta_{i+1}+x\delta_i$，则

$$
x(\beta_{i-1}+C\delta_i)=0.
$$

得 $\beta_{i-1}=-C\delta_i+x\delta_{i-1}$。在最后一步也有 $j=n-s<n$。于是 $\alpha$ 的 $z$ 次数为零，分解中不可能有 $x$ 的倍数，得到 $\alpha=-C\delta_1$，与 (2) 矛盾。

## 回到子式

取 $a=d-k+1<d,\ s=r-q>0$。有 $j=n-s$。由[子式证明](minor.md)，末因子可取自 $T_{a,s}$，且需 $\nu_1\le N-1$。写 $t=N-n$，则

$$
n+q-2j=2s+q-n=g+t.
$$

故 (4) 给出 $g+t\le3$。要再排除 $g=2$，按几何分支的观察，把[子式恒等式 (5)](minor.md)右边的乘积重新分组。设 $L$ 为其中带交替号的括号，$u=i_{\{3,\ldots,k\}}\Theta_{I_1I_2}$，于是
$$
Q_1 L u=L\cdot(Q_1 u),\qquad Q_1u\in\mathfrak m^{q-1}H\cap H_{a,r-1}.
$$

因为 $L$ 的等变源在 $k$ 维含行列式因子，右侧能贡献 $S_\lambda$ 的 $Q_1u$ 分量必须有首行 $\mu_1\le N-1$。又因 $a<d$，

$$
N+g-2=2(r-1)-q\le\mu_1\le N-1 .
$$

所以 $g=1,\ \mu_1=N-1$，证毕。这个分拆可以与 (1) 的 $\nu$ 在同一非零复合中选取。具体先等变分裂 $T_{a,s}$，把 $u$ 按类型展开，再在每一项中把 $Q_1u$ 按类型展开。由于原投影不为零，其中至少一条路径非零。

此处的 $\mu$ 在[转置对应](veronese.md)下给出 $N-1=2p+q$ 维、物理次数 $p$ 的通用端点类。首行等号允许这个端点，不能用归纳假设消去它。同样，$g+t=2$ 时若较小奇维恰有强块，物理次数 $j$ 正是强块的最高层，单靠一般支撑也不能排除该零化子。
