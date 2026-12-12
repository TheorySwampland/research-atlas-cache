# 最深点的整片平坦性

**条件证明。** 在[坏档计数](deep.md)的假设下，用[重叠投影 (3)–(7)](../third.md)、[局部平壁 (2)](../edge/flat.md)和[高柱中的短线段](../hull.md)。下文补上贴近中心而高度很大的柱。记 $x$ 为最深点，$a\ge0$ 为以此处为基面的向上高度图，$a(x)=0$。对 $R_j=2^j$ 写
$$
       m_j=\max_{R_j\le |y-x|<2R_j} a(y),\qquad
       M_j=\max_{|y-x|<2R_j} a(y).
$$
若只升高 $x$ 一个原胞的边际 $H_l(x;a)\ge \delta c_0$，则
$$
       \boxed{\quad
            \sum_{j\ge0}\min(1,M_j/R_j)^3
                  \le C(1+\log(1/\delta)).
       \quad}                                                        \tag{1}
$$
特别地，除至多 $C\epsilon^{-3}(1+\log(1/\delta))$ 档外，整张中心方片都在半宽的 $\epsilon$ 倍内近水平。该结论对[带惩罚极值 (3)](deep.md)用 $\delta=1-\lambda$。这里是坡度的三次方可和。

## 高处一段正柱

先在未放大的半空间写证明。$u=(0,1)$，$T_t,L_t$ 见[两洞稿](pair.md)。若 $A$ 为从高度 $R$ 到 $2R$ 的一段竖直柱，水平投影 $y$ 满足 $|y|\le R$，$R$ 充分大，则
$$
                \Gamma_{+,A}(\sigma_u,T_t)
                      \le(1-c)\Gamma_+(\sigma_u,T_t)
                    \qquad(t\ge C_*R).                             \tag{2}
$$
$\Gamma_{+,A}$ 取额外钉正 $A$ 后的律。关键是本节允许 $y$ 远小于 $R$。

取两份独立的原正壁样本 $\sigma,\tau$，$Q_v=\sigma_v\tau_v$，$U_v=(\sigma_v-\tau_v)/2$。令
$$
    W=\mathbf1_{\{\sigma_A=+\}}/\Pr_+(\sigma_A=+),\qquad
    F=U_u U_{z_t},\qquad G=W(\sigma)W(\tau).
$$
给定全部 $Q$ 后，$E[F\mid Q]$ 随正域增加而减小，$E[G\mid Q]$ 随之增加。后者在 $A$ 未全落入正域时为零，否则为正域中这些站全正的概率除以固定常数。增加正域时该概率不减，展开全正指标并用 GKS 即得。两份读数此时分别只读分歧域和一致域，条件独立。按[三阶稿 (5)](../third.md)的分域 FKG，对任一小盒中 $Q$ 的记录 $\mathcal Q$，
$$
 \tfrac12(\Gamma_+(\sigma_u,T_t)-\Gamma_{+,A}(\sigma_u,T_t))
   =-\operatorname{Cov}(F,G)
   \ge-\operatorname{Cov}(E[F\mid\mathcal Q],E[G\mid\mathcal Q]).      \tag{3}
$$
第一式直接用 $EG=1$，倾斜后仍为两份独立的加钉律。

在 $A$ 中段的高度 $\lfloor3R/2\rfloor$，离 $A$ 水平距离为 $c_*R$ 的一点取 $z$，$c_*$ 足够小固定。按[柱并稿](../hull.md)的短线段下盖，$c_*$ 可取成使 $m_z^{A}-m_z\ge c g_R$。确实取长度 $\lfloor\epsilon R\rfloor$ 的子段，在水平距它固定大倍段长的点，钉段后的全格磁化至少为 $c' g_{\epsilon R}$。原正壁磁化至多 $C g_R$，先定大倍数再取小 $\epsilon$ 即可。$z$ 有半宽 $c'_*R$ 的完整清洁盒，不碰 $u,A,z_t$。按[三阶稿 (6)](../third.md)和直接计算，
$$
 \begin{aligned}
     -\operatorname{Cov}(F,Q_z)
       &\ge\tfrac12\Gamma_+(\sigma_u,\sigma_z)
                        \Gamma_+(T_t,\sigma_z)\ge c q_R L_t,\\
      \operatorname{Cov}(G,Q_z)
       &=(m_z^{A})^2-m_z^2\ge c q_R.
 \end{aligned}
