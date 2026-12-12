# 同一张格点表上的全部删除和小批预删

ising-max-04（t180），Lacia。用[次序稿 (1)–(6)](order.md)与[计数稿](count.md)的题定模型和候选输入。以下不抽母点，也不平均小组内部的位置。把前稿的单向比较直接放到**原格的全正事件概率**上。保留各个标签的全部子表。跨格的排除尚待证。

## 同一个子格和同一个小立方

固定任意小的有界开立方 $D$ 和 $b>0$，用[一次定标 (1)](order.md#一次定标和一枚掩码)。取大正整数 $R,k$，令 $S=kR$，
$$
     U=u_R,\quad V=u_S,\quad
     q=\left\lfloor R(bU)^{-1/3}\right\rfloor,
     \qquad n=\left\lfloor (V/U)^{1/3}\right\rfloor,
     \qquad r=U^{-1/2},\quad d=\lfloor S r/n\rfloor .
$$
只用 $R,k$ 分别趋于无穷的情形，$V/U\to\infty$ 由滑动幂下盖和定标比较。可预先要求 $k$ 超过 $R$ 的任一给定函数。标签全集为 $\mathcal T=\{i\in q\mathbb Z^3:i/R\in D\}$。每个标签 $i$ 规定两张网的钉组
$$
  Q_R(i)=\{i\},\qquad Q_S(i)=ki+d\{0,\ldots,n-1\}^3 .
$$
它们是**同一原格**内的站集，比较时分两次读取。$Q_S$ 的各组是平移副本，物理宽度至多 $r$，组间距与 $U^{-1/3}$ 同阶或更大。整数间距 $q,d$ 都趋于无穷。确实 $U\le C R^\beta$、$V\le C S^\beta$，$Sr/n\ge c S^{1-\beta/3}U^{-1/6}\to\infty$。对 $H\subseteq\mathcal T$ 置
$$
   W_L(H)=\bigcup_{i\in H}Q_L(i),\qquad
   F_L(H)=\log\big(2^{|W_L(H)|}\Pr_0(\sigma_{W_L(H)}\equiv+)\big),
        \qquad \Delta(H)=F_R(H)-F_S(H)
$$
其中 $L=R,S$。对数用自然底。若希望只计簇数，$F_L$ 是给定这些站后，对 $2^{|W|-N(W)}$ 在零场 FK 下求期望再取对数，记号见[计数稿](count.md#原格读数)。无穷格可先逐次自由耗尽。

## 结论

如果 **Comparator C 失败**，则有同一对正整数列 $R,k\to\infty$、常数 $c,\delta>0$，对每个充分晚的 $(R,k)$，在同一张 $\mathcal T$ 上可选两张各至少有 $cU$ 枚标签的表 $H_+,H_-$。对 $\varepsilon=\pm1$ 和 $H=H_\varepsilon$，
$$
    \boxed{\quad
      \varepsilon[\Delta(H)-\Delta(G)]
          \ge \frac{c}{U}|H\setminus G|
                     \qquad\text{对每一张 }G\subset H .
       \quad}                                                     \tag{1}
$$
更强地，用 $H$ 的任意子表 $H'$ 代替左、右两侧的 $H$，只要 $|H\setminus H'|\le\delta U$，(1) 对所有 $G\subset H'$ 仍然成立。即使事先随意删掉一小批，余表中再删除任一批的每枚标签平均差仍有同一方向的下盖。两张见证表不要求相交或互不相交。无需为增量另扣细网小组自身的配分，其每组费用已是 $o(1/U)$。

若 C 成立，则 $\sup_{H\subseteq\mathcal T}|\Delta(H)|\to0$。因此只需排除上述任意一个方向的表。只排除同一个标签在所有表上的固定方向，或只查某个预定 $G$ 的配分按量级是否可比，都不等同于排除 (1)。全正事件的概率虽可极小，(1) 只比较用独立公平自旋概率归一后的量。

## 确定位置的传递

设两网格胞场沿所取列分别趋于 $X,Y$。若
$$
       \mu_R=U^{-1}\sum_{i\in H}\delta_{i/R}
                    \rightharpoonup f(x)dx ,
$$
则 $0\le f\le b$，且有
$$
          F_R(H)\to P_X(f),\qquad F_S(H)\to P_Y(f).                 \tag{2}
$$
一切子表列均有这样的再列，因为全表测度弱收敛到 $b\mathbf1_D dx$。反过来，任意这样的 $f$ 都可由子表实现，先分割成固定细盒，按每盒目标质量选取数目，再沿列逐步加细即可。细网每组 $n^3/V=(1+o(1))/U$，直径趋零，故其各站每站质量 $1/V$ 后得到同一极限测度。

核对近碰撞。写 $x_i=i/R$。对不同标签 $i,j$，两张网分别有
$$
  a_L(i,j):=\sum_{p\in Q_L(i),\,s\in Q_L(j)}G(p,s)
                    \le C U^{-2}|x_i-x_j|^{-2\beta}.
                                                                    \tag{3}
$$
这是格胞二点上盖及 $r=o(q/R)$。对一组内不同的细网点，二点有序和至多 $C U^{-2} r^{-2\beta}=C U^{-2+\beta}$。确实 $d/S\asymp r/n$，固定一个点后将 $|l|^{-2\beta}$ 在 $0<|l|\le Cn$ 求和，上盖 $C n^{3-2\beta}$。因此所有组内的二点和至多 $C U^{-1}r^{-2\beta}=o(1)$。对不同组的两站物理距离小于 $a$ 的部分，按标签间距分壳，(3) 给总和的上极限至多 $C a^{3-2\beta}$。总二点和一致有界。

将 $e^{F_L(H)}=E_0\prod_{p\in W_L(H)}(1+\sigma_p)$ 按互异站展开。令 $B_L$ 为这批站的无序互异对二点总和，零场 Wick 给 $2j$ 阶块上盖 $B_L^j/j!$，只需放开各对之间的互异要求。因此尾部一致可控。对任一固定阶，在全部站物理分离处按[逐点磁矩](../../20261211-tangent-uniqueness/field/point-zero.md#从场律到逐点磁矩)收敛。为控制未被 Wick 配为同对的两个站也可能靠近的误差，先考虑二点测度
$$
        \sum_{p\ne s\in W_L(H)}
                    G(p,s)\delta_{(p/L,s/L)} .
$$
由上述近碰撞上盖及分离收敛，这些测度趋于 $K_Z(x,y)f(x)f(y)dx\,dy$，$Z=X$ 或 $Y$。固定阶的每项 Wick 上盖均可放宽为有限个此类测度的乘积。其极限绝对连续，对任意两条腿同点的对角都无质量。故先去掉任意两站靠近处，再去掉距离截断即可。逐阶得到 $E Z(f)^{2j}/(2j)!$，相加取对数即得 (2)。单组的费用同理至多为其组内二点和。

## 从压强差选表

若 C 失败，按[次序稿末节](order.md#单向比较的严格性)和该稿的单位，取两枚不同切线 $X,Y$。实现时可取 $R,S$ 为上述整数及整数倍。先选原实半径列，舍入 $R$，再取实现 $Y$ 的任意大半径并舍入到最接近的 $R$ 的倍数。两个相对改变量均可趋零，按[格胞变换](../../20261211-tangent-uniqueness/transport/mesh.md)和[方差与压强定标 (1)](order.md#一次定标和一枚掩码)的连续性保留极限。

若对 $0\le f\le b$ 支在 $D$ 的全部窗均有 $P_X(f)\le P_Y(f)$，则按次序稿 (6) 之后的两枚方差和正源接触证明，必有 $X=Y$。反向同理。故两个方向各有一枚固定窗留下严格余量，由 (2) 有
$$
            \max_{H\subseteq\mathcal T}\varepsilon\Delta(H)\ge a>0
$$
在两个方向同时成立。若 C 成立，任一子表列的两场极限都是同一份方差与压强定标的场，且可取子表测度再列。由 (2) 即得结论中所述的一致趋零。

## 所有子表与小批任意删除

取常数 $C_0$ 使 $|\mathcal T|\le C_0 U$，固定 $0<\lambda<a/(2C_0)$。选表使
$$
                \varepsilon\Delta(H)-\lambda |H|/U
$$
在所有子表中最大，其值至少为 $a/2$。与任意 $G\subset H$ 比较立刻得到 (1)，此时常数为 $\lambda$。对 $i\in H$ 写 $D_i F_L(H)=F_L(H)-F_L(H\setminus\{i\})$。再按[组稿 (1) 的单站二次增量](group.md#单站增量和二次误差)逐站求和，得
$$
 \begin{aligned}
    0\le D_i F_L(H)&\le F_L(\{i\})+\sum_{j\in H\setminus\{i\}} a_L(i,j)
                     \le C/U ,\\
    0\le D_i F_L(H)-D_i F_L(H\setminus B)
           &\le\sum_{j\in B}a_L(i,j)
                   \le \frac{C}{U}\sqrt{|B|/U},
       \qquad i\notin B\subset H.                                  \tag{4}
 \end{aligned}
$$
最后一步用 (3) 及 $\sum_{j\ne i}|x_i-x_j|^{-4\beta}\le C U$，即 $4\beta<3$。第一行逐项相加给 $|H|\ge c_0 U$。由于 $\varepsilon D_i\Delta(H)\ge\lambda/U$，选定 $2C\sqrt{2\delta}<\lambda/2$，从 $H$ 删除至多 $2\delta U$ 标签后，余下任一标签的带号增量仍至少 $\lambda/(2U)$。这给 $H'$ 到 $G$ 只再删至多 $\delta U$ 时的结论。

若从 $H'$ 还要删掉至少 $\delta U$ 枚，先把允许的预删上限缩到 $\delta' U$，其中 $0<\delta'\le\delta$ 且 $2C\delta'\le\lambda\delta/2$。用 $H$ 到 $G$ 的原始惩罚差下盖，扣掉 $H$ 到 $H'$ 的费用至多 $2C\delta'$，即仍有 $\lambda |H'\setminus G|/(2U)$。可再取 $\delta'<c_0/2$。重命名常数得 (1) 的加强。

特别地，取任何允许的预删后余表 $H'$ 和任意 $i\in H'$。只读同一原格上的条件概率比
$$
  R_L(i,H')=
   \frac{\Pr_0(\sigma_{Q_L(i)}\equiv+\mid
                      \sigma_{W_L(H'\setminus\{i\})}\equiv+)}
        {\Pr_0(\sigma_{Q_L(i)}\equiv+)}
         =\exp\big(D_iF_L(H')-F_L(\{i\})\big).
$$
粗侧 $F_R(\{i\})=0$，细侧 $0\le F_S(\{i\})\le C U^{-2+\beta}$。因此同一对列上有
$$
     \varepsilon\log\frac{R_R(i,H')}{R_S(i,H')}
                        \ge \frac{c}{2U}                            \tag{5}
$$
对两种方向和**每枚**余下标签成立，不论 $V/U$ 增长多快。无条件概率可能很小，(5) 扣除的正是其实际数值。可从任一允许的余表再删 $\lfloor\delta' U/2\rfloor$ 枚而仍有 (5)，只须预先把允许的预删数改为 $\lfloor\delta'U/2\rfloor$。

反过来，若 (5) 在某一方向、至少 $cU$ 枚标签的表上，对所有预删不超过 $\delta U$ 枚后的余标均成立，则连续删去 $\lfloor\min(c/2,\delta/2)U\rfloor$ 枚。相加后两表的 $\Delta$ 值相差至少一个固定正数，因为组内修正总量至多 $CU^{-1+\beta}=o(1)$。这与 C 时的全部子表一致趋零矛盾。故只用 (5) 的形式也保留该条件等价。

## 剩余的比较

全表的每侧都有递增的单标签增量。若每侧仅保留原单站的空间拉开，则两侧的全正事件由 01 端[层距超模序 (2)](../../20261211-c4-01-dilation-order/gauge/layer.md)（`21c6af0685ac`）比较。这里细侧每枚标签有 $n^3$ 个站。组内总费用虽为 $o(1)$，组与组之间仍有 $O(1)$ 费用。将每组压回一枚站会同时改变外作用，不能只按已去掉的组内总费用估计。尚缺在这一原格构形下排除 (1) 的论证。
