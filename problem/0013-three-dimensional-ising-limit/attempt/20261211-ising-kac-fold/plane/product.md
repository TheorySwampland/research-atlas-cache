# 两张表可以交替出现强胞

本页保留[单侧限制稿 (1)–(11)](cross.md)的全部前提、记号和候选状态，放宽其中的局部磁荷条件。$h,k$ 都是题定原格上的有限支撑非负场，可以有正硬钉。两支撑不交，合在一起不同站相距至少 $L$。倍率 $n>1$ 为固定整数，剂量比 $0<t,u\le1$。为免同名，下文把单侧稿的放大倍数 $B$ 记为 $B$，而任一具体球记为 $U$。

## 对称限制和结论

只要求
$$
       \tau(h,k)=\sup_{x,\,r\ge1}
               g_r^2 Q(h_{B_r(x)})Q(k_{B_r(x)})\longrightarrow0 .
$$
仍有
$$
   \boxed{\quad
       \limsup_{L\to\infty,\ \tau(h,k)\to0}
             \frac{I(t n_*h,u n_*k)}{I(h,k)}
                                  = A_n B_n .
      \quad}                                                       \tag{1}
$$
$A_n,B_n$ 是[单点磁化 (1)](magnetization.md)的全剂量极值。上确界可按[单侧稿](cross.md)的同一方式取硬钉或同一指定强度。因为每个球上 $g_r Q(h_{B_r})$ 有模型上盖，原来的条件蕴含本页条件，故只须证明上盖。由[单侧稿 (2)](cross.md)，两倍率 $n=2,3$ 下 (1) 左端均不超过一，仍与 Comparator C 等价。该数值上盖未证。

这里的乘积上盖是**逐球**的，并不要求跨球求和为小量。两边在不同位置和不同尺度都可以有任意接近饱和的局部荷。

## 两种标记

记 $\mathcal E$ 为[交互压强 (1)](interaction.md)中的分盒和，固定参考网格。它与 $I=I(h,k)$ 相互支付到模型常数。在[单侧稿](cross.md)的随机平移网格上，若
$$
                g_r Q(h_{B C})\ge\epsilon
$$
则称宽 $r$ 胞 $C$ 有 $h$ 标记，同样定义 $k$ 标记。因而
$$
 \sum_{C\text{ 有 }h\text{ 标记}}g_r Q(k_{F C})+
 \sum_{D\text{ 有 }k\text{ 标记}}g_r Q(h_{F D})
                     \le C_{B,F}\epsilon^{-1}\mathcal E             \tag{2}
$$
对每个固定 $F\ge1$ 成立，直接用[固定倍放大](interaction.md)。此处和下文每个子表均按真实支撑的限制取场。

每个 $k$ 站 $y$ 从细端向上，取包含它的首枚 $h$ 标记胞 $C(y)$，宽度 $r(y)$。每个 $h$ 站 $x$ 对称地取 $D(x),d(x)$。无相应标记时宽度为无穷，三倍盒为全空间。有限宽度均至少为 $c_B L$。对固定所有几何参数，以下三条在 $\tau\to0$ 时成立。

* 在一枚宽 $r$ 的 $h$ 标记胞的任意固定倍放大 $U$ 上，$g_r Q(k_U)=o(1)$。只须再扩大至含 $B C$，应用乘积限制。对 $k$ 标记亦然。
* 相距在较大宽度固定倍以内且宽度比在正紧区间的异种标记不能并存。将二者的 $B$ 倍盒包在同一球即可。
* 在一枚 $h$ 标记胞内的站 $z$，对于固定 $p>0$，
  $$
                      m_{k_{B_{pr}(z)^c}}(z)=o(g_r).               \tag{3}
  $$
  先在 $pr$ 至 $L_0r$ 之间的环带用第一条和[环带上盖 (1)][ann]，更远处至多为 $C g_{L_0r}$，再放大 $L_0$。交换两色同理。中心在固定倍放大内也一样。

