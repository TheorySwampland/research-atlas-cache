# 保留两种参数协变时的横向发散

本页沿用 t13v [实时间磁网](../../20261211-ising-kac-fold/modular/energy.md)、[楔对偶和菱形网](../../20261211-ising-kac-fold/modular/wedge.md)与[中间因子](../../20261211-ising-kac-fold/modular/factor.md)的候选结论。记 $\mathcal W$ 为实时间磁网，$\mathcal A$ 为菱形内核网，两者在楔上相同。所有局域网和互信息均在一枚固定实际切线上取值。尺度参数的协变假设只对几何区域作出，不对真空态作出。

## 命题

写 $u=t-x,\ v=t+x$，横向为 $y$，$ds^2=du\,dv-dy^2$。令
$$
 W_a=\{u>a,\ v<0\},\qquad Z_b=\{u<0,\ v>b\},\qquad
 B_\lambda(u,v,y)=(\lambda u,\lambda^{-1}v,y).
$$
设 $L_a,R_b$ 是非空开区域，各自随正参数递减。要求存在 $c,d>0$ 使
$$
 L_a\subset W_{ca},\qquad R_b\subset Z_{db},
 \qquad L_a=aL_1,\quad R_b=bR_1,\qquad
 B_\lambda L_a=L_{\lambda a},\quad B_\lambda R_b=R_{b/\lambda}.
 \tag{1}
$$
取 $\mathcal L_a=\mathcal W(L_a),\ \mathcal R_b=\mathcal W(R_b)$。也可各自改为由紧含其中的全部菱形内核代数生成。则对 $0<a<A,\ b>0$，
$$
 \sup_{N\subset\mathcal R_b}
       \left[I(\mathcal L_a:N)-I(\mathcal L_A:N)\right]=+\infty .
 \tag{2}
