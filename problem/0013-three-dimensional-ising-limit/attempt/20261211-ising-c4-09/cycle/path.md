# 混合磁累积量的有向圈计数

Lacia，ising-max-09。候选。题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。先在有限图论证。采用[虚角展开 (2)–(3)][del]（e0a8b8ce），另有 [16y 的穿簇配对 (1)][old]（0b353fef）与本端[早期 (3)](../radius.md)。下文把每一次拆分都保留在末端的一条有向圈中，避免对高阶核的每个空间形状再乘一个依阶数的未知重数。只数每个标签出现一次的圈。与无源双流的四站同簇问题不同。

## 两枚固定标签分开

对非空偶数标签集 $I$，每个标签指定一枚站，站可重复。记
$$
   U(I)=(-1)^{|I|/2-1}\operatorname{cum}(\sigma_{x_i}:i\in I),
       \qquad G_{ij}=E\sigma_{x_i}\sigma_{x_j}.
$$
有限零场铁磁图上 $U(\{i,j\})=G_{ij}$。对 $|I|\ge4$，选任意不同的标签 $i,j$。有
$$
 \boxed{\quad
      0\le U(I)\le
        \sum_{\substack{A\sqcup B=I\\i\in A,\ j\in B\\|A|,|B|\ \mathrm{even}}}
               U(A)U(B)=:D_{ij}(I) .
 \quad}                                                            \tag{1}
$$
这里没有因子二，也不需要指定第三枚标签。确实 $P=-\log E e^{i\sigma(v)}$，$q_i=D_iP$，$\Gamma_{ij}=D_iD_jP$。按[虚角系数][del]，$\Gamma_{ij}-G_{ij}$ 以及
$$
       H_{ij}=G_{ij}-E_{iv}[\sigma_{x_i}\sigma_{x_j}]
                 =G_{ij}+q_iq_j-\Gamma_{ij}
$$
的多元系数都非负。把余下标签各自的变量相加作 $v$，取每个余变量各一次的项就得 (1)。两站重合时 $H_{ij}=0$，第一式右侧取等。可对标签逐个乘非负常数，或逐标签独立平均位置。每一固定阶先自由耗尽，再作磁单位换算，(1) 在分离位置按[点标传递][point]成立。对任一实际磁切线的固定正倍数，此处以 $G$ 表其二点，以 $U$ 表带号混合累积量密度。

## 一次交换的逆

给每个大小至少四的偶数子集指定一对不同标签 $i,j$。递归定义可用的有向圈集合 $\mathcal C(I)$，有向圈指单循环置换。

* 两元表只有其换位。
* 对 (1) 的一份 $A,B$，取 $\sigma_A,\sigma_B$ 两枚可用圈。在不交并 $\tau=\sigma_A\sigma_B$ 中互换 $i,j$ 的后继，即 $\sigma=\tau\circ(i\,j)$。此时两圈接成一圈。
* 反向由 $\sigma$ 已知 $i,j$，再作同一换位得到两圈。须各自长度为偶数。在两圈上递归检查。故每枚可用圈唯一决定全部拆分。给定可用圈，记其拆分中的非叶节点为 $V$，节点所选两标签为 $i_V,j_V$，二元叶给出的配对为 $\pi(\sigma)$。

定义 $b_V=U(V)/D_{i_V j_V}(V)$，分母为零时记为零。逐层代入给精确公式
$$
 \boxed{\quad
     U(I)=
       \sum_{\sigma\in\mathcal C(I)}
           \prod_{V\ \mathrm{nonleaf}} b_V
           \prod_{\{k,l\}\in\pi(\sigma)}G_{kl},\qquad 0\le b_V\le1 .
 \quad}                                                            \tag{2}
$$
非叶节点恰有 $|I|/2-1$ 个。$b_V$ 的亏量完全是 $H_{i_Vj_V}$ 在该节点其余标签上的系数除以 $D_{i_Vj_V}(V)$，只在分母正时这样读。可用圈的数目 $c_n$ 不依赖所选规则，$c_2=1$，
$$
       c_n=\sum_{\substack{a=2,4,\ldots,n-2}}
                  {n-2\choose a-1}c_a c_{n-a}.
$$
故 $\sum_{n\ge2,\ n\text{ 偶}}c_n t^{n-1}/(n-1)!=\tan t$，满足 $f'=1+f^2,\ f(0)=0$。无需对圈再选起点。只在所有标签同一站的单自旋例，(2) 就已用尽这个数目。

## 选最近两点

