# 有界输出质量上的半阶余量

采用[反向稿的小质量上盖 (1)–(6)](polar.md)、02 [角零点 (1) 及小参数除法][angular]和各自上游的候选输入。固定题定模型一条实际切线，$M$ 为内部质量，$S$ 为静止自旋，$G_q=\mu(e^{iqx})$，$U_y=I[(m^2+y^2)^{-1}]$。不要求任何首项系数条件。

## 结论

令 $P_0=\mathbf1_{0<M\le N_0}$，$N_0<\infty$ 固定，$y$ 留在任一正紧段。对 $0<\epsilon<1/2$、任意固定整数 $k\ge0$，
$$
 \boxed{\begin{aligned}
       \|P_0\mathbf1_{|S|\ge L}\Lambda^2\partial_y^k U_y\|
                        &\le C_\epsilon L^{-1/2+\epsilon}
                                                   &&(L\ge1),\\
       \|P_0(G_q-1+\tfrac12 q^2\Lambda^2)\partial_y^k U_y\|
                        &\le C_\epsilon |q|^{5/2-\epsilon}
                                                   &&(|q|\le1).
 \end{aligned}}                                                       \tag{1}
$$
常数对实际切线一致。相比[02 远位置版 (5)][angular]，这里只控制有界输出质量，因而能使用应力一侧的 $\sqrt D$ 费用。原来的任意质量图仍需该稿。两式均保留全部重数。

## 自旋尾

