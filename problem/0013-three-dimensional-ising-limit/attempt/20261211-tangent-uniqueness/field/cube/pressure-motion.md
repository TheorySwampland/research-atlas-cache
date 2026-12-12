# 面压强伸缩的逐剂量下盖

承接[压强 (1)–(4)](pressure.md)。$f$ 为任一非负光滑紧支面源，$P(f)=\log E e^{X(f)}$，$m_x=DP(f)(x)$，$K(r)$ 为零场二点，$g(r)=\sqrt{K(r)}$，$f_s(x)=e^{-2s}f(e^{-s}x)$。使用 10 端[两反号腿 (3)–(6)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md)、[三标投影](../../../20261211-ising-c4-10-replica-coupling/tilt/probe.md)、[三标删图 (6)–(7)](../../../20261211-ising-c4-10-replica-coupling/tilt/triple.md)、[单标环带 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/marked.md)及 t13t [逐边压强式 (2)](../../../20261211-conformal-locality/choice/magnetic/pressure.md)。保留候选状态。

## 结论

对所有这些 $f$ 及任意实际磁切线、正场单位，有
$$
       \boxed{\qquad
        -\partial_s|_0 P(f_s)\asymp
                      P(f)\asymp D^2P(f)[f,f]\asymp\mathcal H(f).
          \qquad}                                                   \tag{1}
$$
其中 $\mathcal H(f)=DP(f)[f]-P(f)$，上盖已有 10 端[逐剂量比较 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/pressure.md)。写 $K_f^\perp(x,y)$ 为两枚法向反号腿在 $f$ 下的二点核，$r=|x-y|$，
$$
       -\partial_s|_0 P(f_s)
          =\frac12\iint r^2 f(x)f(y) K_f^\perp(x,y)\,dx\,dy ,
               \qquad K_0^\perp(x,y)=k(r)=-K'(r)/r .
$$
$k(r)\asymp K(r)/r^2$，由凸递减和滑动幂在两个方向各取割线。因而按[配对稿 (1)](pressure.md)，只须证明
$$
  \boxed{\qquad
          m_x+m_y\le c_0 g(r)
               \ \Longrightarrow\
          K_f^\perp(x,y)\ge \tfrac12 k(r)
        \qquad}                                                     \tag{2}
$$
对统一小 $c_0>0$ 及几乎处处互异点成立。

## 一个分离磁团

在镜面上的场 $V\ge0$ 与两标均相隔至少 $c l$，支在以一标为心的半径 $C l$ 内，$l>0$，$q=Q_X$。则
$$
       0\le 1-K_V^\perp(x,y)/k(r)
                               \le C' K(l)q(V)^2 .                 \tag{3}
