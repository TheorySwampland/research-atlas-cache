# 按实磁荷分割复源

这里用四态钟模型的逐键模序，见[角域稿](../wedge/README.md)。另用 09 端[实源变分界](../../../20261211-ising-c4-09/envelope.md)所列候选输入。对每个 $\theta<\pi/6$，可把[先前的比较](order.md)从 $t<1/2$ 加强到 $t<1/\sqrt3$，也可逐点比较局部磁化。以下在原格为有限支撑窗，在实际切线为有界紧支体窗。

## 相位与局部增量

用 $m(z)$ 表非负组合的有限图磁化，$L=Dm(0)$，$L_i=L(e_i)$。设 $z=h+\mathrm i v$，$h\ge0$，$|v|\le \tan\theta\,h$，记 $m(h)$ 为实磁化。存在 $c_\theta>0$ 使
$$
 \boxed{\qquad
     \Re\{(1+\mathrm i u)\partial_i m(z)\}
      \le L_i-c_\theta\big[L_i-\partial_i m(h)\big],
            \qquad |u|\le\tan\theta,\quad\theta<\pi/6 .
          \qquad}                                                    \tag{1}
$$
确实，$R_i=L_i-\partial_i m$ 由[协方差删根式 (2)](../../../20261211-conformal-locality/choice/magnetic/delete.md)是 $1-(Z_D/Z_G)^2$ 的正组合，配分用各自的零场归一。故在逐点 $\pi/4$ 角域内有非负实部。取 $f=h/\cos\theta$，$f_\pm=(f\pm v/\sin\theta)/2$。函数
$$
             w\longmapsto
       R_i(\sqrt w\, f_+ + f_-/\sqrt w)
$$
在右半平面全纯，实部非负，正轴上取实值。用[圆盘表示 (3)](curve.md)的同一核，$w=e^{2\mathrm i\theta}$ 处有
$$
        |\Im R_i(z)|\le\tan(2\theta)\Re R_i(z),\qquad
        \Re R_i(z)\ge\cos(2\theta) R_i(f)\ge\cos(2\theta)R_i(h).
$$
末步用 GHS。故 (1) 可取 $c_\theta=\cos(3\theta)/\cos\theta$。零角直接取一。

再用[反向转动 (3)](curve.md)于 $m$ 得
$\Re m(z)\le(\cos\theta)^{-1}m(f)\le(\cos\theta)^{-2}m(h)$。设 $A,B$ 任意分割源的支撑，下标表示限制。先放入 $B$，再沿 $z_B+s z_A$ 对 $0\le s\le1$ 积 (1)，用 GHS 从实场的导数去掉 $B$，得到
$$
     \Re m(z)\le C_0 m(h_B)+L(h_A)-c_\theta D(h_A),
     \quad C_0=\sec^2\theta,\quad D(w)=L(w)-m(w).                     \tag{2}
$$
这一步无需复协方差的实部非负，亦无需对每站的模作可积上盖。

## 一次集合最小化

以下在原格的有限站集 $I=\{i:h_i>0\}$。$m$ 取单站磁化 $m_x$ 或远端磁荷 $Q$。前项 $L_i=G(x,i)>0$ 或 $L_i=1$。由自由耗尽及远端极限可使用 (2)。取 $C_1=C_0+1$，并在所有 $B\subset I$ 上最小化
$$
             C_1 m(h_B)+L(h_{I\setminus B}) .
$$
写 $A=I\setminus B$。存在 $0\le w\le h$ 满足
$$
    w_A=h_A,\qquad L(w_B)=C_1 m(h_B),\qquad
    L(w_S)\le C_1 m(h_S)\quad(S\subset I).                            \tag{3}
