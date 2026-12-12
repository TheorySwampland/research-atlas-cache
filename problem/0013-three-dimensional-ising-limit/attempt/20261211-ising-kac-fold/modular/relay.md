# 有限屏的剩余磁荷和远端中转

在三维最近邻临界零场自由态中，记 $B_R$ 为最大范数格盒，$G(x)=E[\sigma_0\sigma_x]$，$g_R^2=G(R e_3)$。给定有限集 $A\subset B_R$ 上任意完整有号图样 $a$，记条件协方差为 $C_a$。设 $y\in B_R$，定义
$$
          d_a(y)=\lim_{|z|\to\infty}\frac{C_a(\sigma_y,\sigma_z)}{G(z)},
          \qquad
          d_A(y)=E_a d_a(y)
                   =1-\ell\big(E[\sigma_y\mid\sigma_A]\big).
$$
$\ell$ 是[有号磁首项][signed]的原格磁荷。极限的存在由 $a$ 及 $a$ 加上 $y$ 的两种图样磁荷直接给出。$a$ 下的 $y$ 若已固定，取零。以下依赖所引候选输入，常数不依赖 $a$ 及其概率。

**中转比较。** 有充分大的固定整数 $M$，令 $x=M R e_3$。则
$$
  \boxed{\quad
        d_a(y)\asymp \frac{C_a(\sigma_y,\sigma_x)}{g_R^2},
      \qquad
      \left|\frac{C_a(\sigma_y,\sigma_z)}{G(z)}-d_a(y)\right|
                    \le C(R/|z|)^\gamma d_a(y)
                       \quad (|z|\ge C_0 R)
       \quad}                                                       \tag{1}
$$
对某个 $\gamma>0$ 成立。两边同时为零也允许。特别地，给截断响应除上它自身的远端磁荷，不因内侧图样屏蔽强而损失精度。

**有限平面屏。** 若 $H=\{x_3=0\}$ 且 $H\cap B_R\subset A\subset H\cap B_{K R}$，$K\ge1$ 固定，则
$$
               \boxed{\quad d_A(n e_3)\asymp_K n/R
                             \quad(1\le n\le R).\quad}              \tag{2}
$$
这是按真实图样平均的结论。这里算单站预测的**磁荷**，与[单站屏稿](screen.md)所用条件预测的二范数平方不同。

## 一张中转壳

按[有号分歧臂][sector]，在给定 $a$ 的两份独立样本中，两站在双倍键分歧实簇内同簇的概率是条件协方差的一半。记 $C_y$ 为 $y$ 的这种簇，无分歧时取空。取 $S=\partial B_{MR}$。有
$$
           \Pr_a(C_y\cap S\ne\varnothing)
                      \le C_M C_a(\sigma_y,\sigma_x)/g_R.            \tag{3}
$$
用固定有限个半径 $cMR$ 的小盒盖 $S$，$c$ 足够小，保证各盒的大倍缓冲不碰 $A,y$。由[有号分歧臂][sector]中固定内点的命中下盖，碰到一盒的概率至多为其中心与 $y$ 同簇率的 $C_M/g_R$ 倍。各盒中心的协方差可用 $x$ 处的常数倍上盖。确实有完整无场内盒时，由[任意有号边界的相对投影 (1)][order]用单站读数相邻小步地比较。先给定 $\sigma_y$ 的两种有序取值，用 FKG 将内盒的两种外层图样保序耦合，按该稿逐对使用，条件均值差再乘 $\operatorname{Var}_a(\sigma_y)/2$。沿 $S$ 只需固定数目小步。小半径的有界步数也可由有限能量和条件 FKG 处理，直接沿无钉路径逐站用条件协方差的乘积下盖。

由两副本耦合，若 $f_a=E_a[\sigma_y\mid\sigma_S]-E_a\sigma_y$，则
$$
       E_a |f_a|\le C\Pr_a(C_y\cap S\ne\varnothing).
 \tag{4}