令 $y_0,y_1$ 留出稍大的正紧段。用[消矩上盖 (2)](polar.md#消矩上盖)的 $m_0,m_1$、$F,H_c,A_c$ 和 $W$。按所引角零点除法，在 $0<|q|\le c_0<\min(1,y_0/4)$ 有
$$
       \|P_0\mathbf1_{|S|\ge L}G_q U_y\|
                        \le C |q|^{-K} e^{-c L |q|},\qquad L\ge4 .
                                                                    \tag{2}
$$
确实 $G_q$ 和 $G_q-1$ 只差零自旋行，$S/(1+M^2)$ 和 $S$ 在此处可比。负号也可由横镜反射。增大 $K$ 后可取固定 $y$ 导数。

取 $m_*$ 为充分大的固定整数，至少为[反向稿 (3)](reverse.md)的消矩数。取 $\omega\in C_c^\infty(1,2)$ 满足
$\int s^l\omega(s)ds=2\mathbf1_{l=2}$，$0\le l\le m_*$。用
$$
                 c(q)=h^{-3}\omega(q/h)-\delta_0''(q),
                      \qquad 0<h<c_0/2 .
$$
对任意预定的大 $a$，$m_*$ 取到足够大就有
$$
              A_c(D)\le C_a\min(1,(h/D)^a).                         \tag{3}
$$
三个有理式对 $(P,q)$ 齐次二次，允许两次 $P\partial_P$。$D\le4h$ 时用关于 $q$ 的两次导数有界和低两矩消去。$D>4h$ 时取 Taylor 余项，$l$ 次导数上盖 $C_l D^{2-l}$，故任取 $a\le m_*-1$。取 $a>m_1+6$，则前稿 (2) 的右侧至多为
$$
            C \|\psi\|_{C^{m_0}}\sqrt h\, (1+Lh^2)^2                 \tag{4}
$$
在 $|S|\le2L$ 使用。确实 $D\le h$ 按 $\sqrt D$ 求和，$D\ge h$ 时两个额外因子至多增加 $(D/h)^{m_1+4}$。

在 $L\le |S|\le 2L$ 取 $h=A\log L/L$，$L$ 充分大，$A$ 取固定大常数。由 (2) 得到 $\omega$ 项的费用至多 $C h^{-2-K}e^{-c L h}\le C L^{-2}$，因为 $W$ 有界且角相位模一。按[前稿 (1)](polar.md)，$\delta_0''$ 项在该段只有 $-\Lambda^2 U_y$。对 $L$ 二幂求和，得
$$
 \left\|P_0\mathbf1_{|S|\ge L}\int\psi(y)\Lambda^2 U_y\,dy\right\|
     \le C\|\psi\|_{C^{m_0}}\sqrt{\log(2L)/L}.                       \tag{5}
$$
撤去测试用宽度 $L^{-\tau}$ 的光滑窗，保留 $k$ 阶导数和足够高的 Taylor 矩。$\Lambda^2 U_y$ 的每个固定阶 $y$ 导数有共同上盖，由磁预解波的余弦分片即得。先取 $\tau>0$ 充分小使 $\tau(m_0+1+k)<\epsilon/2$，再定矩数使逼近余项为 $O(L^{-1})$。这就给 (1) 第一行。

## 点值补偿窗

取 $h=|q|$ 充分小。在 $P_0$ 上分出 $|S|\ge h^{-3/2}$ 的部分。由 (1) 第一行及 (2)，这部分的第二行已经成立。其余按 $L\le |S|<2L$ 分段，$L$ 走二幂至 $h^{-3/2}$，在 $L=1$ 时兼收零自旋。取
$$
            Q=(c_0/3)L^{-1/2}.
$$
因 $Q\gtrsim h^{3/4}$，可取 $h\le Q$。令 $\eta_l\in C_c^\infty(1,2)$，$3\le l\le m_*$，在 $0$ 至 $m_*$ 阶的矩向量为第 $l$ 个坐标向量，下标从零开始。对变量 $s$ 使用
$$
   c(s)=h^{-2}\big(\delta_q-\delta_0+q\delta'_0-q^2\delta''_0/2\big)
                 -h^{-2}\sum_{l=3}^{m_*}q^l Q^{-1-l}\eta_l(s/Q).
                                                                    \tag{6}
$$
它消至 $m_*$ 阶。直接的齐次上盖给
$$
   A_c(D)\le C_a
     \begin{cases}
           1,&D\le h,\\
           h/D,&h<D\le Q,\\
           (h/Q)(Q/D)^a,&D>Q .
     \end{cases}                                                     \tag{7}
$$
第一段按 (3) 的两阶上盖，第二段用 $D^{-1}$ 的三阶上盖，两段中补偿窗均至多付 $C h/Q$。确实有理式在补偿窗上为 $O(Q^2)$。第三段减掉 $m_*$ 次 Taylor 式，余项受 $C D^{1-m_*}|s|^{m_*+1}$ 控制，所有正次项合计至多 $C h Q^{m_*-2}D^{1-m_*}$，仍可取 $a=m_*-1$。这些上盖均含所需的 $P\partial_P$ 导数。故由前稿 (2) 和 $LQ^2\le1$，三段按二幂求和分别至多付
$$
      C\|\psi\|_{C^{m_0}}\sqrt h,\qquad
      C\|\psi\|_{C^{m_0}}\sqrt h,\qquad
      C\|\psi\|_{C^{m_0}}h/\sqrt Q .
$$
若只在固定横频处补高矩，第三段中的相位导数不能按此求和。

左侧补偿窗在该自旋带上至多付 $C h$。$L$ 有界时这由 $(h/Q)^l h^{-2}$ 即得。其余用 (2)，乘上 $C h Q^{-3-K}$ 后仍有 $e^{-c L Q}$，因 $LQ\asymp\sqrt L$ 而成立。于是原来的点值二阶差
$$
       T_q(y)=h^{-2}\left(F(q,y)-F(0,y)-qF'(0,y)
                                           -q^2 F''(0,y)/2\right)
$$
在这些带上的和经 $\psi$ 测试至多付 $C\|\psi\|_{C^{m_0}}\sqrt h\,\log(2/h)$。这里先只加到 $|S|\le h^{-3/2}$。

将相位删去要注意 $y$ 导数。先对 $T_q$ 的零次值撤去 $\psi$，用宽 $h^\tau$ 的消矩窗，预留任意固定小幂。高阶逼近的粗界不能把 $|S|$ 的上限逐次计入。可先将上限改为 $|S|\le h^{-1}\log^2(2/h)$。超出此上限的 $G_q U_y$ 由 (2) 任意幂小，(1) 第一行支付 $\Lambda^2 U_y$，最终仍在 (1) 第二行内。在新上限中，$\partial_y^l(\theta(q)-\theta_0)=O_l(h)$，故 $T_q$ 的第 $l$ 阶导数粗界只需 $C_l h^{-2}(1+\log(2/h))^{2l}$。按 (5) 后的窗取值，$T_q$ 在新上限上至多为 $C_\epsilon h^{1/2-\epsilon}$，此处 $\epsilon$ 可任意减小。

按 (1) 的角尾，$P_0\Lambda^2 U_y$ 有任意小于 $1/2$ 的自旋图上盖。因 $|W(q)-1|\le C h$ 且 $\theta(q)-\theta_0=O(h)$，有
$$
   \|P_0(W(q)e^{iS(\theta(q)-\theta_0)}-1)\Lambda^2 U_y\|
                                      \le C_\epsilon h^{1/2-\epsilon}.
$$
所以把 $T_q$ 里的 $\Lambda^2 U_y$ 项乘回 $W(q)e^{iS(\theta(q)-\theta_0)}$ 只花该费用。纯 $U_y$ 项只需 $W$ 的三阶 Taylor 余量，除 $h^2$ 后为 $O(h)$。再除去非零的 $W$ 和相位，由前稿 (1) 的低阶系数就得到本页 (1) 第二行的零次情形。最后对已无相位的二阶差在 $y$ 上再次作高阶消矩取值，各导数粗界只需 $O(1)$。取宽 $h^{\tau'}$，$\tau'$ 依 $k,\epsilon$ 足够小，得到任意固定阶 $y$ 导数。有限的其余 $q$ 由普通范数补全。

## 原缩放下的二阶波

用 $\delta=\beta-1/2<1/4$，$h_X(B)^2=K_X(1/B)/B$，$D_M=(1+M^2)^{1/2}$，$\Phi_B=I[B^2/(m^2+B^2)]$。在 $X^{[B]}=X(\cdot/B)/\sqrt{K_X(1/B)}$ 的单位用 (1)，得
$$
 \boxed{\quad
   \left\|D_M^{-r}
       \left(\frac{B^2}2\Lambda^2\Phi_B
                      -\frac{B^2}{K^2}(1-G_K)\Phi_B\right)\right\|
       \le C_{\epsilon,r} h_X(B)
                     \left((K/B)^{1/2-\epsilon}+B^{-r}\right),
       \quad 1\le K\le B,\quad r>0 .
       \quad}                                                       \tag{8}
$$
确实在 $M\le B$ 用 $N_0=1$，$M>B$ 时按 $\mu(x)=0$ 得 $|1-G_q|\le q^2\Lambda^2/2$，用共同长度二次图及 $D_M^{-r}\le B^{-r}$。因此当 $r>\delta$ 且 $K=B^\zeta$、$0\le\zeta<2(1-\beta)$，有严格负幂。对照 t16w [高法向间隙 (1)][gap]中有纵向消矩的两侧差，那里要 $K$ 的幂超过 $\beta$，目前两条件只在 $\beta<2/3$ 相交。该稿和 07 的[分环法][annulus]取的是光滑虚度积分，(8) 对固定正虚度也有效。这里尚未取得二阶波本身的低质量磁首项。

[angular]: ../../20261211-ising-c4-02-entropy/front/angular.md
[gap]: ../../20261211-conformal-locality/light/gap.md
[annulus]: ../../20261211-ising-c4-07-radial-comparison/bending/annulus.md
