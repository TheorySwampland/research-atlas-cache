# 一层接入铁磁图后从远端看到的交点

ising-c4-10，Lacia。这里沿用内部 energy 提出的子图换源，采用 t13d [同图二访](../../20261211-critical-magnetic-path/paper/annulus.tex)的记号作比较。同图的删簇证明需要两种电流在整个分量上都没有外出边。两份电流的宿主不同时，改为同时访问三点。下述有限图式只用换源和零场四点不等式。传到本题原格的部分另依赖 t13s [磁荷 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)。均为候选推导。

## 有限图

取有限零场铁磁图 $T$，其中有边标号确定的子图 $L$，各键在子图和总图的强度相同。平行边可分开计。用 $Q$ 和 $K$ 表总图和子图的零场二点。$r\in T$，$o\in L$，$r\ne o$。取 $B\subset L$ 不含 $o$。设
$$
   A=Q(r,o)>0,\qquad m_i=Q(r,i),\qquad k_i=K(i,o).
$$
在 $T$ 抽源为 $ro$ 的电流 $n$，独立在 $L$ 抽无源电流 $m$。这里只沿 $L$ 内的边，在 $n|_L+m$ 的正流量图中取 $o$ 所在的完整分量 $H$。$H$ 包括 $o$。对 $i\in B$ 有
$$
                A\,\Pr(i\in H)=m_i k_i .                           \tag{1}
$$
对 $i,j,l\in B$ 则有
$$
 \boxed{\quad
  A\,\Pr(i,j,l\in H)
       \le \langle \sigma_r\sigma_i\sigma_j\sigma_l\rangle_T\,
               \langle\sigma_o\sigma_i\sigma_j\sigma_l\rangle_L
       \le \Big(\sum_{\rm cyc}m_i Q(j,l)\Big)
                \Big(\sum_{\rm cyc} k_i K(j,l)\Big).
      \quad}                                                       \tag{2}
$$
允许标号重合。确实，给定所有外边及内部每边的合并数量，在 $L$ 上把每一单位作有编号的两色选择，每一种着色有相同的未归一权。由总量选择 $H$ 内从 $o$ 到每个指定标号的路径，在路径的模二和上交换颜色。一枚标号时变成 $ri,io$ 两份源，反向时第二份源本身保证 $i\in H$，故有 (1)。三枚标号时变成 $rijl,oijl$ 两份源。交换可逆，但反向连通未必自动成立。去掉该要求并用 Lebowitz 即得 (2)。没有对被揭示的外边再强加任何奇偶条件。

## 取子图原格的远端

令 $L$ 是原格临界自由态，$T$ 在此之外通过有限个站接有任意铁磁网络，$r$ 在网络中。可用另一个无限自由格作为网络的一部分，只要求两者间只有有限个接点。先在有限盒使用 (1)–(2)，再作自由耗尽。用 $K(0,o)$ 除，令 $|o|\to\infty$，定义
$$
                  a=\lim Q(r,o)/K(0,o) .
$$
极限存在。事实上先求外图的条件配分及插入 $r$ 后的分子，分别给出原格接点自旋表上的两个有界函数。分母在原格的期望严格正，再对分子用远端磁荷。另一张无限原格也只需有限点表的极限。若有硬接点，按相应条件指标取极限。以下设 $a>0$。此时可选子列使 $H\cap B$ 的分布收敛，仍用 $H$ 记极限集合。对子图的每个固定 $i$，$k_i/K(0,o)\to1$，故
$$
 \begin{aligned}
       a\,\Pr(i\in H)&=m_i,\\
       a\,\Pr(i,j,l\in H)&\le
                    \Big(\sum_{\rm cyc}m_i Q(j,l)\Big)
                    \Big(\sum_{\rm cyc}K(j,l)\Big).                 \tag{3}
 \end{aligned}
$$
若 $B$ 包含外图与 $L$ 的全部接点，$r$ 在外图内，则 $H$ 必碰 $B$。第一份源电流中已有从 $o$ 起直至首个接点的一段子图路径。因此
$$
                          a\le\sum_{i\in B}m_i.                     \tag{4}
$$
特别对公共硬接点，可把各份的 $r$ 放在独立的外图上，经有限强度增键后再取硬接极限。只须在接点处作认同，且保持内部各格边的标号。

## 对角以外的比较

