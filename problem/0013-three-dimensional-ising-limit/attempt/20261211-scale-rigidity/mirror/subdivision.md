# 分边保持奇次积的一腿符号

沿用 06 端[逆二点等价表 (1)、(4)](../../20261211-c4-06-exterior-response/inverse/equivalence.md)和[两端粘接 (2)–(5)](../../20261211-c4-06-exterior-response/inverse/glue.md)。有限零场自由二体铁磁图，所有键强有限。以下为候选推导，未独立通审上游。

记 $G=E[\sigma\sigma^\top]$，$D=G^{-1}$，对任意奇函数 $F$ 写
$$
                 b_i(F)=(D E[\sigma F])_i .
$$
一腿符号指 $b_i(\sigma_A)\le0$ 对指定的奇数站集 $A$ 和 $i\notin A$ 成立，$\sigma_A=\prod_{j\in A}\sigma_j$。允许重复指标时按奇偶约去。

## 结论

固定奇数 $d\ge3$。假定一张图在所有非负键强下都有逆二点的非对角元非正，且所有至多 $d$ 次的奇数积都有一腿符号。则将任一条边分成两段，仍对所有非负强度有这两条性质。也可以保留原边，再并联一条两步路。因而任意反复分边、加叶均可。对 $d=3$ 只需假设 06 端的四点一腿源荷非负及逆二点符号。

关键是新站作三次积的一枚标记时，必须投影到包含新站的全部一次空间。下面给出控制这个补偿项的定量式。

## 一条旧键的补偿

在原图的 $i,j$ 间单列一条键强 $L\ge0$，其余图记为 $0$，保留所有其它键，也可在 $i,j$ 间另有键。记
$$
 t=\tanh L,\qquad g=G_{ij},\qquad
 f=\frac{t}{1+t^2-2tg},\qquad p_\ell=-D_{i\ell}\quad(\ell\ne i).
