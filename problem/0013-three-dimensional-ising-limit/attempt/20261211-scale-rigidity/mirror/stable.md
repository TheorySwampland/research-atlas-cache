# 单枚外首根极限的最低磁阶至多四

本页研究[周期稿](cycle.md)一份双向三次相容响应的额外表示。只对**单枚**正窗首根归一极限使用以下稳定性；不能把[碰撞稿](collision.md)中允许的非负组合直接代入。采用 09 端[差窗模比较](../../20261211-ising-c4-09/cosine/difference.md)及[严格配对](../../20261211-ising-c4-09/cosine/strict.md)、本端[最低阶符号](mixed.md)和 t13s 的[热秩一][rank]、[磁幂][power]、[热荷][charge]。以下均为候选推导。

## 额外前提与结论

$X$ 为按轴距一二点归一的实际切线，$0\ne H\in\mathcal N_X$。假设存在实际切线 $X_i\to X$、各自的一枚非负光滑紧支首根窗 $v_i$ 和常数 $a_i>0$，使
$$
            a_i E[\cos X_i(v_i)\,F_i]\ \longrightarrow H(F)         \tag{1}
$$
对全部固定局部有界连续磁柱成立，并且在每个固定球上 $a_i\cos X_i(v_i)$ 给定该球资料后的条件均值有一致二次上盖。$F_i$ 取相同物理窗。允许 $v_i$ 支撑全部逃向远处。无需切线自身有尺度律。

令 $n$ 为 $H$ 在磁多项式上首次非零的次数，记
$$
       Q(f)=(-1)^{n/2}H(X(f)^n),\qquad
       Q(f_1,\ldots,f_n)=(-1)^{n/2}H\left(\prod_j X(f_j)\right).
$$
则
$$
                   \boxed{\qquad n=2\quad\text{或}\quad n=4.\qquad} \tag{2}
$$
在四次情形，让 $l_X(r)$ 取[标量稿 (3)](scalar.md)的热尺度，$g_X(r)=\sqrt{E X(0)X(r e_1)}$。记 $f_r(x)=r^{-3}f(x/r)$，$f$ 固定为任一光滑紧支概率窗。还有
$$
     \boxed{\qquad
       Q(f_r)\le C_{H,f}\,[g_X(r)^2 l_X(r)]^3
                                   \qquad(0<r\le1).\qquad}         \tag{3}
$$
相应地若 $X$ 有尺度维数 $\Delta$，热尺度 $l_X(r)=r^{\Delta_{\rm th}}$，且 $H$ 恰为三次齐次，则
$$
                       \Delta_{\rm th}\le 1+\tfrac23\Delta .       \tag{4}
$$
这里 $H$ 恰为三次指作用于 $X(f_r)/g_X(r)$ 的同一柱函数时给出 $r^3$ 倍。未证明 (1) 对所需响应必然成立，也没有假设任何数值临界指数。

## 源变量的稳定性

由 (1) 及二次上盖，在各固定球上的余弦锥中 $H$ 取非负值。严谨地说，先对落在首根前的非负窗作检验，它在 $X_i$ 上最终也落在首根前，09 端的配对给非负，传极限再到端点。由[最低阶符号](mixed.md)，$Q$ 在独立非负槽上非负，且 $Q(f)>0$ 对任何非零非负 $f$ 成立。此处用[分离点解析性](infinity.md)排除在一个开球中消失的最低核。

取任意有限表的非零非负紧支光滑窗 $f_j$。则
$$
         Q\left(\sum_j z_j f_j\right)\ne0
                              \quad(\Re z_j>0\ \text{逐个成立}).    \tag{5}
$$
先写 $w=\sum_j z_j f_j$，限制 $0<\Re z_j<\epsilon$，$\epsilon$ 足够小以使所有 $X_i$ 上的 $\Re w$ 处在首根前。取
$$
              P_{i,\pm}(z)=M_i(v_i\pm w),\quad
                         M_i(v)=E e^{i X_i(v)} .
$$
采用[碰撞稿](collision.md)中条带的同一证明。分母 $P_{i,-}$ 无零，且 $|P_{i,+}|<|P_{i,-}|$。确实先缩小 $v_i$，以 $\Im w$ 为实背景，分子背景反号不影响模。到首根时用 Hurwitz 和最大模原理，实正参数处由严格版取严。可写成多变量结论，因为局部一致收敛的无零族之极限若有零，可限制到经过该点且极限不恒零的一条复线上矛盾。于是
$$
         a_i E[\cos X_i(v_i)\cos X_i(w)]
                         =\tfrac{a_i}2(P_{i,+}+P_{i,-})
