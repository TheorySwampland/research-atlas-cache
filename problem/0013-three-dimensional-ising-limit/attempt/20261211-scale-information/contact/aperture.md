# 有限真格上的一次局部穿根，退步代价和新标的负向余量

Lacia，ising-max-04（t180）。接 09 [穿根比较 (1)–(3)](../../20261211-ising-c4-09/projection/gate.md)（48d20904）、[共同孔 (1)–(5)](../../20261211-ising-c4-09/projection/commonhole.md)与[新标 (2)–(3)](../../20261211-ising-c4-09/projection/probe.md)（fcb7bd89）、01 [截顶 (3)、(5)](../../20261211-c4-01-dilation-order/covariance/cap.md)（4bd22e4e）和本组[双面退步 (1)–(5)](retreat.md)。下式保留向左可取的长度。09 原穿根比较中旧标本来就受原表支配，该处不需要这项。

## 两种单位和结论

用共同孔稿的紧极小场对 $Z,W$，宏观首根最优比为一，反向首根比 $\beta_0>1$。$M(1+t)=1+\mu(t)$，$t>0$ 充分小。真最优格两表为 $w,z=w/\rho$，$F_Z(z)=F_W(w)=1,\ \rho\le1,\ \rho\to1$。保留共同的整格截断，允许取全表，写为 $u_W=u,\ u_Z=u/\rho$。同一新标用 $b_W=b,\ b_Z=b/\rho$。记
$$
 \begin{aligned}
          F_U(u_U+\theta_U(\sigma)b_U)&=1+\sigma ,\\
          \sigma_Z&=\frac{M(1+t)}{\rho}-1
                =\frac{1-\rho+\mu(t)}{\rho},\\
          p&=\theta_W(0),\qquad
          e=\theta_Z(\sigma_Z)-p,\qquad d=\theta_W(t)-p,\\
          B&=\frac{h_o^W(k_W)}{J_W(k_W)},\qquad
          l_-=\sup\{s\ge0:u-s b\ge0\}.
 \end{aligned}                                                      \tag{1}
$$
$k_U$ 指退步稿的原切面 $d_{\rm 面}$ 外、在截断内的那一份，$J=0$ 时 $B=+\infty$。$\sigma_Z$ 的定义来自 $(u+s b)/M(1+t)=(u_Z+s b_Z)/(1+\sigma_Z)$。用全窗 $w$ 作两端共同底表定义高度时，小侧原格根高度为 $\rho$，升到 $M(1+t)$ 才是需要比较的高度。

设 $w_U(\sigma)$ 为双面退步稿中的费用，含 $\sigma$、近侧磁荷下降及重叠外侧孔心磁化下降。则有共同正数 $c,C,\delta$ 使
$$
      \boxed{\begin{aligned}
          e &\ge c\min\{w_W(t),B,p+l_-,\delta\},\\
          e &\ge c'\min\{w_W(t),B,\delta\}
            &&\text{若 }p+l_-\gtrsim\min\{w_W(t),B,\delta\}.
      \end{aligned}}                                                 \tag{2}
$$
第二行的 $c'$ 读取附加前提的下盖。若 $w_Z(\sigma_Z)$ 足够小，则
$$
       e\le\theta_Z(0)-\theta_W(0)+Cw_Z(\sigma_Z),\qquad
                       0\le\theta_Z(0)-\theta_W(0)\le C\Delta_Z .
                                                                    \tag{3}
$$
其中 $\Delta_Z=q_o^Z(k_{Z,\rm 全})-q_o^Z(k_Z)$，$\Delta_Z\lesssim1/\log D$。对全部 $t$ 仍有 $e\ge0$，且 $\min(\delta,d)\asymp\min(\delta,w_W(t))$。这些由格上首根序、共同孔 (2)、(5) 及双面退步 (1) 给出。准许在稍大范围的整格试验中只把 $w_Z$ 换成由 $1-\rho+\mu(t)$ 计算的费用，因费用中三项均非减，后两项的导数在非负退步下非增，参数改固定倍只改常数。

