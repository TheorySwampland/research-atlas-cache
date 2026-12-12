# 任意有号图样之间的首项及一致余项

仍取原三维最近邻临界零场自由态 $\mu$。本页用[双侧完整环带](corridor.md)、[接线相对混合](../fk/mixing.md)、[偶图样混合](../fk/even.md)和[全尺度泡界](bootstrap.md)。写 $Q_s=Q_s(o)$，$q_s=G(se_1)$，$d_{s,t}=\sqrt{q_t/q_s}$，$d=d_{r,R}$。设 $R/r$ 大于通用常数。内侧非空有限集 $U\subset Q_r$、外侧非空有限集 $V\subset (Q_R^\circ)^c$，给定任意完整自旋图样 $u,v$，可以含正负两种符号。定义
$$
  L(u)=\lim_{|y-o|_\infty\to\infty}
             \frac{E_\mu[\sigma_y\mid \sigma_U=u]}{G(o,y)},\qquad
  H(v)= E_\mu[\sigma_o\mid \sigma_V=v].
$$
**结论。** 极限存在，$|L(u)|\le C/\sqrt{q_r}$，$|H(v)|\le C\sqrt{q_R}$，且存在 $\eta>0$ 使
$$
 \boxed{\quad
   \frac{\mu(\sigma_U=u,\sigma_V=v)}
        {\mu(\sigma_U=u)\mu(\sigma_V=v)}
   =1+ L(u)H(v)+O\!\left(d(r/R)^\eta\right).
 \quad}                                                             \tag{1}
$$
常数与点数、图样自身概率均无关。对任意读两区自旋的实函数 $f,g$，令 $L(f)=E[f L(\sigma_U)]$，$H(g)=E[g\sigma_o]$。逐项有
$$
 \left|\operatorname{Cov}(f,g)-L(f)H(g)\right|
      \le C d(r/R)^\eta E|f|\,E|g| .                                \tag{2}
$$
$L(f)$ 与具体选择包含其支撑的内集无关，由极限公式直接可见。外侧允许读无限个自旋，先对柱函数用 (2)，再由最近邻 Markov 性或条件期望逼近推广。偶模式已有[有限图的 $O(d^2)$ 界](../fk/even.md)，并可进一步采用[环带偶融合](../fk/fusion.md)的 $O(d^2(r/R)^\epsilon)$ 界。

证明的困难在于图样内部强制异号可能极其罕见。下面的删簇恒等式让每一个异号分母都由对应的条件概率支付，坏记录亦须保留两个分母。

## 图样收缩

先在足够大的有限自由图上取这两组自旋。各组的正号站各自接成一个自由站，负号站也各自接成一个自由站。内侧两站写 $a,c$，外侧两站写 $b,e$，前者为正，后者为负。缺少某种符号时补一个独立公平的空站。删去自环，保留重边。称总图为 $T$，二点为 $Q$，记
$$
 A=Q(a,c),\quad B=Q(b,e),\quad
 \delta_A=1-A,\quad\delta_B=1-B,\quad
 W=E_T[\sigma_a\sigma_c\sigma_b\sigma_e].
$$
在各侧内部再要求两站符号相反，就对应原图样或其全体翻号。若有空站，同时确定空站符号，乘出的公平因子在各取向中相同。写 $\xi_a=\xi_b=1,\ \xi_c=\xi_e=-1$。以两侧图样分别模掉全体翻号为条件，取向相关为
$$
       \frac{D}{1-A-B+W},\qquad
       D=\sum_{i\in\{a,c\},\,j\in\{b,e\}}\xi_i\xi_j Q(i,j).
$$
这是因为两侧的带符号取向分别是 $(\sigma_a-\sigma_c)/2$、$(\sigma_b-\sigma_e)/2$，不满足异号时自动为零。由翻号对称，原联合密度比等于模掉翻号后的密度比乘 $1+D/(1-A-B+W)$。

