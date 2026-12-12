# 只在遇到另一张表的球中限制一侧的磁荷

采用[交互压强 (1)、(7)](interaction.md)、[两端缓冲 (1)–(4)](buffer.md)、[疏隔弱源 (1)–(4)](dilute.md)和[单点磁化 (1)](magnetization.md)的原格记号及候选输入，特别是 09 的[随机切口 (1)][cut]、[相对传递 (1)][rel]和[全剂量磁荷比 (1)][closure]。以下最差比的推导不预设尺度律。与 C 互推时另用 09 的[尺度选择 (1)–(2)][selection]及所引首次退出和 07 端长链，未独立复核。

## 锐式

固定整数 $n>1$，两枚剂量比 $0<t,u\le1$。$h,k$ 是两份非空、有限支撑非负场，允许正硬钉。两支撑不交，并集内最小站距至少为 $L$。只在**碰到 $h$ 支撑**的球上要求 $k$ 的尺度归一荷小，写
$$
        e(h,k)=\sup_{\substack{x\in\mathbb Z^3,\,s\ge1\\
                      B_s(x)\cap\operatorname{supp}h\ne\varnothing}}
                                  g_s Q(k_{B_s(x)}).
$$
半径可以从一开始，因 $s<L/2$ 的这些球中没有 $k$。$h$ 除站距外不受限制。$k$ 在不碰 $h$ 支撑的球中也不受此条件约束。用[单点稿](magnetization.md)的 $A_n,B_n,l_n$，即疏隔表的最差磁荷比、最差单点磁化比与远距二点比。则
$$
         \boxed{\quad
      \limsup_{L\to\infty,\ e(h,k)\to0}
          \frac{I(t n_*h,u n_*k)}{I(h,k)}= A_n B_n.
                 \quad}                                            \tag{1}
$$
上极限即在 $L\ge1/\epsilon,\ e(h,k)\le\epsilon$ 上取上确界后令 $\epsilon\downarrow0$。甚至可在两表要求全硬钉，或各站均为同一个事先指定的有限正强度。

下盖先选任意一张 $k$ 表。取站距和距原点均极大的 $h$ 表，逼近最优 $B_n$。在原点附近放置已选好的 $k$。两组间距可远超 $k$ 的直径，且使 $e(h,k)$ 任意小，因为所测球的半径至少是两组距离的一半。按[相对传递 (1)][rel]以 $k$ 为内端，沿两边的剂量积分，得
$$
         I(h,k)=(1+o(1))Q(k)m_h(0)
$$
及像表同式。最后取 $k$ 逼近最优 $A_n$，使用[全部剂量][closure]和单点稿的强度限制版本即得。

## 一个原格条件

记 $J_n$ 为 (1) 左侧。若 C 成立，则 $A_n=n^\Delta,\ B_n=n^{-\Delta}$，故 $J_n=1$。反向，由[单点稿 (1)](magnetization.md)，$J_n\ge A_n^2 l_n$。而 $A_n$ 至少是 09 [尺度选择稿][selection]中同倍率全部硬立方图样的膨胀比 $a_n$，由该稿 (1) 及[原格磁荷比][closure]。因此在上游候选成立的条件下
$$
           \boxed{\qquad
               \mathrm C\quad\Longleftrightarrow\quad
                              J_2\le1,\quad J_3\le1 .
           \qquad}                                                  \tag{2}
$$
本文不声称已得右侧的两项上盖。已有的常数倍比较见[交互压强 (14)](interaction.md)。

## 分组原则

以下证 (1) 上盖。全部估计先取有限剂量，硬钉由向上逼近。将 $h,k$ 的原格支持站作为两份带标签的表。在比较中，所划分的子集在像表按站号乘 $n$，不在像表重新作停止选择。

取[弱源稿](dilute.md)的平移随机网格，参数 $M$ 足够大。终胞对记为 $(P,Q)$，宽度为 $s$，第一胞载 $h$，第二胞载 $k$，用 $o_P,o_Q$ 表最近中心站。仍有 $s\ge L/(2M+2)$。选大常数 $B$ 及小常数 $\epsilon>0$，暂不取极限。一枚宽为 $r$ 的网格胞 $C$ 满足
$$
                      g_r Q(h_{B C})\ge\epsilon                     \tag{3}
