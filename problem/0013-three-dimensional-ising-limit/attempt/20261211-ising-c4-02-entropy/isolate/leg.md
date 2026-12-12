# 反向移动一枚磁腿时的动量份额与近端相位

ising-02（t17d），Lacia。三维最近邻单位耦合、精确临界、零场、无限体积自由态，任一单位轴距二点为一的实际磁切线 $X$。候选稿。使用 t16w [磁点型 (1)–(4)](../../20261211-conformal-locality/shellflux/point.md)（`a14442a3`）、[单磁质量及余弦支撑 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)（`bb97a01b`）、[两点位移 (1)、(3)](../../20261211-conformal-locality/shellflux/shift.md)及[双磁波 (2)](../../20261211-conformal-locality/shellflux/pair.md)（`f71d2cad`），本端[内部型 (1)–(3)](../review/internal.md)和 07 [单纤维支撑](../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md)（`55a268a6`）及各自前提。取磁滑动上幂 $\beta<3/4$。本文检验一个与[端点角谱](../front/mode.md)不同的配对，外面多了一枚反向动量滤波。

## 配对

用 $2\,du\,dv-dy^2$，磁波相位为 $au+bv-ky$，$2ab=M^2+k^2$，以 $b>0$ 为外动量，$Y=i\partial_k$。有正距的横窗为 $I<J$。第一枚磁点在 $(0,0,y)$，$y\in I$，记其型为 $\Phi_y$。第二枚磁点先在 $(0,0,z)$，$z\in J$，用 $h(z)$ 涂抹，$h\in C_c^\infty(J)$。给第二枚磁腿单独施加
$$
                       F(\sqrt{2a_z}/R),\qquad R\ge2 ,
$$
其中 $F$ 为偶 Schwartz 函数，$a_z$ 是单腿的 $u$ 动量。相应单磁波记为 $W_{R,h}$，在 $b_z>0$ 的标架中其表达为
$$
    W_{R,h}(b_z,k_z)=\widehat h(k_z) J_X\left[
           F\!\left(\frac{\sqrt{N^2+k_z^2}}{R\sqrt{b_z}}\right)\right].
                                                                    \tag{1}
$$
$N$ 是磁输入质量。常数沿用单磁波规范，外测度同一换元。$Y_z=i\partial_{k_z}$。该波的 $b_z$ 大端并不截断，下面给出在所用配对中先截断再解限的方法。给定 $\eta\in C_c^\infty(I\times J)$，将 $h$ 换成 $h_y=\eta(y,\cdot)$。记
$$
 \mathcal L_R(\xi;\eta,F)=
        \int_I\Phi_y(\xi,W_{R,h_y})\,dy .
$$
第一槽反线性，第二槽线性。输出 $\xi$ 限在 $b_-\le b\le b_+$，$0<b_-<b_+<\infty$，并在 $a$ 半阶图内。沿用 t16w 点型的 $\mathcal D=\operatorname{Dom}((1+a+b)^{1/2}(1+b)^{1/2})$。在该 $b$ 带输出属于 $\mathcal D$。

