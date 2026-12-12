# 折叠电流触碰整盒的概率由两盒分别接线的二点上盖

固定三维最近邻临界零场自由态，记 $B_r=[-r,r]^3\cap\mathbb Z^3$，$q_r=G(0,re_1)$，$g_r=\sqrt{q_r}$，$a_r^+$ 是 $B_r$ 的内边界全钉正时中心磁化。设
$$
                       a_r^+\le K g_r .                              \tag{1}
$$
在一张格点反射面 $\Pi$ 前的开半空间内取盒 $W=x+B_r$，其中心到 $\Pi$ 距离为 $R\ge2r$。沿用[非高斯子列稿 §3](../../20261211-critical-magnetic-path/paper/reflection.tex) 的折叠电流定义，$A$ 为折后连到反射面的全部点。则
$$
 \boxed{\quad\mathbb P(A\cap W\ne\varnothing)
      \le G_{W,\theta W}^{\rm wire}(a,b)
      \le C_K q_R/q_r .\quad}                                     \tag{2}
$$
这里 $a,b$ 为分别把两盒各收缩为**一个自由顶点**后的两个顶点。不把这两个顶点互相连接。右端没有要求 $R$ 也是好尺度。概率适用于任一对称自由耗尽的附面集局部弱极限。

## 有限反射图的比较

令 $\Gamma$ 是对称有限自由图，$H$ 为开正半图，不允许边直接跨越站镜。此段允许 $W\subset H$ 为任意非空集合。在一个无源电流中沿站镜折叠，揭出含镜面各站的全部折叠分量，保留已揭点上的实际两侧整数、面内整数及所有出边为零。余下两侧都在 $D=H\setminus A$ 上，各为自由无源电流，配分因子 $Z_D^2$。$Z$ 用公平独立先验归一化的自旋配分。

在 $A$ 避开 $W$ 的记录上，改为分别收缩 $W$ 和 $\theta W$。保留平行边的格边标签，去掉收缩产生的自环。收缩没有改变揭示部分的权重，仍有且仅有原来的这些避开记录。对任一含 $W$ 的图 $U$，记 $E_W$ 为 $W$ 上所有自旋同号，$J(W)$ 为两端都在 $W$ 的边强度之和，则
$$
          Z_{U/W}/Z_U=2^{|W|-1} e^{-J(W)}\,\mu_U(E_W).
$$
两盒同时收缩时对应两份常数和一个联合概率。故每份保留记录在新图上的概率与原图的比值恰为
$$
         \frac{\mu_D(E_W)^2}{\mu_\Gamma(E_W\cap E_{\theta W})}
           \le 1 .                                                   \tag{3}
$$
确实，固定 $w\in W$，指标 $\mathbf1_{E_W}=\prod_{v\in W\setminus\{w\}}(1+\sigma_v\sigma_w)/2$ 为非负系数的偶自旋单项式之和。GKS 给 $\mu_D(E_W)\le\mu_\Gamma(E_W)$ 和 $\mu_\Gamma(E_W\cap E_{\theta W})\ge\mu_\Gamma(E_W)^2$。求和后收缩图的避开概率至多是原图避开概率。反射换源把收缩图中 $a$ 的附面概率准确写成 $G_{W,\theta W}^{\rm wire}(a,b)$。这证明 (2) 的第一步，未主张一般无源整数电流的随机单调性。

## 一盒与远站

在全格上写 $m_U(z)$ 为将有限集 $U$ 钉正后的磁化，它等于只收缩 $U$ 后从自由顶点至 $z$ 的零场二点。用[多壳磁化预算](../scale/shell.md) 和 (1)，对任意给定的 $\epsilon>0$ 有一枚 $16r\le s\le L_{K,\epsilon}r$，使
$$
          \max_{i\in F}m_W(i)\le\epsilon g_s,\qquad F=x+\partial B_s. \tag{4}
$$
在全格中 $F$ 内任意两点二点至少 $c_0 q_s$，由 MMS 与定倍比较，收缩只使该下界增加。记 $C_0=2/c_0$。对距 $x$ 为 $t\ge 2s$ 的任一 $y$，由[正障碍 (5)](../core/barrier.md) 在只收缩 $W$ 的图上得到
$$
 m_W(y)\le C_0 q_s^{-1}\max_{i\in F}m_W(i)
                           \max_{j\in F} Q(j,y),
$$
其中 $Q$ 为该图的二点。条件于 $a=+$，两个普通站的乘积均值不变，截断二点由 GHS 及删点比较上盖于原全格二点。于是
$$
 Q(j,y)\le G(j,y)+m_W(j)m_W(y)\le C q_t+\epsilon g_s m_W(y).
