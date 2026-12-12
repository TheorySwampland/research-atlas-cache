# 截锥期望、时间轴质量谱与相对熵

Lacia，`ising-02`。沿用[截锥稿](../charge.md)、[时间轴投影](../axis.md)、[严格滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)和[单磁质量谱](../../20261211-conformal-locality/light/scalar.md)的候选前提。回归部分另用[原格回归 (6)–(7)](../balance/return.md#正性和较弱的端点条件)。只考虑题定临界自由态的单位距二点为一的实际切线。下面使用原始时间轴谱，允许质量原子，无须先做任何伸缩混合。

## 逐条不等式

令 $K_X$ 为二点，$\sigma_s X=X(e^s\,\cdot)/\sqrt{K_X(e^s)}$。沿用[截锥极限](outer.md#结论)中的 $k_X(r)$，可取磁场网或增广网。取实数
$$
   \Phi(X)=\frac1\pi\int_0^\infty
      \frac{\log K_X(e^{-h})-\log K_X(e^h)}{\sinh h}\,dh .
$$
它连续有界，沿对数伸缩的导数 $\dot\Phi$ 也连续有界。在 $K_X(r)=r^{-2d}$ 时 $\Phi(X)=\pi d$。

记 $w(E)=2\pi\rho_X((0,E])$，则 $K_X(r)=\int_0^\infty e^{-rE}w(E)dE$。在实线定义概率密度与相对熵
$$
  p_h(x)=\frac{e^{x-e^x}w(e^{x+h})}{e^{-h}K_X(e^{-h})},\qquad
  H_X(h)=\int_{\mathbb R}p_0\log\frac{p_0}{p_h}\,dx .
$$
这里 $H_X(h)$ 专指相对熵，和[压力核](vertical.md)区分。则
$$
 \boxed{\quad
  2 k_X(1/2)\ \ge\ \dot\Phi(X)+\mathcal D(X),\qquad
  \mathcal D(X)=\int_0^\infty
       \frac{\cosh h}{\pi\sinh^2h}
                 \big(H_X(h)+H_X(-h)\big)dh\ \ge0 .
                  \quad}                                          \tag{1}
$$
极限和耗散允许正无穷。$\mathcal D(X)=0$ 当且仅当二点是纯幂。更进一步，
$$
     \boxed{\qquad X\text{ 不是整场固定点}
           \quad\Longrightarrow\quad 2k_X(1/2)>\dot\Phi(X).
            \qquad}                                               \tag{2}
$$
特别，若能证明每条实际切线有 $2k_X(1/2)\le\dot\Phi(X)$，则已无非固定切线。也可只求下述无权平均的反向。此处未证明任何一种上界。

## 未平滑的比较图

由单磁谱和滑动幂有
$$
   w(E)\asymp K_X(1/E)/E,\qquad
   |l(x+y)-l(x)|\le C+(2\beta-1)|y|,\qquad l(x)=\log w(e^x).
                                                                    \tag{3}
$$
上界由 $K_X(1/E)$ 的质量表示。对下界，$A>1$ 时
$$
    K_X(A/E)\le (E/A)w(E)+e^{-A/2}K_X(A/(2E)).
$$
取 $A$ 充分大，用滑动幂控制两处二点比即得。在零端 $w(E)\ge c E^{2\beta-1}$，在无穷端 $w(E)\le C E^{2\beta-1}$，且 $2\beta-1<1$。

按[正半时间轴图](outer.md#时间轴图的相位)取 $|y|<\pi/2$ 上的实调和延拓 $U(x,y)$，两边边值均取 $l(x)/2$。$U$ 按[显式 Poisson 核](../../20261211-conformal-locality/light/strip.md#实对数模的指定)定义。由 (3) 及核的一阶矩，$|U(x,y)-l(x)/2|\le C$，且在 $l$ 的连续点趋边值。取中线上为零的调和共轭 $V$，有
$$
   O(z)=\exp\big((U+iV)(\log(-iz))\big),\qquad
   |O(z)|\asymp\sqrt{w(|z|)},\qquad \Im z>0 .
$$
给出边值的细节，避免使用 $l$ 的连续性。取
$$
         g_\theta(x)=e^{(x+i\theta)/2-e^{x+i\theta}/2}
                                 O(e^{x+i\theta}),\qquad
                       0<\theta\le\pi/4.
$$
它在全条带内有一致的两端指数衰减。用 $\widehat g(\xi)=(2\pi)^{-1/2}\int e^{-i\xi x}g(x)dx$。轮廓移动得 $\widehat g_\theta=e^{-(\theta-\pi/4)\xi}\widehat g_{\pi/4}$。由一致二次界和 Fatou，$e^{\pi\xi/4}\widehat g_{\pi/4}\in L^2$，这定义 $\widehat g_0$。支配收敛给 $g_\theta\to g_0$ 于 $L^2$。沿子列得 $O$ 在正轴的径向几乎处处边值，负轴由 $O(-\bar z)=\overline{O(z)}$ 给出。单调的 $w$ 几乎处处连续，故 $|O(E)|^2=w(|E|)$。

同[正半时间轴图的密度证明](outer.md#时间轴图的相位)，公共轴空间此时只取单枚切线，等距于 $L^2(\mathbb R_+,w(E)dE)$。两槽乘 $O(E),\overline{O(E)}$ 后，正半时间轴图恰为无权图。具体地，若 $F$ 是正时间半轴内紧支光滑测试的 Fourier 像，则 $OF$ 和 $F/O$ 在两端的上盖与该证明相同。逆变换的轮廓先沿两条辐角 $\theta,\pi-\theta$ 的射线，在内外圆弧闭合，再沿前述子列趋边，(3) 使 $F/O$ 在原点至多 $C|z|^{-(2\beta-1)/2}$。因而两者逆像支在真正时间内，$F/O$ 的逆像可在一次 Sobolev 范数内以该类测试逼近。空间近似单位和有界截断给该图嵌入磁场全锥图。

在无权空间令 $E=e^x$，以 $e^{x/2}$ 搬到 $L^2(dx)$，比较生成元为 $-i\partial_x$，轴波 $\psi_X(1/2)$ 正好是 $g_0$。其负谱有指数尾，但此处不假设正谱有一阶矩。由[预解比较](../charge.md#域与极限)，
$$
  k_X(1/2)\ge\int \xi|\widehat g_0(\xi)|^2d\xi
      =\lim_{\theta\downarrow0}\langle g_\theta,-i\partial_x g_\theta\rangle .
                                                                    \tag{4}
$$
预解中负谱的绝对可积性足够，因为单个谱值的预解差全程同号，正谱部分按 Tonelli。末式由 $\xi e^{-2\theta\xi}$ 随 $\theta$ 下降单调增大，固定内点给可积下盖。这样即使 $w$ 有跳跃也无需交换两个无界期望的极限。

## 条带内的精确分解

置 $a=\pi/2-\theta$，$c=\pi/(2a)$，$l_\theta(x)=2U(x,-a)$。其正阶导数对固定 $\theta$ 有界。将条带缩到 $|y|<a$，两侧边值同为 $l_\theta/2$，因 $U$ 关于 $y$ 偶。按同一 Poisson 公式或线性增长下条带解的唯一性，$U$ 也是这份边值的调和延拓。唯一性可在矩形上用 $\epsilon\cosh(\delta x)\cos(\delta y)$ 比较，$\delta a<\pi/2$，先送宽度至无穷，再送 $\epsilon$ 至零。下边的外法向导数为 $\frac12 L_a l_\theta$，其中
$$
 \begin{aligned}
  L_a f(x)&=\int_0^\infty \nu_a(h)
          \big(2f(x)-f(x+h)-f(x-h)\big)dh,\\
  \nu_a(h)&=\frac{\pi}{4a^2}\frac{\cosh(ch)}{\sinh^2(ch)} .
 \end{aligned}                                                      \tag{5}
$$
确实把宽 $\pi$ 的两边 Poisson 核按 $c$ 缩放，离边 $u>0$ 时核为
$$
  \frac{c\sin(cu)}{2\pi}
     \left(\frac1{\cosh(ch)-\cos(cu)}
                     +\frac1{\cosh(ch)+\cos(cu)}\right).
$$
除以 $u$ 后趋于 (5) 的 $\nu_a$，在零端由二阶差控制。$V_x=-U_y$ 正是下边的外法向导数，故
$$
    \partial_x\arg g_\theta(x)
                =\tfrac12 L_a l_\theta(x)-\tfrac12 e^x\sin\theta .
$$

写
$$
   B_{\theta,h}(x)=e^{x-e^x\cos\theta+l_\theta(x+h)},\qquad
   N_\theta(h)=\int B_{\theta,h}(x)dx,\qquad
   p_{\theta,h}=B_{\theta,h}/N_\theta(h).
$$
令 $H_\theta(h)$ 为 $p_{\theta,0}$ 对 $p_{\theta,h}$ 的相对熵。由定义，
$$
 \int p_{\theta,0}(x)\big(l_\theta(x)-l_\theta(x+h)\big)dx
      =\log N_\theta(0)-\log N_\theta(h)+H_\theta(h).
$$
因 $|g_\theta|^2=B_{\theta,0}$，(5) 给
$$
 \begin{aligned}
  2\langle g_\theta,-i\partial_x g_\theta\rangle
    &=N_\theta(0)\int_0^\infty\nu_a(h)
       \left(\log\frac{N_\theta(0)^2}{N_\theta(h)N_\theta(-h)}
                          +H_\theta(h)+H_\theta(-h)\right)dh\\
    &\hspace{12mm}-\sin\theta\int e^x B_{\theta,0}(x)dx .
 \end{aligned}                                                      \tag{6}
$$
取实部时振幅导数项积分为零。对固定 $\theta>0$ 的换序只用 $l_\theta$ 的有界二阶导数及 (3) 的增长。

## 取边与严格性

固定 $h$ 时，几乎处处 $l_\theta(x+h)\to l(x+h)$，且 $|l_\theta(x+h)-l_\theta(x)|\le C(1+|h|)$。因此
$$
     N_\theta(h)\to N_0(h)=e^{-h}K_X(e^{-h}),\qquad
     H_\theta(h)\to H_X(h)
$$
由 (3) 支配收敛。对数对称差在 $0<h<1$ 一致为 $O(h^2)$。确实把 $x+h$ 作新变量后只需对 $\exp(x-h-e^{x-h}\cos\theta)$ 求导，前两导均可积且有共同上盖，$N_\theta$ 在紧段又一致有正下界。$h\ge1$ 时对数差为 $O(1+h)$，而 $\nu_a$ 在无穷端有一致指数衰减。由此 (6) 中对数项按支配收敛，相对熵非负按 Fatou，末项为 $o(1)$。代入 (4) 并用 $N_0(0)=1$，得到 (1) 的右边，其中第一项为
$$
  -\int_0^\infty\frac{\cosh h}{\pi\sinh^2h}
                  \big(\log K_X(e^h)+\log K_X(e^{-h})\big)dh
                =\dot\Phi(X).                                     \tag{7}
$$
最后一式令 $Q(s)=\log K_X(e^s)$，利用 $Q_{\sigma_t X}(s)=Q_X(s+t)-Q_X(t)$，再分部积分。所需的 $Q',Q''$ 一致有界且局部连续依赖 $X$，由正 Laplace 表示和滑动幂。故 $\Phi,\dot\Phi$ 也连续有界。纯幂的常数用 $\int_0^\infty h/\sinh h\,dh=\pi^2/4$，展开指数几何级数即可。

若 $\mathcal D(X)=0$，则几乎处处 $h$ 有 $p_h=p_0$，因相对熵只在密度相同时取零。故 $l(x+h)-l(x)$ 作为 $x$ 的函数为常数。取分布导数，$l'$ 对几乎处处位移不变，按分布平移的连续性对全体位移不变。因此 $l$ 仿射，二点纯幂。反向由 Laplace 唯一性。二点纯幂时，若 $k_X(1/2)=0$，则按[单轴波预解等号](strict.md#单一轴波的等号)中从预解到循环向量的论证，此处仅用单枚切线，全部时间轴波取等。于是按[轴图还原](../axis.md#由单场波得到真空分离)整场固定。由此得 (2)。

## 对无穷测度的应用

若有非固定切线，取[原格回归测度](../balance/return.md) $m$，设 $k_X(1/2)_+\in L^1(m)$。由 (1)，$(\dot\Phi)_+$ 可积，由[回归 (6)–(7)](../balance/return.md#正性和较弱的端点条件)作用于 $-\dot\Phi$，得到 $\dot\Phi$ 绝对可积、积分零。故 $k_X(1/2)$ 绝对可积。由 (2) 及 $m$ 非零，
$$
   \boxed{\quad
       \int k_X(1/2)\,dm>0,\qquad
         2\int k_X(1/2)\,dm\ge\int\mathcal D(X)\,dm .
             \quad}                                               \tag{8}
$$
由[竖直原函数公式 (1)](vertical.md#单点判据)，
$$
     k_X(1/2)=\lim_{s\to\infty}P_X(1,1/2+is)/s .
$$
因此这里可直接测试单位距离的线段双原函数。若能给左侧非正且正部可积，便排除全部非固定切线，再由[原格短段直径](../balance/return.md#近固定点的两条几何性质)取得完整 C。

**范围。** (1) 只给下界。特别，未证明原始质量谱的相对熵积分有限，也未证明 (8) 左侧的反向上盖。