**在反向标架的同一量。** 令 $a$ 作外动量，$P'$ 为该标架内取位置剖面在 $I$ 邻域为零、$J$ 邻域为一的读数，剖面在 $[0,1]$ 取值。$b$ 标架的 $\xi$ 先按 $a=(k^2+M^2)/(2b)$ 换元再施以换轴 $\mathscr R(k)$。则 $\mathcal L_R$ 是换轴后的 $\xi$ 与如下反向波的物理配对，
$$
 \boxed{\qquad
           \Psi_R(a)=F\!\left(\frac{\sqrt{2aP'}}{R}\right)
                                                   \zeta_\eta .
        \qquad}                                                     \tag{2}
$$
按 t16w 的对应支撑，$P'$ 作用在该核上时可换成反向横质心与端点之差除以 $z-y$。此处 $F(\sqrt{2aP'}/R)$ 位于换轴**之前**的反向波上。没有将外动量 $a$ 与 $b$ 标架上的位置剖面对易。等式先按紧能带读，扩大能带时由本页配对的图连续性定义。

## 可直接使用的支撑

固定 $I_*\supset\overline I$，开且有界，离 $J$ 有正距。记 $\Lambda$ 为真内部长度，$\Lambda_z$ 为单腿的同一读数。假设输出 $\xi$ 还支在
$$
               Y\in I_*,\qquad \Lambda\le L/R .
$$
若 $\widehat F$ 支在 $[-T,T]$，$L,T\ge1$，则在上述型中只须保留
$$
 \boxed{\quad
        b_z\le A/R^2,\qquad
        |Y-y|\le A/R^2,\qquad A=C(1+L^2+T^2).
   \quad}                                                           \tag{3}
$$
第一项可在 $W_{R,h_y}$ 上直接作谱截断。第二项的意思是在第一槽乘任意光滑窗，在所示区间稍外已开始取一并覆盖此区间，则配对不变。常数依赖横窗和外 $b$ 带。所需位置窗可依赖积分变量 $y$。没有将磁点型当作普通有界算子。

### 单腿支撑

对每个固定 $b_z>0$，(1) 在交换的 $\Lambda_z,Y_z$ 谱上支于
$$
       \Lambda_z^2+\operatorname{dist}(Y_z,\operatorname{supp} h)^2
                \le T^2/(R^2 b_z).                                 \tag{4}
$$
确实函数 $(N,k_z)\mapsto F(\sqrt{N^2+k_z^2}/q)$，$q=R\sqrt{b_z}$，为二元 Schwartz 函数，其 Fourier 变换支在半径 $T/q$ 的圆盘。由偶性写成 $\cos(t\sqrt{N^2+k_z^2})$ 于 $|t|\le T/q$ 的叠加，使用二维波动的有限传播。这个支撑也可先对支于小球的光滑近似单位作初值、零初速，在向外以单位速度扩大的球外积分波动能量。边界项非正，外部能量恒零，再让初始小球缩至点即得。对 $k_z$ 反演并乘入 $h$ 的卷积，固定 $Y_z$ 后对剩下的 $N$ 用磁余弦支撑，就得到 (4)。

### 传过近端磁点

令 $\chi\in C_c^\infty$ 在 $I_*$ 邻域恒一，在 $J$ 邻域恒零，$0\le\chi\le1$。用 $H_\perp=bG_{1-\chi}$，$G_f=\int f(Y+x)p(dx)$，$p$ 是内部位置概率，均值零、方差 $\Lambda^2$。令 $\Delta_y=b(Y-y)$。对 $D=H_\perp$ 或 $\Delta_y$ 均有
$$
               \Phi_y(\psi(D)^*\xi,W)
                       =\Phi_y(\xi,\psi(D) W)
                                      \quad(\psi\in C_c^\infty).
                                                                    \tag{5}
$$
第一种 $D$ 用磁点共轭 (1)，因剖面在 $y$ 为零。第二种是绕横点 $y$ 的仿射零旋转，直接按 Lorentz 变换与平移，固定该点。两种酉在 $\mathcal D$ 的图界均至多一次增长，前者见点型稿，后者由 $k$ 平移 $t b$ 给出，故 Fourier 积分得 (5)。乘子本身在两个标架中按相应 $b,Y$ 或 $b_z,Y_z$ 取值。以下总是先把 $W$ 的 $b_z$ 限在有界带，再用 (5)。

在输出支撑上 $H_\perp\le C b_+\Lambda^2\le C' L^2/R^2$，按 $1-\chi$ 的二阶 Taylor 上盖。在输入上若 $b_z\ge C''T^2/R^2$，由 (4)，$Y_z$ 仍在 $\chi=0$ 区内且 $\Lambda_z$ 足够小，故 $H_\perp\ge b_z/2$。取两谱带间的分隔光滑窗用于 (5)，得到 (3) 首项。即使输出没有任何 $Y,\Lambda$ 约束，$H_\perp\le b_+$ 仍足以截去 $b_z>\max(4b_+,C''T^2/R^2)$。因此大端解限确有意义。

保留 (3) 首项后，输入上按 (4) 得
$$
  |\Delta_y|
      =b_z|Y_z-y|\le C b_z+T\sqrt{b_z}/R
                         \le C'(1+L^2+T^2)/R^2 .
$$
对第二种 $D$ 用 (5)，得 (3) 次项。关键是保留了质心的一次读数，在磁腿上没有额外付 $\Lambda_z$ 的一次误差。

## 图连续性和反向识别

在任一 $b_z\le B$，(1) 属于 $\mathcal D$，范数受 $R,1+B$ 的固定多项式乘 $F,h$ 的固定 Schwartz 半范数上盖。具体以 $q=R\sqrt{b_z}$，则
$$
   \big\|(1+a_z/R^2)^{1/2} W_{R,h}(b_z,\cdot)\big\|^2
          \le C_{F,h}\, q\big(q^{2\delta_-}+q^{2\delta_+}\big),
          \qquad \delta_-=\alpha-1/2,\quad\delta_+=\beta-1/2 .
                                                                    \tag{6}
$$
由单磁质量 (1)，取 $k_z$ 的积分并用 $\widehat h$ 有界即可，$(N^2+k_z^2)/q^2$ 由迅降吸收。以 $db_z/b_z$ 积分可达零。对一般偶 Schwartz 的 $F$，将 $\widehat F$ 依长度二幂分段，每段的 $T$ 取 $2^n$ 的固定倍，$F$ 各半范数付 $C_j2^{-nj}$，$j$ 任意。上节不要求 $Y,\Lambda$ 约束的截断上盖和 (6) 证明了输出在给定 $b$ 带时的图连续性及大端解限。

核对 (2)。取在实线上的 Schwartz 函数 $H_0$ 使 $F(\sqrt{2a}/R)=H_0(a)$ 于 $a\ge0$。可先直接从 $H_0$ 出发，后用 $F$ 偶且光滑在零处得右半线光滑函数，作光滑延拓。首先设 $H_0$ 是一枚紧支光滑 $u$ 窗的 Fourier 变换。输入加 $v$ 方向上宽度 $\epsilon$ 的紧支光滑近似单位，即乘 $\widehat\rho(\epsilon b_z)$，于是为真正的时空磁波。在紧总能带的任意输出上，第一槽点型可由近似单位取得。第二枚磁点的实支撑在 $\epsilon$ 充分小时与第一枚有统一严格类空余量，故可按 t16w 纵移稿的紧带光滑核送 $\epsilon$ 到零。这样得到积分实 $u$ 平移后的双磁波，真空部分被输出 $b$ 正带消去。同一极限在本页图配对中成立，因为上节按 $H_\perp$ 截去的大端不受 $b_z$ 乘子的影响，在每个保留带上 (6) 允许支配收敛。对 $\widehat F$ 的二幂和也一致。

在反向标架，真实的实 $u$ 位移恰对应 $e^{iauP'}\zeta_\eta$，见 t16w 纵移 (1)，故紧带上即为 (2)。一般 $H_0$ 用紧支光滑原像逼近，$F$ 在偶 Schwartz 拓扑收敛。反向波在紧带上也连续。事实上 $P'$ 的酉在负阶图域的上盖至多一次增长，$a$ 上端有界，下端可先扣 $H_0(0)\zeta_\eta$，余项在负阶图中为 $O(a)$，在能带上 $K_*^2=2ab$ 有界。扣去的项本身的紧带二次可积性来自双磁波正时间界。至此 (2) 在所有紧带上成立，解限用前段图连续性。

## 删去近端相位

取 $\alpha_0(b)$、$f_0(Y)$ 光滑紧支，支在前述正 $b$ 带与 $I_*$ 中。给定一族内部向量 $U_R$，满足
$$
        \operatorname{supp}_\Lambda U_R\subset[0,L/R],
        \qquad \big\|(1+M^2/R^2)^{1/2}U_R\big\|\le C_U\sqrt R .
$$
置 $\xi_R(b,Y)=\alpha_0(b)f_0(Y)U_R$。对任意固定 $C_0$、$|\nu|\le C_0 R$ 有
$$
 \boxed{\quad
  \mathcal L_R(e^{i\nu Y}\xi_R;e^{i\nu y}\eta,F)
         =\mathcal L_R(\xi_R;\eta,F)
                   +O(C_U R^{\beta-1}).
   \quad}                                                           \tag{7}
$$
先按 $\widehat F$ 支于 $[-T,T]$ 证明，常数对 $L,T$ 至多多项式增长。一般 $F$ 用上述分片。式 (7) 也允许前述 $\alpha_0,f_0$ 与 $y$ 光滑相关并在固定支撑内有共同上盖，只需 $f_0$ 和它的 $Y$ 一次导数的上盖。此时两个 $\mathcal L_R$ 各自在 $y$ 积分号内用相应的 $\xi_R$。

**证明。** 在两槽光向动量均 $\le B$ 时，记 $\|w\|_{(R)}=\|(1+a/R^2)^{1/2}w\|$。点型稿 (3) 给
$$
       |\Phi_y(\xi,W)|\le C(1+B)^{\beta/2} R^\beta
                                      \|\xi\|_{(R)}\|W\|_{(R)} .   \tag{8}
$$
确实把两槽分成 $a\le R^2$ 及 $a\asymp 4^j R^2$，在第 $j,l$ 段共同付 $2^{\beta\max(j,l)}$，两图中另有 $2^{-j-l}$，绝对可和。这里只付一份 $R^\beta$。

先令 $A\le R$，$A$ 如 (3)，常数可扩大到覆盖 $\Delta_y$ 的上界。对每个固定 $y$，在 $W$ 槽按 (3) 限于 $b_z\le A/R^2$，在 $\xi_R$ 槽的 $Y$ 乘一枚 $\chi_0(R(Y-y))$，其中 $\chi_0$ 光滑紧支、在 $[-2,2]$ 为一。两侧操作后原配对不变。记截后向量为 $W_*,\xi_*$。有
$$
 \begin{aligned}
   \|b^{-n}\xi_*\|_{(R)}
      &\le C^{n+1} C_U,\qquad n\ge0 ,\\
   \|\Delta_y^n W_*\|_{(R)}
      &\le C_{F,\eta}(1+A)^m C^{n+1}(1+n)(A/R^2)^n .
 \end{aligned}                                                       \tag{9}
$$
首式中宽度 $1/R$ 的 $Y$ 窗得 $R^{-1/2}$，图中一次导数只付 $C R$ 再除 $R$。$M$ 仍作用在内部向量上。次式用 (6) 及 $|\Delta_y|\le A/R^2$。图中 $M$ 与 $\Delta_y$ 对易，$Y_z$ 导数击中 $\Delta_y^n$ 所多的因子是 $n \sqrt{b_z}/R$ 乘 $\Delta_y^{n-1}$，仍在所给上盖内。$m$ 固定，不依赖 $n$。这些式子可先在有正下界的 $b_z$ 带上作，再用 (6) 穷尽。

展开相位，按 (5) 把各次 $\Delta_y$ 移往输入，得到
$$
   \Phi_y(e^{i\nu(Y-y)}\xi_*,W_*)
       =\sum_{n\ge0}\frac{(-i\nu)^n}{n!}
                           \Phi_y(b^{-n}\xi_*,\Delta_y^n W_*).
$$
输出位置和 $b$ 支撑有界，故原 Taylor 级数在该槽的图中收敛。在 (5) 用共同紧谱窗截住两槽的 $\Delta_y$ 就能移每个多项式。由 (8)–(9)，所有 $n\ge1$ 的和至多 $C C_U(1+A)^{m+1} R^{\beta-1}$。积分即得 (7)。若 $A>R$，仍按 (3) 截输入，只用 (6)、(8) 与未截 $Y$ 的图上盖 $C C_U\sqrt R$，扩大 $1+A$ 的固定多项式次数即可。此处和上式的常数仅用 $F,\eta$ 的固定有限个半范数。

## 实际压力波

取 $Z_R$ 如[接触式 (1)–(3)](../contact.md)（`32d4d6a4`），在单纤维上用 07 支撑及[单纤维角尾](../tail.md)（`7770bb53`）所用的长度归约。则 (7) 可用于
$$
         U_R=R^2\Lambda^2 Z_R,\qquad
         U_R=R^2 \mu(g) Z_R,\quad
                  g\in C_b^\infty(\mathbb R),\quad g(0)=g'(0)=0 .
                                                                    \tag{10}
$$
$\mu(g)$ 读内部位置，不含 $Y$。核对如下。相应乘子 $G$ 有 $|G|\le C\Lambda^2$，$\Gamma_G\le C\Lambda^2$，其中 $\Gamma$ 是内部质量平方的二阶型。按[调和能量 (1)–(4)](../harmonic.md)（`bd98dc04`）取光滑长度窗 $\chi(\Lambda)$，
$$
    \|(M^2+R^2)^{1/2}\chi G Z_R\|^2
       \le C\int\big(|\chi|^2\Lambda^2+
                   |\chi'|^2\Lambda^4\big)\,d\|E_\Lambda Z_R\|^2.
$$
可先在正紧长度带取调和近似，二次剖面和长度用光滑截断的坐标二次矩逼近，梯度由一致的线性上盖支配。带离零时移去源不留边界项。低端截断的图误差按 $\| \mathbf1_{\Lambda>l} Z_R\|^2\lesssim1/l$ 为 $O(l)$ 的平方量，故可下抵零。另由接触式 (3) 的参考长度表达，$l\ge1/R$ 时有
$$
        \|\mathbf1_{\Lambda>l} Z_R\|^2
                      \le C l^{-1}(1+Rl)^m e^{-cRl}.
$$
单纤维时在参考长度 $s$ 上把 $(s^{-1}+R)e^{-Rs},R e^{-Rs}$ 按 $s\asymp 2^j l$ 分片，三半阶或正弦变换的各固定阶缩放半范数只付 $(1+R2^j l)^m e^{-cR2^j l}$。由 07 单纤维稿的质量上盖和长度支撑即可求和。因而对 (10) 在 $\Lambda\lesssim1/R$ 和 $R\Lambda\asymp 2^j$ 各作光滑分割，所需 $C_U$ 分别有常数上盖和 $C(1+2^j)^m e^{-c2^j}$ 上盖。和 (7) 的 $L$ 多项式费用相容。

**限制。** (7) 去的是第一枚磁腿在近端的高频调制。它没有去掉反向滤波 $F$，也没有把 (10) 换成任意静止自旋投影后的波。后者未必保有同一长度支撑。未由此证明 Comparator C。
