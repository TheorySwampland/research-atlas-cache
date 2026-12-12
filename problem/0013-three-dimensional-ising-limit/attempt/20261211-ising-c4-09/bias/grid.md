# 两个实际格距下的局部响应比值

本端 ising-c4-09，Lacia。条件推导，使用 t13s [分支 (5)–(12)](../../20261211-tangent-uniqueness/transport/tree.md)、[原格历史 (1)–(5)](../../20261211-tangent-uniqueness/transport/mesh.md)和 t13v [差表 (7)](../../20261211-ising-kac-fold/contact.md)。本页区分已经控制的共同累计量和仍待控制的标量比值。

## 有限表

固定支在 $(0,1)^3$ 内的非负光滑概率窗 $g$。取正整数 $R,k$，令 $S=kR$，规范 $u_R,u_S$ 为同一正高斯参考窗在格胞密度上的标准差倒数。令 $w_i^R=\int_{(i+[0,1)^3)/R}g$。在粗格胞 $i$ 内的细格胞 $j$ 取

$$
   w_j=k^{-3}w_i^R,\qquad
       X_j^1=u_R\sigma_i,\qquad X_j^2=u_S\tau_j .
$$

这里两原格独立，第二格已翻号，$X^1+X^2$ 就对应原来的差。只保留权重严格正的位置。在[磁荷稿](charge.md)取 $g_1=u_R,g_2=u_S$。第一层一个实际站可能给多份报告，观测方向本身不混合不同站。取 $T$ 为粗格胞平均 $k^{-3}\sum_{j\subset i}D_j$ 的函数，$T,H-T$ 都在该平均表上逐坐标非减。该性质自动传到细格胞表。把负读数改成 $H-T$ 允许交换两层的作用。

记 $A,P_j,r_j^\ell$ 为磁荷稿 (4)–(5) 中的同位配平量。先验、滤过和速率均不依赖 $T$。取

$$
   \mathcal E(R,k)=
    \inf_T\frac{E\int_0^\infty\sum_jP_j(t)
                 (1-r_j^1(t)+r_j^2(t))\,dt}{EA}.
$$

其分母介于 $1/2$ 与 $1$ 之间，且 $A,A^{-1}$ 有一致的各固定正阶矩。对足够大的 $R$ 有 $0\le\mathcal E\le1$，上界取常数读数即可。

## 失配时的局部比值

按原格历史的度量 $d$ 和 $\mu_t$，设

$$
  N_\delta(R,k)=\int_1^R\mathbf1_{\{d(\mu_t,\mu_{kt})\ge\delta\}}
                           \,\frac{dt}{t}.
$$

给定 $\delta>0$，在上述候选输入下，有与 $R,k$ 无关的 $c_\delta,C_\delta>0$ 使

$$
     \boxed{\qquad
          \mathcal E(R,k)\le C_\delta e^{-c_\delta N_\delta(R,k)} .
                    \qquad}                                        \tag{1}
$$

由 t13v 差表 (7) 的奇 Lipschitz 读数，按第二层的翻号改写，存在 $U$ 使 $T=(H+U)/2$ 满足上述单调条件，并有

$$
   \|T-H_1\|_{L^2}\le C_\delta e^{-c_\delta N_\delta(R,k)} .
$$

$T,H_1$ 只读固定物理盒。由 t13s [远端磁荷 (2)](../../20261211-tangent-uniqueness/transport/charge.md)的局部一次范数上盖，$\|B_1\|_\infty\le C u_R$、$\|B_2\|_\infty\le C u_S$。因此[磁荷稿](charge.md)的 $1-R_1+R_2\le C_\delta e^{-c_\delta N_\delta}$，其 (4) 与 $EA\ge1/2$ 给出 (1)。

更具体地，令 $\delta$ 固定、$N_\delta\to\infty$。对所取 $T$，先按原报告路径的真实概率抽样，再按该路径的 $P_jdt/A$ 抽取位置与时刻，则两枚局部比值分别趋于一和零，且

$$
    E\left[\frac1A\int\sum_j P_j
                 (1-r_j^1+r_j^2)\,dt\right]
             \le C'_\delta e^{-c_\delta N_\delta/2}.              \tag{2}
$$

确实 $U_0=\int\sum P_j(1-r_j^1+r_j^2)dt\in[0,2A]$，所以 $E(U_0/A)\le(EU_0)^{1/2}(2EA^{-1})^{1/2}$。这里使用共同量下尾，避免额外按报告重新加权。给任意 $T$，若左边有下界 $d_0$，原式 (1) 中相应的比值至少为 $c d_0^2$。

## 待证范围

按 t13s 原格历史末节，只需对 $k=2,3$ 各有 $\limsup_{R\to\infty}\mathcal E(R,k)>0$，再有一列 $R\to\infty$ 满足 $\liminf_{k\to\infty}\mathcal E(R,k)\ge R^{-o(1)}$。前一项排除同一切线内的伸缩变化，后一项排除不同切线间漂移。两个条件成立时，所引稿用对数格距连续性接到任意正实格距，用固定探针方差一、矩紧性、非退化和换单位给出完整 C。也可在 (2) 的路径先行抽法下证明同样两档下界。

这两项下界仍待证。相同位置上 $T$ 与 $H-T$ 的直接增量互补，但 $r_j^\ell$ 含给定一枚自旋后整张表的条件变化。不能仅凭同位配平将其当成同一枚直接增量。
