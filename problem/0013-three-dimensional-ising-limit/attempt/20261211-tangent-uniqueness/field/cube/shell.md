# 环带的平方磁荷与对数屏蔽

采用[有背景的 GHS 下盖 (1)–(2)](curvature.md)、t13v 的[环带接合 (3)–(7)](../../../20261211-ising-kac-fold/series.md)、ising-c4-05 的[清洁中转 (1)](../../../20261211-ising-c4-05/relay.md)及各稿的候选前提。模型同[加厚稿](saturation.md)。正场 $h$ 有限支撑，允许硬钉，原点不施场。记
$$
 \begin{aligned}
  h_j&=h\mathbf1_{\{2^j\le |x|_\infty<2^{j+1}\}},\qquad
  a_j=L(h_j),\qquad w_j=g_{2^j}a_j,\\
  S(h)&=\sum_{j\ge0}w_j^2,\qquad
  b(h)=\partial_0 L(h)=
       \lim_{|y|\to\infty}\frac{\Gamma_h(0,y)}{G(0,y)} .
 \end{aligned}
$$
其中 $L$ 是实际远端磁荷。$w_j\le C$，但非零项数不设上限。取 $-\log0=+\infty$。

## 结论

对任意这样的场，
$$
                  \boxed{\qquad -\log b(h)\ge c S(h).\qquad}        \tag{1}
$$
若另有一个固定开度的空锥，例如对某 $\theta>0$，
$$
       |x-t e_1|_\infty\ge\theta\max(t,|x|_\infty)
                      \quad(x\in\operatorname{supp}h,\ t\ge0),
                                                                        \tag{2}
$$
则有双侧界
$$
               \boxed{\quad c S(h)\le -\log b(h)
                                     \le C_\theta S(h).\quad}      \tag{3}
$$
特别允许任意密的正硬钉、任意弱的实场以及相邻环带相接。下界不需空锥和 $b(h)$ 的先验正下界。若闭合钉面围住原点，$b=0$ 而 $S$ 有限，故无几何条件不能照搬上界。对无限表，(1)、(3) 以有限截断后再取单调极限的 $b_\infty$ 成立，**不交换两个极限**。

## 下界

按从内到外的顺序加场，令 $M_j=L(\sum_{i=0}^j h_i)$，$M_{-1}=0$。在半宽 $2^{j+1}$ 的盒上使用[导数损失 (2)](curvature.md)，乘起得到
$$
         -\log b(h)\ge c\sum_{j\ge0} q_{2^j}(M_j^2-M_{j-1}^2).
$$
只写有限剂量即可，硬钉再取极限。所有差非负，而 $M_j\ge a_j$。由滑动幂，$\sum_{j\ge i}q_{2^j}\le Cq_{2^i}$，故
$$
    S(h)\le \sum_j q_{2^j}M_j^2
       \le C\sum_i q_{2^i}(M_i^2-M_{i-1}^2).
$$
这证明 (1)。

## 低费用的一段

下文用 (2)，记 $z_j=2^j e_1$。有依赖 $\theta$ 的固定整数 $m$ 和 $\delta>0$，使 $0\le i<j$ 时有
$$
   \sum_{l=\max(0,i-m)}^{j+m} w_l^2\le\delta
             \quad\Longrightarrow\quad
               \Gamma_h(z_i,z_j)\ge\tfrac12 G(z_i,z_j).
                                                                        \tag{4}
$$
先记 $r=2^i,t=2^j$。取 $m$ 大，若 $i>m$，将半宽 $2^{i-m}-1$ 的完整内盒钉正。外侧则将半宽 $2^{j+m+1}$ 的盒壁全钉正。其间保留原有 $h$。由 GHS，协方差只会减小。外壁以外的全部场可由 Markov 性去掉。若 $i\le m$，不加内盒。

在此更强的场上用[环带接合 (5)–(6)](../../../20261211-ising-kac-fold/series.md)。该稿有限图证明的两根可任取 $z_i,z_j$，分组仍以原点为心。把内盒整体记作第 $i-m-1$ 组，外壁整体记作第 $j+m+1$ 组。设各组为 $V_l$，对应 $v_l=g_{2^l}L(V_l)$，不存在的组取零。接合给
$$
 \begin{aligned}
     1-\frac{\Gamma_{\sum V_l}(z_i,z_j)}{G(z_i,z_j)}
      &\le \sum_l\frac{m_{V_l+V_{l+1}}(z_i)m_{V_l+V_{l+1}}(z_j)}
                             {G(z_i,z_j)}
              +C\sum_{l+2\le k}\frac{g_{2^k}}{g_{2^l}}v_l v_k .
 \end{aligned}                                                       \tag{5}
