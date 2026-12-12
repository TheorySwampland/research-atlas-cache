# 同号胶子首阶的行列式与截断界

取 [同号 Barnes 积分](barnes.md) 中恰有 $n\ge1$ 个正荷束缚态的子和，记为 $\mathcal W_{6,n}$，含所有荷、裸耦合幂 $q^{n^2}$ 及相同粒子的对称因子，$q=g^2$。对它作 [截断稿](sieve.md) 的 $J_h$ 操作。令

$$
\begin{aligned}
D_n(h)&=h^n\prod_{m=1}^{n-1}(h^2+4\pi^2m^2)^{n-m},&
C_n&=\prod_{j=0}^{n-1}\frac{j!}{(n+j)!},\\
F_{ij}(Y)&=\binom{i+j-2}{i-1}\operatorname{Li}_{i+j-1}(-Y),
&1&\le i,j\le n .
\end{aligned}
$$

则在双标度正室 $Y>0$ 有如下**含常数**的等式，

$$
\boxed{\displaystyle
 [q^{n^2}]J_h(\mathcal W_{6,n})
   =C_n D_n(h)\det F(Y).
}
\tag{1}
$$

首次可能达到最大长度的 $k=n^2$ 次变分确实达到长度 $n^2$。特别地，在这个子和上，[双标度稿](scaling.md) 的 $\Lambda^{n^2}$ 按该稿的全纯操作取值后，大 $Y$ 的 $\log^{n^2}Y$ 系数为 $(n^2)!\,C_n^2$。所以只按连续变分次数截断粒子数，$n\le\lfloor\sqrt{k}\rfloor$ 对所有平方数边界都是尖锐的。这个结论针对独立的 $n$ 粒子贡献，未排除同圈其它粒子数或规范化项与它相消。

## 原点留数

用截断稿的 $H(s)=\pi/\sin\pi s,\ c(s)=\pi\cot\pi s,\ R(s,t)$ 及 $A_a(s;h)$。令 $d_0=n(n-1)/2$，固定 $\Delta(s)=\det_{ij}(s_i^{j-1})=\prod_{i<j}(s_j-s_i)$。在首阶 $P=1$，没有额外的传播对数，余切行也没有附加幂。按该稿式 (1)、(5)，除整体 $(-1)^n/(n!)^2$ 和 $t$ 端积分外，先取

$$
\operatorname*{Res}_{s_1=\dots=s_n=0}
\frac{\Delta(s)\det_{ij} A_{j-1}(s_i;h)}{\prod_i s_i^n}\,
X^{\sum_i s_i}\prod_{i,j}R(s_i,t_j).
\tag{2}
$$

留数逐坐标取 $s_i^{-1}$ 系数。各 $A$ 在零点正则，行列式对 $s_i$ 交替，最低可能总次数为 $d_0$。其 $d_0$ 次项恰为

$$
 \Delta(s)\,K_n(h),\qquad
 K_n(h)=\det_{ij}\left([s^{i-1}] A_{j-1}(s;h)\right).
$$

这是因为取各行的 Taylor 项后，重复的次数给重复行，能达到 $d_0$ 的次数集合只能为 $0,\ldots,n-1$。在 (2) 的分子中须取总次数 $n(n-1)=2d_0$，另一份 $\Delta(s)$ 已占 $d_0$。所以相位及全部 $R$ 只取常数一。余下的系数为

$$
 [s_1^{n-1}\cdots s_n^{n-1}]\Delta(s)^2
  =(-1)^{d_0}n! .
$$

确实第一份的任意排列只和第二份的反向排列配对。故 (2) 等于 $(-1)^{d_0} n! K_n(h)$。

由截断稿式 (4)、(6)，$K_n$ 中第 $i,j$ 项的 $h$ 次数至多为 $i+j-1$，最高系数为 $1/(i+j-1)!$。因此 (1) 左端关于 $h$ 的次数至多为 $n^2$，由该稿式 (8) 的整除性，只须匹配 $h^{n^2}$。有

$$
 [h^{n^2}]K_n(h)=\det_{ij}\frac1{(i+j-1)!}
       =(-1)^{d_0} C_n .
$$

将第 $i$ 行乘 $(i+n-1)!$，第 $j$ 列即变为关于 $i$ 的首一多项式，次数 $n-j$。反转列后行列式为 $\prod_{j=0}^{n-1}j!$，给出上式。两个 $(-1)^{d_0}$ 相消。连同原始因子 $(-1)^n/(n!)^2$，此时 $h^{n^2}$ 系数是