$$
此处 $N$ 只取含单位的有限维矩阵因子。特别对 $L_a=W_a,\ R_b=Z_b$，还可将 (2) 中探针限为单个 $\mathcal A(Y)$，$\overline Y\subset Z_b$ 为有界因果菱形。因而 [Kudler-Flam 的二维互信息通量 (3.1)](https://arxiv.org/pdf/2610.40874#page=4) 在这里不能直接照搬。

## 类时包络

取 $(u_0,-w_0,y_0)\in L_1$，$u_0,w_0>0$。由 (1)，$L_1$ 在 $(u,v,y)\mapsto(u,\rho^2v,\rho y)$ 下不变，并在 $B_\lambda$ 作用下送入自身，只须 $\lambda\ge1$。于是对每个 $\rho>0$，曲线
$$
 h(s)=(e^su_0,-e^{-s}\rho^2w_0,\rho y_0),\qquad s\ge0,
$$
是 $L_1$ 内的未来类时曲线。任取 $z=(u,v,y)$ 满足 $u>u_0+y_0^2/w_0,\ v<0$。取充分大的 $\rho$，则
$$
 (u-u_0)(v+\rho^2w_0)>(y-\rho y_0)^2,\quad v+\rho^2w_0>0 .
$$
再固定 $\rho$，取充分大的 $s$，即有 $h(0)\ll z\ll h(s)$。在 Minkowski 空间中，严格类时折线可在转角处磨光或预留小段穿过 $z$，未来类时曲线随同端点曲线的线性插值保持未来类时。因此 $z$ 在 $L_1$ 的类时包络内。

用 [Strohmaier–Witten 定理 5.3 的延拓步骤](https://arxiv.org/pdf/2302.02709#page=28) 得 $C=u_0+y_0^2/w_0$ 和某个有限 $E>0$ 满足
$$
 \mathcal W(W_{Ca})\subset\mathcal L_a\subset\mathcal W(W_{ca}),
 \qquad
 \mathcal W(Z_{Eb})\subset\mathcal R_b\subset\mathcal W(Z_{db}).
 \tag{3}
$$
第二对交换 $u,v$。具体地，$\rho$ 和 $s$ 的论证对几何放大后的每个区域单独成立。这里只用磁网的类时管性质。另一种网夹在磁网与相应外楔代数之间，因而也满足 (3)。

为说明延拓步骤所需的正则性，可直接按该定理的证明作以下简化。若 $T$ 为有界算子，对紧能谱向量 $\xi,\eta$，分布
$$
 f\longmapsto \langle \xi,T\phi(f)\eta\rangle-
                         \langle\phi(\overline f)\xi,T\eta\rangle
$$
的 Fourier 支撑在正、负闭谱锥各加一个紧集的并中。这由平移谱定理和 t13v 的 [能量界 (2)–(3)](../../20261211-ising-kac-fold/modular/energy.md) 得到，可先把另一端也截在紧能谱再取温和分布极限。故每一项分别是相应开管内全纯函数的温和边值，解析波前不含类空余切方向。沿上述曲线的延拓与该定理证明中式 (8) 后的类时管传播完全相同，此处分布只有一个变量。若 $T$ 与区域磁网对易，分布在原区域为零，故在其类时包络为零。紧能谱向量是每个实窗闭包的核，因为谱截断在光滑能量域的全部图范数收敛。故配对的延拓给出与相应谱函数的对易。这里没有对一般楔交网主张类时管性质，也不要求时间片公理。

## 后退的楔和有限探针

固定 $\mathcal P=\mathcal W(W_0)$。有
$$
                     \bigcap_{s>0}\mathcal W(W_s)=\mathbb C1.
 \tag{4}
$$
事实上记左侧为 $\mathcal T$。它在所有沿 $u$ 的平移下不变。把表示限制于 $\overline{\mathcal T\Omega}$，真空对 $\mathcal T$ 循环分离，分离性来自 $\mathcal P$。平移在其上保真空并给自同构，因此与模群对易。同时沿 $u$ 平移的正能量性质给 [Borchers 的半侧平移关系](https://link.springer.com/article/10.1007/s00220-021-04046-6)，这迫使该限制上平移恒等。沿 $u$ 的平移生成元只有真空方向的核。由前向谱，除去零动量，其核只能落在一条零质量射线上。旋转协变与 Hilbert 空间可分排除了该射线的非零谱投影，零动量空间仅有真空，由聚簇性。因此 $\mathcal T\Omega\subset\mathbb C\Omega$，由分离性得 (4)。

取 $Y$ 为闭包在 $Z_{Eb}$ 内的小菱形，$N\subset\mathcal A(Y)$ 为有限矩阵因子。固定以其中心为心的零时方向菱形 $Q_R$，半径 $R$。令
$$
        \mathcal B_m=\mathcal W(W_{m})\vee\mathcal A(Q_m)' .
$$
充分大 $m$ 时 $N$ 与 $\mathcal B_m$ 对易。此递减列交为标量，因为任何固定 $s>0$ 的 $\mathcal W(W_s)'$ 由相反楔内有界菱形生成，任一这样的生成子从充分大的 $m$ 起与 $\mathcal B_m$ 对易。故交含于每个 $\mathcal W(W_s)$，再用 (4)。于是
$$
                  \lim_{m\to\infty} I(\mathcal B_m:N)=0 .          \tag{5}
$$
为验证 (5)，对 $N$ 的每个矩阵单位 $F$，正规泛函 $B\mapsto\omega(BF)-\omega(B)\omega(F)$ 在 $\mathcal B_m$ 的单位球上的范数趋零，由递减弱星紧集的交及正规性。固定矩阵阶数，联合态与边际乘积态的范数差因此趋零。此时互信息也趋零。确实在一方为 $k$ 阶矩阵时恒有 $I\le2\log k$。两态 $\omega_1,\omega_2$ 的距离若为 $2\delta$，用差的正负部构造共同混合态
$$
  (\omega_1+\delta\tau_1)/(1+\delta)
             =(\omega_2+\delta\tau_2)/(1+\delta).
$$
加上记录分支的两值经典标签，互信息链式法则说明每个混合态的互信息与加权均值之差至多 $2h_2(\delta/(1+\delta))$，$h_2$ 为二元熵。理由是标签与其余系统的互信息至多为标签熵的两倍，对条件项也如此。乘回 $1+\delta$，两个原互信息之差至多
$2\delta\log k+4(1+\delta)h_2(\delta/(1+\delta))$。这避免了对无限代数的熵连续性假设。

## 复制

在 $W_{Ca},Z_{Eb}$ 内各取一枚有正距的零时小菱形。两处非负非零窗的磁二点严格正，故其有界截断中存在相关的一对。稍放大第二菱形为 $Y$，仍严格含于 $Z_{Eb}$。由分裂性先在两个嵌套菱形之间取 I 型因子，再用递增的矩阵因子逼近，得到 $N\subset\mathcal A(Y)$ 使
$$
                  I(\mathcal W(W_{Ca}):N)=\eta>0 .
$$
取 $m$ 充分大使 (5) 的左项小于 $\eta/2$，再取 $A>a$ 使 $cA\ge m$。沿 $y$ 等距平移 $N$ 为任意多份 $N_i$，间隔大于 $4m$ 并足以使每份 $Y_i$ 与其余各 $Q_{m,j}$ 类空。它们在 $\mathcal R_b$ 中，两两对易，生成有限矩阵因子。令 $N_{<i}$ 为此前各份生成的因子。互信息链式法则在两端相减，给出
$$
\begin{aligned}
 &I(\mathcal L_a:\bigvee_{i=1}^{n}N_i)
             -I(\mathcal L_A:\bigvee_{i=1}^{n}N_i)\\
 &=\sum_{i=1}^{n}
   \left[I(\mathcal L_a\vee N_{<i}:N_i)
                    -I(\mathcal L_A\vee N_{<i}:N_i)\right]
 \ \ge\ n\eta/2 .
\end{aligned}                                                       \tag{6}
$$
每个正项至少为 $\eta$，由 (3) 的内楔。每个负项至多为 $\eta/2$，因为 $\mathcal L_A\vee N_{<i}$ 在第 $i$ 处平移后的 $\mathcal B_m$ 内。这里不需两个无限楔的乘积态存在。所有互信息至少一方为有限矩阵。

对任意 $\lambda>1$，若 $a$ 到 $\lambda a$ 的上确界有限，则把 $a$ 到 $\lambda^j a$ 的每一段按推进 $B_{\lambda^{-i}}$ 送回第一段，探针所在区域变为 $R_{\lambda^i b}\subset R_b$。故整个上确界至多为首段的 $j$ 倍。取 $j$ 足够大，与 (6) 矛盾。这证明 (2)。

对平行全楔，每个有限复制可装入 $Z_b$ 内的单一菱形。将圆心沿 $x$ 取到充分大的 $x_*$，半径取 $x_*-b-\epsilon$，$\epsilon>0$ 小于原来各菱形的光向余距，有限横向偏差引起的附加半径趋零。根据 [Kudler-Flam 引理 3](https://arxiv.org/pdf/2610.40874#page=6)，由矩阵因子换成该菱形时互信息差只会增加。这一步用该菱形在较大菱形中与左楔保持分裂及有限互信息，见 t13v 的[中间因子](../../20261211-ising-kac-fold/modular/factor.md)。

## 边界

(2) 的一般区域版本未要求所有 $N_i$ 能装入 $R_b$ 内的同一有界菱形。若只对物理上严格内含的单枚菱形取上确界，窄锥版本的最后一步没有证明。上式也不排除在有限距离上先作额外的局部减除。
