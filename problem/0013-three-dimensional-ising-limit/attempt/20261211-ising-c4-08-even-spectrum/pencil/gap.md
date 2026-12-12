# 把反轴剪切接触推到两磁点之间

本端 Lacia，条件证明。使用[完整剪切分布](slant.md)的物理输入、t16w [剖面支撑与质心 (1)–(3)](../../20261211-conformal-locality/shellflux/profile.md)、[转动的支撑性质 (4)](../../20261211-conformal-locality/midpoint/direction.md#转动的支撑性质)、07 [有限传播 (3)](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md)、02 [低频圆盘 (4)](../../20261211-ising-c4-02-entropy/front/thin.md#低频圆盘中的指数衰减)及其候选上游。以下对输入与原稿相同的实源 $w$ 工作，始终只将自旋矩施于测试侧。

## 结论

仍取分离的横区间 $I<J$ 及实 $\eta\in C_c^\infty(I\times J)$，$Z_t$ 是反轴 $v=0$ 上的纵向剪切二磁词。现在允许 $\operatorname{supp} h$ 在 $I,J$ 之间，只须与 $\overline I\cup\overline J$ 有正距。分割支持后也允许两侧外段并用。仍有[剪切稿 (1)–(2)](slant.md#完整的读数)的有限阶实分布 $T$，支在 $[y_-,y_+]$，满足
$$
 \boxed{\qquad
      T(1)=0,\qquad
       \lim_{\epsilon\downarrow0}
                 \Im\langle W(f_\epsilon),Z_t\rangle
           =\frac14 T\left(Y\longmapsto\int_{-\infty}^{tY}q(u)du\right) .
      \qquad}                                                       \tag{1}
$$
其中 $f_\epsilon(u,v,y_0)=q(u)\theta_\epsilon(v)h(y_0)$，$\theta_\epsilon$ 为沿 $v$ 的实光滑紧支近似单位。固定 $q,h$ 后仍可在任意紧 $t$ 段上求每一固定阶导数。每个 $l\ge1$ 的 $T(Y^l)$ 仍由[接触稿 (2)、(7)](cusp.md#大质量端)给出。与外段不同，质量带要用下面的光滑和法，不能分别对每一锐质量带作同样的尾估计。内段没有给定单个自旋符号。

以下取 $h$ 紧支在两端空隙内。设 $\rho$ 为偶实 Gevrey 二阶紧窗，$|s|\le1$ 处为一，$|s|\ge2$ 处为零。用 $\rho(M)$ 及
$$
           \chi(M/A)=\rho(M/(2A))-\rho(M/A),\qquad
                       A=1,2,4,\ldots
$$
作和。写 $T_s$ 如[剪切稿 (6)](slant.md#从移频到任意窗)，即在接触配对的右槽另乘
$\overline{\widehat\theta(s(M^2+k^2))}$，$s\ge0$，$s=0$ 时为一。$T_{s,A}$ 表相应 $\chi(M/A)$ 片。关键是对任意 $N$，存在 $C_N,m_N$ 使
$$
 \boxed{\quad |T_{s,A}(e^{irY})|
           \le C_N A^{-N}(1+|r|)^{m_N}
                     \qquad(s\ge0,\ A\ge1,\ r\in\mathbb R).\quad}   \tag{2}
$$
常数只用 $\eta,h,\theta$ 的固定支撑和依赖于 $N$ 的有限个半范数。

## 一枚固定的内位置乘子

在空隙中取固定的实 Gevrey 二阶紧窗 $\xi$，在 $\operatorname{supp}h$ 的邻域为一。取实 $g_0\in C_c^\infty(\mathbb R)$，$0\le g_0\le1$，在零点附近为一，支撑半宽小于 $\operatorname{supp}\xi$ 到端点区间距离的一半。以下使用有界内部乘子 $P=\mu(g_0)$，$0\le P\le1$。由[点源 (2)](../../20261211-ising-kac-fold/mellin/source.md#从正长度消失到剖面荷)和端点剖面，
$$
       P w=w,\qquad
       P v_q=0,\qquad v_q=\widehat{\xi\zeta}(q)
                        \quad\text{于 }(\operatorname{Dom}M)^* .
                                                                    \tag{3}
$$
第二式可先在 $Y$ 窗内写
$P=\int g_0((Y+x)-Y)\mu(dx)$。在 $\operatorname{supp}\xi$ 内对第二个 $Y$ 作带截断的 Fourier 级数，每份剖面在两端区间均为零，乘子链式给零。级数可在任意固定个所需导数下一致绝对收敛，故乘 $\xi$ 后对 $Y$ 作 Fourier 取值即可。取值的图费用由[双磁波 (2)](../../20261211-conformal-locality/shellflux/pair.md#横轴两点的真空波)对偶作用于 $e^{iqY}\xi(Y)$ 乘质量图向量得到。

记 $\mathcal J=MS$。以下使用两个支撑结论。

* $\cos(tM)$ 在 $P$ 坐标有有限速度 $C_0$，因为 $\Gamma(P)=\operatorname{Var}_\mu g_0'\le C_0^2$，按 07 的有限传播作用于光滑 Lipschitz 复合即可。故若 $B$ 是偶 Schwartz 函数，Fourier 原像支在 $[-c,c]$ 且 $cC_0<1/8$，则 $B(M)v_q$ 支在 $P\le1/4$。将 $B(M)$ 移给 $P>1/4$ 的普通测试，得到质量图向量且支在 $P>1/8$，再用 (3)。反方向 $B(M)w$ 支在 $P\ge3/4$。使用支撑时可把 $P$ 的谱指标换成稍宽的光滑截断。光滑函数 $b(P)$ 对 (3) 的两槽分别按 $b(1)$ 和 $b(0)$ 起作用，由图中的指数公式或 Fourier 积分即知。
* 对 $u\in\operatorname{Dom}M\cap\operatorname{Dom}\mathcal J$，若 $u$ 支在 $P\le1/4$，则 $\mathcal J u$ 也有此支撑。直接在 [t16w 转动支撑稿的乘子证明](../../20261211-conformal-locality/midpoint/direction.md#转动的支撑性质)取 $H=P$，函数及其必要导数在 $[0,1/4]$ 邻域为零。双交换项是乘子，配对中的各项皆为零。不需由 $\mu(g)\uparrow\Lambda^2$ 反推小端的共同支撑。

特别地，只要 $B(M)v_q$ 有任意固定次数的 $\mathcal J$ 及质量图，就有
$$
                 \langle w,\mathcal J^j B(M)v_q\rangle=0
                                      \qquad(j=0,1,\ldots).          \tag{4}
$$
这不要求 $\mathcal J$ 的谱投影保持任何一枚 $P$ 带。

## 测试的联合尾

在 $L\ge1,\ j\ge C(1+L+|q|)$ 有
$$
        \|\mathbf1_{\{M\le L,\ |S|\ge j\}}v_q\|
                         \le C e^{-c\sqrt j}.                       \tag{5}
$$
确实 $v_q$ 是 $\widehat\zeta$ 与 $\widehat\xi$ 的实轴卷积。$|q-q'|\le c_1 j/2$ 的部分用 02 低频圆盘的自旋尾，先令 $|q|\le c_1 j/2$，$c_1$ 为小固定数。其余用 $|\widehat\xi(q-q')|\le C e^{-c\sqrt{|q-q'|}}$ 和[接触稿 (8)](cusp.md#大质量端)的零次上盖。故对某个固定 $d_0$，
$$
 \|\mathbf1_{\{M\le L\}}\mathcal J^j v_q\|
      \le C(1+L+|q|)^{d_0}
               \big[C(1+L+|q|+j^2)\big]^{2j}
                                  \qquad(j\ge0).                    \tag{6}
$$
这是将 $|S|$ 先限到 $C(1+L+|q|)$ 再对其余部分用 (5) 积分或求和。于是 (4) 中的图条件已经满足。

## 只保留短移频

取 $b_0=1/32,\ b_1=1/8$，以下字母 $b_i$ 只表幂。由[剪切稿 (3)](slant.md#从移频到任意窗)，$T_{s,A}(e^{irY})$ 在 $k$ 积分中的乘子是
$$
    m(k,M,S)=\overline{\widehat\theta(s(M^2+k^2))}
       \exp\!\left(i S\int_{k-r}^k
                                  \frac{2M}{M^2+x^2}\,dx\right)
$$
乘 $\chi(M/A)$，测试为 $\widehat\zeta(k-r)$。若 $|r|>A^{b_0}$，用普通多项式上盖并增大 (2) 的 $m_N$ 即可。若 $sA^2>A^{b_0}$，用 $\widehat\theta$ 的迅降得到 (2)。故只需
$$
                      |r|,\ sA^2\le A^{b_0}.
$$
在 $k$ 上将 $m$ 展至 $d-1$ 阶。按[剪切稿 (4)–(5)](slant.md#从移频到任意窗)，余项至多 $C_d A^{\sigma+c_0-d}(1+|r|)^{2d+c_0}$，取 $d$ 足够大。多项式项乘 $k^j$ 后，其 $k$ 积分是 $Y$ 端在 $h$ 的导数上的配对。因此每一项中均可精确插入 $\xi(Y)$，即把 $\widehat\zeta(k-r)$ 换成 $v_{k-r}$。可先限有限角，用 (8) 或 (6) 去掉。插入后在 $|k|>A^{b_0}$ 用 $\widehat h$ 的迅降，费用任意逆 $A$ 幂，只用固定 $d$ 阶角矩。于是还需对 $|q|=|k-r|\le 2A^{b_0}$ 估计
$$
          \left\langle w,\ \chi(M/A)c_l(M,S)v_q\right\rangle,
        \qquad c_l(M,S)=\partial_k^l m(0,M,S),\quad 0\le l<d .       \tag{7}
$$
此时不再有横频积分问题。以下对上述 $q,r,s$ 一致。

## 角多项式及质量传播

令 $K=\lfloor A^{b_1}\rfloor$。将 (7) 中指数的 Taylor 级数取至 $K$ 次后再求 $k$ 导数。得到
$$
       \chi(M/A)c_l(M,S)
          \ \simeq\ \sum_{j=0}^K
               p_{j,l}(M/A)\,(\mathcal J/A^2)^j .                   \tag{8}
$$
这里 $p_{j,l}$ 在正轴支在 $[1,4]$，在负轴作偶延拓。对 $|S|\le C_2 A$，原相位在 $|k|\le1$ 的复盘中上盖 $C |r|$，因为 $M\asymp A$。$\widehat\theta$ 的共轭按实轴共轭的整延拓读，在这个盘中至多 $C e^{C A^{b_0}}$。指数级数尾和 Cauchy 估计给出任意逆 $A$ 幂误差。$C_2$ 取大到 (5) 在 $|S|>C_2 A$ 成立。该区间的原系数只花固定角幂，截断多项式至多花
$C e^{C A^{b_0}}(1+|S|/A)^K$ 乘 $K+1$。由于 $b_1<1/2$，(5) 支付后仍为任意逆 $A$ 幂。这里的截断只用来估算余项，(8) 的每一项最终都作用于未截自旋的 $v_q$。

具体的系数在 $M/A=z\in[1,4]$ 邻域内，除 Gevrey 截断外来自
$$
    \overline{\widehat\theta(s(A^2z^2+k^2))}
           \frac1{j!}\left(
             \frac{i A}{z}\int_{k-r}^k
                         \frac{2Az}{A^2z^2+x^2}\,dx\right)^j .
$$
在 $z$ 的固定小复邻域、$|k|\le1$，所有 $j\le K$ 的这个表达式均受 $C e^{C A^{b_0}}$ 控制。因此
$$
       \|p_{j,l}^{(m)}\|_\infty
                 \le C_l^{1+m} (m!)^2 e^{C_l A^{b_0}}.
$$
对其依赖 $z$ 的 Fourier 变换，及任意 $n$ 阶频率导数，由乘 $z^n$ 后的同一圆盘估计、实分部和取最优阶，得
$$
       |\partial_\tau^n\widehat p_{j,l}(\tau)|
             \le C_l^{1+n}\exp(C_l A^{b_0}-c_l\sqrt{|\tau|}).
$$
用固定偶 Gevrey 二阶窗截 $\tau$ 到 $|\tau|\le cA$，在半宽 $cA/2$ 内保留。这里 $c$ 如 (4)。逆变换后记相应的 $M$ 函数为 $B_{j,l,A}$。对 $0\le n\le 5K+2d_0+10$，
$$
  |p_{j,l}(M/A)-B_{j,l,A}(M)|
       \le e^{-c_3\sqrt A}\,(1+M/A)^{-n}                            \tag{9}
$$
在充分大 $A$ 上一致。事实上先用 Fourier 尾，再对 $\tau$ 分部 $n$ 次；增加的 $(C_l)^n(n!)^2$、$(1+M/A)$ 换算常数及少量 $A$ 幂都由 $\exp(o(\sqrt A))$ 吸收。

取 $n=5K+2d_0+10$，$d_0$ 必要时取整。由 (6)，在 $M\le 2A$ 用 (9) 所付费用至多为 $e^{-c_3\sqrt A}$ 乘 $A$ 的固定幂及 $C^K$。在 $M\asymp 2^i A$ 上，额外的 $2^{i(2j+d_0+\sigma)}$ 由 (9) 支付。故将 (8) 各项的质量系数换成 $B_{j,l,A}$ 后，(7) 的误差合计仍为任意逆 $A$ 幂。每一替换项由 (4) 恰为零。这证明 (2)。

## 实性与常数项

低质量端只用 $\mathscr R$ 实轴酉性和 $M\le2$ 的负图，方法同[剪切稿](slant.md#从移频到任意窗)。(2) 足以在 Fourier 反演后得到 $T_s$ 在紧支光滑测试上的共同有限阶界及其向 $T$ 的逐测试极限。对 $g$ 的支撑只用反轴端点谱，故 $T$ 仍支在 $[y_-,y_+]$。对于 $g=1$，$\mathscr R\widehat\zeta=\widehat\zeta$，每个部分和是
$$
              \langle w,\rho(M/L)\widehat{h\zeta}(0)\rangle
$$
其中 $L$ 为一列两倍尺度。在 (3) 中用 $h$ 替代 $\xi$ 仍有 $P\widehat{h\zeta}(0)=0$。以 (9) 的固定阶版本将 $\rho(M/L)$ 换成有限传播乘子，上式趋零，故 $T(1)=0$。这里没有对未正则化的两个负阶分布直接作内积。

实性可先由[剪切稿 (7)](slant.md#从纵向频率撤回)对积分零的 $q$ 计算。在 $t=0$ 求 $l\ge1$ 阶导数再令 $\epsilon\downarrow0$，得到[接触稿 (3)](cusp.md#剪切公式)。取实 $q$ 避零且积分零，使 $\int q^{(l-1)}(u)/u\,du\ne0$，例如在正半轴两处取面积相反的短窗。对充分小 $t,\epsilon$，两磁点处于源的共同一侧，且三份横支撑严格分离，故导数为实，得 $T(Y^l)$ 实。紧支分布由所有矩唯一确定，于是 $T$ 实。再按[剪切稿末节](slant.md#从纵向频率撤回)对任意实 $q$ 去掉常数项，得到 (1)。

在 (1) 中如需把 $\eta$ 改成分离区间上的有限和，按同一公式逐项使用即可。因此针对任意两枚不同横坐标，凡源横坐标避开这两点的测试，都可用有限分割处理。内段不再缺上述接触读数的定义。这里只证明其存在和取值公式，未证明该实分布为零。
