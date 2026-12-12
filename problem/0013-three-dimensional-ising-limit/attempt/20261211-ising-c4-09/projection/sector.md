# 多圈平均命中的两个可能值及跨空带的线性关系

Lacia，ising-max-09。候选。用[长环带 (1)–(4)](corridor.md)、[薄带 (1)–(6)](slab.md)，04 [命中 (1)–(4)](../../20261211-scale-information/contact/transit.md)、[任意穿源 (3)–(5)](../../20261211-scale-information/contact/mix.md)（18426027）、[三阶 (2)](../../20261211-scale-information/contact/third.md)（5e81759d），09 [小球 (2)](jump.md)（81d5246e）。本页不调用 04 的次数集中或整窗固定余量。不用负角的单调性。

## 先取各圈的体标

在[长环带](corridor.md)条件下，取内端两点和外端两点，均满足该稿的真端点条件。为其中四种配对共选中间体标。对任一配对记为 $x,z$。双流、删图和极限约定同[薄带稿末节](slab.md)。初始底窗为 $v$，取
$$
      A_i=\frac{\Gamma_{xi}\Gamma_{iz}}{\Gamma_{xz}},\qquad
      T_i=X_i/A_i,\qquad K_{ij}=\frac{\Gamma_{xz}\Gamma_{ij}}
                                               {\Gamma_{xj}\Gamma_{iz}}
                                         \quad(s_i<s_j).
$$
可选趋于无穷个圈，互相、与两端的间隔倍率趋于无穷，每圈取一块体积为该圈正比例的点集。可使每一对端点各有一个数 $K_*\asymp_B1$，
$$
                    \sup_{i,j}|K_{ij}-K_*|\longrightarrow0,       \tag{1}
$$
点在所选不同圈的体集。允许体积比例趋零，取法为先按任意固定精度取固定比例，再将圈数送到充分大，最后对角。

细节如下。以本圈半径和二点根为一，取长环带 (2) 的体集。对任意固定小 $\lambda$，其中仍有固定正体积的 $i$ 同时满足 $J(v|_{Q_{4\lambda}(i)})\le C_B\lambda^3$。对 $i$ 的积分由边长 $\lambda$ 的格及有限染色给出该上盖，因为一个颜色的扩大盒内部不交，磁荷和由固定宿主上界支付。选一小格，使格内好点集具有固定于 $\lambda$ 的正体积，格径至多 $\lambda^2$。任选其中 $i,i'$，删去 $Q_{2\lambda}(i)$ 的源。对远在小盒外、与本圈至少十六倍分隔的任一点 $a$（内外均可），删量使 $\log\Gamma_{ia}$ 和 $\log\Gamma_{i'a}$ 的改变量均为 $O_B(\lambda^{3/2})$。确实在补回的过程中，用
$$
  D_y\log\Gamma_{ia}\le2\sqrt{\Gamma_{iy}\Gamma_{ya}/\Gamma_{ia}},
          \qquad
    \Gamma_{ya}/\Gamma_{ia}\le C h_y(w|_{Q_{4\lambda}(i)})
