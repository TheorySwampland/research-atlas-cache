# 两枚任意正场的交互压强等价于分盒磁荷乘积和

采用[两端缓冲 (1)–(4)](buffer.md)及其全部前提、本端[原格磁荷容量 (1)][cap]、[弱场下盖 (2)][weak]和 09 端[任意背景的混合损失 (1)][mix]等候选输入。这里的 $h,k$ 都是题定三维最近邻、精确临界、无限自由格上的非负有限支撑场，允许相交、重合、任意正硬钉。先按有限剂量证明，再取极限。本文不需要尺度律。

## 结论

沿用缓冲稿的 $P,I,Q,b,G,g_r,\Gamma$，记 $h_C=h\mathbf1_C$。以
$$
       W_h=\frac{e^{\sigma(h)}}{E_0 e^{\sigma(h)}},\qquad
                  I(h,k)=\log E_0 W_h W_k
$$
解释硬钉，有限剂量时与 $P(h+k)-P(h)-P(k)$ 相同。$\mathcal P_r$ 为边长 $r=1,2,4,\ldots$ 的嵌套半开立方网格，每个最小胞恰含一个站。写
$$
       \mathcal E(h,k)
          =\sum_{r}\sum_{C\in\mathcal P_r}
                       g_r^2 Q(h_C)Q(k_{3C}).
$$
则存在模型常数 $0<c<C_*<\infty$ 使
$$
             \boxed{\quad c\mathcal E(h,k)\le I(h,k)
                                   \le C_*\mathcal E(h,k).\quad}    \tag{1}
$$
与 $k$ 同属一个胞的 $h$ 可以非常集中。没有要求每个胞都弱。由磁荷容量式，右侧每枚单独磁荷均可换成只用原格二点和该胞各站剂量的容量。作为推论，对任一固定整数 $n\ge1$，把两表同时按 $x\mapsto nx$ 搬移、剂量保持，得到
$$
                  I(n_*h,n_*k)\asymp_n I(h,k).                    \tag{2}
$$
下文最后给出更一般的几何比较。

## 单盒的一项下盖

若 $u,v$ 均支于边长 $B r$ 的同一个盒，$B\ge1$ 固定，则
$$
            I(u,v)\ge c_B g_r^2 Q(u)Q(v).                          \tag{3}
$$
按[容量 (1)][cap]，可取 $u'\le \tanh u,\ v'\le \tanh v$，其质量各至少为 $c_0 Q(u),c_0 Q(v)$，且每个站 $z$ 上
$$
      \sum_{s=1,2,4,\dots} g_s^2
           \left(\sum_{i\in B_s(z)}(u'_i+v'_i)\right)^2\le4 .
$$
因而对 $0\le a,b\le1$，按[弱场 (2)][weak]有 $\Gamma_{a u'+b v'}(x,y)\ge c_1 G(x,y)$，包括同站。将此式乘 $u'_x v'_y$ 求和并对 $a,b$ 积分，利用 $I$ 的单调性和盒内二点的下盖即得 (3)。

## 网格与远近拆分

以下几何常数均为固定数。若将 $\mathcal E$ 中的 $C,3C$ 改成 $L_1 C,L_2 C$，$L_1,L_2\ge1$ 固定，所得和至多为 $C_{L_1,L_2}\mathcal E$。确实先按同层或更粗层的网格分拆，粗胞边长 $s$ 取 $r$ 的固定二幂倍且超过 $(L_1+L_2)r$。第一侧可分到固定多个粗胞 $E$，第二侧必全在相应 $3E$ 内。用磁荷次可加、单调性及滑动幂，反向计每个 $E$ 时，同层只重复有界次。另有 $\mathcal E(k,h)\lesssim\mathcal E(h,k)$，因为交换两侧后可上盖到 $3C,3C$。对有限支撑场，粗端由 $Q(h)Q(k)\sum_r g_r^2$ 支付，大尺度每层只需固定多个胞。