在 $T$ 及沿用了这些内外改动的删图中，任一跨区二点至多为 $C d$，由把两区各自再接成一个点，使用 GKS 和[接线相对混合 (2)](../fk/mixing.md)。只需接线到外层，越过外层的所有点也接入该端。因而在 $T$ 上应用同一稿的任意事件密度比估计，取两事件分别为 $\sigma_a\ne\sigma_c,\sigma_b\ne\sigma_e$，得
$$
       0\le W-AB\le C d\,\delta_A\delta_B .                          \tag{3}
$$
左边用 GKS。由[偶图样混合 (4)](../fk/even.md)，原来模掉翻号的密度比为 $1+O(d^2)$。故只须处理 $D/(\delta_A\delta_B)$。下文全部估计对有限外图自由耗尽一致。

## 两次带分母的删簇

在 $T$ 上取两份独立的无源电流，$C_x$ 为其并图中 $x$ 的完整分量，以站集表示。记
$$
        E=\{a\not\leftrightarrow c\},\qquad F=\{b\not\leftrightarrow e\},
        \qquad p=\Pr(E)=1-A^2,\quad q=\Pr(F)=1-B^2 .
$$
删去站集 $S$ 后的二点写 $Q_{-S}$，删去端点时补零。由[单站删簇式](../../20261211-critical-magnetic-path/paper/reflection.tex)，
$$
 E^{0,0}Q_{-C_c}(a,x)=Q(a,x)-A Q(c,x).
$$
互换 $a,c$ 后相减，每一项在 $E^c$ 上都为零。故
$$
       \frac{Q(a,x)-Q(c,x)}{\delta_A}
          = E^{0,0}\!\left[Q_{-C_c}(a,x)-Q_{-C_a}(c,x)\mid E\right] .\tag{4}
$$
这恰好支付了 $\delta_A$，外侧也有同一恒等式。

所有坏记录都需要双重稀有度。首先
$$
                    \Pr(EF)\le C p q .                               \tag{5}
$$
事实上 $E^c F^c$ 要求两对各自连通，故全部分量中四标均有偶数枚，此事件由换源上盖到 $W^2$。于是 $\Pr(EF)\le 1-A^2-B^2+W^2\le p q+2(W-AB)$，用 (3) 即得。

以 $\hat i$ 表示与 $i$ 同侧的另一站，外侧同理。选 $r\ll s\ll t\ll R$。对 $i\in\{a,c\}$，$j\in\{b,e\}$，有
$$
 \begin{aligned}
   \Pr(EF,\ C_{\hat i}\not\subset Q_s)&\le C p q\, d_{r,s}^2,\\
   \Pr(EF,\ C_{\hat j}\cap Q_t\ne\varnothing)&\le C p q\, d_{t,R}^2 . \tag{6}
 \end{aligned}
$$
收缩站的归属按原组站的位置判断。在首式的 $EF$ 上，$C_{\hat i}$ 不含 $i$，且 $b,e$ 中至少有一站 $z$ 不在 $C_{\hat i}$。逐个固定 $z$ 并揭出 $C_i,C_z$，重合时只揭一次。这已经决定 $E,F$ 及 $\hat i$ 是否仍在。若仍在，则余图为普通双无源电流，$\hat i$ 的分量碰 $\partial Q_s$ 的条件概率由[接线平方](../core/hit.md)至多为 $C d_{r,s}^2$，因为可以先接线再增域。两种 $z$ 求和并用 (5) 证明首式。次式对调内外。同样，只以 $E$ 为条件时，揭 $C_i$ 得内侧泄出概率至多 $C d_{r,s}^2$，外侧单条件亦然。

