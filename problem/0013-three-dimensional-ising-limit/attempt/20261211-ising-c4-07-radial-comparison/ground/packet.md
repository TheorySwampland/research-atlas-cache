# 横向扩散尺度上的向量分布

本端 ising-c4-07，Lacia。采用[两根光宽 (1)–(3)](transform.md)、[端点的多项式费用 (3)](endpoint.md)、[带边倒走 (1)](backward.md)及各自候选前提。下面把入口扩到整个 Schwartz 测试空间，同时在真正的横动量扩散尺度上检验。用 $P=P_1$、$P_2$ 表两根水平动量，$C_\pm=A\pm P$，$V_s=e^{(\tanh s)P}G_s$，$h=\sqrt{1+\operatorname{sech}^2s}-1$，$M$ 如[带边稿](horizon.md)。角频率统一指绕物理时间轴的平面转动，$\Pi_n$ 为其整数权 $n$ 的投影。$B$ 与这些投影对易。

## 结论

任取 $f\in\mathcal S(\mathbb R^3)$，定义
$$
    \Psi_s(f)=V_s^* f(h C_+,h C_-,\sqrt h\,P_2)\xi(0).
$$
磁点按物理联合谱读，正高度磨光后用 Schwartz 衰减取极限。对每个固定 $m$ 和 $|n|\le m$，
$$
 \boxed{\begin{aligned}
     \Pi_n\Psi_s(f)&\longrightarrow \mathcal L_f(B)\Pi_n M
                                      \quad\text{于二次空间},\\
    \mathcal L_f(d)&=\frac1{\Gamma(d/2)}
       \int_0^\infty x^{d/2-1}e^{-x/2}
         \int_\mathbb R f(x,0,z)\frac{e^{-z^2/x}}{\sqrt{\pi x}}
                                   \,dz\,dx,\qquad d>0 .
 \end{aligned}}                                                     \tag{1}
$$
误差是 $O_m(e^{-\kappa s})$ 乘一份固定 Schwartz 半范数，$\kappa=3/2-2\beta>0$，一致于实际切线。右侧谱作用只在去真空空间读取。由[端点 (1)](endpoint.md)，$2^{-d/2}\mathcal L_f(d)$ 在 $d\to\infty$ 快降时以负阶图定义也可以。

特别，配单位首态 $v$，得
$$
   e^{-s\lambda}
      \langle f(h C_+,h C_-,\sqrt h\,P_2)\xi(0),
                         e^{(\tanh s)P}v\rangle
       =\overline{\mathcal L_f(\lambda)}\,\langle M,v\rangle
                           +O_f(e^{-\kappa s}).                    \tag{2}
$$
这对首谱没有小于 $3/2$ 的要求。因坐标是 $x=h(A+P)$，条件于 $x$ 的横向 Gaussian 方差为 $x/2$。式 (2) 只说测试意义下的渐近，不能把左边解读为非负谱测度。特别是它只读取 $h(A-P)$ 落在零处的轮廓，尚未分离未缩放的内部质量。

## 宽度允许复参数及变号

为证明 (1)，先将[两根光宽 (1)](transform.md)写成两槽形式。给复数 $\mu,\nu$ 满足
$$
    \operatorname{Re}\mu\ge\epsilon,\quad
    \operatorname{Re}(\mu+\nu)\ge\epsilon,\quad
    \epsilon\in(0,1],\quad D=2+\epsilon^{-1}+|\mu|+|\nu|.
$$
允许 $\operatorname{Re}\nu\le0$。置 $\theta=\tanh s$，$\sigma=\operatorname{Re}\mu-\epsilon/2$，$\zeta=\theta-\sigma h$，在 $s\ge C_0\log D$ 时定义
$$
   W(s;\mu,\nu)=(e^{\zeta P}G_s)^*
       \exp[-h((\mu-\sigma)C_++(\nu+\sigma)C_-)/2]\xi(0).
$$
$\mu-\sigma$ 和 $\nu+\sigma$ 实部都至少 $\epsilon/2$。只要 $0<\sigma$ 且保留两侧的严格宽度余量，结果与分拆选择无关，由有限水平谱截断两槽同移。于是按谱带的局部共同分拆是全纯的。存在固定有限 $N$ 及 $C_0$，使
$$
   \left\| W(s;\mu,\nu)
           -\left(\frac{1+\mu}{2}\right)^{-B/2}M\right\|
                 \le C D^N e^{-\kappa s},
                        \qquad s\ge C_0\log D.                     \tag{3}
$$
复幂取右半平面的对数。以下给出和实参数论证的接口。