$$
 \frac{(-1)^n C_n}{n!}
 \int\prod_i\left(\frac{dt_i}{2\pi i}
             \frac{Y^{t_i}H(t_i)}{t_i^n}\right)
        \Delta(t)\Delta(c(t)).
\tag{3}
$$

## 余下的 Mellin 积分

竖线取 $0<\Re t=d<1/2$ 向上。展开两个行列式并重标积分变量，(3) 的积分为 $n!\det M$，其中

$$
 r_i=n+1-i,\qquad
 M_{ij}=\int_{\Re t=d}\frac{dt}{2\pi i}\,
     \frac{Y^t H(t)c(t)^{j-1}}{t^{r_i}}.
$$

这里各行均有 $r_i\ge1$，余切在竖线上有界，余割指数衰减，故分项绝对收敛。先取 $0<Y<1$，右移至 $d+N$，余项随 $Y^N$ 衰减。闭向右是顺时针，因而取留数的负和。写 $t=m+\epsilon$，$m\ge1$，则 $H(t)=(-1)^m H(\epsilon)$，$c(t)=c(\epsilon)$。令

$$
 T_j(\epsilon)=Y^\epsilon\epsilon^j
        H(\epsilon)c(\epsilon)^{j-1},\qquad T_j(0)=1 .
$$

先展开 $(m+\epsilon)^{-r_i}$，再求和，得到

$$
 M_{ij}
 =-[\epsilon^{j-1}]\,T_j(\epsilon)
   \sum_{k\ge0}(-1)^k\binom{r_i+k-1}{k}
       \operatorname{Li}_{r_i+k}(-Y)\epsilon^k .
\tag{4}
$$

只用 $0\le k\le j-1$，整数极点的和在此区间绝对收敛。式 (4) 是矩阵分解 $M=K V$，其中

$$
 K_{ij}=(-1)^j\binom{r_i+j-2}{j-1}
               \operatorname{Li}_{r_i+j-1}(-Y),\qquad
 V_{kj}=[\epsilon^{j-k}]T_j(\epsilon)
       \quad(1\le k,j\le n).
$$

负次系数取零，故 $V$ 是对角为一的上三角矩阵。所有显式 $\log Y$ 和三角函数中的 $\pi^2$ 修正均在此消去，保留了完整的多对数值。提出第 $j$ 列的符号 $(-1)^j$ 后再反转行即得 $F$。于是

$$
 \det M=(-1)^{n(n+1)/2+d_0}\det F=(-1)^n\det F .
$$

它与 (3) 的 $(-1)^n$ 相消。再用 $D_n$ 首一，证得 (1)。两端在正 $Y$ 轴附近均解析，故结论延至全正轴。

## 非消失与长度

在 $Y>0$ 有矩表示

$$
 -F_{ij}(Y)=
 \frac1{(i-1)!(j-1)!}\int_0^\infty
         \frac{Y\,t^{i+j-2}}{e^t+Y}\,dt .
\tag{5}
$$

在 $0<Y<1$ 将分母展开为几何级数即可，随后沿正轴延拓。因右侧为正测度下单项式的 Gram 矩阵，$(-1)^n\det F(Y)>0$。小 $Y$ 时 $\det F(Y)=(-Y)^n+O(Y^{n+1})$，用到 Pascal 矩阵 $\binom{i+j-2}{i-1}$ 是单位下三角 Pascal 矩阵与其转置的乘积。

### 一个反序不变的词公式

还可给出整个行列式的纯词形式。记 $\ell=\log Y$，字母 $U'=-\log(1+Y)$，$H_w(Y)$ 表示沿正轴自零开始、从左到右积分的词。这里 $H_w$ 与 Mellin 积分中的余割 $H(t)$ 分开。令 $\gamma(t)=-\log(1+e^t)$。在 (5) 中以 $\ell-t$ 代替原积分变量，

$$
 F_{ij}(Y)=\int_{-\infty}^\ell
 \frac{(\ell-t)^{i-1}}{(i-1)!}
 \frac{(\ell-t)^{j-1}}{(j-1)!}\,d\gamma(t).
$$