## 要比较的三个和

以 $W$ 为很大的二幂。第一和 $Z_1$ 就是[单侧稿](cross.md)的 $Z_{\rm far}$。对每枚 $h$ 标记胞 $C$，把它切成宽 $r/W$ 的小胞 $T$，其中到 $C$ 之前尚未遇到 $h$ 标记的那些小胞贡献
$$
                   Q(k_T)m_{h_{(3C)^c}}(o_T).
$$
$o_T$ 是最近中心站。第二和 $Z_2$ 将两表角色调换。只计含有所需站的胞。

第三和使用同一张[相离终胞表](dilute.md)。为避开磁荷字母，用 $(P,S)$ 表一对终胞，$P$ 载 $h$、$S$ 载 $k$，边长 $s$，中心距介于 $Ms,(2M+1)s$。真正的近端部分定义为
$$
       P^\circ=\{x\in P:y\in 3D(x)\},\qquad
       S^\circ=\{y\in S:x\in 3C(y)\},
$$
其中只读 $h,k$ 对应的站。第一式对所有 $y\in S$ 一致，第二式对所有 $x\in P$ 一致。确实，宽不超过 $s$ 的标记三倍盒不可能到达另一胞，宽度更大的祖先三倍盒在网格上由整枚 $s$ 胞拼成。若 $P^\circ$ 非空，所有这些站的 $D(x)$ 都是同一枚严格祖先或无穷。$S^\circ$ 同理。

把标记搜索的起点换成 $s/W$，得到放大的 $\widehat P,\widehat S$。它们各是宽 $s/W$ 的整胞并，且
$$
          P^\circ\subset\widehat P,\qquad S^\circ\subset\widehat S .
$$
新增站必有宽度小于 $s/W$ 的相应标记。置
$$
          Z_3=\sum_{(P,S)}G(o_P,o_S) Q(h_{\widehat P})Q(k_{\widehat S}).
$$
用撇号表按同一批站号读像表诸量，三个和内只搬移站、参考点并改变强度，均不再选格和标记。

**上盖。** 像表中先按[单侧稿 (4)](cross.md)精确分成第一远部和余下的积分。第一远部至多为 $(1+C W^{-\gamma})Z'_1$。余下积分按站对 $(x,y)$ 读，已有 $x\in 3C(y)$。在 $y\notin3D(x)$ 的部分，把全量的 $h$ 外份改为与其它 $h$ 相同的系数 $a$，再去掉 $3D(x)$ 内的 $k$。GHS 使积分只增加。补全相应的外部 $y$ 后，按同一远部上盖得 $(1+C W^{-\gamma})Z'_2$。余下的站对恰是各 $P^\circ\times S^\circ$。先用 GHS 仅保留真实两子集上的场，沿强度积分后再由 $I$ 的单调性放大到 $\widehat P,\widehat S$。由[相离两胞 (2)](dilute.md)，得
$$
      I'\le (1+C W^{-\gamma})(Z'_1+Z'_2)+(1+C M^{-\gamma})Z'_3 .
                                                                    \tag{4}
$$
上盖对每个网格都成立，无须像表满足同一乘积限制。

## 两次远部的下盖不能直接相加

下面全在原表上。按[单侧稿 (4)](cross.md)沿 $k$ 先求导，再按 $C(y)$ 将 $h$ 的外份先加入。第一远部记为 $F_1$，其余项为
$$
       \sum_y\sum_{x\in 3C(y)}h_x k_y
          \int_{[0,1]^2}\Gamma_{a h+(1-a)h_{(3C(y))^c}+b k}(x,y)
                                                               \,da\,db .
                                                                    \tag{5}
$$
此处对两站求和。给定 $0<p\ll1$，再取 $W p$ 足够大。第一远部按[单侧稿 (7)–(9)](cross.md)有
$$
 E_{\rm 格} F_1\ge(1-Cp^\gamma) E_{\rm 格} Z_1
                  -[C_B\epsilon^{-1} W^{-\alpha}+o(1)]\mathcal E .
                                                                    \tag{6}
