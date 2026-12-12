# 正纵向动量控制 Weyl 位移

本文在[单点 Weyl 稿](weyl.md)的候选前提下补足延拓范围。记 $\mathcal R^\pm=\bigcup_{s\in\mathbb R}U(s)D K(W_\pm)$，$W_+=W,\ W_-=W'$，先固定其中一侧，把 $W^\pm(x)$ 写成 $W(x)$。只用 $\mathcal R^\pm$ 上已证的 Weyl 律、纵移协变及每一份固定纵移实楔子空间内的强连续性。这里 $b\ge0$ 是完整空间的纵向动量，限制在单点子空间 $\mathcal K_0$ 上也记作 $b$。

## 结论

设
$$
       \mathcal E=\operatorname{Dom}\sqrt b,\qquad
       \mathcal T=\operatorname{Dom}_{\mathcal K_0} b^{-1/2}
                         \cap\operatorname{Dom}_{\mathcal K_0}\sqrt b,
       \qquad q(\xi)=\|\sqrt b\,\xi\|^2 .
$$
$\mathcal E$ 用图范数，$\mathcal T$ 用两份权范数之和。两侧各有 $\mathcal T$ 上的强连续 Weyl 表示，与原来在 $\mathcal T\cap\mathcal R^\pm$ 上相合，且有
$$
 \boxed{\begin{aligned}
   q(W(x)\xi)+q(W(-x)\xi)
               &=2q(\xi)+2q(x)\|\xi\|^2 ,\\
   \left|q(W(x)\xi)-q(\xi)-q(x)\|\xi\|^2\right|
               &\le 2\sqrt{q(x)q(\xi)}\|\xi\|.
 \end{aligned}}                                                      \tag{1}
$$
首式对原实空间内 $x\in\mathcal R^\pm\cap\mathcal E$ 也成立。特别 $W(x)$ 保持 $\mathcal E$，$\|\sqrt b W(x)\xi\|\le\|\sqrt b\,\xi\|+\|\sqrt b\,x\|\|\xi\|$ 在 $\mathcal T$ 成立。未证明对未加权的整个 $\mathcal K_0$ 强连续。

## 先证对称能量式

取 $x\in\mathcal R^\pm\cap\mathcal E$ 及 $\xi\in\operatorname{Dom} b$。令 $x_t=U(t)x$，$\theta_t=\Im\langle x,x_t\rangle$。由 Weyl 律，
$$
 \langle W(\pm x)\xi,U(t)W(\pm x)\xi\rangle
                =e^{i\theta_t}
                     \langle\xi,W(\pm(x_t-x))U(t)\xi\rangle .
$$
两式相加后取虚部除以 $t\downarrow0$。由于 $W(x_t-x)+W(x-x_t)$ 自伴且强趋于 $2$，$\theta_t/t\to q(x)$，所得极限为 (1) 首式右端。这里小 $t$ 的所有 $x_t$ 都留在一个共同纵移实楔内。

为避免假定左边有有限动量一阶矩，将未除以 $t$ 的虚部从 $0$ 积到 $h$，乘 $2/h^2$。得到同一极限，左边在两个向量的 $b$ 谱测度上积分
$$
                \frac{2(1-\cos(hb))}{h^2 b},
$$
在 $b=0$ 取零。此函数非负，至多为 $b$，趋于 $b$。Fatou 先给有限矩，再支配收敛得等式。由等式和 $W(x)$ 的线性作用，按图完备性传给任一 $\xi\in\mathcal E$。

两个后果此后反复用到。

* $W(x)$ 在 $\mathcal E$ 上的算子范数至多 $C(1+\sqrt{q(x)})$。
* 若 $x_n\to x$ 在 $\mathcal E$ 中，且对应 $W(\pm x_n)\to W(\pm x)$ 在 Hilbert 空间强收敛，各参数都在上述范围，则强收敛也在 $\mathcal E$ 成立。确实一对向量在图中弱收敛，由对称能量式，它们在直和中的范数也收敛。

## 实楔内的导数

先取 $z\in\mathcal R^\pm$ 沿纵移光滑，令 $y=ib z$，暂要求 $y\in\mathcal R^\pm$ 且差商 $y_t=(U(t)-1)z/t$ 在 $\mathcal E$ 中趋于 $y$，并留在一份共同纵移实楔内。例子见末节。按 $\mathcal E\to\mathcal E^*$ 的型，记
$$
           Q_z=W(z)^* b W(z)-b-q(z)1 .
$$
由上节，$Q_z$ 连续。对任意实 $\lambda$，
$$
        \frac{W(\lambda t y_t)-1}{it}
                   \ \longrightarrow\ Q_{\lambda z}                \tag{2}
$$
按型逐对收敛，并有一致的型范数上盖。事实上
$$
    W(\lambda t y_t)
           =e^{-i\lambda^2\theta_t} W(\lambda z)^* U(t)
                                      W(\lambda z) U(-t),
               \qquad \theta_t=\Im\langle z,U(t)z\rangle .
$$
用 $|(e^{itb}-1)/t|\le b$ 及 $U(-t)$ 在图上的强连续性即得。

