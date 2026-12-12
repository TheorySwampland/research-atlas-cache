# 反向总质量的典型衰减快于均值

ising-04，Lacia。题定三维最近邻临界零场无限自由态的实际切线在有限立方 $D$ 中给出白报告。采用[标记判别 (1)–(2)](separation.md)、[标记投影 (1)–(3)](entrance.md)、[正向演化](endpoint.md)和原 t13s [强观测剩余 (1)–(4)](../../20261211-tangent-uniqueness/box/noise.md)及其候选输入。注意 $m_t$ 在这里是反向密度的总质量。记
$$
        J_t=U_{t,0}1,\qquad r_t=C_t J_t,\qquad
                    m_t=\int_D k_t(z)\,dz .
$$
$s\le t$ 时 $m_s\ge m_t$。$\mathfrak M$ 对过去及标记位置 $x$ 的投影密度为 $r_t(B,x)$，参照为 $\gamma\otimes dx$。$\mathfrak M$ 有限非零，下文用它作概率时先按总质量归一。

## 结论

有某个 $\epsilon>0$ 使得在 $\mathfrak M$ 概率下同时有
$$
 \boxed{\qquad
         t^{1+\epsilon}m_t\longrightarrow0,\qquad
         t^{-\epsilon}r_t(B,x)\longrightarrow+\infty,\qquad
         t^{-1-\epsilon}J_t(B,x)\longrightarrow+\infty .
        \qquad}                                                     \tag{1}
$$
另一方面存在 $c>0$ 使
$$
          c\le \int t m_t\,d\mathfrak M\le |D|
                                          \qquad(t\text{ 充分大}).  \tag{2}
$$
故这些归一化的晚期方向不一致可积。若 $E\Subset D$ 有正体积并包含非空开集，则 (2) 的下盖可保留在 $x\in E$ 上，常数依赖 $E$。普通高斯与体积乘积下整数时刻 $r_j\to0$ 几乎处处，且 $J_t/t\to0$ 在该乘积测度下依概率成立。

## 证明

对 $E$ 用[标记检验 (2)](separation.md)，固定其 $J$。取 $t$ 大，选 $n$ 最大使 $2^{Jn}\le t/2$。记检验事件为 $\mathcal A$。有
$$
       \mathcal A\in\mathcal F_{t/2}\otimes\mathcal B(D),\qquad
       (\gamma\otimes dx)(\mathcal A)\le C_E t^{-\delta},
       \qquad
       \mathfrak M(\{x\in E\}\setminus\mathcal A)=o(1).
$$
由真实后验均值鞅的等距式，
$$
        \int_{t/2}^{t} E_\gamma\|C_s 1\|_2^2\,ds
                      \le E_\gamma C_{t/2}(1,1)\le2|D|/t .
$$
这里用真实报告除以精度估计常窗，或按[有限时段强收敛](entrance.md#有限时段上的导数)传格极限。$m_t$ 非增，故用[标记投影 (3)](entrance.md)，
$$
   \int_{\mathcal A} t m_t\,d\mathfrak M
       \le 2\int_{t/2}^t E_\gamma\int
                       \mathbf1_{\mathcal A}(B,x)(C_s1)(x)\,dx\,ds
       \le C(\gamma\otimes dx)(\mathcal A)^{1/2}.
$$
这给 (1) 的第一项，先限制 $x\in E$，任取 $0<\epsilon<\delta/2$。又对每个固定 $L>0$，
$$
        \mathfrak M(\mathcal A,\ r_t\le L t^\epsilon)
                    \le L t^\epsilon(\gamma\otimes dx)(\mathcal A),
$$
故有第二项。用可数内紧穷尽即可撤去 $E$ 的限制。按第三项的定义，$J_t(x)=1+\int_0^t r_s(x)\,ds$。对时间段 $[t/2,t]$，用第二项和 Fubini，$r_s\le L t^\epsilon$ 的时段占比依 $\mathfrak M$ 概率趋零。送固定 $L$ 至任意大，得第三项。这里对有限时间、空间的乘积零集可用标记的投影绝对连续性。

(2) 的上盖按[总质量 (2)](entrance.md)。下盖取 $0\le f\le1$ 非零光滑内窗，支在所选 $E$ 中。按非负性，
$$
        \int_{\{x\in E\}} t m_t\,d\mathfrak M
                             \ge t E_\gamma C_t(f,f) .
$$
后者在 $t\to\infty$ 有正下盖，按[强观测剩余 (1)、(3)–(4)](../../20261211-tangent-uniqueness/box/noise.md)。为核对极限次序，若有 $t_j\to\infty$ 违反下盖，对每个固定 $t_j$ 先取实现格宽的足够大分母 $R_j$，使固定后验方差传递误差乘 $t_j$ 至多 $1/j$，并使 $t_j/\chi_{R_j}\to0$。在格上取 $\lambda_j=t_j/\chi_{R_j}$，自然 $r_j$ 由 $\lambda_j\chi_{r_j}\asymp1$，$R_j/r_j\to\infty$。该稿的 $c(\lambda_j)\ge c_*$ 及 (4) 给出矛盾。若另乘固定正单位，相应地改精度即可。

最后 (2) 号标记检验沿子列也直接给 $\mathfrak M\perp\gamma\otimes dx$。整数时刻 $r_j$ 为非负鞅，其极限乘原参照测度在每个有限时段都受 $\mathfrak M$ 支配，故为零。对 $J_t/t$，固定整数 $j<t$，在 $\mathcal F_j$ 和 $x$ 条件下，后段 $(J_t-J_j)/t$ 的均值至多 $r_j$。先将 $r_j$ 限到小于任意小常数的事件，按 Markov 上盖大值概率，再令 $j$ 足够大、$t\to\infty$ 即得所称依概率收敛。

**限制。** (1) 在给出真正标记位置时成立。它不能单独识别路径边际关于 $\gamma$ 的正则部分，也没有给出对数时间求和所需的全序列几乎处处上盖。
