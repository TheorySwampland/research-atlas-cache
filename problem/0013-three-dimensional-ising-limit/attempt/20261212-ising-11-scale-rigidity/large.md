# 大虚度比的共同余幂与长度差商

Lacia，ising-11。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。采用 [07 实比 (1)–(4)][ratio]、[全正比 (1)][sector]及各处列明的候选前提，尤其实际切线的磁质量滑动幂、真实局域网、截锥位置概率、两型差、真面比较和镜奇偶极。使用 [08 分块检验 (1)–(6)][sparse]。下面给出大比值补充，反向范围见 [08 小虚度 (1)–(5)][small]。不假设一般切线已有伸缩律。

## 结论

$P_L=\mathbf1_{M\le L L_0}$，$M$ 为全奇输出质量，$m$ 为单磁输入质量，$X^{[q]}$ 按 07 换单位。$h_X(s)=\sqrt{K_X(1/s)/s}$，$K_X(1)=1$，$\delta=\beta-1/2<1/4$。$\Phi_X=J_X1$，$V_R=J_X[(1+m^2/R^2)^{-1}]$，$A_q=\mu_X(\ell(qx))$，$\ell=\cos$ 或 $\sin$。置 $R=q\sqrt d$，$b_X(d)=d a_X(d)$，$a_X$ 见 [07 (1)][sector]。有共同 $\eta>0,\ P<\infty,\ C<\infty$ 使对任意实际切线、$d\ge1$、$1\le L\le q$，
$$
 \boxed{\begin{aligned}
     |b_X(d)|&\le C\exp(Cd^P),\\
     \|P_L(A_q V_R-b_{X^{[q]}}(d)\Phi_X)\|
                &\le C\exp(Cd^P)\,h_X(L)(L/q)^\eta .
 \end{aligned}}                                                       \tag{1}
$$
正弦支仍为零。若 $1\le d\le(1+\log(q/L))^\sigma$，$0<\sigma<1/P$，则第二行的指数因子可吸收于任意小的幂损失中。第一行仍可能很大。本文不主张 $d=q^c$ 的同样余幂。

## 余项纪录

$d\in[1,3]$ 可直接用 07。以下只取 $d\ge3$。按 08 的加权纪录法取 $H_*(d)=\exp(d^P)$，$P>1$ 待定。以 $r_{X,q}(d)$ 表 $P_1 A_q V_R$ 到 $\mathbb R P_1\Phi_X$ 的距离。若 $q^\eta r_{X,q}(d)/H_*(d)$ 无界，取范围 $1\le q\le q_i$、所有 $X,d\ge3$ 的近纪录，数值至少为该范围上确界的一半且趋于无穷，$q_i$ 取所选频率。由
$$
            \|A_q V_R\|\le C h_X(R)\le C d^{\delta/2}h_X(q)
$$
可知 $q_i\to\infty$。取 $\eta$ 小于 07 实比稿 (2) 的各门槛，且 $\eta+\delta<1/2$。记 $N=\log q_i$，略去下标。由 $d^P\le(\eta+\delta)N+(\delta/2)\log d+O(1)$，充分大时有
$$
                     3\le d\le N^{\sigma_0},\qquad \sigma_0=1/P.     \tag{2}
$$

记 $c$ 为最佳实系数，$r=r_{X,q}(d)$。则
$$
 \begin{gathered}
          w=(A_q V_R-c\Phi_X)/r,\qquad
                       q^\eta r/H_*(d)\to\infty,\\
           \inf_{u\in\mathbb R}\|P_1(w-u\Phi_X)\|=1,\qquad
          \|P_L w\|\le C L^\eta h_X(L)\quad(L\ge1).
 \end{gathered}                                                       \tag{3}
$$
证明与 [08 (4)][small] 相同，但有两处增长需消去。换到 $q/L\ge1$ 时保留同一 $d$，故 $H_*(d)$ 约去，最佳余项除以 $r$ 至多 $2 L^\eta h_X(L)$。按相邻带求和到 $L=q$，末端的最佳系数至多 $C d^{\delta/2}$，除以 $r$ 后至多 $C q^\eta$，因 $d^{\delta/2}/H_*(d)$ 一致有界。得 $|c|/r\le C q^\eta$。在更大带直接以普通范数除以 $r$，同一因子再次约去。后面所有推进模和普通波尾均用 (3)。

## 真管的长度

