# 离开中盘一条薄领后仍能定量读出首斜率

采用[有限伸长恢复 (6)–(9)](shortcap.md)、[内探头 (3)–(5)](inner.md)、[薄条及缩小间隔](ribbon.md)、[单个切口 (1)–(3)][isolated]和[切断后恢复 (1)–(4)][restore]的候选前件。特别在固定端使用[混合区域的对偶][patch]及[给定记录后的正距传递][fibre]。下文不假定一般切线上有这种混合对偶。

设 $t_n\to\infty$ 满足[有限伸长恢复 (6)](shortcap.md)，固定端记为 $Q$，$i_*=c_1(Q)=i_Q(2)$，$k=k_\alpha$。另取小的**固定**口径 $\eta$，$m_\eta^*$ 用[角表 (BW)](arc.md)的权，允许其中的常数预先放大。存在 $C,\nu>0$，统一于充分小的 $\eta$，使
$$
 \boxed{\qquad
   \limsup_n k*[(i_*-S^{m_\eta^*})_+](t_n)\le C\eta^\nu,\qquad
   \liminf_n (k*S^{m_\eta^*})(t_n)\ge i_*-C\eta^\nu .
       \qquad}                                                       \tag{1}
$$
第一式中的 $i_*$ 可换成 $x$。也可先把 $t_n$ 平移任何固定的有界量。以下在连续场中先付去掉一条薄领的代价，最后才回到原格。

说明[固定场分界][patch]在这里的适用范围。该稿第 3 节原来取完整首斜率饱和列，只为得到局部切断的有限上盖。可在[切断第 3 节][bridge]最后一步停在每个比较盘的 $d_{N s}(3Ns,3Ns)\le F_{Ns}(3Ns)$。由[有限伸长恢复 (7)](shortcap.md)，对 $t_n+\log s$ 可在每份固定正倍率段取子列，使几乎每个 $s$ 上这一上盖有界。比较盘的半径可在严格几何余量内选择，不影响被估区域。对每个待证的局部有限性只需选有限份半径，故混合下盖仍给所需的有限值。该稿所用的固定场 Möbius 协变、扩张及局部对偶前件仍须保留。这里没有从截角取等推出原格完整首斜率取等。

## 先扫入一小段，再将薄领换到外部条件下

用物理半径 $1\le R\le2$。记 $T[a,b]=D_R+[a,b]e_x$，$D=D_R$。为简化记号，同一字母表示开片或其完整零面代数，沿内部接缝取生成。取左长 $L\ge4$，右长 $hR$，$0<h<1/4$，两臂为
$$
       \mathcal L=T[-L,0]\setminus\bar D,\qquad
       \mathcal R=T[0,hR]\setminus\bar D .
$$
取 $\delta\ll1$，$\delta\le d\le4\delta$，令
$$
        P=T[-L,0]\setminus\overline D_{R+d},\qquad
                    A=\mathcal L\setminus\bar P .
$$
$P$ 与整个 $T[0,hR]$ 的距离至少为 $d$，因在 $x<0$ 这条右伸图的最近点仍由盘给出。探头保留左臂外缘，唯独删去贴盘的薄领 $A$。量子两端的链式给
$$
 \begin{split}
        d_Q(R;L,hR)&=I_Q(P:T[0,hR])-I_Q(P:D)\\
                    &\hspace{12mm}+d_Q(A:\mathcal R\mid DP).
 \end{split}                                                        \tag{2}
$$
记 $0<t<h$，将右臂先分出 $T[0,t]\setminus\bar D$。这一段的条件量至多 $d_Q(R;L,t)\le i_* t/R$。余下设
$$
      C=T[0,hR]\setminus\overline{T[0,t]},\qquad
      B=T[-L,hR]^{\rm out}.
$$
则
$$
        d_Q(A:\mathcal R\mid DP)
               \le i_*t/R+d_Q(A:C\mid B).                          \tag{3}