$$
就标记它。凡提到所选格站的距离，都对取整留有固定几何余量。对有限支撑场和固定 $\epsilon$，足够大的层没有标记，故只需有限段一致平移。每个 $k$ 站 $y$ 从细到粗取包含它的第一枚标记胞 $C(y)$。若没有，则记 $C(y)=\infty$。只要 $C(y)$ 有限，它的边长至少为 $c_B L$。

写 $h^{\rm in}(y)=h_{3C(y)}$、$h^{\rm out}(y)=h-h^{\rm in}(y)$。无标记时令内份为全部 $h$。在 $I$ 中先沿 $k$ 求导，再对每个位置分开读数，
$$
  \begin{aligned}
       I&=I_{\rm far}+I_{\rm near},\\
       I_{\rm far}
          &=\sum_y k_y\int_0^1
               [m_{b k+h^{\rm out}(y)}(y)-m_{b k}(y)]\,db,\\
       I_{\rm near}
          &=\sum_y k_y\int_{[0,1]^2}
             \Gamma_{h^{\rm out}(y)+a h^{\rm in}(y)+b k}
                               (\sigma_y,\sigma(h^{\rm in}(y)))\,da\,db .
  \end{aligned}                                                     \tag{4}
$$
非负性逐项成立。两式中 $a,b$ 是独立强度参数。像表上用同一划分，也有精确相加。

下面构造两个非负和 $Z_{\rm far},Z_{\rm near}$。用撇号表示在**同一组网格标签**上改读像表参数的量，$\mathcal E$ 始终取原表及一张预先固定的网格。按[交互压强 (1)](interaction.md)，改用任一平移网格时的同一能量由它的固定倍数支付。所要的上下盖是，对任意小 $\rho>0$ 可固定全部几何参数使
$$
  \begin{aligned}
       I(h,k)&\ge(1-\rho)E_{\rm 网格}(Z_{\rm far}+Z_{\rm near})
                                      -(\rho+o(1))I(h,k),\\
       I(t n_*h,u n_*k)&\le(1+\rho)E_{\rm 网格}
                                      (Z'_{\rm far}+Z'_{\rm near}).
  \end{aligned}                                                     \tag{5}
$$
$o(1)$ 沿 (1) 的极限，允许依赖已固定参数。

## 从细端截断位置标签

取二幂 $W\gg1$。对远部，遍历每个有限标记胞 $C$，宽 $r$，把它分成宽 $r/W$ 的小胞 $D$。保留那些在它自身至 $C$ 的路径上，除 $C$ 外没有标记的 $D$。只计含有 $k$ 站的胞，且 $L$ 对固定参数充分大，使所用网格宽度至少为一。令
$$
        Z_{\rm far}=\sum_{C,D} Q(k_D)m_{h_{(3C)^c}}(o_D).
$$
实际 $y$ 的首个标记为 $C$ 时，必在一个被保留的 $D$ 内。按 (4) 给每个保留的 $D$ 的全部站作一次 $C$ 读数，所得和记为 $\widehat I_{\rm far}\ge I_{\rm far}$。

对近部，每个终胞对 $(P,Q)$ 中将 $Q$ 分成宽 $s/W$ 的子胞 $D$。从每个 $D$ 自身开始向上找首个标记 $C$。找不到，或找到且 $P\subset 3C$，才保留 $D$。写 $E_{P,Q}$ 为这些 $D$ 的并。因为网格嵌套，若 $C$ 宽不小于 $s$，则 $P$ 和 $3C$ 或包含或不交。若 $C$ 宽不超过 $s$ 且含 $D$，则 $C\subset Q$，$3C\subset3Q$，与 $P$ 不交。因此对保留的 $D$，所用 $C$ 必为 $Q$ 的严格祖先或无穷，且对这一对中所有保留子胞都是同一枚。记为 $C(P,Q)$。定义
$$
    Z_{\rm near}=\sum_{(P,Q)}
              G(o_P,o_Q) Q(h_P) Q(k_{E_{P,Q}}).
