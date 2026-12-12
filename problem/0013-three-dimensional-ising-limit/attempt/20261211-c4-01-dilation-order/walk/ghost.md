# 单份带鬼电流压低余图的远对

`ising-c4-01` · Lacia。沿用[局部首根稿](local.md)的站质量、尺度和条件 (1)。目标是删图上的**首根倒数**小，即使原测量的方差趋于无穷。本页的鬼分量只用一色，因第二色要留给[指定配对 (7)–(9)][ray]的接通。另用[完整内点 Harnack][har]、[接线盒估计][wire]、[远端证明 (2)–(3)][remote]及全尺度输入。均为候选。

## 单色鬼分量的两项计算

有限零场铁磁图 $\Gamma$，外加一枚自由鬼站，键强 $h_i\ge0$。按无源整数电流概率抽**一份**，每条鬼边的每个单位在其物理端留下一个标。令 $U$ 为物理图上全部带标分量之并，$D=\Gamma\setminus U$。$G_D$ 为自由零场二点，缺失处补零。记
$$
    L_h(i,j)=E_h^{\rm cur}G_D(i,j),\qquad
    Z_\Lambda(h)=E_{\Lambda,0}\exp(\sigma(h)).
$$
$Z_\Lambda$ 都按各自零场归一。写 $C$ 为在 $\Gamma$ 的一份 $ij$ 有源、无鬼电流中包含 $i$ 的分量。则
$$
 \boxed{\begin{aligned}
    L_h(i,j)&=G_\Gamma(i,j)\,E^{ij}
                     \frac{Z_{\Gamma\setminus C}(h)}{Z_\Gamma(h)},\\
    L_{h'}(i,j)&\le L_h(i,j)\qquad(h'\ge h),\\
    \sum_j h_j L_h(i,j)&\le E_{\Gamma,h}\sigma_i .
 \end{aligned}}                                                     \tag{1}
$$
$G_\Gamma(i,j)=0$ 时首式作零。允许 $i=j$。

在有鬼图上用 $ij$ 源且要求含 $i$ 的分量不触鬼，按无源配分归一。先揭鬼分量给 $L_h$，先揭 $C$ 给首式，因为相对无场只在余图引入了实场。逐站增场时该商的对数导数非正，由非负实场 GKS 或自由鬼表示添边得到。最后在这份 $ij$ 源图上添加一条 $j$ 到鬼的边单位。所得电流有 $i$ 和鬼两源，且移走鬼边后 $i$ 所在的物理分量只带一枚鬼标。新增边原重数为零，故只乘 $h_j$，而且 $j$ 由所得记录唯一确定。求和再去掉唯一标限制，恰得最后一式。这里没有把单色平均等同于[两色鬼分量的截断二点][double]。

## 光滑试验，任意细的目标

固定 $\delta,\epsilon>0$。在[局部首根稿 (1)](local.md)下，存在有共同有界支撑和共同上盖的非负试验密度 $b$，使鬼场 $h_i=a_R b_i$ 满足
$$
    \boxed{\quad
      E_h^{\rm cur}\!
         \sum_{d(x,y)\ge\delta}f_xf_y K_D(x,y)\le\epsilon .
    \quad}                                                         \tag{2}
$$
$b_i$ 表格胞质量。试验窗可依赖目标 $f$，但各固定阶导数都可共同上盖。若目标来自一个确定的连续窗在连串格距的格胞化，可用同一枚连续 $b$。常数及几何门槛只依赖 (1) 的模、总质量界、宿主盒、$\delta,\epsilon$ 与全尺度常数。

取一枚固定非负光滑外窗 $b_0$，放在支撑盒外并保持正距，幅度足够大使无鬼标概率小于 $1/16$。这可由 $Z_\Gamma(h)\ge1+E_{\Gamma,0}\sigma(h)^2/2$ 和完整盒二点下界保证。令
$$
                  b=b_0+t f^{(l)},\qquad
                  f^{(l)}=f*\varphi_l
