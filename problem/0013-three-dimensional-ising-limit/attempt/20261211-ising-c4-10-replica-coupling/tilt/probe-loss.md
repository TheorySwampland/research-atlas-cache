# 外场磁荷梯度在空球内的二次位置模

ising-10 内部 tilt，Lacia。以下用[外部稿](exterior.md)的 $X,Q,g,b$ 与连续传递口径，并用 05 端[中转 (1)、(3)、(5)](../../20261211-ising-c4-05/relay.md)、t13t [双流删根](../../20261211-conformal-locality/choice/magnetic/delete.md)、09 端[分离压强 (2)](../../20261211-ising-c4-09/cosine/pairloss.md)、[真实磁化 (4)](../../20261211-ising-c4-09/annulus.md)、[空盒内梯度与条件记录 (2)–(3)](../../20261211-ising-c4-09/cosine/replace.md)、t13s [小组相对合并 (2)](../../20261211-tangent-uniqueness/defect/merge.md)。均按候选输入，未独立通审。

$w$ 为任意有界紧支非负体源，支撑在 $B_{M r}(o)$ 外，$M$ 充分大固定。分为二幂环 $w_s$，$s=M r\,2^j,\ j\ge0$，环在距 $o$ 的 $[s,2s)$。写 $a_s=g(s)Q(w_s)$。各 $a_s$ 由容量有模型常数上盖，不要求小。存在 $\gamma>0$ 使下列上盖对所有 $r$ 和所有强度成立，$J=\sum_{s\ge Mr}(r/s)^\gamma a_s$。

## 两个位置

