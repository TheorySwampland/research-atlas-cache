# 磁荷损失本身的相对精度

固定三维最近邻、精确临界、零场无限自由态的实际磁切线 $X$，可乘正倍数。非负有界紧支密度 $h$，$m=\int h$，记
$$
     Q=Q_X(h),\quad V=V_X(h),\quad
       L(h)=m-Q,\qquad L_*(h)=m-V .
$$
采用[相对变分 (9)](value.md)及[三次能量的变分稿 (1)][value]。另用 09 端的[四阶上盖 (5)][dosage]和[同根稿 (6)][pair]，以及下述六点输入。结论是当所有球局部磁荷小量 $e_X(h)\to0$ 时，
$$
      \boxed{\quad |Q-V|=o\big(\min\{Q,m-Q\}\big).\quad}           \tag{1}
$$
允许改变密度、支撑、单位和实际切线。特别可检验剂量很弱或损失集中在总质量中极小一部分的输入。零源按精确等号处理。

## 按两枚输入的远近选配对

对任一非负源 $H$ 及增量 $v$，定义以观察点 $x$ 为心、$r_j=2^j$ 的量
$$
       u_j(H;x)=g(r_j)Q_X(H_{B_{r_j}(x)}),\quad
       a_j(v;x)=g(r_j)\int_{B_{r_j}(x)}v,\quad
       U_H(x)=\sum_j u_j(H;x)^2,\quad P_v(x)=\sum_j a_j(v;x)^2 .
$$
$g(r)^2=K_X(r)$。下式不要求小局部荷，
$$
    \boxed{\quad
       0\le -D b_X(H;x)[v]
             \le C\sum_j a_j(v;x)u_j(H;x)
             \le C\sqrt{P_v(x) U_H(x)}.\quad}                      \tag{2}
$$

先在原格取有限源，观察站为 $x$，远站为 $z$。第三阶累积量 $-\kappa_3(x,z,v)$ 在零场为零。沿 $s H$ 积它的导数，[四阶上盖 (5)][dosage]给每个 $i,j$ 上
$$
 -\kappa_4^{s H}(x,z,i,j)\le
      2\min\{\Gamma_{zj}^{sH}G_{xi},\ \Gamma_{xj}^{sH}G_{zi}\}.
$$
这里 $i$ 带 $v$，$j$ 带 $H$。每项都除以 $G(0,z)$ 后送远。

* 若 $j$ 至 $x$ 不远于 $i$ 至 $x$，用第一项。固定 $i$ 在半径 $r$ 的二幂环，$G_{xi}\le C g(r)^2$。全部这样的 $j$ 在 $s$ 积分后给不超过 $Q_X(H_{B_{2r}(x)})$ 的磁荷分配质量。
* 若 $j$ 更远，用第二项。固定 $j$ 所在二幂环，$i$ 在对应累积球内。沿 $s$ 积 $\Gamma_{xj}^{sH}H_j$ 在该环的和，由 GHS 至多为单环在 $x$ 的磁化，故由[单环上盖][annulus]至多 $C g(r)^2Q_X(H_{B_{2r}(x)})$。

这里用切线记号叙述格上同名读数。原格可从含本站的最小环开始，本站的贡献用 $G_{xx}=1$，累积球取固定扩张。沿实现列将物理二幂环按格胞赋值，固定正宽度段用[定点传递][point]和求导的有限标记版本。近端尾用密度有界及滑动幂，含本站的一格费用趋零，远端尾用总质量。按倍增、指标平移即得 (2)。同样可先沿 $v$ 方向作实区间积分，再传递梯度差并缩短区间，避免交换点态导数极限。

另一侧需要
$$
       b_X(H;x)\le \exp(-c U_H(x)),\qquad
       \int h(x)\min(1,U_h(x))\,dx\le C L(h).                    \tag{3}
$$
第一式由[同根稿 (6)][pair]对单环荷的平方和下盖，累积球荷的平方和用次可加性及指数衰减卷积控制。可先只取有限段，原格撤去本站后传递各固定环荷。第二式因 GHS 给 $Q_X(tH)\ge t Q_X(H)$（$0<t<1$），把第一式在 $1/2\le t\le1$ 积分即可。

## 高势和低势的分离

取小 $0<\epsilon<1/4$，分成
$$
           w=h\mathbf1_{\{U_h>\epsilon\}},\qquad v=h-w.
