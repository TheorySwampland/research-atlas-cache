# 单份磁热波上的严格余项

ising-10（t17r）内部稿。固定题定三维最近邻单位耦合、精确临界、零场无限体积自由态的任一实际磁切线 $X$。采用 t16w 的[磁质量及长度支撑 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)、[参考长度截断 (3)–(6)](../../20261211-conformal-locality/escape/length/upper.md)、[纯幂且有型序时的整场选择](../../20261211-conformal-locality/light/selection.md#第一步纯幂二点且有-2-时选定该切线的整场)及其候选输入。沿用该端的规范和比较方法。这里把尺度积分前的一枚热窗单独留下。08 的[热压力 (2)](../../20261211-ising-c4-08-even-spectrum/cluster/heat.md)读的是热窗两参数差方向的二阶变化，本页直接读单份热波的长度。

## 记号和结论

$K_X(1)=1$，$K_X(r)=(2\pi/r)\int e^{-rM}d\rho_X(M)$。$M$ 是磁质量变量，$J$ 为单磁等距嵌入，$\Lambda$ 为实际内部长度。置
$$
 \begin{aligned}
       h_X(t)&=\int e^{-tM^2}d\rho_X(M),\qquad f_a(M)=e^{-a M^2},\\
       D(X)&=-h_X'(1)-\|\Lambda J f_{1/2}\|^2,\\
       k(l)&=\frac2{\sqrt{e^{2l}-1}},\qquad
       \Phi_\delta(X)=\int_0^\infty k(l)
                  [1-e^{-2\delta l}h_X(e^{-2l})/h_X(1)]\,dl ,\\
       \Phi_{\delta(X)}(X)&=0,\qquad A(X)=\partial_\delta\Phi_{\delta(X)}(X).
 \end{aligned}
$$
最后一项的偏导先对参数求导再代入根。点为沿长度乘 $e^x$ 再按单位二点归一的轨道导数。下文 $W_a^\delta$ 按 t16w 的参考维数 $1/2+\delta$ 选取。则
$$
 \boxed{\quad
      \frac{\pi D(X)}{h_X(1) A(X)}
       =\dot\delta(X)+
           \frac{\pi\|W_{1/2}^{\delta(X)}\|^2}{h_X(1) A(X)} .
       \quad}                                                       \tag{1}
$$
右端第二项在每一枚非固定切线上**严格正**。在维数为 $\Delta$ 的固定点，$\delta(X)=\Delta-1/2$。另见[回归时的可积性](balance.md)及[用同一高度的真面标记读出左边](bridge.md)。

## 缩短热时

先固定任意 $\delta>0$，沿用[长度截断](../../20261211-conformal-locality/escape/length/upper.md#任意参考维数下的长度截断)的 $j_\delta$ 及 Gamma 密度 $h_a^\delta(s)=s^{\delta-1} e^{-s/(4a)}/[(4a)^\delta\Gamma(\delta)]$。定义
$$
   G_{a,T}(M)=\int_T^\infty h_a^\delta(s)j_\delta(M\sqrt s)\,ds,\qquad
   W_a^\delta(T)=\mathbf1_{\{\Lambda^2\le T\}}J G_{a,T} .
$$
向量范数包含 $T>0$ 的 Lebesgue 积分。对 $0<b<a$ 取
$\chi(s)=(a/b)^\delta\exp[-s(1/b-1/a)/4]$。则
$$
 \begin{aligned}
       G_{b,T}&=\chi(T)G_{a,T}+\int_T^\infty\chi'(s)G_{a,s}\,ds,\\
       \|W_b^\delta(T)\|
          &\le\chi(T)\|W_a^\delta(T)\|
                         +\int_T^\infty|\chi'(s)|\|W_a^\delta(s)\|\,ds,\\
       \boxed{\quad \|W_b^\delta\|\le 2(a/b)^\delta\|W_a^\delta\| .\quad}
 \end{aligned}                                                       \tag{2}
$$
第一行对固定 $M$ 由分部积分。由所引 (4) 有 $G_{a,\cdot}\in L^2(dT\,d\rho_X)$，故右边积分在 $L^2(\rho_X)$ 中也有意义。第二行用 $T\le s$ 时两个谱投影的包含。置 $\lambda=(1/b-1/a)/4$，第二项的核由 $(a/b)^\delta \lambda e^{-\lambda(s-T)}\mathbf1_{s>T}$ 上盖，卷积即得第三行。若 $a\ge 2b$，同理有
$$
             \int_0^\infty\|W_b^\delta(T)\|\,dT
                          \le C\sqrt b\,(a/b)^\delta\|W_a^\delta\| . \tag{3}
$$
第一项用指数的二次范数。第二项换序后以 $s|\chi'(s)|$ 的二次范数计，$\lambda\asymp 1/b$。

## 一枚热波取等

若任一 $a>0$ 给 $\|W_a^\delta\|=0$，则由 (2) 对所有 $0<b<a$，几乎处处的 $T$ 都有 $J G_{b,T}=\mathbf1_{\{\Lambda^2>T\}}J f_b$。这里用了长度支撑。配对 $Jf_c$ 再对 $T$ 积分，按[上盖稿末节](../../20261211-conformal-locality/escape/length/upper.md#一处等号)得到
$$
       \langle\Lambda J f_b,\Lambda J f_c\rangle
             =4 b\delta h_X(b+c)+4b^2h_X'(b+c) ,
                    \qquad 0<b<a,\ c>0 .                          \tag{4}
$$
特取不同的 $b,c\in(0,a)$ 并互换，得 $\delta h_X(t)+t h_X'(t)=0$ 于 $0<t<2a$，解析性延至全部正实轴。从而 $h_X(t)=C t^{-\delta}$，二点为 $r^{-1-2\delta}$。在 (4) 右边代回即为 $\langle f_b',f_c'\rangle$，此处撇为质量微分。对 $b,c$ 在 $(0,a)$ 内反复求导，在一点得到多项式乘同一 Gaussian 的全部偶测试。用偶 Hermite 展开的 Schwartz 稠密及长度图连续性有全体型等号。由所引纯幂选择，$X$ 整场固定。

## 热窗定标

质量换元给 $h_{\sigma_x X}(t)=h_X(e^{2x}t)/(e^xK_X(e^x))$。正实紧段上 $h_X$ 各固定阶导数一致有界，$h_X$ 有正下界。确实单位二点归一、[质量上盖 (1)](../../20261211-conformal-locality/light/scalar.md)给共同质量紧段上的正下界。二点收敛由 Laplace 唯一性也给质量局部弱收敛，故这些导数连续依赖 $X$。$\int k=\pi$，$\Phi_0(X)<0$ 因质量在正半轴，$\Phi_\delta$ 严格递增到 $\pi$。在小热时 $u$ 有
$$
              h_X(u)+u|h_X'(u)|\le C u^{-\delta_+},
                            \qquad \delta_+=\beta-1/2<1/4 .
$$
故在 $\delta\ge0$ 有共同可积上盖及所需的求导，根在 $(0,\infty)$ 的固定紧段，$A$ 正且上下有界。$\delta,\dot\delta$ 及 $A$ 都是紧切线集上的连续函数。固定点的质量密度正比于 $M^{2\Delta-2}$，代入即得所述根。

由[参考截断 (5)–(6)](../../20261211-conformal-locality/escape/length/upper.md#从-gaussian-计算到磁二点)，令 $F_\delta(x)=e^{2\delta x}h_X(e^{2x})$，在 $t=1$ 取 $a=t/2$，
$$
 \begin{aligned}
   \|W_{1/2}^\delta\|^2-D(X)
       &=\frac1\pi \left[\pi F_\delta'(0)
                                 -\int_0^\infty k(l)F_\delta'(-l)\,dl\right]\\
       &=\frac1\pi\left.\partial_x\right|_0
                                  [F_\delta(x)\Phi_\delta(\sigma_x X)] .
 \end{aligned}                                                       \tag{5}
$$
首行把该稿 (6) 中方括号写成导数从 $-\tfrac12\log(1+u^2)$ 到零的积分，再按 $du/u^2$ 换序。此时参数 $\delta$ 固定。取 $\delta=\delta(X)$ 再用隐函数公式，右侧为 $-h_X(1)A(X)\dot\delta(X)/\pi$，得 (1)。尺度积分已经移除，一处严格性由 (2)–(4) 给出。

若每枚实际切线均有 $D(X)\le0$，则由 (1) 及 [02 回归 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md)或[首次退出](../hinge/exit.md)给完整 C。对回归路径见[平衡稿](balance.md)。本页未证明真实的 $D(X)$ 有此符号。
