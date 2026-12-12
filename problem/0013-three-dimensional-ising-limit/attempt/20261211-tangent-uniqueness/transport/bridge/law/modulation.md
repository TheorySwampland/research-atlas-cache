# 严格升频的一端在高调制平均中消失

Lacia，t16v，2026-12-12。沿用[移频探测器 (1)](detector.md)、[短长度记录 (1)–(3)](record.md) 的设定和候选输入。另用 08 [光面荷的一阶图估计 (7)](../../../../20261211-ising-c4-08-even-spectrum/pencil/vanish.md) 及[剖面楔 (1)–(2)](../../../../20261211-ising-c4-08-even-spectrum/ward/profile.md)。$a,b$ 均为正零向动量，$Y=i\partial_k$，$2ab=M^2+k^2$。取内积第二槽线性。无须假设静止自旋紧性。

## 严格升频

令 $C,D$ 为有界算子，$C$ 及 $D\Omega$ 有共同的各阶平移导数上盖。取
$$
     H_q=b e^{iqY}\mu(e^{iqx}),\qquad
     z_i(b,Y)=g(b,Y)v_i,\qquad z_{i,q}=e^{iqY}z_i .
$$
$g$ 光滑且横支撑在固定紧段，在 $b\ge0$ 迅降，允许 $g(0,Y)\ne0$。$v_i$ 满足
$\|\mathbf1_{M\le L}v_i\|\le C(1+L)^\gamma$，$0<\gamma<1/2$。本节不要求短长度支撑，只须每个 $v_i$ 是普通向量，范数可随 $i$ 增长。若 $C^*$ 满足[探测器](detector.md#两种移频) 中的严格降频条件，则
$$
 \boxed{\quad
   \frac1Q\int_Q^{2Q}
       \big|\langle z_{i,q}, C H_q D\Omega\rangle\big|\,dq
                    \le C_{C,D,g}\, Q^{\gamma-1/2}\qquad(Q\ge2).
       \quad}                                                       \tag{1}
$$
对负档亦成立。不要求 $D$ 的纵向转移有符号。对任意一支 $C$ 在 $u=0$ 一侧有固定余量的有界局域元，只须先沿 $v$ 以 Schwartz 核涂抹，取严格正的 $b$ 转移窗，即适用于 (1)。

## 不把 $a$ 截断穿过移频

记 $w_q=H_qD\Omega$。按光面荷图估计和 $H_q$ 的底空间上盖，
$$
        \|w_q\|\le C_D,\qquad
        \|\sqrt a\,w_q\|\le C_D(1+|q|).
                                                                    \tag{2}
$$
该估计在实虚两部分分别使用。实剖面 $\ell$ 时一阶图所需两项是
$\|\ell\|_\infty\|b\sqrt a\,D\Omega\|$ 与
$\|\ell'\|_\infty\|\sqrt b\,D\Omega\|$，可直接对有界三角函数使用。

在 $z_i$ 端把 $b$ 限在 $B\le b<2B$，只须取 $B=2^j c,\ j\ge0$，因为 $C$ 提高 $b$ 至少 $c$。令对应窗为 $g_B$，以 $N_B$ 表其 $L^2(db\,dY/b)$ 范数。$N_B$ 在大 $B$ 比任意逆幂快降。$w_q$ 端将 $a$ 先取 $[0,Q^2]$，其余用 $[A/2,A]$，$A=2^jQ^2,\ j\ge1$。也以 $A=Q^2$ 编号首段。所得 $w_{q,A}$ 的范数至多 $C_D Q/\sqrt A$。

在第 $(B,A)$ 项，**源端只截内部质量** $M\le 4\sqrt{AB}$。该投影与 $Y$ 强对易。对应 $z_i$ 截断后范数至多
$C N_B(1+\sqrt{AB})^\gamma$。将 $C$ 移到源端，应用移频探测器及 $q$ 上的 Cauchy，得到该项的平均代价
$$
       C_D \frac Q{\sqrt A}\,Q^{-1/2}
           \sqrt{(1+2B)\,2B}\,N_B (1+\sqrt{AB})^\gamma .             \tag{3}
$$
这一步不需要 $w_{q,A}$ 对 $q$ 的任何正则性。因 $A$ 在 $Q^2$ 起步，先对 $A$ 作几何求和、再对 $B$ 求和即得 (1) 的右端。

余下 $M\asymp L$ 的每一档取 $L=2^j4\sqrt{AB}$ 为下端，$j\ge0$。由 $b\le2B$，在这枚源端的整档，移频后仍有
$$
                 a\ge L^2/(4B)\ge4A.
$$
故 $C$ 夹在此源端和 $w_{q,A}$ 之间的块范数至多 $C_n(4B/L^2)^n$，$n$ 可任意大。确实令 $T=L^2/(4B)$，把 $C$ 沿 $u$ 卷以尺度 $T^{-1}$、Fourier 支在 $(-T/2,T/2)$ 且在零附近为一的核。所得块严格为零，范数误差由 Taylor 和消矩给 $C_n T^{-n}$。该档源波本身范数至多 $C N_B(1+L)^\gamma$，故对 $L,A,B$ 求和后为任意预定逆幂小。证毕。

## 未滤波时的双楔公式

取有界局域、平移光滑的 $C,D$，分别在 $u<0<v$ 和 $u>0>v$ 中。允许各自沿 $v$ 作保持相应余量的平移。对任意固定 $q$，有
$$
                  H_q CD\Omega=C H_q D\Omega +D H_q C\Omega .
                                                                    \tag{4}
$$
事实上对非负光滑有界剖面 $f$，$\operatorname{Ad} e^{it H_f} C$ 在 $t\ge0$ 留在原楔，故与 $D$ 对易。于零点取单侧导数，$C,D$ 保持 $b$ 图，$\Omega$ 被 $H_f$ 消灭，得到 (4)。再用非负剖面线性组合还原 $e^{iqx}$。

此时若 $Q_{h_i}v_i=v_i$、$\|v_i\|\le C h_i^{-\gamma}$，则
$$
 \begin{aligned}
   \langle z_{i,q}, C H_q D\Omega+D H_q C\Omega\rangle
       &=\langle b z_i,CD\Omega\rangle+O_g(q^2 h_i^{2-\gamma}).
 \end{aligned}                                                       \tag{5}
$$
因为 $H_q^* z_{i,q}= b g\,\mu(e^{-iqx})v_i$，且
$|1-\mu(e^{-iqx})|\le q^2\Lambda^2/2$。$g(0,Y)\ne0$ 时先以 $b\ge e>0$ 截断 $z_{i,q}$ 并送 $e\downarrow0$。(4) 右端各项在 $\operatorname{Dom} E^{1/2}(1+b)^m$，$m$ 任意固定，由 (2) 用于 $b^jD\Omega$ 等及平移光滑性得到。左端测试各自的负图收敛由记录稿 (2) 同一积分，故 (5) 对该情形也成立。(1) 和 (5) 可取先送 $i\to\infty$ 后送 $Q\to\infty$，或取 $Q^2 h_i^{2-\gamma}\to0$。

**符号和限制。** (4)–(5) 在两个楔保持分离的开集里成立。(1) 的纵频截断一般不保持这份开集。因此不能把 (4) 直接用于全轴截过频的 $C,D$。若以 $C_t=\tau_{t e_v}C$ 读分布并用 $e^{it\gamma_C}$ 约定，(1) 消掉第一项的严格正 $\gamma_C$。第二项由同法消掉严格正 $\gamma_D$，且原先 $H_q$ 保持 $b$。当源有固定纵频 $B>0$ 时，形式上仅可能留下第一项 $\gamma_C\le0$ 与第二项 $\gamma_C\ge B$。解释为频谱条件时还须有相应分布极限，本页只给严格频窗上的上盖。
