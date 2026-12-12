# 弱竖键下给定外记录的一色臂

ising-04，Lacia。原模型是题设三维最近邻、单位耦合、精确临界、零场、无限体积自由态。以下只在有限辅助图中证明比较，沿用 [内向两臂](order/local.md) 的记号。关键前提为 t16v 的 [分隔补偿 (4)–(5)](../20261211-tangent-uniqueness/core/barrier.md#只用线性响应的形式)、[局部 Harnack (3)–(10)](../20261211-tangent-uniqueness/harnack/local.md)、[分区 (1)–(4)](../20261211-tangent-uniqueness/box/sector.md)、[小盒指数矩 (4)](../20261211-tangent-uniqueness/harnack/antisymmetric.md#任意有号边界下的小盒倾斜) 及 [本端钉面 (3)–(4)](wall.md#条件均值)。上游保留候选状态。

## 模型和结论

$B_s(z)$ 是格上最大范数球，$\mathcal B_s(z)$ 是它的两个物理层。层内完整时为原格临界键，层间每站一条竖键，强度在 $[0,\lambda]$ 内，可不相等。记单层原格的 $q_s=G(0,se_1),g_s=\sqrt{q_s},u_s=s^3q_s$，滑动幂为 $1/2<\alpha\le\beta<3/4$。外部任意有限零场铁磁图均允许。另取整图的两份独立副本 $\sigma,\tau$，令 $D$ 为两符号相反的站，$E$ 为其余，分别在诱导图上取双倍键的零场 FK 实键。勿将物理层与这两份副本混同。

有固定 $L,C$ 及 $b_*>0$。若 $\mathcal B_{Ls}(z)$ 内完整，$\lambda u_s\le b_*$，$s$ 充分大，给出开内盒以外的分区和外外实键，不给出簇符号。在此条件下，记 $x$ 为任一外部 $D$ 站。对每个 $y\in B_s(z)$，
$$
 \boxed{\qquad
     \Pr(x\xleftrightarrow{D}\mathcal B_s(z)\mid{\rm out})
        \le \frac C{g_s}
                  \sum_{\ell=1}^2
                     \Pr(x\xleftrightarrow{D}(y,\ell)\mid{\rm out}) .
          \qquad}                                                   \tag{1}
$$
连通允许经过外记录。特别对于 $B_{s'}(z')\subset B_s(z)$，$s'\ge c_0s$，左侧至多为命中 $\mathcal B_{s'}(z')$ 的条件概率乘 $C_{c_0}$。确实，在 $y=z'$ 处命中以后必须有各相应站至 $s'$ 边界的单臂。先给出这个小盒以外资料，外根首次到达小盒已定，内站单臂至多 $C g_{s'}$，由 [内向稿的单站上盖](order/local.md#条件上盖与局部改权)。两式对换 $D,E$ 仍成立。

## 带物理层求和的 Harnack 估计

先不作副本分区。在任一有完整 $\mathcal B_{L_1 r}(o)$ 的有限零场图上，以 $Q$ 记二点。取 $L_1$ 固定充分大，$\lambda u_{L_1 r}\le1$。若 $a$ 在外面，令
$$
        f_\ell(y)=Q(a,(y,\ell)),\qquad f(y)=f_1(y)+f_2(y).
$$
则
$$
                    \max_{B_r(o)} f\le C\min_{B_r(o)} f .           \tag{2}
$$
只要求这两层内部的键如上。内点 $v,w\in\mathcal B_{6r}(o)$ 若空间距为 $d$，有
$$
    Q(v,w)\le C q_{1\vee d},\qquad
    Q(v,w)\ge c q_{1\vee d}\quad\text{若两站在同一物理层}.
$$
下盖去掉其它层及外键后用 [自由内点 (5)](../20261211-tangent-uniqueness/harnack/local.md#完整内盒的两点)。上盖在外圈收为一点后钉正，用钉面磁化 $C g_r$ 及截断二点上盖。截断同层可用 [无钉层间二点 (5)](gradient/layer.md#全部格宽共用的层间二点界) 中未耦合核加 $C q_r$，异层至多 $C q_r$，在 $r$ 的物理单位下剂量有界。

给出适应两层的 (2) 证明。按 [局部稿 (7)](../20261211-tangent-uniqueness/harnack/local.md#把局部高点送到一整块内窗)，在两层 $B_{2r}(o)$ 上使 $d(z)^2 f_k(z)$ 最大，$d(z)=2r+1-|z-o|_\infty$。记 $M=f_k(z), s_0=\max(1,\lfloor d(z)/4\rfloor)$。则 $M\ge c(r/s_0)^2\max_{B_r} f$。对 $5r\le |u-o|_\infty\le6r$，要证 $f(u)\ge c M q_r/q_{s_0}$。$d(z)<4$ 时在同层直接用 GKS。否则以 $F=\partial\mathcal B_{s_0}(z)$ 分隔 $a$ 与 $(z,k)$。取补偿权 $b\ge0$ 于 $F$，记
$$
    h=\sum b_i,\quad P=\sum b_i Q(a,i),\quad \mathcal E=b^\top Q b .
$$
两层各自的下盖给 $\mathcal E\ge c q_{s_0}(h_1^2+h_2^2)\ge c' q_{s_0}h^2$，$h_\ell$ 是层内权和。分隔比较取目标源强 $\varepsilon M/q_{s_0}$，用 $Q((z,k),i)\le Cq_{s_0}$，得
$$
      2\varepsilon M^2/q_{s_0}+\mathcal E
         \le 2P+2C\varepsilon M h
         \le 2P+\mathcal E/2+C'\varepsilon^2 M^2/q_{s_0}.
$$
故取 $\varepsilon$ 小有 $P\ge c M^2/q_{s_0}$、$\mathcal E\le4P$。

对每个 $(u,\ell)$ 应用 [二访式 (4)](../20261211-tangent-uniqueness/harnack/local.md#两个有限图输入)。定义 $a_i=Q(a,i), b_{i,u}=\sum_\ell Q(i,(u,\ell))$，对两层求和并用 Cauchy，
$$
 \left(\sum_i b_i a_i b_{i,u}\right)^2
          \le 2 f(u)\sum_{i,j} b_i b_j a_i Q(i,j)b_{j,u}.
$$
$F$ 上有 $c q_r\le b_{i,u}\le C q_r$、$a_i\le C M$。代入得 $f(u)\ge c q_r P/M$，正是所称下盖。由滑动幂得该整环上 $f(u)\ge c\max_{B_r} f$。改以环中两层全体站的指示为权，目标取 $B_r$ 内任意空间点，应用同一层和二访式。此时各 $b_{i,u}\asymp q_r$，环内行和 $O(r^3 q_r)$，约去一次 $\sum b_i a_i$ 即得 (2)。

## 小盒两端都接线

将 $\mathcal B_s(o)$ 接成单端 $i$，$\partial\mathcal B_{Ls}(o)$ 接成另一端 $j$，只读两端间的完整环带。记端点二点为 $d$。对任意 $\varepsilon>0$ 可先取 $L$ 大，再取 $\lambda u_{Ls}$ 足够小，使
$$
                          d\le\varepsilon .                         \tag{3}
$$
耦合撤去时，给定两个端的符号后两层独立。单层端点二点至多为 $C g_{Ls}/g_s$，由 [接线臂上盖](../20261211-tangent-uniqueness/box/sector.md)。两层并联的二点至多是此值的两倍。对于给定端号 $(+,+)$ 或 $(+,-)$ 的未耦合两层，记 $V$ 为所加全部竖键的指数。用 [中心化指数矩 (4)](../20261211-tangent-uniqueness/harnack/antisymmetric.md#任意有号边界下的小盒倾斜)，
$$
          0\le\log E e^V-EV\le C_L(\lambda u_{Ls})^2 .
$$
这里把该稿的盒换成有内方孔的环带。其逐档证明只需距壁因子在任一半宽 $a$ 小盒上的和至多 $C a^3g_a$，两组立方表面共十二张面给同一上盖。条件独立和有号边界的实场比较仍逐块成立。

两种边界的 $E V$ 可以很大，但差为 $O_L(\lambda u_{Ls})$。在任一位置 $x$，写 $m_{++},m_{+-}$ 为未耦合单层条件均值，内外壁距离分别记为 $d_i,d_j$。改变外壁用任意实场的边界差比较有 $|m_{++}-m_{+-}|\le C g_{1\vee d_j}$，改变内壁并翻号给 $|m_{++}+m_{+-}|\le C g_{1\vee d_i}$。两均值平方差的上盖对 $x$ 求和至多 $C_L(Ls)^3 q_{Ls}$，因两壁相距 $\asymp Ls$，且 $\beta<1$。这给两种权重的对数比上盖，证明 (3)。内盒与外壁上两层同钉的竖键是共同常数。

## 仅接内盒与一枚任意外根

在 (2) 的模型中改用更大的完整半径 $L_0s$，外图任意。记 $m_J(x)$ 为把 $J=\mathcal B_s(o)$ 全钉正时一枚外根 $x$ 的均值。可取充分大固定 $L_0$，再令 $\lambda u_{L_0s}$ 足够小，得到对每个 $y\in B_s(o)$，
$$
                 m_J(x)\le C f(y)/g_s,\qquad
                    f(y)=\sum_\ell Q(x,(y,\ell)).                  \tag{4}
$$
取 $l=D_0s$，$D_0$ 充分大，$F=\partial\mathcal B_l(o)$，$L_0$ 再取足够大。则
$$
                        \max_{i\in F} m_J(i)\le\varepsilon g_l
$$
其中 $\varepsilon>0$ 任意预先指定。确实，先在 $L_0 s$ 外圈全钉正增加该均值。撤去竖键时用 GHS 分开内外两种正场，各给 $C q_l/g_s$ 和 $C g_{L_0s}$，先取 $D_0$ 后选 $L_0$ 即够。补竖键的增量至多 $C_{D_0,L_0}\lambda u_{L_0s} g_l$。以 $L_0s$ 作单位，按 [钉面稿 (3)–(4)](wall.md#条件均值) 给出的 GHS 微分与积分界，内外两层壁只需加入十二个距面函数，截断核上盖由撤去两边正场后补全盒得到。于是可把增量压到所需幅度。

接线内端 $i_0$ 后用 $Q'$ 表所得二点。在 $F$ 上按两物理层分成两片，片内 $Q'\ge c q_l$。故 [分隔比较 (4)](../20261211-tangent-uniqueness/core/barrier.md#只用线性响应的形式) 的证明仍适用，只把总权平方下界改为两片权平方和。对 $i_0,x$ 两源优化其强度比，得
$$
 Q'(i_0,x)\le C\varepsilon g_l^{-1}\max_{i\in F} Q'(i,x).
$$
由 GHS，$Q'(i,x)\le Q(i,x)+m_J(i)m_J(x)$。选 $\varepsilon$ 小吸收 $C\varepsilon^2m_J(x)$，再用 (2) 于半径 $l$ 的盒并比较固定倍率，证 (4)。

## 回到分区

按 [分区稿的删簇](../20261211-tangent-uniqueness/box/sector.md#先揭外接的另一种簇)，给定题述外记录，先揭出从外部 $E$ 端出发的所有 $E$ 簇及其内部实键，记为 $V$。由分区单调性，可把外端全改为 $E$ 并接线，再将 $\mathcal B_{2L_0s}(z)$ 改成全 $E$ 同号并接线。于是
$$
          \Pr(V\cap\mathcal B_{2L_0s}(z)\ne\varnothing)
                       \le 2d\le1/2
$$
由 (3)，$L$ 最后相对 $L_0$ 取得充分大。此处端点 $d$ 属于两物理层组成的原图，两副本的同域接线概率为 $2d/(1+d^2)$。常数均已固定，可以只限制 $\lambda u_s\le b_*$。由 $D$ 增、$E$ 减的反向关联，
$$
    \Pr(x\xleftrightarrow{D}\mathcal B_s)
       \le 2\Pr(x\xleftrightarrow{D}\mathcal B_s,\
                                  V\cap\mathcal B_{2L_0s}=\varnothing).
$$

给定 $V$ 后，删除其站并将第二副本整体翻号。跨删域边只在两副本对应站间留下非负耦合，原 $D$ 的各外端收为共同站。剩余图中的两份物理双层在 $\mathcal B_{L_0s}$ 内各自完整，彼此没有副本间耦合。$x$ 的 $D$ 簇到任一内站的概率等于改号后第一副本到该站的二点，因副本交换不变。把 $J$ 的两个副本全部收成一个共同端，只会增加命中率，见 [分区稿的接线单调性](../20261211-tangent-uniqueness/box/sector.md#碰到外面的上盖)。在余图中按 GHS 分开两副本的正钉和，依次对每个物理双层应用 (4)，把另一份当成任意外图。所得上盖至多 $C/g_s$ 乘 $x$ 对 $y$ 两物理层的条件命中率之和。最后对 $V$ 平均即可得 (1)。

**量词。** 常数不需要任何外记录下界。这个内点比较对一臂给线性比值，不能在已经固定另一色完整真路径穿过盒内时直接使用。
