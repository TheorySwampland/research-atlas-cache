# 只按当前子窗的低剂量磁荷计费

本端 ising-09，Lacia。候选推导。接 01 端[穿源树 (3)][general]与[临界球质量排除 (1)][feedback]，沿用上游工作稿条件。该端[比值门槛 (2)][ratio]可在实际接触剂量选到一族荷与比值同时受控的叶。本稿取较低剂量 $b<1$，对整份试验中每枚子窗单独读它自身的磁荷。不需要先知道哪一枚窗会接触。两种结论中关于比值和剂量的要求不同。

## 判据

取题定实际磁切线的正倍数 $Z,W$，二点平方根 $g=g_W\asymp g_Z$ 有全尺度共同常数。对所有非负有界紧支体窗，沿用 01 端的首根倒数 $F$、虚磁荷 $J$ 与三次系数 $T$，假设
$$
 \begin{gathered}
   F_Z(u)\le F_W(u),\qquad
   J_Z(u)\le J_W(u)\quad(F_W(u)<1),\qquad
   T_Z(u)\le\gamma T_W(u),\quad 0<\gamma<1 .
 \end{gathered}
$$
同窗三次一致严格差仍是额外假设。给定 $1<\Theta<\gamma^{-1/2}$，$\Theta_0=(1+\Theta)/2$，$0<\kappa<1$，按[终端比较 (4)][stop]取
$$
 a=1+c_0\kappa,\quad b=1-c_0\kappa,\qquad
 q(u)=J_Z(au),\quad w(u)=J_W(bu),\quad P(u)=\Theta_0 J_Z(bu).
$$
取 $F_W(f)\le1$。整窗或子窗的 $q$ 只在 $F_Z(au)<1$ 时读取。$s(u)$ 为本质支撑的最大范数直径。存在常数 $c>0,B>1$，只依赖共同数据及 $\Theta$，与 $\kappa,f$ 无关，使
$$
 \boxed{\begin{gathered}
   \sup_{\substack{0<u\le f\\ F_Z(u)>1-\kappa}}
       g(s(u))J_Z(bu)\le c\\
    \Longrightarrow\qquad F_Z(af)<1,\qquad
        q(u)<\min\{\Theta w(u),B P(u)\}\quad(0<u\le f).
 \end{gathered}}                                                     \tag{1}
$$
上确界空时取零。与[穿源树末节][general]的加性权相比，这里没有把窗外源对 $u$ 上各点的导数计入。确实 $J_Z(bu)\le\int_0^1 DJ_Z(tb f)[b u]\,dt$，由正系数立得。

## 需要加性的地方

在[穿源树 (5)–(8)][general]直接取这里的 $P$。先说明能照用的步骤。

* 在 $F_Z(u)\le1-\kappa$ 上，$q(u)\le P(u)\le\Theta_0w(u)$ 由[终端比较 (4)][stop]得到。$P(u)\ge\Theta_0 b|u|\ge |u|$，在固定试验的 $u=\theta f$、$0\le\theta\le1$ 上弱星连续。这是同一首次接触所用的磁荷连续性，此处在 $b$ 剂量还留有固定试验的一致余量。若结论失效，可取非空 $h\le f$，使 $F_Z(ah)<1$，全部 $u\le h$ 有 $q(u)\le\min(\Theta w(u),B P(u))$，并且在 $h$ 有等号。
* 对每枚 $u\le h$ 仍在局部首根倒数至多 $1-\kappa$ 时停树。所有非叶上的 $g_C q_C$ 直接用 $B P(u_C)$ 及 (1) 的前提上盖到 $C B c$，叶继承父盒，根即停时直接比较。普通树的切面位置仍只按 $q$ 的均分磁荷选取。因此[穿源树 (6)–(9)][general]及其两侧组估计没有改动。
* 正系数给 $P$ 单调、超可加。对子树的最终叶 $\mathcal P$，有 $\sum_{D\in\mathcal P}P(u_D)\le P(u)$，对内核 $u_{D^-}\le u_D$ 有 $P(u_{D^-})\le P(u_D)$。这正是[固定次数放大 (7)–(9)][packet]、[高精度放大 (2)–(4)][transition]与[超额上的局部化 (5)–(7)][repulsion]用到的方向。尤其提前停下时 $q_D\le(1+4\epsilon)R P(u_D)$，故最终叶的荷和仍至多为 $(1+4\epsilon)R P(u)$。以全部组作第一次比较，照旧排除 $q(h)=\Theta w(h)$。

剩下的一步是对所有 $u\le h$ 已有 $w(u)\ge t(q(u)-R P(u))$ 时，$t>0,\ R\ge1$，证明
$$
 \begin{aligned}
   D&=\sup_{q(u)>RP(u)}g(s(u))q(u),\qquad
   U=\sup_{0<u\le h}g(s(u))(q(u)-RP(u))_+,\\
   U&\le C(D^3+1/t).
 \end{aligned}                                                       \tag{2}
$$
这里 $B,R,t$ 都可变，要求 $C B c$ 已低于固定小门槛。把若干正超额底盒重新合并时，$P$ 的超可加性方向不够。以下另取一棵固定深度的树，只为 (2) 使用。

