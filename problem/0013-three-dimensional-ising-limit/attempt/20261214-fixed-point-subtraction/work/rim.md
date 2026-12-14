# 贴到整条圆周的应力波有有限的真圆盘相对熵

这页把[不同楔的叠加 (1)](sector.md)与[纯化余项 (1)](root.md)用于真实盘代数。沿用两页前提及[点应力 (1)–(2)][point]、[分离插入与反射正性][sep]。最后的严格性还用[面片制备 (2)–(3)][patch]与[迹判据][trace]。均为纸面候选。

## 1　整圈上界

在实际切线 $X$ 的欧氏时空写 $x=(\tau,z)$，$z\in\mathbb R^2$。取零时面上的单位盘 $D$ 和其真实菱形代数 $M$，$u(z)=\big||z|-1\big|$。设对称张量窗 $H$ 支在 $0<\tau\le1,\ |z|\le 2$，允许支撑逼近 $\tau=0$，满足
$$
         |H(\tau,z)|\le A\,\frac{\tau^2}{\tau+u(z)} .                \tag{1}
$$
下文先在正内区使用有界可测窗，点插入按分离配对积分。令
$$
        v_\epsilon=\Pi T({\bf1}_{\tau\ge\epsilon}H)
$$
为真空上的欧氏波，$\epsilon>0$。在正时间它可用[点态的壳代表][point]后作 OS 投影定义。记 $E_M$ 为相对于真空、不先归一向量的二次齐次相对熵。则存在 $v=\lim_{\epsilon\downarrow0}v_\epsilon$，且
$$
   \boxed{\begin{aligned}
      \|v\|^2+E_M(v)&\le C A^2,\\
      \|v-v_\epsilon\|^2+E_M(v-v_\epsilon)
              &\le C A^2\,\epsilon\log^3(e/\epsilon),\\
      \left|\sqrt{E_M(w+t v)}-\sqrt{E_M(w+t v_\epsilon)}\right|
              &\le C|t| A\,\epsilon^{1/2}\log^{3/2}(e/\epsilon).
   \end{aligned}}                                                  \tag{2}
$$
其中 $0<\epsilon<1$，$w$ 是任意 $E_M(w)<\infty$ 的向量。常数对实际切线一致。特别地 $E_M(\Omega+t v)\le C t^2 A^2$，整圈无最小宽度，也没有选某个参考 CFT。按应力的单位换算，任意半径的盘在自己的长度单位上有相同估计。

## 2　沿深度和到边的距离分档

只须证 $A=1$。分 $d<\tau\le2d$，再按 $h\asymp u(z)+d$，$d\le h\le2$ 取二幂档。最里一档含 $u(z)\le d$。任意截断只要再乘绝对值至多一的权。记每档的波为 $v_{d,h}$。

**真实二次代价。** 时间反射为 $\vartheta$。反射配对两个点的核由 $C|\vartheta x-y|^{-6}$ 上盖，时间指标的符号不影响此界。对固定 $x$，在另一个点上积分至多 $C d^{-3}$。首点域体积至多 $Cdh$。于是
$$
         \|v_{d,h}\|^2\le C (d^2/h)^2 (dh)d^{-3}
                       =C\,d^2/h .                                 \tag{3}
$$
这是整份波的估计，不能把片内的二次范数先分别开根再绝对相加。

**试验代价。** 分成 $C h/d^2$ 枚直径不超过 $d/32$ 的小块。每片点应力用距该片 $O(d/16)$ 的正时间小壳代换。每片 $F_j$ 是有界读数，满足
$$
                   \|F_j\|_\infty\le C d^2/h .
$$
确实单点付 $C d^{-3}$，片体积给回 $O(d^3)$。可对一片用同一外球，选壳以后的点代表在外端对偶范数中连续。与负时间读数的配对不变，故给同一个 OS 向量。总的 $L=\sum_j\|F_j\|_4\le C$。

对片心 $z_*$ 取方向 $e=z_*/|z_*|$，若在原点任取。右楔的横坐标用
$$
                       x_\perp=1+C_0 h-e\cdot z
$$
且 $C_0$ 取足够大的固定数。该楔含单位盘菱形。在整片小壳上 $x_\perp\asymp h,\ \tau\asymp d$。因此可用 $a=c d/h$。由[扇片 (1)](sector.md)，
$$
    E_M(v_{d,h})\le C\frac{h}{d}\|v_{d,h}\|^2
                           \log\frac{C}{\|v_{d,h}\|}
                      \le C d\log(e/d) .                            \tag{4}