$$
取任意绝对值不超过一的壳函数 $h$，写 $E_a[f_a h]$ 为两副本差积的一半。未碰壳时翻转 $C_y$ 使该项平均为零。对 $h$ 取上确界得 (4)。

对 $|z|\ge C_0R$，令 $m_z(b)=E[\sigma_z\mid \sigma_S=b]$，在本式中无需条件 $a$，因壳隔断内外。对每个 $b$ 有
$$
   \left|\frac{m_z(b)}{G(z)}-L_S(b)\right|
                       \le \frac C{g_R}(R/|z|)^\gamma,\qquad
                        |L_S(b)|\le C/g_R ,
 \tag{5}
$$
$L_S$ 为逐图样磁荷。对[有号首项 (1)][signed]先把 $\sigma_z$ 取为其小盒外壁上的预测，小盒半径为 $\lfloor |z|/10\rfloor$。其上确界至多 $C g_{|z|}$，与 $\sigma_0$ 的配对仍为 $G(z)$，从而有号首项的误差再多得一枚 $g_{|z|}$ 因子。用 $G(z)\asymp g_{|z|}^2$ 即得 (5)。

由 $C_a(\sigma_y,\sigma_z)=E_a[f_a m_z]$，(3)–(5) 立刻给 (1) 的第一式上盖，且第二式的右端暂用 $C_a(\sigma_y,\sigma_x)/g_R^2$ 替代 $d_a(y)$。以下补齐反向。

## 删去接到内图样的一致簇

记 $D,E$ 为分歧域与一致域，$V$ 为所有碰 $A$ 的一致实簇之并，含 $A$。先在有限大自由盒进行。取 $L\gg1$ 为固定整数，有
$$
 \Pr_a(y\xleftrightarrow{D} x,\ V\subset B_{LR})
                       \ge \tfrac12\Pr_a(y\xleftrightarrow{D}x).
 \tag{6}
$$
以 $A$ 两份均全正为参照。此时无号记录相当于把 $A$ 接成一枚一致端，按 $D$ 增、$E$ 减有正关联。实际图样律为参照律再条件没有相反的 $A$ 符号由一致实键相连，和[有号分歧臂][sector]首节相同。该条件、$y$ 到 $x$ 的分歧实路及 $V\subset B_{LR}$ 三个事件均递增。参照律下 $V$ 逃出 $B_{LR}$ 的概率至多 $C g_{LR}/g_R$，按[分区稿][partition]的极端接线法，改外壁为一枚一致端后用两端接线。取 $L$ 足够大即得 (6)。固定这个 $L$ 后才取 $M\gg L$。

条件于 $V$ 和其中的实键。按[分区稿的删一致簇步骤][partition]，在余下站翻转第二份符号，得到零场铁磁双层图 $T$，层内均保留原格余键，每条跨删域边在余端加一条层间键 $\beta_c$。写二点为 $Q_T$，缺站填零。对 $w=x,z$，
$$
  2\Pr_a(y\xleftrightarrow{D}w\mid V,\text{所给键})
                     = Q_T(y_1,w_1)+Q_T(y_1,w_2).                   \tag{7}
$$
因为两层对称，分歧变量变为两层自旋之和的一半。指定过的一致簇颜色已经随 $V$ 删除，不在余图留下实场。

在 $V\subset B_{LR}$ 时，两层以 $x$ 为心的半径 $\lfloor M R/3\rfloor$ 盒均完整且无层间键。在第 $j$ 层用[中转盒 (4)][relay]，对足够远的 $z$ 得
$$
        Q_T(y_1,x_j)\, Q_T(x_j,z_j)
                         \le C_M g_R^2 Q_T(y_1,z_j).
 \tag{8}
$$
这里外图可任意，故包含第一层以外的全部键。并且按 GKS，
$$
            Q_T(x_j,z_j)\ge G_{\Lambda\setminus B_{LR}}(x,z),