## 有限表的吸收与一般费用

05 端[有限表 (6)][forest]给 (2) 一条短证，也直接给出下列扩展。这里仍需该稿所用的临界球质量排除。设两枚实际剂量分别为 $V y$、$W_0 y$，其中 $0\le y\le f$，$V,W_0$ 为固定有界可测正函数，$F_W(W_0 f)<1$。记 $q(y)=J_Z(V y)$、$w(y)=J_W(W_0 y)$。给定向下封闭的终端族 $\mathcal G$，包含所有充分小直径子窗，矩形限制的入族事件可测。费用 $P$ 取在全部子窗上有限非负、$P(0)=0$，在 $y=\theta f$、$0\le\theta\le1$ 的弱星拓扑连续，并满足
$$
   P(y+z)\ge P(y)+P(z)\quad (y,z\ge0,\ y+z\le f),\qquad
   F_Z(V y)<1,\quad q(y)\le\min\{P(y),\Theta_0w(y)\}
                                        \quad(y\in\mathcal G).
$$
另要求对当前固定试验的所有非空充分小质量窗，有 $F_Z(Vy)<1$、$q(y)<\Theta w(y)$ 及 $q(y)< B P(y)$。此条件只用于排除初次接触退到空窗。充分条件之一是 $P(y)\ge c_1|y|$ 且 $\|V\|_\infty< B c_1$、$\|V/W_0\|_\infty<\Theta$，由单腿正分式及固定密度下的方差上盖即可。则存在只依赖共同数据及 $\Theta$ 的 $B>1,c_2>0$，使
$$
 \boxed{\quad
     \sup_{y\notin\mathcal G}g(s(y))P(y)\le c_2
        \ \Longrightarrow\
      F_Z(Vf)<1,\quad
       q(y)<\min\{\Theta w(y),B P(y)\}\quad(0<y\le f).
 \quad}                                                            \tag{2a}