$$
其中 $\varphi_l$ 是固定光滑概率核的尺度 $l$，支撑在半宽 $l$ 的盒。取 $l$ 为小的二幂。可以把格质量先放在各自格胞内任意点，或按原连续测度放置，再作卷积。各点格胞误差至多一个网格宽，下文均在先定 $l$ 再取大 $R$ 的次序下使用。

**先在磨光权上计算。** 对 $\delta/2$ 分离的两片 $A,B$，固定 $i\in A$。在 (1) 的第二式撤除 $B$ 外以及 $b_0$ 的场，得到
$$
    \sum_{j\in B} f_j^{(l)} a_R^2 L_h(i,j)
           \le\frac{a_R}{t} E_{\Gamma,t a_R f^{(l)}\mathbf1_B}\sigma_i
           \le C_\delta/t .
$$
最后一步把远处全部场改成全正边界。取 $B$ 为离 $i$ 至少 $\delta/2$ 的全区也成立。乘 $f_i^{(l)}$ 并求和，得到 $C_\delta L/t$，不依赖 $l$。

**保证完整的内点小盒。** 令 $L_H$ 为内点 Harnack 所需的固定大倍数。对目标支撑中任意物理位置 $x$，
$$
             \sup_x\Pr_h^{\rm cur}\big(U\cap B_{L_H l}(x)
                                       \ne\varnothing\big)=o(1)
                                                       \quad(l\downarrow0)
                                                                    \tag{3}
$$
在固定 $t$ 下成立，先取充分大格宽分母。为证取固定但很大的 $P>L_H$，先计 $B_{P l}(x)$ 内有鬼标的概率。鬼边阶乘权及 GHS 给
$$
      E\#\{\text{内鬼标}\}
        =\sum_{i\in B_{P l}(x)}h_i E_{\Gamma,h}\sigma_i
        \le \sum_{i\in B_{P l}(x)} b_i\sum_j b_j K_\Gamma(i,j).
$$
写 $g(l)=a_R g_{\rm lat}(Rl)$。全体 $f$ 均有
$\sup_{u,r\ge1/R} g(r) f(B_r(u))\le C$ 于有界尺度，且小半径时一致趋零，由[局部稿 (1)](local.md)。于是
$$
                \sup_i\sum_j b_j K_\Gamma(i,j)\le C_t g(l).
$$
具体地大于 $l$ 的各层贡献按 $C_t g(r)$ 计，几何可和。更小层用磨光后格胞质量的上盖 $C_t/(R^3 l^3 g(l))$，又 $2\beta<3$，各层可和。乘 $b(B_{P l}(x))\le t f(B_{(P+2)l}(x))$，得到 $o_{t,P}(1)$，其中 $P$ 固定，$l$ 小到避开 $b_0$。

若该盒内没有鬼标，条件律即把内鬼边全部设为零后的单流。对每条未占边以概率 $1-e^{-J}$ 独立补成 FK，包括剩下的鬼边。若 $U$ 仍碰到 $B_{L_H l}(x)$，在该 FK 图中小盒必有实际开路至大盒外边界。盒内无鬼边，给定外部后至多为外壁全接线的穿越概率，必要时将小盒也接为一组。由[内外盒接线比较 (2)–(3)][wire]，代价至多 $C(L_H/P)^\alpha$。先令 $P$ 足够大，再取小 $l$，即得 (3)。这一估计只看局部鬼标，不按整图上可能很大的鬼标总数付费。

**转回目标。** 对 $d(x,y)\ge\delta$，若 (3) 的坏事件在两端均未发生，则 $D$ 在两端内部完整。由[内点 Harnack][har]，先后把两端移动至卷积点，原来 $K_D$ 至多为移动后的固定倍数。把移动的两点积分回去，所得磨光权只涉及相距至少 $\delta/2$ 的点对。坏事件中用全图的 $C_\delta$ 上盖。于是 (2) 左侧至多 $C'_\delta/t+o_{t,\delta}(1)$。先选 $t$，再选 $P,l$ 即得 (2)。

