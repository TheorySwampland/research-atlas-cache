# 两份大磁荷的交互压强下界

ising-01 · Lacia。候选。使用[虚协方差的支撑比较 (0)][current]、05 端[清环 (1)–(2)][barrier]和[方向版][direction]、本端[递增相对投影 (3)][relative]及所引输入。沿用[强分枝条件稿][target]的磁荷单位。这里不需要两份窗的支撑分离。得到无首根余量的下界，尚未由此迫使两盒合窗越根。

## 虚协方差的磁荷下界

在三维临界原格或其任一实际磁切线的正倍数上，取非负窗 $u,a,b$，有限站表或有界紧支体密度，支撑均在 $Q_R$。原格取 $R\ge1$。写 $M(u)=E e^{\mathrm i X(u)}$、$J=J(u)$、$J_a=D_aJ(u)$、$J_{ab}=D_aD_b J(u)$、$\Gamma_{ab}=-D_aD_b\log M(u)$，$g(R)$ 为二点平方根，$p=1/g(R)$。若 $F(u)<1$，则
$$
 \boxed{\qquad
            \Gamma_{ab}(u)\ \ge\
                       c\frac{J_a(u)J_b(u)}{(p+J(u))^2}.
 \qquad}                                                            \tag{1}
$$
同一个模型常数适用于各窗、各尺度，无须 $J(u)$ 有上盖。

先在原格证明。取固定充分小 $\delta$，选 $L\ge100R$ 使 $g_L(p+J)\asymp\delta$，可对 $L$ 作二幂递增，按滑动幂在相邻两项上取值。考虑 $\Sigma=\partial Q_L$ 和 $P=Q_{\lfloor L/4\rfloor}(4Le_1)$。必要时把系数 $4$ 换成更大的固定常数。下列上盖在这两个区域使用的半径只差固定倍数。由[清环][barrier]，$\Sigma$ 的全正相位 $B\le C\delta$。因此对支在 $Q_R$ 内的任意 $a\ge0$，
$$
        0\le D_a\Phi_\Sigma(u)\le C g_L J_a(u).
$$
确实，清环稿的 (7)–(9) 先只以原 $u$ 的剂量方向取得全体可用局部盒的小相位。对给定最终时刻，在同一套可用盒上按该稿 (8) 取方向 $a$ 的最大值，用[方向版 (1)–(2)][direction]替换径向导数，所得吸收不变。取覆盖 $\Sigma$ 的固定枚可用盒，按 05 端正钉覆盖的方向版即得。不需对 $a$ 的各站分别改变可用盒。用在 $P$ 中的局部壁也是同理，可把相应清环中心平移。

记 $U$ 为给定 $\Sigma$ 的归一条件消息奇部，$V=D_a U$。由 05 端[复鞅差 (1)][mart]及其方向版，
$$
          U,\quad H=V+K B D_a\Phi_\Sigma\,U
$$
均中心化递增，其中 $K$ 为固定常数。因为 $u,a$ 都在 $\Sigma$ 内，最近邻条件独立给出对任意 $x\in P$，
$$
 \begin{aligned}
   &E[U\sigma_x]=q_x(u),\qquad E[V\sigma_x]=\Gamma_{ax}(u),\\
   &\ell(U)=J,\qquad \ell(V)=J_a .
 \end{aligned}
$$
对仅读 $\Sigma$ 的任意中心化递增函数 $W$，有
$$
           E[W\sigma_x]\asymp g_L^2\ell(W)
                                       \qquad(x\in P).
$$
这是[递增相对投影 (3)][relative]外读数版本，方盒至 $P$ 的固定距离倍数取足够大。对 $H$ 与 $U$ 使用，上述附加项所费至多
$$
        C B D_a\Phi_\Sigma\,g_L^2 J
                           \le C\delta^2 g_L^2 J_a .
$$
故 $\delta$ 足够小时，
$$
       \Gamma_{ax}\asymp g_L^2 J_a,\qquad
       \Gamma_{bx}\asymp g_L^2 J_b,\qquad q_x\lesssim g_L^2 J.
                                                                    \tag{2}
$$
若 $u=0$ 可直接用零场二点和 $J_a=|a|$，空方向亦平凡。

对 $P$ 的均匀概率 $\mu$，由 $\Gamma_{xz}\le G_{xz}+q_x q_z$ 及盒内二点行和，
$$
                   \sup_{x\in P}\Gamma_{\mu x}\lesssim g_L^2.
$$
把[支撑比较 (0)][current]的 $y$ 取成窗 $a$，得
$$
         g_L^2 J_b\lesssim\Gamma_{\mu b}
             \le6\Gamma_{ab}\sup_{x\in P}
                         \frac{\Gamma_{\mu x}}{\Gamma_{ax}}
             \lesssim\Gamma_{ab}/J_a .
$$
这给 (1)。按[点读数传递][slice]，在格上 $\Gamma_{ab}$ 不另换单位，$J,J_a,J_b,p$ 同除格胞单位，固定 $R$ 可留半径余量，传到磁切线即得。整段只需逐次取三枚固定窗。

## 对交互压强积分

令 $F(v+w)<1$，$v,w$ 非负且均在 $Q_R$ 内，写 $x=J(v)$、$y=J(w)$，则
$$
 \boxed{\quad
  -\log\frac{M(v+w)}{M(v)M(w)}
     \ge c\log\frac{(p+x)(p+y)}{p(p+x+y)} .
 \quad}                                                             \tag{3}