$$
证明如下。记 $r(S)=C_1 m(h_S)$，由 FKG 和 GHS 它单调、次模且 $r(\varnothing)=0$。在 $0\le y_i\le L_i h_i,\ y(S)\le r(S)$ 下使 $y(I)$ 最大。任意未饱和坐标必在某个取等集 $y(S)=r(S)$ 中，否则可略增。由次模性，两取等集的并仍取等。取全部取等集的并 $B'$，有 $y(I)=r(B')+L(h_{I\setminus B'})$。而任意分割均给 $y(I)$ 上盖，故最小分割 $B$ 也取等，令 $w_i=y_i/L_i$ 即可。这是有限集上的证明。

写
$$
                 U=m(h_B)+D(h_A).
$$
于是 (2) 变成 $\Re m(z)\le L(w)-c_\theta U$。$U$ 还控制实强度导数，
$$
    \tfrac38\big(m(h)-Dm(h)[h]\big)
      \le 2m(h/2)-m(h)
      \le 2m(h_B)+D(h_A)\le 2U .                                   \tag{4}
$$
第一步按[实包络 (2)](../../../20261211-ising-c4-10-replica-coupling/tilt/envelope.md)的射线计算，第二步用次可加、单调及 $2m(h_A/2)\le L(h_A)$。

## 能量代价

令 $T$ 为[实源变分界 (1)](../../../20261211-ising-c4-09/envelope.md)的三配对最小积能量 $T_{G,x}$。远端磁荷情形取[直径能量](../../../20261211-scale-rigidity/capacity/energy.md) $\mathcal E$。则
$$
                              T(w)\le C U .                         \tag{5}
$$
局部情形按该变分稿的 (3)–(7)，记 $A_j,B_j$ 为 $A,B$ 在第 $j$ 环的部分。对任一环内子集 $S$，由 (3)、$G(x,i)\asymp q_j$、[单环上盖 (1)](../../../20261211-ising-c4-09/annulus.md) 得
$$
         |w_S|\le C Q(h_S)\le C Q(+\infty\,\mathbf1_S).
$$
故所引 (7) 仍成立，对每环内 $u\le w$ 有 $\mathcal E(u)\le C|u|$，首根倒数 $F(u)\le C$。于是
$$
 \begin{aligned}
       \sum_j q_j\mathcal E(w_{B_j})&\le C L(w_B)\le C m(h_B),\\
       \sum_j q_j\mathcal E(w_{A_j})&\le C\sum_j D(h_{A_j})
                                             \le C D(h_A).
 \end{aligned}
$$
第二行用该稿 (4)、$w_A=h_A$ 和损失超可加。能量的准次可加及定位式 (3) 给 (5)。所有常数对 $x$ 一致。故将局部式除以 $G(0,x)$ 送远也得磁荷情形，在固定有限站集上对 $A,B,w$ 取子列即可。此时三配对最小积除以远二点趋于三标两两二点的最小值，与直径能量可比。

结合 (2)–(5) 和实磁化下界，可取只依模型和 $\theta$ 的 $c,C>0$ 使
$$
 \boxed{\quad
   \sup_{0\le\nu\le h}\{L(\nu)-C T(\nu)\}
       \le \Re m(z)
       \le \sup_{0\le\nu\le h}\{L(\nu)-c T(\nu)\}
                           -c\big(m(h)-Dm(h)[h]\big).
          \quad}                                                    \tag{6}
$$
左侧另用 [09 端任意虚部下盖](../../../20261211-ising-c4-09/coefficient/minimum.md)。右侧的可行权正是 (3)。$c$ 变小时同时保留两项。

## 切线比较

沿格胞极限，局部实源导数的传递沿用[09 端小剂量稿](../../../20261211-ising-c4-09/dosage.md#向切线传递权)。局部复磁化可先在原格对每个观测站使用 (6) 上游的可行权，再作紧支均匀有界源的弱极限。固定非负光滑紧支体测试上积分的极限由复指数矩及 Hurwitz 唯一确定。为免未证的复源点态正则性，具体按如下处理。取任意选定收敛列上的 $x_n\to x$。可行权密度 $\nu_n\le h$ 有弱收敛子列，实项由前引传递和一次项一致可积、非负三次项的截断得到。故逐点上极限由 (6) 右侧上盖。其上确界可只在 $h$ 乘可数稠密的连续 $[0,1]$ 值函数族中取，因每个固定 $x$ 的两核在撑集上可积。实部在零与 $(\sec\theta)^2 L(h)$ 之间一致有界，按格胞常值延拓作反向 Fatou 即得几乎处处上界。下界用实磁化与任意虚部比较。远端按实包络同一格胞步骤及 (4) 传递。

因此在[固定角度比较 (1)](order.md)可取任何 $t<1/\sqrt3$。对单站磁化，令 $k=\sup_r K_X(r)/K_Y(r)$，$l=\sup_r K_Y(r)/K_X(r)$ 均有限，$\eta>0$ 满足 $C k l^2\eta^2\le c$。则
$$
 \sup_{h,p,v,v'}\frac{\Re E^X_{h+\mathrm i v} X(p)}
                       {\Re E^Y_{\eta(h+\mathrm i v')}Y(p)}
                           =\frac{k}{\eta},                          \tag{7}
$$
上确界取非零非负光滑紧支体源 $h,p$，$|v|,|v'|\le h\tan\theta$。确实一次项比较因子 $k$，$Y$ 的三次代价至多 $X$ 的 $l^2$ 倍，取 $\eta\nu$ 作下界即可。反向只用实轴小源和相隔两枚收缩窗。等号是上确界，未证明有限剂量出现等号。$\theta=\pi/6$ 时 (1) 的 $c_\theta$ 退化，(6) 的正三次惩罚一般不再成立。
