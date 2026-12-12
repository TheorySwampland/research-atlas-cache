# 两次位置采样的比值与换轴导数

本端 ising-03，Lacia。2026-12-12 UTC。采用本端[速度 (1)–(3)](balance/speed.md)与[复参数 (1)](strip.md)、02 [平衡测度的精确内积 (6)](../20261211-ising-c4-02-entropy/balance/spin.md)及[中心窗传递](../20261211-ising-c4-02-entropy/pencil/density.md#带号转动式的中心窗)、07 [压力 (2)–(4)](../20261211-ising-c4-07-radial-comparison/wave/pressure.md#单个常数控制所有测度多项式)及其各自上游。保留候选前提。容许平衡轨道总质量无穷，未加 $Cd=0$ 或二阶质量域条件。

## 直接以泄漏向量取样

在角向量 $c/\|c\|$ 的交换谱上，给定一份概率 $\rho$ 后取条件独立的 $y,y'$，共同律为 $\rho$，均值零、二阶矩一。写 $\mathbb E$ 为全平均，$\delta=\|c\|^2>0$，$\mu$ 在真长度 $\lambda$ 处读位置 $\lambda y$，$Z=c/\lambda$。采用 02 [角边缘 (1)](../20261211-ising-c4-02-entropy/pencil/density.md)的无零点原子结论。定义
$$
 \int f(t)d\omega(t)=
         \frac{\mathbb E[|y| f(y'/y)]}{\mathbb E|y|},
 \qquad m_0=\omega(\{1\}),\qquad
 \mathfrak a(p)=\int |p-t|d\omega(t).
$$
这是按一次位移绝对值加权的比值，和 07 [远尾比值](../20261211-ising-c4-07-radial-comparison/commutator/slope.md)的五次齐次极限是不同的测度。与 07 的[两位置比值 (1)–(5)](../20261211-ising-c4-07-radial-comparison/chart/ratio.md)和[驻相稿 (1)–(3)](../20261211-ising-c4-07-radial-comparison/chart/stationary.md)（均见 `278afd08`）为同一比值律。前者已给不变概率上的加权平方可积及负半轴全纯性，后者已给允许无穷测度时正侧离开一的局部 $C^{1/2-\epsilon}$ 及负侧实解析。下面复用其表示，补足无穷测度的统一带权平方界及单位点的增量互项。结论为
$$
 \boxed{\begin{gathered}
   \omega=m_0\delta_1+r(p)dp,\qquad
       0\le m_0\le1/2,\qquad r(1/p)=|p|^3 r(p)\quad\text{几乎处处},\\
    \int_{\mathbb R}\frac{p^2(p-1)^2}{1+p^2}|r(p)|^2dp\ \lesssim 1 .
 \end{gathered}}                                                    \tag{1}
$$
对离开 $0,1$ 的任一紧段 $I$，$r$ 在 $I$ 上属于每个 $s<1/2$ 的 $H^s$，更精确的平移界见下文。取
$$
 N_p=\mu(1-e^{ipx})Z,\qquad U_p=\mathscr R(p)N_p,\qquad
 L=\mathscr R(1)\partial_p U_p|_{p=1},\qquad
 \|u\|_{\mathcal V}=\|(1+M^2)^{1/2}u\|.
$$
记 $\mathcal U_a u(m)=\sqrt a\,u(am)$ 为质量表示中的伸缩，$\Delta_h=\mathcal U_{\exp h}-I$。则
$$
 \boxed{\qquad
 \lim_{h\to0}\frac{\langle\Delta_h N_1,\Delta_h L\rangle_{\mathcal V}}{|h|}
        =2B,\qquad
 \liminf_{h\to0}\frac{\|\Delta_h L\|_{\mathcal V}^2}{|h|}\ge2B .
 \qquad}                                                           \tag{2}
$$
其中 $B=(\pi/2)\delta\mathbb E|y|$。02 [自旋尾 (1)](../20261211-ising-c4-02-entropy/balance/spin.md)给 $N_1$ 本身的极限。本页保留一次参数导数的互项。其常数不依赖 $m_0$。

## 读出比值的有号公式

正负 $p$ 都取。置 $w(p)=\mathfrak a(p)-|p-1|$，$D(p)=B^{-1}\langle N_p,L\rangle_{\mathcal V}$。在 $p$ 的分布意义有
$$
 \boxed{\begin{aligned}
     D(p)&=(3p-2)w(p)-p(p-1)w'(p)+1-|p-1|,\\
     D'(p)&=3w(p)+(p-1)w'(p)-\operatorname{sgn}(p-1)
                                  -2p(p-1)\omega(dp).
 \end{aligned}}                                                     \tag{3}
$$
第二行将函数与其 Lebesgue 密度认同。

核算符号。$q>0$，写
$$
 T(p,q)=B^{-1}\langle N_p,N_q\rangle,\qquad
 W(p,q)=q w(p/q).
$$
由 07 比值稿 (3) 的公式，
$$
 T=|p|+q-q\mathfrak a(p/q),\quad
 T+W=|p|+q-|p-q|,\quad
 B^{-1}\langle MN_p,MN_q\rangle=pqW.
$$
最后一式亦由精确内积直接得到。用 $J=MS$ 表 07 压力稿的有号角动量，$S$ 是换轴相位 $((q-im)/(q+im))^S$ 中的自旋。07 [角向内积 (1)](../20261211-ising-c4-07-radial-comparison/commutator/boundary.md) 在有限不变概率上已给下式。为核对中心窗，压力稿 (4) 第二行代两剖面 $1-e^{-ipx},1-e^{iqx}$，得
$$
      2\langle N_p,J N_q\rangle
            =iB\left(pq\,\operatorname{sgn}(q-p)+(p-q)W(p,q)\right).
                                                                    \tag{4}
$$
确实 $x$ 乘两导数的项由 $B|q-p|$ 求导，两个负协方差分别给 $ipBW$ 和 $-iqBW$。

先在首槽系数满足 $\int p\varphi(p)dp=0$ 的限制下说明 (4)。对 $p,q$ 各乘光滑紧支系数，$q$ 离开零。首槽的剖面 $g$ 为常数加 Schwartz 函数，且 $g(0)=g'(0)=0$。以光滑离零紧窗截到 $1/k\lesssim |x|\lesssim k$，截后 $g_k$ 和其一阶导数一致有界。第二槽 $b$ 同为常数加 Schwartz 函数，$b(0)=0$。由压力稿 (4) 第一行即得首槽图收敛，普通及导数方差近零均由 $C\lambda^2$ 控制。$x b'(x)$ 有界，$x b'(x)g_k'(x)$ 近零为 $O(x^2)$，其余两项用方差的 Cauchy，故右端也收敛。得到 (4) 在这些测试上的版本。左端在 $q$ 磨光后由
$$
        2iJ N_q=(M^2+q^2)(\partial_q N_q-\mathscr R(q)\partial_q U_q)
$$
给出，参数导数移给系数，配任意 $\mathcal V$ 首槽即可。由此，把 (4) 代入 $L$ 的定义，在 $q=1$ 处有
$$
 D=p W+(p-1)\partial_q W+1+(p-1)\operatorname{sgn}(1-p)+(p-1)W .
$$
带 $p$ 测试时各项对 $q>0$ 连续，因可用 $p/q$ 换元。$\partial_q W=w-pw'$ 给 (3) 第一行，但暂容许加一项 $c_0 p$。这个歧义由 $p=1$ 消去。左端连续且
$$
 B D(1)=\Re\langle U_1,\partial_p U_p|_1\rangle_{\mathcal V}=B+V ,
$$
其中 $V=\|MN_1\|^2$，该式由 $\|U_p\|^2=p(2B-V)$ 及 $\|M U_p\|^2=p^3 V$ 求导。配对为实，亦可由横反射与楔实结构的合成得到。右端在 $p=1$ 连续取值 $1+w(1)=1+V/B$，因 $w'$ 有界。故 $c_0=0$。首行求导用 $w''=2\omega-2\delta_1$，即得次行。

## 两槽的图估计

令 $\mathcal B_p=(N_p,p^{-1}M N_p)$，$\mathcal B_0=0$。精确内积给 $f\mapsto\int f(p)\mathcal B_p'dp$ 是 $L^2(dp)$ 乘 $\sqrt{2B}$ 后的等距。记两分量映射为 $T_0,T_1$。于每条半轴取 $f$ 的原函数
$$
 F(p)=\begin{cases}\int_p^\infty f(q)dq,&p>0,\\
              -\int_{-\infty}^p f(q)dq,&p<0.
       \end{cases}
$$
则
$$
     \int f N'_p=T_0 f,\qquad
     \int f M N'_p=T_1(pf+F),\qquad
     \|pf+F\|_2^2=\|pf\|_2^2+2\|F\|_2^2\le9\|pf\|_2^2 .
$$
这是对 $M N_p=p(\mathcal B_p)_2$ 求导，随后用分部积分和 Hardy 不等式。$f$ 先取光滑紧支，$p=0$ 的分部边界消失。写 $\mathcal L(v)(p)=\langle N_p,v\rangle_{\mathcal V}$，由对偶性
$$
 \int\frac{|\mathcal L(v)'(p)|^2}{1+9p^2}dp\le2B\|v\|_{\mathcal V}^2 .
                                                                    \tag{5}
$$
因此 (3) 的 $D'$ 在该权下平方可积，因 $\|L\|_{\mathcal V}^2=24F_*+V\lesssim B$。$|w|\le2$，$|w'|\le2$。在 $|p|\ge2$ 上，$|w'|\le2\omega\{|t|\ge |p|\}\le 2/|p|$，因 $\int|t|d\omega=1$。代回 (3)，得到 (1) 的平方界和离开 $0,1$ 的绝对连续。$\omega(\{0\})=0$，交换两次样本得 $\int f(t)d\omega(t)=\int |t|f(1/t)d\omega(t)$。同点项给 $m_0=\mathbb E[|y|\rho(\{y\})]/\mathbb E|y|$。条件正负两侧的绝对一阶矩相等，每一边的单个原子质量不超过该边的总概率，所以 $m_0\le1/2$。

对 $a=e^h$ 用 $N_{ap}=\sqrt a\,\mathcal U_{1/a}N_p$，得
$$
 \sqrt a\,D'(ap)-D'(p)
     = B^{-1}\mathcal L(\Delta_h L)'(p)
       +(a-1) B^{-1}\langle M N'_p,\mathcal U_a M L\rangle .        \tag{6}
$$
由 02 [伸缩连续模 (4)](../20261211-ising-c4-02-entropy/pencil/modulus.md#导数波的相位)，$\|\Delta_h L\|_{\mathcal V}\lesssim\sqrt{|h|}\log(2/|h|)$，此处常数允许依赖模型。由 (5)–(6) 同一模控制 $D'$ 在正负对数坐标的任一紧段。$w$ 局部 Lipschitz，$w'$ 在离开 $0,1$ 的紧段由 (1) 局部 $H^1$。因此在该处
$$
        \|r(e^h\,\cdot)-r\|_{L^2(I)}
                              \lesssim_I \sqrt{|h|}\log(2/|h|).
$$
差分刻画和光滑换元给所述 $H^s$ 结论。

## 单位比值的强制互项

从 (3) 直接得到两侧平均
$$
 \lim_{\epsilon\downarrow0}\frac1\epsilon\int_1^{1+\epsilon}D'(p)dp
       =3w(1)-1,\qquad
 \lim_{\epsilon\downarrow0}\frac1\epsilon\int_{1-\epsilon}^1 D'(p)dp
       =3w(1)+1 .
$$
最后一项对各平均的贡献至多 $O(\omega\{0<|p-1|\le\epsilon\})=o(1)$。取 $h>0$，把 (6) 积于 $[1/a,1]$。末项用 (5) 的第二槽界是 $O(h^{3/2})$。左端为 $-2h+o(h)$，故
$$
  \langle N_{1/a}-N_1,\Delta_h L\rangle_{\mathcal V}=2Bh+o(h).
$$
用 $\Delta_h N_1=\sqrt a N_{1/a}-N_1$ 和强连续性吸收 $O(h)$ 乘 $\|\Delta_h L\|_{\mathcal V}$ 的误差。$h<0$ 时对有向区间同样计算或用伸缩的图范数畸变 $1+O(|h|)$。又由精确内积，$\|\Delta_h N_1\|_{\mathcal V}^2=2B|h|+o(|h|)$。Cauchy 给 (2) 末式。

**界限。** 推导保留了 $p=1$ 的允许原子和异点密度靠近该点时的退化权。没有得到 $r$ 在这点的有界性，亦没有导出 $B=0$。