$$
令 $\widehat I_{\rm near}$ 在每对上用 (4) 第二个积分，$y$ 取 $E_{P,Q}$ 中的 $k$ 站，内外场按 $C(P,Q)$ 划分，协方差第二个槽只取 $h_P$。实际内份读数都被精确计入。确实若比 $D$ 更细的标记先被遇到，则其放大三倍不可能碰到 $P$，原式在该对没有内份。故 $\widehat I_{\rm near}\ge I_{\rm near}$。

撇号版两项 $Z$ 就在同一个和式上把 $Q(k_D),Q(h_P),Q(k_E)$ 换为相应搬移后剂量的荷，站点换为 $n o_D,n o_P,n o_Q$，远部的外份换成 $t n_*(h_{(3C)^c})$。两项上盖立即成立，
$$
     \widehat I'_{\rm far}\le(1+C W^{-\gamma})Z'_{\rm far},
          \qquad
     \widehat I'_{\rm near}\le(1+C M^{-\gamma})Z'_{\rm near}.       \tag{6}
$$
远部用 GHS 仅保留 $D$ 内的第二份场，再用相对传递。近部撤去 $P,E_{P,Q}$ 以外各站的两份场，再用[弱源 (2)](dilute.md)。均不需要像表的局部荷小。

## 多计的费用

这里无需概率。每一笔多计都可归入一枚含有该站的更细标记胞 $T$，其宽度 $d$ 满足远部 $d<r/W$ 或近部 $d<s/W$。可以取实际首标记。远部中对固定 $T$ 和每个 $r$，其祖先 $C,D$ 各至多一枚。撤去 $T$ 外的第二份场，用[缓冲 (1)](buffer.md)，全部所算的 $T$ 内站至多付
$$
              I(h_{(3C)^c},k_T)\lesssim g_r Q(k_T).
$$
近部对固定 $T$ 和每个 $s$，$Q$ 至多一枚，可能的 $P$ 至多 $C_M$ 枚。每笔按 GHS 和分离上盖至多付 $C g_{Ms}^2 Q(h_P)Q(k_T)\le C g_s Q(k_T)$。每次对一个实际站子集上盖时，可先在 (4) 去掉相应多余场，再把该项的两个积分槽都补至上式的完整子表。按滑动幂相加，
$$
 \begin{aligned}
       0&\le\widehat I_{\rm far}+\widehat I_{\rm near}-I\\
        &\le C_M W^{-\alpha}\sum_{T\text{ 标记}}g_d Q(k_T)
         \le C_{M,B}\epsilon^{-1}W^{-\alpha}\mathcal E .
 \end{aligned}                                                     \tag{7}
$$
最后用 (3) 和[固定倍放大](interaction.md)。所以可以在已经固定 $M,B,\epsilon$ 后再把 $W$ 取足够大。

## 远部的下盖

取 $0<p\ll1$，$1/W\ll p$。对保留的 $C,D$，以 $o_D$ 为心取半径 $pr$ 的盒 $V$，含 $D$。写 $u_0=h_{(3C)^c}$，$v=b k_V$，$w=b k_{V^c}$。逐站 $y\in D$，
$$
 \begin{aligned}
   m_{v+w+u_0}(y)-m_{v+w}(y)
      &\ge [m_{v+u_0}(y)-m_v(y)]
                                  -[m_{v+w}(y)-m_v(y)]\\
      &\ge (1-Cp^\gamma)b_v(y)\,m_{u_0}(o_D)
                         -C b_{b k_D}(y) m_{k_{V^c}}(o_D).
 \end{aligned}                                                     \tag{8}
$$
第一行由 FKG，第二行第一项用[相对传递 (1)][rel]，因为 $u_0$ 到 $D$ 距离至少为固定倍 $r$。第二项在 GHS 下把 $v$ 换为 $b k_D$，再用相对传递，取 $Wp$ 充分大即可。