$$
只须把其中给 $m_{k_{V^c}}$ 的上盖换成 (3)。随机切口用的固定放大盒只要有机会遇到一枚 $h$ 标记，第一条即给 $k$ 侧小量。未用到其它球的限制。

为在 (5) 内取得第二远部，还需要保留所有真实近对。给一枚 $k$ 标记胞 $D$，宽 $d$，只看满足 $D(x)=D$ 的 $h$ 站。取两个很大常数 $N,H$，先固定 $N$ 再取 $H\gg N$。令
$$
 \begin{aligned}
      K_D&=\{y\in ND\cap\operatorname{supp}k:r(y)<d/H\},\\
      E_D&=K_D\cup ((ND)^c\cap\operatorname{supp}k),\\
      k_f&=k_{(3D)^c\setminus E_D},\qquad
      k_i=k_{3D\setminus E_D}.
 \end{aligned}
$$
由异种标记不能相近，$\tau$ 足够小时，对 $y\notin E_D$ 的 $k$ 站必有 $r(y)>10Nd$ 或为无穷。否则两枚标记宽比在 $[1/H,10N]$，相对距离也有界。故 $3C(y)$ 含 $ND$，其 $h$ 外份支在 $ND$ 外。相应 $(x,y)$ 均计在 (5) 中。

对这些站对，将 (5) 的背景放大为
$$
                 A_x(a)+b(k_f+k_i),\qquad
       A_x(a)=a h+(1-a)h_{(ND)^c}+k_{E_D}.
$$
GHS 给下盖。现在可先对 $b$ 积分，再在得到的磁化增量里先加入 $k_f$。其第一项为
$$
      F_2(D)=\sum_{x:\,D(x)=D} h_x\int_0^1
                        [m_{A_x(a)+k_f}(x)-m_{A_x(a)}(x)]\,da .
$$
另一项仍是对 $[0,1]^2$ 的协方差积分，背景为 $A_x(a)+k_f+b k_i$，第二个插入只取 $k_i$。记 $F_2=\sum_D F_2(D)$。原来 (5) 中 $D(x)=\infty$ 的项以及已排除的 $y\in E_D$ 项都未用于 $F_2$，照旧保留。

由此，除 $F_1,F_2$ 外，还有覆盖每个 $P^\circ\times S^\circ$ 的非负余项。在真实近对上，无论该项是原来的 (5) 还是重新排过的第二项，背景都不超过
$$
           H^*_{a,b}=a h_{P^\circ}+h_{(P^\circ)^c}
                                +b k_{S^\circ}+k_{(S^\circ)^c}.    \tag{7}
$$
核对重新排过的情形。$D(x)$ 在 $P^\circ$ 上相同，且 $P\subset D(x)$。$C(y)$ 在 $S^\circ$ 上相同，$S\subset 3D(x)$。因 $S^\circ$ 的站有相同的 $r(y)$，一枚在 $k_i$ 中则这一部分全在 $k_i$ 中。原 (5) 的情形只须 $P\subset3C(y)$。所以用 (7) 的协方差作为整个真实近对的下盖是合法的，哪怕细网格中尚有任意多不同标签的站。

## 第二远部的费用

下文的 $o(1)$ 是固定所有参数后 $L\to\infty,\tau\to0$ 的一致小量。对 $Z_2$ 的一项，取 $T\subset D$ 宽 $d/W$，$T^*=\{x\in T:D(x)=D\}$，$V=B_{pd}(o_T)$。置
$$
       v=a h_V+k_{K_D\cap V},\qquad w=A_x(a)-v,\qquad
                             z=k_{(3D)^c}.
$$
$w$ 非负且支在 $V$ 外。因为 $A_x(a)+k_f\ge v+z$，如同单侧稿的有序增量估计，
$$
    m_{A_x(a)+k_f}(x)-m_{A_x(a)}(x)
       \ge(1-Cp^\gamma)b_v(x)m_z(o_T)
                       - C b_{a h_T}(x)m_w(o_T) \quad (x\in T^*).    \tag{8}