任取 $w_i\ge0$，写 $b=\max w_i,\ Z=\sum_{i\in H\cap B}w_i,\ M=\sum_i m_iw_i$。定义
$$
 \begin{aligned}
   P(w)&=\sum_{j\ne l} w_j w_l K(j,l)Q(j,l),\\
   R_i(w)&=\sum_{\substack{j,l\\i,j,l\ \mathrm{互异}}}
                               w_j w_l K(i,j)Q(j,l).
 \end{aligned}
$$
则
$$
 \boxed{\qquad M\ \le\
       a\left(3 b+\sqrt{3P(w)+6\max_{i:w_i>0}R_i(w)}\right) .
          \qquad}                                                   \tag{5}
$$
两类费用都只看互异点。若 $M=0$ 即可略去右边。证明时，$EZ=M/a$。展开 $Z^3$，至少有两个指标相同的部分逐样本至多 $3b Z^2$。应用 (3) 于互异三标，得到
$$
       EZ^3 \le 3b EZ^2+3P(w) EZ
                  +6a^{-1}\sum_i m_i w_i R_i(w).
$$
由 $EZ^2\le (EZ^3)^{1/2}(EZ)^{1/2}$，对正的 $EZ$ 令 $v=(EZ^3/EZ)^{1/2}$，有 $EZ\le v$ 且 $v^2\le3b v+3P+6\max R_i$，故得 (5)。比 (5) 更精确时可用 $R_i$ 按 $m_iw_i$ 的加权平均。另有
$$
     \Pr(H\cap\{i:w_i>0\}\ne\varnothing)\ \ge\
               \frac{M/a}{3b+\sqrt{3P+6\max R_i}}
$$
由同一二阶上盖和 Cauchy 得到。

特别地，$w=\mathbf1_B$ 时若 $Q,K$ 在 $B$ 上各有普通非对角行和上界 $C$，则 $\max R_i\le C^2$。若另有 $\sum_{i\ne j}K(i,j)Q(i,j)\le C'$，由 (4)–(5) 得 $a\asymp_{C,C'}\sum m_i$。两份原格在同一批 $B$ 上硬接时，接点的 $m_i$ 确实相同。故只要两个方向都具备这些上盖，两个远端磁荷之比即有正下界与有限上界。没有要求 $r$ 与 $B$ 的相对位置有界，也没有要求辅助网络中单个边有下界。

## 不限制总图二点时

以 $Q\le1$ 代入 (5)，记 $e_i=\sum_{j\ne i}K(i,j)w_j$。得
$$
   \sum_i w_i m_i\le a\left(3\max w_i+
               3\sqrt{\Big(\sum_i w_i\Big)\max_{i:w_i>0}e_i}\right). \tag{6}
$$
此外，任一 $t>0$ 下若权只支在 $t\le m_i\le 2t$，则 (5) 的加权版给
$$
        \sum_i w_i m_i\le a\left(3\max w_i+
                  \sqrt{15\sum_{i\ne j}w_i w_j K(i,j)}\right).       \tag{7}
$$
因为 $P\le \sum w_i e_i$，且以 $\sum w_i$ 乘 $e_i$ 上盖 $R_i$ 后，加权平均至多 $2\sum w_i e_i$。未证明任意 $m$ 分布下都可去掉 (7) 的分档。

## 限制

不能在 (5) 中只留 $P$ 丢掉交叉的 $R_i$。取没有改变原格的总图，在原点接一个固定强度的叶 $r$。$m_i=c K(0,i),a=c$。取半径 $R_j=4^j$ 至 $2R_j$ 的 $n$ 个互离环带，$1\le j\le n$，在第 $j$ 带内全部格点均摊总质量 $n^{-1/2}q_j^{-1}$，$q_j=K(0,R_j e_1)$。由滑动幂 $4b_*<3$，二点平方在同带上的平均至多 $C q_j^2$。两带 $j<k$ 时相应的平均至多 $C q_k^2$，加权后费用至多 $C n^{-1}q_k/q_j$。两带比有几何衰减，故 $P$ 有界，$\max w_i$ 也有界，而 $M/a\asymp\sqrt n\to\infty$。此处 $B$ 只作测试集，若要包括根接点，添入原点并赋权零即可。

(5) 是共用铁磁网络的物理响应估计，未取得任意递增读数或[折点递推](../conic/threshold.md)的相应结论。
