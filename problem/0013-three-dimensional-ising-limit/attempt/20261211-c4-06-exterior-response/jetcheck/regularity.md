# 独立热时与局部推进的图阶

Lacia，ising-06，2026-12-12 UTC。复核[两热时 (1)–(6)](../jet/affine.md)和[局部推进 (1)–(6)](../jet/boost.md)，所读 Git blob 为 `d8a2ec0fbb`、`cf1f36e314`。采用两稿、[独立核验](audit.md)和[实时间格](strip.md)列出的上游候选前提。本页给出任意光滑剖面时实时间余项的精确写法，撤去两稿中测试的附加横向阶数，再降低局部推进交换子的质量测试阶数。

## 两种图

固定一枚实际切线，沿用两热时稿的记号。令 $L=M^2+k^2$，$Y=i\partial_k$，$E_t=e^{-tL}$，$\zeta=\zeta_\eta$，$J=MS$ 为静止转动乘质量。$I<J_{\rm win}$ 表磁横窗，$\eta\in C_c^\infty(I\times J_{\rm win})$。本页用 $J_{\rm win}$ 避免与转动混淆。正紧 $b$ 带上的 $\mathcal E_r$ 等价于用 $(1+L)^r$ 的图，后者在 07 的阶数记法是 $\mathcal H^{2r}$。另用纯内部权
$$
       D_M=(1+M^2)^{1/2},\qquad
       \|u\|_{\alpha,p;\chi}
          =\|D_M^\alpha(1+k^2)^{p/2}\chi(Y)u\|,\qquad
       \chi\in C_c^\infty((\sup I,\inf J_{\rm win})) .
$$
不写 $\chi$ 时为全横轴范数，外测度用 $dk$。在物理 $b$ 带上则还对 $db/b$ 取二次范数。$p$ 在结论中取任意非负整数，插值时也用负阶。$G_g=\int g(Y+x)\mu(dx)$。端点插值 $A_g=c_g+d_gY$，$\Delta_g=G_g-A_g$。$c_g,d_g$ 始终先乘入 $\eta$，而 $Y$ 乘在**输出**，例如
$$
          \Delta_g E_t\zeta=G_g E_t\zeta-E_t\zeta_{c_g\eta}
                                         -Y E_t\zeta_{d_g\eta}.