$$
上游[两端粘接 (5)](../../20261211-c4-06-exterior-response/inverse/glue.md#超加性)给 $p_j\ge f$。具体地，单块去掉 $L$ 后的有效强度为 $s$，$\tanh(s+L)=g$。该稿的 $f_{s+L}(s+L)-f_{s+L}(s)=f_{s+L}(L)=f$。只需在旧图上把 $L$ 从零加回时的全部逆元非对角非正。

取任意偶自旋积 $W$，记 $c_{xy}=\operatorname{Cov}(\sigma_x\sigma_y,W)$，去掉该条键的量加上标 $0$。把该键从 $L$ 换成 $-L$ 后的平均记为 $E^-W$，不对负键图使用 GKS。则
$$
 \begin{aligned}
 b_i(\sigma_i W)-E^-W
   ={}& t\, b_i(\sigma_j W)
     -(1-tg)\sum_{\ell\ne i,j}p_\ell c^0_{i\ell}\\
     &-\frac{1-t^2}{1-tg}(p_j-f)c_{ij}
    \ \le\ t\, b_i(\sigma_j W).                                  \tag{1}
 \end{aligned}
$$
不要求 $W$ 的站与 $i,j$ 分离。两个余项的符号用的都是非负键图的 GKS。

确实，从现图退回零键只须乘 $(1-t\sigma_i\sigma_j)/(1-tg)$。再退一次或直接把键换成 $-L$，得到
$$
 E^0 W=EW-\frac{t c_{ij}}{1-tg},\qquad
 E^-W=EW-2f c_{ij},\qquad
 c^0_{ij}=\frac{1-t^2}{(1-tg)^2}c_{ij}.
$$
对 $i$ 行各列有
$$
 c_{i\ell}-t c_{j\ell}
  =(1-tg)c^0_{i\ell}
     -\frac{t}{1-tg}(G_{i\ell}-tG_{j\ell})c_{ij}.
$$
以 $D_{i\ell}$ 求和，左侧变为 $b_i(\sigma_i W)-EW-t b_i(\sigma_j W)$。右侧的第二项只余 $-t c_{ij}/(1-tg)$。分出 $\ell=j$ 后用 $2f-t/(1-tg)=f(1-t^2)/(1-tg)$ 即得 (1)。

## 插入新站

把 $L$ 换成 $i$ 到 $a$、$a$ 到 $j$ 两条键，双曲正切之积为 $t$。旧站边际不变。给出全部旧站时新站的均值为
$$
          M=u_i\sigma_i+u_j\sigma_j,\qquad u_i,u_j\ge0 .
$$
令 $\varepsilon=\sigma_a-M$。它与任何旧站函数正交，故旧站奇积对旧站的投影系数不变，对 $a$ 的系数为零。对含新站的 $\sigma_a W$，投向 $\varepsilon$ 的系数为
$$
       \frac{E[(1-M^2)W]}{E[1-M^2]}=E^-W.
$$
因为消去 $a$ 时在两端加入的因子正比于 $e^{L\sigma_i\sigma_j}$，条件方差 $1-M^2$ 正比于该因子的负二次幂。**这里要将 $L$ 变为 $-L$，仅删键会少一次补偿。**

回到原自旋坐标，若 $\widehat b$ 表示新图的系数，则
$$
 \begin{aligned}
 \widehat b_i(\sigma_a W)
        &=u_i\big(b_i(\sigma_i W)-E^-W\big)+u_j b_i(\sigma_j W)\\
        &\le (u_j+t u_i)b_i(\sigma_j W).                           \tag{2}
 \end{aligned}
$$
$j$ 行相同。其余旧站 $k$ 的系数直接为 $u_i b_k(\sigma_i W)+u_j b_k(\sigma_j W)$。若所考查行不在积中，这些右侧都由所设一腿符号定号。新图的逆二点符号由[三站粘接稿的分边准备](join.md#准备)得到。加叶时取一条键为零，也可直接用单邻站条件均值。

## 从一条缺边接回两个端点

设原图有一对不同站 $a,b$ 暂无直接键。令
$$
       B_{ik}=b_i(\sigma_a\sigma_b\sigma_k),\qquad
       H=V\setminus\{a,b\},\qquad B_H=B[H,H].
$$
假定 $B_H$ 非对角非正，$D[H,\{a,b\}]\le0$ 逐项成立。加任意直接键，双曲正切记为 $z\in[0,1)$，则
$$
 \boxed{\quad
 D_z[H,\{a,b\}]
     =(1+zG_{ab})(I+zB_H)^{-1}D[H,\{a,b\}]\ \le0 .
       \quad}                                                       \tag{3}
$$
的确，$G_z=G(I+zB)/(1+zG_{ab})$，而 $B$ 的 $a,b$ 两列恰为 $e_b,e_a$。矩阵 $B$ 是乘 $\sigma_a\sigma_b$ 再投影到一次空间的表示，在 $G$ 内积下为自伴压缩。因此 $B_H$ 的所有特征值都在 $[-1,1]$，由分块三角式得到。$I+zB_H$ 非对角非正且特征值均严格正，其逆逐项非负，可从足够大的常数对角减去逐项非负矩阵，按几何级数取逆。即得 (3)。

特别地，考虑一条边 $ab$ 的两端度数均至多三。删去它，再把 $a,b$ 串联消去或删叶。所得旧图若在所有强度有逆二点符号和三次一腿符号，便可按上文反向分边两次，得到 (3) 的前提。这里允许 $a,b$ 有共同邻点，平行边可并入。于是原图中两个端点各自与其余每站的逆元均非正。单独的 $ab$ 元也非正，由所引[两站粘接 (2)–(5)](../../20261211-c4-06-exterior-response/inverse/glue.md#单块的微分不等式)的单块论证，只用从零接回时端点对其余站的逆元非正和零键时的 $ab$ 逆元非正，即得 $-(D_z)_{ab}\ge\operatorname{arctanh}z$。

## 归纳范围

若已知至多 $n-1$ 站的所有图有逆二点符号，则至多 $n-2$ 站的所有图有三次一腿符号，见 06 端[弱三脚星](../../20261211-c4-06-exterior-response/inverse/equivalence.md#由逆矩阵符号到一腿源荷)。故最小站数的逆元反例中，一对违例站都不可能是与另一枚至多三度站相邻的三度站。该限制与最小**三正则**反例的限制不同。分拆高次站会增加站数；删去两个三度站、消去串联再加弱三脚星，独立圈数也可能上升。因此这里没有一般图的下降归纳。