$$
这里实际使用的纯性如下。取[包含增量 (4)][gain]的测试侧为 $A$，两比较区为 $P T[0,t]$ 和 $P T[0,hR]$。各自是两份正距片，$P$ 在较大圆与直边交处有严格正开角。添 $A$ 后两者恰为 $T[-L,t],T[-L,hR]$，故所需四份对偶由[固定场分界][patch]成立。取交换子给 $N(B,BC;A)$，即 (3) 的末项。薄领本身的两个零角尖口从未单独拿去取对偶。

## 两个切口隔开正中薄弧

取
$$
                \delta\ll \ell\ll w^2\ll w\ll t .
$$
在上、下两处靠 $x=-w$ 时，$A$ 是两枚同心圆之间厚 $d$ 的弯带，竖向厚度也至多 $C\delta$。各取 $|x+w|<\ell$ 处贯穿此带的截片，合称 $W$。剩余的靠两尖部分合称 $A_e$，正中长弧为 $A_m$。在每个截片上下各加一个保护片，取 $|x+w|<2\ell$，从相应圆弧的外面沿竖向离开弯带厚 $\ell$，合称 $T$。四块全在 $O=(A B C)^{\rm out}$。确实上圆弧到 $z=R$ 有 $c w^2$ 余量，下方同理。由此有下列距离，
$$
 \begin{aligned}
      {\rm dist}(T,BC)&\ge c w^2,\\
      {\rm dist}(W,BC(O\setminus\bar T))&\ge c\ell,\\
      {\rm dist}(A_m,B C A_e)&\ge c\ell .
 \end{aligned}                                                       \tag{4}
$$
第二行用保护片超过截片的左右余量。第三行中 $A_m$ 在左侧，最靠近上下外边之处仍有 $\gtrsim w^2$ 的高度差。

写 $Z_V$ 为 $V$ 内的自旋乘法记录。先读 $T$ 再读 $W$，按[恢复稿 (1)–(4)][restore]有
$$
 \begin{split}
 d_Q(A:C\mid B)
    \le{}& d_Q(A_e W T:C\mid B)+ I_Q(T:BC)\\
          &+I_Q(Z_W:BC\mid Z_T)+I_Q(Z_W:C(O\setminus\bar T)\mid Z_T)\\
          &+I_Q(A_m:B C A_e\mid Z_{WT}).
 \end{split}                                                        \tag{5}
$$
为说明顺序，先给 $A$ 侧加入 $Z_T$，链式取出第一份普通互信息上盖。再在 $W$ 处用恢复稿的 (1)，其中只读 $W$ 的一项由第二行首项支付，从读数补到完整矩阵的一项按该稿 (3) 取交换子，给第二行末项。给定两组记录后先取 $A_e$，再取 $A_m$，后者放大成最后一行。最后将记录按数据处理加回 $A_e$ 即可，未把条件区 $B$ 当成经典资料。

核实 (5) 用到的分界。在 $x=0$ 处，$A$ 或 $A_e$ 同 $B$ 并好，朝内为一侧圆、一侧平直，相切后成为一条图。添 $C$ 时仅将右端从 $hR$ 截到 $t$。在半径 $R+d$ 的圆与上、下直边处是有正开角的横截。给定 $Z_T$ 时两保护片端部横截圆弧，遇到自由分界的记录角是直角或有小偏差的锐、钝角，均小于 $\pi$。加读 $W$ 后，在 $|x+w|=\ell$ 的新转角邻域只有一种未读区，因保护片在两面都伸出。所需交换子涉及 $B A$、$B A C$ 两片以及从它们删掉 $W$ 后带记录的版本，均符合[混合对偶][patch]。末行用 $A_m$ 和 $B C A_e$ 分别连记录取对偶，同样只在保护片伸出端有三岔。第二行用 $BC$ 及 $C(O\setminus\bar T)$ 各连 $Z_T$，另一侧只读 $W$。这也给出[纤维传递 (1)–(2)][fibre]要求的分法。边界上的几何常数可以依赖当前固定的 $\delta$，传递不需要关于它的速度。