在 (4) 的右边分别取 $x=b,e$，相减。固定 $i$ 后，先揭 $C_{\hat i}$。若它含 $b,e$ 两站，该项为零。若它恰含一站，则 $F$ 自动发生，且该项的绝对值至多为 $C d$。如 (6) 首式取到外层 $\partial Q_R$，这一类的概率至多 $C p q d^2$，故再除以 $\delta_B$ 后误差 $O(d^3)$。若两站都留下，记 $B'=Q_{-C_{\hat i}}(b,e)$，在余图使用外侧的 (4)。注意 $\Pr(F\mid C_{\hat i})=1-(B')^2$，故
$$
 \begin{aligned}
 \frac{D}{\delta_A\delta_B}
   =\frac1{p q}\sum_{i,j}\xi_i\xi_j E^{0,0}\!\left[
       \mathbf1_{EF}\mathbf1_{\{C_{\hat i}\cap\{b,e\}=\varnothing\}}
       \frac{1+B}{1+B'}\, Q_{-(C_{\hat i}\cup C_{\hat j})}(i,j)
                          \right]+O(d^3).                           \tag{7}
 \end{aligned}
$$
在指示以外无需计算 $B'$。所留记录中的 $C_{\hat j}$ 正是余图中的完整分量。

## 两个远隔分量分别处理

在 (7) 中只留 $C=C_{\hat i}\subset Q_s$、$D'=C_{\hat j}\subset (Q_t)^c$。每份记录的二点至多 $C_1 d$，且 $(1+B)/(1+B')\le2$，故 (6) 给出的误差至多 $C_1 d(d_{r,s}^2+d_{t,R}^2)$。以下 $C,D'$ 均满足这一限制。

此时 $0\le B-B'\le C_1 d_{s,R}^2$。把整个 $Q_s$ 接线或删去，两种极值之差由 GHS 至多是钉正 $Q_s$ 后 $b,e$ 的磁化积，各至多为 $C_1 d_{s,R}$。所以 (7) 中的分式可换成一，误差 $O(d d_{s,R}^2)$。

令 $T^\infty$ 保留内侧图样的两组接线，恢复齐次无限外格。$T^0$ 只保留外侧接线，恢复内格。对 $i\notin C,\ j\notin D'$，定义
$$
       \lambda_i(C)=\lim_{|y-o|_\infty\to\infty}
           \frac{G_{T^\infty-C}(i,y)}{G(o,y)},\qquad
       H_j(D')=G_{T^0-D'}(o,j) .
