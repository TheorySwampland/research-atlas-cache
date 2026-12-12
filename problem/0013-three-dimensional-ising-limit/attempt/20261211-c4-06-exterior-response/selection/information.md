# 给定标记路径后的观测信息与小行和的线性费用

ising-06 内部 selection，Lacia，2026-12-12 UTC。原格条件证明。采用[交换差分 (3)–(5)](gradient.md)、[有源分量碰盒 (8)](entropy.md)及相同上游。对 t16v [一次复制的原站微分对偶 (1)][decision]，在任意匹配、任意表长、任意二值叶强度下，将小精度行和时的平方根损失改为线性损失。这里控制的是固定路径后**沿路积分值**与全部观测的条件互信息，不包含路径本身的信息。证法允许中间观测表的每个站被几枚邻站替换。

## 结论

沿用[交换差分](gradient.md)的全部记号。两份原格各取有限非空标号表，按相同标号配对。真站对应 $\theta_X=\theta_Y=1$，一般二值叶强度在 $(0,1]$。$R_{a,j}=\theta_a^2\sum_{i\ne j}G_{a,ji}$，$G_{a,ji}$ 表原站二点。令 $M=\max_{a,j}R_{a,j}$，$R=\sum_{a,j}w_jR_{a,j}$。存在题定原格常数 $m_0>0,C<\infty$，使

$$
           \boxed{\quad M\le m_0\quad\Longrightarrow\quad
               |J_g-1|\le C R
                \quad\text{对全部互补单调读数 }g.\quad}             \tag{1}
$$

读数的次数、整表非对角二点平方和、直径与最小叶强度都不计入常数。作为中间结果，以下 (2) 只要求中间表精度行和有任意固定上盖。

## 条件互信息

先在一层固定标记根 $o_*$。路径远端送无穷，用 $L$ 记路径及其访问数，$t$ 为沿路积分值，$A,B$ 为 01 [路径 (1)][path]的两张表。为了避免无穷路径条件化的歧义，以下熵、条件均值和鞅均先在有限宿主与固定远端上计算，估计表示先自由耗尽再送远端的上极限。表、揭示顺序及所用盒先全部固定。只用[反向熵 (6)、(8)](entropy.md)时，右侧的二点比在这两个极限中才换成一。

给有限观测表 $E$，站位互异，不含标记根。给定 $A$ 后在各站独立产生二值 $W_i$，均值 $\alpha A_i$，强度 $0<\alpha\le1$。允许用只依赖 $L$ 的事件 $\mathcal B$ 截取。要求 $\alpha\le 1/\sqrt2$ 或在 $\mathcal B$ 上 $L$ 远离 $E$，即没有访问其中任何一站。记 $q_i=G(o_*,i)$。则

$$
 \boxed{\quad
   E_L\big[\mathbf1_{\mathcal B}\, I(t;W_E\mid L)\big]
       \le C e^{C N}\alpha^2\sum_{i\in E}q_i,\qquad
     N=\max_{i\in E}\alpha^2\sum_{k\in E\setminus\{i\}}G_{ik}.
 \quad}                                                            \tag{2}
$$

左端在每个固定 $L$ 的条件律下先算互信息，再对 $L$ 平均。空表作零。

## 逐位的条件方差

给定 $L$ 及已读的 $W_S$，$S\subset E$，在这个条件下用 $\mathbb E_t$、$\operatorname{Var}_t$ 记 $t$ 的后验平均及方差。对未读站 $i,k$ 写

$$
 \begin{aligned}
       m_i(t)&=E[A_i\mid L,t,W_S],&
       C_{ik}(t)&=\operatorname{Cov}(A_i,A_k\mid L,t,W_S),\\
       v_i&=\operatorname{Var}_t m_i(t),&
       z_i(S)&=E[\mathbf1_{\mathcal B} v_i].
 \end{aligned}
$$

依赖 $S,L,W_S$ 的记号在左边略去。后验 $t$ 是正关联的。确实，固定 $L$ 后原积分为铁磁测度，给定 $W_S$ 只多出非负的单站因子。用有限网格近似及 FKG，再取边际即可。每个 $m_i(t)$ 对 $t$ 递增。若 $i$ 在路径上则为 $t_i$，否则是余图实场的磁化。对不同的 $i,k$，即使已有硬钉，仍有 $0\le C_{ik}(t)\le G_{ik}$。当任一位在路径上时条件协方差为零。

初始 $z_i(\varnothing)\le q_i$ 由[条件均值平方 (6)](entropy.md)。关键递推为

$$
        z_i(S\cup\{k\})\le z_i(S)+C\alpha^2 G_{ik}
                       [z_i(S)+z_k(S)+q_i+q_k].                   \tag{3}
$$

下面分别处理远近两类路径及揭示一步的代数。

## 协方差随沿路值的变化

有

$$
       E[\mathbf1_{\mathcal B}\operatorname{Var}_t C_{ik}(t)]
             \le C G_{ik}[z_i(S)+z_k(S)+q_i+q_k].                 \tag{4}
$$