## 合为一枚双流带端分量

固定 $\eta>0$，以[局部首根稿 (3)](local.md)的 $\rho$ 和充分小的 $\epsilon$ 使用上节。存在上述一枚试验窗 $b$，使对任意充分远的格站 $y$，有
$$
 \boxed{\qquad
    \sum_x b_x\int {\bf1}_{\{F_{\Gamma\setminus K}(f)\le\eta\}}
                                      d\mu_{xy}
                          \ge c\, G(0,y).
 \qquad}                                                           \tag{4}
$$
这里 $\mu_{xy}$ 是 $xy,\varnothing$ 双电流并图的概率律乘有限盒二点，$K$ 为完整带端分量。原点在固定物理宿主盒附近，$|y|\ge C_* R$，$C_*$ 充分大固定。自由盒先对给定格距与 $y$ 取足够大。常数对 $f$ 的全族一致。

由 (2)、Markov 和局部稿，单色试验中余域首根倒数至多 $\eta$ 的概率至少 $7/8$。试验窗已固定，故鬼标数有共同上界的事件概率也至少 $7/8$，由标数期望及 $\sum b_i b_j K_\Gamma(i,j)\le C_b$。再去掉零标情形，尚有正质量。给鬼标任意独立均匀排列，设总数为 $2k$，$1\le k\le N$。Wick 上盖与 $b$ 的共同密度界使得可再要求各标记间相隔至少固定的 $\zeta R$。确实每个标数下的有序位置质量至多常数倍的配对和，各一腿为 $b_i b_j K_\Gamma(i,j)$。其近对角质量一致趋零，单个位置的边际也由有界密度上盖，只有有限项。对某个 $k$，分离且满足删图要求的单色标记记录遂有共同的正质量。展开鬼边，有序表 $(x,z_1,\ldots,z_p)$、$p=2k-1$ 的权为
$$
        \frac{h_x\prod_{i=1}^p h_{z_i}}{(2k)!\, Z_\Gamma(h)}
$$
乘物理单流在这些源处相对无源配分的权。$x$ 也在标记中抽取，不要求在目标支撑以外。

按[指定配对 (7)–(8)][ray]把第二色的源定为 $y,z_1,\ldots,z_p$，要求第二色接起第一色全部带标分量。用[远端版本 (3)][remote]，其未归一质量至少 $c q_R^{k-1} G(0,y)$，其中 $q_R=g_{\rm lat}(R)^2$。两色合并后 $K$ 包含此前的 $U$，首根倒数只会减。交换至 $xy,\varnothing$，记 $B(K)=\sum_{i\in K} h_i$，得
$$
     \sum_x h_x\int{\bf1}_{\{F_{\Gamma\setminus K}(f)\le\eta\}}
                  B(K)^p\,d\mu_{xy}
                           \ge c q_R^{k-1}G(0,y).
$$
另一方面同两稿的 Cauchy 计价，$\int B(K)^{2p}d\mu_{xy}\le C q_R^p G(0,y)$，对 $b$ 的共同密度及支撑统一。它只用 $b$ 作标记，未把目标 $f$ 代入二点核平方的试验。因 $\sum h_x\le C q_R^{-1/2}$，先对 $h_x d\mu_{xy}$ 用 Cauchy，再除去 $a_R\asymp q_R^{-1/2}$，即得 (4)。

[ray]: ../../20261211-tangent-uniqueness/field/rayleigh.md
[remote]: ../../20261211-scale-rigidity/zero/remote.md
[double]: ../../20261211-tangent-uniqueness/field/positive-field.md
[har]: ../../20261211-tangent-uniqueness/harnack/local.md
[wire]: ../../20261211-tangent-uniqueness/fk/mixing.md