$$
第一项把 $v$ 和 $z$ 分开，第二项先由 GHS 将 $v$ 减至 $a h_T$ 后再处理 $w$。用 (3) 的换色版、远场无源球上盖及单环磁化，
$$
      m_z(o_T)\le C g_d,\qquad
      m_w(o_T)\le o(1)g_d+C g_{Nd}+C_p g_d^2 Q(k_{K_D}).
$$
第一项含 $V$ 外任意的 $h$，第二项含 $ND$ 外的 $k$，最后一项只需 $K_D$ 在 $V$ 外的部分。

在 (8) 对 $x\in T^*$ 以 $h_x$ 求和、对 $a$ 积分。第一项中的梯度积分至少为
$$
         Q(h_T)-\Lambda(h_T,h_{V\setminus T})
                    -Q(h_{T\setminus T^*})-Q(k_{K_D}).
$$
这是把插槽以外全部场升至全剂量后取磁荷差，再以次可加性估计被减项。第二项中的梯度积分至多为 $Q(h_T)$。各项求和如下。

* $\Lambda$ 用[单侧稿 (9) 的切口](cross.md)及异种标记的第一条小量，总计 $o(1)\mathcal E$。$T\setminus T^*$ 内的站有更细的 $k$ 标记，宽小于 $d/W$。同该稿 (7)，总计 $C_B\epsilon^{-1}W^{-\alpha}\mathcal E$。
* $g_{Nd}$ 项按 $Q(h_T)$ 加权，用每枚 $D$ 的 $W^3$ 个小胞和 (2)，总计 $C_B W^3\epsilon^{-1}N^{-\alpha}\mathcal E$。
* 含 $K_D$ 的两笔以 $g_d Q(h_T)\le C$ 上盖，合计不超过 $C_p W^3\sum_D g_d Q(k_{K_D})$。对构成 $K_D$ 的每个首标记 $C$ 反向求和。宽 $r$ 固定时，上层 $d>Hr$，每层能有至多 $C_N$ 个 $D$ 满足 $ND\cap C\ne\varnothing$。按滑动幂及 (2)，得到上盖 $C_{p,W,N,B}\epsilon^{-1}H^{-\alpha}\mathcal E$。

因此
$$
  E_{\rm 格} F_2\ge (1-Cp^\gamma) E_{\rm 格} Z_2
       -\left[C_B \epsilon^{-1}(W^{-\alpha}+W^3N^{-\alpha})
                 + C_{p,W,N,B}\epsilon^{-1}H^{-\alpha}+o(1)\right]
                                                       \mathcal E . \tag{9}
$$
若 $T$ 只有粗标签而 $T^*$ 为空，上述损失中的 $Q(h_{T\setminus T^*})$ 已付掉整个主项。

## 两枚可能被切开的近胞

只取 $\widehat P,\widehat S$ 上分别有 $h,k$ 站的对，故 $P$ 无 $k$ 标记、$S$ 无 $h$ 标记。按单侧稿顺序选缓冲参数 $\delta,J,M$，再选 $B$，使下述全部固定扩大盒均可取在 $B P\cap B S$ 中。于是 $h,k$ 在这些盒的 $g_s Q$ 各至多为 $\epsilon$。将 $\epsilon$ 取小到可用缓冲稿。记 $U=P_2,V=S_2$ 为缓冲稿中的两外盒。

在 (7) 的协方差上按 $h_{P^\circ},k_{S^\circ}$ 积分。参照[单侧稿 (10)](cross.md)，取主项 $G(o_P,o_S)Q(h_{\widehat P})Q(k_{\widehat S})$ 乘 $1-2\delta$。第一端在正项中可损失
$$
     \Lambda(h_{\widehat P},h_{U\setminus\widehat P})
                   +\Lambda(h_U,k_U)+ Q(h_{\widehat P\setminus P^\circ}),
                                                                    \tag{10}