$$
下盖由[反号根的单流删除](../../../20261211-conformal-locality/choice/magnetic/delete.md)。上盖只须处理 $g(l)q(V)$ 小于固定常数。在距 $V$ 及两标都有固定比例 $l$ 的反射对称分隔记录上，将 $\exp X(V)$ 除以其期望后投影，用[三标投影稿 (5) 后的奇偶代表](../../../20261211-ising-c4-10-replica-coupling/tilt/probe.md#小磁荷时的平方代价)。只留整体翻号的偶部，它与一之差 $W$ 的上确界至多 $C K(l)q(V)^2$。预测在与两法向腿的配对中精确，$E W=0$。

若 $l$ 至少为 $r$ 的固定小比例，先将两枚法向标 $Z_x,Z_y$ 分别投到 $c'r$ 小壳，范数各至多 $C g(r)/r$，小壳避开 $W$，故 $|E W Z_xZ_y|\le C k(r)\|W\|_\infty$。若 $l\ll r$ 且靠近 $x$，则先在尺度 $l$ 将 $W Z_x$ 投到共同壳。该项在平面反射下为奇、翻号亦奇，范数至多 $C\|W\|_\infty g(l)/l$。由[镜奇投影 (2)](../../defect/mirror-rank.md)传到 $r$ 的固定小倍，范数至多 $C\|W\|_\infty g(r)/r$，再与 $Z_y$ 配对。靠近 $y$ 同理。得 (3)。

## 远场的代价

若 $V$ 在两标周围 $L r$ 以外，$L$ 充分大，则
$$
          0\le 1-K_V^\perp(x,y)/k(r)\le C L^{-\gamma}.              \tag{4}
$$
上节在尺度 $c'r$ 分开预测的两个法向标乘积为有界偶读数，范数至多 $C k(r)$。直接与 $\exp X(V)$ 的归一权用[偶混合 (2)–(3)](../../thermal/even.md)，即得 (4)。这里不需控制远场总量。两个法向标都以正高度先作反号半差再除高度，在高度充分小于对应投影尺度时上盖一致，可按[三标投影稿的投影规则](../../../20261211-ising-c4-10-replica-coupling/tilt/probe.md#投影规则)取极限。

## 接合

令 $d(z)=\min(|z-x|,|z-y|)$。取近区 $H=\{d<Lr\}$、中间带 $V=\{Lr\le d<2Lr\}$、远区 $O=\{d\ge2Lr\}$，同名表示 $f$ 的对应限制。记
$\mathcal D(f)=1-K_f^\perp(x,y)/k(r)$。对反号根的删图 $D$，
$$
         \mathcal D(f)=E_D[1-\exp(-A_D(f))],
                           \qquad A_D(f)=P_G(f)-P_D(f),
$$
在有限图的固定正高度先用此式，最后传极限。按[环带接合 (6)–(7)](../../../20261211-ising-c4-10-replica-coupling/tilt/triple.md)，
$$
   \mathcal D(f)\le\mathcal D(H+V)+\mathcal D(V+O)
                        + P_G(H+O)-P_G(H)-P_G(O).                 \tag{5}
$$
事实上弱图的两组压强混差非负，强图上可由 GHS 撤掉中间带，剩下 $-A_D(V)\le0$ 也可丢去。将指数损失按各非负项上盖。

固定 $L$ 后按 $d$ 的二幂档 $l$ 对近区及中间带作 (5) 的多段接合。由同一环带接合式，只有相邻两档的 $\mathcal D$ 之和及相隔两档以上的压强交叉项。相邻两档的并分成距各标至少 $c l$ 的一组或两组，每个分量在一枚半径 $C l$ 的盘内。若分两组，其距离至少 $c l$。分别用 (3)，组间混差用[删图稿 (6)](../../../20261211-ising-c4-10-replica-coupling/tilt/triple.md)支付。若写 $f_l=f\mathbf1_{\{l\le d<2l\}}$，则
$$
       \mathcal D(H+V)\le C\sum_{l\le 2Lr} K(l)q(f_l)^2 .
$$
不同档的交叉项已用 $g(l')/g(l)\le C(l/l')^a$ 对 $l'>l$ 求和。可将二幂原点选为 $Lr$。每档再分成离 $x$ 或离 $y$ 较近的部分，分别是对应标记的单点环带子源。由[单点环带 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/marked.md)，
$$
       \sum_{l\le 2Lr} K(l)q(f_l)\le C(m_x+m_y),\qquad
       \mathcal D(H+V)\le C (m_x+m_y)^2/K(2Lr).
$$
任意固定起始档的环带和至多是普通二幂和的固定倍，由每档至多重叠两档及 GHS 次可加性。

(5) 第二项用 (4)。第三项将 $O$ 分成 $l\ge2Lr$ 的档。$H$ 直径 $O(Lr)$，与第 $l$ 档相距至少 $l/2$。由压强交叉项上盖及 $q(f_l)\le C/g(l)$，
$$
   P_G(H+O)-P_G(H)-P_G(O)
          \le C q(H)\sum_{l\ge2Lr}K(l)q(f_l)
          \le C g(Lr)q(H)
          \le C(m_x+m_y)/g(Lr).
$$
故
$$
       \mathcal D(f)\le C\left[
        L^{-\gamma}+\frac{m_x+m_y}{g(Lr)}
                      +\frac{(m_x+m_y)^2}{K(Lr)}\right] .
$$
先固定 $L$ 使首项小于 $1/4$，再取 $c_0$ 小使其余两项总和小于 $1/4$，即得 (2)。若两点磁化相对于 $g(r)$ 趋于零，令 $L$ 为该比值倒数的充分小正幂，还给趋于一的幂误差。

环带可先固定内截断与互离标记紧集。对 $d<\epsilon$ 的余下极内源 $W$，完整图及任何删图中对数配分的变化绝对值至多 $\int W(K*f)$，先用格版本，再用 $f$ 有界及面内 $K$ 可积令其趋零。固定标记后分组及法向腿的顺序同[三标删图的极限顺序](../../../20261211-ising-c4-10-replica-coupling/tilt/triple.md#极限顺序)，不需要一份唯一的连续删图。至此得 (1)。该结论尚未传至远端磁荷的一次导数，不能对两侧上盖按远端场求导。
