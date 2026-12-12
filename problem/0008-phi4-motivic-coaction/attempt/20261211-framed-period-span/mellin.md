# 环面补空间上同调的无挠分次模

这里给出一个从**虚** Hodge 数恢复**实际**上同调的工具。所用变形同时改变所有环面字符，与[单参数指标](sequence.md)不同。

取 $T=(\mathbb C^\times)^d$，$d>0$，$Y\subset T$ 为非空既约不可约超曲面，假定没有正维子环面平移保持 $Y$。记 $j:U=T\setminus Y\hookrightarrow T$。写
\[
 B^i=H^i(U,\mathbb Q)/H^i(T,\mathbb Q),\qquad
 h^{p,q}_i=\dim_\mathbb C\operatorname{gr}_F^p
               \operatorname{gr}_{p+q}^W B^i_\mathbb C .
\]
这里的分母确实单射。可取一组半径，使 $Y$ 的 Laurent 方程中一个顶点项的绝对值大于其余各项绝对值的和，相应的实环面包含在 $U$ 且在 $T$ 中是形变收缩的像。

**定理。** 对每个整数 $a$，在标准分次环 $R=\mathbb C[s_1,\ldots,s_d]$ 上有一个有限生成的无挠分次模 $D_a$，允许生成元在负次数，满足
\[
 \dim_{\mathbb C}\operatorname{Tor}^{R}_b(D_a,\mathbb C)_{-q}
       = h^{q+a,q}_{d-b}.
 \tag{1}
\]
因此 Laurent 多项式
\[
 L_a(t)=\sum_{b,q}(-1)^b h^{q+a,q}_{d-b}\,t^{-q}
 \tag{2}
\]
满足以下结论。

1. $L_a(t)/(1-t)^d$ 是 $D_a$ 的 Hilbert 级数。$L_a(1)$ 为非负整数。若 $L_a(1)=0$，则整个差为 $a$ 的 Hodge 部分在**所有次数**都为零。
2. 若 $L_a(t)=t^{-q_0}$，则该差上只出现 $H^d$ 的一份 $(q_0+a,q_0)$。若 $L_a(t)$ 非零，最大 $q$ 的系数为正，且给出 $H^d$ 的实际重数。
3. 对 $a\ne0$，(2) 只需开簇 $U$ 的 Hodge–Deligne 多项式。相应地，一个只有对角项的虚多项式就蕴含 $U$ 的全部上同调为 Hodge–Tate 型。这里只断言 Hodge 类型，尚未把纯实现识别为标准 Tate 实现。

## Mellin 变换的无挠性

记 $\mathcal P$ 为下列锥
\[
 \mathbb Q_T[d]\longrightarrow Rj_*\mathbb Q_U[d]\longrightarrow
       \mathcal P\xrightarrow{+1}.
 \tag{3}
\]
图中第一箭头在 perverse 心中单射，因源简单且限制到 $U$ 为同构。中项在心内，因 $j$ 为仿射开嵌入。故 $\mathcal P$ 在心内，并且 $H^{-b}(T,\mathcal P)= B^{d-b}$。对偶三角识别其 Verdier 对偶为 $i_*\mathbb Q_Y[d-1]$（略去 Tate 扭转），$i$ 为闭嵌入。因而 $\mathcal P$ 的任意非零子对象的支撑都是整个 $Y$。确实，若该对偶有支撑在维数至多 $d-2$ 的闭子集 $Z$ 上的商，按伴随它来自 $\mathbb Q_Z[d-1]$ 到一个 perverse 对象的非零映射。前者按支撑维数判据在 $\,{}^pD^{\le-1}$ 内，不可能。