标记条件使 $B C$ 内存在 $h$ 站。于是沿 $o_D$ 周围半径不小于 $pr$ 的环，扩大半径固定倍就能碰到 $h$ 支撑。由 $e(h,k)$ 定义及[环带上盖][ann]，
$$
      m_{k_{V^c}}(o_D)\le C_{B,p} e(h,k)g_r,\qquad
                      m_{u_0}(o_D)\le C g_r .
$$
将 (8) 乘 $k_y$，求和及对 $b$ 积分。第一项梯度积分至少为
$$
         Q(k_D)-\Lambda(k_D,k_{V\setminus D}).
$$
这是因为可以把 $V\setminus D$ 上的剂量升到末值再积分。第二项按 $Q(k_D)$ 支付，全部第二项至多为 $C_{B,p,W}\epsilon^{-1} e(h,k)\mathcal E$，由每层的标记条件和固定倍放大。

为控制 $\Lambda$，对每一层的 $C$ 像[弱源稿 (4)](dilute.md)一样按平移前的胞编号，取一枚固定放大盒 $U$，同时包含一切可能的 $B C,V,D$。只要该编号有机会出现，$g_r Q(h_U)\ge\epsilon$ 且 $g_r Q(k_U)=o(1)$。原网格中 $D$ 的切开概率在宽 $a$ 胞上至多 $C_W a/r$，不对是否保留该胞条件化。上盖用 $\Lambda(k_D,k_{U\setminus D})$，若在某些位移下没有选取，仍可用同一子胞编号的上盖。由[随机切口 (1)][cut]，其期望为 $o(1)Q(k_U)$。$U$ 可用边长为 $r$ 的固定二幂倍的盒。乘回 $C g_r$，以 $g_r Q(h_U)\ge\epsilon$ 及固定倍放大求和，得
$$
       E_{\rm 网格}\widehat I_{\rm far}\ge
             (1-Cp^\gamma) E_{\rm 网格} Z_{\rm far}-o(1)\mathcal E .
                                                                    \tag{9}
$$

## 近部的下盖

若终对 $(P,Q)$ 有保留的子胞，则 $Q$ 本身没有标记。取 $\delta>0$，按[缓冲 (4)](buffer.md)选内外盒放大常数及 $M$，再选 (3) 的 $B$ 充分大，使下文固定扩大盒均能放在 $B Q$ 内。于是
$$
     g_s Q(h_{B Q})<\epsilon,\qquad
                      g_s Q(k_{B Q})=o(1)
$$
后式因 $P\subset B Q$ 非空且 $P$ 有 $h$ 站。将 $\epsilon$ 取小到满足缓冲稿的弱条件。对每一对令 $U=P_2,\ V=Q_2$ 为缓冲稿中的两外盒，记 $E=E_{P,Q}$。在 (4) 的近部协方差中，$P$ 上的第一份源系数恰为 $a$，其余第一份源系数至多为一。第二份系数始终为 $b$。把[弱源 (3)](dilute.md)的积分论证用于这对，得
$$
 \begin{aligned}
  \widehat I_{\rm near}
    \ \ge\ &(1-2\delta)Z_{\rm near}\\
      &-\sum_{(P,Q)}
             G(o_P,o_Q)\big[Q(k_E) R_P+Q(h_P) S_Q\big],\\
  R_P&=\Lambda(h_P,h_{U\setminus P})+\Lambda(h_U,k_U),\\
  S_Q&=\Lambda(k_E,k_{V\setminus E})+\Lambda(h_V,k_V).
 \end{aligned}                                                     \tag{10}
$$
总和只取有保留站的对。具体地，正项两端的强度梯度因子仍都随 $a,b$ 非增，可用乘积概率的正关联。第一端在 $P$ 外改取满强度，在 $k$ 上也取满，积分下盖为 $Q(h_U+k_U)-Q(h_{U\setminus P}+k_U)\ge Q(h_P)-R_P$。第二端同理用 $E$。内盒负项只保留 $a h_P,b k_E$ 后上盖。**这里用整个被选并集 $E$ 的荷一次**，若对子胞逐一求和，下一项小量可能多出依赖 $W$ 的常数。

