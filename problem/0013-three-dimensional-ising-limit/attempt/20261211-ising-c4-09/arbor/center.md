# 树上逐点真空下盖已足够排除两份大磁荷

Lacia，ising-max-09。独立有限图候选。接[两整方向的星图 (9)](star.md)提出的区别。树上只要保留零场的逐对下盖，就有无根数代价的强分枝。以下定理对整张树的任意多个活动子集同时成立。

## 定理

有限连通零场铁磁树，所有边参数 $t_e=\tanh J_e\in(0,1)$。写 $G_{ij}=E\sigma_i\sigma_j$，$M(u)=E\cos\sigma(u)$，$q_i(u)=-D_i\log M(u)$。给定 $w\ge0$，磁荷为 $J(u)=q_w(u)$，记 $m_i=G_{iw}$。设 $S$ 是可活动的站集。若 $C>0$ 满足
$$
                  m_i m_j\le C^2 G_{ij}\qquad(i,j\in S),            \tag{1}
$$
则任意 $u_1,\ldots,u_k\ge0$ 支在 $S$，只要 $F(\sum_l u_l)<1$，均有
$$
       \boxed{\quad
           \sum_l\arctan\big(J(u_l)/C\big)<\pi/2 .
       \quad}                                                       \tag{2}
$$
特别 $J(u_1)J(u_2)<C^2$。没有两支撑的分离要求。$w=0$ 或 $S=\varnothing$ 时直接成立。若用 01 [交互 (1)][inter]的量纲，(1) 是该式在零场对所有单站对的要求，$C$ 对应常数倍 $1/g_R$。这里只在树上推得 (2)。

## 每个根各有一份源测度

固定一站 $o$ 作根，$u\ge0$ 非零，支在 $S$，$F(u)<1$。存在概率 $\pi$ 支在 $u$ 的正支撑上，使
$$
 \boxed{\qquad
         \frac{q_j(u)}{q_o(u)}
            \le\sum_{i\in S}\pi_i\frac{G_{ij}}{G_{io}}
                          \qquad(j\in V).
 \qquad}                                                            \tag{3}
$$
同一份 $\pi$ 同时支配所有 $j$。只取位于 $o$ 的下游无分枝链时，公式可以取等。

对每条边从两侧各算一份[向根传递 (1)](route.md)。记从 $i$ 一侧传到 $j$ 的相位为 $\beta_{i\to j}=\arctan(t_{ij}\tan\theta_{i\to j})$，其中 $\theta_{i\to j}$ 为删边后 $i$ 侧以 $i$ 为根时的总角。写
$$
                  \Theta_i=u_i+\sum_{k\sim i}\beta_{k\to i},
                               \qquad q_i=\tan\Theta_i .
$$
全部 $\Theta_i<\pi/2$。对子站 $i$ 和父站 $j$，给进入 $i$ 子树的边定义所需份额
$$
            b_i=\frac{G_{io}}{q_o}
                    \frac{q_i-t_{ij}q_j}{1-t_{ij}^2},
            \qquad b_o=1 .
$$
置 $g(\alpha,\theta)=\sin\alpha\,\cos(\theta-\alpha)/\cos\theta$。用正切和式，$t=t_{ij}$，$A=\tan\theta_{i\to j}, B=\tan\theta_{j\to i}$，有
$$
    q_i=\frac{A+tB}{1-tAB},\qquad q_j=\frac{B+tA}{1-tAB},
    \qquad
    b_i=\frac{G_{io}}{q_o}g(\theta_{i\to j},\Theta_i)
       =\frac{G_{jo}}{q_o}g(\beta_{i\to j},\Theta_j).
$$
两种表示使用 $G_{io}=tG_{jo}$。在 $0\le\alpha,\alpha',\ \alpha+\alpha'\le\theta<\pi/2$ 有
$$
  g(\alpha+\alpha',\theta)-g(\alpha,\theta)-g(\alpha',\theta)
      =\frac{2\sin\alpha\sin\alpha'\sin(\theta-\alpha-\alpha')}
                    {\cos\theta}\ge0 .
$$
所以 $b_i\ge\sum_{\pi(k)=i}b_k$，这里暂以 $\pi(k)$ 表父亲。根处也成立，因 $g(\Theta_o,\Theta_o)=q_o$。若直接取差作站质量，可能把质量留在无源分叉站。因此从根分派一单位质量，每站先给各子树其所需份额，余下任意放到本子树中有正角的站，可送到更深一层。空源子树的份额为零，非空者有严格正份额。由上式从根到叶可行，最终得到支在正角站上的概率 $\pi$。每个子树的质量至少 $b_i$。

记 $v_j=q_o\sum_i\pi_i G_{ij}/G_{io}$，则 $v_o=q_o$。从父亲 $j$ 到儿子 $i$ 时，
$$
          v_i-t_{ij}v_j=\frac{q_o(1-t_{ij}^2)}{G_{io}}
                              \pi(\text{$i$ 子树})\ge q_i-t_{ij}q_j .
$$
确实子树外各项抵消，子树内沿唯一通路分解二点函数即得。沿路径归纳得到 (3)。

## 找到一枚公用中心

赋予边 $e$ 长度 $-\log t_e$，加上边内部的全部点，得到实树。站间距离为 $-\log G_{ij}$。由于 (1) 包括 $i=j$，$S$ 中各站周围半径 $\log(C/m_i)$ 的闭球都合法，且两两相交。它们有公共点 $o$。具体证明是从任意基点出发，在各球中选离基点最近的点，取其中最深者。任取另一枚球，它和最深者所属球的交点通向基点时经过两最近点，所以最深者也在该球中。如 $o$ 在一条边的内部，把边分成两条，参数按相应长度取，乘积为原参数。由 (5) 的树律求和新站即可恢复旧律。新站不带原来的角或磁标。

现在 $G_{io}\ge m_i/C$ 对全部 $i\in S$ 成立，(3) 给每份角表
$$
                          J(u)\le C q_o(u).
$$
最后 $\phi_t(\theta)=\arctan(t\tan\theta)$ 在 $[0,\pi/2)$ 上非减、凸且从零开始，故在角和小于 $\pi/2$ 时超可加。按树的总角递推，整表在首根前保证各步均合法，且 $\Theta_o(\sum_l u_l)\ge\sum_l\Theta_o(u_l)$。这就证明了 (2)。

## 混合限制

对[保持配分的树分解](split.md)，(3) 中的源概率、中心和真空比较常数都可能随分枝而变。即便树权在一个角表上固定，$q_i$ 也只在该表上由 (6) 给出平均式。原图上的 (1) 不能逐树代入。这个缺口与[星图 (9)](star.md)不同，后者在单张给定图上就没有逐叶下盖。

[inter]: ../../20261211-c4-01-dilation-order/covariance/interaction.md