$$
先定 $B$ 后检验小质量条件。$V,W_0$ 为常数时包括 (1)，也可用于[逐层分解 (5)–(6)](ladder.md#只在给定尺度以内作正扰动)的可变剂量。首次接触的连续性如前，限制后实际源仍为相同的乘积，退薄条选取 $W$ 侧源时直接缩小 $W_0 y$ 在内核的限制。跨场三次比较读的是同一代理窗，不把两个实际剂量认作相同。上述步骤因此均保留。仅需核对 (2)。

若 $U>0$，取 $u$ 达到 $U/2$ 以上，记 $l=s(u)$。用根边长 $32l$ 的树切到固定深度 $k$，可以在终端早停。仅按 $V u$ 的均分磁荷选壁。先假定 $D$ 小于只依赖 $k$ 的门槛。所有壁费至多为 $C_kD$，由[单次合并 (6)][merge]得
$$
       U/2\le C_kD^3+g(l)\sum_A e_A,\qquad
          e_A=(q(u_A)-R P(u_A))_+ .
$$
这里 $A$ 遍历截断底盒，$u_A=u\mathbf1_A$。只用 $P(u)\ge\sum_A P(u_A)$。有 $e_A>0$ 的盒不可能早停，其长边 $r_A\le\lambda_k l$，$\lambda_k=32(2/3)^{\lfloor k/3\rfloor}$。在每一正超额盒中取一支撑点为心，半宽取 $r_A$，则同量级的盒重叠数有与 $k$ 无关的上盖，由原盒长宽比和内部不交得到。$W$ 侧取 $v_A=W_0u_A$，合窗仍在首根前，且
$$
                t e_A\le J_W(v_A),\qquad
                g(r_A)e_A\le C g(s(u_A))e_A\le C U .
$$
取包住各中心的半宽 $2l$ 的盒及 $k$ 足够大。由[有限表 (6)][forest]得
$$
                 g(l)\sum_A e_A\le C/t+C\lambda_k^\eta U
$$
且 $C,\eta>0$ 与 $k$ 无关。先固定 $k$ 使末项不超过 $U/4$，即得 (2)。若 $D$ 大于本段的固定小门槛，直接用 $U\le D\le C_kD^3$。这里完全避开重合并底盒时的加性问题。最后一节的轮换给 (2a)。

## 两份壁费

以下保留针对 (1) 的另一证明。它直接用 01 端[临界球质量排除 (1)][feedback]，不另引 05 端的有限表估计。

若 (2) 不成立，取 $U>0,\ D^3=o(U),\ tU\to\infty$ 的列。因 $U\le D$，有 $D\to0$。取一枚 $u$ 达到 $U/2$ 以上，记 $l=s(u)$。置 $\mu_v$ 为源 $v$ 的均分磁荷，即 $\mu_v(E)=\int_0^1 DJ_Z(zv)[v\mathbf1_E]\,dz$。按[随机切分 (1)–(2)][cut]，取根边长 $32l$、支撑在中心半盒内的树，切到固定深度 $k$。所有切面用同一份根测度的限制计费，这份测度为
$$
                  \nu=\mu_{au}+R\Theta_0\mu_{bu} .
$$
因 $R P(u)<q(u)$，有 $|\nu|\le2q(u)$。只须按每步平均取得合格的切面，无须对这棵树另作全树求和。由继承壁及 $r_C\asymp_k l$，在这 $k$ 代的每个节点有
$$
   X_C^{a}+R\Theta_0 X_C^{b}
      \le\int_C g(d_C(x))(r_C/d_C(x))^{a_0}\,d\nu(x)
      \le C_k g(l)q(u)\le C_k D .                                  \tag{3}
$$
这里 $d_C$ 为到盒壁的距离，$a_0$ 为[穿源树][general]的壁幂，$X_C^z$ 用 $\mu_{zu_C}$ 计算。第一步只用正系数使 $\mu_{zu_C}\le\mu_{zu}|_C$。固定 $k$ 时，充分晚有 $C_kD$ 足够小。由[穿源壁估计 (8)][general]与[单次合并 (6)][merge]分别用于 $a,b$ 两份实际源，对深度 $k$ 的底盒集合 $\mathcal A$ 得
$$
 \begin{aligned}
   0&\le g(l)\big(q(u)-\sum_{A\in\mathcal A}q(u_A)\big)
                 \le C_k D^3,\\
   0&\le Rg(l)\big(P(u)-\sum_{A\in\mathcal A}P(u_A)\big)
                 \le C_k D^3/R^2 .
 \end{aligned}                                                       \tag{4}
$$
确实单次增量按当前磁荷乘壁费平方上盖，每代的各盒荷和不超过根荷。第二行保留 $X_C^b\le C_k D/(R\Theta_0)$，并用 $R P(u)<q(u)$。这两式对任意底盒子族及其并窗仍成立，右侧保留原来的 $l,D$。因为删去底盒只会删掉含其标签的跨盒项，所有这些项非负。

## 以超额作概率

令 $e_A=(q(u_A)-R P(u_A))_+$。取 $k\to\infty$ 足够慢，使 (4) 成立且 $C_kD^3=o(U)$、$4^k=o(tU)$。由 (4) 第一行和 $P$ 的超可加性，
$$
                  \sum_A g(l)e_A\ge U/2-o(U).
$$
仅保留 $g(l)e_A\ge U/4^k$ 的底盒，仍有同一下盖。每枚保留盒有 $g(l)w(u_A)\ge tU/4^k\to\infty$。对任意若干保留盒组成的子族 $I$，令 $v_I=\sum_{A\in I}u_A$。由 (4) 第二行及 $q$ 的超可加性，
$$
        \sum_{A\in I} g(l)e_A
            \le g(l)\big(q(v_I)-R P(v_I)\big)+o(U)
            \le U\,g(l)/g(s(v_I))+o(U).                            \tag{5}
$$
余项对全部子族一致。此处不需各保留盒的 $P$ 恰好加性。

每枚保留盒取一个支撑点，平移、用 $l$ 作长度单位并以 $g(l)$ 除场，在这些点按 $e_A$ 比例放概率。若所取点在半宽 $s$ 的球内，则 $s(v_I)\le2l(s+\rho_k)$，$\rho_k\to0$ 为底盒的最大相对边长。由 (5)，球概率至多为 $C g(l)/g(l(s+\rho_k))+o(1)$。取固定开球再送极限，正是[发散集稿 (4) 后][peak]所需的极限球上盖。取概率弱极限的支撑 $E$，每个碰到 $E$ 的开集最终含整枚保留盒，故 $W$ 侧合窗 $bu$ 在该开集上的限制磁荷于新单位下发散。合窗的首根倒数至多 $b<1$。由[临界球质量排除 (1)][feedback]矛盾，得 (2)。此处用的是无需合窗总质量趋零的版本。

至此[两步轮换][repulsion]所需的一致常数齐备。先定 (2) 的常数，再定初始放大次数与 $B>2\sup_j R_j$，最后取 $c$ 足够小，令 $C B c$ 满足全部固定门槛。所得 $t_j\to\infty$ 且 $w(h)\ge t_j(q(h)-R_j P(h))$，排除剩下的 $q(h)=B P(h)$，得到 (1)。

(1) 仍允许许多局部首根倒数接近一、低剂量磁荷密度不小的嵌套窗。它不单独给出统一首根间隙。

[general]: ../../20261211-c4-01-dilation-order/terminal/general.md
[feedback]: ../../20261211-c4-01-dilation-order/terminal/feedback.md
[ratio]: ../../20261211-c4-01-dilation-order/terminal/ratio.md
[stop]: ../../20261211-c4-01-dilation-order/terminal/stopping.md
[packet]: ../../20261211-c4-01-dilation-order/terminal/packet.md
[transition]: ../../20261211-c4-01-dilation-order/terminal/transition.md
[repulsion]: ../../20261211-c4-01-dilation-order/terminal/repulsion.md
[cut]: ../../20261211-c4-01-dilation-order/terminal/cut.md
[merge]: ../../20261211-c4-01-dilation-order/terminal/logarithm.md
[peak]: ../../20261211-c4-01-dilation-order/terminal/peak.md
[forest]: ../../20261211-ising-c4-05/zero/forest.md
