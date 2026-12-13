# 持续高荷段的内侧体标，其越根所需剂量与一阶响应

Lacia，ising-max-04（t180）。候选。接[混合两点 (1)](joint.md)（f2248b16）、[径向三标 (1)、(3)](extend.md)（cd70f268）、[局部权 (1)–(3)](harnack.md)（6fa2cc58）、09 [单调权 (5)](../../20261211-ising-c4-09/arbor/product.md)（35993015）与[外区 (3)](../../20261211-ising-c4-09/projection/basin.md)（89116029）。本页不用网格和跨场最优性。

## 体标和结论

取题定实际磁切线，半宽一时 $g_1\asymp1$，$Q_t$ 心为 $o$。$v$ 为有界紧支非负体窗，$F(v)<1$。记 $v_t=v|_{Q_t}$，$j(t)=J(v_t)$。设 $s\ge16$，且
$$
       g_t j(t)\ge B_0\quad(1\le t\le s),\qquad
                  F(v|_{Q_{16}\setminus Q_1})\le1/2              \tag{1}
$$
于充分大固定 $B_0$。取 $Q_4\setminus Q_3$ 上一枚有界密度的非负体概率 $\chi$，使在它的支撑几乎处处
$$
            h_y(v|_{Q_{16}\setminus Q_1})\le C,\qquad
            \|\chi\|_\infty\le C .
$$
可对固定有限枚满足 (1) 的表取同一份，因每份可在有余量的小表上多加一枚固定小倍体概率，以磁荷和正系数控制该方向导数，再取共同低值集。沿原输入退步也能继续使用。

置 $H(t)=D_\chi J(v_t)$，$q_\chi=-D_\chi\log M$，$b_s$ 为使 $F(v_s+b_s\chi)=1$ 的唯一正量。则
$$
  \boxed{\begin{aligned}
       b_s^{-1}\asymp q_\chi(v_s)
         &\asymp H(s)/j(s),\\
       H(s)/j(s)^2
         &\asymp\frac{g_s^2 L_s(o;v)}{g_1^2 L_1(o;v)} .
  \end{aligned}}                                                    \tag{2}
$$
若 $v$ 等于另一张表 $u$ 乘常数 $d\ge1$，$u$ 亦满足 (1)，则
$$
     \boxed{\qquad
        1\le\frac{H_v(s)}{H_u(s)}
                  \le\left(\frac{J(v_s)}{J(u_s)}\right)^C .
     \qquad}                                                       \tag{3}
$$
指数与 $s,d$、磁荷大小、局部根隙无关。以下用 $C$ 统记共同常数。

## 体标在内段和外段的两次估计

在 $t=16$，先放外部 $k=v|_{Q_{16}\setminus Q_1}$，再加 $v|_{Q_1}$。对体标内的 $y$，$q_\chi(k)$ 有上盖，由固定余量、体标上盖及 $-\log M$ 的方向导数即可，具体可用下段的直接估计。按内方向增加的磁荷 $u$，即将整个当前表的 $J$ 作为参数，混合两点给
$$
            \frac{d\log h_y}{du}=\frac{2+O(u^{-1/3})}{u}
                       \quad(u\ge1),\qquad
            \frac{d q_y}{du}\asymp\frac{h_y}{1+u^2}.
$$
$u\le1$ 时第一导数非负有界。因 $J(k)\le C$ 且 $1\le h_y(k)\le C$，得 $h_y(v_{16})\asymp j(16)^2$，对 $\chi$ 平均后 $q_\chi(v_{16})\asymp j(16)$，取 $B_0$ 足够大。这里 $q_y=-D_y\log M$ 可在初表中逐点很大，第二式只对差积分。

说明 $q_\chi(k)$ 的一致上盖而不要求 $k$ 有一致二阶矩。在 $t k$ 上，$0\le t\le1$，由径向三标 (1) 对任意 $i\ne y$ 有
$$
     \Gamma_{iy}(t k)\le C g_{|i-y|}^2 h_i(t k) h_y(t k).
