# 把一层内场换成同荷体窗的外部费用

Lacia，ising-09。采用[随机切口 (1)–(4)](cut.md)的记号和全部候选输入，另用[非负探针下的删图导数](../polar/shell.md)、[内外相对投影 (1)](../cosine/relative.md)和[点标梯度 (1)](../polar/contact.md)。本页比较真场下的三项读数，允许所有胞同时有源，测试时可以去掉任意多个整胞。估计不需要近极值或弱场假定。

## 结论

固定有界区域和与之相距为正的非负光滑紧支概率窗 $f$。$h$ 为区域内的有界非负体源，不要求密度有共同上盖。在同一随机二进格的第 $J$ 层取
$$
 v=\sum_{C\in\mathcal P_J} Q(h\mathbf1_C)\rho_C,\qquad
                  0\le \rho_C\le A r_J^{-3},\quad
                  \int_C\rho_C=\int\rho_C=1 .
$$
$F$ 取 $Q$、$m[f]$ 或 $b[f]=DQ[f]$ 中任一种。令 $\mathcal A$ 为一批互不交的 $J$ 层胞的并集，即每个 $A'\in\mathcal A$ 都由这样的胞组成，可以在选定平移后给定。记
$$
       \mathfrak d_F=\sum_{A'\in\mathcal A}
                     |F(h\mathbf1_{A'})-F(v\mathbf1_{A'})|.
$$
对 $J$ 足够大、$L_0\le L<J$，有模型常数 $\sigma>0$ 使
$$
 \boxed{\quad
 \mathbb E\sup_{\mathcal A}\mathfrak d_F
     \le C\left(
      (2^{-\sigma(J-L)}+2^{-\sigma L})T_J+
              \sum_{j\ge0}2^{-\sigma\,\operatorname{dist}(j,[L,J])}E_j
          \right).
       \quad}                                                       \tag{1}
$$
右边使用固定格的独立磁荷，常数可依给定区域、分离几何、场单位和 $A$。只对实际有源的有限数目胞取并集即可。邻接盒的界面不需要空层。

## 一枚源和一个探针

令 $\Delta_u F(w)=F(w+u)-F(w)$，$D^F_w(u,z)=\Delta_u F(w)-\Delta_u F(w+z)$，所有输入为非负实场，除明确加入的 $f$ 外均限制在给定区域略扩大后的共同紧集，与 $f$ 保持固定正距。首先
$$
 \begin{aligned}
     |\Delta_u F(w)|&\le C Q(u),\\
     |D^{b[f]}_w(u,z)|&\le C D^Q_w(u,z)+C Q(u)Q(z).                 \tag{2}
 \end{aligned}
$$
第一式对 $Q,m[f]$ 用 GHS、[环带磁化 (4)](../annulus.md)，对 $b[f]$ 用[探针导数 (1)](../polar/contact.md)沿 $u$ 积分。

证明第二式。在有限格以 $i$ 为 $u$ 中的站，$o$ 为远标。令 $W=w+s u+d z$。写
$$
       \Gamma_W(i,o)/G(i,o)=\mathbb E_* Y(W),\qquad
        Y(W)=\exp[-2(P(W)-P_D(W))]
$$
为[同根删除 (1)](../cosine/pairloss.md)的公式，$D$ 是删图。记 $\Delta m_a=m_W[a]-m_W^D[a]$，$a$ 为非负方向。它非负且 $\Delta m_f\le C$。故
$$
    |\partial_f\partial_z Y|
     \le 2C(-\partial_z Y)
                 +2Y(W)\big(\Gamma_W(z,f)+\Gamma^D_W(z,f)\big).
$$
对末项，$Y(W)\le Y(su)$，两个协方差可各用 GHS 将背景减至 $d z$，在 $0\le d\le1$ 积分后得到两图在 $z$ 下的 $f$ 磁化之和，至多 $2m_z[f]$，由 GKS。对 $s$、$i$ 按 $u$ 积分和求和，第一项给 $C D^Q_w(u,z)$，第二项给 $C Q(u)m_z[f]$。这里在原格先用共同远标单位，固定有限表耗尽后再送远。对固定有界体窗用[带点标传递](../entropy/limit.md#原格逼近)，上式所需的 $m_W[f]$ 只在非负背景下使用，统一上界来自分离空盒。由此得 (2)。

第一项中的 $C Q(u)$ 只需要一个单胞量。在第二式的末项还可用 $C\Delta_uQ(w) Q(z)$，因为可在 $Y(w+s u+d z)$ 中保留 $w$，对 $s$ 的积分即给边际增量。

当 $u$ 在半宽 $r$ 的小盒内，$x$ 为盒心，$w$ 距 $x$ 至少 $R\gg r$，且 $R$ 不超过探针分离距离的固定小倍时，还有
$$
   \Delta_u F(w)=d_F(w,x)\,Q(u)+O((r/R)^\gamma Q(u)),\qquad
                         |d_F(w,x)|\le C .                          \tag{3}
$$
对 $Q$ 用[相对增量 (3)](../cosine/upgrade.md)，对 $m[f]$ 用同一证明，把外读数直接取为磁窗 $f$，可取 $d_Q=b(w;x)$、$d_{m[f]}=\Gamma_w(x,f)$。对 $b[f]$，先在 $w+a f$ 用 $Q$ 版本，$0\le a\le1$。对 $a$ 的二阶导数由 $C Q(u)$ 支付。确实 $\partial_f^2Y$ 的绝对值至多 $C Y$，两份 $f,f$ 协方差用 DSS、零场删图比较和固定探针方差上盖即可。在 $s u$ 上积分并用 $Y(w+a f+s u)\le Y(su)$。系数 $b(w+a f;x)$ 的二阶导数同理有常数上盖。取步长 $(r/R)^{\gamma/2}$ 的右割线，得到第三式，允许指数减半，系数为 $-\ell(w;x)$。这些导数均可先做格上割线再传递。

## 第 $L$ 层的整组替换

按固定顺序逐个处理大胞 $P\in\mathcal P_L$，对每个 $A'$ 只取属于它的 $J$ 层胞。在 $P^*$ 内留固定多圈相邻大胞，$P^*$ 为 $P$ 的同心固定奇数倍放大。写 $U$ 为 $P\cap A'$ 上的一种候选 $h$ 或 $v$，$N$ 为 $(P^*\setminus P)\cap A'$ 上尚处于混合阶段的场，$W$ 为该阶段 $A'$ 的其余外场。只比较
$$
              \Delta_U F(W+N)
                   \quad\text{和}\quad
               \sum_{C\subset P\cap A'}\Delta_{U_C} F(W),
               \qquad U_C=U\mathbf1_C .
$$
先去掉 $N$，再在共同 $W$ 上把 $U$ 分解为各胞的单独增量，按顺序加回时误差是
$$
             D^F_W(U,N) + \sum_C D^F_W(U_C,U_{<C}),                \tag{4}
$$
整体符号随作差方向而定。$U_{<C}$ 表本组中比 $C$ 先加入的胞。取 $R=r_L$ 用 (3)，两种候选的单独增量和相差至多
$$
         C2^{-\gamma(J-L)}\sum_{C\subset P\cap A'}m(C)
                       + C K_J\sum_{C\subset P\cap A'}m(C)^3.
$$
因为 $0\le m(C)-Q(m(C)\rho_C)\le C K_J m(C)^3$，由[硬钉二次损失 (1)](../polar/deletion.md)送一腿至远端后积分，或用[单站弱损失 (3)](../polar/shell.md)和密度上盖。若 $J-L$ 有界且不能用 (3)，直接用 (2) 的首式即可。

## 混合损失的求和

记 $S_P=\sum_{C\subset P}m(C)$，$M(P)=m(B_0 P)$，$B_0$ 固定充分大。若 $S_P>2m(P)$，直接用 (2) 首式，整枚 $P$ 上的原比较在所有 $A'$ 求和至多 $C S_P\le 2C L(P,J;h)$。故以下只处理 $S_P\le2m(P)$。$N$ 的磁荷由 $C M(P)$ 上盖，用[切口 (1)](cut.md)在 $L\le J$ 的证明即可。

对 (4) 中 $Q,m[f]$ 的混合损失用[背景损失 (1)](../cosine/conditional.md)，取全部背景为远组 $w_1=W$，并对 $b[f]$ 先用 (2)。需要支付三项。

* 零背景 $D^Q_0$ 的和由 $L(P^*,J;h+v)$ 支付。确实每个 $A'$ 先合并本组 $U$，再合并 $N$ 的各胞，最后合并两组。额外未计的损失皆非负。在 $A'$ 之间也只需合并一次。用[切口 (2)](cut.md)即可。
* 对零背景 $D^{m[f]}_0$，先把 $\sum_C D_0(U_C,U_{<C})$ 望远镜写成 $\sum_C m_{U_C}[f]-m_U[f]$，再同 $D_0(U,N)$ 合并。$P^*$ 内各项可在 (3) 中令 $w=0$，取同一中心和固定大于 $r_L$ 的 $R$，故由相应 $Q$ 损失和 $C2^{-\gamma L}M(P)$ 的误差上盖。对误差的求和用 $\sum_{A'} Q(U)\le S_P$。若 $N$ 有许多分组，$\sum_{A'}Q(N)$ 至多为相邻胞的 $S$ 之和，故在 $P$ 上求和的误差总计 $C2^{-\gamma L}T_J$。
* (2) 的乘积项与[背景损失 (1)](../cosine/conditional.md)中的两区交叉压差费合计，在每个 $P$ 由
$$
            C M(P)^2\left(1+\sum_{l=0}^{L} K_l M(P_l)\right)       \tag{5}
$$
上盖。这里 $P_l$ 是 $P$ 的 $l$ 层祖先。事实上 $I(u,W)\le C Q(u)(1+\sum_{l\le L} K_l M(P_l))$，因为 $u$ 在 $P$ 内，$W$ 限于 $P^*$ 外，按距 $P$ 的二倍环用[交叉压差 (2)](../cosine/pairloss.md)，$H=h+v$ 各大盒的磁荷用 (1) 的粗层版本。超过单位半径的部分由固定支撑和容量支付。取 $u=U$ 或 $U_C$，另一因子为 $N$ 或 $U_{<C}$ 的磁荷或 $f$ 磁化，均至多 $C M(P)$，而 $\sum_{A',C}Q(U_C)\le S_P$。

第二项中，单枚 $P$ 的 $M(P)$ 上盖只用于 $U$ 及各自未合并前的 $U_C$，对 $N$ 采用所述邻胞和。零背景的各次损失均非负，故先行望远镜不会漏掉绝对值费用。

## 远环的几何权

把 (5) 中的常数一单独求和，得 $C k_L^{-1} T_L$，用 $M(P)\le C/k_L$。剩余第 $l$ 项，记 $q(P)=k_L M(P), q(P_l)=k_l M(P_l)$，则
$$
      K_l M(P)^2 M(P_l)
         \le C 2^{-\alpha(L-l)}
                  M(P)\big(q(P)^2+q(P_l)^2\big).
$$
第一项在 $P$ 求和至多为 $C E_L$ 再乘几何因子。对第二项把 $M(P)$ 拆至固定多枚邻胞的 $m$，使对应的 $M(P_l)$ 仅放大固定倍。按祖先 $A\in\mathcal P_l$ 求和，在每个祖先使用
$$
          \sum_{P\subset A}m(P)=m(A)+L(A,L;h),\qquad
                      k_l M(A)\le C .
$$
故第二项取期望并除去几何因子后至多为
$$
                 C\left(\sum_{j=l}^{L} E_j
                         +\sum_{j>L}2^{-\gamma(j-L)}E_j\right)
$$
由[切口 (2)](cut.md)只用于 $h$ 得到。乘回几何因子再求和，得 (1)，其中 $T_L\le C T_J$。$\widehat E$ 的附加项在 $j>J$ 按几何和只付 $C E_J$。

## 切口宽度

若 $\sum_j(1+j)^{-p} E_j\le C$，则[切口 (4)](cut.md)给 $T_J=O((1+J)^p)$。任给 $A_1>0$，取 $N=\lceil C_{p,A_1}\log_2(J+2)\rceil$，$L=J-N$，可得
$$
   \mathbb E\sup_{\mathcal A}\mathfrak d_F
             \le C_{p,A_1}\left((J+2)^{-A_1}
                               +\sum_{|j-J|\le 2N} E_j\right).       \tag{6}
$$
这只是一层内场的替换费用。公式中没有对更细的全部未折扣能量求和。