$$
带 $J$ 的算子域结论使用双磁波上的真实 $J$ 及与 $M,k,Y$ 的强对易，可取[排除零壳](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)为条件。若只按[换轴弱式](../../20261211-conformal-locality/shellflux/turn.md#内部表达)定义 $J E_t\zeta$，则关于它的一次配对和强上盖照用，下面涉及 $J\psi$ 的算子域结论仍须真实转动输入。

**结论。** 固定 $\delta<r<1/2$。两热时 (1)、(3) 的余项及局部推进 (2)、(5) 的余项分别在 $\|\cdot\|_{-2r,p;\chi}$ 中仍为 $O(\epsilon^{1+\gamma})$、$O(\epsilon^\gamma)$、$O(t^\gamma)$。这里 $\gamma>0$ 可略减，$p$ 任意固定，允许任意固定次数的热时对数导数。物理式可先取任一固定正紧 $b$ 带上的二次范数，再逐 $b$ 取值。各式仍须保留原有的端点曲率或仿射条件。特别在局部推进 (2) 首行，$1/2$ 乘在 $L$ 前。对一般光滑紧支实 $g$，令
$$
          l(x)=xg(x)-2\int_{-\infty}^x g(v)\,dv,\qquad
          D_g^0=[J,G_g]+\tfrac12[L,G_g]Y-\tfrac12[L,G_l]+i k G_g .
$$
若 $1/2<\alpha<1-2\delta$，$\psi$ 的横质心支在固定内段，则有
$$
 \boxed{\quad
   |\langle D_g^0\psi,E_t\zeta\rangle|
     \le C t^\gamma\left(\|D_M^{2-\alpha}\psi\|
                           +\|D_M^{-\alpha}J\psi\|\right).
 \quad}                                                            \tag{1}
$$
这里可再减小 $\gamma$。按末节的配对连续延拓，$D_M^{-\alpha}J$ 用共同谱的闭实现。测试端可以完全没有横向导数，不要求 $G_g\psi$ 属于 $J$ 或 $L$ 的域。

## 任意光滑剖面的单磁槽

核对两热时稿 (4)–(6)。设横点为 $x$ 的磁腿 $A$ 用横窗 $f$，实时间格给[实时间稿 (3)](strip.md#真空槽的实时间格)的裸波，记为 $U_d[f]$。去掉各点的一次 Taylor 后，真空腿恰好是
$$
    b'\left(G_g(Y')U_d[f]-U_d[(g-xg')f]-Y'U_d[g'f]\right).           \tag{2}
$$
这使 $Y'$ 的位置和输入 $x$ 的位置不混淆。各项只须有限阶的横窗半范数。$0<d\le1$ 展开到零阶，在三项中零阶总和除去 $b'$ 后恰为
$$
                f(Y')(G_g(Y')-g(Y'))J_X[Q(dN^2)] .
$$
由质心零，绝对乘子至多 $C\Lambda^2$，故实时间稿 (4) 给 $O(d^{1-\delta/2})$。其余三项用该稿 (3) 的 $H=1$，最后一项多取一次 $k$ 导数。更高阶 Taylor 的每一保留项都在原窗内。$d\ge1$ 用该稿 (5)，最后一项多一个 $Y'$，小 $B$ 端仍付 $B^{1/4}$。所以实时间格稿的负转移式对本页 (2) 的逐点扣除仍成立，不要求 $g$ 在此窗仿射。

在真空腿求 $b'(Y'-x)$，由 $i\partial_k$ 直接作用于 $e^{-ikx+i u(k^2+M^2)/(2b')}$，结果为 $-u k$ 乘原波，等于 $-iu\partial_x$。故端点分部的符号是 $+iu$。在两腿反号的紧支时间格内，先按[双楔和贴零](audit.md#双楔和贴零)计算。$bY$ 的乘法公式可从保持 $u$ 的几何零旋转对已涂抹乘积求导，乘积支撑有严格类空余量。$b(Y-x_j)$ 在未移动的另一点固定该点。因 $g(x_j)=c_g+d_gx_j$，点共轭和上述固定点旋转可把 $b\Delta_g$ 移过该点。这里可先对有限群参数使用型共轭，作用在输出的 $bY$ 用 $K$ 邻域截断到测试槽，单磁槽用 t16w [共同纵坐标 (4)](../../20261211-conformal-locality/marginal/axis.md)后微分。端点系数先乘测试，在相距正的横盒上通过张量展开求和。

单腿右槽有纵频截断 $\rho(P_i)$ 时，它与 $b',Y',G_g$ 对易，故 (2) 中整份可先保留该截断。这里只在未移动的另一点使用它，无须穿过另一点的自由群。$\rho(P_i)$ 在 $\mathcal E_{1/2}$ 上保图，由光面酉的图上盖作 Fourier 积分即可。它与所有光滑 $Y'$ 外窗也对易，故小端及大端的位置尾仍按原界。严格负转移段 $0\le P_i\le b'<b\le R$，所以该段精确取一。撤掉截断最多损失任意次 $\epsilon$ 幂。切向平移项则保留截断至共同纵坐标 (2) 的识别，得到两热时式 (5)。分别用[实时间格 (2)、(7)、(8)](strip.md#实时间格上的求和)即得双差估计。$t_y,t_z$ 在正紧段时，格核的两个对数中心只作有界平移，参数微分只多花固定阶半范数，实轴反演中的频率截断幂可随阶数选小。

再核对该稿单腿的曲率条件。热时 $d=v/(2b')$，在有效正带只看 $Y'$ 在横窗小邻域。将 (2) 换成实热乘子后，用 t16w [单磁热增益 (2)](../../20261211-conformal-locality/shellflux/gain.md)展开。标量 Taylor 余量首项为 $g''(x)(Y'-x)^2/2$，内部长度项为 $g''(Y')\Lambda^2/2$。在 $\sum_\nu g_\nu''(x)\eta_\nu=0$ 下，前者消失，后者可减去 $g''(x)\Lambda^2/2$。由热核三次绝对矩及一次绝对矩乘长度平方，余下两项均为 $O(d^{3/2-\delta/2})$。另一横点作为参数连同其固定次导数也有相同消去，故能再作负转移。这里仅处理该腿的曲率组合，没有把单个未相消的曲率项设为零。

## 横移后的热乘子

设 $T$ 是两独立热因子的任一乘积、混合差或其固定次对数导数，也可取 $\epsilon a_i e^{-\epsilon(t_y a_y+t_z a_z)}$。在 $a$ 标架，$a_y=aG_{\chi_y}^{(a)},\ a_z=a-a_y$。$P_h=e^{-ihk}$ 描述共同横移。对充分小的 $h$，
$$
       P_h T\Psi_\eta=T\Psi_{\eta_h},\qquad
                   \eta_h(y,z)=\eta(y-h,z-h).                       \tag{3}
$$
确实 $P_h$ 将剖面换成 $\chi_y(\cdot-h)$，它和原剖面在两枚移动后的横窗邻域仍有相同常值。两者之差对应的有界乘子由[端点剖面 (4)](../../20261211-conformal-locality/shellflux/profile.md#缺口内的模位移)消去 $\zeta_{\eta_h}$。在任一正紧 $a$ 带，两个读数强对易，光滑标量函数之差可提取读数之差，剩下为两变量的光滑乘子，按[乘子图 (3)–(4)](../../20261211-conformal-locality/midpoint/arc.md#乘子的图估计)作用于负阶截面。这证明两种热乘子在该波上相等。全空间用双权图上盖和 $a$ 正紧带穷尽，真空已去。共同横移不换 $a,b$，故 (3) 也在 $b$ 标架成立。按图微分得
$$
       k^j T\Psi_\eta=(-i)^j T\Psi_{(\partial_y+\partial_z)^j\eta}.
                                                                         \tag{4}
$$
此式只对当前双磁波断言，未把 $k$ 当成在所有向量上与两荷对易。

在正紧 $b$ 带，乘 $\chi(Y)$ 后，$G_g$ 及其 $Y$ 导数保持 $\mathcal E_{\pm r}$，$Y$ 的多项式在当前窗内用稍大截断即可。用 $[k,G_g]=-iG_{g'}$，$[k,Y]=-i$ 和 (4) 得双差及其任意固定次 $k$ 权在 $\mathcal E_{-r}$ 一致有界，含 $a_i$ 的一阶项至多 $C\epsilon^{-1}$。其中热乘子的双权界来自[两种负阶](audit.md#两种负阶)的乘子计算，参数正紧时 $p^j e^{-t_i p}$ 及其一阶导数乘 $1+p$ 都一致有界。由
$$
        D_M^{-2r}\le (1+L)^{-r}(1+k^2)^r
$$
可在 $\|\cdot\|_{-2r,p;\chi}$ 取同样的粗上盖，右侧横向再取一次 $k$ 即够。相反方向，配对上盖用 $(1+L)^r\le D_M^{2r}(1+k^2)^r$，故其对偶给 $\|\cdot\|_{-2r,-n-1;\chi}$ 的严格幂。两处用的是相反方向的权转换。按[实时间稿 (11)–(12)](strip.md#取内部截面及撤横向阶数)在同一 $D_M^{-2r}$ 权内取任意高的横向阶数插值，得所列强估计。

为取单个 $b$ 截面，记 $\mathbf t=(t_y,t_z)$。对 $F(b,\mathbf t)=(T(\mathbf t)\Psi_\eta)(b)$，其中 $T$ 只含热因子、其差和对数导数，有
$$
             F(b/\lambda,\mathbf t)=F(b,\lambda\mathbf t)
                               \qquad(\lambda>0).
$$
这由 $a$ 标架中 $a\mapsto\lambda a$、$\zeta_\eta$ 不依赖 $a$，以及 $b$ 标架中 $\mathscr R(k)$ 不依赖 $b$ 得出。可先在正紧动量带上验证，再按图传递。若 $T$ 另带 $b a_i$，两因子变换的倍率相消，公式不变。若仅另带 $b$，右端多 $\lambda^{-1}$。故 $\partial_{\log b}$ 所需的上盖由两参数对数导数和原式给出。先在稍大 $b$ 带取二次范数，再由一维 Sobolev 取带内任一点。这里没有将 $L$ 穿过 $a$ 标架的剖面。

## 推进的符号

令 $W_t=E_t\zeta$，$W_{t,h}=E_t\zeta_{h\eta}$。由 $2J\zeta=L(\mathscr R-1)Y\zeta$ 和 $[L,Y]=-2ik$，
$$
  \tfrac L2 E_t\mathscr R Y\zeta
        =J W_t+\tfrac12 Y L W_t-ik(1-tL)W_t .                       \tag{5}
$$
左侧的 $Y$ 位于换轴前，右侧的 $Y$ 位于 $L$ 后。该式在热截断下可直接使用，正质量情形见 07 [换轴 (4)](../../20261211-ising-c4-07-radial-comparison/wave/endpoint.md#换轴与热截断)及 t16w [单枚切线的弱式](../../20261211-conformal-locality/shellflux/turn.md#内部表达)。将两热时 (3) 的端点测试换成 $x_i\eta$ 再求和，按 (5) 代回。因为 $\Delta_g\zeta=0$，
$$
        \Delta_g k\zeta=i(G_{g'}-d_g)\zeta
                      =i\sum_i\zeta_{w_i(D_i g)\eta}.
$$
$w_y=(z-Y)/(z-y)$，$w_z=(Y-y)/(z-y)$，其中 $Y$ 仍是输出乘子。两窗各自仿射时，
$$
       (x_i-Y)\partial_i D_i g=-(1-w_i)D_i g .
$$
这使 $\partial_i(x_i D_i g\,\eta)-Y\partial_i(D_i g\,\eta)-w_i D_i g\,\eta$ 只剩 $(x_i-Y)D_i g\,\partial_i\eta$，与局部推进 (2) 的第二式一致。

任意光滑紧支 $g$ 时，$l''=xg''$，故对每一端可取 $(g,x_i\eta),(l,-\eta)$。由 $x_i D_i g-D_i l=c_g+d_l$，两端求和后得到
$$
   \Delta_g J W_t+\tfrac12(Y\Delta_g-\Delta_l)L W_t
           = i\Delta_g k\zeta+i k\zeta_{(c_g+d_l)\eta}+O(t^\gamma).  \tag{6}
$$
误差按 $\|\cdot\|_{-2r,p;\chi}$ 读。求和时使用的 $\Delta_g k(1-tL)W_t$ 可替换为 $\Delta_g k\zeta$，因为可取 $2\delta<s<\min(2r,1/2)$，热乘子差从 $\mathcal H^{-s}$ 到 $\mathcal H^{-2r}$ 有 $O(t^{r-s/2})$ 上盖。先对任意固定次 $k$ 权的 $\zeta_\eta$ 用同一估计，再乘 $G_g,\chi(Y),Y\chi(Y)$，最后由两种图的权转换得上述纯质量范数。此处并未声称 $\Delta_g$ 与 $L$ 或 $J$ 对易。

## 降低交换子的测试阶数

记 $R_g=\Delta_g W_t$，则精确有
$$
              R_g=[G_g,E_t]\zeta-[Y,E_t]\zeta_{d_g\eta}.             \tag{7}
$$
取 $1/2<\alpha<1-2\delta$，$2\delta<s<\min\{1-\alpha,1/2\}$。对任意固定 $m$，
$$
        \|k^m R_g\|_{\mathcal H^\alpha}
                  \le C_m t^{(1-\alpha-s)/2}.                       \tag{8}
$$
此处只用 07 [端点热差 (5)](../../20261211-ising-c4-07-radial-comparison/wave/endpoint.md#换轴与热截断)的型证明。为核对逐切线条件，由 02 内部型和外部横向微分得到
$$
 |\langle u,[L,G_g]v\rangle|
     \le C_g(\|u\|_{\mathcal H^1}\|v\|+\|u\|\|v\|_{\mathcal H^1}).
$$
先用共轭实二次式非负性上盖对角，再在两向量各自按普通范数归一后极化即可。Duhamel 在两端留正热时，对 $\mathcal H^{-\alpha},\mathcal H^{-s}$ 的配对在 $0<q<t$ 有上盖
$$
        C\left(q^{-(1+\alpha)/2}(t-q)^{-s/2}
                   +q^{-\alpha/2}(t-q)^{-(1+s)/2}\right).
$$
积分即得 (8) 的幂，端点用稠密逼近和可积性。$[Y,E_t]=-2it k E_t$ 给同阶或更好。将 $k^m$ 穿过 (7)，得到有限多项 $[G_{g^{(j)}},E_t]k^{m-j}\zeta$ 及相应的 $Y$ 交换子项。每个 $k$ 权的 $\zeta$ 仍在 $\mathcal H^{-s}$，由共同横移协变，故有 (8)。同样适用于 $l$。

最后先对光滑横窗乘高质量正则且有限自旋测试配对。把 $J,L,k$ 按原位置移到热波一侧，以下等式作为型理解，
$$
 \begin{aligned}
      (D_g^0)^*W_t
        ={}&\Delta_g J W_t+\tfrac12(Y\Delta_g-\Delta_l)L W_t
                   -i\Delta_g kW_t-i kW_{t,c_g+d_l}\\
           &-J R_g-\tfrac12 Y L R_g+\tfrac12 L R_l .
 \end{aligned}                                                      \tag{9}
$$
核对首行末项，$[L,A_g]=-2i d_g k$，$[J,A_g]=0$。仿射部分在第一槽化为 $i(c_g+d_l)k$，移槽后变号。第二行的 $Y$ 在 $L$ 左边，因为原始第一槽是 $[L,G_g]Y$。由 (6)，首行在 $\|\cdot\|_{-2r,0;\chi}$ 为 $O(t^\gamma)$。第二行首项用 $\|D_M^{-\alpha}J\psi\|\|D_M^\alpha R_g\|$。在 $Y L R_g$ 上把 $Y$ 乘在左槽测试，$\|D_M^{2-\alpha}Y\psi\|$ 由内段有界性控制。$M^2 R_g$ 用 $D_M^\alpha R_g$ 和左槽 $D_M^{2-\alpha}$，$k^2 R_g$ 用 (8) 的 $m=2$，不再对 $\psi$ 取横向导数。$L R_l$ 同理。因 $2r<1<2-\alpha$，首行所需的权也已包含。这证明 (1)，余量可取小于原主项余量和 $(1-\alpha-s)/2$ 的任意正数。

取质量、自旋谱截断及横向光滑逼近便得到 (1) 的连续延拓。谱截断与 $Y$ 强对易，横向逼近可在固定稍大的内段内完成。式 (9) 中 $J R_g$ 始终以转动移至测试端的方式读取。此处给出一个型估计，尚未在普通空间构造 $D_g^0$ 的算子闭包。测试阶数的进一步放宽见[正阶图](energy.md#对局部推进的应用)与[两窗常值](plateau.md#推进测试)。

## 共同热时的两条外半轴

以上关于 $E_t\zeta$ 的局部式还可用于横质心与两闭磁窗有固定正距的全部测试，允许其处于外侧且没有紧支撑。这里仅指共同热时，独立热时仍按原来的开间隙条件。用 $H=[\inf I,\sup J_{\rm win}]$ 表横窗的闭凸包。令 $d>0$，$\omega_d(Y)$ 为在 $\operatorname{dist}(Y,H)<d/2$ 时为零、在 $\operatorname{dist}(Y,H)>d$ 时为一的光滑外窗。对任意非负整数 $a,m,p,j$、$\ell=0,1$ 及任意 $N>0$，有
$$
   \left\|\omega_d(Y)(1+Y^2)^{m/2}k^p D_M^a
                  (tL)^j E_t J^\ell\zeta_\eta\right\|
                   \le C_{d,N}t^N .                               \tag{10}
$$
$\ell=1$ 用真实内部转动，所需的其它阶数和横窗半范数计入常数。

事实上 t16w [半圆插值 (2)](../../20261211-conformal-locality/midpoint/arc.md#负阶波的读数)给 $\zeta$ 在 $Y$ 上支于 $H$。可在该式先取覆盖整个端点盒的紧支共同乘子，再乘一份支撑离开 $H$ 的光滑 $Y$ 窗。右边的 $Y$ 是两端点的凸组合，故该窗消去。取 $2\delta<s<1/2$，由所有 $k^p\zeta$ 在 $\mathcal H^{-s}$，有 $D_M^{-s}\zeta\in L^2(dY;\mathcal K)$，用 $D_M^{-s}\le(1+L)^{-s/2}(1+k^2)^{s/2}$ 即可。对 $Y\zeta$ 可用端点插值及乘子图界，或先用紧支窗代替 $Y$。由换轴式 $2J\zeta=L(\mathscr R-1)Y\zeta$，$k^p J\zeta$ 在 $\mathcal H^{-2-s}$，因为 $k$ 与 $\mathscr R$ 强对易且 $Y\zeta$ 也有上述各阶横频界。因此 $D_M^{-2-s}J\zeta\in L^2(dY;\mathcal K)$。其横向支撑仍在 $H$，可先把 $M,J$ 同时截到有界带，再由它们只作用于内部空间和上述图收敛解除。此处没有从 $\mathscr R$ 的位置局域性推断支撑。

现在 $E_t=e^{t\partial_Y^2}e^{-t M^2}$。将 $(tL)^j$ 按二项式展开，所有纯质量权由 $e^{-tM^2}$ 支付有限逆幂。横向热核及其固定次导数在输入 $H$、输出与 $H$ 相隔至少 $d/2$ 时，按任意多项式位置权仍有 $C t^{-C'}e^{-c d^2/t}$ 的积分上盖。于是得到 (10)。

在外半轴上，局部推进 (2)、(5) 及其右端主项均只余任意次幂小量或零。$G_g$ 在 $Y$ 侧为逐点有界乘子，还保持内部 $D_M$ 图，位置导数亦然。对 (9) 的第二行，$R_g,R_l$ 由 (10) 在外区带任意位置权、任意固定次横向导数和内部一阶图均为任意次幂小，故对该区的测试只须 $\|D_M\psi\|+\|D_M^{-1}J\psi\|$，不要求 $Y\psi$ 在全空间有二次上盖。具体将 $Y$ 的增长留在 (10) 一侧即可。合并内段和外侧得到本节开头的推广。内段的图阶仍须按 (1)、[正阶图](energy.md#对局部推进的应用)或[两端同斜率](plateau.md#推进测试)的条件选择。未得到测试横质心与磁横窗接触时的统一估计。