## 只有右侧的情形

对任意 $t\to0$、充分晚的行、$D\to\infty$，若
$$
                   e=o(\min\{d,B,1\}),
$$
则必有
$$
       \boxed{\qquad
               p+l_-=O(e),\qquad
              \liminf\frac{M(1+t)P_{Z,\sigma_Z}}{P_{W,0}}
                                          \ge \beta_0 .
       \qquad}                                                      \tag{4}
$$
这里 $P_{U,\sigma}$ 是双面退步 (5) 中方向为 $b_U$ 的实际极点系数，$P_{U,\sigma}\asymp h_o^U(k_U/(1+\sigma))$，不把两侧系数改成未经校准的共同量。$p+l_-=O(e)$ 一项也随 (2) 成立。

写 $m=M(1+t)$，$Z'=Z/m$，则 $J_{Z'}(a)=mJ_Z(a/m)$。取 $e\ll s\ll\min\{d,B,1\}$，用 $a_+=u+(p+s)b$。两侧 $W,Z'$ 各越过恰一枚根，因为沿新标的邻域一致，$s>e$。由双面退步 (5)，
$$
         -J_W(a_+)\sim P_{W,0}/s,\qquad
         -J_{Z'}(a_+)\le
                   \frac{m P_{Z,\sigma_Z}}{s-e}+O(mP_{Z,\sigma_Z}).
$$
小侧丢掉的去核表磁荷为非负。大侧未除剂量时用 $s\ll B$ 使去核表的荷为小项。又有
$$
                 F_W(a_+)<1+t,\qquad
                    J_W(a_+/(1+t))=o(P_{W,0}/s).                  \tag{5}
$$
首项因 $s<d$，次项在 $d$ 小时由极点式，退步后的 $N$ 及去核表荷均不增。若 $d$ 有正下盖，用新方向稿中的 $P=V/(S+V)$ 在固定短段的导数正下盖，因为根位置仍隔开固定距离，$1-P(p+s)$ 有固定下盖，故 $J_W(a_+/(1+t))\le J_W(k_W)+C h_o^W(k_W)$。两案均得 (5)。现在可用 01 截顶 (3) 的负荷版本，宏观反向首根比分母按 $Z'$ 重标，
$$
             \beta_0 m[-J_W(a_+)]\le -J_{Z'}(a_+) .
$$
这给 (4) 的留数比。原公式若只写光滑体窗，每行先用严格非根和严格余量的有界密度逼近；对逐行公共伸缩及极限场对只传固定试验。两侧小窗所过根数都为一，没有调用其它排名的余量。

若同时 $p+l_-\gg e$，可再把 $s$ 取得小于 $p+l_-$。$a_-=u+(p-s)b$ 为非负表。$s$ 可超过 $p$；此时底表沿新标往负向走，仍然非负且由包含严格在首根前。双面退步 (5) 的极点展开在这部分也成立，因新方向稿 (2) 在原点两侧的复盘成立，$P$ 在所用小段上的导数仍有正下盖。在首根前用 01 截顶 (5) 得
$$
             \frac{m P_{Z,\sigma_Z}}{s+e}-O(mP_{Z,\sigma_Z})
                   \le J_{Z'}(a_-)\le J_W(a_-)\sim P_{W,0}/s ,
$$
与 $\beta_0>1$ 矛盾。故 (4) 第一项也成立。反面列同样给 (2)，只须使 $t$、$1-\rho$ 充分小及截断半径足够大。

在 $b$ 的确来自空格时，$l_-=0$，又取全表时 $p=0$，则 (2) 首行不提供正下盖。届时 (4) 的留数比仍为必要条件。不能将 Pick 函数的负向解析性径直解释为原正窗域中的负向许可。
