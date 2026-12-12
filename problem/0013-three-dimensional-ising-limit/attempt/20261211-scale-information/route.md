# 两条内向臂在固定尺度相遇

ising-04，Lacia。沿用 [一色条件估计 (1)](arm.md)、[弱竖键下内向估计](order/local.md) 和 [挖洞重标 (1)](order/hole.md) 的原格与候选输入。研究对象是题设三维最近邻、单位耦合、精确临界、零场、无限体积自由态。以下是同格双层辅助比较。对外记录的一色臂比较可以去掉 [有序稿 (5)](order/positive.md) 中的多档损失，并将任意两枚邻近磁标的响应换成竖键响应。

## 固定步数的两色比较

给定整张有限零场铁磁图及其两份独立副本，采用 [内向稿](order/local.md) 的 $D,E$ 分区、实键、两层小盒 $\mathcal B_s$、外根 $i,j$。写
$$
 \begin{aligned}
   W(z,l)&=\Pr(i\xleftrightarrow{D}\mathcal B_l(z),\
                                    j\xleftrightarrow{E}\mathcal B_l(z)),\\
   W(x,y;r)&=\Pr(i\xleftrightarrow{D}\mathcal B_r(x),\
                                    j\xleftrightarrow{E}\mathcal B_r(y)).
 \end{aligned}
$$
各事件都不限制两根在哪个物理层。取 $K$ 为 [挖洞稿 (1)](order/hole.md) 的固定倍率。存在固定 $C_0,A_0,b_0>0$，$A_0>2K$，使只要 $\mathcal B_{A_0s}(z)$ 完整，$i,j$ 在其外，$\lambda u_s\le b_0$，$s$ 充分大，则
$$
           W(z,Ks)\le C_0\max_{z'\in B_{A_0s}(z)} W(z',s).         \tag{1}
$$
$\lambda$ 是竖键强度上盖。本步允许它们在 $[0,\lambda]$ 内任意变化。

