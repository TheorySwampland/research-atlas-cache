# 放大一个相位到达半圈的无源球

Lacia，ising-max-09。候选。采用[单位球比较 (1)–(4)](radius.md)、[两色实标 (3)–(5)](color.md)、04 [固定强度合并 (1)–(4)](../../20261211-scale-information/potential/merge.md)及[带底面硬壁 (1)–(5)](../../20261211-scale-information/potential/base.md)（07e36a2a）。01 内向估计和位移公式沿用[单相位稿](phase.md)及[实场屏稿](inner.md)的版本。无源指没有虚角，零场格律及模型参数均不变。

## 一个反面产生的整组试验

仍是题定三维最近邻单位耦合、精确临界、零场、无限体积自由原格。令 $g_s^2=G(0,se_1)$，站表的 $q,H,N$ 与[内向稿](inner.md)一致。考虑下列可能性。

* 有一列非负有限角表，严格在首根前，支在 $Q_{R/8}(0)$，$R\to\infty$，$\Phi_{\partial Q_{R/4}}\to\infty$，而 $R/6\le |i|_\infty\le R/2$ 上的格单位 $q_i$ 一致趋零。

实际切线上若[单相位稿 (8)](phase.md) 无统一上盖，便有此种列。每行先选一个固定严格退步和足够晚的实现格，按需要在支撑和壁之间留固定取整余宽。该行无源区的 $q_i$ 在格单位趋零来自单点预测。下文所有结论只以此可能性为前提。

则可选平移、缩小角表的剂量和整数 $s\to\infty$，得到一列非负有限表 $u$，使对每个固定 $L\ge 2$，在充分晚的行有
$$
 \boxed{\begin{gathered}
       Q_{10Ls}(0)\text{ 无源},\qquad \Phi_{Q_s(0)}(u)=\pi ,\\
       \sup_{z\in Q_{8Ls}(0)}\Phi_{Q_{\lfloor s/2\rfloor}(z)}(u)\le\pi,
         \qquad \sup_{i\in Q_{8Ls}(0)}q_i(u)=o(1).
 \end{gathered}}                                                   \tag{1}
$$
$L$ 增大时不更换剂量或中心。写 $g=g_s$，$U=1+q_0(u)/g$。存在模型常数 $C,P$ 使
$$
 \boxed{\begin{aligned}
      (C L^P)^{-1} U\ \le\ 1+q_i/g&\le C L^P U
                                &&(i\in Q_{4Ls}),\\
             0\le H_{ij} &\le C L^P g^2 U &&(i,j\in Q_{4Ls}),\\
             \Phi_{Q_{Ls}}&\le C L^2\log(2L),\\
             \log(N(Q_{Ls})/U)&\le C L^2\log^2(2L).
 \end{aligned}}                                                    \tag{2}
$$
这些上盖和首行下盖对每一 $0\le w\le u$ 亦有效，以自己的 $U$ 计价。另一方面在 $u$ 本身，对任意预定 $p>0$ 有
$$
           \boxed{\qquad N(Q_{Ls})/U\ \ge c_p L^p
                       \qquad(L\ge L_p).\qquad}                   \tag{3}
$$
这里及下文各式的次序是先给 $L$，再取充分晚的行。$L$ 也可沿对角列充分慢地趋无穷。

### 选球

在 $R/5<|i|_\infty<2R/5$ 中取中心 $z$，令 $D(z)$ 是离这个开环补集的距离。对每个半宽整数 $k\ge1$、$\Phi_{Q_k(z)}\ge\pi$ 的球，使 $D(z)/k$ 尽量大。这个最大值趋无穷。否则沿一子列有固定上界，可在目标壁和内源之间取一张固定比例厚环，完全位于开环内且距补集有正比例余量。用固定有限个充分小的正比例球就能覆盖，每球相位低于 $\pi$。由 04 带底面硬壁 (1)，目标壁相位有统一上盖，矛盾。

将最大值处平移到原点，取 $s=k$。由小格磁化趋零，$s$ 必趋无穷，因固定大小的球可单站覆盖，见[启动 (4)](../rank/start.md)（71cd759d）。任何距此中心 $8Ls$ 以内的站 $z'$ 的 $D$ 至少为原距离的 $3/4$，故半宽 $\lfloor s/2\rfloor$ 的球相位小于 $\pi$。从零沿原角表增加到中心球相位首次等于 $\pi$，由提升连续和相位单调即得 (1)。所选开环的内界严格小于目标壁半径，选取内侧厚环时例如可取 $[0.21R,0.23R]$。

