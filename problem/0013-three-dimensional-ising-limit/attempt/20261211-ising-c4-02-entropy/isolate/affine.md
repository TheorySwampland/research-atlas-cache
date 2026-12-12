# 各自仿射的剖面不需压力窗消矩

ising-02（t17d），Lacia。沿用[低端图估计 (1)–(4)](low.md)的三维临界 Ising 模型、单条实际切线及候选输入，增加 07 的[局部荷 (5)–(6)](../../20261211-ising-c4-07-radial-comparison/wave/charge.md)、[各自仿射 (1)–(4)](../../20261211-ising-c4-07-radial-comparison/wave/affine.md)，t16w 的[一般剖面 (1)–(4)](../../20261211-conformal-locality/shellflux/widen.md)及[转动矩 (1)–(8)](../../20261211-conformal-locality/shellflux/moment.md)。这四篇所读 Git blob 依次为 f4939021、7dfdfc80、fcf73546、5b6140c9。此页只在两个磁窗各自的邻域使用仿射性。

## 结论

t16w 转动矩 (2) 中的 $\varphi$ 可为任意与两磁窗有正距的光滑紧支函数。写 $y_1<y_2$，$g$ 为实紧支光滑，在两磁窗邻域分别仿射，$\eta$ 为双磁测试，
$$
   c_i=g'(y_i),\qquad d_g=\frac{g(y_2)-g(y_1)}{y_2-y_1},\qquad
   Q_g\eta=\sum_i
       \left(\zeta_{y_i(c_i-d_g)\partial_i\eta}
                         -Y\zeta_{(c_i-d_g)\partial_i\eta}\right).
$$
取 $L=M^2+k^2,\ J=MS,\ Y=i\partial_k,\ \psi=\widehat\varphi(k)Z_k,\ R_g=G_g-g(Y)$，内积右线性，$E_b=\exp(-\epsilon L/(2b))$。用 $[\,\cdot\,]$ 表对数 Gaussian $q_d(\log b-x_0)\,db/b$ 的平均。则对某个 $\gamma>0$，
$$
 \boxed{\quad
  \left[\langle R_g\psi,E_b J\zeta_\eta\rangle
              -\langle R_gJ\psi,E_b\zeta_\eta\rangle\right]
                           =\langle\psi,Q_g\eta\rangle+O(\epsilon^\gamma).
          \quad}                                                    \tag{1}
$$
三项均采用该稿 (1) 的定义，特别是前两份压力测试在普通空间内。以下只需改动该稿的低端步骤。要点是一次 $Y$ 若直接落在压力窗上，会耗尽低质量的体积增益。

## 磁点的一次纵向导数

用 $\mathsf G=bY$ 表保持 $u$ 的零旋转，$u,v$ 平移正生成元为 $a,b$，$E=1+a+b$。置 $Z=Z_\eta$ 为前稿双磁波，使用两种测试 $Z$ 和 $i\mathsf G Z$。后者是真实局域乘积
$$
   B_\eta^{\mathsf G}=
      \sum_{i=1}^2\int y_i\eta(y_1,y_2)
          \partial_{v_i}
               \left(\phi(0,v_1,y_1)\phi(0,v_2,y_2)\right)
                        \Big|_{v_1=v_2=0}\,dy_1\,dy_2
