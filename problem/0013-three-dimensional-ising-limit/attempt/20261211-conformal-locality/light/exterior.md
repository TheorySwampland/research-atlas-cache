# 四分之一圈接到整条缝外的联合投影

固定题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。使用 07 [纪录 (5)–(6)][record]的磁切线、内部规范和候选输入。以下是与 06、07、08、11、t16v、t16x 讨论后的接合。使用 11 [带接合 (1)–(11)][glue]、t16x [多对数截断 (3)][radius]、t16v [两组删区 (1)][join]、本端[有界传递 (1)](scan.md)、t16v [定宽删缝 (2)][output]及各自所列前提。四分之一圈部分只需本端[双线性型 (3)–(7)][quarter]、[固定实虚度 (4)–(5)](power.md)和 06 [相对覆盖 (2)][row]。不使用相对间隙下的三片外测试。

## 结论

$q\to\infty$，允许切线变化。用 $N=\log q$，$u=(t-x)/\sqrt2$，$v=(t+x)/\sqrt2$，对应动量为 $a,b$，横频为 $k$，$2ab=M^2+k^2$。写 $\Phi=J1$，$J$ 是磁嵌入，$m$ 是输入磁质量，$M$ 是输出内部质量。取 $\ell=\cos$ 或 $\sin$，$s>1$ 为固定虚度比，令
$$
       U_q=\frac{\mu(\ell(qx_{\rm int}))J[(1+m^2/(s q^2))^{-1}]
                               -c_q\Phi}{r_q},\qquad
       r_q\ge q^{-\eta},\qquad
       \|\mathbf1_{M\le L}U_q\|\le C(1+L)^j\quad (L\ge1).
$$
$c_q$ 为实数，$\eta>0$ 小于 $1/20$ 及 11 接合稿对等虚度余项所需的幂。若用 $J[(s+m^2/q^2)^{-1}]$，将 $c_q,r_q$ 同乘 $s$ 即可。固定 $0<d\le1$，实 $h\in C_c^\infty$ 满足 $|t|+|x|<d/4$ 于支撑。令
$$
          z_q=ib\,\widehat h(a,b,k)\,\mathbf1_{|k|>2k_0}U_q .
$$
存在固定 $K_0$，使任意固定 $k_0\ge K_0$ 均有下述结论。$K_0$ 可对 $h$ 的所有固定小平移共用，只须原来纵向支撑仍有余量。无须令 $k_0$ 随 $q$ 增大。

真面为 $L^2(\pi_q)$，$P_B$ 是给定 $B$ **外**全部资料的条件期望，$D_B=1-P_B$，$\mathcal C$ 为逐点复共轭。设
$$
       K_l=\{|x|<d,\ |y|<l\},\qquad S_d=\{|x|<d\}.
$$
存在逐项删区 $G_q\supset S_d$，在每个固定有界盒内最终与 $S_d$ 相同，满足
$$
 \boxed{\begin{aligned}
       \|P_{G_q}\operatorname{Im} z_q\|&\longrightarrow0,\\
       \lim_{l\to\infty}\limsup_{q\to\infty}
                    \|D_{G_q\setminus K_l}z_q\|&=0 .
 \end{aligned}}                                                     \tag{1}
$$
特别在完整 Hilbert 超积取任一自由超滤，$z=[z_q]$，有
$$
    \boxed{\quad
        P^{(d)}z=\mathcal C P^{(d)}z,\qquad
                     P^{(d)}=\mathrm s\!-\!\lim_{l\to\infty}[P_{K_l}] .
          \quad}                                                    \tag{2}
$$
这是 07 [竖条投影 (1)–(2)][slit]的直接应用。这里的 $P^{(d)}$ 先取超积再送 $l$ 到无穷。末节另给逐项真正整条投影的估计。两者不必在超积所有向量上相等。

## 任意有界正片的覆盖费

令 $B\subset\{x>d\}$ 可用 $n$ 枚中心在 $(x_i,y_i)$、边长 $c_0 x_i$ 的方片覆盖，$c_0>0$ 固定充分小，$L_-=\{x<-d\}$。用 $\Pi$ 表**只读** $B\cup L_-$ 的投影。对任意固定 $\eta<\nu<1/20$，
$$
 \boxed{\qquad
       \|\Pi\operatorname{Im} z_q\|
         \le C_{h,d,k_0,\nu}\,q^{-\nu+\eta}\exp(C n)+o(1).
       \qquad}                                                      \tag{3}