取[薄条缩距](ribbon.md)所许的小指数 $0<b<1/2$，令 $\ell=\delta^b$。于是 (5) 中首项以外的总费用至多为
$$
        C\big[(\ell/w^2)^\kappa
                      +(\delta/\ell)^\kappa+\delta^{\kappa_1}\big].
                                                                    \tag{6}
$$
第一行普通互信息用相对尺度 $w^2$，$T$ 为固定数目直径 $O(\ell)$ 的块。第二行用尺度 $\ell$、厚度 $C\delta$，第三行用单位尺度、厚度 $C\delta$ 及缩小的间隔。先在原格的任意共同钉扎下用这三条上盖，按正距传递及[纤维传递][fibre]回到 $Q$。每次只用有界的薄侧作覆盖，因此常数与 $L$ 无关。

## 贴半面的开口

在 (5) 首项中将上、下两组分开。以上组 $V$ 为例，连保护片及截片全体都在
$$
                     |x|<2w,\qquad R-C_0w^2<z<R .
$$
用 $U=\{z>R\}\subset B$ 作条件。其余 $B\setminus\bar U$ 可移至右端作上盖，若另一组先行，也移到右端。取[单个切口 (1)][isolated]的首半径 $R_0\in[t/8,t/4]$，周期 $l=32w$，深度 $e=2C_0w^2$。开口包含 $V$，$e<R_0,\ 2R_0e<l^2/16$ 在 $t$ 小时成立。所用整圆头条顶线在 $z=R$，全片落在
$$
                     [-L,t]\times[-R,R]\ \subset\ \overline{T[-L,t]} .
$$
所以 $C$、$B\setminus\bar U$ 和另一组均在此条外，并与 $U$ 对易。它们作为一份测试可沿横向接触 $U$，正是该稿允许的情形。令 $R_j=4^jR_0,l_j=2^j l$，避开该稿第 4 节的可数例外。由 $Q$ 的固定性，$c_{R_j}=i_*/R_j$，条带率差也至多 $C/R_j$。因此由该稿 (2)–(3) 及上下反射，
$$
                  d_Q(A_e W T:C\mid B)\le C w/t .                  \tag{7}
$$
此处估计的尖口全在上方或下方的一个平直半面边缘。若未先给定短扫 $t$，右端可能直接碰到开口，(7) 便不能使用。

令
$$
       w=\delta^{b/4},\qquad t=\delta^{b/8},\qquad
       \mu=\min\{b/8,b\kappa/2,(1-b)\kappa,\kappa_1\}>0.
$$
综合 (2)–(7)，在 $t<h<1/4$ 时，
$$
 \boxed{\quad
 I_Q(P:T[0,hR])-I_Q(P:D)
             \ge d_Q(R;L,hR)-C\delta^\mu .
       \quad}                                                       \tag{8}
$$
在 $R,d$ 的所列范围、任意 $L\ge4$ 上常数一致。

## 令探头和盘同时单调扩大

现在用 $N_n=e^{t_n}$ 回到原格。将 $[1,2]$ 分成 $O(1/\delta)$ 个长至多 $\delta$ 的区间 $J$，在每段内取
$$
            d(R)=\delta+2(\sup J-R).
$$
于是 $R+d(R)$ 随 $R$ 严格递减，$P_R=T[-L,0]\setminus\overline D_{R+d(R)}$ 严格增大。这样不必将探头的两条外直边往里缩。定义原格上按格胞平移和转角平均的
$$
         A_n(R,s)=\mathbf E I_n(P_R:T[0,s]),
                      \qquad 0\le s\le 2h ,