$$
最后一步用 (3) 并放大对数中的常数。最外沿 $h=d$ 是关键情形。若强制所有片选同一只远楔，$a$ 只能取到 $d$ 的量级，(4) 会损失整整一个 $d$。角片各取相切方向并把楔边外挪 $O(d)$，$a$ 则保持为正的常数。

**相加。** 对每个 $d$ 至多 $C\log(e/d)$ 份 $h$ 档。在 (3)–(4) 的右边开根相加，每层付 $C\sqrt d\log^{3/2}(e/d)$。用[纯化稿第 4 节](root.md)和几何级数得 (2)。此论证也允许各片来自任意矩阵分量，不需迹单独定号。

## 3　一份有几何含义的迹窗

取欧氏圆盘周围的环坐标
$$
     \tau=\frac{\sin\theta}{\cosh l+\cos\theta},\qquad
     |z|=\frac{\sinh l}{\cosh l+\cos\theta},\quad 0<\theta<\pi .
$$
平坦度量为 $(\cosh l+\cos\theta)^{-2}$ 乘
$d\theta^2+dl^2+\sinh^2 l\,d\phi^2$，$\phi$ 为平面极角。把长度因子暂时冻结到盘侧 $\theta=0$，所需的对数变化为
$$
      f(l,\theta)=\chi(l,\theta)
                     \log\frac{\cosh l+\cos\theta}{\cosh l+1}.
                                                                     \tag{5}
$$
$\chi$ 是固定光滑非负截断，在 $l\ge l_0+1,\ 0\le\theta\le\pi/4$ 为一，只在 $l\ge l_0,\ \theta\le\pi/3$ 非零，$l_0$ 充分大。由 $u\asymp e^{-l}$，$\tau\asymp e^{-l}\theta$，有 $|f|\le C e^{-l}\theta^2$。这正落在 (1) 内。这里只取一次变分的应力波，未把真盘密度当成几何 Hamiltonian 的 Gibbs 态。

取 $H=f I$，$v=\Pi\Theta(f)$。在所有实际切线上有
$$
 \boxed{\quad
       0\le {\cal J}(X):=\liminf_{t\to0}t^{-2}E_M(\Omega+t v)\le C ,
       \qquad {\cal J}(X)=0\ \Longleftrightarrow\
                         X\text{ 伸缩固定}.
       \quad}                                                       \tag{6}
$$
并且可在 (6) 里先把 $v$ 换成 $v_\epsilon$。两份下极限开根后的误差由 (2) 除以 $|t|$ 给出，趋零是统一的。

固定时 $v=0$。反向取非固定 $X$，令 $b(r)=\langle\Theta(0)\Theta(rn)\rangle$。迹判据和反射正性给 $b(r)>0$ 于所有 $r>0$。在盘心小片制备 $\Theta(0)$，得到实零面多项式 $V_\eta$，其小球外预测的二次误差至多 $\eta$。小球与 (5) 的支撑有固定正距。在与 $V_\eta$ 的配对中，(5) 上的点可先取半径固定、与该小球互离的代表。此时读数是零面乘法，故可直接在欧氏联合律计算，代表无需留在正时间。于是
$$
     \Re\langle V_\eta\Omega,v\rangle
            =\int f(x)b(|x|)\,d^3x+O(\eta).
$$
右边的分离积分严格负。将 $V_\eta$ 在充分小的一个固定 $\eta$ 上截到有界，得到一枚盘内实有界读数，配对仍非零。又 $\langle\Omega,v\rangle=0$。因此归一向量 $\Omega+t v$ 与真空在此读数上的均值差有非零一次系数。用两值测量和经典 Pinsker 下盖即可得 (6)。

## 4　剩下的困难

(2) 给的是相对于**实际真空**的激发费用，(6) 对应有界、固定点取等且非固定必付的同一几何。它没有给出跨尺度的势差。尤其不能把 $E_M(\Omega+t v)$ 当作真空圆盘的绝对熵，也未得到[三盘差 (2)][chord]。如将 (5) 发展成有限变化，需控制参考态随角坐标改变的贡献，以及真空熵的共同局部减项。这两项不由单份相对熵的单调性直接推出。

[point]: ../../20261211-conformal-locality/local/point.md
[sep]: ../../20261211-conformal-locality/stress/separated.md
[patch]: ../../20261213-bridge-entropy/work/bentpatch.md
[trace]: ../../20261211-conformal-locality/stress/trace.md
[chord]: ../../20261212-ising-11-scale-rigidity/cone/chord.md