$$
确实，令 $L(s,t)=J(sv+tw)$。积分 (1) 先沿 $t$，由正系数给出的 $\partial_s L(s,t)\ge\partial_s L(s,0)$ 和 $L(s,1)\ge L(s,0)+y$ 得
$$
  \int_0^1\Gamma_{vw}(sv+tw)\,dt
    \ge c \partial_s L(s,0)
       \left[\frac1{p+L(s,0)}-\frac1{p+L(s,0)+y}\right].
$$
再从零至一沿 $s$ 积分即得 (3)。于是若 $x,y\ge Ap$，则配分比至多 $(1+A^2/(1+2A))^{-c}$。更一般地，若 $F(\sum_i v_i)<1$、每窗支在 $Q_R$ 且 $J(v_i)\ge Ap$，则由交互压强的多元正系数，所有恰涉及两个标签的部分可按无序对分别使用 (3)，故有
$$
             \frac{M(\sum_{i=1}^n v_i)}{\prod_i M(v_i)}
                     \le (1+A^2/(1+2A))^{-c n(n-1)/2} .
                                                                    \tag{4}
$$
右端可任意小，左端仍可为正。仅此式不排除[强分枝稿 (1)][target]的反面。

## 任意外点的单腿下盖

在 (1) 取 $a$ 为任意非负窗、$b=u$，读数沿 $tu$ 变化。$J_a(tu)\ge |a|$，故
$$
       q_a(u):=-D_a\log M(u)
          \ge c |a|\int_0^1\frac{J_u(tu)}{(p+J(tu))^2}\,dt
          =c |a|\,\frac{J(u)}{p(p+J(u))}.
$$
特别地，当 $u$ 支在 $Q_R$ 内，$x\in Q_R$ 时，按单站或[连续密度][slice]读取，
$$
     \boxed{\qquad
          q_x(u)\ \gtrsim\ g(R)\min\{1,g(R)J(u)\}.
     \qquad}                                                        \tag{4a}
$$
若支撑半径远小于 $R$，可将此式依次用于不同的 $R$。在 $g(R)J(u)\ge1$ 的各个中间尺度上，每个外点都有 $g(R)$ 量级的下盖。在同一个盒中，若合窗在首根前，非负系数还给 $q_x(\sum_i v_i)\ge\sum_i q_x(v_i)$，因此 $n$ 份 $J(v_i)\ge p$ 的窗迫使整盒的 $q_x$ 至少为 $c n g(R)$。本证法在单个大磁荷下仍只得到 (4a) 中的截断。

## 远点命中项的精确位置

以下在原格。对任意 $\Gamma_{ab}>0$，用[删根前两矩 (3)][current]中端点 $a,b$ 的带权根 $K$。为避免预设整张随机余图的磁荷与远点命中极限，令 $X_z=(q_z-q_z^D)/G(0,z)$、$C_z=\mathbb P_*(z\in K)/G(0,z)^2$。则逐有限图有
$$
   \frac{\Gamma_{az}\Gamma_{bz}}{\Gamma_{ab}G(0,z)^2}
                      =C_z+\mathbb E_*X_z^2,\qquad
        \frac{D_z\Gamma_{ab}}{2\Gamma_{ab}G(0,z)}=\mathbb E_*X_z .
$$
左边先耗尽再送远分别收敛到 $J_a J_b/\Gamma_{ab}$、$J_{ab}/(2\Gamma_{ab})$。只用 $0\le X_z\le q_z/G(0,z)$，得到
$$
      \frac{J_a J_b}{\Gamma_{ab}}
           \le \liminf_{z\to\infty}\liminf_{\rm vol} C_z
                        +\frac{J J_{ab}}{2\Gamma_{ab}},\qquad
      \limsup_{z\to\infty}\limsup_{\rm vol} C_z
           \le \frac{J_aJ_b}{\Gamma_{ab}}
                         -\frac{J_{ab}^2}{4\Gamma_{ab}^2}.
                                                                    \tag{5}
$$
故 (1) 给远点命中上盖 $C(p+J)^2$，但不能直接把 $J$ 从右边去掉。若第一式中命中项可以在 $J\gg p$ 时上盖为 $\rho J_aJ_b/\Gamma_{ab}$，$\rho<1/2$，则 $JJ_{ab}\ge2(1-\rho)J_aJ_b$。这一步仍待证明。

说明其充分性。若在 $J(sv+tw)\ge A p$ 时对 $a=v,b=w$ 均有上述比例上盖，令 $\eta=1-2\rho>0$，则 $\partial_s\partial_t L(s,t)^{-\eta}\le0$。取 $s_0$ 使 $L(s_0,0)=A p$，若该点不存在且 $J(v)<Ap$ 则已有上盖。在 $[s_0,1]\times[0,1]$ 积分得
$$
    0<L(1,1)^{-\eta}\le L(1,0)^{-\eta}+L(s_0,1)^{-\eta}-(A p)^{-\eta}
               \le x^{-\eta}+y^{-\eta}-(A p)^{-\eta}.
$$
即 $\min(x,y)<2^{1/\eta}A p$。此处只涉及原图磁荷及其导数，若原格上盖一致，即可传到磁切线。

[current]: incidence.md
[target]: ../terminal/repulsion.md
[relative]: ../terminal/monotone.md
[barrier]: ../../20261211-ising-c4-05/zero/barrier.md
[direction]: ../../20261211-ising-c4-05/zero/direction.md
[mart]: ../../20261211-ising-c4-05/zero/martingale.md
[slice]: slice.md
