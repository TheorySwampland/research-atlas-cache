# 调和波参数和横向测试频率的独立选取

沿用[静止转动 (1)–(8)](moment.md)的单切线输入。这里把应力波中的调和参数 $p$ 与横向 Fourier 频率 $k$ 分开。使用[应力波与闭楔测试 (3)](packet.md#从有界代表到应力柱)、[一般剖面的推进 (1)](widen.md)、07 的[仿射式 (1)、(4)](../../20261211-ising-c4-07-radial-comparison/wave/affine.md)和[虚推进 (1)–(8)](imaginary.md)。实 $g$ 光滑紧支，在两个固定分离横窗邻域内分别仿射。仍用
$$
      Z_p=J_t[M^2/(M^2+p^2)]+J_w[pM/(M^2+p^2)],
     \quad J=MS,\quad L=M^2+k^2,\quad R_g=G_g-g(Y) .
$$
$J$ 为静止转动，$k$ 为横向动量，$Y=i\partial_k$。$q(b)$ 是[转动稿 (2)](moment.md)的对数 Gaussian，$[\,\cdot\,]$ 为对 $q(b)\,db/b$ 的平均，$E_b=\exp(-\epsilon L/(2b))$。本页 $\epsilon$ 为双磁波的小时，$e$ 是调和波的高端截断长度。先说明保留高端时的结论，下一页单独撤去它。

## 保留高端截断

取任意固定的非零实 $p$ 及紧邻域 $I_p\Subset\mathbb R^\times$。令 $0<\nu<1/2$，$h_0$ 为 $(1,2)$ 内光滑非负紧支窗，使 $\int h_0(c)e^{-c^\nu}dc=1$。置
$$
   H_0(w)=\int h_0(c)\exp\big(-(w+c)^\nu\big)\,dc .
$$
主值定义在割面 $\mathbb C\setminus(-\infty,-1]$。允许把 $H_0$ 换成有限份 $H_0(2^{-j}w)$ 的实线性组合 $H$，$j\ge0$，保持 $H(0)=1$。若给定 $n$，由 Vandermonde 插值可使 $H(w)=1+O(w^n)$。

给定横窗 $I_1<I_2$，取 $\chi\in C_c^\infty(\mathbb R)$ 实，在两窗的整个凸包的稍大邻域恒一。取 $\eta$ 实光滑紧支在 $I_1\times I_2$，$\zeta_\eta,Q_g\eta$ 同[静止转动稿](moment.md#记号与结论)。定义
$$
       u_{p,e}=H(e^2 M^2)Z_p,\qquad
       \psi_{p,k_0,e}(Y)=\chi(Y)e^{ik_0Y}u_{p,e}.
$$
这里 $k_0$ 是可独立选取的实数。对于某个固定 $\kappa>0$，令 $e=\epsilon^\kappa$，则对任意固定 $K_0$ 有
$$
 \boxed{\begin{split}
   &\big[ \langle R_g\psi_{p,k_0,e},E_b J\zeta_\eta\rangle
              -\langle R_g J\psi_{p,k_0,e},E_b\zeta_\eta\rangle\big]\\
   &\hspace{15mm}
        =\langle\psi_{p,k_0,e},Q_g\eta\rangle+O(\epsilon^\gamma)
               \qquad (p\in I_p,\ |k_0|\le K_0)
 \end{split}}                                                       \tag{1}
$$
其中 $\gamma>0$，对 $k_0$ 的任意固定阶微分也有同一幂次。$\gamma,\kappa$ 可与 $K_0$、微分阶数及 $H$ 的有限组合项数无关，常数可依赖这些选择。$\kappa$ 可在一个固定正上界内任意减小。此处的 $\psi$ 是内部质量方向 $u_{p,e}$ 乘横向位置上的显式测试，没有在 $K_0$ 之外的频率给共同常数。

## 一份真实的楔内应力窗

先取 $a_0>0$ 小到 $3a_0<\inf_{p\in I_p}|p|$，可稍扩大 $I_p$ 而保持。令 $\varrho(p)$ 光滑紧支在扩大段内，$F(k)$ 光滑紧支于 $|k|<2a_0$。取
$$
           v(Y)=F^\vee(Y)\int\varrho(p) u_{p,e}\,dp ,
       \qquad F^\vee(Y)=\int e^{ikY} F(k)\,\frac{dk}{2\pi}.
$$
主张对 $v$ 和 $Yv$ 可使用[静止转动 (3)–(5)](moment.md#两份法向导数)，误差至多 $C e^{-m}\epsilon^{\gamma_0}$，其中 $\gamma_0>0$，$C$ 只付两测试的固定有限阶半范数及固定的 $H$。为免歧义，此处 $e^{-m}$ 是截断长度 $e$ 的负幂。以下始终只取 $e$ 足够小。

用 $w=2ab$，$\Im a<0$，$\Im b>0$。横频 $k$ 仍为实。考察
$$
 \begin{split}
      A_j(w,k)&=\int\frac{p^j\varrho(p)}{w+p^2-k^2}\,dp
                                    \qquad (j=0,1),\\
      F_j(a,b,k)&=q_{d-c_0}(\log b-x_0)\,F(k)
                     H(e^2(w-k^2))\,A_j(w,k),\qquad 0<c_0<d.
 \end{split}                                                         \tag{2}
$$
$A_j$ 是正紧段光滑密度对 $1/(w+r)$ 的积分，因 $r=p^2-k^2$ 在所用支撑上远离零，且 $p$ 段可分别在正负侧处理。它在割面两岸分别光滑，包括各阶 $k$ 导数，任一固定阶半范数仅用 $\varrho$ 的固定有限阶导数。事实上将 $w$ 导数分部到密度上，再在可能的实极点附近减去一阶常值，常值部分在对称小区间可用对数之差。对平滑性也可直接将该光滑密度的 Fourier 变换作半轴积分，按 $\Im w$ 的符号选半轴。$|w|$ 足够大时直接用分母上盖。对 $H$，可将各固定阶导数在 $c$ 上分部至 $h_0$，所以即使在割线两岸仍有各阶光滑性。其在闭割面大端有任意幂衰减。只须 $e^2(2a_0)^2<1/2$，代入 $H(e^2(w-k^2))$ 的整个正实 $w$ 轴都在解析域内。

由此，(2) 在实 $(a,b,k)$ 上取的边值为 Schwartz 函数，且任一固定 Schwartz 半范数按 $e^{-1}$ 有多项式费用。具体在 $b=0$ 处，$q_{d-c_0}$ 按 $\log b$ 的实部提供正负任意幂；在 $a=0,b\ne0$ 的邻域，$w$ 近零的表达本身解析，不需在 $a$ 上作零端截断。$a$ 的幂由 $w$ 及 $b^{-1}$ 支付。两岸值在 $a,b$ 同号时使用 $w>0$ 的同一解析值，在异号时按乘积从哪一岸靠近取值。整个估计允许乘固定多项式与 $b^{-1}$ 的任意固定次幂。由于 $w=2ab$ 总在割面内，可按[闭楔稿的轮廓](packet.md#两个半平面内的构造)在每个变量依次闭合，所有这些窗的逆变换均支在闭楔 $u\le0,\ v\ge0$。

在正壳取 $F_0$ 乘对应于 $M^2 t$ 的应力组合，$F_1$ 乘对应于 $M w_0$ 的应力组合，两列分别由
$$
       M^2 t=\frac{2ab-k^2}{b^2}T_{vv}+\frac12\Theta,\qquad
       M w_0=\frac{b T_{vy}+k T_{vv}}{b^2}
$$
给出，其中 $w_0$ 为剪切偏振标号。合并再以 $q_{c_0}$ 作推进卷积，即得 $q(b)v(Y)$。这一步是真实应力测试的构造，若只取单个 $p$ 而没有先用 $\varrho$ 积分，(2) 在负实 $w$ 处有极点，不能直接声称实边值为 Schwartz。$q(b)Yv$ 则与[静止转动稿 (3) 后](moment.md#两份法向导数)一样，以一次 $G=bY$ 的无穷小作用实现。

于是可对该 $v$ 应用 (1) 两边之差的 $C e^{-m}\epsilon^{\gamma_0}$ 上盖，暂时没有 $\chi$。确切地说，[转动稿 (5)](moment.md#从局部推进中分出转动)只用两份形如 (2) 的闭楔输入、$k\zeta_\eta$ 的共同平移公式和 $H_g$ 的图界。$[J,G_g]$ 可以改用 $R_g$，因 $J$ 与 $g(Y)$ 对易。两个 $v$ 及所需微分波高能图均由闭楔构造保证。有限半范数及 $m$ 的阶数只与上游固定估计有关，换用有限份 $H_0(2^{-j}w)$ 仅改变常数。

## 先限制横坐标

$\zeta_\eta$ 和 $Q_g\eta$ 的横向位置支撑在两横窗的凸包内，见[端点插值](profile.md)及[半圆式](../midpoint/arc.md)。$J\zeta_\eta$ 的热截断在该凸包任意稍大邻域外有任意幂小量。具体令 $d_F$ 同[虚推进稿](imaginary.md#结论)，有
$$
       \operatorname{dist}(Y,\operatorname{conv}(I_1\cup I_2))
                          \le d_F(p_{\rm pos})
$$
对联合乘法谱的概率 $p_{\rm pos}$ 成立，因为 $Y$ 是其质心。故在上述 $v$ 中乘 $\chi$ 对 (1) 中两边之差只增加 $O_n(e^{-m'}\epsilon^n)$。这里 $J$ 与 $\chi$ 对易，$u_{p,e}$ 和 $Ju_{p,e}$ 的普通范数只需固定的 $e$ 逆幂，另一槽由[虚推进 (2)](imaginary.md)在 $\epsilon/(2b)\le1$ 使用，其余部分由 $q(b)$ 的全部负矩支付。这样就可以在固定紧横盒中取复 Fourier 参数。

## 从小频段传播到任意固定频段

令 $A_\epsilon(p,z)$ 为 (1) 左边减右边，取
$\psi=\chi(Y)e^{i\bar z Y}u_{p,e}$，暂时 $e$ 未与 $\epsilon$ 绑定。第一槽反线性，所以 $A_\epsilon$ 对 $z$ 整。对 $p$ 在前述实紧段和每个 $R>0$，有
$$
         \sup_{|z|\le R,\ j\le n}
                       |\partial_p^j A_\epsilon(p,z)|
               \le C_{R,n}e^{-m_1}\epsilon^{-m_1}
                                         \quad(n=0,1,\ldots),       \tag{3}
$$
其中 $m_1$ 固定，不随 $R,n$ 增加。确实 $M^2/(M^2+p^2)$ 和 $pM/(M^2+p^2)$ 的 $p$ 导数均在正负实紧段有一致上盖，各阶只改常数。$Z_p$ 两列的固定质量图用 $H$ 支付，$J$ 多一份 $M$。$E_b\zeta_\eta,E_b J\zeta_\eta$ 由[虚推进稿 (4)](imaginary.md#转动是真实局域微分)用 $(1+2b/\epsilon)^2$ 上盖。$Q_g\eta$ 本身只需一阶质量和横向图。$z$ 的固定阶导数也有相同上盖，因 $\chi$ 的支撑固定。

用前两节的估计，在小实频段 $|k|\le a_0$ 和 $p\in I_p$ 上，$A_\epsilon(p,k)$ 用 $\varrho(p)F(k)$ 测出的配对为 $O(e^{-m}\epsilon^{\gamma_0})$ 乘有限半范数，按第一槽约定取共轭不影响估计。取 $e=\epsilon^\kappa$，$\kappa>0$ 先足够小。将两个实测试分别取为宽度 $\epsilon^\lambda$ 的消矩近似单位，$\lambda>0$ 足够小，保留 $\epsilon^{\gamma_0/2}$。近似单位允许变号，矩消至任意预设阶，固定半范数在缩放时的幂次不依赖消矩数。由 (3) 取消矩数充分大，得到
$$
           \sup_{p\in I_p,\ |k|\le a_0}|A_\epsilon(p,k)|
                                      \le C\epsilon^{\gamma_0/2}.   \tag{4}
$$

最后在删去线段 $[-a_0,a_0]$ 的复平面用函数
$$
     G(z)=\log\left|\frac{z}{a_0}
                      +\sqrt{(z/a_0)^2-1}\right|,
$$
平方根在无穷处取 $z/a_0$ 的支。$G$ 正调和，线段两面取零，在无穷处像 $\log|2z/a_0|$。固定 $K_0$ 后取 $R$ 充分大，使
$$
       \frac{\sup_{|z|\le K_0+1} G(z)}
                   {\inf_{|z|=R}G(z)}
               <\frac{\gamma_0}{4m_1(1+\kappa)+2\gamma_0}.
$$
在半径 $R$ 的割圆盘内，按 (4) 和 (3) 对 $\log |A_\epsilon|$ 用最大值原理，以边界常数间按 $G(z)/\inf_{|z|=R}G(z)$ 的线性插值为上盖。得 $|z|\le K_0+1$ 时 $|A_\epsilon|\le C_{K_0}\epsilon^{\gamma_0/4}$。零点处按次调和函数取值即可。再用 Cauchy 估计便得 (1) 和各阶 $k_0$ 微分。这一步的关键在于 (3) 中的幂与复圆半径无关。

**范围**　(1) 的 $K_0$ 固定，不提供 $K_0\to\infty$ 的多项式常数。它尚不允许任意光滑紧支横窗代替 $\chi(Y)e^{ik_0Y}$。$p$ 与零留有正距。