$$
指数内 $C$ 只需几何及上游赔率常数。$o(1)$ 与 $B$ 无关。

先用未截横频的任一固定实紧支光滑总窗 $f$ 代替高通窗，纵向支撑相同。对固定紧段 $I\Subset(1,\infty)$ 内的实光滑密度 $\chi$，把 $J[(m^2/q^2+\lambda)^{-1}]$ 对 $\chi(\lambda)d\lambda$ 积分，记作 $V_\chi$。由[相反调制 (5)](beat.md)和[固定实虚度 (4)](power.md)，取两单频半和及半差除以 $i$，有侧型的共同真空腿为
$$
      ib\widehat f\big(e_\ell V_\chi-\mu(\ell(qx_{\rm int}))V_\chi\big)
                  +O_{I,f}(q^{\beta-3/2}\|\chi\|_1),
        \qquad e_{\cos}=1,\quad e_{\sin}=0 .
$$
$e_\ell V_\chi$ 在该式可换成 $e_\ell\Phi\int\lambda^{-1}\chi(\lambda)d\lambda$，普通范数误差 $O_{I,f}(q^{-2}\|\chi\|_1)$。所有实系数的 $ib\widehat f\Phi$ 都与实外面读数配对为实。确实实局域磁导数与两片各自的有界乘法对易，先取有界内核，再以真空二次范数延拓到联合读数。特别地，减去 $c_q\Phi$ 不付 $|c_q|$ 的代价。