给定大整数 $M$，令 $\mathcal L_M$ 为所有边长相等、胞心距离在 $[Mr,4Mr]$ 的有序胞对 $(C,D)$，$r=r(C)=r(D)$。记
$$
 \begin{aligned}
    T_M&=\sum_{(C,D)\in\mathcal L_M} g_{Mr}^2 Q(h_C)Q(k_D),\\
    T_*&=\sum_{|x-y|\le 2M}G(x,y)\tanh h_x\tanh k_y .
 \end{aligned}
$$
有
$$
               \mathcal E\lesssim_M T_M+T_*,
       \qquad T_M+T_*\lesssim_M\mathcal E .                         \tag{4}
$$
第二式由固定倍放大。第一式中先将 $3C$ 分成同层邻胞。对各对胞同时二分，首次中心距离不小于 $M$ 倍当前胞宽时停下，此时距离至多为 $(2M+1)$ 倍当前胞宽。未分开而已至单站时也停下。每次用两边的次可加性。对固定的末对，任一更粗层至多一对指定祖先，故祖先的 $g_s^2$ 之和至多为 $C g_r^2$。末对宽为一而距离小于 $M$ 时用单站荷 $\tanh h_x,\tanh k_y$。于是由固定倍率二点比较得 (4)。

还需一种常数不随 $M$ 增长的放大。对任意预先固定的 $A\ge2$，只要 $M\ge20(A+1)$，有
$$
      \sum_{\substack{(C,D)\in\mathcal L_M\\ r\ge2}}g_{Mr}^2 Q(h_{A C})Q(k_{A D})
                     \le C_A T_M ,                                 \tag{5}
$$
其中 $C_A$ 不依赖 $M$。先按同层胞拆开。所得胞对中心间距在 $[(M-2A-2)r,(4M+2A+2)r]$。距离超过 $4Mr$ 的改用各自父胞，距离小于 $Mr$ 的改用各自孩子。改动一层后的对均在 $\mathcal L_M$，多算次数和权重比只依 $A$。下文 $\mathcal L_M$ 中 $r=1$ 的项直接按有限距离估计。

对上盖，把
$$
          I(h,k)=\int_{[0,1]^2}\Gamma_{a h+b k}
                                  (\sigma(h),\sigma(k))\,da\,db
$$
按站对分组。每对站或者距离至多 $2M$，或者其某层胞对在 $\mathcal L_M$。后一断言可从充分粗的层同时细分至首次分开得到。GHS 允许在每组只保留第一枚胞的 $a h$ 与第二枚胞的 $b k$，组内补全所有非负项。用[缓冲 (2)](buffer.md)得上盖为 $C T_M$。近站对上只保留两枚单站，所得 $I$ 为 $\log(1+G(x,y)\tanh h_x\tanh k_y)$，包含 $x=y$。这证明 (1) 的上盖。

反过来，固定 $M$ 时 $T_*$ 以及 $T_M$ 中 $r=1$ 的部分均由 $C_M I$ 支付。把两份剂量改成各自的双曲正切，只会减小 $I$。在上式的单位参数方形内，合场每站至多二。对距离至多 $4M$ 的两个端点，给定一条最短最近邻路径外的自旋，路径内的任意外场均在固定紧区间。路径的端点协方差有严格正下界，因每条键的耦合严格正，沿链的条件均值增量逐次相乘即可，单站用方差。外部条件均值的协方差由 FKG 非负。故积分给所需的 $C_M$。以下只须控制 $r\ge2$ 的远对和。

## 强胞的选择

固定 $B\ge1,\ \epsilon>0$。称 $C$ 对 $h$ 强，是指 $g_r Q(h_{B C})\ge\epsilon$。对任意 $\eta>0$ 有
$$
  \boxed{\quad
      \sum_{C\text{ 对 }h\text{ 强}} g_r Q(k_{B C})
                    \le C_{B,\epsilon,\eta} I(h,k)+\eta\mathcal E .
   \quad}                                                         \tag{6}
