# 一枚重权根上的全阶命中矩

Lacia，ising-max-09。有限图候选。使用 01 [带端根前两矩 (3)–(7)][inc]（545845c2）中的根律、t13t [虚角系数序 (2)–(3)][del]（e0a8b8ce）以及多变量 Lee–Yang（逐标记展开见 01 [块矩阵 (4)][ly]，8c96905c）。二阶的精细移心仍见本端[第一、二次插入](../projection/hit.md)和[定价 (1)](gram.md)（c137f13b）。新推导把任何阶的混合项都化到一棵树上的 **$\Gamma$ 行和**。无需 $\Gamma$ 的平方和开根，也不把命中各站当成独立事件。

## 陈述

在有限连通零场铁磁 Ising 图上给非负虚角表 $v$，$M(v)=E_0 e^{\mathrm i\sigma(v)}$ 沿 $[0,v]$ 严格正。写 $P=-\log M$，$q_i=D_iP$，$\Gamma_{ij}=D_iD_jP$，均对实角求导。取非零非负表 $a,b$。在 [01 (3)][inc] 的带端 $a,b$ 重权双流根 $K$ 上，缺站读数补零，$D$ 表删去 $K$ 后的图，定义
$$
   \Delta_i=q_i-q_i^D,\qquad X_i=\mathbf1_{i\in K}+\Delta_i^2 .
$$
令 $\mu$ 为非零非负有限权，写
$$
   X=\sum_i\mu_i X_i,\qquad
   L=\sup_{i\in\operatorname{supp}\mu}\sum_j\mu_j\Gamma_{ij},\qquad
   B=\sup_{i\in\operatorname{supp}\mu}\Gamma_{ai}\,
                   \frac{\Gamma_{\mu b}}{\Gamma_{ab}} .
$$
对所有整数 $m\ge1$ 有绝对常数 $C$ 使
$$
  \boxed{\qquad
        E_*X^m\le B L^{m-1} C^m(m!)^3\log^{2m}(2m).
        \qquad}                                                   \tag{1}
$$
可以交换 $a,b$。当 $\Gamma_{ai}$ 在支撑上相差不超过固定倍数时，$B\asymp E_* X$。此时上界对 $X$ 的一次加权律给出与图大小无关的尾。一般地，对 $s\ge1$，
$$
   E_*[X\mathbf1_{X\ge sL}]\le C B
        \exp[-c(s/\log^2(2+s))^{1/3}].                             \tag{2}
$$
按 $m$ 取 $c_0(s/\log^2(2+s))^{1/3}$ 的整数部分（至少一），在 (1) 除以 $(sL)^{m-1}$ 即得。重权和所有上盖都用当前的同一虚角。$\Gamma$ 在 (1)–(2) 不能直接换成零场二点。

## 消去观察站自己的磁化

以 $I$ 表带编号的非空标记表，允许不同标记落在同一站。记 $\kappa_I=D_I P$，$D_I$ 表把对应偏导全做一次。设
$$
    \mathcal L_i=\tfrac12D_i^2-q_iD_i,\qquad
                 \mathcal L=\sum_i\mu_i\mathcal L_i .
$$
由 $D_i^2P=1+q_i^2$ 有
$$
     \mathcal L_i\kappa_I
        =\frac12\sum_{\varnothing\ne A\subsetneq I}
                    \kappa_{A,i}\kappa_{I\setminus A,i}.            \tag{3}
$$
集合运算只读编号。令 $W(K)$ 为原根律的未归一质量，使 $\sum_K W(K)=\Gamma_{ab}$。对指定两端及根，$W$ 为零场质量乘 $\exp(2P-2P_D)$，故
$$
    D_iW=2W\Delta_i,\qquad
    \mathcal L_i W=W X_i,\qquad
    \mathcal L_i(Wf)=W[X_i f+(\mathcal L_i+2\Delta_iD_i)f].
                                                                    \tag{4}
$$
第二式用 $D_i\Delta_i=\mathbf1_{i\in K}+2q_i\Delta_i-\Delta_i^2$。$a,b$ 为表时各项保留端点权。

对固定根按点值非负的下列量生成具有非负系数的多项式族，允许常数一和命中指示量作为系数，
$$
  \kappa_J^D,\quad \kappa_J-\kappa_J^D
                         \qquad (|J|\ge1).
$$
非负性用[删图序][del]，各 $D_i$ 保持此族。$\mathcal L_i+2\Delta_iD_i$ 也保持此族。作用于 $\kappa_J^D$ 时给 (3) 的余图版本再加 $\Delta_i D_i\kappa_J^D$。作用于差时给 (3) 的两图之差再加 $\Delta_iD_i\kappa_J^D+2\Delta_iD_i(\kappa_J-\kappa_J^D)$。两图乘积之差按逐因子相减展开。作用于乘积还会产生两因子分别求导再相乘的正项。由于 $X$ 属此族，(4) 逐步归纳给
$$
  \boxed{\qquad
    E_* \prod_{l=1}^m X_{i_l}\le
       \frac{\mathcal L_{i_m}\cdots\mathcal L_{i_1}\Gamma_{ab}}
            {\Gamma_{ab}},\qquad
    E_* X^m\le \frac{\mathcal L^m\Gamma_{ab}}{\Gamma_{ab}} .
   \qquad}                                                        \tag{5}