$$
相隔至少两档的组仍有大半径固定比例的分离距，内盒不用避开原点。该处的对数配分交互上盖按相同的分盒论证成立。硬钉先按有限剂量使用 (5)，再取极限。

对原组由空锥及[环带稿 (3)](../../../20261211-ising-kac-fold/series.md)知
$$
        m_{V_l}(z_p)\le C_\theta q_{\max(2^l,2^p)} L(V_l),
                    \quad p=i,j.
$$
两个人工组亦满足此式，因为它们在两端之外足够远。又 $G(z_i,z_j)\asymp q_t$，所以 (5) 第一项中仅含原组的部分至多 $C_\theta\delta$。若一对含内盒，其代价至多 $C_\theta q_r/q_{2^{i-m-1}}$，含外壁的至多 $C_\theta q_{2^{j+m+1}}/q_t$。这里使用两组均有 $v_l\le C$，同对半径只差固定倍，磁化可用 GHS 拆开。人工组不能与彼此相邻。

(5) 第二项中原组配对之和至多 $C\delta$，一个人工组与原组配对至多 $C\sqrt\delta$，因为滑动幂使倍率核按档距几何衰减。两个不同人工组的乘积项至多 $C2^{-2am}$，其中 $a>1/2$ 是滑动幂下端。故 (5) 总量至多
$C_\theta(\delta+\sqrt\delta+2^{-2am})$。先定 $m$ 再定 $\delta$ 即得 (4)。

## 经清洁轴接合

任意相邻两档，即使费用大，仍有
$$
                  \Gamma_h(z_i,z_{i+1})\ge c_\theta q_{2^i}.         \tag{6}
$$
确实在两点间的轴上每处有半宽 $c\theta 2^i$ 的完整无场盒，故轴上磁化至多 $C_\theta g_{2^i}$。选足够短的固定比例步长，GKS 给 $\Gamma_h(u,v)\ge G(u,v)-m_u m_v\ge c q_{2^i}$，在短步长时由滑动幂确保。再用[清洁中转 (1)](../../../20261211-ising-c4-05/relay.md)沿有限步链相乘，每个中间点除以 $q_{2^i}$ 并付固定常数，得 (6)。对半宽不足一格的有限个起始档，轴上相邻自旋未施场，条件于其余自旋后仍有有限场和固定正键，二值协方差有固定正下界。由 FKG 和二值中转得 (6) 及 $\Gamma_h(0,z_0)\ge c$。

给定任一 $N$，在轴上从 $z_0$ 走到 $z_N$，划分为不超过 $C_{m,\delta}(1+S)$ 段，使每段满足 (4) 或仅走一步。具体令 $c_i=\sum_{l:\,|l-i|\le m} w_l^2$，有 $\sum c_i\le(2m+1)S$。给每条单位边 $[i,i+1]$ 分派费用 $c_i+c_{i+1}$。单边费用大于 $\delta$ 的单独成段，其余从左到右贪心分成总费用至多 $\delta$ 的极大连续段。相邻两段总费用超过 $\delta$，段数符合上盖。费用低的段 $[i,j]$ 覆盖 (4) 左端的全部档位。

在每个分段点的清洁盒使用中转 (1)，其半宽取 $c\theta 2^i$，保证两头均在盒外，有限个起始档仍用二值中转。由 (4)、(6) 每段末端给出的 $q_{2^j}$ 恰可支付下一步中转的分母。因此
$$
           \Gamma_h(0,z_N)\ge e^{-C_\theta(1+S)}q_{2^N}.
$$
固定有限支撑送 $N\to\infty$ 即有 $-\log b(h)\le C_\theta(1+S)$。若 $S$ 充分小，直接用[环带稿 (6)–(7)](../../../20261211-ising-kac-fold/series.md)于根 $0$ 和无穷远得 $1-b(h)\le C S$。两界合并得到 (3)。

## 倍率比较

按[逐站容量比较 (7)](../../defect/capacity.md)，把支撑逐站乘整数 $k\ge1$、各站强度不变，所得场记为 $h^{[k]}$。空锥保持不变，且
$$
       c_\theta k^{-2b}[-\log b(h)]\le -\log b(h^{[k]})
                      \le C_\theta k^{2b-2a}[-\log b(h)] .
$$
确实每份原组膨胀后与至多两份相邻新组相交，每份新组也至多读两份旧组。分成这些交片，以单调性和次可加性分别控制原组和新组的平方荷。每片的荷放大率在 $c,Ck^b$ 之间，$q$ 比在 $c k^{-2b},C k^{-2a}$ 之间。求和后用 (3) 即得。此界仍允许随非零环带数增长的对数差。
