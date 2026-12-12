# 摊开一层时所有祖先胞的累计费用

ising-10 内部 tilt，Lacia。采用[相对单胞 (1)–(6)](relative.md)、[摊开 (1)](smear.md)、09 端[随机切口 (1)–(4)](../../20261211-ising-c4-09/exchange/cut.md)、[实际磁荷下盖 (6)](../../20261211-ising-c4-09/cosine/pairloss.md)。候选证明。这里把带实际外场衰减的单胞误差对全部粗层累加，不要求近极大或梯度接触。细层统一弱荷仍是前提。

## 结论

固定任一实际磁切线的任一正单位，采用摊开稿的 $h,m,g_j,r_j=2^{-j},E_j,T_j$。$\mathcal P_J^\sigma$ 为用平移 $\sigma$ 的摊开网格，$\sigma$ 在单位立方均匀，$v=\sum_{C\in\mathcal P_J^\sigma}m(C)\rho_C$，$\|\rho_C\|_\infty\le A r_J^{-3}$。每枚概率密度支于 $C$，可依 $\sigma$ 可测选取。给定 $j_0\ge0$。假定
$$
             \sup_{x,\,s\le C_0 r_{j_0}}
                         g(s)m(B_s(x))\le e_* .                    \tag{1}
$$
$C_0$ 足够大固定，$e_*$ 充分小，只依模型和 $A$。取 $J\ge j_0$。

对任一层 $j$，记 $\mathcal P_j^\tau$ 为独立于 $\sigma$ 的胞代价格，每层取平移期望 $\mathbb E_\tau$，只要求该层一个周期内均匀。对 $P\in\mathcal P_j^\tau$ 及源 $u$ 写 $q_P(u)=g_j Q(u\mathbf1_P)$。则有 $\delta>0$ 使
$$
 \boxed{\quad
   \mathbb E_{\sigma,\tau}
       \sum_{j\le J}\sum_{P\in\mathcal P_j^\tau}
         [q_P(h)^2+q_P(v)^2]\,
                |Q(h\mathbf1_P)-Q(v\mathbf1_P)|
         \ \le C_{j_0}\left(2^{-\delta J}
                       +\sum_{l\ge0}2^{-\delta|l-J|}E_l\right).
 \quad}                                                            \tag{2}
$$
允许 $j$ 取全部非正整数及正整数，右侧只用非负层。常数另可依固定支撑域、切线单位和 $A$。即使 $J-j_0$ 任意大，也没有该层数因子。

设 $P_j(u)$ 在非负半轴上有 $P_j(0)=0$ 和 $0\le P_j'(u)\le u^2$，代价为
$$
    Z(h)=\sum_j Z_j(h),\qquad
    Z_j(h)=\mathbb E_\tau\sum_{P\in\mathcal P_j^\tau}
                             P_j(q_P(h))/g_j .
$$
例如[胞代价 (1)](cell.md)或附加权 $P_j(u)=\lambda_j u^3/3$，$0\le\lambda_j\le1$。则
$$
 \boxed{\quad
    \mathbb E_\sigma Z(v)
     \le Z(h)-\sum_{j>J} Z_j(h)
                + C_{j_0}\left(2^{-\delta J}
                       +\sum_{l\ge0}2^{-\delta|l-J|}E_l\right).
 \quad}                                                            \tag{3}
$$
对 $j\le J$ 用 (2) 即可。对 $j>J$，$v$ 每个细胞的质量由 $C_A2^{-3(j-J)}$ 乘相交的固定多枚 $J$ 层原胞磁荷之和上盖。它们的 $K_j$ 倍立方和至多 $C_A 2^{-(6-2\beta)(j-J)} E_J$，求和即得。这条对 $\lambda_j$ 的任意性只关乎整层摊开的费用。若在保质量反复微替换中要求该项无附加成本，还须另查 $\lambda_j\to0$ 等条件。

## 一枚胞的一份账