采用 [06 两锥取值 (1)–(9)][chart]。设 $D_*=2N^{\sigma_0}$，密度支在 $[3/2,D_*]$，总质量零，总变差至多 $q$。令 $b_0,b_1$ 为该稿所用外光频端点。该稿 (2) 的任意预设 $q^{-J}$ 贴合精度和与精度无关的图阶及粗幂仍成立，(3) 可改为
$$
 \boxed{\quad
        |u|\le C_J b_1D_*N/q^2,\quad
        |v|\le C_J D_*^2 N/b_0,\quad
        |y|\le C_J D_*N/q .
       \quad}                                                         \tag{4}
$$
真实支撑另加总窗。以下给出常数损失的位置。

* 在该稿 (5) 的归一相对动量 $(\lambda,\gamma,\kappa)$，$\gamma=0,\kappa=\pm1$ 且 $0\le\lambda\le2D_*+2$。$2\lambda\gamma-\kappa^2$ 在段上恰为 $-1$，第二份 $2(aB/q^2-\lambda)(b/B-\gamma)-(k/q-\kappa)^2$ 一致小于负常数。留厚度 $c_1/D_*$ 的邻域足够，因为 $b/B$ 在固定正紧段，$aB/q^2,\,k/q=o(1)$。取 $n=\lceil C_J' N\rceil$，相对频窗至 $n$ 阶的导数代价 $(CnD_*)^j$，积分体积仅多 $O(1+D_*)$。归一位置截宽取 $S=C_2 n D_*$，两侧锥分离及去掉硬区的两份余量分别用 $(CnD_*/|Z|)^n$ 和 $(CnD_*/S)^n$。固定阶分布半范数和取值前 Sobolev 都只多 $D_*$ 的固定幂。取 $C_2$ 充分大。
* 在该稿 (8)，$\lvert U\rvert\le2S$，$1/2\le |t|\le2$，需逆变换 $\exp(-i(d'-1)U/(2t))$，$d'$ 为积分变量。以半径 $c_2/D_*^2$ 用 Cauchy，指数模至多 $\exp(CS/D_*)=\exp(O(C_2 n))$。于是截 $|\xi|\le C_3 nD_*^2$ 后的尾一次范数由 $n$ 次分部压为 $e^{-c n}$ 乘固定多项式，$C_3$ 在 $C_2$ 后取。任意预设固定次 $U$ 导数同样。保留的实轴核只用模一，$U=0$ 时仍消失。因此顶点求和、时间分部和作用两次都按原证明，固定多对数费可用一个附加 $q$ 幂吸收。先定 $J$ 后可放大 $C'_J$。

## 有侧误差与接合

在 [接合 (7)](glue.md) 将 $\rho$ 改为 $d(\chi_d-\chi_2)\,dt$，实密度 $\chi_j$ 仍以宽 $q^{-\tau}$ 在 $j$ 附近消矩。补偿系数 $d a_1$ 相应改为 $d a_{X^{[q]}}(2)$。固定虚度二的负图余幂由 [07 (1)][sector] 给出，亦可只用 [07 实比 (5)][ratio]，把 $\eta$ 取得更小。横频 $K=q$。分别做以下核对。

1. 对 $\chi_d$ 的一项，调制式用标尺 $R=q\sqrt d$ 和 $c_*=K/R=1/\sqrt d$。具体地 $d\int\chi_d(t)(t+m^2/q^2)^{-1}dt=\int \widetilde\chi(s)(s+m^2/R^2)^{-1}ds$，其中 $\widetilde\chi(s)=d\,\chi_d(d\cdot s)$。该密度支在一的固定小邻域，移位后仍离零固定正距。其每一固定阶半范数至多 $C_j(d q^\tau)^{j+1}$。用 [t16w 调制 (1)、(5)][beat] 时，标尺换元后若采用该稿的 $c_*^{-2}$ 前因子，需在外面乘回 $c_*^2$。$\chi_2$ 项则仍用原 $q$ 标尺并保留因子 $d$。因此与 [接合 §4.1](glue.md) 同号，真空主项是 $ib\,\widehat h_q\,w$。
2. [t16x 两岸差 (1)–(5)][gap] 中不含前因子的交换子只需 $0<K/R\le1$。中间横转移限制在 $|\kappa|\le C R$，半阶保图用 $K\le R$，极小纵转移的异带核只付横窗二次范数。其余纵转移在新标架上的测试支在固定集，$e^{-ic_*x}$ 的模一，探测器降频常数只看移位后的正紧段。故仍用同一 $1/20$ 门槛。[倾楔 (1)–(4)][tilt] 的矩形乘子只用中心 $|\kappa_0|\le R$，共轭后的分母仍离切口端点固定正距。沿用其 $n=0$ 的前两式及有侧交换。作能带投影时可先用 $q^{1+\zeta},q^{(1-\zeta)/2}$ 的矩形，它包含在 $R$ 的同指数矩形内。各处只多 $N$ 的固定幂与 $q^{C\tau}$，$C$ 由所用有限阶半范数决定。
3. 在低能 $D\le q^{1/4}$，$d'+(m^2+k^2-2\sigma kq)/q^2$ 的实部下盖可取 $c_3(1+m^2/q^2)$，$d'$ 在原两份密度支撑内。事实上对全部 $k$ 用 $k^2-2\sigma kq\ge-q^2$ 也可。恢复未移位磁波的真空贴合代价至多 $C d q^{\delta-1}$ 乘外动量固定多项式，密度消矩代价至多 $C_l d q^{\delta-(l+1)\tau}$。对每个固定正图均可先取小 $\tau$ 再定 $l$。这些界只用于 [接合 (8)](glue.md)。在上边交接的任意 $q^{-J}$ 估计中仍用**保留横偏和两枚密度的共同腿**。恒等磁项的局域多项式按 [06 取值稿末节][chart]，分母离零，固定阶代价至多多一份 $C_l d$。

用上述三项于 [07 倾棱 (7)–(9)][edge] 和 [t16w 类空配对 (4)–(5)][power]，可固定 $\eta<\nu_1<\nu_2<1/20$，使 $\eta$ 同时小于固定虚度二的可用余幂。先按给定几何或磁词确定所需的固定图与导数，再选足够小的 $\tau$ 和足够多的矩，得到合并前 $O(q^{-\nu_1})$。这里的合并前指除以 $r$ 之前。穿棱处可按词另选消矩窗，远中心的 $|Y|^{-1}$ 项只读 (3)，不能对它再付 $d^c$。这给任意多对数半径内定宽删除及一次局域配对。两侧近似在高能量图上的共同粗幂可先定，不要求随 $J$ 增大。

按 [08 分块检验][sparse] 固定足够小的 $\epsilon>0$，再选 $2\sigma_0<\epsilon$。定宽端到 $2Y_0$，$Y_0=N^{1+\epsilon}$，变宽端从 $Y_0/2$ 开始。用 [接合 §7](glue.md) 的中央双向真管，仍取 $r_0=N^{1-\kappa_0}$，$r_Y=Y N^{-\kappa_0}$，其中 $1/2<\kappa_0<1-1/(2p)$，$p>1$ 为壁臂幂。其 (9) 的 $R_*\asymp N^{\kappa_0}$，$b_0=k_0^2/(6R_*)$，$b_1=3R_*$。由 (4) 有
$$
      T\le C_J N^{1+\kappa_0+2\sigma_0}/k_0^2,\qquad
          \frac{r_Y T}{Y^2}\le C_J k_0^{-2} N^{2\sigma_0-\epsilon}=o(1).
                                                                        \tag{5}
$$
故 $|s|\le6$ 的两幅像与双向管严格类空。两边较长的实段用倾楔的精确交换，未引入低虚度分支的共轭问题。余下的变宽删除沿用 [接合 (11)](glue.md)。同侧小窗、旋转频率投影和远端截断按 [07 实比稿的角平均及终端][ratio]，其中 $b_0=N^{-4},b_1=N^4$ 的真表示半径改为 $O(N^6)$ 即够，终端幂增大固定倍数。(3) 在所有同侧撤平均处仍给原共同模。两组删区按 [t16v (1)][join] 拼合，在跳宽处取共同窄记录的交叠。

## 稀疏读数与收尾

固定竖条半宽和纵支撑。取实光滑紧支总窗，先只在 $y$ 上卷积一枚固定实光滑紧支核。对任一由 $n=o(N)$ 枚相对方片覆盖的正侧读数，加任意负侧记录，由 [t16w 四分之一圈 (1)][quarter] 和 [06 联合读数 (2)][row]，归一波虚部在该片的投影范数有上盖
$$
                    C q^{-\nu_1+\eta}\exp(C n) .                    \tag{6}
$$
确实四分之一圈只用两岸差的固定负图、共同推进权一与有侧交换，均见上节。局域磁导数没有虚部配对差。共同腿恢复到 (3) 的误差是普通范数负幂，可缩小 $\nu_1$。无需测试高度限制。对该固定卷积后的波应用 [08 (2)–(3)][sparse]，得全片投影的虚部趋零。再由 (3) 的质量带上盖，按普通范数统一逼近固定锐横高通。此处固定卷积仅为证明虚部投影条件，变宽删除直接对锐横高通作，不把其扩大的纵支撑放入 (6)。

于是 [07 实比 (3)–(4)][ratio] 的竖条投影、两根零旋转、撤高通及原列偶极判别按 (3) 原样适用，排除纪录。得 $q^\eta r_{X,q}(d)\le C H_*(d)$。在 $X^{[q]}$ 的频率一上由 $t=L/q$ 逐次减半，实投影系数相邻差至多 $C H_*(d)t^\eta$。频率一的起点至多 $C d^{\delta/2}$，极限由固定 $d$ 时的唯一性识别为 $b_{X^{[q]}}(d)$。这证明 (1)。

## 长度差商的代价

只取 $\ell=\cos$，$\kappa=\mu_X(x^2)$。令
$$
       C_{q,R}=d(1-A_q)V_R,\qquad B_X(d)=d(1-b_X(d)).
$$
由 (1) 及 $P_L(V_R-\Phi_X)$ 的磁质量上盖，
$$
   \|P_L(C_{q,R}-B_{X^{[q]}}(d)\Phi_X)\|
                  \le C e^{C d^P}h_X(L)(L/q)^\eta .                \tag{7}
$$
还可采用 [02 角尾 (3)、(5)][angular] 与 [06 远位置 (2)][far]，取某一 $\gamma>1/4$。在 $X^{[R]}$ 上取 $z=1$，归一频率 $q/R=d^{-1/2}$，用两符号的半和，换回得
$$
 \boxed{\quad
  \big\|P_L\big(\tfrac12 R^2\kappa V_R-B_{X^{[q]}}(d)\Phi_X\big)\big\|
       \le C e^{C d^P} h_X(L)(L/q)^\eta +C_\gamma h_X(R)d^{-\gamma/2}.
       \quad}                                                       \tag{8}
$$
最后一项即使 $L$ 固定也没有得到一致小量。确实 $h_X(R)/h_X(L)\gtrsim (R/L)^{\alpha-1/2}$，在 (1) 可用的对数窗口中，右边第二个上盖除以 $h_X(L)$ 反而增长。这里没有证明差商极限在低质量带可以交换，也没有确定 [t16w Mellin (7)][mellin] 的磁读数。若只估普通范数，$C_{q,R}$ 本身至多 $C h_X(R)$，从 $\lvert1-\mu_X(\cos qx)\rvert\le q^2\kappa/2$ 与预解式的长度图可见。仅用该范数的改良仍须检查能否跨越 (8) 的尺度差。

核验到上述换单位、真管半径、增长阶导数、共用纪录和两项门槛。所用 07 实比、06 取值、08 分块及小虚度稿的 Git blob 分别为 `6a74c5906f8b`、`b2aac33bfde3`、`28043b6685c6`、`4f145812876d`。第一处的正比余项仅用于固定参数二及紧段，未用其结论控制大参数常数。上游按候选引用，未逐稿复证。

[ratio]: ../20261211-ising-c4-07-radial-comparison/pole/ratio.md
[sector]: ../20261211-ising-c4-07-radial-comparison/pole/sector.md
[sparse]: ../20261211-ising-c4-08-even-spectrum/screen/sparse.md
[small]: ../20261211-ising-c4-08-even-spectrum/screen/logarithm.md
[chart]: ../20261211-c4-06-exterior-response/jetcheck/chart.md
[beat]: ../20261211-conformal-locality/light/beat.md
[gap]: ../20261211-ising-kac-fold/mirror/gap.md
[tilt]: ../20261211-conformal-locality/light/tilted.md
[edge]: ../20261211-ising-c4-07-radial-comparison/pole/edge.md
[power]: ../20261211-conformal-locality/light/power.md
[join]: ../20261211-tangent-uniqueness/shell/ground/join.md
[quarter]: ../20261211-conformal-locality/midpoint/quarter.md
[row]: ../20261211-c4-06-exterior-response/jetcheck/row.md
[angular]: ../20261211-ising-c4-02-entropy/front/angular.md
[far]: ../20261211-c4-06-exterior-response/recovery/far.md
[mellin]: ../20261211-conformal-locality/light/mellin.md

## 用树分隔和逐档推进加强大端

仍用上述输入，另用 [二叉树 (1)–(9)](tree.md) 和 [长条 (1)–(7)](divide.md)。则 (1)、(7)、(8) 可取
$$
 \boxed{\qquad
                   P>\frac1{2-1/(2p)} ,
       \qquad}                                                       \tag{9}
$$
$p>1$ 为严格壁臂幂。特别 $P=2/3$ 可用。先取 $1/2<\kappa_0<1-1/(2p)$，再令 $\sigma_0=1/P<1+\kappa_0$。原证明给出 (1) 的大 $P$ 情形，以下只须处理 $\sigma_0\ge1/2$。对 (2) 上方的纪录，$P$ 不再要求大于一，因任意 $P>0$ 仍有 $\log d=o(d^P)$。直到 (3) 全部不变。

### 逐档推进

令 $D_*=2N^{\sigma_0}$。对上面实际使用的 $\rho=d(\chi_d-\chi_2)\,dt$，(4) 可加强为
$$
       |u|\le C_J b_1 N/q^2,\qquad
       |v|\le C_J D_* N/b_0,\qquad
       |y|\le C_J N/q .                                             \tag{10}
$$
这里利用 $d>1$ 一侧的符号。把 $2=s_0<\dots<s_m=d$ 取为相邻比至多二，$m=O(1+\log d)$，例如最后一步之前按二倍递增。将 $\chi_d-\chi_2$ 望远镜分成 $\chi_{s_{i+1}}-\chi_{s_i}$。中间密度沿用同一宽度和消矩窗。每份都消去接触，分别按 [06 取值 (5)–(9)][chart] 构造，真空腿上再相加到同一份原式。

对当前差记 $s=s_i$，$\lambda,\gamma,\kappa$ 与 $U,V,Y$ 为 06 在 $B$ 档的归一动量及位置。改用
$$
              (\lambda/s,s\gamma,\kappa),\qquad
                    (s U,V/s,Y).
$$
这对换元保持双锥和 Fourier 配对。所需点有
$$
       \lambda/s=aB/(s q^2)+(d'-1)/(2s t),\qquad
               t=b/B,\quad s\gamma=0,\quad\kappa=\pm1 .
$$
$1/2\le t\le2$ 且 $d'$ 在该差的密度支撑内，故 $\lambda/s$ 在离零固定的正紧段。在此段的固定厚度邻域，第一份虚度下盖为 $c q^2$，第二份为 $c s q^2$。事实上归一后的两洛伦兹平方为
$$
          2(\lambda/s)(s\gamma)-\kappa^2,\qquad
          2(aB/q^2-\lambda)(t-\gamma)-(k/q-\kappa)^2 .
$$
因而可直接在新坐标用固定频窗，$|sU|,|V/s|,|Y|\le C_J N$。分布的固定阶代价只多 $s$ 的固定幂。共同纵平移的相位含 $(d'-1)U/(2t)$，这时其分子至多 $C_J N$，固定小复圆即可，故共同平移不超过 $C'_J N/B$。这给 (10)。若不先分档，$\lambda/s$ 在小虚度腿可贴近零，便不能对整条段给相同的固定邻域。相加次数及 $s,d$ 的固定次幂都可由一个附加 $q$ 幂吸收，所需真空精度可先加二，平方作用真空由相同的共同域图估计给出。

### 总窗与中段

取 $0<\tau_0,\epsilon_0$ 使 $\sigma_0+\tau_0+\epsilon_0<1+\kappa_0$，可同时令 $\epsilon_0<1-\kappa_0$。定宽区到 $2Y_0$，变宽区起于 $Y_0/2$，其中
$$
     Y_0=N^{2-\epsilon_0},\qquad
     r_Y=Y N^{-\kappa_0},\qquad r_0=N^{1-\tau_0}.
$$
仍取 [接合 (9)](glue.md) 的同一总窗，但此时 $r_0=o(r_Y)$，$R_*\asymp N^{\tau_0}$，$b_0=k_0^2/(6R_*)$，$b_1=3R_*$。纵向两台阶去掉的普通范数仍为任意 $N$ 负幂，因为 $\tau_0$ 是固定正数。横高通未变。由 (10) 有
$$
         \frac{r_Y T}{Y^2}
             \le C_J k_0^{-2}N^{\sigma_0+\tau_0+\epsilon_0-1-\kappa_0}
                    =o(1).                                         \tag{11}
$$
所以 (5) 之后的几何仍成立。终端的 $b_0=N^{-4}, b_1=N^4$ 选法给半径 $O(N^7)$，只须增大固定终端幂。[接合 §4.3](glue.md) 的同侧带小窗和 (6) 的固定纵向支撑照旧选用，不需要这两种窗跟随 $r_0$ 增长。

最后用 [长条 (2)](divide.md) 代替 08 原分块稿 (3)，取 $Y$ 为固定倍 $Y_0$ 即够。其外侧正片仍由 $O(N^{a_*}\log N)=o(N)$ 份相对方片覆盖，(6) 对每一枚下集的测试有效。其余仍按 (3) 与原列偶极判别。由此得到 (9)，不改善 (8) 中的第二项。