$$
[双侧完整环带 (3)](corridor.md) 用于删图 $T-C-D'$ 的 $[s+1,t-1]$，给出
$$
 Q_{-(C\cup D')}(i,j)
      =\lambda_i(C)\,H_j(D')\,[1+O((s/t)^\gamma)] .                 \tag{8}
$$
若某端不可达，乘积也为零。以下用到的界与 $C,D'$ 的实际尺寸无关，
$$
                 0\le\lambda_i(C)\le C_1/\sqrt{q_r},
       \qquad 0\le H_j(D')\le C_1\sqrt{q_R}.                          \tag{9}
$$
因为可先恢复删除，再将各自原半径的整组接线。前者用[全格单盒效应 (3)](../core/hit.md)，后者用全尺度正臂界。特别地，(8) 的绝对误差至多 $C_1 d(s/t)^\gamma$。

### 分量权的相对分离

对确定的完整分量站集 $C,D'$，其联合概率除以两边际概率，等于
$$
                  \left(\frac{Z_{T-C-D'} Z_T}
                                  {Z_{T-C}Z_{T-D'}}\right)^2 .       \tag{10}
$$
确实，每个分量内部的双无源连通权完全相同，出边全零，且两个分量之间无邻边。$Z$ 采用独立公平自旋先验。令
$$
       f_C(\sigma)=\exp\!\left(-\sum_{xy:\{x,y\}\cap C\ne\varnothing}
                                      J_{xy}\sigma_x\sigma_y\right).
$$
删点等同于撤去这些键，再对孤立站取公平平均，故 $E_T f_C=Z_{T-C}/Z_T$。两分量的被撤键集不交，且两函数分别仅依赖 $Q_{s+1}$ 和 $Q_{t-1}$ 外部。由[任意事件相对混合](../fk/mixing.md)，(10) 为 $1+O(d_{s,t})$。图 $T$ 的内部与外部虽有接线，但完全接线两组再作 GKS 上盖时，其影响被相应整组接线包含。

同理，在内分量边际中，$C_{\hat i}=C$ 的概率等于其内部权乘 $(E_T f_C)^2$。把 $T$ 换为 $T^\infty$，内部权不变，$E f_C$ 的比值为 $1+O(d_{s,R})$，因为两模型在 $\partial Q_R$ 的内侧有相同的条件规格，给定任意外层符号的内区非负函数均值之比在该误差内。可先在共用的大有限盒比较，再令只含内侧接线者自由耗尽。$p=\Pr(E)$ 也有同一相对比较，由 $p=(1+A)\,2\Pr_T(\sigma_a\ne\sigma_c)$ 和同一混合界。对 $D'$ 的外分量边际和 $q=\Pr(F)$ 则可将 $T$ 换为 $T^0$，误差 $O(d_{r,t})$。这些比较只涉及正函数或正概率，无需下盖事件本身的概率。

记 $p_\infty=\Pr_{T^\infty}(E)$，$q_0=\Pr_{T^0}(F)$，并写
$$
 \begin{aligned}
    L_s&=\frac1{p_\infty}\sum_i\xi_i
       \sum_{\substack{C\subset Q_s\\ i\notin C}}
                 \Pr^{0,0}_{T^\infty}(C_{\hat i}=C)\lambda_i(C),\\
    H_t&=\frac1{q_0}\sum_j\xi_j
       \sum_{\substack{D'\subset Q_t^c\\ j\notin D'}}
                 \Pr^{0,0}_{T^0}(C_{\hat j}=D')H_j(D').
 \end{aligned}
$$
第一行只用固定有限站集的完整分量概率，它由有限图删点配分比定义。分别在 (7) 四项中使用 (8)–(10)，未带号的各项除以 $p q$ 后至多 $C_1 d$，所以
$$
  \frac{D}{\delta_A\delta_B}
      =L_s H_t+
        O\!\left(d\,[d^2+d_{r,s}^2+d_{t,R}^2+d_{s,t}+(s/t)^\gamma]\right).
                                                                         \tag{11}
$$
这里用 $s<t$ 时 $d_{s,R},d_{r,t}\le d_{s,t}$，且固定一格的半径变动只改常数。

### 还原图样系数

在只收缩内侧的 $T^\infty$ 上，给定内图样后的磁化正是
$$
                \frac{G_{T^\infty}(a,y)-G_{T^\infty}(c,y)}
                             {1-G_{T^\infty}(a,c)} .
$$
因此[单侧极限](corridor.md)先给 $L(u)$ 的存在。其绝对值由全正、全负夹逼和[单盒效应](../core/hit.md)至多 $C_1/\sqrt{q_r}$。将 (4) 先用于有限耗尽。删簇后到 $y$ 的二点一致至多 $C_1 G(o,y)/\sqrt{q_r}$，由恢复删除并接线。抛掉不完全留在 $Q_s$ 内的分量，条件概率代价至多 $C_1 d_{r,s}^2$。留下的有限项先取耗尽，再将 $y$ 送到无穷，故
$$
             |L(u)-L_s|\le C_1 d_{r,s}^2/\sqrt{q_r}.
$$
外侧在 $T^0$ 对 $x=o$ 做一次 (4)，抛掉碰 $Q_t$ 的分量，同理得到
$$
             |H(v)-H_t|\le C_1 d_{t,R}^2\sqrt{q_R}.
$$
这里 $H(v)$ 可先用原有限图给定外图样的内点均值，最后随自由耗尽取极限。也有 $|H(v)|\le C_1\sqrt{q_R}$，由正臂上界及夹逼。

取 $s,t$ 为 $r^{2/3}R^{1/3},r^{1/3}R^{2/3}$ 的整数部分，利用 $d_{x,y}\lesssim\sqrt{x/y}$，由 (11) 得
$$
              \frac{D}{\delta_A\delta_B}
                       =L(u)H(v)+O(d(r/R)^\eta),
         \qquad \eta=\min(1/6,\gamma/3)>0.
$$
由 (3) 换回分母 $1-A-B+W$ 只增加 $O(d^2)$ 误差。再乘模翻号的密度比 $1+O(d^2)$，得到 (1)。该证明在每个固定内外半径后先对有限图样取极限，最终估计中的常数与这些选择无关。
