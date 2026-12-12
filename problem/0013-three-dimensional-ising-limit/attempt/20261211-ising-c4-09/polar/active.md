# 删盒压差控制活跃点的局部质量

采用[正硬钉二次损失 (1)–(3)](deletion.md)、[环带磁化 (1)](../annulus.md)、t13v [容量 (1)][packing]与[顶点稿 (3)–(5)](../vertex.md)的候选输入。这里不需要硬钉先满足小场条件。关键在于对支撑点只去掉自己，所有其它点的势在每层都可控制。

## 设置

以 $R\to\infty$ 为格宽分母，$q_r=G(0,\lfloor r\rfloor e_1)$，$u=1/\sqrt{q_R}$。有限正场支在 $B_{C_0R}$，以 $p_i\in[0,1]$ 参数化，真实格剂量为 $h_i=\operatorname{arctanh}p_i$。允许 $p_i=1$ 的正硬钉。令
$$
     A=\{i:p_i>0\},\qquad \mu=\frac1u\sum_i p_i\delta_{i/R}.
$$
以下 $m_i(h)$ 为原格磁化，不含 $u$。用 $h^{\circ i}$ 表抹除本站后的剂量。写
$$
       J=\lfloor\log_2 R\rfloor,\quad
       r_j=2^{-j}R,\qquad K_j=u^2 q_{r_j}\quad(0\le j\le J).
$$
格球 $B_r(i)$ 取闭最大范数球。$\mu$ 作用到格站集时先将它除以 $R$。

只需下面的假定，$A_0\ge1, p>0$ 固定，$p$ 无下标时为指数。
$$
     u\big(m_i(h^{\circ i})-
        m_i(h^{\circ i}|_{B_{r_j}(i)})\big)
           \le A_0(1+j)^p
             \qquad (i\in A,\ 0\le j\le J+1).                       \tag{1}
$$
$j=J+1$ 时 $r_j<1$，即内场为空。则有 $C$ 只依固定常数，使
$$
       \boxed{\quad
       \mu(B_{r_j}(i)\setminus\{i\})
                          \le C(1+j)^p/K_j
              \qquad(i\in A,\ 0\le j\le J).\quad}                 \tag{2}
$$
因此 $\mu$ 总质量有界。对实现实际切线 $X$ 的任一子列上的弱极限 $\nu$，有
$$
       \nu(B_s(x))\le C\frac{(1+|\log s|)^p}{K_X(s)}
                         \le C'(1+|\log s|)^p s^{2\alpha}
                \qquad (0<s\le1,\ x\in\mathbb R^3).               \tag{3}
$$
可按轴二点单位理解 $X$，固定倍数改单位只改常数。

## 从变分点取得假定

第 $j$ 层将原格删键分成直径至多 $r_j$ 的独立自由盒，记作 $G_j$，允许对平移或不同分法平均。令 $P$ 为零场归一的对数矩母函数，令
$$
           U(h)=\sum_{j=0}^{J+1} w_j
                           (P_G(h)-P_{G_j}(h)),\quad
           w_j\ge0,\qquad \sum_{l\ge j} w_l\ge c(1+j)^{-p}.
$$
例如层权可取相邻的 $(1+j)^{-p}$ 之差，最后一层并入余尾。差压在硬钉处按同一极限定义，因各站的 $\log\cosh h_i$ 相消。逐坐标微分在闭盒都连续，有
$$
 \partial_{p_i}(P_G-P_{G_j})
    =\frac{m_i(h^{\circ i})-m_i^{G_j}(h^{\circ i})}
            {(1+p_i m_i(h^{\circ i}))(1+p_i m_i^{G_j}(h^{\circ i}))}.
$$
分子非负，由 GKS。对任一 $l\ge j$，$m_i^{G_l}(h^{\circ i})\le m_i(h^{\circ i}|_{B_{r_j}(i)})$，故只要活跃点均有 $u\partial_{p_i}U\le C_1$，就有 (1)，可取 $A_0=1+4C_1/c$。

此条件适用于最大化[顶点稿](../vertex.md)的两表目标，给 $X$ 表另加 $-\delta U$，$\delta>0$ 固定，两表用同样的 $p_i$。也可令 $Y$ 用 $t p_i$，$0<t\le1$。确实活跃点向左可动，故 $\delta\partial_{p_i}U\le -\partial_{p_i} b_f^Y$，其它各项均随 $p_i$ 非增。$Y$ 表的整份背景中先撤去本站，记此时该表的 $b_i,c_i,\ell_i$ 取[顶点稿](../vertex.md)的单位，$m_i^\circ$ 用原自旋单位。单站有
$$
        b_f^Y(p_i)=b_f^Y(0)-\ell_i v-b_i c_i v^2,
               \qquad v=\frac{t p_i}{u(1+t p_i m_i^\circ)}.
