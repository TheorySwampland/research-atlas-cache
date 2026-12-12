# 任意虚部下实场的模比较

取有限零场铁磁 Ising 图 $G$，所有键有限。写
$$
 Z(z)=E_0 e^{z\cdot\sigma},\quad
 m(h)=\nabla\log Z(h),\quad a(z)=\nabla\log Z(z),\quad
 B(h;v)=\frac{|Z(h+\mathrm i v)|}{Z(h)} .
$$
$h,b,v$ 都是实向量，虚部 $v$ 可以任意有号，不要求在首根以前。结论为
$$
      \boxed{\quad h\ge |b|\quad\Longrightarrow\quad
                   B(h;v)\ge B(b;v).\quad}                       \tag{1}
$$
还在 $h\ge0$ 且配分非零时，有
$$
    \boxed{\quad \Re a_j(h+\mathrm i v)\ge m_j(h).\quad}            \tag{2}
$$
这是 [tube](../tube.md) 及[差窗比较](../cosine/difference.md)中极大值方法的另一用法。此处不比较任意有号实背景与零场的模。输入为多变量 Lee–Yang、FKG 正关联与严格单站影响。未用三维临界性。

## 预备

只需在正键连通图证明各结论，否则按分量相乘或逐个坐标看所在分量。连通图上若 $h\ge0$ 且至少一站为正，则 $Z(h+\mathrm i v)\ne0$。可用 [tube 的有限图输入](../tube.md#有限图输入) 中由严格正实部开始的删站归纳。任一固定站为正后，余图每个分量都得到至少一枚严格正实场。

还需任意环面零点的正则性。令 $M(v)=Z(\mathrm i v)$。若 $M(v_*)=0$，则 $\partial_j M(v_*)$ **每一项非零且全部同号**。确实，固定站 $j$ 为正所得条件配分的模等于
$$
             \sqrt{M(v_*)^2+(\partial_j M(v_*))^2}
$$
且不为零。记 $p_j=-\partial_j M(v_*)$，则 $\partial_{z_j}Z(\mathrm i v_*)=\mathrm i p_j$。对任意逐项严格正的 $u$，相邻的 $\mathrm i v_*+t u$ 上 $\Re a_j\ge0$。这一弱结论直接由严格正实部 Lee–Yang 给出，固定其它场时，关于 $z_j$ 的配分为 $A e^{z_j}+D e^{-z_j}$，且 $|D/A|\le1$。若 $p\cdot u\ne0$，将 $t a_j$ 在 $t\downarrow0$ 取极限，得 $p_j/(p\cdot u)\ge0$。择一枚这样的 $u$ 即得同号。

严格单站影响为 $\partial_{h_k} m_j(h)>0$，适用于任意有限实场及同一正键分量中的 $j,k$。取二者间的最短正键路径，给定路径外自旋后，路径是无弦铁磁链，有限实场下端点协方差严格正。两条件均值都是路径外自旋的递增函数，故由 FKG 和全协方差公式得到结论。单站情形直接用正方差。

## 删站归纳

按总站数归纳，空图显然。假设 (1) 已对所有更小图成立。先证明 (2)。固定 $j$，$D=G-j$，$J$ 表从 $j$ 到余图的非负键表。在 $h\ge0$ 时，$h_{\hat j}+J\ge|h_{\hat j}-J|$。由余图 (1)，有
$$
 w=e^{-2(h_j+\mathrm i v_j)}
     \frac{Z_D(h_{\hat j}-J+\mathrm i v_{\hat j})}
          {Z_D(h_{\hat j}+J+\mathrm i v_{\hat j})},
 \qquad |w|\le r=e^{-2h_j}\frac{Z_D(h_{\hat j}-J)}{Z_D(h_{\hat j}+J)}
                            =\frac{1-m_j(h)}{1+m_j(h)}\le1 .
$$
分母由连通图的严格正实部条件非零。若总配分非零，则
$$
    \Re a_j=\Re\frac{1-w}{1+w}
         =\frac{1-|w|^2}{|1+w|^2}
         \ge\frac{1-|w|}{1+|w|}\ge m_j(h).                         \tag{3}
$$
尤其 $h_j>0$ 时，$r<1$，(3) 若取等必有 $w=r$，故 $a_j=m_j(h)$ 为实数。单站图也按空余图适用。

对非负实场，$\partial_{h_j}\log B=\Re a_j-m_j\ge0$，所以 $B$ 逐坐标非减，零场端点由连续性补入。对 (1) 只须证明 $b=s h$，其中 $s_j=\pm1$ 逐站选择。若符号在正支撑上恒定，则由整体翻号对称和复共轭得等号。

## 实场无穷与零场端

紧化 $h\in[0,\infty]^V$，$v$ 取模 $2\pi$ 的紧环面。两份 $B$ 都能连续到钉定边界，这是把配分归一为有限个构型相位的实概率平均所得。若一站或多站 $h_i=+\infty$，正侧钉正，另一侧各钉 $s_i$。余图实场 $h'$ 逐项盖住 $|b'|$，因为 $J\ge0$。由余图 (1) 比较成立，且正侧的 $B$ 严格正，因为每个余图分量接到正钉或余图为空。

若 $h\to0$，则在 $h\ne0$ 时有
$$
                     \limsup B(sh;v)/B(h;v)\le1                     \tag{4}
$$
且允许 $v$ 同时变化。只需抽取 $v\to v_*$。若 $M(v_*)\ne0$，比值趋一。否则由环面正则性，$p(v)=-\nabla M(v)$ 的全部分量在该邻域同号且绝对值有正下界。用
$$
       Z(h+\mathrm i v)=M(v)+\mathrm i p(v)\cdot h+O(|h|^2),
             \qquad Z(h)=1+O(|h|^2)
$$
和 $sh$ 的对应式。正侧一次式的模至少为 $c(|M(v)|+|h|)$，另一侧一次式的模不超过它。两份余项除以正侧的模均趋零，故 (4) 成立。这个论证允许根的阶次在不同连通分量中重合，因为此时已先按分量约化。

## 极大点

反设 $B(sh;v)>B(h;v)$。由上段，取到一个比值大于一的全局最大点，且可取其中使 $h$ 非零坐标数最少者。这里保持符号表 $s$ 不变。两份 $B$ 均正，$h$ 有限非零，正支撑上有两种符号。写
$$
   L=\log B(sh;v)-\log B(h;v),\qquad
   x+\mathrm i y=a(h+\mathrm i v),\quad x'+\mathrm i y'=a(sh+\mathrm i v),
       \quad m=m(h),\quad m'=m(sh).
$$
关于全体 $v$ 的一阶极值条件给 $y'=y$。固定 $h_i>0$，一阶实场条件和 (3) 给
$$
           \delta_i=x_i-m_i=s_i(x'_i-m'_i)\ge0 .
$$
由自旋平方为一，$\partial_i^2\log Z=1-a_i^2$。故
$$
   0\ge \partial_{h_i}^2 L
        =x_i^2-(x'_i)^2+(m'_i)^2-m_i^2
        =2\delta_i(m_i-s_i m'_i).                                  \tag{5}
$$
$h\ge s_i(sh)$，且在异号正支撑处不等。由严格影响及奇性，$m_i>s_i m'_i$，所以 $\delta_i=0$。按 (3) 的等号情形 $a_i=m_i$，再由 $y'_i=y_i$ 及一阶实场条件有 $a'_i=m'_i$。

任一复场上有 $Z(z+t e_i)/Z(z)=\cosh t+a_i(z)\sinh t$。因两侧复磁化各等于自身的实场磁化，各自的 $B$ 都在改变第 $i$ 个实场时恒定。特别可将 $h_i$ 取零而仍保持正的最大差，矛盾。由此证明 (1)，站数归纳完成。

## 补充范围

在 $m_j(h)>0$ 时，(3) 还给
$$
        \Re a_j(h+\mathrm i v)\le |a_j(h+\mathrm i v)|\le 1/m_j(h).
                                                                    \tag{6}
$$
零场下的任意纯虚非零配分处，令 $h=\epsilon e_i$，(2) 对 $\epsilon\downarrow0$ 给
$$
       \partial_i\partial_j\log Z(\mathrm i v)\ge G_{ij}
                      \qquad\text{逐项成立}.                        \tag{7}
$$
这里导数取复磁场变量。若把 (7) 改成矩阵半正定序则错误。两站耦合 $\tanh J=\rho\in(0,1)$，取足够小 $v_2>0$，令 $\tan v_1=-\rho\tan v_2$。此时 $a_1(\mathrm i v)=0$，所以差矩阵第一对角为零。非对角为 $\rho/M(v)^2-\rho>0$，由两站特征函数直接求导即得。因此 (7) 没有取代 [tube (4)](../tube.md) 的正虚窗半正定结论。

所有涉及固定有限站表的 (1) 可按自由耗尽传至无限格。对实际磁切线，在固定的光滑实窗 $h\ge |b|$ 及任意实虚窗 $v$ 下，(1) 亦可经格胞积分与混合矩、指数矩传递。见[格极限稿](../../20261211-critical-magnetic-path/paper/field.tex)。这些传递不要求极限虚窗在首根之前。