$$
首式不要求 $\mathcal L_i$ 彼此可交换。

## 树长对混合导数的控制

在任意一棵带 $n\ge2$ 片编号叶的有限树上赋边长 $\ell_e$，只要求非叶边长非负。记两叶之间的路径长度为 $d(i,j)$。给一枚实稳定多仿射多项式 $F$，变量按叶编号，$F(0)=1$。这里实稳定指全部变量在开上半平面时不为零且系数为实。对非空叶表 $I$ 记 $c_I=-D_I\log F(0)$，下文不重用变量。若所有不同叶满足
$$
                   0\le c_{ij}\le e^{-2d(i,j)},
$$
则
$$
    \boxed{\qquad
         |c_{\{1,\ldots,n\}}|\le
         (n-1)!\,[C\log(2n)]^{n-2}
                          \exp(-2\sum_e\ell_e).
     \qquad}                                                      \tag{6}
$$
树应为这些叶的最小支撑树。二度顶点可合并。$n=2$ 直接成立。

先以各变量实分式变换把一次项全部置零。具体将 $z_i$ 换成 $z_i/(1+c_i z_i)$，乘回 $\prod(1+c_i z_i)$。这保持上半平面、保留实稳定和多仿射性，含至少两片不同叶的对数混合导数不变。固定一片 $k$，将其变量设为实数 $t$，所得其余变量的多项式在零处恒为一，由连续性和 Hurwitz 仍实稳定。任意两枚其余变量的二阶系数有
$$
                 c_{ij}(t)=c_{ij}+t c_{ijk}+t^2 c_{ik}c_{jk}\ge0 .
$$
确实实稳定二元多项式 $1+a z_i+b z_j+c z_i z_j$ 有 $a b\ge c$，直接解零点即得。因而按判别式，
$$
      \sqrt{c_{ij}(t)}
       \le \sqrt{c_{ij}}+|t|\sqrt{c_{ik}c_{jk}}
       \le e^{-d(i,j)}(1+|t|e^{-2\ell_k})
$$
其中 $\ell_k$ 为 $k$ 的叶边长。末步因 $d(i,k)+d(j,k)-d(i,j)$ 为 $k$ 到 $i,j$ 路径距离的两倍，除了 $\ell_k$ 都是非叶边。

保留其余叶后树长只少 $\ell_k$。将其余每片叶的叶边再减去 $\tfrac12\log(1+|t|e^{-2\ell_k})$，于是可以用 (6) 的 $n-1$ 叶版本。只有两叶时可先在中点另插入二度顶点。$p(t)=c_{\{1,\ldots,n\}\setminus\{k\}}(t)$ 是多项式，因为零处常数恒为一；它的次数至多 $n-1$。它在整条实线上的上盖为
$$
  (n-2)![C\log(2n)]^{n-3}\exp(-2\sum_e\ell_e+2\ell_k)
                            (1+|t|e^{-2\ell_k})^{n-1}.
$$
对次数至多 $m$ 且实线模至多 $(1+|t|)^m$ 的多项式，零处导数至多 $C m\log(2m)$。确实在 $|z|\le r\le1/4$ 上，$\log|p(z)|$ 至多由实轴上盖的对数作 Poisson 延拓。逐个线性因子即可验证，上半平面内的根作镜像只增加模，再用半平面均值公式；实轴根取极限。令 $z=x+\mathrm i y$，用 $\log(1+|x+|y|s|)\le r+\log(1+r|s|)$，以 $ds/[\pi(1+s^2)]$ 积分，在 $1,1/r$ 分段即得上盖 $Cmr\log(2/r)$。取 $r=c/[m\log(2m)]$ 再用 Cauchy 即可。把此导数界按 $e^{-2\ell_k}$ 缩放，$p'(0)=c_{\{1,\ldots,n\}}$ 给 (6)。

用于 Ising 时，按每一片叶在相应格站插入 $1+\mathrm i z_i\sigma_{x_i}$，再乘 $e^{\mathrm i\sigma(v)}$ 求零场均值，除以 $M(v)$。所得 $F$ 由全局翻号有实系数，Lee–Yang 给稳定性，见[逐标记证明][ly]，这里每个活动量另乘单位模的虚角因子。多片叶在同站仍逐片计入。也可逐叶写 $\cos t(1+\mathrm i\tan t\,\sigma)$，故含至少两个编号的 $c_I$ 恰为 $\kappa_I$。每片叶再单独乘正权，等价于相应变量缩放，也满足 (6)。

## 每一项的图

将 (5) 右端的 $\mathcal L^m\Gamma_{ab}$ 用 (3) 和乘法公式展开，先把 $a,b$ 的站固定。用一个顶点表示一份 $\kappa_I$，其端口是表中带编号的槽。两个原端点是悬垂标记。第 $l$ 次用 $\mathcal L$ 加宽度权 $\mu_{i_l}$ 并产生两份 $i_l$ 标记，在它们所在顶点间画边 $l$。每次的操作只有两种。