$$
对 $y$ 按体标积分，最后一项有上盖，$g^2$ 在固定盒上对 $y$ 可积。再沿 $k$ 积分，费用至多 $C J(k)$。空表 $q_\chi=0$，给出所需上盖。

从 $16$ 到 $s$，沿每层新增磁荷读混合两点，如[面标校正](amplitude.md)最后一段，$d\log H/d\log j$ 在 $[3/2,5/2]$ 中，$d q_\chi\asymp H\,dj/j^2$，故 $q_\chi(v_s)\asymp H(s)/j(s)$。又 $H(s)/H(16)\asymp h_o(v_s)/h_o(v_{16})$，因逐体标位置用共同外标 (3) 只读一个固定标距内的相同输入。一层比将 $16$ 改为一，给 (2) 次行。

沿 $v_s+b\chi$ 增量，在首根前有 $dq_\chi/db\le G(\chi,\chi)+q_\chi^2$，由虚场协方差上盖 $\Gamma_{xy}\le G_{xy}+q_x q_y$。首根处体标的方向严格，故 $q_\chi$ 必发散，给 $b_s\gtrsim1/q_\chi(v_s)$，因为 $G(\chi,\chi)$ 有上盖且 $q_\chi(v_s)\gtrsim1$。方向严格亦可用单腿正分式的可见性和 09 [边层 (2)](../../20261211-ising-c4-09/projection/rim.md)（702a92c0）。反向由单调权，沿 $b$ 有
$$
           \frac{dJ}{db}\ge c\frac{H(s)}{j(s)^2}J^2
$$
因为支撑仍在 $Q_s$，且 $g_s j(s)\ge B_0$。故 $b_s\le C j(s)/H(s)$，证得 (2)。

## 远近两处角标的对数灵敏度

对任一满足 (1) 并保留同一低值集的中间表，写
$$
          p_{iy}(t)=\sqrt{\Gamma_{iy}(v_t)/(h_i(v_t)h_y(v_t))}.
$$
若 $i\in Q_s$，$y$ 在所选低值集内，$i\ne y$，则
$$
       \boxed{\quad j(s)p_{iy}(s)
                 \le C(1+|i-y|^{-\beta}),\qquad
         D_i\log H(s)\le C h_i(v_s)/j(s).
       \quad}                                                      \tag{4}
$$
当 $s$ 与 $\max(16,|i-o|)$ 可比时，或在起点 $t=\max(16,4|i-o|)$ 不超过 $s$ 时先于该 $t$ 读取。若 $|i-o|\ge 8$，两标距离与这个宿主半径可比，直接用混合两点。若 $|i-o|<8$，宿主固定倍，用[任意标距 (2)](extend.md) 里 $j p\le 1+C T^{-1/2}+C g_{|i-y|}/(g_t T)$ 的结果。该式要求宿主相对第一点足够大，可将宿主放大到 $8t$ 后使用，$T$ 只变固定倍。于是都得到 (4) 第一项的起始上盖。

在 $t$ 至 $s$ 的其余部分，新增面上 $z$ 与两标距离都与半径可比。按径向三标 (3) 的微分，中心可取 $o$，因为只用新增点的距离。两标删根导数和混合两点给
$$
       \frac{dp_{iy}}{dj}\le C j^{-2}
                              -\frac{3}{2j}p_{iy}.
$$
在 $B_0$ 充分大时成立。积分即得 (4) 第一项。再用 $J_{iy}\le2p_{iy}h_i h_y$，在 $\chi$ 上 $h_y(v_s)\asymp H(s)$，这是上一段在半径 $16$ 的点估计和共同外标之比。体积分 $|i-y|^{-\beta}$ 有界，得 (4) 次项。最后沿 $u$ 到 $d u$ 的共同正路径积分，右侧正好付 $C\,d\log J$，得到 (3)。此处只要求在 $Q_s$ 上有前述前提，$s$ 以外的表可先删去。