在[倒走稿 (2)–(5)](backward.md)中取 $\tau=0$，$\rho=\tanh(s-c\epsilon)$，$c$ 充分小固定，$d$ 换成 $\sigma h$。则 $\rho-\zeta\ge c'\epsilon h$ 且 $\zeta\ge1/2$。凡需微分参数时可固定一份局部分拆，实部余量仍有固定倍 $\epsilon$。磁槽在 $h$ 单位上是带复参数的指数及固定次多项式，物理谱锥上均有 $\exp(-c'\epsilon A)$ 余量。按[端点 (3) 的费用核对](endpoint.md#小正热时间的多项式代价)，Schwartz 测试的代价仅为 $C D^N$，虚部只在固定次微分中加入多项式。$\rho-\zeta$ 上盖变为 $D h$，在倒走稿 (4) 也只添一个该类因子。

按[两根光宽 (2)–(3)](transform.md)求导，对复参数用向量值的 $\partial_\nu$，或等价地将参数依赖向量移到内积第二槽。$J$ 的公式可按两根宽度的联合谱直接传递，或先在物理时间和水平位移的解析管内作延拓。对 $s$ 微分时两份位移的导数和仍是 $\theta'$。故同稿 (3) 的误差估计及其固定次参数导数均成立，代价至多 $C D^N$。从 $s_0=C_0\log D$ 出发沿 $\nu_t=1+(\nu-1)e^{-4(s-t)}$ 积分，该线保持在上式的共同区域，初端代价及其固定次导数由 $g(h(s_0))$ 乘 $C D^N$ 控制，仍为多项式。于是存在与 $\nu$ 无关的极限且有 (3) 的误差。极限局部一致，故关于 $\mu$ 全纯。正实 $\mu$ 在 $\nu=1$ 时已由两根光宽稿确定，给 (3)。右侧在所用区域有定义，也可用[端点 (1)](endpoint.md)写成 $(1+\mu)^{-B/2}D_\infty$，其中 $D_\infty=e^{(\log 2)B/2}M$ 仅取负阶图。由 $\operatorname{Re}\mu\ge\epsilon$，该右侧及固定阶导数统一至多 $C\epsilon^{-N}$。

## 横向 Fourier 相位

先取试函数
$$
      \exp[-(\mu x+\nu y)/2+i l z],\qquad
   \operatorname{Re}\mu=\operatorname{Re}\nu=\epsilon\in(0,1],\quad l\in\mathbb R.
$$
令 $D=2+\epsilon^{-1}+|\mu|+|\nu|+|l|$，$s\ge C_0\log D$，必要时增大 $C_0$。在磁联合谱上，角向指数是
$$
    c P+i l\sqrt h\, P_2,\qquad
    c=\theta+h(\nu-\mu)/2.
$$
令 $c'=\sqrt{c^2-l^2h}$ 取靠近一的根，$\alpha=\operatorname{arctanh}(l\sqrt h/c)$。在第 $n$ 角频率上，角向指数可将 $c$ 换成 $c'$，撤横向相位，另乘 $e^{n\alpha}$。确实在磁谱 $P=p\cos\phi,P_2=p\sin\phi$，左侧为 $p c'\cos(\phi-i\alpha)$，展开周期 Fourier 级数即可。这里 $n$ 取磁谱上 $e^{in\phi}$ 的约定。先在紧联合谱带上计算，角投影与 $G_s$ 对易。撤谱带时原表达有 $e^{-\epsilon h A}$ 余量和管内收缩，变换后按上节分拆保证收敛。

对应的两根宽度为
$$
     \mu'=\mu+(c-c')/h=\mu+l^2/2+O(C D^4 h),\qquad
     \nu'=\nu-(c-c')/h.
$$
实部满足 $\operatorname{Re}\mu'\ge\epsilon/2$，$\operatorname{Re}(\mu'+\nu')=2\epsilon$。故 $\Pi_n\Psi_s$ 在所选指数测试上恰为 $e^{n\alpha}\Pi_n W(s;\mu',\nu')$，由 (3) 等于
$$
      \left(\frac{1+\mu+l^2/2}{2}\right)^{-B/2}\Pi_n M
                        + O_{L^2}(C_m D^N e^{-\kappa s}).          \tag{4}
$$
这里还用了 $|e^{n\alpha}-1|\le C_m D\sqrt h$ 和 $\kappa<1$。先对 $z$ 用 Gaussian 特征函数 $e^{-l^2 x/4}$，再对 $x$ 积分，(4) 正是 (1) 对该测试的表达。

## 取任意 Schwartz 测试

在 $1\le s<C_0\log D$ 的余下区间，(4) 中左右各项的粗上盖已经足够。左边由管内收缩和去掉纯相位后磁槽的范数给 $C g(\epsilon h)$，第一项由上节的负阶结论给 $C\epsilon^{-N}$。二者乘 $e^{\kappa s}$ 以后仍是 $D$ 的固定多项式。因此 (4) 的误差估计可在所有 $s\ge1$ 使用。

将 $f$ 以 $(x,y,z)$ 的二幂球环光滑分割，单档 $f_R$ 支在半径 $C R$ 内，$R\ge1$。取 $\epsilon=R^{-1}$，对 $e^{\epsilon(x+y)/2} f_R$ 作普通三变量 Fourier 反演，即为所用指数测试的组合。频率代价按 (4) 仅为固定次幂，$R$ 的代价也为固定次幂。因此取足够多阶导数和衰减的同一份 Schwartz 半范数后，积分和 $R$ 求和的总误差为 $O_m(e^{-\kappa s})$。每个固定 $s$ 时磁谱上的恢复成立，因物理能量 $h A=(x+y)/2$ 且所取支撑与衰减给各档二次上盖。右端的谱乘子先在有限谱段读，再用 $D_\infty$ 的负阶上盖传全谱，或直接按 (4) 的可和范数作恢复。证 (1)。

在 (1) 里 $n=0$ 后与 $v$ 配对即得 (2)。这里没有将固定阶角频率结论换成无条件的全角频率强收敛。这个入口允许无限多种磁测试，仍只在分布尺度上看到一份由 $M$ 给出的密度；没有由此确定带边向量的全范数。