取 $n=2m$，在每一份剩余点表中选择距离最近的一对，平手用预先固定的规则。原格上距离取 $\max(1,|x_i-x_j|)$，实际切线上点互异，取欧氏距离。写 $g_{ij}=\sqrt{G_{ij}}$。存在统一模型常数 $C$，不读阶数、磁单位和具体点表，使
$$
 \boxed{\quad
       0\le U(I)\le C^{m-1}
             \sum_{\sigma\in\mathcal C(I)}\prod_{i\in I} g_{i,\sigma(i)}
        \le C^{m-1}\sum_{\sigma\ \mathrm{single\ cycle}}\prod_i g_{i,\sigma(i)} .
 \quad}                                                            \tag{3}
$$
还可保留 (2) 中所有 $b_V$。给定圈，两份乘积 $\prod_{\pi}G$ 和 $\prod_i g_{i,\sigma(i)}$ 之比在 $C^{\pm(m-1)}$ 内。确实叶上的二元圈付费相同。一次交换，若 $a,b$ 原来是 $i,j$ 的后继，则只换掉 $g_{ia}g_{jb}$ 为 $g_{ja}g_{ib}$。因 $a,b$ 都异于 $i,j$，相关距离之比在 $[1/2,2]$ 内。按[滑动幂与定距比较][power]（176765b9）即可。若用一棵超度量树的相似度上盖 $g$，并按树选最近兄弟叶，兄弟叶到其余每片叶权相同，故在该树权的上盖中可取 $C=1$。有限图只要另有相同的换位比上盖，此步不需格结构。

还有一种等价的完整计数。沿一条单圈检查所选 $i,j$ 的循环间隔是否为偶，若是就把在这两个位置之后切开的两段分别闭合，继续检查，直到二元为止。这给了积式里应保留的圈。仅在原表中去掉相邻的最近对，不保证第二层以后也合格。

## 正窗的和及穿过两组标签

取非负有界紧支体窗 $f$，令 $A_f$ 为核 $\sqrt{f(x)}\,g(x,y)\sqrt{f(y)}$ 的积分算子，$g(x,y)$ 为实际场二点的正平方根，非算子平方根。有限格表同样定义。它是自伴 Hilbert–Schmidt 算子，因为 $G$ 在紧支内局部可积。以 $\lambda_j$ 表正 Lee–Yang 倒根，在无高斯余项的[二窗块 (1)][block]（8c96905c）范围，
$$
 \boxed{\quad
      \sum_j\lambda_j(f)^{2m}
            \le \tfrac12 C^{m-1}\operatorname{Tr} A_f^{2m},
                  \qquad m\ge1 .
 \quad}                                                            \tag{4}
$$
实际上 $m\ge2$ 时即使有高斯余项也不进入公式。对 (3) 最右项逐标签积 $f$，每圈积分恰为 $\operatorname{Tr} A_f^{2m}$，圈数 $(2m-1)!$。左边积分由逐根乘积为 $2(2m-1)!\sum_j\lambda_j^{2m}$。积分的等式先对有界截断核成立，再用单调收敛及 Hilbert–Schmidt 收敛。任意非负分槽窗只须按对应圈的顺序积分，故这里也给多变量幂级数的逐系数上盖。

尤其写 $\mathcal P(f)=-\log M(f)$，$f=\sum_\nu t_\nu f_\nu$，$f_\nu\ge0$，右边迹用核 $g$ 和点乘 $f$ 逐圈解释，则
$$
      \mathcal P(f)\ \preceq\
           \sum_{m\ge1}\frac{C^{m-1}}{2m}\operatorname{Tr} A_f^{2m}.
                                                                    \tag{5}
$$
$\preceq$ 指形式系数逐项非负之差。令 $f=\sum_{\nu\in I} t_\nu f_\nu+\sum_{\nu\in J} t_\nu f_\nu$，$I,J$ 不交，保留同时涉及两组的全部项，则每个上盖圈至少有两条跨组边。若 $\sqrt C\|A_f\|<1$，所有涉及指定标签的子和都可直接对非负参数求值。这个首根充分条件可以比[三点直径能量](../radius.md)更窄，其用途是保留混合标签和经过区域的次序。

## 为什么不能直接倒推

在整张 (2) 上，不同场有**同一份**圈和末叶配对，变化来自每一枚二点与每一个 $b_V$。固定阶的[严格性与三叉树比较][fixed]（f1dfc126）没有给出随阶数增长的 $b_V$ 下盖。若在 (3) 最右项忘掉拆分，甚至固定四点也不能反向比较。让一对距离趋零，其余两点与所有其它距离在一个固定正紧段，含该近边的圈权发散，但由 (1) 先选这对，真实四点累积量有界。对真实的正窗序，须控制可用圈上的亏量或另找带符号比较。未据 (4) 认定两场的全律等比。

[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[old]: ../../20261211-scale-rigidity/mirror/hierarchy.md
[point]: ../../20261211-tangent-uniqueness/field/point-zero.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[block]: ../../20261211-c4-01-dilation-order/rank/block.md
[fixed]: ../../20261211-ising-c4-05/zero/tree.md