对这份有侧型取[四分之一圈 (4)–(6)][quarter]。推进权、余量和半圈图完全相同。两端负图差至多 $C_{I,f}q^{-\nu'}\|\chi\|_{C^b}$，其中 $\nu<\nu'<1/20$，$b$ 是固定有限阶数。可直接取 t16x [两岸差 (1)][banks]及其固定次数的转移核估计。对 $B$ 的联合读数，按 06 [相对覆盖 (2)][row]，移心后的正片与镜片、原正片与负半面逐块比较时，第 $i$ 块与另一份资料相距至少 $c x_i$。故[四分之一圈 (7)][quarter]与联合密度倒数均只付 $\exp(C n)$。在真空腿用的误差则只乘真面二次范数。因而对该 $\chi$ 的联合投影有同一个 $q^{-\nu'}\exp(C n)$ 上盖，常数多付 $\|\chi\|_{C^b}$。

在 $I$ 内部以 $s$ 为心取宽 $q^{-\lambda_0}$、积分一、消到 $D_0$ 阶正矩的窗。先取 $\lambda_0$ 足够小使 $(b+1)\lambda_0<\nu'-\nu$，再取 $D_0$ 足够大使 $(D_0+1)\lambda_0>\beta-1/2+\nu$。由[固定实虚度 (3)–(5)](power.md)中同一质量上盖，换到单个实参数的普通范数代价至多 $C q^{\beta-1/2-(D_0+1)\lambda_0}$。乘 $s$ 恢复本页分母，再除以 $r_q$ 即得固定窗版本。这里不使用 $\lambda=1$ 的端点延拓。

最后只对 $y$ 作 06 [横频窗 (2)][transverse]中的 $1-B_{k_0,\lceil N\rceil}(k)$，**不作**该文 $a,b$ 两个纵向截断，故 $d$ 不变。逆变换是实测度，支撑 $O_{k_0}(N)$，总变差至多 $C_{k_0}(1+N)$。可在原 $h$ 的各横移上用固定窗结论，平移不改余量、覆盖数或任何常数，按总变差积分。先取略大的 $\nu$ 即可吸收这项多对数。此滤波与锐截的普通范数差为 $o(1)$。在固定能量带上，$b\,db\,dk$ 及质量上盖使两个跳点附近的窄段统一可忽略，其余处乘子一致收敛，能量尾用原窗迅降。这只对已经归一的 $U_q$ 使用，最后一次误差由投影收缩性支付，不放进 $\exp(Cn)$。得 (3)。
## 删区和覆盖数

取固定充分大的 $M_0>2$，$R=N^{M_0}$。需要
$$
           \|D_{\{|(x,y)|_\infty>R\}}z_q\|=o(1).                    \tag{4}
$$
这是 t16x [多对数截断 (3) 及调制记录][radius]。具体选取可参照 11 [接合稿第 4 节][glue]所用的双向真支撑。也可先对任一不随 $q$ 变化的光滑紧支源使用该截断，再只在横向逼近本页锐高通的源。逼近的一致性在下面说明。所需半径幂只看支撑的增长次数及 t16x 半径稿的绝对阈值，各份固定窗的常数不随 $q$ 改变。可以在选定 $k_0$ 前取定 $M_0$。

取 $1/2<\kappa<1-1/(2p)$、$2p\kappa/(2p-1)<a_*<1$，$p>1$ 为严格壁臂幂。令 $A>0$ 是下文选的小常数。考虑
$$
 \begin{gathered}
   B_R=\{|(x,y)|_\infty>R\},\qquad
   W_q=\bigcup_{Y=2^j A N,\ j\ge0,\ Y\le R}
       \{Y\le |y|<\min(2Y,R),\quad |x|<Y N^{-a_*}\},\\
   G_q=S_d\cup W_q\cup B_R .
 \end{gathered}
$$
只读 $G_q$ 外的记录是 (3) 中一份联合读数，取 $B$ 为 $G_q^c$ 的正半。所需覆盖数可取
$$
       \boxed{\quad
           n\le C_0\left( A N/d+(1+N^{a_*})\log N\right).
               \quad}                                               \tag{5}
$$
在 $|y|<AN$ 按 $x\asymp 2^j d$ 分档，每档至多 $C(1+AN/(2^j d))$ 枚。其余每个 $Y$ 段，从 $x=Y N^{-a_*}$ 开始二幂分档，每档花 $C(1+Y/x)$。每个 $Y$ 的和至多 $C(N^{a_*}+\log R)$，共有 $O_{A,M_0}(\log N)$ 段，$\log R=O(\log N)$ 可以吸收。$C_0$ 在第一项上可独立于 $A$ 选取，在第二项上只须对每个固定 $A$ 取充分大的 $q$。开边界由内片穷尽或略放宽覆盖常数解决。

先在 (3) 固定 $\nu$，取 $C C_0 A/d<(\nu-\eta)/2$，再用 11 [带接合][glue]从 $(A/2)N$ 取范围到 $N^{M_0+2}$，确定 $K_0$。因为 $N^{a_*}\log N=o(N)$，(3)–(5) 给 (1) 首行。特别没有在 $Y<AN$ 处要求 11 的真管与 $x=0$ 交换。

## 两个端点都留搭接

对定宽部分，取 $l>d$，按本端[有界传递 (1)](scan.md)、t16v [固定输出 (2)][output]和 07 [反推 (2)][reverse]，
$$
    \lim_{l\to\infty}\limsup_{q\to\infty}
     \|D_{\{|x|<d,\ l<|y|<2AN\}} z_q\|=0 .                         \tag{6}
$$
若不成立，可取 $l_i\to\infty$、$q_i\to\infty$ 的反例列，与允许任意慢远端的结论矛盾。这里先对任意固定紧支光滑源应用这几稿，随后才作锐高通。具体用与 (3) 同一横频乘子族，先把其阶数固定为 $m_1$，保持紧支实光滑。对每个 $m_1$ 应用输入，最后送 $m_1$ 到无穷。由 $b\,db\,dk$、$U_q$ 共同质量上盖及 $\widehat h$ 的迅降，任一固定能量图的普通向量差在此极限对 $q$ 一致趋零。所有最终投影是压缩。因而这步不需要增长支撑时 (6) 的速率。式 (4) 用相同逼近时也如此。

对 $AN<|y|<R$ 由 11 [带接合 (2)、(11)][glue]，$D_{W_q}$ 的损失趋零。可在 $R<|y|<2R$ 加入半宽 $2w_{\max}$ 的延长段，$w_{\max}=2RN^{-a_*}$，只改该稿所允许的固定覆盖倍数。用 t16v [两组删区 (1) 的跳宽段][join]，将 (6) 中的段截到 $AN$ 为止，变宽段向内延伸，在 $AN/2<|y|<AN$ 只补入 $|x|<d$ 的同宽重叠。为此预先以 $A/2$ 作 11 稿的起点，从第二层起用足全宽。两者各自独有的部分距离至少 $AN/2$。这给 $G_q\setminus(K_l\cup B_R)$ 连同延长段的损失在 (6) 的两次极限下为零。最后按[同稿的端角论证][join]与 $B_R$ 合并。用到的是 $\sum_{i\ge1}i^{-2\alpha}<\infty$，$\alpha>1/2$ 为严格体幂。得 (1) 次行。式 (2) 随之成立。

## 逐项整条的另一种读法

还有
$$
                     \|P_{S_d}\operatorname{Im}z_q\|\to0 .           \tag{7}
$$
可把 07 [竖条投影][slit]先用于 $G_q$ 再用于 $S_d$，因 $S_d\subset G_q$。这里给出一个不需要定宽段 (6) 的直接证明，说明两次预测的顺序为何在这一处可以更换。

令 $H_q=W_q\cup B_R$。由上一节的变宽段、延长段和外端合并，$\|D_{H_q} z_q\|\to0$。在给定 $G_q$ 外记录后，$S_d\setminus H_q$ 只在 $|y|\le AN$，而 $H_q\setminus S_d$ 也可从 $|y|=AN$ 开始。故仍按上一节以 11 稿向内多取半档以上，在 $AN/2<|y|<AN$ 补入 $|x|<d$。这样得到 $H$，不改 $G_q$，亦不依赖 (6)。

此时两独有部分相距至少 $AN/2$。按 t16v [两组比较的逐块密度][join]，在给定 $G_q$ 外以后依次揭露 $S_d\setminus H$ 的 $O_d(AN)$ 枚单位块。对任一份 $H\setminus S_d$ 报告，每一步相对于不读该报告的条件密度比 $h_i$ 有
$$
    E[h_i\mid\text{前缀}]=1,\qquad
     |\log h_i|\le C(AN)^{-\alpha}.
$$
故合密度 $h_*$ 满足
$$
     E[(h_*-1)^2]\le \exp(C_d(AN)^{1-2\alpha})-1=o(1).
$$
这里每次条件二阶矩只多 $O((AN)^{-2\alpha})$，最后一次减一。再对另一份报告积分，给出条件去常数相关算子的 Hilbert–Schmidt 上盖 $o(1)$。先对原格任意其它钉扎使用，按同稿的真面传递取投影夹角。于是
$$
     \|P_{S_d}P_H-P_{G_q}\|=o(1).
$$
以 $\|D_H z_q\|=o(1)$ 和 (1) 首行即得 (7)。这个短证给逐项整条的实性；若要使投影后向量有两个零旋转方向的连续模，(2) 的**先取超积**版本仍然有用。

**边界。** 已用实源、实系数及正弦支的实组合，(1) 只估计联合读数上的虚部。这里未从虚部消失推出范数消失，下一步还须识别两种零旋转下的正则部分。即使解决强预紧，也未确定沿磁列的系数，更没有证明[线段缺陷判据](selection.md)。

[record]: ../../20261211-ising-c4-07-radial-comparison/pole/record.md
[glue]: ../../20261212-ising-11-scale-rigidity/glue.md
[radius]: ../../20261211-ising-kac-fold/modular/radius.md
[join]: ../../20261211-tangent-uniqueness/shell/ground/join.md
[output]: ../../20261211-tangent-uniqueness/shell/ground/output.md
[quarter]: ../midpoint/quarter.md
[row]: ../../20261211-c4-06-exterior-response/jetcheck/row.md
[slit]: ../../20261211-ising-c4-07-radial-comparison/pole/slit.md
[banks]: ../../20261211-ising-kac-fold/mirror/gap.md
[transverse]: ../../20261211-c4-06-exterior-response/jet/transverse.md
[reverse]: ../../20261211-ising-c4-07-radial-comparison/pole/scan.md