$$
先取任意有限张强胞表。选一个大数 $L\gg B$，把同尺度胞按整数坐标模一个足够大的固定整数分色，使同色不同胞相距至少 $10Lr$。又按 $\log_2 r$ 模 $m$ 分组，$2^m\gg L$。每个处理组取同色同余的全部入选胞。

在组内，对每一枚 $C$，从 $B C$ 中删去同组一切更细入选胞 $D$ 的 $L D$，所得部分记 $A_C$。按从粗到细的顺序将 $k_{A_C}$ 逐份加入已加场 $w$。各份两两不交，在当前步 $w$ 全部在 $L C$ 外。由 FKG、(3) 和[缓冲 (1)](buffer.md)，
$$
 \begin{aligned}
    I(h,w+k_{A_C})-I(h,w)
       &=I(h+w,k_{A_C})-I(w,k_{A_C})\\
       &\ge I(h_{B C},k_{A_C})-C_1 g_{Lr} Q(k_{A_C})\\
       &\ge (c_B\epsilon g_r-C_1g_{Lr})Q(k_{A_C}).
 \end{aligned}
$$
选 $L$ 充分大使最后括号至少为 $c_B\epsilon g_r/2$。每组望远镜求和用 $I(h,k)$ 上盖，再按组数求和。

删去的部分按次可加性至多付
$$
       \sum_C\sum_{\substack{D\text{ 同组更细}\\L D\cap B C\ne\varnothing}}
                              g_{r(C)} Q(k_{L D}).
$$
对固定 $D$，每个可能的粗层至多 $C_B$ 枚 $C$，因为 $Lr(D)\le r(C)$。把所有组一起反向求和，上式至多
$$
    C_B 2^{-\alpha m}\sum_{D\text{ 对 }h\text{ 强}}g_{r(D)} Q(k_{L D})
      \le C_{B,L}\epsilon^{-1}2^{-\alpha m}\mathcal E .
$$
此处 $D$ 只在自己所属的一组被计，无须再乘组数。末步用强条件及固定倍放大。取 $m$ 充分大得到 (6)，扩大原有限表即可。两场互换的版本同样成立，$\eta$ 可按 (4) 前的对称比较预先缩小。

## 一胞内部的混合损失

对任意非负场定义
$$
          \Lambda(u,v)=Q(u)+Q(v)-Q(u+v).
$$
有以下局部上盖。若 $u,v$ 均支在 $B C$、$C$ 边长 $r$，则
$$
   \Lambda(u,v)
      \le C_2 \sum_{\substack{1\le s\le C_B r\\s\text{ 二幂}}}
           \ \sum_{\substack{P\in\mathcal P_s\\P\cap B C\ne\varnothing}}
                 g_s Q(u_P)Q(v_{T P}) .                            \tag{7}
$$
$T,C_2$ 是固定模型常数，可先于 (4) 中的 $M$ 选定。

细节如下。任意背景 $w$ 下取
$$
   D_w(u,v)=Q(w+u)+Q(w+v)-Q(w)-Q(w+u+v).
$$
若两组支撑胞边长 $s$，中心距在 $[M_0s,4M_0s]$，$M_0$ 为充分大的固定常数，则
$$
                  0\le D_w(u,v)\le C g_s Q(u)Q(v).                \tag{8}
$$
这也是 09 [混合损失 (1)–(2)][mix]的推论。直接由该稿 (1) 将背景分为距第一胞中心不超过 $10M_0s$ 的 $w_0$ 和余下的 $w_1$。由 (2) 型缓冲上盖，$I(u,v)\lesssim g_s^2 Q(u)Q(v)$，又有 $Q(w_0)\lesssim 1/g_s$，$I(u,w_1)\lesssim g_s Q(u)$。无背景项 $D_0$ 用[分离两盒合并 (2)][join]的上盖 $C g_s^2 Q(u)Q(v)(Q(u)+Q(v))$。各源允许在同一站以不同标签出现，混合损失 (1) 的积分证明只用非负方向，不要求去掉重叠。若两组已为单站而相距至多 $4M_0$，有 $D_w(u,v)\le C \tanh u_x\tanh v_y$。剂量均至多一时用逐站 $|D^2Q[e_x,e_y]|\le2$，由[09 端接触 (1) 的有限图证明](../../20261211-ising-c4-09/polar/contact.md)先用双流根删除求导，再送远。较大时用次可加和 $D_w\le\min(Q(u),Q(v))$。