设 $d=|i-k|_\infty$，先看 $d$ 充分大且路径与两站距离都大于 $d/8$ 的记录。在两站各取半宽 $\lfloor d/16\rfloor$ 的小盒。给定两盒外面后，内区独立，中心预测 $P_i,P_k$ 是外壁的递增函数，固定 $W_S$ 后不再显含 $t$。在任意已有实场及硬钉下，其振幅都至多 $C g_d$，由[共同实场的壁差][wall]及正壁一臂。$g_d^2$ 与 $G_{ik}$ 可比。若 $t'\ge t$，外壁有单调耦合，故

$$
      |C_{ik}(t')-C_{ik}(t)|
            \le C g_d[m_i(t')-m_i(t)+m_k(t')-m_k(t)] .
$$

确实，协方差等于两预测的协方差，先将两份预测各自减去一个不随 $t$ 改变的常数使绝对值至多 $C g_d$，再比较乘积期望与均值之积。于是 $C g_d(m_i+m_k)\pm C_{ik}$ 对 $t$ 皆递增，两者协方差非负，给出 $\operatorname{Var}_t C_{ik}\le C G_{ik}(v_i+v_k)$。

若路径距 $i$ 至多 $d/8$，只用 $G_{ik}^2$ 上盖条件方差。这类路径的概率至多 $C q_i/G_{ik}$。确实，当 $d/8\le|i-o_*|_\infty/4$ 时用[碰盒 (8)](entropy.md)，否则 $q_i\ge c G_{ik}$。距 $k$ 近时对调。不能在这些路径上继续使用前一段的无路径小盒。$d$ 有界时也可按同一思路分开，路径不含两站时直接用单站预测和 $g_d\asymp1$，命中时用单站命中上盖。因所分事件只读 $L$，平均 $W_S$ 后即得 (4)。

## 揭示一步

固定 $L,W_S$，令 $\bar m_k=\mathbb E_t m_k$，$\bar C=\operatorname{Cov}(A_i,A_k\mid L,W_S)$。由全协方差及后验正关联，$\bar C\ge\mathbb E_t C_{ik}\ge0$。定义 $f(x)=(1-\alpha^2x^2)^{-1}$。在 $\mathcal B$ 上，相关的 $m_k,\bar m_k$ 值域中，$f$ 及前两阶导数有统一上盖。弱叶由 $\alpha\le1/\sqrt2$ 保证，真站用未访站的有限能量。

由二值条件回归，加入 $W_k$ 后的 $v_i'$ 满足

$$
 E[v_i'\mid L,W_S]-v_i
    =\alpha^2\big[\mathbb E_t(C_{ik}^2 f(m_k))
                                      -\bar C^2 f(\bar m_k)\big].
$$

这就是给定 $t$ 和未给定 $t$ 两种 $A_i$ 预测二矩的增量之差。右边括号至多
$C[\operatorname{Var}_t C_{ik}+G_{ik}^2 v_k]$。先将 $\bar C$ 换为 $\mathbb E_t C_{ik}$，用 $f(\bar m_k)$ 的常数部分得到第一项。余部拆成均值乘积和协方差。Taylor 给 $|\mathbb E_t f(m_k)-f(\bar m_k)|\le C v_k$，协方差绝对值至多 $C G_{ik}\sqrt{\operatorname{Var}_t C_{ik}}\sqrt{v_k}$。平均并用 (4) 即得 (3)。

对每步的条件互信息，二值相对熵用均值差的平方上盖，故揭出 $W_k$ 至多付 $C\alpha^2 z_k(S)$，已计 $\mathcal B$ 的指示。只须控制揭示前的 $z_k$ 之和。将 $b_i=z_i+q_i$ 代入 (3)，初值至多 $2q_i$，读 $k$ 的更新为

$$
       b_i\ \longleftarrow\ b_i+C\alpha^2G_{ik}(b_i+b_k)
                      \qquad (i\ne k).
$$

这是确定的非负上盖递推。允许对已经读过的其它位也继续作相同上盖更新，保留本次 $k$ 自己的值。将揭示顺序取均匀随机排列。从每个待揭示项向前展开，选取 $m$ 次非恒等项时，所用的 $m$ 枚更新标号互异且按指定顺序出现。这一事件的概率至多 $1/m!$。每次非恒等更新为非负矩阵 $D_k$，其中 $(D_k b)_i=C\alpha^2G_{ik}(b_i+b_k)$ 对 $i\ne k$，第 $k$ 行为零。去掉互异及待揭示位置的限制，用 $(\sum_k D_k)^m$ 上盖相应乘积之和。$\sum_k D_k$ 的最大列和至多 $2CN$。故揭示前各项的期望总和至多 $2e^{2CN}\sum_i q_i$。互信息链式法则的左边与顺序无关，这就证明 (2)。

## 用信息控制真站差分

在[交换差分 (4)](gradient.md)中，根为 $j=o_*$。另一层固定，略去层标。对任意只读标记符号 $U_{-j}$ 的 $0\le h\le1$，要证

$$
            \theta\left|\sum_{i\ne j} E_j[B_i\partial_i h(U)]\right|
                             \le C R_j.                            \tag{5}
$$

这里 $E_j$ 取标记平均。写 $b_i(L,t)=E[B_i\mid L,t]$，$b=(b_i)_{i\ne j}$。固定 $L$ 后 $\mathbb E[b\mid L]=0$，由整体翻号。由[条件均值平方 (6)](entropy.md) 得 $E_j\|b\|_2^2\le\sum_{i\ne j}G_{ji}$。

若 $\theta\le1/2$，在其它全部站先读 $\alpha=\sqrt2\theta$ 的叶 $W$，再过强度 $1/\sqrt2$ 的独立二值通道得到 $U$。取 $\mathcal B$ 为全集，(2) 给 $I(t;W\mid L)$ 的平均至多 $C R_j$。

若 $\theta>1/2$，将 $m_0$ 取得足够小，使其它表站与根两两距离至少十。确实，任意有界距离的二点有统一正下盖。取 $E$ 为各个 $i\ne j$ 所有六枚最近邻的并，取 $\alpha=1$。$\mathcal B$ 表示路径不碰这些站也不碰任何 $i\ne j$。补事件概率至多 $C R_j$，由[单站碰率](entropy.md)及 GKS 的有界位移比较。$N$ 有模型统一上盖，因为每站邻居组内只有固定多个读数，组间二点至多相应中心二点乘常数。同样 $\sum_{u\in E}q_u\le C R_j$。故 (2) 在 $\mathcal B$ 上给出同样的信息上盖。补事件对 (5) 的贡献至多 $C R_j$，因为[交换差分 (5)](gradient.md)的四组条件积分可保留任一只依赖 $L$ 的事件指示，再对二矩上盖 $C R_j$ 与补事件概率用 Cauchy。这里先使用四组原变量，未先把它们投到可见表上。

在两种情形的 $\mathcal B$ 上，给定 $L,t,W$ 后 $U_{-j}$ 都是条件独立符号，均值 $a_i$ 只依赖 $L,W$，且 $|a_i|\le1-c$。真站情形由六邻站给定后的 Gibbs 条件律及有限能量。$B_i$ 可换为 $b_i$，因为路径外两份条件独立，路径上 $B_i=t_i$。随后只需用 $b' = E[b\mid L,W]$。于是 (5) 左侧在此事件的部分至多

$$
     \theta E_j\left[\mathbf1_{\mathcal B}
         \left|h(U)\sum_{i\ne j} b'_i\frac{U_i-a_i}{1-a_i^2}\right|\right]
        \le C\theta E_j[\mathbf1_{\mathcal B}\|b'\|_2].
$$

最后一步用了条件独立与 $|h|\le1$。对固定 $L,W$，记 $t$ 在读 $W$ 前后的律为 $\lambda,\lambda'$。则

$$
        \|b'\|_2=
        \left\|\int b\,(d\lambda'-d\lambda)\right\|_2
           \le\left[2\int\|b\|_2^2(d\lambda'+d\lambda)\right]^{1/2}
                                          D(\lambda'\Vert\lambda)^{1/2}.
$$

将密度差按平方根的和与差分解，用 Cauchy 和平方根距离平方至多相对熵。平均再用 Cauchy，右端乘 $\theta$ 至多 $C\theta[(\sum_{i\ne j}G_{ji}) R_j]^{1/2}=C R_j$。这就证明 (5)。

## 回到对偶

两层分别应用 (5)，按[交换差分 (4)](gradient.md)及 $w_j$ 相加，普通差分的总期望与 $J_g$ 相差至多 $C R$。普通差分中对另一层的第 $j$ 位换成公平符号，换完两份期望恰好相加为一。每次替换代价至多 $C R_{a,j}$，因为普通样本逐位给定其它坐标时，本站预测的每步增量至多 $C\theta_a^2 G_{a,ji}$，见[交换差分 (2) 的证明](gradient.md)。这里直接求绝对值和，不再用平方和的粗上盖。故得 (1)。

## 范围与版本

(2) 对任意排列取平均来证明一个次序无关的互信息上盖。它本身没有比较两层，亦没有在每一层历史中重新置零先验。$N$ 很大时指数代价未受控制。(1) 对剪切也有效，不能由此排除[逐次可达的费用][attain]，尚未证明 Comparator C。

所用[交换差分](gradient.md)、[反向熵](entropy.md)、01 路径、t16x 共同实场、t16v 一次复制和可达主值的 Git blob 前缀依次为 `fa720b7d51d5`、`5bb0fec0d750`、`334e3c6b6a4d`、`322ed3f8b7ff`、`2afdcc6efd80`、`eb56a7124eff`。写作时 atlas 缓存 HEAD 为 `8efba1929527554f7a5823e86511d27c7c3a9702`。

[path]: ../../20261211-c4-01-dilation-order/phase/path.md
[wall]: ../../20261211-ising-kac-fold/derivative.md
[decision]: ../../20261211-tangent-uniqueness/transport/skeleton/decision.md
[attain]: ../../20261211-tangent-uniqueness/transport/skeleton/attain.md