$$
的真空向量。恒等式由几何零旋转的 $u\partial_y+y\partial_v$ 在两点求微分得到，先在有限带读。其真空均值为零。有限能量图上此类导数的定义和类空换序用[双磁软输出稿的点对估计](../../20261211-conformal-locality/light/vertex.md#固定能带及两种次序)。

第一，前稿 (1) 仍适用于 $B_\eta^{\mathsf G}$，只需加大固定指数 $m$。在 $b\le32d$ 的输入带，推进到单位输出带后，一次原纵向导数只多 $d$。在 $b\asymp R$ 的输入带，双槽频率变为固定盒内的 $p_i$，原导数只多 $iR p_i$。$p_i$ 可以直接并入所用的紧频窗，若在第二次推进中测试变成窗在 $T p_i$ 或 $\tau p_i$ 的值，$T\le4,\ \tau\le1$，各阶上盖仍一致。额外的 $R$ 在 $R>1$ 时用原输入多一次 $E$ 支付。$d\ge1,\ d\le D$ 时仍用普通有限带图。各步对 $y_i\eta$ 用同一横窗上盖。

第二，在 $2\beta-1<s<1/2$ 有
$$
        \|E^{-s}(1+b)^{-1}\mathsf G Z\|<\infty .                     \tag{2}
$$
事实上 $Y\zeta_\eta\in\mathcal H_*^{-s}$ 由端点剖面插值。对 $b\ge1$ 和 $K=\sqrt L\ge1$，$\int(1+b+L/(2b))^{-2s}db/b\le C_s K^{-2s}$，对 $K<1$ 只需常数。$b\le1$ 时多出 $b^2$ 后易积，且 $K\ge1$ 时还可用 $1+b+L/(2b)\ge K$。同一证明适用于单端导数 $\partial_{v_i}$ 的波，只须用该端份额乘在截面上。该份额在两磁波上即两端分离窗的 $G_\chi$，保持负 $s$ 阶图。

## 法向荷和反向零旋转

以下记号 $x_*,\xi,V$、有界测试的多项式上盖、$O_n(\epsilon^n)$ 的约定同前稿 (2)。写
$$
         C_g=[a,H_g]=[L,G_g]/2 .
$$
若 $g$ 有界光滑、$g'$ 紧支并在两端各自恒定，则对于 $\Phi=Z,i\mathsf G Z$，
$$
    |\langle C_g\xi,e^{-\epsilon a}\Phi\rangle|
           \le C(1+|\log\epsilon|)^2 V+O_n(\epsilon^n).              \tag{3}
$$
此外前稿 (2) 第二行的结论对本页开头的 $g$ 成立，取
$l(y)=yg(y)-2\int_{-\infty}^y g(x)\,dx$，无积分零要求。

先证 (3)。照 07 各自仿射稿，以 $K_\delta=-\int\lambda_\delta'(u)H_g(u)\,du$ 及横向荷 $Q$、补盖荷 $Q_*$ 作测试。对 $\Phi=Z$，真空盖的上盖及横移交换子分别取该稿 (3) 的证明。用前稿 (1) 代替严格正幂输出，按前稿 (3) 的矩形分段，盖和 $Q_*\Omega$ 与各移动代表乘 $Z$ 的配对只需 $C(1+|\log\delta|)^2 V$，因为这些尾没有额外的 $\delta$。刚性横移的主项只需 $C V$。

对于 $\Phi=i\mathsf G Z$，同一计算中所有法向薄层图可在测试端多用 $1+b$。确实 $b$ 与 $a,H_g$ 强对易，故涂抹荷到 $\mathcal E_{1/2}$ 的界、[反向零旋转 (5)](../../20261211-conformal-locality/shellflux/turn.md#两份法向卷积)中把法向平移搬至磁槽的 $O(\delta^{1/2-s})$ 误差、以及小平移的 $C(h+\delta)\delta^{-1/2-s}$ 误差，均只须把原测试换成多一阶平移图。双代表的任意幂误差可先在普通空间取足够高幂，再与带 $1+b$ 的更高固定图插值。具体 $K_\delta$ 用原始 $\lambda_\delta'$ 卷积加 $H_g:\mathcal E_{3/2}\to\mathcal E_{1/2}$，故在 $(1+b)\mathcal E_{1/2}$ 的图范数只付 $\delta^{-1}$ 乘固定阶输入图。这里带权图范数指 $\|(1+b)E^{1/2}w\|$。紧流与代表乘真空尾有任意固定平移图的多项式上盖。于是 (2) 足以配对。涉及局部荷的实真空尾，按本页第一条输出界对 $B_\eta^{\mathsf G}$ 估计，仍只付双对数。

对横移主项，将 07 局部荷稿的普通时间代表取在两枚磁点的严格邻域。沿各 $v_i$ 微分时同一代表在固定 $\epsilon,\delta$ 下仍适用。横向平移与该导数对易，故各自仿射稿中横移交换子真空项只需把 $y_j\eta$ 换成 $\sum_i c_i\partial_i(y_j\eta)$ 并保留相应的 $\partial_{v_j}$。只用绝对值时由 (2) 后的单端图界，费用至多 $C V$。最后对 $\epsilon\le\delta\le\epsilon^{q_0}$ 使用前稿小平移，余段用带 $1+b$ 的图界作 Gevrey 二幂反演，同前稿 (2)。这证明 (3)。

反向零旋转式仅对原 $\Phi=Z$ 使用。与前稿的差别是局部推进流 $P_\delta$ 的 $g'$ 在两窗分别为常数。取 t16w 一般剖面稿 (2)–(4)，只用常数片及与两端类空的部分。其帽沿、$P_\delta\Omega$ 的真空波按同一个输出图界估，代价不超过 $C(1+|\log\delta|)^2V$。普通时间流的刚性推进在两端值均为零，另有乘 $O(\delta)$ 的平移导数由光滑输入图直接支付。若 $l$ 非紧支，先按该稿 (1) 后对有界原函数作大截断再去掉。余下推导不变。这一步没有用到变系数小片的估计。

## 转移一次位置导数

把 $v$ 取为[前稿低端压力窗](low.md#应力测试的低质量部分) $P(L)\widehat\varphi(k) Z_k$，取
$$
           w(b)=p(b)v/b,\qquad p(b)=q_d(\log b-x_0).
$$
$p(b)/b$ 是另一中心的对数 Gaussian 乘常数，因此 $w$ 也有前稿 (4) 的逼近和 $O(\sqrt\tau)$ 图界。令 $\mathsf E=e^{-\epsilon a}$。则
$$
 \begin{aligned}
     \langle C_g\mathsf G w,\mathsf E Z\rangle
        ={}& \langle C_g w,\mathsf E\mathsf G Z\rangle
             -i\epsilon\langle C_g w,\mathsf E k Z\rangle\\
            &-\langle bG_{g'}w,\mathsf E Z\rangle .                 \tag{4}
 \end{aligned}
$$
确实 $\mathsf G w=p(b)Yv$，$[\mathsf G,C_g]=b G_{g'}$ 由 $[Y,L]=2ik,\ [k,G_g]=-iG_{g'}$，且 $[\mathsf G,\mathsf E]=-i\epsilon k\mathsf E$。这些计算可先限 $b$ 在正紧带，展开 $C_g$ 并把外动量微分搬到 $Y\zeta$ 或光滑窗，$G_g$ 与 $Y$ 强对易。令 $b$ 恢复全轴时所有固定幂均由 Gaussian 支付。注意 $kZ=-iZ_{(\partial_1+\partial_2)\eta}$，故前两项用 (3)，末项用原能量图即可。这样 (4) 的右端为
$$
           O\!\left((1+|\log\epsilon|)^2\sqrt\tau+\epsilon^2\right).
$$
同一上盖适用于 $v$ 不带 $Y$ 时的 $C_g,C_l$，也适用于反向零旋转式。只关心上盖，无须在 (4) 右侧计算刚性主项的抵消。

现在使用转动矩稿 (4)，
$$
             D_g^0=[J,G_g]+ C_gY-C_l+i kG_g .
$$
从物理反向零旋转式读 $D_g^0$ 时多出的 $iG_{g'}B$ 只需 $C\sqrt\tau$ 的上盖，$B$ 只微分 Gaussian。$ikG_g$ 的配对把 $k$ 移到双磁槽即可。因此转动矩稿 (5) 中用 $v$ 作测试的左右两侧均至多付上述低端费用，右边 $\langle v,Q_g\eta\rangle$ 直接用负阶图即可。

取 $\tau'=\epsilon^8,\ \tau=e=\epsilon^\lambda$，$\lambda>0$ 固定充分小。底段 $H(e^2L)H(L/\tau')$ 用该稿末段对 $[J,G_g]$ 展开粗估，费用 $C\epsilon^{-2}\sqrt{\tau'}$。中段由本页 (4) 后的上盖，高段由该稿 (5) 的固定半范数，最后同该稿 (8) 撤高端。由此得 (1)。低端使用的是 $Y$ 的转移，没有将 $Y\psi$ 视作普通向量。仍未从 (1) 取得线段缺陷的符号。