再次展开行列式，两个 Vandermonde 相乘得到 $\Delta(t)^2$，其中 $\ell$ 平移和 $t$ 的负号都消去。按 $t_1<\dots<t_n$ 排序又抵消 $1/n!$，因此

$$
 \det F(Y)=
 \frac1{(\prod_{j=0}^{n-1}j!)^2}
 \int_{-\infty<t_1<\dots<t_n<\ell}
 \Delta(t)^2\prod_i d\gamma(t_i).
$$

记 $d_i=t_{i+1}-t_i$，展开

$$
 \prod_{1\le i<j\le n}(d_i+\dots+d_{j-1})^2
   =\sum_{\mathbf a}p_{\mathbf a}\prod_{i=1}^{n-1}d_i^{a_i}.
$$

每个 $d_i^{a_i}/a_i!$ 正是相邻两个 $U'$ 之间插入 $a_i$ 次 $d\log Y$ 的积分。故作为实际函数有

$$
\boxed{\displaystyle
 \det F(Y)=
 \sum_{\mathbf a}\frac{p_{\mathbf a}\prod_{i=1}^{n-1}a_i!}
                    {(\prod_{j=0}^{n-1} j!)^2}
 H_{U'\ell^{a_1}U'\cdots\ell^{a_{n-1}}U'}(Y).
}
\tag{6}
$$

当 $n=1$ 取单字母 $H_{U'}$。所有非零项的系数为正，$\sum_i a_i=n(n-1)$，相邻两个 $U'$ 之间至少有两个 $\ell$。反转相邻间距的次序保持该多项式不变，所以整个长度 $n^2$ 的张量在反序下不变。这个对称性只针对 (1) 中的行列式。

### 最高对数与符号

为直接判定变量长度，令 $\ell=\log Y\to+\infty$。在 (5) 置 $t=\ell s$，除去 $\ell^{i+j-1}$ 后，单项式所乘的因子 $1/(1+e^{\ell(s-1)})$ 几乎处处趋于区间 $0<s<1$ 的示性函数。对 $\ell\ge1$ 和 $s\ge1$ 可用 $e^{1-s}$ 控制该因子，故

$$
 \lim_{\ell\to+\infty}\frac{(-1)^n\det F(e^\ell)}{\ell^{n^2}}
 =\det_{ij}\frac1{(i-1)!(j-1)!(i+j-1)}
 =C_n .
$$

最后一步是 Cauchy 行列式。分子两份 Vandermonde 与提出的两组阶乘相消，余下 $\prod_{i,j}(i+j-1)^{-1}=C_n$。每个多对数是字母 $Y,1+Y$ 的迭代积分，行列式中每项总长至多 $n^2$。由上述非零最高对数可知其长度恰为 $n^2$，与正权常数的任何独立性假设无关。

按 [双标度稿式 (5)–(7)](scaling.md)，$k=n^2$ 时须将 (1) 的最高项乘 $(-1)^{n^2}(n^2)!$，再取全纯部分。式 (1) 已只依赖 $Y=W'$，故不受那一步形式对数代换影响。两个符号 $(-1)^{n^2}$ 和 $(-1)^n$ 相消，给出开头的正系数。若再按该稿式 (3) 反序并完成到实线，最高纯对数系数还乘 $2^{n^2}$，因为在该稿的 $U',B_0'$ 基中，$B_0'=\log W'-\log(1+W')$ 于无穷远赋值为零。只有 $U'$ 的纯重复词给最高次对数，反序不改它，完成时所有切口的 shuffle 重数和为 $2^{n^2}$。

例如 $n=1$ 时 (1) 为 $-h\log(1+Y)$，与截断稿一圈方向一致。$n=2$ 时为

$$
 \frac{h^2(h^2+4\pi^2)}{12}
 \left(2\operatorname{Li}_1(-Y)\operatorname{Li}_3(-Y)
                -\operatorname{Li}_2(-Y)^2\right).
$$

可单独复核两粒子的 $s$ 极点表达式，不用整除性。由截断稿式 (4)，此时

$$
 K_2(h)=
 \det\begin{pmatrix}
 h&h^2/2\\
 h^2/2&h^3/6-h\pi^2/3
 \end{pmatrix}
 =-\frac{D_2(h)}{12}.
$$

乘 $\Delta(s)^2$ 的留数 $-2$、原始因子 $1/4$ 和剩余 $t$ 积分 $2\det F$，正得上述结果。此例在一次整数圈完全消失，四次变分却达到最大长度。