从能容纳两份源的粗层开始，先各拆成该层固定数目的胞。任何一侧拆分时，按顺序双重望远镜，子对背景为原背景及两侧已先加入的子组之和，故得到非负 $D_{w'}$ 的精确和。将两侧同时细分至首次中心距大于等于 $M_0s$ 或至单站。按 (8) 或单站上盖，每层每枚第一胞只配固定多个第二胞，都包含于其固定倍放大 $T P$。首层可取 $s$ 在 $B r,2B r$ 之间，覆盖而不必恰在同一枚粗胞内。即得 (7)。

## 弱胞中实际可见的两份磁荷

先固定 $A$ 充分大。对任意小 $\delta>0$，按[缓冲 (4)](buffer.md)依次取 $J,M,B,\epsilon$，保证 $M\ge20(A+1)$，并使 $B C$ 含 $C_2,D_2$ 和 $D$。对 $(C,D)\in\mathcal L_M,\ r\ge2$，若
$$
                       g_r Q((h+k)_{B C})\le\epsilon                 \tag{9}
$$
称为弱对。记 $H=a h+b k$，$0\le a,b\le1$。将缓冲 (4) 在 $x\in A C,\ y\in A D$ 上按 $h_x k_y$ 积分，再对 $a,b$ 积分。写
$$
 \begin{aligned}
      p(a,b)&=b_{H_{C_2}}[h_{A C}],&
      q(a,b)&=b_{H_{D_2}}[k_{A D}],\\
      L_{C,D}&=\int_{[0,1]^2}\Gamma_H(\sigma(h_{A C}),\sigma(k_{A D}))
                                                               \,da\,db .
 \end{aligned}
$$
$p,q$ 在两参数上各自非增，故 $\int p q\ge\int p\int q$。内盒减项去掉测试胞外的场及另一份场，只会增加两个梯度，其参数积分的乘积分别给 $Q(h_{A C}),Q(k_{A D})$。由于 $G(x,y)\asymp g_{Mr}^2$ 的常数与 $M$ 无关，
$$
        L_{C,D}\ge g_{Mr}^2
              \left[c_3\int p\int q-C_3\delta Q(h_{A C})Q(k_{A D})\right].
                                                                    \tag{10}
$$

对第一份积分，先以 $b=1$ 下盖，将 $b=0$ 改成 $b=1$ 的损失至多为 $\Lambda(h_{C_2},k_{C_2})$。确实 $h_{A C}\le h_{C_2}$，梯度之差非负，对 $a$ 积分即得。另一方面，令 $v=h_{C_2\setminus A C}$，有
$$
  \int_0^1 p(a,0)\,da
     \ge Q(h_{A C}+v)-Q(v)
     \ge Q(h_C+v)-Q(v)\ge c_4 Q(h_C).
$$
首步由 GHS 把胞外部分加至全剂量。末步按[相对增量 (3)][upgrade]，参考站取 $C$ 中心最近站 $o$。因 $A$ 已充分大，只须 $b_v(o)\ge1/2$。由 GKS 有 $1-b_v(o)\le Q(v)m_v(o)$，而 $m_v(o)\lesssim g_r$，$Q(v)\le\epsilon/g_r$，缩小 $\epsilon$ 即可。$c_4$ 可取固定模型常数。第二份积分同理。因此
$$
 \int p\int q\ge c_4^2 Q(h_C)Q(k_D)
       -c_4 Q(k_D)\Lambda(h_{C_2},k_{C_2})
       -c_4 Q(h_C)\Lambda(h_{D_2},k_{D_2}).                       \tag{11}
$$
若某项下盖为负，右边非正，故仍成立。

按弱对求和时，最后两项乘 $g_{Mr}^2$ 的总额至多 $C_{J,M,B,A}\epsilon\mathcal E$。例如 (9) 给 $g_{Mr}^2Q(k_D)\lesssim\epsilon g_r$。对 $C_2$ 的损失代入 (7)，固定细胞 $P$ 在每个 $r$ 只与有界多个放大胞相交，且每个 $C$ 的 $D$ 数目也有固定上盖。再用
$$
                       \sum_{r\ge s/C_B}g_r\lesssim_B g_s
$$
和固定倍放大，即得所说上盖。此步以一因子磁荷的小量支付可能由任意细尺度积累来的混色损失。

## 求和及常数次序

对全部弱对，$\sum L_{C,D}\le C_A I(h,k)$。事实上每个站对的距离与 $Mr$ 可比，至多落在固定数目层，每层至多被 $C_A$ 个测试胞对覆盖。由 (5)、(10)–(11)，弱对对 $T_M$ 的贡献至多
$$
             C_A I(h,k)+C_A\delta T_M+C_{J,M,B,A}\epsilon\mathcal E .
                                                                    \tag{12}
$$
$C_A$ 不依赖 $J,M,B,\epsilon$。其余对的 $C$ 至少对 $h,k$ 之一强，阈值为 $\epsilon/2$。用单胞 $g_r Q(h_C),g_r Q(k_D)\le C$，并注意 $D\subset B C$，按 (6) 及对称式，这些对的贡献至多
$$
                    C_{A,M,B,\epsilon,\eta} I(h,k)+\eta\mathcal E
                                                                    \tag{13}
$$
对任意 $\eta>0$ 成立，每胞的有界配对数可先计入选取 $\eta$ 的精度。

先固定 $A$，再选 $\delta$ 使 (12) 第二项至多为 $T_M/4$。选定 $J,M,B$ 后，(4) 和有限距离部分给出 $\mathcal E\le C_M(T_M+I)$。故可后取 $\epsilon,\eta$ 充分小吸收 (12)–(13) 所有 $\mathcal E$ 项中对应的 $T_M$ 部分。加上 $r=1$ 时的直接上盖即得 (1)。极限到硬钉时以有限剂量单调逼近，$I$ 用正权的直接极限，$\mathcal E$ 用正项单调收敛。这里没有假设两张表的场强有任何固定比例。

## 搬移与适用范围

设 $\Phi$ 在两份源的支撑并集上单射到原格，每对相异点的像距与原距之比在固定的 $L^{-1},L$ 之间，剂量原样搬移。则
$$
           I(\Phi_*h,\Phi_*k)\asymp_L I(h,k).                      \tag{14}
$$
按[容量稿 (1)、(4)][cap]，每个子表的磁荷前后可比。具体地，将可行站权搬移，在支撑站处球半径放大至下一档不小于 $Lr$ 的二幂，势至多变固定倍，外站移至最近支撑站再放大一档。把站权统一缩小固定倍后即重新可行。反向在像表上同理。对原胞 $C$ 有贡献时，选 $h_C$ 中任一支撑站，像点所在同层胞的固定倍放大同时含两边 $C,3C$ 的全部相应像点，放大倍数只依 $L$。不同原胞对应同一个像胞的数目至多为 $C_L$，由逆距离控制。用固定倍放大得到分盒和的比较。应用 (1) 并调换原像得 (14)，特别有 (2)。

这给出两枚正源包括完全重合的硬钉在跨格距时的常数倍比较。对全正硬钉，$I$ 是两钉值事件联合概率与两边概率乘积之比的对数。常数倍比较不决定这个数值的精确次序。特别不能对 (14) 各项直接求源导数，尚未推出[硬钉梯度序](../../20261211-ising-c4-09/polar/order.md)或 Comparator C。

[cap]: ../packing.md
[weak]: ../weak.md
[mix]: ../../20261211-ising-c4-09/cosine/conditional.md
[join]: ../../20261211-tangent-uniqueness/defect/merge.md
[upgrade]: ../../20261211-ising-c4-09/cosine/upgrade.md