固定 $t$ 的左端对参数取和可用两份 Weyl 酉的乘积，无额外相位。按上节，两份酉在图上都强趋于单位，故 $Q_{(\lambda+\mu)z}=Q_{\lambda z}+Q_{\mu z}$。局部有界性给 $Q_{\lambda z}=\lambda Q_z$。把它代入 $q(W(\lambda z)\xi)\ge0$ 的二次式，对所有实 $\lambda$ 优化，得
$$
         |Q_z(\xi,\xi)|\le 2\sqrt{q(z)q(\xi)}\|\xi\|,\qquad
         \|Q_z\|_{\mathcal E\to\mathcal E^*}\le C\sqrt{q(z)} .
                                                                       \tag{3}
$$
这证明 (1) 次式在该类 $z$ 上的版本。

在 (2) 取 $t=1/n,\ \lambda=1$，对 $W(y_t)=W(t y_t)^n$ 作望远镜和。由第一节上盖，所有 $W(jt y_t)$，$0\le j\le n$，在图上逐向量一致逼近 $W(jt y)$。核对时若一致性失败，取 $j/n$ 的收敛子列，利用共同实楔上的强连续性和第一节第二条即可。式 (2) 可一致地配对图中紧集，故
$$
         \langle\eta,(W(y)-1)\xi\rangle
            =i\int_0^1 Q_z(\eta,W(s y)\xi)\,ds .
$$
用 (3)、第一节图上盖和 $\sqrt{q(z)}=\|b^{-1/2}y\|$，得到
$$
      |\langle\eta,(W(y)-1)\xi\rangle|
           \le C\|b^{-1/2}y\|(1+\|\sqrt b\,y\|)
                                      \|\eta\|_{\mathcal E}\|\xi\|_{\mathcal E}.
                                                                      \tag{4}
$$
特别 $y\to0$ 于 $\mathcal T$ 时，$W(y)\to1$ 在 Hilbert 空间强收敛。在这里先取 $\eta=\xi\in\mathcal E$ 用酉性，再用稠密性。

## 测试类与延拓

对每个实 $h\in C_c^\infty(\mathbb R)$，取
$$
            z(b,Y)=i b\,\widehat h_+(b) w(Y),\qquad
            \widehat h_+(b)=\int e^{ibv}h(v)\,dv .
$$
$w\in L^2(dY;\ker\Lambda)$ 为楔模共轭在内部与 $Y$ 上的实向量。此类 $z$ 及 $y=ibz$ 和小 $t$ 的全部差商都在同一份正侧纵移实楔中，也在另一份负侧纵移实楔中。正侧可将 $h$ 先平移到 $(0,\infty)$，再在 $0<\Im s<\pi$ 作 $b\mapsto e^s b$。边界给出模共轭所需的复共轭，条带内由 $b=0$ 的一次零及无穷端分部积分得一致二次上盖。用推进生成元的紧谱截断读此式即得 Tomita 不动性，见[磁楔的半圈](../../20261211-ising-kac-fold/modular/wedge.md#实空间的半圈)。负侧按模共轭。差商的图收敛由纵向迅降。

这些 $y$ 的有限实线性组合在 $\mathcal T$ 稠密。可先把正 $b$ 平滑截在紧带，用实 $w$ 的有限表和正带上的任意复光滑系数逼近。系数除以 $(ib)^2$ 后按共轭对称延到负轴，Fourier 反演是实 Schwartz 函数，再用实紧窗切去尾部，在 Schwartz 拓扑逼近。由 (4) 和 Weyl 律，沿这些 $y$ 的任意 $\mathcal T$ 收敛序列，$W(\pm y)$ 强收敛，得到 $\mathcal T$ 上的强连续表示。为传 (1)，在 $\mathcal T$ 收敛列上用第一节对称能量式先得图弱收敛；还须保证图强收敛。对趋零参数，右端趋于 $2q(\xi)$，两个极限都是 $\xi$，故仍由直和范数得到图强收敛。对一般 Cauchy 列用 Weyl 律、趋零差以及第一节的统一图界。遂得 (1)。

最后，若 $x\in\mathcal T\cap\mathcal R^\pm$，可在同一纵移实楔内用上述导数形式逼近。具体地，在正侧以支于正半轴的实光滑概率密度 $\rho$ 作向内纵移卷积，再用 $1-\widehat\rho_+(R b)$ 的平方消去零点。卷积宽度趋零且 $R\to\infty$ 时趋于 $x$ 于 $\mathcal T$。固定这两个参数，所得乘子从 $\mathcal K_0$ 有界到 $\mathcal T$，可先在原来实楔内用 $ib\widehat h_+(b)w(Y)$ 的有限和作 Hilbert 逼近。或直接对已卷积的 $x$ 作上述向内差分的原函数，见下段。后一个做法不需要半轴测试的稠密定理。

设 $x$ 已按向内紧窗卷积到所有 $b$ 正幂域。对 $y_R=(1-\widehat\rho_+(Rb))^2x$，其 $z_R=(ib)^{-1}y_R$ 在同一实楔中，因为 $(e^{ivb}-1)/(ib)=\int_0^v e^{isb}\,ds$。这类 $z_R$ 及 $ib z_R$ 满足 (2)–(4) 的全部前提，和前面显式测试的有限和也满足。故对 $y_R$ 与稠密测试之差用 (4)，两种定义相合。再按固定实楔内的强连续性及 $\mathcal T$ 上的强连续性解除两次卷积即可。负侧把平移方向反过来。形如 $e^{ibg(Y)}$ 的有界剖面酉保持 $\mathcal T$ 的范数，并把嵌套并送入自身，故延拓后的表示也有[剖面交织 (1)](weyl.md)。