$$
再乘 $G(o_P,o_S)Q(k_{\widehat S})$。第二端对称。具体地，第一端强度积分至少为 $Q(h_U+k_U)-Q(h_{U\setminus P^\circ}+k_U)$，按次可加拆出 (10)。真正的插槽若空，最后一项能支付全部主项。负项的内盒梯度上盖只需实际插槽，随后可放大到两加帽子集。

两端最后一项的总和按单侧稿 (7) 的同一反向求和，至多为 $C_{M,B}\epsilon^{-1} W^{-\alpha}\mathcal E$。混色损失按[交互压强 (7)、(11) 后的求和](interaction.md)支付，至多 $C_{M,B,J}\epsilon\mathcal E$，没有 $W$ 因子。两端同色损失的量词需单独核对，因为 $\epsilon$ 必须先于 $W$ 固定。

以第一端为例。采用[单侧稿 (10) 后](cross.md)的固定编号和参考盒 $U^*$，同时覆盖 $U,V$ 的所有可能位置。在有机会出现的编号上，$g_s Q(h_{U^*}),g_s Q(k_{U^*})$ 各至多为 $\epsilon$。若所有有效位移中 $\widehat P$ 总是整枚 $P$，则用[随机切口 (1)][cut]，常数不依赖 $W$，损失按每个编号为 $o_{\epsilon}(1)Q(h_{U^*})$，小量先对 $L\to\infty$ 取上极限。若有一次有效位移切开了 $P$，必有一枚宽度在 $[s/W,s]$ 的 $k$ 标记胞在 $P$ 内。将 $U^*$ 再固定扩大到能覆盖这枚标记的 $B$ 倍盒。该扩大盒的 $g_s Q(k)$ 有仅依 $B,W,\epsilon$ 的严格正下界，因此在原来 $U^*$ 上 $g_s Q(h_{U^*})=o(1)$，固定 $W$ 即可。此时允许用切开概率 $C_W a/s$，相应同色损失期望为 $o(1)Q(h_{U^*})$。未选择的位置可把随机切集设为空，产生切开的必要条件仍为宽 $s/W$ 的网格面穿过所测盒。第二端完全相同。

固定倍放大后，由此给剩余的近部贡献 $F_3$ 下盖
$$
    E_{\rm 格}F_3\ge(1-2\delta) E_{\rm 格}Z_3
         -[o_\epsilon(1)+C_{M,B}\epsilon^{-1}W^{-\alpha}
                                             +o(1)]\mathcal E .     \tag{11}
$$
这里 $o_\epsilon(1)$ 只在 $\delta,J,M,B,p$ 固定后要求随 $\epsilon\downarrow0$ 趋零。原式有 $I\ge F_1+F_2+F_3$。

## 合并

先选 $\delta,p$ 小，再选 $J,M,B$ 大和 $\epsilon$ 小，随后依次取 $W,N,H$ 大。按[交互压强 (1)](interaction.md)，(6)、(9)、(11) 的误差总额可为 $I$ 的任意小倍数，主项系数均可取到任意接近一。每个远部主项的像原比至多为 $(A_n+o(1))(B_n+o(1))$，近部至多为 $(A_n+o(1))^2(l_n+o(1))$，由[单侧稿末节](cross.md)同一理由。按原站距条件，所有用到的有限标记宽度和终胞宽度都一致趋于无穷。零主项在两边均为零。因 $A_n l_n\le B_n$，用 (4) 即得 (1)。

**边界**　要去掉乘积限制，还需处理两边在同一片同一层均有固定正局部荷的情形。此时异种标记不能并存的推论失效，(8) 和 (10) 的误差不再按本稿的小量支付。即使只在本页适用范围内，最差比是否为一仍待证。

[ann]: ../../20261211-ising-c4-09/annulus.md
[cut]: ../../20261211-ising-c4-09/cosine/seam.md