* 将一个顶点的所有槽非平凡地无序分成两份，每份加一枚新标。这个操作的系数为一，因 (3) 两份有序分法相等。
* 取两个不同顶点，各添一枚新标。由乘积的二阶交叉项，系数也为一。

每个因素的槽数至少二。第一次后原端点分属不同顶点。将两原端口另接一条边得到无自环的多重图，删掉任一顶点后仍连通。起始一步是两点两边，后续加边保持；拆点后若删除旧点，两新点有新边连接，若删除新点之一，另一点仍由至少一枚旧槽接在旧图余部。故每个非空内部边子集与其余边（包括原端口接成的边）至少共有两个顶点。否则删除唯一共用点会断开两部分，每部分至少还含一端。以下用此性质使树长支付相应标记两次。

## 把不同顶点放在同一棵树

固定 $m$ 个内部站 $i_1,\ldots,i_m$ 的取值。记
$$
    R_a=\max_l\Gamma_{a i_l},\quad R_b=\max_l\Gamma_{i_l b}.
$$
每次展开的因子积有上盖
$$
   \prod_{\text{顶点 }v} |\kappa_{I_v}|
      \le [C\log(2m)]^{2m}\prod_v (|I_v|-1)!\;
            R_a R_b
               \max_{\mathcal T}\prod_{l k\in\mathcal T}
                                \Gamma_{i_l i_k}.                  \tag{7}
$$
$\mathcal T$ 跑 $m$ 个内部编号上的所有生成树。$m=1$ 用空积。这里两个外端点不在同一因素，故不计它们之间的直接二点。

选 $M_0$ 严格大于所有内部二点，取
$d_{lk}=\log(M_0/\Gamma_{i_l i_k})$，以它为边价取最小生成树。按边价从小到大逐次合并分量，在价 $d$ 合并时把两棵已有树接到高度 $d/4$，起始叶高为零。这给内部编号一棵树，任意两叶距离至多 $d_{lk}/2$，因为用全部边按价排序时最晚在它们的边出现时已经连通。取 $D_0$ 严格大于全部内边价，在高度 $D_0/4$ 接上内部树根和两片高度零的外端叶。对内部叶的每个槽乘 $M_0^{-1/2}$，两外端槽分别乘 $M_0^{1/2}e^{-D_0}/R_a$ 和 $M_0^{1/2}e^{-D_0}/R_b$。任一顶点上出现的任两槽二点都至多为相应叶距离负二倍的指数。

各顶点分别取该树上连起自身槽的最小子树，应用 (6)。两条外端叶边各计一次，其余每条树边对子树下的内部编号给出非空部，根据上一节至少计两次。内部树所有边长（含最上干边）的总和是 $(D_0+\sum_{l k\in\mathcal T_*}d_{lk})/4$，按每次合并时两条子边相加再扣一次合并高度即得；$\mathcal T_*$ 是所选生成树。故全部长度的负二倍至多是 $-2D_0-\sum_{\mathcal T_*} d_{lk}$。还原各槽权重正好得到 (7)，因为总槽数 $2m+2$，每个内部编号出现两次。相同站上的不同编号不作合并。

## 求和

对 (7) 的树最大值用和上盖，顶多 $m^{m-1}$ 份，指定一根再给每一非根选父即可。对 $R_b$ 用 $m$ 项之和，按所选项的内部标记作树根，逐叶以 $L$ 上盖求和，最后付 $\Gamma_{\mu b}$。对 $R_a$ 用支撑上的上确界。$a,b$ 是一般非负表时也可先对固定站点应用更精细的 $R_a\le\sum_l\Gamma_{a i_l}$，重复上述求和多付因子 $m$ 即可。两处权重先作线性求和再取支撑上确界。

尚须对全部展开历史求 $\prod_v(|I_v|-1)!$。在总槽数为 $2l$ 的一步，拆一枚 $d$ 槽顶点后的总权相对原权为
$$
      \frac12\sum_{r=1}^{d-1}\binom d r\frac{r!(d-r)!}{(d-1)!}
                         =\frac{d(d-1)}2 .
$$
添一条边于两不同顶点时相对权为两度之积。故该步因子恰为 $\binom{2l}2$，从原来两槽一直相乘至 $l=m$ 共 $(2m)!/2^m$。把这项、树数及端点费用并入 (5)，利用 $m^m\le e^m m!$，得到 (1)。

(2) 只在一份带端根上计数。若移到原格上，对每个固定有限试验先自由耗尽再送远，根期望取上极限即可；右侧的 $\Gamma_{a i}$ 与 $\Gamma_{a b}$ 同除以远二点，按[远端泛函 (2)–(3)][charge]（176765b9）传到 $D_i J,D_b J$。在[无源列 (2)](../projection/column.md)的应用中，所需费用依赖 $K^y$ 或退掉共同放大后的量。目前尚未在 (1) 把 $L$ 直接降到零场二点的行和，也没有由此推出 Comparator C。

[inc]: ../../20261211-c4-01-dilation-order/covariance/incidence.md
[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[ly]: ../../20261211-c4-01-dilation-order/rank/block.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