$$
有 $P_v\le C\epsilon$ 在全空间成立。先在每个球 $D=B_l(x)$ 上，只看 $v_D$ 的输入。由[同根损失上盖 (3)][ledger]，$1-b_X(v_D;y)\le C U_h(y)\le C\epsilon$ 在 $v_D$ 几乎处处成立。该上盖用单环荷平方和，单环荷不超过累积球荷。故 $Q_X(v_D)\ge(1-C\epsilon)\int_D v$，所有球都如此，给出所需 $P_v\le C\epsilon$ 在 $v$ 的活跃点成立。再将任一中心移到最近支撑点，球半径扩为固定倍。若最近点非典型，用接近它的典型点及每个固定半径的球质量连续性，先取有限层即可。

对 $0\le s,t\le1$，有 $U_{s w+t v}\le U_h$ 且 $U_{s w+t v}\le 2U_{s w}+C\epsilon$。对 (2) 沿 $t v$ 积分，再用 (3) 得
$$
 \begin{aligned}
  0&\le b_X(sw;x)-b_X(sw+v;x)\\
   &\le \min\left\{ C\sqrt{\epsilon U_h(x)},\ 
              C\sqrt{\epsilon(U_{s w}(x)+\epsilon)},\\
                                     e^{-c U_{s w}(x)}\right\}\\
   &\le C\sqrt{\epsilon\log(1/\epsilon)}\,
                           \sqrt{\min(1,U_h(x))}.
 \end{aligned}
$$
末步在 $U_h\ge1$ 时按 $U_{sw}$ 是否大于 $C_0\log(1/\epsilon)$ 分。乘 $w$ 再沿 $s$ 积分，记 $m_w=\int w$，由 Cauchy 及 (3)，
$$
    0\le L(h)-L(w)-L(v)
             \le C\sqrt{\epsilon\log(1/\epsilon)\,m_w L(h)} .       \tag{4}
$$

## 变分能量的同类估计

以 $A=A_X$ 表三次型，$z_u$ 表给定 $u$ 的极大质量。由[变分公式 (1)][value]
$$
 L_*(u)=\int u\,[1-3r/2+r^3/2]+A(z_u),\qquad
                     r=z_u/u\in[0,1].
$$
故 $A(z_u)\le L_*(u)$。因 $w,v$ 支撑不交，将 $z_h$ 分别限制到两侧给 $L_*(h)\ge L_*(w)+L_*(v)$。反向试用 $z_w+z_v$，额外代价只是三次交叉项。由[三点势 (2)][potential]和球层展开，
$$
 \begin{aligned}
  0\le L_*(h)-L_*(w)-L_*(v)
    &\le C\int z_w\,(P_v+\sqrt{P_v P_{z_w}})\\
    &\le C\epsilon m_w+C\sqrt{\epsilon m_w L_*(h)} .              \tag{5}
 \end{aligned}
$$
这里用了 $\int z_w P_{z_w}\asymp A(z_w)$。

低势部分两种损失都以 $A(v)$ 为主项，
$$
                 L(v),\ L_*(v)=(1+O(\epsilon))A(v).               \tag{6}
$$
变分侧只需 $z_v\ge (1-C\epsilon)v$，由 $DA(z_v)\le DA(v)\le C P_v$ 和[变分公式 (1)][value]。上盖直接试用 $v$。真实侧按[正谱 (3)][spectral]有
$0\le A(v)-L(v)\le [t^5]Q_X(t v)$。最后一项由[六点上盖 (1)][six]至多 $C\int v P_v^2\le C\epsilon A(v)$。可测密度的版本由有界逼近与单份固定支撑的矩传递取得。

## 选择门槛

置 $D=L(h)+L_*(h)$。对非零源 $D>0$，且
$$
     \sum_{k\ge3}2^{-k}m_{h\mathbf1_{\{U_h>2^{-k}\}}}
                                             \le C D
$$
由 (3) 及几何级数。给定任意 $\eta>0$，先取充分大 $k_0$，再取有限 $k_1$ 使 $\sum_{k_0}^{k_1}1/k>C/\eta$。必有 $k_0\le k\le k_1$，在 $\epsilon=2^{-k}$ 下
$$
                        \epsilon\log(1/\epsilon)m_w\le\eta D .
$$
对该份 $w$ 用[相对变分 (9)](value.md)，得 $|L(w)-L_*(w)|=o(1)m_w=o_\eta(D)$，因为 $k_1$ 固定且 $m_w\le C2^{k_1}D$。由 (4)–(6)，再送 $\eta\downarrow0$ 和 $k_0\to\infty$，即 $|L(h)-L_*(h)|=o(D)$。合并相对磁荷公式得 (1)。

## 每份子源的梯度损失