### 两点与短路径

对 $Q_{4Ls}$ 内任意两点，在盒内用长至多 $C L$ 的折线路径，每步至多 $s/80$。使用[单位球 (4)](radius.md)，其中单位半宽取 $\lfloor s/24\rfloor$，八倍半宽仍小于 $s/2$。二点根只差固定倍。得到 (2) 前两行，可增大 $P$。这一处的多项式费用不依赖下一步的硬壁费用。

### 用宽度为一个单位的层

只在半宽 $Ls$ 外厚约 $s$ 的一层加实场。取
$$
        W=Q_{(L+2)s}\setminus Q_{(L+1)s},\qquad
        b=\frac{\mathbf1_W}{(Ls)^3 g_{Ls}},\qquad
        L_b(t)=\log\frac{Z(t b+i u)}{Z(t b)M(u)} .
$$
取整照旧。$G_{bb}\le C$。用 $O(L^2)$ 个单独相位至多 $\pi$ 的半宽 $s/2$ 小球覆盖 $W$，由 04 合并 (1) 和两色实标 (4) 得
$$
   \phi_b(t)\le C L^2(1+\log t),\qquad
   0\le\Re L_b(t')-\Re L_b(t)
      \le C L^2\log(t'/t)(1+\log t')\quad(t'\ge t\ge1).            \tag{4}
$$
这里的 $\phi_b(t)$ 是 $\Im L_b(t)$。

为说明 04 带底面证明中薄层的尺度依赖，取 $h=t b,\ t\ge0$，同该稿 (2) 记 $N_h(S)$ 为用实场 $h$ 倾斜后壁条件值的最大模除以不钉时的模。$W$ 的靠源三分之一中取一张中壁 $S$。沿该稿 (3) 向源走，壁间距为 $c 2^{-j}s$。在中间一半另加实场 $t_j b$ 的限制，取
$$
 \begin{gathered}
       D=L^2,\qquad A_0=1+\log(2+t)+\log(2L),\\
       k_j=A D(A_0+j),\qquad
         t_j=C_0 (L\,2^j k_j)^4 .
 \end{gathered}
$$
$A,C_0$ 是足够大的常数。在 $2^j k_j\le c_0 s$ 时，以 $r\asymp c' 2^{-j}s/k_j$ 为粗尺度，该实场乘 $r^3g_r$ 至少是固定正数，因 $g_r/g_{Ls}\gtrsim1$。横截面至多 $C(L2^j k_j)^2$ 个粗胞，故 t13s [强正场 (12) 及其后](../../20261211-tangent-uniqueness/entropy/mass.md#粗格路径和端点)（176765b9）给同一 $e^{-c k_j}$ 的图样相对价，允许已有非负实场。首次 $2^j k_j>c_0 s$ 时，$(t+t_j)b$ 的每站值至少 $c C_0 Ls/g_{Ls}$，可用全正概率至少 $3/4$ 的末层。

在上述 $h$ 下按同一条件函数递推，$\log(t+t_j)\le C(A_0+j+\log A)$。由 (4) 的二次对数界，展开后用 $c\sum_{i<j}k_i$ 吸收增长，固定 $A$ 足够大，得到
$$
 \begin{aligned}
   \log N_h(S)&\le C D A_0^2 &&(t\ge1),\\
   \log N(S)&\le\Re L_b(1)+C L^2\log^2(2L) &&(t=0).
 \end{aligned}                                                     \tag{5}
$$
$t=0$ 的每一层都只一次付同一 $\Re L_b(1)$，因递推是和。再令 $t=C_1(2L)^{24}$，在 $W$ 远离源的三分之一用原实场。可取粗尺度 $r\asymp c' Ls/t^{1/4}$，跨越代价 $C\exp(-c t^{1/4}/L)$，横截面因子可吸收。此处 $L$ 先固定，$s$ 充分大。与 (5) 首行的乘积小于 $1/2$，同 04 带底面 (5) 在所有退步上得到相位差至多 $\pi/2$。由相位单调和 (4)，$\Phi_{Q_{Ls}}\le C L^2\log(2L)$。给定更外一层即可读内盒的条件消息，故 $N(Q_{Ls})\le N(S)$。

### 只有一枚外根需付 $U$

由 (2) 前两行和 $g|b|$ 在 $L$ 的两固定幂之间，记 $Q=q_b$，有
$$
       1+Q\le C L^{C} U,\qquad
       U\le C L^{C}(1+Q),\qquad
       H_{bb}\le C L^C (1+Q).
$$
对 $b$ 用[内向实场屏 (4)](inner.md)，该式的证明只用强度一的相位上盖 $C L^2$。以 $c_j$ 表 $M(u+z b)$ 的正倒根。有 $k\le C L^2$，$c_{k+1}\le1$，$c_1\le Q+C L^2$、$c_2\le C L^C$。按[可见根 (1)](visible.md)（d09b7da1）
$$
                   \Re L_b(1)\le \log U+C L^2\log(2L).
$$
和 (5) 给出 (2) 末行。没有在 $L$ 变大时统一使用某个不知增长率的 $C_B$。

### 任意幂的反向估计

由 01 [内向 (4)–(5)](../../20261211-c4-01-dilation-order/rank/inward.md)（c5b2b5a4）对 $s\ll l\ll Ls$，
$$
  \left| A_{Q_s}(+)-1-i q_0 \ell_{Q_s}(+)\right|
         \le C\frac{g_l}{g_s}(s/l)^\gamma N(Q_l),\qquad
   N(Q_l)\le C_p\left[1+q_0/g_l+(l/(Ls))^{2p} N(Q_{Ls})\right] .
$$
$A_D=E[e^{i\sigma(u)}\mid\sigma_D]/M(u)$，$\ell_{Q_s}(+)$ 为全正图样的零场远端系数。由 (1) 左式中 $A_{Q_s}(+)$ 是负实数，模为 $N(Q_s)$。由内点预测 $q_0\le C g_s N(Q_s)$，所以左侧至少 $c U$。取 $l=\lfloor\sqrt L\,s\rfloor$，右侧的一次项至多 $C_p L^{-\gamma/2} U$，充分大 $L$ 时吸收。得 (3)。

## 每个固定阶只付多项式

对任意 $a\ge0$，支在 $Q_{4Ls}$，满足 $g|a|\le1,\ G_{aa}\le1$。对每个固定 $m\ge1$ 有
$$
  \boxed{\qquad
    \left|\frac{E[\sigma(a)^m e^{i\sigma(u)}]}{M(u)U}\right|
                            \le C_m L^{C m} .
  \qquad}                                                         \tag{6}
$$
同阶任意多窗混合按非负极化得到，对有号窗可要求绝对值满足上述条件。证明只用 (2) 前两行。

用 01 [两窗 (5)](../../20261211-c4-01-dilation-order/rank/block.md)及[位移 (1) 证明](../../20261211-c4-01-dilation-order/rank/schur.md)（c5b2b5a4）。在稳定多项式近似中
$$
  M(u+z a)/M(u)\ \text{由}\ \det(I-z(E+B))\ \text{逼近},
        \quad B\succeq0,\quad \operatorname{tr}B\to q_a,
        \quad\|E\|_{\rm HS}^2\to G_{aa},\quad \operatorname{tr}E=0.
$$
$\operatorname{tr}(E+B)^2\to G_{aa}+q_a^2-H_{aa}$。因此若 $b_1$ 是 $B$ 最大本征值，
$$
  (\operatorname{tr} B)(\operatorname{tr}B-b_1)
       \le (\operatorname{tr}B)^2-\operatorname{tr}B^2
                      \le H_{aa}+2\|E\|\operatorname{tr} B+o(1).
$$
$q_a\le C L^P U$。又 $H_{aa}\le C L^{C}(1+q_a)$，因为 (2) 前两行给 $H_{aa}\le C L^P U (g|a|)^2$ 和 $U g |a|\le C L^P(q_a+g|a|)$。当 $q_a\le1$ 时直接用迹，否则除去 $q_a$。故 $\limsup(\operatorname{tr}B-b_1)\le C L^{C}$。

将 $B$ 的首模保留作一次项，余下矩阵 $E+B_{\rm tail}$ 有迹和 Hilbert–Schmidt 范数至多 $C L^C$。在 $|z|=c L^{-C}$ 上相应行列式模有固定上盖，因对数级数的二次及以上项由平方迹控制。逆矩阵范数至多二。由秩一行列式公式，原行列式的模至多 $C(1+|z| b_1)$，取极限后至多 $C U$，可预先增大半径指数。Cauchy 估计得 (6)。极化时将非负小窗的和除以 $m$ 再使用，$G$ 的 Cauchy 不等式保证条件。

因此若反面成立，在同一剂量、同一单位下，每一个固定阶磁场矩只需多项式增长，而整壁条件振幅必须超出全部固定幂。这里没有由逐阶增长推出整壁增长。特别是 (6) 的次数随 $m$ 增大，(2) 的面积对数上盖也和 (3) 相容。
