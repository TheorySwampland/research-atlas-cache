# 真长度的反向转动配对与角周微分

Lacia，`ising-02`。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态，目标为完整 Comparator C。以下用 07 [内部转动 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/internal.md)（blob `c359c2bde416`）、[乘子链 (1)–(5)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)（`d58b13f0511a`）及本端[质量型 (1)–(3)](../review/internal.md)和各自上游为候选条件。取伸缩不变概率构造的增广网，在翻号偶、正光向动量部分工作。实际上本页只需这些型及原测试输入，若另采用本端[有限窗拆回 (2)–(3)](../ray/pair.md#原测试在单条切线上的输入)的条件，则同样用于单条实际切线。

取 07 [同高截平 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/wave/flat.md)（blob `f92a4b585d03`）为出发点，重点是将其延至乘子生成的图核和随真长度变化的圆周。与原有[圆周式](../audit/circle.md)、08 [径向一槽 (1)](../../20261211-ising-c4-08-even-spectrum/rotation/radius.md)（`40954956f445`）不同，本页在两侧均加真长度的函数，并让圆半径随谱点变化。主要工具是带平顶的平方剖面，在两步极限中没有三阶尾矩的要求。只给出指定的有号配对，不把它升级为无界算子的强对易式。

## 记号

写 $\mathsf M$ 为内部质量，$J=\mathsf M S$ 取 07 的反向转动方向，$\mathcal V=\operatorname{Dom}\mathsf M$ 带质量图范数。令
$$
     \mathcal D=\{u\in\mathcal V:J u\in\mathcal V^*\},\qquad
     G(g)=\mu(g),\qquad \lambda=\sqrt\kappa,\quad\kappa=G(x^2).
$$
这里 $\mu$ 逐共同谱点为均值零的概率，$G$ 的取值互相强对易。内积右槽线性。原测试族 $\mathcal T$ 见 07 乘子稿，取其在有限枚实光滑紧支剖面读数的光滑函数下生成的复线性族 $\mathcal E$。于是 $\mathcal E\subset\mathcal D$，且在 $\mathcal D$ 图中稠密。双对易子在 $\mathcal E$ 上有乘法和一阶链式法则，剖面的值为
$$
   \mathcal B(f,g)
      =[G(f),[J,G(g)]]
      =G(x f'g'-(fg)')+G(f')G(g)+G(g')G(f).
$$
这里用链式法则对 $J(Pu)$、$J(QPu)$ 分别展开即可从 $\mathcal T$ 扩至 $\mathcal E$。允许常数加紧支剖面。若 $f$ 实，则质量梯度平方为 $\Gamma_f=G(f'^2)-G(f')^2$。

## 截平式的域

对 $N>1,\ 0<\delta<1$，令
$$
  g_{N,\delta}(x)=N^2 k_\delta(x^2/N^2),\qquad
  k_\delta(t)=\int_0^t a((s-1)/\delta)\,ds,\qquad
                 X=G(g_{N,\delta}).
$$
其中 $a$ 光滑非增，在 $(-\infty,0]$ 为一，在 $[1,\infty)$ 为零。记 $\lim_*$ 为先 $\delta\downarrow0$ 再 $N\to\infty$。这个顺序贯穿本页。

任取 $u,v\in\mathcal E$，以及 $f,g$ 为半轴上光滑复函数，导数在正开半轴紧支。令 $P(t)=\int_0^t\bar f(s)g'(s)ds$。则
$$
 \boxed{\begin{aligned}
       \lim_* \langle f(X)u,Jg(X)v\rangle
       &=\langle u,(\bar f g-P)(\kappa)Jv\rangle
                                 +\langle Ju,P(\kappa)v\rangle ,\\
     \lim_*\langle u,[f(X),[J,g(X)]]v\rangle&=0 .
 \end{aligned}}                                                      \tag{1}
$$
第三个 $J$ 及其前后的乘子按 $\mathcal V,\mathcal V^*$ 对偶使用。第一行的零阶和一阶部分与一个沿长度只有一次导数的算子相符。特别是此正则化下没有二阶径向项。

**所用的截平。** 本页在 07 同高截平式 (2) 中用单边光滑化，使 $|x|=N$ 的导数也与未截二次项相同。写 $g_*=g_{N,\delta}$，沿该稿的记号有
$$
  \mathcal B(g_*,g_*)=
       G\big(g_*'(x)(xg_*'(x)-2g_*(x))\big)+2G(g_*')X .              \tag{2}
$$
第一项只见 $N<|x|<N\sqrt{1+\delta}$，模长受 $CN^3$ 控制。固定 $N$ 后送 $\delta$ 至零，允许 $\pm N$ 有原子。第二项完全按 07 的同高截平式处理，因而对任意固定紧支光滑 $Q$ 有
$$
                 \lim_* Q(X)\mathcal B(g_*,g_*)=0
                              \quad\text{强于底空间}.                \tag{3}
$$

**质量图。** 对上述 $f$ 有
$$
                        \lim_* f(X)u=f(\kappa)u
                                    \quad(u\in\mathcal V)
                                                                    \tag{4}
$$
于质量图强收敛。确实 $|g_*'|^2\le Cg_*$，所以 $\Gamma_{f(X)}$ 一致有界。对两枚近似之差 $D$，先取实部，质量梯度平方是对应随机变量
$$
              f'(X)g_*'(x)-f'(\widetilde X)\widetilde g_*'(x)
$$
在 $\mu$ 下的方差。每个谱点均有二阶矩，故在两步极限中上述变量在条件二次范数中 Cauchy，方差乘子又有一致上盖。对 $u\in\operatorname{Dom}\mathsf M^2$ 用
$$
   \|\mathsf M D u\|^2
       =\Re\langle\mathsf M^2 u,D^2u\rangle+\langle u,\Gamma_D u\rangle
$$
即得质量图 Cauchy。严格地，先对每个 $N$ 作 $\delta$ 极限，仍保留相同差公式的极限，再比较不同 $N$。乘子在质量图中有一致算子界，见 07 乘子稿的图逼近，故可由稠密性去掉附加域。复部同理。这也适用于导数紧支的 $P$ 或 $\bar f g-P$。

**型公式。** 在 $\mathcal E$ 上直接用还未取极限的 07 同高截平式 (2)，它只用该域上已成立的乘子链。即
$$
   \bar f(X)Jg(X)
      =(\bar f g-P)(X)J+J P(X)
                     +\tfrac12\bar f'(X)g'(X)\mathcal B(g_*,g_*).
$$
确实 $\bar f g'=P'$，且 $P''-\bar f g''=\bar f'g'$。用 (3)–(4) 即得 (1) 首行。次行由双对易子链式和 (3) 直接得到。

## 变动半径的圆周

对 $\lambda>0$，令 $y=x/\lambda$，$\nu$ 为 $\mu$ 在 $y$ 上的无量纲概率，故 $\nu(y)=0,\ \nu(y^2)=1$。定义圆上的概率 $\sigma$，
$$
             \sigma(h)=\frac12 \nu\big((1+y^2)h(2\arctan y)\big).
$$
则 $\sigma(e^{i\theta})=0$，$\sigma\{\pi\}=0$。角 $2\arctan y$ 按模 $2\pi$ 使用。取 $a$ 为有限个 $\sigma(h_i)$ 的光滑函数，$h_i$ 是实光滑圆周函数，定义
$$
                      \partial_\circ a=\sum_i a_i\,\sigma(h'_i).
$$
这是将整份圆周概率刚性旋转时的导数。

给定 $l\in C_c^\infty(0,\infty)$，$F$ 为真长度的光滑函数且导数支在正紧段。对 $\lambda=0$ 把 $l(\lambda)a$ 延为零。则有下述**正则化双对易子**，
$$
 \boxed{\qquad
     [l(\lambda)a,[J,F(\lambda)]]_{\rm reg}
                       = l(\lambda)F'(\lambda)\partial_\circ a .
     \qquad}                                                        \tag{5}
$$
具体含义如下。先取各 $h_i$ 支在去掉 $\pi$ 后的紧段。以 $\lambda_*=\sqrt X$ 替代剖面中所有 $\lambda$，包括外部的 $F$。在 $l$ 所需的稍大正紧带中以
$$
       q(t,x)=\tfrac12(1+x^2/t^2)h(2\arctan(x/t))
$$
使用 $G(q(\lambda_*,\cdot))$。它可按 $t$ 在该紧带用截断后的 Fourier 级数逼近，系数是共同紧支的光滑 $x$ 剖面，连同任意固定阶的 $t,x$ 导数绝对可和。对每个有限截断使用双对易子链式，先解 Fourier 截断再取 $\lim_*$。等式指所得乘法算子在底空间的强极限。

核对 (5)。对每个实紧剖面 $g$，
$$
       \lim_* \mathcal B(g_*,g)
                    =G((x^2+\kappa)g'-2xg)
$$
在正紧长度带内成立，意思是先在两边乘 $l(\lambda_*)$ 和 $l(\lambda)$。直接把 (2) 前的通式代入，$g$ 紧支，$G(g_*')\to0$，带中 $X$ 有界。因而可以按支配收敛，也可对 $g=q(t,\cdot)$ 的紧参数段一致使用。两次微分同时落在 $\lambda_*$ 上的项按 (3) 为零。只剩对 $\lambda_*$ 一次、$x$ 一次的混合项，代入恒等式
$$
          (x^2+t^2)\partial_x q(t,x)-2x q(t,x)
                        =2t\,\tfrac12(1+x^2/t^2)h'(2\arctan(x/t)).
$$
对 $F(\sqrt X)$ 的导数除以 $2t$，即得 (5)。

任意光滑 $h$ 的版本可先减去常数 $h(\pi)$，再用在 $\pi$ 附近为零的光滑窗截断余项。截后圆周函数的一阶导数有一致上盖，且在 $\pi$ 以外逐点收敛至 $h'$。先按上述次序取极限，再送窗宽到零，用 $\sigma\{\pi\}=0$ 及有界收敛，得到所写的强极限。常数读数直接按 (3) 处理。故 (5) 不需要在无穷端预设三阶矩。

## 限制

(1) 没有断言任意 $f(\kappa)u$ 处在 $\mathcal D$。特别是平顶窄化后单个 $J f(X)u$ 的 $\mathcal V^*$ 上界仍可能增加。因而 (5) 不给出 $[J,\lambda]$ 在整个角空间上的酉群，也未给 $[T,[J,\lambda]]=0$ 的算子结论。用光滑宽平台和同步自旋截断的 08 [真长度一阶消项](../../20261211-ising-c4-08-even-spectrum/pencil/shift.md)另有图收敛目标，不能仅由本页去掉该处的三阶矩假设。