$$
右边是原有限自由盒 $\Lambda$ 在删去整个内盒后的单层二点。令 $\Lambda$ 耗尽时，右边下极限至少为 $cG(z)$。确实令 $B=B_{LR}$，把 $B$ 收为一点得接线二点，再给这一点钉正。钉正后的截断二点由 GHS 至多为删盒二点，故原格二点至多为删盒二点加 $m_B(x)m_B(z)$，$m_B$ 为整盒钉正磁化。按[两端接线][mix]，后项至多
$$
                   C (g_{MR}/g_{LR})^2 G(z).
$$
取 $M/L$ 足够大，且 $|z|/MR$ 充分大，误差不超过原 $G(x-z)$ 的一半。此下盖与删簇记录无关。

于是将 (8) 对两层相加，再用 (7)、(6)，先耗尽有限自由盒，得到
$$
       C_a(\sigma_y,\sigma_z)\ge
                 c_M G(z)\, C_a(\sigma_y,\sigma_x)/g_R^2 .
$$
最后令 $|z|\to\infty$ 给出 (1) 的反向。这一证明也允许给出只屏蔽了极少影响的图样。

## 平面屏的真实平均

对嵌套记录 $A\subset A'$ 及递增读数 $F,G$，全协方差公式和条件 FKG 给
$$
        E C_{\sigma_A}(F,G)\ge E C_{\sigma_{A'}}(F,G).
 \tag{9}
$$
因为在给出 $A$ 的条件下，两份关于 $A'$ 的条件均值对新图样都递增。故 $0\le d_A(y)\le1$，且随 $A$ 增大而不增。证明 (2) 时由夹逼只需 $A=H\cap B_R$。

下盖取 $x=MR e_3$。用 (1) 与 (9) 进一步给出整面 $H$，由反射、条件独立得
$$
     g_R^2 d_A(n e_3)
        \ge c E C_{\sigma_H}(\sigma_{ne_3},\sigma_x)
        = c\big[G((MR-n)e_3)-G((MR+n)e_3)\big]
        \ge c_M (n/R)g_R^2 .
$$
末步用轴向二点的递减凸性。由[轴向反射正性][diff]，轴向二点为 $[0,1]$ 上的幂矩。固定大倍数 $b$ 令 $G(bk e_3)\le G(k e_3)/2$，则从 $k$ 到 $k+1$ 的降幅至少 $G(k e_3)/(2bk)$。在所需区间求和即得。

上盖只须 $n\le R/64$。条件于实际图样 $a$，两副本从 $ne_3$ 到 $x$ 同属分歧实簇，必须各有一条内臂，第一条在上半空间走出原点附近半宽 $s=\lfloor R/8\rfloor$ 的半盒，另一条从 $x$ 走出自身半宽 $R$ 的整盒。两枚缓冲分开，给定盒外记录后，后一条按[分歧臂][sector]至多 $C g_R$，前一条至多为只读局部底面图样的[真实平均包络][folded] $B_{n,s}$。详见[字典序稿 (6)](stripe.md)对一般深度的说明。此处只用图样在半宽 $4s$ 上已知，半盒侧壁以外的条件可任取。按真实图样平均，$E B_{n,s}\le C(n/s)g_s$，故
$$
      E C_{\sigma_A}(\sigma_{ne_3},\sigma_x)
                                     \le C (n/R) g_R^2.
$$
由 (1) 得上盖。$n>R/64$ 时用 $d_A\le1$ 完成 (2)。

[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[sector]: ../../20261211-tangent-uniqueness/fk/sector.md
[partition]: ../../20261211-tangent-uniqueness/box/sector.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[relay]: ../../20261211-tangent-uniqueness/harnack/extension.md
[order]: ../extremal/order.md
[folded]: ../../20261211-conformal-locality/choice/comparison/folded.md
[diff]: ../../20261211-conformal-locality/fold/difference.md
