# 抛物线荷谱尾与真空副本

本端 ising-c2-08，Lacia。逐实际切线，或取一列实际切线 $X_j\to X$。用 07 [能量紧空间](../../20261211-ising-c4-07-radial-comparison/massless/leak.md#能量有界序列中的实现)、[局部正规表示 (1)](../../20261211-ising-c4-07-radial-comparison/massless/local.md)、[真空中心支撑](../../20261211-ising-c4-07-radial-comparison/massless/singular.md#中心支撑)，02 [有界二次型 (1)–(2)](../../20261211-ising-c4-02-entropy/review/internal.md)、[二阶矩](../../20261211-ising-c4-02-entropy/review/orbit.md)和 t16w [零面磁点 (1)–(3)](../../20261211-conformal-locality/shellflux/point.md)。均保留相应物理前提和候选状态。使用全部翻号扇区上的型，真空另取平移和荷都为零。本文用 $Q_n$ 表**抛物线**荷，07 普通角稿记作 $Q_r$ 的量则是角局域的**总光向动量**。

## 结论

固定自由超滤子。$\mathcal L$ 是 Hilbert 超积内共同有界能带序列的闭张成，$D$ 为物理时间能量。记向量为 $z=[z_j]$。取一个未来零轴 $n$，时间分量 $1/\sqrt2$，其适配标架中
$$
    \sqrt2 D=a+b,\qquad b=P\cdot n,\qquad
    2ab=M^2+k^2,\qquad Q_n=b(Y^2+\Lambda^2),\quad Y=i\partial_k .
$$
定义 $\mathcal P_n$ 为下列条件在 $\mathcal L$ 中给出的闭子空间，$P_n$ 为其投影，
$$
       \lim_{L\to\infty}\lim_\omega
               \|\mathbf1_{\{Q_{j,n}>L\}}z_j\|=0 .                    \tag{1}
$$
则 $P_n$ 与平移、与全部实时间紧支磁指数酉的提升对易，并且
$$
        \boxed{\quad \mathcal P_n\cap\ker D=\mathbb C\Omega_X .\quad}  \tag{2}
$$
特别若 $z\in\mathcal P_n$，则它在 $\overline{\pi(\mathfrak A_X)\ker D}$ 上的投影属于强收敛副本 $\mathcal H_X$。不会沿额外零能向量产生另一个真空副本。

更一般地，令 $Z_{\rm vac}$ 为该真空副本在 $\mathfrak B=\pi(\mathfrak A_X)''$ 的中心支撑。若此外 $z$ 在一段正长开角内没有横向逃逸的光向动量，按下文 (6) 的平均意义，则
$$
              \boxed{\qquad Z_{\rm vac} z\in\mathcal H_X .\qquad}      \tag{3}
$$
故在此类有界序列上，欲取强收敛子列，只需排除全局真空奇异部分。没有把局部正规性当成全局正规性。

## 谱截断的能量费用

取实光滑紧支 $\chi$，在正半轴介于零与一、单调不增，在 $[0,1]$ 为一，在 $[2,\infty)$ 为零。令 $p_m(y)=y^2/(1+y^2/m^2)$，$H_m=b\int p_m(Y+x)\,\mu(dx)$，$F=\chi(H_m/L)$。为简洁省去 $j$。在 $b$ 有界带，先离开零点，用质量型加回横动能，得到
$$
  \Gamma_a(F)=\tfrac12[F,[a,F]]
      =\frac{|\chi'(H_m/L)|^2}{2L^2}\ H_{(p_m')^2}
      \ \le\ \frac{2|\chi'(H_m/L)|^2 H_m}{L^2}
      \ \le\ C/L .                                                    \tag{4}
$$
这里 $H_g$ 为剖面 $g$ 的荷。链式公式先用 $e^{itH_m}$ 的二次型共轭，在固定 $m$ 下 $\sqrt a$ 图费用至多随参数线性增长，故 Fourier 积分可逐次展开。二重项是与 $H_m$ 交换的乘子，三重及以上消失。对 $e^{itF}$ 可同法展开或用有界图算子级数。由 $a$ 非负，在 $\sqrt a$ 图域
$$
 \begin{aligned}
    |\langle w,i[a,F]w\rangle|&\le C L^{-1/2}\|\sqrt a w\|\,\|w\|,\\
     \|\sqrt a e^{itF}w\|&\le\|\sqrt a w\|+C |t|L^{-1/2}\|w\| .
 \end{aligned}
$$
以一枚紧支光滑函数在 $[0,1]$ 上表示恒等函数，作 Fourier 积分得 $\|\sqrt a Fw\|\le C(\|\sqrt a w\|+ L^{-1/2}\|w\|)$。均与 $m,b$ 无关，故可撤去 $b$ 下截断。横移一项有
$$
      |[k,F]|\le L^{-1}|\chi'(H_m/L)|\,2\sqrt{bH_m}
                             \le C\sqrt{b/L} ,
$$
由质心标架的横导数和概率 Cauchy 得到。$F$ 与 $b$ 强交换。取 $m\to\infty$，由二阶矩 $H_m\uparrow Q_n$ 于交换谱。$F$ 强趋 $F_L=\chi(Q_n/L)$。半阶图上盖按下半连续保留。将交换子先夹在两枚有界能带上取极限，保持上述界。

因此固定 $L$ 的 $F_L$ 逐列作用保持 $\mathcal L$。它们在 $\mathcal L$ 上随 $L\to\infty$ 强趋 $P_n$，因为 $F_{2L}F_L=F_L$，且近似恒等的条件等价于 (1)。两端截共同能量带后，对上述交换子界极化，沿任一固定有限平移段积分得 $O(L^{-1/2})$。故 $P_n$ 与物理平移对易。

## 磁点换槽

在原网，$p_m(0)=0$，零面共轭给磁点型 $\Phi$ 在原点的换槽
$$
            \Phi(0;F\xi,\eta)=\Phi(0;\xi,F\eta) .                    \tag{5}
$$
确实先对 $e^{itH_m}$ 用共轭，再取实函数的 Fourier 积分。两端先取共同有界能带，则 $b$ 有界。取 $\beta/2<s<1/2$，点型在两槽 $(1+a+b)^s(1+b)^s$ 图上有共同界。由上节的半阶图界和插值，先令 $m\to\infty$，再在固定 $L$ 取超极限。后一处可以先在 $a$ 上取连续紧截断再撤去，所损失的 $s$ 阶图一致小，见 07 [点型与超积](../../20261211-ising-c4-07-radial-comparison/massless/point.md#点型与超积)。最后在超积中 $L\to\infty$，再由同一插值和 $P_n$ 保能带，得 (5) 对 $P_n$ 成立。用平移换到任一时空点。

涂抹后在所有共同紧能带夹取中成立。对时间 Gevrey 磁窗，用[能带展开 (5)](../criterion.md#从磁多项式到有界算子)，每个有限乘积可逐一撤掉中间能带。对初始能带上界 $B$，该页级数的 $(1+L)^{m\nu+k_0}$ 换成 $(1+B+L)^{m\nu+k_0}$ 即可。仍有带 $B$ 常数的整级数，故 $P_n$ 与原列磁指数酉在 $\mathcal L$ 中对易。其在强收敛向量上的限制由磁窗强收敛给出，在全体 $\mathcal L$ 上用 07 局部正规稿的提升唯一性。一般光滑窗在公共菱形内以 Gevrey 逼近，用共同核上收敛及局部正规性即可。这里没有要求每枚菱形的磁代数与重采样代数一致。

## 无额外零能

在每个 $b>0$ 的原标架，$0<D\le\epsilon$ 需要 $|k|\le C\sqrt{\epsilon b}$，$Q_n\le L$ 需要 $|Y|\le\sqrt{L/b}$。两个外变量的区间谱投影之积，范数由一维 Fourier 核的 Hilbert–Schmidt 范数上盖。内部变量只张量恒等。因而
$$
   \|\mathbf1_{\{0<D\le\epsilon\}}\mathbf1_{\{Q_n\le L\}}\|
                           \le C(\epsilon L)^{1/4} .
$$
$D=0$ 只有真空，零轴无另一个 $b=0$ 扇区，用 07 [零壳](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)。在超积内先取 $L$ 使 (1) 的尾小，再送 $\epsilon\downarrow0$，得 (2)。

07 [空间直线 (1)](../../20261211-ising-c4-07-radial-comparison/massless/ground.md)给出每个零能单位向量在准局域代数上的态都是真空。对不同零能向量极化，$\overline{\pi(\mathfrak A_X)\ker D}$ 即真空表示的重数放大，副本由零能空间标记。每枚副本都可只用实时间磁指数酉乘积在该真空向量上的像张成，由原磁重建的循环性。因此 $P_n$ 在此空间上恰是取出原始强收敛副本。该空间约化 $P_n$，得 (2) 后的断言。

## 从真空中心支撑去掉有能旁观量

取角段 $I$，以单位时间分量 $1/\sqrt2$ 的 $n(t)$ 参数化，方向非常值且单射。置 $b_t=P\cdot n(t)$，取 $0\le f_R\le1$ 的光滑横窗，在 $[-R,R]$ 为一，支于 $[-2R,2R]$，随 $R$ 单调增加。附加前提为对每枚能量连续紧截断 $z^B=\chi_B(D)z$ 有
$$
   \lim_{R\to\infty}\lim_\omega
      \int_I \langle z_j^B,(b_{j,t}-H_{j,n(t),f_R})z_j^B\rangle\,dt=0 .
                                                                    \tag{6}
$$
可以在小角片取正光滑角权。若 (1) 在该弧上均匀，则 (6) 成立。确实在共同能带上 $0\le b_t-H_{n(t),f_R}\le\min(b_t,Q_{n(t)}/R^2)$，上节的平移估计及固定时移 Fourier 积分使 (1) 对 $z^B$ 仍均匀。

使用 07 [普通角空间 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/massless/ordinary.md)、[从属 (1)](../../20261211-ising-c4-07-radial-comparison/massless/affiliation.md)和[真空副本 (2)](../../20261211-ising-c4-07-radial-comparison/massless/singular.md#真空副本)。在角空间常值向量 $1\otimes z^B$ 上，(6) 即缺失的光向动量期望为零，投到真空中心支撑后仍为零。原因是它为正且与中心投影对易，后者也与真平移对易。角尺度的归一差可作有正上下界的乘法。真空中心上 $\pi(A)=A\otimes1$，物理平移是真空平移与正能平移 $U_{\rm sp}$ 的张量积，真空副本上局域光向动量是第一因子的 $P_X\cdot n(t)$，按同一重数放大。故缺失量为 $1\otimes P_{\rm sp}\cdot n(t)$。正长角段上方向的积分严格类时，得 $Z_{\rm vac} z^B$ 在旁观零能空间，撤掉 $B$ 亦然。于是 $Z_{\rm vac} z$ 正是 $z$ 在 $\overline{\pi(\mathfrak A_X)\ker D}$ 上的投影。由 (2) 后的断言得到 (3)。只用一次固定轴的 $P_n$ 与磁指数酉对易，没有取它与中心投影的交换性。

t16w [全角位置 (2)](../../20261211-conformal-locality/midpoint/direction.md)的波直接满足 (1)、(6)。该处用 $h=1$ 的修正波即可，误差在普通范数趋零。对等虚度主项另有 06 [低质量强逼近 (1)–(2)](../../20261211-c4-06-exterior-response/jet/pole.md)和 07 [高极点 (1)](../../20261211-ising-c4-07-radial-comparison/pole/record.md)的短路。本文在没有高阶真局域近似时仍可用。尚未证明 (1)、(6) 单独能排除与真空全局不相交的正能表示。
