# 两场的孔心损失同时为零，或同时为正

Lacia，ising-max-09。候选。接[环上反正切增量 (1)–(3)](activity.md)、[连续外截断 (2)、(4)](sweep.md)（48d20904）、[互逆读数 (2)](resistance.md)（2366f238）和[孔心损失 (1)–(3)](retain.md)（e070240c）。本页不要求共同的一阶读数可积，不从两条场律分别选源。

**勘误。** 177f976e 的 (1) 在用 $Y_D$ 归一后多除了一次 $1+g_D^2 J_s^2$。下文 (1) 改为磁荷增量。(2) 用[完整磁荷 (2)](high.md)（2794524d）扩大固定倍，(3) 的同时判零保留。一般情形撤回 $d_{Z,D}\lesssim d_{W,D}$ 的无条件同半径断言。若大侧在所读半径有归一磁荷上盖，仍有同半径比较，见 (4)。

## 一个场上的累积公式

沿用[首个原质量尺度](origin.md)和连续外截断稿的同一 $m$。对单场 $U$ 省略场标，$o$ 是固定孔心，$b$ 为固定补偿方向，$k_D=m_D-h$。记
$$
 \begin{aligned}
    Q_D&=q_o(k_D),\quad d_D=Q^*-Q_D,\qquad
    N_D=h_o(k_D),\quad H_D=D_bJ(m_D),\\
    K_D&=J(k_D),\qquad J_D=J(m_D),\qquad
    Y_D=\frac{g_D H_D}{1+g_D^2 J_D^2}.
 \end{aligned}
$$
这里 $g_D=g_U(D)$，可逐处换成同一固定倍内的单位。在每个固定倍率内 $Y$ 双向可比，用 04 共同外标的固定倍夹层。对 $D$ 充分大、$D\le a<b'\le 2D$ 有
$$
 \boxed{\qquad
       \frac1{d_{b'}}-\frac1{d_a}
         \asymp Y_D\,g_D\,(J_{b'}-J_a) .
           \qquad}                                                 \tag{1}
$$
这个差可能很小，不能用两端按常数倍的公式各算一次再相减。

确实按 04 [同盒两点 (1)](../../20261211-scale-information/contact/joint.md)（f2248b16），沿径向的新点 $y$ 有
$$
         dQ_s\asymp
             \frac{g_D^2 N_s}{1+g_D^2 K_s^2}\,dK_s
                         \qquad(D\le s\le 2D).
$$
这里先将每个小段的新增源线性加入，它与 $o$ 的距离和宿主半径同阶。用共同磨光传至正测度，段内的 $N,K$ 夹在两端之间，最后用连续性取细分割，得到 Stieltjes 不等式。$d(1/d_s)=dQ_s/d_s^2$，由互逆读数 (2) 有 $N_s/d_s^2\asymp H_s$，注意这只是对被积函数作乘法估计。连续外截断 (2) 在每一小段给
$$
               \frac{dK_s}{1+g_D^2 K_s^2}
                      \asymp
               \frac{dJ_s}{1+g_D^2 J_s^2}.
$$
亦可直接对新点用两张表在新点附近相同，按局部权夹层比较。于是
$$
        d(1/d_s)\asymp
            \frac{g_D^2 H_s}{1+g_D^2 J_s^2}\,dJ_s
              \asymp Y_D\,g_D\,dJ_s,
$$
得 (1)。以上所有微分都沿半径，$d_s$ 的首字母表示一份正数。

## 两场比较

取固定充分大 $L\ge4$ 使 $J_W(2D)\le C J_Z(LD)$，由完整磁荷 (2) 可取。若 $J_Z(LD)\ge2J_Z(D/2)$，则 $J_W(2D)-J_W(D)\le C'[J_Z(LD)-J_Z(D/2)]$。否则 $J_Z$ 在扩大段上都在 $J_Z(LD)$ 一半以上，而原段上 $J_W$ 至多为其固定倍。故同样有
$$
 \begin{aligned}
     g_D[J_W(2D)-J_W(D)]
       &\lesssim [1+g_D^2J_Z(LD)^2]\,\Omega_W(D,2D;D)\\
       &\lesssim [1+g_D^2J_Z(LD)^2]\,\Omega_Z(D/2,4D;D)\\
       &\lesssim g_D[J_Z(LD)-J_Z(D/2)] .
 \end{aligned}
$$
中行用环上反正切增量 (2)，末行用这一分支的两倍界。由连续外截断 (4)，$Y_{W,D}\lesssim Y_{Z,D}$。两场用 (1)，在 $Z$ 侧用固定个倍率二的段拼接，得
$$
 \boxed{\quad
    \frac1{d_{W,2D}}-\frac1{d_{W,D}}
          \ \lesssim\
    \frac1{d_{Z,LD}}-\frac1{d_{Z,D/2}} .
       \quad}                                                       \tag{2}
$$
按二幂段求和 (2)，每段重数至多固定常数，增大 $L$ 后得到 $d_{Z,LD}\lesssim d_{W,D}$，常数允许读固定起点及原极限源。不能用 (1) 自动缩回同一半径，因为一段的 $g_D\Delta J$ 未必有共同上盖。

若大侧极限损失为零，故小侧也为零。反向用首根序及孔心损失 (2)。同为零时 $\theta_{Z,D}\ge\theta_{W,D}$ 和孔心损失 (3) 给相反方向的常数比较。同为正时相反方向自动成立。归结为
$$
 \boxed{\qquad
     d_{Z,LD}\lesssim d_{W,D}\lesssim d_{Z,D},\qquad
         Q_Z=Q_Z^*\ \Longleftrightarrow\ Q_W=Q_W^* .
       \qquad}                                                      \tag{3}
$$
若同为零，[无网格外尾试验 (1)](trial.md)即可用。若同为正，两个场都能在这个中央方向增加小固定量，且由可积 (1) 的逆否共同一阶读数无穷。未据此判定任一侧整条外尾的首根是否小于一。

任一场有 $Y_D d_D\asymp g_D(J_D-K_D)/(1+g_D^2J_D^2)\le C$，由互逆 (2)。在 $D/L$ 处用 (3) 控制 $1/d_{W,D/L}$，其后用 $W$ 侧 (1)，又 $Y_{W,D}\lesssim Y_{Z,D}$，即有
$$
 \boxed{\qquad d_{Z,D}\lesssim (1+g_D J_W(D))\,d_{W,D}.\qquad}     \tag{4}
$$
所以两侧同半径的双向比较在大侧归一磁荷有上盖时仍成立。