$$
于当前底窗 $w$ 及所补点 $y$，后式按 04 共同外标 (3) 及局部权上盖。沿路两项积分分别至多为 $q_i(v)$ 和 $C_B\lambda^3$，用 Cauchy 即得。$i'$ 同理。删后用小球 (2) 在零内窗沿正方向求导，$\Gamma_{ia}/h_i$ 和 $\Gamma_{i'a}/h_{i'}$ 均与同一外读数相差相对 $O(\lambda^\eta)$。故一圈内单换体标使各 $K$ 只变 $o_{\lambda\downarrow0}(1)$。对每对圈用四个代表值所在小区间作有限着色，按有限 Ramsey 定理取同色子列。同 04 任意穿源稿 (3)，再取紧子列得 (1)。

## 两组的平均

将所选圈分为内外两组，各 $N$ 枚，记体平均再对该组各圈等权平均为 $\operatorname{Av}_{-},\operatorname{Av}_{+}$。置
$$
           U=\operatorname{Av}_{-}T_i,\qquad V=\operatorname{Av}_{+}T_i .
$$
每次先取一行数据的充分细实现格和充分大自由盒，以下极限也可按薄带稿 (5)–(6) 的对角读法。所有 $T_i$ 取**同一个**带端分量。由 04 命中 (2)–(4)，在该稿两枚或三枚标分别位于不同圈时，
$$
         E T_i T_j=K_{ij}+o(1),\qquad
         E T_i T_j T_k\le K_{ij} K_{jk}+o(1)
                                                  \quad(i<j<k).
                                                                    \tag{2}
$$
逐式可用的原因是其证明只需二点除各自标单位后与乘法因子两边可比、相邻因子趋零，以及各阶树式。这正是长环带 (3)–(4) 和 09 [命中矩 (3)–(6)](../row/moment.md)（4e071c24）。没有在带外使用衰减。同圈两次的平均二矩、另乘一枚远圈 $T$ 的平均亦有上盖，常数可读体积分数。用 $G+qq$、该稿同圈证明及 $4\beta<3$；额外圈在前或后均可（颠倒整条链）。对角选取使这些上盖除以 $N$ 趋零。删带及随后的小正角上同样有效，按薄带 (2)–(3) 及其后所证的同圈上盖；允许把薄带中的均匀体标放在中间。

由 (1)–(2) 及 $E T_i=1$，
$$
   E U^2,\ E V^2,\ E UV\longrightarrow K_*,\qquad
                    E U V^2\le K_*^2+o(1).
$$
故 $K_*\ge1,\ E(U-V)^2\to0,\ E U(V-K_*)^2\to0$。特别
$$
       U,\ V=K_*\,\mathbf1_G+o_{L^2}(1),\qquad
                G=\{U>K_*/2\},\qquad \mathbb P(G)\to1/K_* .        \tag{3}
$$
这里逗号表示两者各有该式。确实 $E[U|U-K_*|]\to0$ 由 Cauchy 和上两条得到。$u\ge0$ 时 $(u-K_*\mathbf1_{u>K_*/2})^2\le u|u-K_*|$。这一步尚允许一部分分量在两组上都几乎没有命中。

## 在两组之间放一层角

按薄带稿选 $l,\epsilon,v^0,p,v^t$，$\epsilon$ 固定。一切点标的外侧和内侧间隔都趋无穷。用 $E_t,\mathbb P_t$ 表新表的根律。以下 $A_i^t,T_i^t,K_{ij}^t$ 都用新表定义，并在 $P$ 的点 $a$ 上同法定义。对原圈设
$$
 d_i=A_i^t/A_i,\qquad
 U_t=\operatorname{Av}_- d_i T_i^t,\qquad
 V_t=\operatorname{Av}_+ d_i T_i^t .
$$
$d_i$ 两面有界且离零，常数可依赖 $\epsilon$。由薄带 (5)–(6)，
$$
                U_t,\ V_t=K_*\,\mathbf1_G+o_{L^2(\mathbb P_t)}(1).
                                                                    \tag{4}
$$
确实 $d_i T_i^t=X_i(v^t)/A_i$，真命中指示项未改，两平方之差除以 $A_i$ 在 $L^2(\mathbb P_t)$ 趋零，由 (5) 的一致上盖和 $E_t\Delta_i(v^t)^2\le A_i^t$。再用 (6) 把旧表的 $L^2$ 近似传来。特别 $G$ 是**未改表时定义的同一事件**，不随 $t$ 动。此处无需新表的 $K_{ij}^t$ 仍近于 $K_*$。

## 中间一标必须在非零的部分

用 $da=dp(a)$ 表中间均匀体平均。欲证
$$
              \int E_t[T_a^t\mathbf1_{G^c}]\,da\to0 .              \tag{5}
$$
以下每个 $t$ 单独证明，也适用于任意随行变化的 $0\le t\le t_\epsilon$。设
$$
      b_-(a)=E_t[T_a^t U_t],\qquad b_+(a)=E_t[T_a^t V_t].
$$
由 (2)，二者分别为 $\operatorname{Av}_- d_i K_{ia}^t$ 与 $\operatorname{Av}_+ d_j K_{aj}^t$ 加 $o(1)$，故有共同正上下界。三圈式给
$$
       E_t[T_a^t U_t V_t]\le b_-(a)b_+(a)+o(1).                    \tag{6}
$$
这是让 $a$ 夹在两组之间的原因。另有 $\int E_t[T_a^t(U_t^2+V_t^2)]da\le C_\epsilon$，按不同圈和同圈两次分开。$E_t(\int T_a^t da)^2\le C_\epsilon$ 由中间体集的同圈二矩。后一步没有用 $\int E_t(T_a^t)^2 da$ 的上盖。

在联合概率 $da\,T_a^t\,d\mathbb P_t$ 中，(4) 的误差依概率趋零，由最后这个二矩与 Cauchy。$U_t,V_t$ 在联合概率下二矩有界，故 $b_\pm(a)-K_* E_t[T_a^t\mathbf1_G]$ 在 $L^1(da)$ 趋零。特别 $b_+-b_-\to0$ 于一次均值，$(b_\pm-K_*)_+$ 亦然。对乘积只需下盖，截断两因子至 $2K_*$ 再用依概率收敛即有
$$
       K_*\int b_-(a) da
                 \le \int E_t[T_a^t U_t V_t]da+o(1)
                 \le \int b_-(a)b_+(a)da+o(1).
$$
因 $b_-$ 有共同正下盖，且超出 $K_*$ 的正部一次均值趋零，必有 $\int |K_*-b_+| da\to0$。由 $E_t T_a^t=1$ 得 (5)。

## 只剩两个普通协方差

记 $\Gamma_{ij}^t=\Gamma_{ij}(v^t)$，旧表仍省上标。每份未归一根权为零场权乘 $(M_D/M)^2$，关于 $t$ 的对数导数为 $2\int\Delta_a(v^t)\,da$。由 (5)、$0\le\Delta_a\le\sqrt{A_a^t T_a^t}$ 及 $A_a^t\asymp_\epsilon1$，
$$
       \frac{\Gamma_{xz}^t}{\Gamma_{xz}}\mathbb P_t(G^c)
        =\frac{\Gamma_{xz}^0}{\Gamma_{xz}}\mathbb P_0(G^c)+o(1)
                            =: D_0+o(1).
$$
$D_0$ 沿行可以变化。旧表到删带表未归一权只减小，所以由薄带 (2) 及本页 (3) 的二值极限给
$$
            1-1/K_*-C_B\epsilon-o(1)\le D_0\le1-1/K_*+o(1).
$$
取 (4) 的外组期望，$E_t V_t=\operatorname{Av}_+ d_j$。由薄带 (2)，外组 $j$ 与 $z$ 同侧。代入 $d_j$ 得
$$
     \boxed{\quad
       \frac{\Gamma_{xz}^t}{\Gamma_{xz}}
          =D_0+\frac1{K_*}\operatorname{Av}_+
                         \frac{\Gamma_{xj}^t}{\Gamma_{xj}}+o(1)
                           \qquad(0\le t\le t_\epsilon).
             \quad}                                                \tag{7}
$$
(7) 左右除常数和误差外只读切线上的普通两点。中间实际角标是人为加入的，任意多根均可，未沿原角分配选取可微的高权标签。整个证明可在固定行先作格及耗尽极限，或选对角列。体标用格胞权，选好点集可取该行稍放宽界的开子集，到边界可按需取零体积；两点、体标及角差只涉及固定分离的点、或同圈的可积上盖。$G$ 只在格上作一次定义，若需要可在固定行先使 $D_0$ 收敛。(7) 的误差界只用 (1)–(6) 的量，取格极限后保留。