$$
首项用 GHS 和[正壁 (1)](../positive.md)。对 $G-1$ 用一次范数至多二。对 $F$，将 $U_u$ 投影到半宽 $R/4$ 的侧顶壁，$U_{z_t}$ 投影到半宽 $4R$ 的侧顶壁，均给两份原自旋。两个预测的乘积保留与清洁盒所有读数的配对，由分隔性直接成立。它们的上确界分别至多 $C R^{-3}$ 和 $C g_t(R/t)^3$，用[全记录 (2)](../oscillation.md)及远点附近完整盒预测。故中心化乘积的一次范数至多 $C L_t$。于是[三阶稿 (7)](../third.md)的两项条件都满足，在清洁盒内再取足够小固定比例的 $\mathcal Q$。同稿 (3)–(5) 使 (3) 右端至少为 $c L_t$，得 (2)。

## 任意远背景下的高柱损失

对有限正钉背景 $F_0$，写 $b(F_0)=\lim_t\Gamma_{+,F_0}(\sigma_u,T_t)/L_t$，$\chi_{F_0}$ 为同一极限中将 $\sigma_u$ 改成给定函数的泛函。设 $F_0$ 位于半宽 $D\ge C_*R$ 的半盒外。则
$$
      b(F_0\cup A)=b(F_0)\,[b(A)+O((R/D)^\gamma)] .                 \tag{4}
$$
在裸壁下记 $S=\sigma_u-E_+\sigma_u$，$W$ 同上。对 $\nu$ 为任一额外远背景，直接有
$$
 b(\nu\cup A)=
       \frac{\chi_\nu(SW)}{E_\nu W}
        -\frac{E_\nu(SW)\chi_\nu(W)}{(E_\nu W)^2}.
$$
对 $W$ 用[局部平壁 (2)](../edge/flat.md)，得 $E_{F_0}W=1+O((R/D)^3)$，$\chi_{F_0}(W)=b(F_0)[\chi(W)+O(R^3(R/D)^\gamma)]$。同稿只需内部裸壁，不需特定外形，见[坏档计数](deep.md)。对 $SW$，先把 $S$ 换成在半宽 $R/4$ 的侧顶壁上的预测 $S'$。它递增且 $|S'|\le C R^{-3}$。写
$$
          S' W=(S'+C R^{-3})W-C R^{-3} W.
$$
右边两项均递增非负，裸壁一次范数至多 $C R^{-3}$，故按[两洞稿 (2)](pair.md)，各自的 $\chi$ 至多常数。再用局部平壁 (2) 得
$$
    E_{F_0}(SW)=E_+(SW)+O(D^{-3}),\qquad
    \chi_{F_0}(SW)=b(F_0)[\chi(SW)+O((R/D)^\gamma)] .
$$
结合 $|E_+(SW)|\le C R^{-3}$ 得 (4)。在 $D/R$ 固定足够大时，(2)、(4) 给 $b(F_0\cup A)\le(1-c/2)b(F_0)$。

## 两种求和

第一，照[坏档计数 (2)](deep.md)直接采用变长度短柱。在 $j$ 的见证位置取高 $l\min(m_j,\lfloor R_j/(4M)\rfloor)$ 的单根细柱。小于 $8M$ 的有界档单计，其余 $m_j>0$ 的档都能用该稿 (2)。每一步乘至多 $1-c\min(1,m_j/R_j)^3$，分模类从外向内相乘得到
$$
          \sum_j \min(1,m_j/R_j)^3\le C(1+\log(1/\delta)).         \tag{5}
$$

第二，若 $\max_{|y-x|\le R_j}a(y)\ge2R_j$，在见证柱保留从 $lR_j$ 到 $2lR_j$ 的高段。以 $x$ 胞的水平起点为心。按 $j$ 模足够大固定整数分组，每组从外向内加入高段。此时指径向的外内。即使水平投影相同，先加的段也都在本次要求的半盒外。由 (4) 每段使 $b$ 乘至多 $1-c/2$。只计 $R_j$ 充分大的档，故在整组加入后，升高 $x$ 一个原胞的边际仍由[局部平壁 (2)](../edge/flat.md)上盖于 $C b$（已除以 $l^3$）。整个原背景只会使边际更低。因而这种档数亦至多 $C(1+\log(1/\delta))$。

在 (1) 的每档 $j$，若 $M_j\ge4R_j$，可计入第二类第 $j+1$ 档。对其余档，有
$$
   \min(1,M_j/R_j)^3
        \le\sum_{k\le j:\ m_k<4R_j} (m_k/R_j)^3 .
$$
对固定 $k$ 的二幂 $R_j\ge R_k$ 且 $R_j>m_k/4$ 求和，至多是 $C\min(1,m_k/R_k)^3$。由 (5) 得 (1)。