$$
由 $\ell_i\le C,0\le b_i\le1,0\le c_i\le C$，右导数或左导数的模至多 $C'/u$，常数依固定倍率和分离几何。这只用了最大点的一阶必要条件，不需其它活跃站处在内点。

## 从小半径向外归纳

按严格滑动幂，有 $K_l/K_j\ge c 2^{2\alpha(l-j)}$ 对 $l\ge j$ 成立。写
$$
    E_j(i)=B_{r_j}(i)\setminus B_{r_{j+1}}(i),\qquad
    d_j=(1+j)^p/K_j .
$$
将证明对固定大 $D$ 和足够大 $j_0$，
$$
               \mu(E_j(i))\le D d_j
                        \qquad(i\in A,\ J\ge j\ge j_0).            \tag{4}
$$
先选 $D$，再选 $j_0$。从 $J$ 向下递推。给定本层 $j$，假设更小半径的 (4) 全部成立，故每个 $l>j$ 均有
$$
      \mu(B_{r_l}(x)\setminus\{x\})\le C_p D d_l
                                     \qquad(x\in A).                \tag{5}
$$
只需把几何级数相加。

固定 $i\in A$。选固定整数 $N$ 足够大，使 $B_{r_{j+N}}(i)$ 与 $E_j(i)$ 满足[相对下盖 (3)](deletion.md)的间隔。内场取 $A'=h^{\circ i}|_{B_{r_{j+N}}(i)}$，外场取 $B'=h|_{E_j(i)}$。若 $j+N>J$ 就取空内场，在 (1) 使用 $J+1$。由 (5)，相对下盖的误差至多
$$
          C\sum_{l\ge j+N} K_l
                 \mu(B_{r_l}(i)\setminus\{i\})^2
                \le C_p D^2 (1+j)^{2p}/K_j,
$$
和式截在 $J$。右端对 $j\ge j_0$ 可令其小于 $1/2$。于是由 (1) 和单调性
$$
      u m_i(B')\le4u(m_i(A'+B')-m_i(A'))
                               \le C_{p,N} A_0(1+j)^p .              \tag{6}
$$

剩下须将本环磁荷换回真实 $p_x$ 质量。用固定常数个半宽 $r_{j+1}$ 的格球覆盖 $A\cap E_j(i)$，各球中心可在此集合内选择。由 (5)
$$
           \mu(E_j(i))\le C_p D d_j+C/u.
$$
若 $j=J$，直接用常数个单站即可。令 $\lambda_x=p_x\mathbf1_{E_j(i)}(x)$。对任一 $x\in\operatorname{supp}\lambda$，容量稿的势满足
$$
   \sum_{n\ge0}q_{2^n}\lambda(B_{2^n}(x))^2
               \le C+C_p D^2 (1+j)^{2p}/K_j .                       \tag{7}
$$
事实上内于 $r_{j+1}$ 的各层先分出本站 $p_x\le1$，其余用 (5) 及相邻半径二点可比。较外各层用刚得的整环上盖，二点向外可按几何级数求和，$K_j/u^2\le1$。对其它点用最近支撑点与双倍半径。取 $j_0$ 大到第二项不超过一。按[容量稿 (1)][packing]，本环格磁荷 $a(B')\ge c u\mu(E_j(i))$，常数不依 $D,j_0$。于是[环带式 (1)](../annulus.md)给
$$
      u m_i(B')\ge c u q_{r_j} a(B')\ge c' K_j\mu(E_j(i)).
$$
与 (6) 合用得到 (4)。选 $D$ 大于所得的固定常数，再取 $j_0$ 保证上面两个小量条件，归纳闭合。

按 (5) 相加，(2) 对 $j\ge j_0$ 成立。全支撑可用固定数目的半径 $r_{j_0}$ 的球覆盖，各球取活跃中心，故总质量有统一上盖。剩下的层数固定，增大常数得 (2)。$J<j_0$ 时由格站总数的固定上盖直接处理。

## 极限与尾估计

一般 $x$ 的格球中只要有活跃站，至多扩大二倍半径即可移到某个活跃中心，多出的一站至多 $1/u$。固定半径时沿切线用开球的弱极限不等式，再放大半径以取得闭球，即得 (3)。还有一致的去自项平方势尾
$$
      \sup_{i\in A}\sum_{l\ge j} K_l
             \mu(B_{r_l}(i)\setminus\{i\})^2
                      \le C (1+j)^{2p}/K_j .                        \tag{8}
$$
线性势去自项则只直接得到 $\sum_{l=0}^j K_l\mu(E_l(i))\le C(1+j)^{p+1}$。这里不将其当作与 $j$ 无关的常数。(8) 不包含硬钉站自身的势。下一步若需近点二阶变分，仍须区别同站的精确消去与两个近站的热项。

[packing]: ../../20261211-ising-kac-fold/packing.md