还可将[两表传递 (1)](transfer.md)的右端单位 $Q_X(v)$ 换成 $\min(Q_X(v),L(v))$。沿用其证明，变分式试算时把 $w_v$ 乘以 $1+\eta a$，与输入同步改变。这样局部积分的两项都精确线性，只需估计 $A((1+\eta a)w_v)$ 的二次余量，它至多 $C\eta^2 A(w_v)\le C\eta^2 L_*(v)$。一阶项因 $w_v$ 的驻点方程恰是 $\int v a(w_v/v)^3$。真实值的误差用 (1)，$L((1+\eta a)v)\le L(2v)\le8L(v)$ 由[正谱 (3)][spectral]的积分表示及损失单调性。取 $\eta$ 为统一相对误差的平方根即可。

[dosage]: ../../20261211-ising-c4-09/dosage.md
[pair]: ../../20261211-ising-c4-09/cosine/pairloss.md
[point]: ../extremal/point.md
[annulus]: ../../20261211-ising-c4-09/annulus.md
[value]: ../../20261211-ising-c4-09/deform/value.md
[ledger]: ../../20261211-ising-c4-09/cosine/ledger.md
[potential]: ../../20261211-ising-c4-09/deform/right.md
[spectral]: ../../20261211-ising-c4-09/polar/deficit.md
[six]: ../../20261211-tangent-uniqueness/field/wedge/six.md

## 有响应下盖时的等量严格比较

取 $Y=X(k\cdot)$，固定 $k>1$，保持相同场单位。若有 $\delta>0$ 使 $b_Y(h;x)\ge\delta$ 在 $h\,dx$ 几乎处处，当 $e_Y(h)$ 充分小时对每个 $0\le v\le h$ 同时有
$$
     \boxed{\quad
        L_X(v)\ge (1+\eta)L_Y(v),\qquad
         Q_Y(v)-Q_X(v)\ge \eta L_Y(v).
      \quad}                                                        \tag{7}
$$
$\eta>0$ 和小量门槛可依赖 $k,\delta$。这也给 $t L_X(v/t)\ge(1+\eta)L_Y(v)$ 对全部 $0<t\le1$ 成立，因为沿正射线的损失凸，零处为零。后一式不需要 $v/t$ 仍弱。

证明如下。在 $Y$ 侧 GHS 给每个子源的荷至少为质量乘 $\delta$。又由 (3)，$U_h^Y$ 在活跃点有上盖 $C\log(1/\delta)$。故 $P_h^Y\le C_\delta$，先在活跃点得到，再按最近支撑点论证。$K_X,K_Y$ 双向可比，故 $P_v^X\le C_{k,\delta}$，$e_X(v)\le C_{k,\delta} e_Y(h)$ 亦由质量上盖成立。

取 $A=A_X$，$z$ 为 $v$ 在 $X$ 的极大质量。若 $v$ 非零，有
$$
       m(v-z)\le \tfrac23 DA(z)[v]
                       \le 2A(z)^{2/3}A(v)^{1/3}.
$$
第一步由 $z/v=\sqrt{(1-2DA(z)/3)_+}$。第二步由 $A$ 在非负锥凸，故其次水平集的闵可夫斯基泛函 $A^{1/3}$ 凸，非负方向求导即可。再由三次核非负和 $P_v^X$ 上盖，
$$
       A(v)-A(z)\le DA(v)[v-z]
                            \le C_{k,\delta} m(v-z).
$$
合并给 $A(z)\ge c_{k,\delta} A(v)$。由[三边比较][stretch]，$A_X\ge(1+\tau)A_Y$，$\tau>0$ 一致。用 $z$ 试算 $Y$ 的损失极小值，
$$
    L_{*,X}(v)-L_{*,Y}(v)\ge \frac{\tau}{1+\tau} A_X(z)
                                      \ge c'_{k,\delta} A_X(v).
$$
两份变分损失均至多 $A_X(v)$，由 (1) 保留严格余量即证 (7)。

[第一枚强球](ball.md)所用的 09 端近极大列若满足全部活跃点的 $Y$ 梯度下盖，且 $Y$ 正是 $X(k\cdot)$，则 (7) 对所有足够细球内任意子源同时适用，门槛不依单个球。这里可由该稿 (2) 直接保证 $e_Y$ 小；(4) 另外允许在 $X$ 侧的强剂量上调用 (1)。此处的严格方向约束非归一磁荷和质量损失，未将 (7) 对源作一次微分，也未将小球各自的结果直接相加。

[stretch]: ../../20261211-ising-c4-09/cosine/stretch.md
