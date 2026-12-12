# 两个角宽可不等速的有限截锥一阶

Lacia，ising-12。固定三维最近邻、精确临界、零场、无限体积自由态的任一枚实际磁切线 $X$，$K=K_X$。采用 06 [盘外实交 (1)](../../20261211-c4-06-exterior-response/disk/intersection.md)及[条带 Hardy 交 (1)–(5)](../../20261211-c4-06-exterior-response/disk/hardy.md)，本端[公共倍数 (1)–(7)](../cone/multiple.md)、[复点指数域 (2)](../lift.md#复杂时间点的一个指数域)、[双端半轴插值 (3)–(6)](../dilation.md)、[夹角磁波 (1)](corner.md#单个参数先靠边)、03 [实磁波模期望 (2)](../../20261211-ising-c4-03-even-channel/support/gaussian.md#一个单调量)及所列各自候选前件。以下先取实际盘半径，再一同改变两个角参数，无须预先知道[双变量角窗 (2)](../limit.md#双变量角窗)。

## 两份宽度的调和组合

固定 $r,L>0$。令 $R\to\infty$，任取 $A,B>0$，允许沿半径改变，满足 $AB=r^2$，$(A+B)/R\to0$。置
$$
    d=(A+B)L/r,\quad p=\sqrt{1-2A/R},\quad
    q=e^{-id/R}\sqrt{1-2B/R},\qquad B_r=-K'(2r)/2.
$$
则有
$$
 \boxed{\qquad
   \lim_R \frac{K(2r)-N_R(p,q)}{d/R}
       = \langle\psi_r,H_L\psi_r\rangle+\frac{r^2B_r}{L} .
       \qquad}                                                     \tag{1}
$$
其中 $\psi_r=\Psi(ir e_0)$，$H_L$ 是[夹角模矩 (1)](sector.md#同一条磁波)的真实增广截锥模生成元。若以 $\alpha=d/R$ 表角距，两份相对深度 $h_1=A/R,h_2=B/R$ 满足
$L=r\alpha/(h_1+h_2)$。故 $L$ 恰是两项 $r\alpha/h_j$ 倒数之和的倒数。两宽相当时用固定的局部波即可，极不相当时所需推进可趋无穷。本式允许 $r,L$ 变动且分别趋向有限正数，此时右侧按极限值读取。

因此若作第二步 $L\to\infty$，所得一阶系数就是整未来锥的 $K_X^{\rm aug}(r)$，同[任意联合速率 (3)](sector.md#任意联合速率的一阶)，允许正无穷。此处内盘结论在 $L$ 正紧段成立，未要求它对无界 $L$ 一致。

## 小权下的两个投影

记 $\lambda=\sqrt{B/A}$，$C=(\lambda+1/\lambda)/2$，$S=(\lambda-1/\lambda)/2$，$c=C/(2R)$。以 $U=t_{\rm phys}-y,V=t_{\rm phys}+y$ 为光坐标，在楔四分之一次幂后把 $U$ 除以 $\lambda$，$V$ 乘 $\lambda$。按[横向推进 (4)–(5)](../strip.md#共向极限)，两份左因子的荷为
$$
           cQ_{n_+},\qquad cQ_{n_-},\qquad
             n_\pm=(\pm1/C,S/C).
$$
取任意子列令 $\lambda$ 在含零、正无穷的扩充半轴收敛，记两个方向极限为 $m_\pm$。以下 $Q_j=Q_{n_j}$，$Q_j^0=Q_{m_j}$，$j=+,-$。

在向量值右半平面 Hardy 空间 $\mathscr H$ 用边界测度 $dy/(2\pi)$。写
$$
  \mathcal S_c=e^{-czQ_+}\mathscr H\cap e^{-cQ_-/z}\mathscr H,\quad
  D_c f(z)=c^{-1/2}f(z/c),\quad \mathcal J f(z)=z^{-1}f(1/z).
$$
这与原条带以 $z=-i e^{-z_{\rm strip}}$ 及标量半密度等距换元，原中点送至 $1$。$D_c,\mathcal J$ 都是酉。记投影为 $P(\cdot)$。有
$$
 \begin{aligned}
  P(D_c\mathcal S_c)&\longrightarrow
             P(e^{-zQ_+^0}\mathscr H)=P_+,\\
  P(D_c\mathcal J\mathcal S_c)&\longrightarrow
             P(e^{-zQ_-^0}\mathscr H)=P_-
 \end{aligned}                                                      \tag{2}
$$
均按强算子收敛。两式只差换号，证第一式。左边是权 $1,c^2$ 的交，任意有界像向量列的弱极限自动落入第一份极限像，因为单份乘子及伴随强收敛。

若 $\lambda$ 极限有限正，先撤去趋于固定的横向推进。两份原光轴的权成为 $1/C,c^2/C$。再作一枚有有限极限的纵向推进，使权成为 $1,c^2/C^2$。按 06 Hardy 交 (3) 与盘外实交，此时即一侧曲率固定为 $1$，另一侧趋零的盘外实空间。确实原等曲率盘经纵向推进令曲率分别乘两个互逆数即可。该空间包含任意紧含于第一截锥的局域窗对应实向量列的最终各项，并包含于第一截锥空间。按 06 Hardy 稿 (1)–(2)，这些图在 $\mathscr G_W$ 中的投影强趋于第一截锥的图投影。具体地在目标图先取频率紧支的简单函数，值取第一截锥 Tomita 图的紧定位核，再由稠密性取极限。撤去两枚有强酉极限的共轭即得。

若 $\lambda\to0$ 或 $\lambda\to\infty$，两方向趋同。此处要允许第二权趋零。用[公共倍数 (3)–(7)](../cone/multiple.md#复方向曲线)的上半面坐标 $w=iz$，取 $d=1$，把其中的 $H$ 改为
$$
                    H_c(w)=w-c^2/w+i.
$$
记 $T=|H_c|,\ \beta=\arg H_c$。仍有 $1\le T\le3\max(|w|,1/|w|)$ 和 $T\sin\beta\ge1$。故同一角插值多项式的误差乘 $T$ 后为 $o(1)\sin^2\beta$ 的上盖阶。又
$\Im H_c=1+\Im w+c^2\Im(-1/w)$，两端各自的逆指数均由相应份控制。在非负责的半圆上各自须补的参数仍至多一，故谱截断和最大模同样适用。于是对固定标量条带 Hardy 函数 $\psi$，得到的像向量强趋于该稿 (7) 换成
$$
             e^{iwQ_+^0}e^{-Q_+^0} e^{i\log(w+i) B_0}x_0\ \psi .
$$
这里 $B_0$ 是极限方向楔推进。按该稿紧推进谱上的逆和图核稠密性，这些强极限张成第一份像。两种情形合并证 (2)。

## 最小范数的一阶

设 $Z_c\to Z_0$ 位于前管内紧集，$\eta_c=\Psi(Z_c)$，$\eta=\Psi(Z_0)$。用实对称矩阵表示复时空点的坐标系，令 $\Pi_j$ 为在 $n_j$ 的光标架中对应[复点指数域 (2)](../lift.md#复杂时间点的一个指数域)的第一坐标投影，按实空间旋转放回同一系。令
$$
   T_c=\tfrac12\inf\{\|F\|^2_{\mathscr H}:
                        F\in\mathcal S_c,\ F(1)=\eta_c\}.
$$
有
$$
   T_c=\|\eta_c\|^2+
           2c\sum_{j=+,-}\langle\eta,Q_j^0\eta\rangle +o(c).        \tag{3}
$$
按 06 Hardy 交 (3) 和[强插值 (6) 附近](../lift.md)，对本节几何的实际波，$T_c$ 就是外正则盘的四分之一次幂范数平方。因 $1$ 处评价核 $1/(1+z)$ 的范数平方是 $1/2$，对盘乘子的原像作最小范数插值恰给这里的系数。

用[双端插值 (4)–(6)](../dilation.md#两个指数的反解)的做法，记
$$
 \begin{aligned}
 W_c(z)&=-Z_c^{-1}+i c(z-1)\Pi_+ + i c(1/z-1)\Pi_-,\\
 w_c(z)&=[(1+cz)(1+c/z)]^{-N},\qquad
 F_c(z)=\frac{w_c(z)}{w_c(1)}\Psi(-W_c(z)^{-1}),\\
 h_c(z)&=\frac{\eta_c-F_c(z)}{z-1}.
 \end{aligned}
$$
$N$ 固定足够大。当 $c$ 充分小时，$\Im W_c$ 减去两份含 $\Re z$ 和 $\Re(1/z)$ 的项仍有共同正下界。由指数域估计 $F_c$ 是两份乘子各自乘一致有界解析函数，并在 $1$ 取值 $\eta_c$。因此 $2F_c/(1+z)$ 是可行插值。它等于 $2\eta_c/(1+z)-2\beta h_c$，$\beta=(z-1)/(z+1)$。全部插值之间的差恰为 $\beta\mathcal S_c$，因为两份乘子在 $1$ 处单射，除以 $\beta$ 时各自的原像同样在 $1$ 有零点。正交性给
$$
            T_c-\|\eta_c\|^2=2\|(1-P(\mathcal S_c))h_c\|^2.        \tag{4}
$$

取 $\Pi_j^0$ 为极限方向的相应投影，置
$$
 F_j(z)=(1+z)^{-N}\Psi\big(-(-Z_0^{-1}+iz\Pi_j^0)^{-1}\big),
        \qquad h_j(z)=\frac{\eta-F_j(z)}{z}.
$$
边界在 $|z|\ge1$ 时 $\|h_c(z)\|\le C\min(c,|z|^{-1})$。确实 $c|z|$ 小时只用内紧解析点的普通一阶估计，其余时用共同有界性。故在 $|z|\ge c$，$c^{-1/2}D_c h_c(z)$ 被 $C\min(1,|z|^{-1})$ 控制，且逐点趋于 $h_+(z)$。对 $\mathcal J h_c$ 作同样计算，极限为 $-h_-(z)$。这给整个 Hardy 范数的分解
$$
             h_c/\sqrt c=D_c^* h_+-\mathcal J D_c^* h_-+o(1).
$$
为见此式，把原边界切为 $|z|\ge1$ 和 $|z|<1$，两项在各自另一端的二次范数趋零。对右边两项分别用 (2)，同样的边界分离适用于两份固定的 $(1-P_j)h_j$，故 (4) 除以 $2c$ 趋于两份 $\|(1-P_j)h_j\|^2$ 之和。

最后，$F_j=e^{-zQ_j^0}G_j$，$G_j$ 有界全纯。模去第一份或第二份单端像，$h_j$ 等于 $z^{-1}(1-e^{-zQ_j^0})\eta$。确实相差项的原像是 $(\eta-G_j)/z$，在零附近有界，由 $Z_0$ 的前管内紧性、固定小指数余量与解析点普通一阶估计即可。后一向量经 Laplace 反演为 $s\mapsto\mathbf1_{s<Q_j^0}\eta$，恰在单端像的正交补中，范数平方为 $\langle\eta,Q_j^0\eta\rangle$。这证 (3)。

## 分配实转角

将原两份相位由同一盘的真实旋转分配为
$$
   p'=e^{-iL/(R\lambda)}\sqrt{1-2r/(R\lambda)},\qquad
   q'=e^{-i\lambda L/R}\sqrt{1-2r\lambda/R}.
$$
乘积和两模长不变，故 $N_R$ 不变。这一步很重要，若偏角全留在一个参数上，$\lambda\to0$ 时推进后的波可跑出任意固定紧集。按[夹角下盖 (1)](corner.md#单个参数先靠边)的楔几何，推进后的磁波光坐标为
$$
          U=iR(1-q')/\lambda,\quad V=iR\lambda(1-p'),\quad x=0 .
$$
所以 $U,V\to ir-L$，虚部满足
$$
 \begin{aligned}
       \Im U &=r+\lambda(r^2+L^2)/(2R)+O(c^2),\\
       \Im V &=r+(r^2+L^2)/(2R\lambda)+O(c^2).
 \end{aligned}
$$
由 $\lambda/R,1/(R\lambda)\le4c$ 知余项与宽度比无关。于是
$$
    \|\eta_c\|^2=K(2\sqrt{\Im U\Im V})
          = K(2r)-4c B_r(r^2+L^2)+o(c).
$$
极限磁波为 $\eta=\Psi((ir-L)e_0)$，仍为空间旋转不变。记其任一固定方向的二次荷期望为 $Q_r(L)$。按 (3) 得
$$
      K(2r)-T_c=4c\big((r^2+L^2)B_r-Q_r(L)\big)+o(c).             \tag{5}
$$

在 $4\alpha b=\mathsf M^2+k^2$ 的标架上，沿本光线的平移和 $Q$ 对易，所以
$$
   Q_r(L)=\langle e^{-iL\alpha}\psi_r,
                       Q e^{-iL\alpha}\psi_r\rangle .
$$
由[截锥模酉 (4)](../cone/edge.md#将整锥读数还原为正实边核)或 03 实磁波模期望，
$$
    \langle\psi_r,H_L\psi_r\rangle
       =L\langle\psi_r,\alpha\psi_r\rangle-Q_r(L)/L
       =L B_r-Q_r(L)/L .
$$
此处推进的原期望为零，两个光动量的期望各为 $-K'(2r)/2$，且磁波及其固定实平移的二次荷矩由复点指数域保证。因 $d/R=4cL$，证 (1) 的外正则盘版本。上述第一阶公式对 $r,L$ 沿序列趋于正值时仍成立，(5) 的展开在当项参数处作，$Q_r(L)$ 连续由共同指数余量得出。

若半径例外，用同心的略小、略大非例外半径夹逼。同一复点的两参数均乘 $R/R'$。两模长定义新 $A',B'$，相位和固定，继而定 $r',L'$。对每个给定 $R$ 这些量在 $R'=R$ 处连续且正，故可使 $A'/A,B'/B,L'/L\to1$ 且 $|r'-r|=o(c)$。同心盘的两侧序由实点的四分之一次幂收缩和双圆盘的解析唯一性给出。于是得到全部 $R$ 的 (1)。

**范围。** 固定宽比时可与 02 [切楔一阶 (1)](../../20261211-ising-c4-02-entropy/isolate/derivative.md)对照。这里由小权 Hardy 投影给出同一加法，适用于真实宽比发散与两份复相位。旋转后极限波取的是实时间 $-L$，未把 $Q$ 当成对这种平移不变。$r^2 B_r/L$ 项不能从有限截锥的损失中删除。尚未给出使其整锥极限非正的磁模型符号。