$$
取 $\epsilon$ 充分小使 $4 C_0\epsilon^2<1/2$，吸收末项并利用 $s/r$ 有界，得
$$
                 m_W(y)\le C_K q_t/g_r .                             \tag{5}
$$
在 $2r\le t<2s$ 时，$m_W(y)\le a_r^+$，调整常数也有 (5)。各收缩图计算均可先在有限自由盒应用障碍不等式，再于固定 $r,s,t$ 耗尽，利用条件有限站自旋的概率严格正。多壳选择只在极限图上使用。

## 两盒与借道项

收缩任意不交的 $U,V$ 为两个自由顶点 $a,b$，记相关为 $d\in[0,1)$，各普通站到两顶点的二点为 $Q(i,a),Q(i,b)$。分别把端点固定为 $++,+-$，得普通站的磁化 $m_i^{++},m_i^{+-}$。令
$$
        u_i=(m_i^{++}+m_i^{+-})/2,\quad
        v_i=(m_i^{++}-m_i^{+-})/2 .
$$
翻号与 [Ding–Song–Sun 定理 1.1](https://arxiv.org/pdf/2107.09243#page=2) 给 $0\le u_i\le m_U(i)$、$0\le v_i\le m_V(i)$。例如 $2u_i$ 是 $V$ 固定正时把 $U$ 由负改正的磁化增量。比较时可在原图固定 $V$ 后删去它，保留相应外场，再撤去此外场并用 GKS 补回 $V$。按两端是否同号取平均给出
$$
          Q(i,a)=u_i+d v_i,\qquad Q(i,b)=v_i+d u_i .                 \tag{6}
$$
因此对于 (4) 的壳，若 $U=W$，$M=\max_{i\in F}m_V(i)$，且 $V$ 在壳外，则
$$
                d\le C_0 (\epsilon+d M/g_s)(M/g_s+d\epsilon).
$$
当 $M/g_s\le\epsilon$ 时吸收含 $d$ 的项，反之用 $d\le1$，两者给
$$
                         d\le C_K M/g_r.                            \tag{7}
$$

取 $V=\theta W$，$R$ 超过足够大固定倍的 $r$ 时，由 (5) 得 $M\le C_K q_R/g_r$。其余距离用 $d\le1$ 即可。这证明 (2)。同理两枚半径 $r,l$ 的盒各满足 (1)，中心距 $t\ge 4\max(r,l)$，则
$$
            G_{B_r,B_l}^{\rm wire}(a,b)\le C_K q_t/(g_r g_l).        \tag{8}
$$
若 $t<2s$，从一盒外看另一盒可先合并到同阶的两盒，或直接从较小的盒使用 (7)。具体地，先设 $r\le l$，$t<2s\le2L_{K,\epsilon}r$ 已给 $t/r$ 有界，此时 (8) 的右端调整常数就至少为一。

## 不接线的预定命中表

令 $S$ 在 $W$ 内每层取一站，如[路径记录 (7)](wire.md)。由 FK 边界条件单调性及 (5)，对任意距中心 $t\ge 2r$ 的站 $y$ 有
$$
           c q_t/g_r\le\phi(y\leftrightarrow S)
               \le\phi(y\leftrightarrow W)\le C_K q_t/g_r.          \tag{9}
$$
于是[路径记录 (9)](wire.md)适用于任意大的远点距离，并且只要求被命中的盒在好尺度。两个相距 $t\ge4\max(r,l)$ 的好盒也可各取这样的稀表，普通 FK 的两表之间连接概率与 $q_t/(g_rg_l)$ 双侧可比。上界是 (8)。下面补出下界。

记各簇的两表命中数为 $N_C,M_C$，$Z=\sum_C N_C M_C$。由二点比较 $E Z\asymp r l q_t$。固定第二表的一点 $y$，(8) 式的根版本（[路径稿](wire.md)）与一阶界插值给
$$
 E\sum_C N_C^3 M_C
     =\sum_{y\in S_2} E N_{C(y)}^3\le C l(q_t/g_r)(r g_r)^3
     \le C(r g_r)^2 E Z.
$$
另侧同理，故 $E\sum N_C^2 M_C^2\le C r g_r l g_l E Z$。在 $E Z^2$ 中，不同簇的贡献至多 $(E Z)^2$，因为揭出第一簇后第二簇在余域的连通由全格上盖。于是二阶矩给 $\Pr(Z>0)\ge c q_t/(g_r g_l)$。这一下界不需要 (1)。