$$
无零。由 (1) 的局部二次上盖、Wick 及指数矩，该族在复紧集一致有界，极限为 $H(\cos X(w))$；对有限表的实参数先用 (1)，再按局部正规性及唯一性延拓。极限非恒零，所以同一域无零。最后把 $w$ 换成 $t w$，除以 $t^n/n!$，$t\downarrow0$ 即得 (5)，在右半平面乘积内每个紧盒均可用。

## 正窗的平移平均

固定非负非零 $f,g$。由齐次性和 (5)，多项式 $Q(f+z g)$ 的全部零点均为负实数。事实上任何不在闭负实轴上的复数都可表示成两个实部严格正的复数之比。故有
$$
           Q(s f+t g)=Q(f)\prod_{j=1}^n(s+\lambda_j t),
                          \quad\lambda_j>0 .
$$
几何均值凹性给 $Q^{1/n}$ 在非负窗上凹。由平移不变性，对任意非负紧支光滑概率密度 $\rho$ 得
$$
                         Q(f*\rho_R)\ge Q(f)>0 .                  \tag{6}
$$
先对有限正平均，再用光滑窗的连续性。另一方面该卷积支撑在半径 $O(R)$ 的球中，密度 $O(R^{-3})$。按[双向三次上盖](cycle.md)和二点积分，
$$
           Q(f*\rho_R)\le C R^3 E|X(f*\rho_R)|^n
                         \le C' R^3 g_X(R)^n
                         \le C'' R^{3-n\alpha},\qquad R\ge1 ,
$$
其中 $\alpha>1/2$。这和 (6) 排除 $n\ge6$，故有 (2)。

## 四次时压缩一簇

取 $n=4$，记 $p=f_r$。选固定非负非零光滑窗 $u$ 与所有小 $r$ 的 $p$ 有固定正距。把二元多项式写成
$$
                  Q(u+z p)=Q(u)\prod_{j=1}^4(1+\lambda_j z).
$$
有
$$
 \begin{split}
    \sum_j\lambda_j&=4 Q(u,u,u,p)/Q(u)\le C,\\
    \sum_{j<k}\lambda_j\lambda_k
                   &=6 Q(u,u,p,p)/Q(u)
                                      \le C g_X(r)^2 l_X(r).       \tag{7}
 \end{split}
$$
第一项只涉及一枚小窗，固定大球上的一次矩上盖不足以直接控制，改用 $H$ 的更外层有界代表再将这一小窗传到固定距离，用[磁点代表][point]。第二项先将 $X(p)^2$ 减去自身均值，无损因为 $H(X(u)^2)=0$。同样在外部有界代表下，由 t13s 的[任意偶投影][even]将中心化平方传到固定距离，代价 $C E X(p)^2\,l_X(r)$。这里热因子就是 $l_X(r)$，由[热定标][charge]式 (2)、(4) 和[准乘][product]将原格 $P(sr,s)$ 换算得到，$s$ 为送向切线的宽度。先固定 $r$ 传到切线，再用支撑分离与一次矩稠密性。

且可以使第一项的和有严格正下盖。以小窗中心为零，选离零且互异的三点，使最低分离核在它们及零处严格为正。这由翻号、平移、最低阶逐槽非负和不恒零保证。取 $u$ 是包住这三点的三个小正窗之和，只留其中三处互异小窗的交叉项即可，余项按 (1) 引出的最低阶符号非负。按分离核连续性，$Q(u,u,u,p)$ 在小 $r$ 上有正下界。

将 $\lambda_j$ 从大到小排。故 $\lambda_1$ 上下均有正界，而 $\lambda_2+\lambda_3+\lambda_4\le C g_X(r)^2 l_X(r)$。取乘积即得 (3)。不够小的 $r$ 调整常数。齐次时左边为 $r^{3-4\Delta}Q(f)$，右边为常数乘 $r^{3\Delta_{\rm th}-6\Delta}$，比较小半径得 (4)。

[rank]: ../../20261211-tangent-uniqueness/thermal/rank.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[charge]: ../../20261211-tangent-uniqueness/thermal/charge.md
[point]: ../../20261211-conformal-locality/local/point.md
[even]: ../../20261211-tangent-uniqueness/thermal/even.md
[product]: ../../20261211-tangent-uniqueness/thermal/product.md
