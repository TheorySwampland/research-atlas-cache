# 用细化时的相对磁荷损失检验复原条件

**ising-05，Lacia，条件证明。** 沿用[端点复原 (1) 及选壁](restore.md)，先不设该稿 (2)。用 01 端[两盒合并 (2)](../../20261211-c4-01-dilation-order/rank/join.md)和本端[严格幂 (5)](../zero/forest.md)。下文只在已选的一棵树上作比较。首个估计与[一般摊平 (6)–(8)](../zero/carleson.md)同用分散与集中的划分，保留了无限细化后的磁荷，右端只付损失。

01 端[任意小荷树 (3)](../../20261211-c4-01-dilation-order/terminal/ratio.md#任意小荷树的三次和)有相同的有限层分散与集中论证。这里容许每个节点有任意固定共同归一上盖，再用无限树的第二次求和去掉所有叶费用。

## 有界归一磁荷的尾

写 $\nu=\nu_v$，$b_C=g_C q_C$。对任一节点 $A$ 假设
$$
                       \sup_{C\preceq A}b_C\le B<\infty .
$$
则
$$
       \boxed{\qquad
              \sum_{C\preceq A}g_C^2 q_C^3
                         \le C_B\big(q_A-\nu(A)\big).
       \qquad}                                                       \tag{1}
$$
不要求先知左边有限，$C_B$ 与 $A$ 无关。这里 $q_C$ 是固定胞上整份磁荷的极限，可非可加。把分枝为零的胞略去。令
$$
       e_C=g_C^2 q_C^3,\qquad
       d_C=q_C-\sum_{D\text{ 为 }C\text{ 的儿子}}q_D\ge0.
$$
对任意完整的有限子树望远镜求和，最后细胞的总磁荷趋于 $\nu(A)$，故 $\sum_{C\preceq A}d_C=q_A-\nu(A)$。

取充分大的 $L$。对每个 $C$ 令 $\mathcal L(C)$ 是其下首次 $r_D\le r_C/L$ 的反链，置
$$
          \Delta_C=q_C-\sum_{D\in\mathcal L(C)}q_D .
$$
反链中各盒的最长边在 $(r_C/(3L),r_C/L]$，长宽比至多三。每一枚 $D$ 仅属于至多 $N_0$ 枚 $\mathcal L(C)$，其中 $N_0$ 与 $L$ 无关。确实相应 $C$ 均在同一条链上且 $L r_D\le r_C<3Lr_D$，每三代最长边至少缩短到原来的 $2/3$。另一方面 $\Delta_C$ 为从 $C$ 至这份反链之前的 $d$ 之和。各项 $d_D$ 在所有 $\Delta_C$ 中的重数至多 $C_1(1+\log L)$。

下面证明每个 $C$ 有下列至少一项，
$$
 \begin{aligned}
        &e_C\le C_{B,L}\Delta_C,\qquad\text{或}\\
        &e_C\le (2N_0)^{-1}\sum_{D\in\mathcal L(C)}e_D .
 \end{aligned}                                                      \tag{2}
$$
若 $\Delta_C\ge q_C/4$，第一项成立。否则，这份反链含至多 $N_L\le C_2 L^3$ 枚盒，称 $q_D\ge q_C/(4N_L)$ 的盒为重盒。重盒共载至少 $q_C/2$。

* 若存在中心距离 $l\ge H r_C/L$ 的两枚重盒 $D,E$，在固定的 $C,D,E$ 上回到第 $i$ 行。将 $v_i\mathbf1_D,v_i\mathbf1_E$ 各自沿射线减至两份磁荷同为 $\lambda q_C$，取 $\lambda<1/(8N_L)$ 足够小。先取模型常数 $H$ 足够大，再取 $L$，最后取 $\lambda$，使 $g_i(l)\lambda q_C\lesssim L^\beta B\lambda$ 小于[两盒合并 (2)](../../20261211-c4-01-dilation-order/rank/join.md)的门槛，均对充分大的 $i$ 成立。两份窗半宽与距离的比至多 $1/H$，故交叉磁荷至少为 $c g_i(l)^2\lambda^3 q_C^3$。将两盒恢复至原剂量再加入其它盒，跨不同盒的增量由混合系数非负只会增加。固定有限份的极限给 $\Delta_C\ge c_{B,L}e_C$。
* 否则重盒共在半宽 $(H+1)r_C/L$ 的一只盒内，装球给至多 $N_H$ 枚，$N_H$ 与 $L$ 无关。滑动下幂和立方和给
  $$
      \sum_{D\in\mathcal L(C)}e_D
               \ge c L^{2\alpha} g_C^2(q_C/2)^3/N_H^2 .
  $$
  在 $H$ 之后把 $L$ 固定得充分大即得第二项。

将 (2) 在前 $n$ 代求和。第二项使用前 $n$ 代的能量不超过该段总和的一半，越过第 $n$ 代的部分只涉及再往下 $C_L$ 代。每一代至多 $B^2 q_A$，故前 $n$ 代总能量有与 $n$ 无关的上盖。于是全树能量有限。再在**全树**求和，第二项完整吸收，前述越界尾不再出现。第一项按 $\Delta$ 的重数给 (1)。

## 在没有共同归一上盖时

令 $\eta>0$ 为[严格幂 (5)](../zero/forest.md)的任一可用指数。以 $D_j(x)$ 表含 $x$ 的第 $j$ 代半开盒。若
$$
       \liminf_{j\to\infty}r_{D_j(x)}^\eta
            g_{D_j(x)}\nu(D_j(x))=0
                          \qquad\text{于 }\nu\text{ 几乎处处},       \tag{3}
$$
则自动有
$$
                     \sup_A g_A\nu(A)\le C_* .                     \tag{4}
$$
这里没有假设 $g_A q_A$ 有界。(3) 例如在局部球质量上盖 $\nu(Q_r(x))\le C_x r^s$、$s>\beta-\eta$ 于几乎每个点充分小尺度成立时满足。

固定 $A$。取第一次满足
$$
                 \nu(D)\le (r_A/r_D)^\eta/g_D
$$
的真后代。所得反链由 (3) 载有 $A$ 中的全部 $\nu$ 质量。对其中任意有限份，取各自几何中心和最长边为球心及半宽，用 $v_i\mathbf1_D$ 做输入。原矩形不交，同一半宽档的覆盖球有有界重数。合窗为 $v_i$ 的子窗，且 $J_i(v_i\mathbf1_D)\to q_D\ge\nu(D)$。故在[严格幂 (5)](../zero/forest.md)中取 $R=r_A$，先固定所取反链的这份有限部分，再令 $i\to\infty$，左边至少为 $g_A$ 乘相应的 $\nu(D)$ 的和。对所有有限部分取上确界给 (4)。

因此 (3) 及
$$
   \boxed{\qquad
       \lim_{m\to\infty}
            \sup_{\operatorname{depth} C\ge m,\,q_C>0}
                   \left(1-\frac{\nu(C)}{q_C}\right)=0
      \qquad}                                                        \tag{5}
$$
足以推出[端点复原 (3)–(4)](restore.md)。空上确界取零。确实 (5) 先保证充分深处 $q_C\le2\nu(C)$，由 (4) 有共同的 $B=2C_*$。再把上确界取得小于 $\epsilon^2/C_B$，用 (1) 得复原条件。也可只要 (5) 的上极限小于 $\min(1/2,\epsilon^2/C_{2C_*})$。

(3) 用于极限可加部分。(5) 约束无限细分时不可加增量所占的总比例。单有每代 $q_C$ 的最大值趋零或每次一代的增量比例趋零，不能由望远镜求和直接得 (5)。这里尚未断言 (5) 对任意首根前紧列自动成立。