用 $H=h+v$，$\bar m(A)=Q(H\mathbf1_A)$。以下 $C$ 始终为 $\mathcal P_J^\sigma$ 的一枚胞，中心 $o_C$。对 $0\le l\le J$ 定义
$$
     M_l(C)=m(B_{B_0 r_l}(o_C)),\quad
     A_l(C)=g_l M_l(C),\quad
     J_C=\sum_{0\le l\le J}2^{-\gamma(J-l)} A_l(C).
$$
$B_0$ 充分大固定。各 $A_l(C)$ 有模型常数上盖。由[局部上盖 (1)](../../20261211-ising-c4-09/exchange/cut.md#分层量)的同色胞证明，$l\le J$ 时，$H$ 在同心任一预定固定倍 $r_l$ 内的磁荷至多 $C M_l(C)$，只须先把 $B_0$ 取足够大。由同一上盖的细层版本和 (1)，$H$ 在 $B_{c r_{j_0}}$ 以内所有球上归一荷均至多 $C_A e_*$，固定倍 $c$ 按需预选。若球中心不在某枚有源胞内，可移至所碰胞再放大。特别是任一边长不超过 $r_{j_0}$ 的胞中，$H$ 限制到该胞后在全尺度上归一荷皆小，由更大半径上的总荷上盖和滑动幂。

按一份固定次序将 $h$ 逐胞替为 $v$。取 $P\in\mathcal P_j^\tau$，$0\le j\le J$，先处理 $C\subset P$。当前源除去 $C$ 后限制在 $P$ 内，记为 $N+W_0+W_1$，其中 $N$ 在 $B_{D r_J}(o_C)$，$W_1$ 在 $B_{D' r_J}(o_C)$ 外，$W_0$ 在中间，取[相对单胞 (6)](relative.md#近邻与外部之间再留一圈)的固定倍数。$N$ 可包含被圆周截断的其它胞；球用最大范数。$U$ 为 $h|_C$ 或 $m(C)\rho_C$。记 $B_{C,P}=b_{o_C}(W_1)$。则在 $j\ge j_0$ 时，此次替换对 $Q(\cdot\mathbf1_P)$ 的影响绝对值至多
$$
                       C B_{C,P}^{1/2} D_C,                         \tag{4}
$$
其中 $D_C$ 不依赖 $P,\tau,j$ 或替换次序。$0\le j<j_0$ 不提 $B_{C,P}^{1/2}$。以下给出一份选择，所有常数可移入外面的 $C$。

取 $C^*$ 为原摊开网格上 $C$ 的同心固定奇数倍放大，包含 $B_{D'r_J}(o_C)$。$L(C^*,J;H)$ 为[随机切口 (2)](../../20261211-ising-c4-09/exchange/cut.md#随机切口)中各 $J$ 胞合并的损失。对固定参照二进格 $\mathcal D_l$ 和每个参照盒 $B$，$B^*$ 表同心固定倍放大，足够包含该盒上各点的所用固定倍 $r_l$ 邻域。置
$$
 \begin{aligned}
 D_C={}&L(C^*,J;H)
      +M_J(C)[A_J(C)^2+J_C^2+2^{-2\gamma J}]\\
      &+\sum_{l\ge J}2^{-\gamma(l-J)}
           K_l\!\!\!\sum_{\substack{B\in\mathcal D_l\\B\cap C^*\ne\varnothing}}
                            \bar m(B^*)^3 .
 \end{aligned}                                                     \tag{5}
$$
查 (4)。先将 $W=W_0+W_1$ 留下，按[相对单胞 (5)](relative.md#增量)比较两次 $\Delta_U Q(W)$，主项相同到 $C b_{o_C}(W)K_Jm(C)^3$，因新胞的独算荷差满足该上盖去掉 $b_{o_C}(W)$ 后的式子。对被撤下的 $N$，按同稿 (6) 处理。$D_0(U,N)\le L(C^*,J;H)$，因为 $U,N$ 使用不同 $J$ 胞。$I(U,W_0)\le C K_J M_J(C)^2$ 由固定倍分离交叉压强，所以乘 $Q(N)$ 后由 (5) 第二项支付。所有单胞误差项的外环量至多 $C(J_C+2^{-\gamma J})$，被测场 $V$ 为 $U,N,U+N$ 之一，有 $Q(V)\le C M_J(C)$。故其余只需估计 $\int L_i(V)^2 d\mu_V(i)$，因为混合积可用两份平方支付。按[摊开稿末节](smear.md#费率的两端)的分盒，$l\ge J$ 时每个小盒上的分配至多 $\bar m(B)$，局部荷至多 $\bar m(B^*)$，加权 Cauchy 得 (5) 末行。固定多枚略粗层由 $M_J(C)A_J(C)^2$ 吸收。$j<j_0$ 时直接用[摊开稿逐胞比较](smear.md#逐胞比较)的绝对版本；此时可能出现超出单位尺度的外环，由 $2^{-\gamma J}$ 项支付。以上比较对 $P$ 内其它胞任意截断有效，只有 $C$ 本身要求整枚在内。

按[摊开稿末节](smear.md#费率的两端)与[随机切口 (1)–(2)](../../20261211-ising-c4-09/exchange/cut.md)，对适当小的 $\delta>0$，
$$
   \mathbb E_\sigma\sum_C D_C\le
       C\left(2^{-\delta J}+\sum_{l\ge0}2^{-\delta|l-J|}E_l\right). \tag{6}
$$
具体地第一项直接用 $a=b=J$ 的放大版切口。第三项对 $C$ 求和只有固定重数，用局部上盖 $\widehat E_l$。第二项中将 $M_J(C)$ 上盖为固定多枚邻胞的 $m(C')$ 之和，而 $A_l(C)$ 的中心可换至 $C'$ 并增大 $B_0$。对 $m(C') A_l(C')^2$ 的求和，按 $l$ 层平移祖先先把 $A_l$ 换成祖先固定倍放大的量，其后即为摊开稿的粗端求和。具体得到
$$
 \mathbb E_\sigma\sum_C M_J(C) A_l(C)^2
    \le C\left(\sum_{l\le a\le J} E_a
                          +\sum_{a>J}2^{-\gamma_0(a-J)} E_a\right).\tag{7}
$$
乘 $2^{-\gamma(J-l)}$ 并求和即可。$2^{-2\gamma J}T_J$ 由随机切口 (4) 支付。

## 混合中的任意整胞组仍保有磁荷

若 $H'$ 是每枚 $J$ 胞任取原场或新场所得，$A$ 是整枚 $J$ 胞的并，则
$$
                         Q(H'|_A)\ge c\,m(A).                       \tag{8}
$$
给胞染固定多色，同色间距超过相对增量所需的大倍。只留同色内的 $A$，将要改变的胞逐个换成 $4m(C)\rho_C$。因 $A_J(C)$ 充分小，换入场自身的磁荷至少为 $3 m(C)$，由固定倍弱损失。任一其余同色背景下，该替换的实际增量非负，由[相对增量 (3)](../../20261211-ising-c4-09/cosine/upgrade.md)取相对误差至多 $1/3$。结果逐点至多为 $4 H'|_A$。用非负方向凹性和单调性后，对固定多个颜色按原场次可加性求和即得 (8)。

## 对任意给定的胞求祖先权

固定摊开平移 $\sigma$、胞 $C$ 和次序。在 $j\ge j_0$、$C\subset P$ 时，$P$ 必为含 $o_C$ 的 $\tau$ 格胞。记 $d=\operatorname{dist}(o_C,P^c)$，令 $n\ge0$ 为使
$$
                       (B_0+4) 2^{-j-n}<d
$$
的最小整数，记 $n_*=\min(n,J-j+1)$。平移平均下
$\Pr_\tau(n_*>m)\le C_{B_0}2^{-m}$。对 $j+n\le l\le J$，以整枚 $J$ 胞覆盖 $B_{B_0r_l}(o_C)$，所选胞全在 $P$ 且位于 $B_{(B_0+4)r_l}(o_C)$ 内。用 (8) 后删去半径 $D'r_J$ 以内的当前场，以 $\bar m(B_{D'r_J})\le C/g_J$ 计，得到
$$
            A_l(C)\le C g_l
               Q(W_1|_{B_{(B_0+4)r_l}(o_C)})+C g_l/g_J.
$$
对 $l$ 的平方和用滑动幂与几何级数卷积。具体将 $W_1$ 分为半径 $s$ 的二幂环，$a_s=g(s)Q((W_1)_s)$，则首项至多 $C\sum_{s\le C' r_l}(s/r_l)^\alpha a_s$。取平方求和至多 $C\sum_s a_s^2$。后项平方和有统一上盖。由于各 $A_l$ 本身也有统一上盖，补回遗漏的 $n_*$ 层并用[外环损失下盖 (6)](../../20261211-ising-c4-09/cosine/pairloss.md#任意总量的单侧下盖)得
$$
                 \sum_{l=j}^{J} A_l(C)^2
                        \le C_1(1+n_*-\log B_{C,P}).
$$
外环下盖从原格传至切线时只读该胞表的固定有限多环及一点梯度。故取 $c_1>0$ 充分小，
$$
    B_{C,P}^{1/2}\le C\,2^{n_*/2}
           \exp\left(-c_1\sum_{l=j}^{J} A_l(C)^2\right).            \tag{9}
$$
这里同时调小左端实际使用的正幂，即先用 $B_{C,P}^{1/2}\le B_{C,P}^{c_1 C_1}$，使 $n_*$ 的指数可积。未假设 $B_{C,P}$ 跨层来自同一外场。

因为 $q_P(h)^2+q_P(v)^2\le C A_j(C)^2$，由 (9) 和 $n_*$ 的几何尾有
$$
 \begin{aligned}
 &\sum_{j=j_0}^J \mathbb E_\tau
    \sum_{\substack{P\in\mathcal P_j^\tau\\ C\subset P}}
       [q_P(h)^2+q_P(v)^2] B_{C,P}^{1/2}\\
 &\hspace{40pt}\le C\sum_{j=j_0}^J
       A_j(C)^2\exp\left(-c_1\sum_{l=j}^J A_l(C)^2\right)\le C'.
 \end{aligned}                                                     \tag{10}
$$
最后一和按指数差望远镜，$x e^{-x}\le1-e^{-x}$。由 (4) 和 (6)，整枚胞在 $j_0\le j\le J$ 的贡献已满足 (2)。$0\le j<j_0$ 用有界层数和容量上盖支付。$j<0$ 时，固定支撑域的整盒容量给 $q_P(h)+q_P(v)\le C g_j$，这些平方可和。对这些粗层的整枚胞，(4) 不提 $B$ 因子的证明仍适用。

## 被胞代价格切开的摊开胞

如果 $C$ 被 $j\le J$ 的 $\tau$ 格面切开，至多分为八片，每片替换对本区总荷的影响至多 $2m(C)$，由独算荷、单调性和 GHS。对 $j\ge0$，该胞碰到各区的 $q_P(h)^2+q_P(v)^2$ 仍至多 $C A_j(C)^2$。切开概率至多 $C 2^{-(J-j)}$，故其总费用按 (7) 加几何权求和即得 (2) 的右边。对 $j<0$ 只用 $C g_j^2$ 和同一概率，再按切口 (4) 控制 $2^{-J}T_J$。这就证得 (2)–(3)。

独立的 $\tau$ 平移可在所有层使用一套网格，也可逐层单独积分，不据此断言每个确定平移都满足同一上盖。当前结论支付 $X$ 的累计代价，未抵消 $Y$ 端分盒紧化奖励的损失。