$$
全部长度已乘 $N_n$。对 $s$ 求导时 $P_R$ 不动。[内探头 (3)](inner.md)的半径导数下盖仍成立，因增大探头只多出非负项。也可沿每个参数段对每站按首次进入作链式。保留 $m^\sigma={\bf1}_{\theta\ge\sigma}$，该稿 (4)–(5) 给
$$
 \begin{split}
  \int_J
  [A_n(R,hR)-A_n(R,0)-d^{m^\sigma}(t_n+\log R;h,L/R)]_+\,dR
      &\le \sigma \int_0^{2h}\!\!\int_J
                                 \partial_R A_n(R,s)\,dR\,ds\\
      &\le C \sigma h\,\delta^{-3}.
 \end{split}                                                        \tag{9}
$$
$T[0,s]$ 在有界方框中，与 $P_R$ 距离至少 $\delta$。按[分隔壳第 4 节][bridge]或[薄条缩距](ribbon.md)的整块支配，把厚 $c\delta$ 的三维分隔壳分作 $O(\delta^{-3})$ 个块，即得最后一行。先固定 $\delta$ 使 $N_n\delta$ 足够大。无论 $L$ 多大只覆盖有界侧。

格上差的下极限至少为 (8) 左边，几乎每个 $R$ 成立。事实上首项可直接用正距下盖。被减项的两片都随 $R$ 增大，任意向右的小移位都给两片各一圈严格余量，故按[接触传递第 2 节][transfer]在单调函数的连续点有完整传递。无需控制内逼近的矩阵数。$d^{m^\sigma}\le h S^{m^\sigma}$。由 (8)–(9)、差的非负性及截断后的支配收敛，把各 $J$ 加起来得
$$
 \limsup_n\int_1^2
   [d_Q(R;L,hR)/h-S^{m^\sigma}(t_n+\log R)]_+\,dR
          \le C(\delta^\mu/h+\sigma\delta^{-4}).
$$
左边还可先在目标项用 $d_Q(1;L/2,h)$ 下盖，随后送 $L\to\infty$，最终目标即 $F_Q(h)/h$。这里仅在连续场用单调穷尽，不要求给有限臂截到无穷臂的定量速度。

## 取角权并作时间平均

由[固定端的短臂下盖 (9)](shortcap.md)证明中的估计，
$F_Q(h)/h\ge i_*-C h^{\nu_0}$，其中 $\nu_0>0$。在 $\theta\ge\sigma\ge\eta$ 时有 $m_\eta^*(\theta)\ge1-C\eta/\sigma$。因 $i_*$ 一致有界，得到
$$
 \limsup_n\int_1^2
       [i_*-S^{m_\eta^*}(t_n+\log R)]_+\,dR
   \le C\left(h^{\nu_0}+\delta^\mu/h+\sigma\delta^{-4}+\eta/\sigma\right).
                                                                    \tag{10}
$$
取 $\sigma=\sqrt\eta,\ \delta=\eta^{1/16},\ h=\delta^{\mu/2}$，满足 $t<h$。右边有统一正幂上盖。对每个固定整数 $j$，以 $t_n+j\log2$ 替代 $t_n$，极限仍是同一固定场，(10) 的常数不变。按 $k$ 在每个区间上的上确界加权求和即可；被积正部至多 $i_*$，故尾一致消失。$x$ 的结论用[条带率传递][strip]。由此得 (1)。

[isolated]: ../../20261214-fixed-point-subtraction/work/isolated.md
[restore]: ../../20261214-fixed-point-subtraction/work/restore.md
[patch]: ../../20261214-fixed-point-subtraction/work/patch.md
[fibre]: ../../20261214-fixed-point-subtraction/work/fibre.md
[gain]: ../../20261214-fixed-point-subtraction/work/gain.md
[bridge]: ../../20261214-fixed-point-subtraction/work/bridge.md
[transfer]: ../../20261214-fixed-point-subtraction/work/transfer.md
[strip]: ../../20261214-fixed-point-subtraction/work/striprate.md