取 [一色条件估计](arm.md) 的 $L$，$r=\lfloor s/(8L)\rfloor$。以有界数目的 $B_r$ 覆盖 $B_{Ks}(z)$。对一对覆盖中心 $x,y$，若 $|x-y|_\infty\le s/2$ 则 $W(x,y;r)\le W(x,s)$。否则取 $x'$ 向 $y$ 移动至多 $r$ 的一步。把 $j$ 有一条至 $\mathcal B_r(y)$ 的 $E$ 实路径能避开 $\mathcal B_{2Lr}(x)$ 作为外事件。它只读该盒外部的分区与外外实键。若 $j$ 能到达 $\mathcal B_r(y)$ 而不能这样避开，它必有路达 $\mathcal B_{2Lr}(x)$，此项与 $i$ 的命中一起至多付 $W(x,s)$。在外事件上，给定外记录，$i$ 到 $\mathcal B_r(x)$ 的命中概率至多为到 $\mathcal B_{2r}(x)$ 的概率，再按 [一色稿 (1) 下方](arm.md#模型和结论) 以到 $\mathcal B_r(x')$ 的概率乘常数上盖。去条件后得
$$
                  W(x,y;r)\le W(x,s)+C W(x',y;r).
$$
这里仅固定了存在一条避盒路径，未给出任何穿过盒内的实路径。所用盒都可保持在中心间最大范数长方体的 $O(s)$ 邻域，故放大 $A_0$ 即够。选轴向步长至多 $r$，固定步数后距离小于 $s/2$。逐步代回，对起初的有界数目中心对求和得 (1)。

## 从坏中心跳到可用中心

取 $\eta=1/(2C_0)$。调小 $b_0$ 至同时适用 [挖洞稿 (1)](order/hole.md) 对这一 $\eta$ 的小量条件。在本节大盒内要求所有竖键强度为同一个 $\lambda>0$。写
$$
       B=\sigma_i\sigma_j,\qquad
       Y_p=\sigma_{p,1}\sigma_{p,2},\qquad
       H_B(p)=\operatorname{Cov}(B,Y_p)\ge0 .
$$
假设 $\mathcal B_{(m+2)A_0s}(z)$ 内条件成立，外根在其外，$m$ 为正整数。设 $W(y,Ks)\le M$ 对 $y$ 在 $B_{m A_0s}(z)$ 内成立。则
$$
 \boxed{\quad
       W(z,Ks)
        \le \frac{C}{\lambda u_s^2}
            \sum_{p\in B_{(m+1)A_0s}(z)}
                   e^{-c|p-z|_\infty/s} H_B(p)
                       +2^{-m} M .
        \quad}                                                     \tag{2}
$$
事实上，若 $W(z,Ks)>0$，按 (1) 选 $z_1$ 使 $W(z_1,s)\ge W(z,Ks)/C_0$。若 $W(z_1,s)\ge\eta W(z_1,Ks)$，用挖洞稿给
$$
                     \lambda u_s^2 W(z_1,s)
                       \le C\sum_{p\in B_{32s}(z_1)}H_B(p) .
$$
否则 $W(z_1,Ks)>2 W(z,Ks)$，从 $z_1$ 再做同一步。若第 $l$ 步首次满足条件，则 $W(z_l,s)\ge 2^{l-1}W(z,Ks)/C_0$。此时右端位置到原中心距离至多 $(l+1)A_0s$，故 $2^{1-l}$ 的费用可用式中的指数权支付。若 $m$ 步内始终不能用挖洞稿，$2^{-m}M$ 即够。全程未取任何概率的对数导数。

## 一个物理单位上的比较

按 [有序稿](order/positive.md) 取格宽倒数 $n\to\infty$，同一列单层磁单位为 $1/g_n$，$X$ 为所得实际切线，$\lambda=t/(n^3q_n)$，$t\in[a,b]\Subset(0,\infty)$。固定 $s=\lfloor \rho n\rfloor$，其中 $\rho>0$ 仅依 $a,b$ 和所用常数取得充分小。由滑动幂 $\lambda u_s\lesssim b\rho^{3-2\beta}$，故以上两式及挖洞稿适用。设 $i,j$ 分别在距空间中心 $z$ 至少 $R n$ 的位置，$R$ 充分大，且两个根附近的半宽 $n$ 盒及 $z$ 附近的半宽 $3Rn/4$ 盒完整。$i,j$ 可以空间上任意接近，也可分处两层。由 [单站臂上盖](order/local.md#条件上盖与局部改权)，(2) 中 $m=\lfloor R/(2 A_0\rho)\rfloor$ 时可取 $M=C q_n$。若两根靠近，可用全图上 $D$ 增、$E$ 减的反向关联，将两枚必需的出臂率直接相乘。两根相同时连接事件为零。

若 $a',c'$ 都在 $\mathcal B_s(z)$ 内，由 [内向稿 (1) 的两种安排](order/local.md#图与量)，给定 $\mathcal B_{Ks}$ 外的记录，再给两枚站各付一枚 $C g_s$ 的臂，得
$$
 \begin{aligned}
  0\le\frac{\operatorname{Cov}
                  (\sigma_i\sigma_j,\sigma_{a'}\sigma_{c'})}{q_n^2}
        &\le C\frac{W(z,Ks)}{q_n}\\
        &\le C e^{-c R}+
                C\sum_{|p-z|_\infty<3 Rn/4}
                 e^{-c|p-z|_\infty/n} \frac{H_B(p)}{n^3 q_n^2}.
 \end{aligned}                                                      \tag{3}
$$
第一行只在有限格上比较。第二行用 $q_s\asymp q_n$ 和 $\lambda u_s^2\asymp n^3 q_n$，常数可依 $\rho$。特别，$\sigma_{a'}\sigma_{c'}$ 可以取同层磁对。这里不需要预先给出远端混合率。

若两个内标的空间距为 $l n$，$l>\rho$，只要各根与整个连接长方体相距至少 $Rn$ 且其 $3Rn/4$ 邻域完整，则 (3) 的右边可改为
$$
        C e^{C l}
           \left(e^{-cR}+\sum_{\operatorname{dist}(p,J)<3 Rn/4}
               e^{-c\operatorname{dist}(p,J)/n}
                          \frac{H_B(p)}{n^3q_n^2}\right),            \tag{4}
$$
$J$ 是两标之间的空间长方体，距离用格单位。确实先在两内标处各以半宽 $r=\lfloor s/(8L)\rfloor$ 的小盒截断。它们相距超过 $s$。在小盒外记录下分别付内站臂，再在各自的小盒边界保留两外根的首次命中。所需的两个首次命中路径可能经过另一只小盒。此时若路径经过另一盒，单独保留两根都到该盒的事件，在给内站付费前先用下一段的处理。

具体地，给出两只开小盒以外的分区和外外实键。每一条从根到对应内站的路径，先命中两盒之一。若首次命中同一盒，保留相应的 $W$；否则保留两个不同盒的 $W(x,y;r)$，允许交换次序。给内站付费时，两站仍各需一条出臂。由于盒分离，依次再条件于另一盒记录即可应用单站上盖。将外记录的首次命中路径限制去掉，再将第一节的移动步骤沿长方体重复 $O(1+l/\rho)$ 步。最后只需对沿途中心各用 (2)。步数及每步常数合计由 $C e^{Cl}$ 支付，得 (4)。

## 剂量的径向推论

沿用 [有序稿 (3)、(6)–(7)](order/positive.md) 的 $L=16R$、圆锥 $\Omega_R$、两根平均与同行列式 $I_n(\rho)$。在该圆锥使用 (3)，令 $v=z_n+\lfloor s/4\rfloor e_1$，则行列式绝对值不超过 (3) 左侧，因为 [两色恒等式 (1)](order/local.md) 的两项均非负。对 $z$ 积分，任一 $p$ 的指数权积分至多常数，竖键协方差和由 $f_n'(t)$ 支付。因此
$$
                  I_n(\rho)\le C f_n'(t)+ C R^3 e^{-cR}.
$$
区域两端的距离可用 $R$ 的固定小倍，故常数仍一致。直接在剂量区间上积分并按有序稿相同次序传递。再按该稿 (1) 的 $m_a^2>0$ 及 (6) 的径向行列式下盖，得
$$
       \boxed{\qquad
            \int_a^b [G_t(R)-m_t^2]\,dt\le C_{a,b}R^{-2} .
             \qquad}                                               \tag{5}
$$
$G_t$ 在本式取 [有序稿](order/positive.md) 的**未乘剂量**记号。最后用二幂求和即可。亦可先在有限图上除 $f_n$ 积分，仿照该稿的两次使用先证平台为正再去对数，避免先引用其多档结论。

**边界。** (5) 对正剂量区间平均，尚非逐个剂量的同阶估计。固定尺度可比的局部量是磁对与竖键的远协方差，没有把两站的点对换成任意有号函数。