若 $i,i'$ 均在 $B_r(o)$ 内，
$$
                   \boxed{\quad |b_i(w)-b_{i'}(w)|\le C J^2 .\quad}          \tag{1}
$$
关键在 $J$ 的二次幂并且保留每层的几何衰减。固定倍率常数和 $M$ 可以进入 $C$。证明先在原格。把各环从远到近加回，正在加的一环写成 $v=w_s$，外场 $H=w_{>s}+\lambda v$，$\lambda\in[0,1]$。对远站 $z$，用 $y,z$ 带端双流完整分量 $K$、删图 $D$、$Y_{yz}(H)=\exp[-2(P_G(H)-P_D(H))]$。双流式对 $i$ 求导得
$$
    -\partial_y\Gamma_H(i,z)
      =2G(y,z) E_*^{yz}\left[Y_{yz}(H)(m_H(i)-m_H^D(i))\right].     \tag{2}
$$
删站的磁化取零。所有符号均在有限非负场下。$m_H^D$ 介于零与全图磁化之间。两位置的全图磁化均至多
$$
             C g(s) A_s,\qquad
                  A_s=\sum_{t\ge s}(s/t)^\alpha a_t .
$$
这是按各环用 GHS 和分离点磁化。设 $\rho=\sqrt{rs}$。若 $K$ 不碰 $B_\rho(o)$，在两图上都有
$$
        |m(i)-m(i')|\le C(r/\rho)^{\gamma_0}m(i) .
$$
实际使用时 $M$ 取足够大。确实在完整空球内，用[有序外壁 (1)](../../20261211-ising-kac-fold/extremal/order.md)作两位置相对投影，比较 $+H$ 和 $-H$ 的边界边际。两者有序，位置在内球。删图外部仍为铁磁，内部空球完整，证明与[梯度空间比较 (3)](../../20261211-ising-c4-09/cosine/replace.md)相同。这一部分对 (2) 在 $v(y)d\lambda$ 下求和并除远腿二点，至多用 $\int_0^1 b_{\,\lambda v}[v]\,d\lambda=Q(v)$ 作为根权总量，有限图先用 $\Gamma_H\le\Gamma_{\lambda v}$，耗尽并送远。

还须对碰球的根付费。写 $F$ 为将 $B_\rho(o)$ 钉正的场。在单个根记录上有
$$
      Y_{yz}(H)\mathbf1_{\{K\cap B_\rho\ne\varnothing\}}
                       \le Y_{yz}(\lambda v)-Y_{yz}(\lambda v+F).
$$
因 $Y$ 随正场非增，且击中一枚被钉站就使删图配分相对于全图趋零。对 $v(y)d\lambda$ 求和、取均值并送远后，右边连同 $G(y,z)$ 的费用恰为
$$
           Q(v)+Q(F)-Q(v+F)
              \le C g(s)^2 Q(v)Q(F)(Q(F)+Q(v))
              \le C(\rho/s)^\alpha Q(v).                           \tag{3}
$$
第一不等式若要求两组直径均小于间距固定比例，可把 $v$ 切成固定多个小盒。说明此处保持常数的方法。对每个盒按[有背景跨项 (1)](../../20261211-ising-c4-09/cosine/conditional.md)取 $u=F$、$v$ 为该盒，$w_0$ 为之前的盒，$w_1=0$。各个盒的磁荷都至多 $Q(v_{\rm 全})$，交叉压强至多 $C g(s)^2 Q(F)Q(v_{\rm 全})$。固定盒数后得 (3)。第二不等式用整盒容量 $Q(F)\le C/g(\rho)$ 和全环容量 $Q(v)\le C/g(s)$。这里可以在有限图对钉强先取极限，或按单个格盒逐点实现硬钉。

合并两种根后，第 $s$ 环对位置差的贡献至多 $C(r/s)^\delta a_s A_s$，$\delta>0$。取 $2\gamma<\min(\delta,\alpha)$，对 $s$、$t\ge s$ 求和即得 (1)。先在原格取 $s,r$ 对应物理尺度的取整半径，$\rho$ 同样取整。固定密度时仅有有限个非空环，全部传递用确定量一侧的上盖，不需指定连续删图律。

## 空球内的一般有号读数

在原格定义
$$
 D_w H=\lim_{z\to\infty}\Gamma_w(H,\sigma_z)/G(0,z).
$$
两处使用 $H$ 为零场下均值为零、有界、支于 $B_r(o)$ 的任一有号读数。以下可以先在原格用该单位，也可将公式乘回实际磁单位。令 $J$ 的指数按需减小。有
$$
 \boxed{\quad
    |E_w H|\le C\|H\|_\infty J,\qquad
        |D_w H|\le C\|H\|_\infty/g(r),\qquad
    D_0 H=0\ \Longrightarrow\
        |D_w H|\le C\|H\|_\infty J/g(r).
    \quad}                                                         \tag{4}
$$
中式就是[任意外源下条件记录 (2)](../../20261211-ising-c4-09/cosine/replace.md)。证明其余两项用任意实背景的如下三阶界。

在半径 $s$ 的完整无场内盒 $B_s(o)$ 中，$U$ 读其半径 $s/M_0$ 的中心小盒 $I$，$M_0$ 为足够大的固定数，$y,z$ 在外。则
$$
         |\kappa_3(U,\sigma_y,\sigma_z)|
                         \le C\|U\|_\infty\,\Gamma(y,z).            \tag{5}
$$
给定 $I$ 的图样，写 $m_y(I),m_z(I)$ 为两处条件磁化。则 (5) 左边是
$$
   \left|E\left[(U-EU)\left\{\Gamma(y,z\mid I)
                    +(m_y(I)-m_y)(m_z(I)-m_z)\right\}\right]\right|.
$$
第一项括号内非负，均值至多 $\Gamma(y,z)$，由 FKG 和全协方差。第二项的绝对值至多 $C\Gamma(y,o)\Gamma(z,o)/g(s)^2$，由 05 端的清洁中转盒和单点对记录的振幅 (5)，此量由同稿 (1) 不超过 $C'\Gamma(y,z)$。此证只用条件图样边界，$U$ 可有任意符号。

回到从远向内逐环增加。因当前 $B_s$ 内完整无场，$H$ 可在每个配对中先换成零场预测到 $I$ 外边界的读数 $U$。取 $M$ 比 $M_0$ 充分大。按[有号首项](../../20261211-tangent-uniqueness/higher/signed.md)，
$$
     \|U\|_\infty\le C\|H\|_\infty\,g(s)/g(r).
$$
当 $D_0H=0$ 时还可乘 $(r/s)^{\gamma_1}$，$\gamma_1>0$。因此 $E_w H$ 的第 $s$ 环增量，用 (5) 前的单点振幅界对 $\Gamma(U,\sigma_y)$ 估计，至多 $C\|H\|_\infty g(s)a_s/g(r)$。具体地，$\Gamma_H(o,y)$ 对 $v(y)d\lambda$ 积分按 GHS 至多为 $m_v(o)\le Cg(s)a_s$，振幅代价为 $1/g(s)$。对 $D_w H$ 的增量用 (5)，先耗尽、送远，再用 $Q(v)$ 上盖 $\Gamma(y,z)$ 积分，得 $C\|H\|_\infty(r/s)^{\gamma_1}a_s/g(r)$，这里要求 $D_0H=0$。两者相加即得 (4)。此处场的下标与有号读数无关，所有增加的场始终非负。

## 整个小胞替换

令 $u$ 为一份支在 $B_r(o)$ 的有界非负源，其自身在所有球上归一磁荷至多固定小 $e$。取 $w$ 如上，$\mu_u$ 为小胞内磁荷分配。设 $q=g(r)Q(u)$，以及
$$
     L_i=\sum_{d\le C_0 r}(d/r)^\gamma
                            g(d)Q(u\mathbf1_{B_{d}(i)}),
$$
其中半径为相对于 $r$ 的二幂，$C_0$ 充分大固定。则
$$
 \boxed{\quad
 |Q(w+u)-Q(w)-Q(u)b_o(w)|
       \le C\left[Q(u)(J^2+qJ)+J\int L_i\,d\mu_u(i)\right].
 \quad}                                                            \tag{6}
$$
所有指数 $\gamma$ 可共同缩小。

确实，对 $0<t\le1$，把 $U=tu$ 的归一指数 $W_U$ 和中心化一腿投到固定大倍 $r$ 的界面，记投影为 $\Pi$。写
$$
      P=\Pi W_U-1,\qquad
      F=\Pi[W_U(\sigma_i-E_U\sigma_i)]/b_i(U),\qquad
      M_i=\Pi\sigma_i .
$$
按[外部稿 (2) 的投影证明](exterior.md#分离时的两份误差)逐层保留局部真量，有
$$
       \|P\|_\infty\le C q,\quad \|F\|_\infty\le Cg(r),\quad
       \|F-M_i\|_\infty\le C g(r) L_i .
$$
最后一式将该处的 $a_z$ 换为该环实际归一磁荷，上盖至 $g(d)Q(u|_{B_d(i)})$，前缀梯度比损失至多 $(r/d)^{C e^2}$，取 $e$ 小后吸收入指数。若内投影以 $i$ 为心，最后可再投到以 $o$ 为心的较大固定界面。$F,M_i,P$ 都零均值，$D_0(F-M_i)=0$。

置 $c=1+E_wP$，有 $|c-1|\le C qJ$，$c$ 有固定正下盖。用商法则，
$$
      b_i(U+w)/b_i(U)=D_w F/c-(E_w F)\,D_w P/c^2 .
$$
按 (4)，$D_w F-b_i(w)=O(L_i J)$，$E_w F=O(g(r)J)$，$D_wP=O(q/g(r))$。按 (1) 可把 $b_i(w)$ 换成 $b_o(w)$，误差 $O(J^2)$。乘 $u(i)b_i(tu)$ 并积分 $i,t$ 即得 (6)。所有投影可在有限原格实现，先用固定 $u,w$ 取热力学、远端与格宽极限，逐球量与 $\mu_u$ 按[外部稿末节](exterior.md#连续传递口径)传递。最细层尾可由 $g(d)\|u\|_\infty d^3$ 支付。小胞内梯度任意小时仍保留相对公式。

(6) 的费用在局部荷小且外部也同阶小时是三次的，外部任意强时只使用 $J$ 的实际值。若只用通常的一阶空间连续模而不保留 (1) 中的两份场小量，就不足以得到这一阶。