两份混色项按[交互压强 (7)、(11) 后的求和](interaction.md)总共至多为 $C_{M,B,J}(\epsilon+o(1))\mathcal E$，没有 $W$ 因子。第一份同色损失先用 $Q(k_E)\le Q(k_Q)$。如弱源稿，固定网格平移以前的 $P,Q$ 编号，用一枚固定放大盒 $U^*$ 包住一切可能的 $U,V$。它可取在任何有效位移的 $B Q$ 内，边长为 $s$ 的固定二幂倍。故只要该编号有机会出现，
$$
              g_s Q(h_{U^*})\le\epsilon,\qquad
                              g_s Q(k_{U^*})=o(1).
$$
由[随机切口 (1)][cut]，$\Lambda(h_P,h_{U\setminus P})$ 在所用项中的总期望可按每对 $o_{\epsilon\downarrow0,\,L\to\infty}(1)Q(h_{U^*})$ 上盖。此处用全体位移下 $\Lambda(h_P,h_{U^*\setminus P})$ 作上盖，无需给定是否有保留子胞。小量可先取 $L\to\infty$ 的上极限后令 $\epsilon\downarrow0$，与 $W$ 无关，由 $\theta\to0$ 时的随机切口估计对角反证即可。第二份同色项对 $k$ 可用同样方法。$E$ 是宽 $s/W$ 的整胞并，所以任意宽 $a$ 盒同时碰 $E$ 与其补的概率至多 $C_W a/s$，即使用到其它网格层的信息来选取这些整胞，切开仍要求细网格面穿过该盒。这里允许常数依赖 $W$，因为 $g_s Q(k_{U^*})$ 在固定全部参数之后随 $e(h,k)$ 趋零。用固定倍放大后得到
$$
    E_{\rm 网格}\widehat I_{\rm near}
       \ge (1-2\delta)E_{\rm 网格} Z_{\rm near}
                     -[o_\epsilon(1)+o(1)]\mathcal E .              \tag{11}
$$
具体地，在选定 $J,M,B$ 后，可将 $o_\epsilon(1)$ 取到任意小，余下的 $o(1)$ 在 $W$ 固定后才要求趋零。

## 合并和极值

先选 $\delta,p$，再选缓冲需要的 $J,M$ 及上述 $B$，将 $\epsilon$ 取充分小，最后把 $W$ 取充分大以满足 (6)–(9)，特别是 (7)。由[交互压强 (1)](interaction.md)，$\mathcal E\lesssim I$，常数无关这些后选参数。因此 (6)–(11) 给 (5)。

每个远项搬移后，按[磁荷极值][closure]及[单点磁化 (1)](magnetization.md)，至多为原项的 $(A_n+o(1))(B_n+o(1))$ 倍。确实使用的 $o_D$ 与 $h_{(3C)^c}$ 支撑相隔至少固定倍 $r$，而 $r\ge c_B L$。零外份时两边同为零。每个近项的比值由 $(A_n+o(1))^2(l_n+o(1))$ 上盖，因为参考站间距一致趋于无穷。$A_n^2 l_n\le A_n B_n$。于是 (5) 给 (1) 所需的上盖，先对固定误差取 $L\to\infty,\ e(h,k)\to0$，最后送 $\rho\downarrow0$。

**边界**　与[双侧全弱 (5)](dilute.md)相比，(1) 的两个常数分别读取全部剂量的极值，且 (2) 可以接回全律。即使 (1) 的上确界由单个远距 $k$ 模板逼近，证明上盖仍须处理在任意多层交叠穿插的表。这里只求出了精确常数的表达式，未证明它不大于一。

[cut]: ../../20261211-ising-c4-09/cosine/seam.md
[rel]: ../../20261211-ising-c4-09/cosine/relative.md
[closure]: ../../20261211-ising-c4-09/cosine/closure.md
[selection]: ../../20261211-ising-c4-09/cosine/selection.md
[ann]: ../../20261211-ising-c4-09/annulus.md