令 $A=\mathbb C[\pi_1(T)]$，$\mathcal L_A$ 为正则表示的局部系。由 [Gabber–Loeser 的 Mellin 正合性，复系数版本见 Liu–Maxim–Wang 定理 3.2](https://arxiv.org/pdf/1709.02870#page=10)，
\[
 R\Gamma(T,\mathcal P\otimes\mathcal L_A)=M[0]
\]
为有限 $A$ 模。任意字符 $\chi$ 的导出纤维给相应的扭曲上同调。这也可由 (3) 两端用有限 CW 复形上的局部系余链复形看出，因而可同样取完备化。

先证 $M$ 在平凡字符处局部化后无挠。设有正余维 $k$ 的关联素理想经过平凡字符。于该素理想局部化，深度为零，正则局部环维数 $k$，故 Auslander–Buchsbaum 公式给出投射维数 $k$。于是它定义的闭集是
\[
 \Sigma_k=\{\chi:H^{-k}(T,\mathcal P\otimes\mathcal L_\chi)\ne0\}
\]
的一个余维 $k$ 分量。具体地，这是 $\operatorname{Tor}_k$ 非零的轨迹，在每个余维小于 $k$ 的点均为零，故不能被更大不可约分量包含。

对 $k=d$，平凡字符给 $B^0=0$。对 $0<k<d$，除平凡字符外，(3) 第一项的扭曲上同调为零，故 $\Sigma_k$ 即 $H^{d-k}(U,\mathcal L_\chi)$ 非零的轨迹（在此开集上）。由 [Budur–Wang 定理 1.1](https://arxiv.org/pdf/1211.3766#page=1)，这样的正维分量通过平凡字符时是子环面。这里把 $U$ 的字符簇沿 $T$ 的字符映射拉回，代数环面同态下的逆像仍是有限个平移子环面的并。维数为正允许在平凡字符外检验后取闭包。

因此存在商环面映射 $\pi:T\to T'$，核为 $k$ 维子环面，使该分量由 $T'$ 上字符拉回得到。考察 $R\pi_*\mathcal P$。其 perverse 次数至少 $-k$，因 $\pi^*[k]$ 正合及伴随。且
\[
 {}^pH^{-k}R\pi_*\mathcal P=0 .
 \tag{4}
\]
否则取该对象的一个简单子对象 $J$，由最低次数的截断和伴随得到非零 $\pi^*J[k]\to\mathcal P$。此处可取复系数。环面映射可分裂，故源为简单对象与光滑连通核的移位常数层的外积，仍简单。其支撑被整个核保持，不能是 $Y$，与 (3) 后的子对象结论矛盾。由同一 Mellin 正合性，各 perverse 上同调在 $T'$ 上以一般字符扭曲后只在普通零次有上同调。故 (4) 说明在该分量的一般点 $H^{-k}$ 为零，矛盾。这证明无挠性。向 $\widehat A$ 完备化仍无挠，可先把有限无挠模嵌入有限自由模再用平坦性。

## Hodge 分次与 Koszul 复形

在平凡字符处取对数参数，把 $\widehat A$ 写成 $\mathbb C[[s_1,\ldots,s_d]]$，$\mathfrak m=(s_1,\ldots,s_d)$。取 $s_i$ 的 Hodge 型为 $(-1,-1)$。下面说明这给出 (1) 的**实际**次数。所有有限截断先用有理 Betti 结构，作 Deligne 分裂时再复化。

把 $\mathcal L_A$ 截至 $\mathfrak m^l$ 得 $\mathcal L_l$，单值为乘 $\exp(s_i)$。可用不超过 $l-1$ 次的对数单项式为基，视 $s^\alpha$ 所在分次为 $\mathbb Q(|\alpha|)$。这是 $T$ 上的幺幂 Kummer 变分。在第 $i$ 个坐标上用一次 Kummer 扩张及其对称幂，再对所有坐标取外张量及总次数小于 $l$ 的商即得。选取通常的除幂基与对偶方向，使乘 $s_i$ 为从 $\mathcal L_l(1)$ 到 $\mathcal L_l$ 的态射。也可取连接 $d-\sum_i s_i\, dx_i/x_i$，在比较中为每个 Tate 级计入 $2\pi i$。截断映射及乘法均与这些变分相容。关于多变量 Kummer 与 Mellin 比较，亦可参看 [Elduque 等的讨论](https://people.math.wisc.edu/~lmaxim/mhmalexander.pdf)。这里只用有限截断的几何混合 Hodge 结构。

于是
\[
 M_l=H^0(T,\mathcal P\otimes\mathcal L_l)
       =M/\mathfrak m^l M
 \tag{5}
\]
有相容的混合 Hodge 结构。第一式用 (3) 的混合 Hodge 模实现，第二式是导出基变换的第零次。逆极限 $\widehat M$ 有分量式的 Deligne 双分次，乘 $s_i$ 同时降两级。每个双分次在有限阶段稳定，因为 $\mathfrak m^l M/\mathfrak m^{l+1}M$ 是有限份 $M_1(l)$ 的商。取差为 $a$ 的双分次的**直和**为 $D_a$，把型 $(p,q)$ 的次数记为 $-q$。从 $M_1$ 取齐次提升即生成这些模。确实在完备模中由 Nakayama 引理生成，而固定一个双分次后提升式中只有有限次的系数可贡献。只有有限个 $a$ 出现。每个 $D_a$ 为 $\widehat M$ 的 $R$ 子模，故无挠。

最后用乘 $s_i$ 的 Koszul 复形，其第 $b$ 个链项带扭转 $(b)$。有混合 Hodge 比较
\[
 H_b K(s;\widehat M)\cong H^{-b}(T,\mathcal P).
 \tag{6}
\]
为明确极限次序，在每个 $\mathcal L_l$ 上先取同一 Koszul 复形再对 $\mathcal P$ 取上同调。先取 Koszul 同调时，零次为常值，正次在逆系中最终为零。后者可由按 $s$ 的次数分解看出，正次同调只能由系数次数 $l-1$ 的循环给出，投到前一层即零。先取整体上同调时，(5) 外的负次项为 $\operatorname{Tor}_{>0}^{\widehat A}(\widehat M,\widehat A/\mathfrak m^l)$，在逆系中也最终为零。这是对有限自由解消应用 Artin–Rees 引理，或直接用完备化正合性、有限维逆系的 Mittag–Leffler 条件得出。谱序列有统一有限长度，所有微分为混合 Hodge 映射。因此在逆系中得到 (6)，在每个双分次可直接取稳定值。Deligne 分裂正合且与 Tate 扭转相容，Koszul 链项的 $(b)$ 正好是标准分次上的生成次数增加 $b$。取双分次给 (1)。

## 得到实际计数

有限分次自由极小解消给第一条的 Hilbert 公式和秩公式。无挠模秩零即零。若 $L_a\ne0$，其最低次幂来自最低次数的生成元，任何正次关系的次数严格较大。若 $L_a=t^{-q_0}$，取该次数的一个生成元。无挠性使它生成一个自由子模，Hilbert 级数已占尽全模，故相等。最后 $U$ 光滑，紧支撑 Hodge–Deligne 多项式 $E_c$ 满足
\[
 (uv)^d E_c(U;u^{-1},v^{-1})
   =\sum_{i,p,q}(-1)^i\dim\operatorname{gr}_F^p
     \operatorname{gr}_{p+q}^W H^i(U)_\mathbb C\,u^pv^q.
\]
扣除环面项，再乘 $(-1)^d$，收集 $p-q=a$ 并令 $u^pv^q$ 贡献 $t^{-q}$，即 (2)。

## 图的适用范围

图拟阵连通且元素至少二，基单项式差张满字符格，故不存在正维平移稳定子。方程不可约，因多重仿射齐次多项式的分解会按变量分块，每个块的交基数恒定，矛盾。因此定理直接适用于每个这样的射影图环面补。多个拟阵分支可由[乘积公式](toric.md)处理。尚须把几何上出现的 Hodge 型与正单纯形的最小商、指定的物理向量分开。即使 (1) 在顶次给出一份简单对象，正链也可能消去它。
