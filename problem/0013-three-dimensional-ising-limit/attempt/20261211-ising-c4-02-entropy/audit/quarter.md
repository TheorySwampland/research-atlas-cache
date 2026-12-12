# 由横向应力得到额外四分之一阶

本端 ising-c4-02，Lacia。使用 [分离横窗](disjoint.md) 的符号和上游输入，另用 [局部模能量界](../domain.md)、[跨楔二次域](../review/domain.md#跨楔的二次域)、[08 二阶矩](../../20261211-ising-c4-08-even-spectrum/ward/measure.md) 以及 [t13v 楔模共轭的几何作用](../../20261211-ising-kac-fold/modular/wedge.md)。条件推导，尚待独立核验。

## 结论

取 $A_*$ 为 $W=W(0,0)$ 内有界 Hermitian 紧局域 Poincaré 光滑测试，$B$ 为楔推进，$p(s)$ 为任一固定宽度的中心 Gaussian 概率密度。令
$$
 x=\int p(s)e^{isB}A_*\Omega\,ds,\qquad
 Q_*=b(Y^2+\kappa)=H_{y^2},\qquad Q=b(Y^2+h)\ge Q_* .
$$
有
$$
         \boxed{\quad Q_* x\in\bigcap_{r<3/4}
                       \operatorname{Dom}(1+a)^r .\quad}          \tag{1}
$$
同样结论对每个实光滑紧支 $H_g$ 成立。允许反楔，且可取复张成。这样的 $x$ 随 $A_*$ 和 Gaussian 宽度变化在 Hilbert 空间中全系。若采用 [08 的 $\kappa=h$](../../20261211-ising-c4-08-even-spectrum/ward/equality.md)，便有 (1) 中 $Q_*=Q$。于是 $2D=i[a,Q]$ 在这族测试上取值于 $a$ 的负 $1/4+\epsilon$ 阶空间，其中负阶的含义是对每个 $\epsilon>0$，
$$
    |\langle w,i[a,Q]x\rangle|
       \le C_{x,\epsilon}\|(1+a)^{1/4+\epsilon}w\| .              \tag{2}
$$
这里按 $i(aQx-Qax)$ 的弱式读。$Qax$ 的域见下节。尚不足以给 $Dx$ 一个 Hilbert 向量或给 [径向群](../loss/radial.md) 的自伴核。常数可依赖 Gaussian 宽度，未由此去掉 Gaussian。

## 紧平移的图界

使用 [分离横窗 (7)–(8)](disjoint.md#两种有界代表) 的扩楔 $W_x=W(4\delta,-4\delta)$，为避免与本页 $x$ 混淆，记扩楔 Gaussian 算子为 $A_\delta$，对楔代表为 $D_\delta'$，紧截断为 $A_{0,\delta}$，其真空向量为 $x_{0,\delta}$。此次截断取 $T=\gamma\log(1/\delta)$，其中 $0<\gamma<1/20$ 可任意小。该稿 (8) 和 Tomita 恢复仍成立，指数常数改为依赖 $\gamma$ 的正数。紧截断测试的 $u,v$ 离两楔面至少 $c\delta^\gamma$，坐标绝对值至多 $C\delta^{-\gamma}$，横向坐标落在固定紧集。其任意固定 Poincaré 导数的算子范数一致有界。事实上原测试群导数在搬运后最多多付 $C_m e^{C_m|s|}$，被 Gaussian 吸收。

有
$$
  x\in\operatorname{Dom}Q^2,\qquad ax\in\operatorname{Dom}Q,\qquad
  \|Q(x_{0,\delta}-x)\|=O(\delta),\qquad
  \sup_{|w|\le\delta}\|Q a e^{-iwa}x_{0,\delta}\|\le C .             \tag{3}
$$
先看原 $A_*\Omega$ 及其任一固定阶的平移导数。小平移后仍为一固定有界区域内的紧局域光滑测试，$Q,Q^2$ 范数一致有界，见 [跨楔二次域](../review/domain.md#跨楔的二次域)。对 $Q$ 的一致性也可直接由两推进之差在共同域上的等式和 [模尾界](../domain.md#实时间光滑窗) 得出。因有下一阶导数的同一界，小平移在 $Q$ 图范数下 Lipschitz。具体做法是先在有界 $Q$ 谱带上用微积分，再用一致导数界放开谱带。

原点推进满足 $Q e^{isB}=e^{-s}e^{isB}Q$，$a e^{isB}=e^s e^{isB}a$。故原 Gaussian 的两条域结论成立。扩楔推进与原推进之差可写成原推进作用前多一次 $u,v$ 小平移，位移至多 $C\delta e^{|s|}$。当 $|s|\le T$ 时趋零，故上述 Lipschitz 界在 Gaussian 积分后给 $O(\delta)$，截断外尾更小。多一次 $|w|\le\delta$ 的法向平移同理。由此得 (3)。

## 固定横壳的法向细化

取一枚实非负光滑紧支 $g$，支撑在 $1\le|y|\le4$，令 $g_R(y)=R^2 g(y/R)$，$R\ge1$。以下估计也包括一枚 $R=1$ 的任意实光滑紧支窗。记
$$
    G_{R,\delta}=-\int \lambda_\delta'(u)H_{g_R}(u)du,\qquad
    s=\delta^{2\gamma},\quad l_R=c_0s R^2.
$$
$c_0$ 固定充分小。对每个固定 $m>0$，
$$
      \sup_{1\le R\le\delta^{-m}}
           \|G_{R,\delta}x_{0,\delta}\|
           \le C_m \delta^{-1/4-\gamma/2}.                          \tag{4}
$$
证明如下。取光滑 Gevrey $1<\sigma<2$ 阶跃 $\rho$，在 $v\le1$ 为零，$v\ge2$ 为一。把 [分离横窗](disjoint.md) 中正半片的纵窗换成 $\rho_R(v)=\rho(v/l_R)$。对 $y\in\operatorname{supp}g_R$，当 $-2s\le u\le\delta$ 且 $0\le v\le 2l_R$，该区域与 $A_{0,\delta}$ 严格类空。事实上有界 $R$ 时 $v$ 仍小于原测试的正下界，$u$ 大于其上界。足够大的 $R$ 时，横距至少 $R/2$，正的类时间乘积至多
$2(u-u_A)(v-v_A)\le C\delta^{-\gamma} l_R=o(R^2)$。作相同估计可兼顾 $v$ 在 $[-\delta,0]$ 的部分。对反端使用的任意紧支 $C_1\in M_x'$，$|u|\le\delta$、$v\ge-\delta$ 即保证类空。因此在 (5) 的正端式中可换阶跃，先对 $H_{g_R}$ 再对法向变量分部。换后的 $\rho_R'$ 项仍类空。

以 $j_\delta$ 记
$$
     -\int\lambda_\delta(u)\rho_R(v)g_R'(y)T_{yv}(u,v,y)\Omega\,du\,dv\,dy .
$$
由 [分离横窗 (9)–(12)](disjoint.md#tomita-图的恢复)，
$$
   G_{R,\delta}x_{0,\delta}
       =(D_\delta'-A_\delta)j_\delta+O_N(\delta^N).                 \tag{5}
$$
这里取 $R\le\delta^{-m}$。$H_{g_R}$ 的 $b$ 上盖多付 $C R^2$，横窗缩放和阶跃的 Fourier 半范数至多增加固定的 $\delta$ 逆幂。关于扩楔中心的推进只作用于纵窗与法向窗。因 $4\delta/l_R$ 一致有界，在 $(v+4\delta)/l_R$ 上其 Gevrey 常数可统一。所以 Tomita 恢复中 $C^{n+1}(n!)^\sigma\delta^{-p_0}$ 仍可取 $p_0$ 不依赖 $n$。

取积分一的粗窗 $\lambda_s^-$ 支于 $(-2s,-s)$，固定形状缩放，$j_s^-$ 用此窗代替 $j_\delta$ 中的法向窗。令 $\theta'=\lambda_\delta-\lambda_s^-$，$\theta$ 取紧原函数。守恒
$\partial_uT_{yv}=\partial_yT_{yy}-\partial_vT_{yu}$ 给
$$
   j_\delta-j_s^-=
     -\int\theta\rho_R g_R'' T_{yy}\Omega
        +\int\theta\rho_R' g_R' T_{yu}\Omega .                      \tag{6}
$$
第一项在 $b>0$ 用 $\widehat\rho_R$，其极限见下方。第二项紧含扩楔，又与 $A_{0,\delta}$ 严格类空。故 $D_\delta'-A_\delta$ 作用其上为 $O_N(\delta^N)$。确实可把 $D_\delta'$ 交换到真空上，换 $A_\delta\Omega$ 为 $x_{0,\delta}$，再交换 $A_{0,\delta}$，最后换回 $A_\delta$。两步的误差取 [分离横窗 (8)](disjoint.md) 的图范数和算子范数，$R$ 此处只达固定逆幂，紧窗的有限阶半范数足够。

余下项只需真空范数。变换有
$$
  |\widehat\theta(a)|\le C_N a^{-1}(1+\delta a)^{-N},\qquad
  |\widehat\rho_R(b)|\le C_N b^{-1}(1+l_R b)^{-N}\quad (b>0).
$$
$T_{yy}$ 的权至多 $C ab$，故 (6) 第一项的谱系数界为
$$
                  C_N R(1+\delta a+l_R b+R|k|)^{-N}.
$$
这也足以先加长纵截断后取真空极限，并可在 $b>0$ 验证 (6) 后按应力谱无零动量原子得到向量式。令 $k=K/R$，$b=B/(sR^2)$，$M=N_0/(R\sqrt{\delta s})$。在 $db\,dk\,dM/b$ 的平方积分中，$R$ 次幂恰消，范数得 $O((\delta s)^{-1/4})$，$B$ 近零由 $\delta a\ge N_0^2/(2B)$ 支付。粗窗 $j_s^-$ 的系数界为
$$
             C_N R^2(M+|k|)(1+s a+l_R b+R|k|)^{-N}.
$$
取同一换元且把其中的 $\delta$ 换成 $s$，范数至多 $C s^{-3/2}$。$3\gamma<1/4+\gamma/2$，故两项合给 (4)。

## 大横壳的强尾

对上节的非负横壳，有
$$
        \langle x,H_{g_R}x\rangle\le C R^{-1/8},\qquad
                     \|H_{g_R}x\|\le C R^{-1/32}.                  \tag{7}
$$
只考虑 $R$ 充分大。取原点推进的 $A$ 及其对楔代表 $D'=J_W\alpha_{i\pi}(A)J_W$，$x=A\Omega=D'\Omega$。在各自的 Gaussian 及固定虚位移核上作 $T=\gamma\log R$ 截断，得 $A_R,C_R$。由楔模共轭的几何作用，这两者各在一侧的紧区域，$|u|,|v|\le C R^\gamma$，横向支撑固定。$C_R$ 可分为 Hermitian 实虚部。它与 $A_R$ 的真空向量在每阶平移图上离 $x$ 都为 $O_N(R^{-N})$。因此 $\langle x,H_{g_R}x\rangle$ 在此精度内等于 $\langle C_R\Omega,H_{g_R} A_R\Omega\rangle$，用 $\|g_R\|_\infty\le C R^2$ 即可。$A_R,C_R$ 的各固定阶 Poincaré 算子导数一致有界，故以下实虚部分别给出的 $Z_R=(\Re C_R)A_R\Omega,(\Im C_R)A_R\Omega$ 也是如此。

在 (3) 的 $w=0$ 公式中，可把阶跃换成 $\rho(v/(c_1 R^{2-\gamma}))$。因为共同支撑的正负法向上界均是 $C R^\gamma$，$c_1$ 足够小时，与前一节同样的横距估计适用。记 $j_R$ 为对应 $T_{vv}$ 的平面真空波，以下只使用带 $E^{-m_0}$ 权的波，$m_0$ 固定充分大。变换有
$$
  |j_R(b,k,M)|\le C_N R^3 b(1+R^{2-\gamma}b+R|k|)^{-N}.
$$
由 $b=R^{-2+\gamma}B$，$k=K/R$，$M=R^{-1+\gamma/2}N_0$，得
$$
   \|E^{-m_0} j_R\|\le C R^{5\gamma/4},\qquad
   \|\mathbf1_{a\le R^{-1}}E^{-m_0} j_R\|
           \le C R^{5\gamma/4-1/4}.
$$
第二式只用 $N_0^2\le 2B/R$。$b>R^{-2+2\gamma}$ 的部分由迅降可任意幂小。

剩下 $a>R^{-1}, b\le R^{-2+2\gamma}$，动量方向落在指向一个指定光线的平面角窗，宽 $O(R^{-1/2+\gamma})$。这是由 $p^0=(a+b)/\sqrt2$ 与指定轴分量 $(a-b)/\sqrt2$ 之比得出。对于可作一次空间转动强导数的 $v$，宽 $l$ 的角窗投影 $P_l$ 满足
$$
       \|P_l v\|\le C\sqrt l(\|v\|+\|J_{\rm rot}v\|).
$$
这里投影只在非零空间动量上。对 $t\mapsto P_l e^{itJ_{\rm rot}}v$ 用圆周一维 Sobolev 估计，再用转动平均恰为 $l/(2\pi)$ 倍该处恒等即可。$E$ 与转动交换，因此可用于 $v=E^{m_0}Z_R$，常数一致。与加权平面波配对所得上界是 $C R^{-1/4+7\gamma/4}$。这就证明 (7) 首式。

因共同交换谱上 $0\le H_{g_R}\le C Q_*\le C Q$，由 (3) 得
$$
    \|H_{g_R}x\|^2\le
       \|H_{g_R}^{1/2}x\|\|H_{g_R}^{3/2}x\|
       \le C R^{-1/16},
$$
即第二式。

## 合并

给 $y^2$ 取非负光滑二幂分割，首个紧支项外各项为上述 $g_R$。在共同谱中求和给 $Q_*$。对 $R\le\delta^{-32}$，由 (3)、
$|H_{g_R}|\le C Q$ 和 (4) 得
$$
       \|a\widehat\lambda(\delta a)H_{g_R} x\|
               \le C\delta^{-1/4-\gamma/2}.                         \tag{8}
$$
具体地，取 (4) 中的法向导数磨光，定义见 [分离横窗 (4)](disjoint.md#法向磨光)。把
$e^{iua} H_{g_R} e^{-iua} x_{0,\delta}$ 换成
$e^{iua} H_{g_R} x$，代价至多
$$
  C\|Q(x_{0,\delta}-x)\|+
         C|u|\sup_{|w|\le\delta}\|Q a e^{-iwa}x_{0,\delta}\|
   \le C\delta .
$$
乘 $|\lambda_\delta'|$ 积分只损失常数。余下即带 $i$ 的 (8) 左项，Fourier 核取 $e^{iua}$。首个有符号紧窗也可用 $Cb$ 上盖。

$R>\delta^{-32}$ 时，直接按 (7) 和 $\|a\widehat\lambda(\delta a)\|\le C/\delta$ 求和，只损失常数。低壳共 $O(1+|\log\delta|)$ 项。由于 $\widehat\lambda$ 在零附近离开零，在 $a\in[N,2N]$ 取 $\delta=c/N$，得到
$$
        \|\mathbf1_{N\le a\le 2N}Q_* x\|
             \le C_\gamma (1+\log N) N^{-3/4+\gamma/2} .
$$
让 $\gamma$ 任意小，二幂求和得 (1)。只取一个紧窗则直接由 (8) 得同一结论。

## 仍缺

(6) 把高频困难压到一枚 $T_{yy}$ 的体积项。三维二点谱只给该项 $O((\delta s)^{-1/4})$，没有在本页证明 $O(1)$。这一步若要读出逐向量 $Dx$，还须控制其与 $D_\delta'-A_\delta$ 复合作用的实际范数。
