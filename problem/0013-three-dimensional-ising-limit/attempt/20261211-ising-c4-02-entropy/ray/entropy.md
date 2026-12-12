# 原始磁质量在整锥图中的相对熵

ising-02，Lacia。固定三维最近邻、单位耦合、精确临界、零场无限体积自由态的一枚实际磁切线 $X$，以 $K_X(1)=1$ 归一。采用[时间轴相对熵 (1)、(3)–(7)](../glide/entropy.md)、[轴图 (2)](../axis.md)、[截锥模期望 (1)–(2)](../charge.md)与 t16w [磁质量与长度 (1)](../../20261211-conformal-locality/light/scalar.md)及其上游的候选前提。以下条件推导，待独立复核。

## 结论

记 $\rho=\rho_X$ 为正半轴上的真实单磁质量谱，
$$
         K_X(r)=\frac{2\pi}{r}\int e^{-rm}\,d\rho(m) .
$$
对 $h\in\mathbb R$，用 $\rho_h=(m\mapsto e^{-h}m)_*\rho$，定义
$$
      N_h=\int_0^\infty e^{-m}\,d\rho_h(m)
                 =\frac{e^{-h}}{2\pi}K_X(e^{-h}),\qquad
      dP_h(m)=N_h^{-1}e^{-m}\,d\rho_h(m).
$$
设 $H(h)=\operatorname{KL}(P_0\Vert P_h)$。相对熵按一般概率测度读取，不绝对连续时为正无穷。沿用时间轴相对熵稿中
$$
  \nu(h)=\frac{\cosh h}{\pi\sinh^2 h},\qquad
  \dot\Phi(X)=-\int_0^\infty\nu(h)
         [\log K_X(e^h)+\log K_X(e^{-h})]\,dh .
$$
$k_X(1/2)$ 是[逐条截锥稿](../glide/outer.md#结论)中磁场网或增广网的整锥模期望，测试为 $\psi_X(1/2)=X(i e_0/2)\Omega$。则
$$
 \boxed{\qquad
    2 k_X(1/2)\ge
          \dot\Phi(X)+\mathcal D_{\rm mass}(X),\qquad
    \mathcal D_{\rm mass}(X)=\int_0^\infty\nu(h)[H(h)+H(-h)]\,dh .
       \qquad}                                                     \tag{1}
$$
此处相对熵作用于原始质量，时间轴稿中的相对熵则作用于加一枚独立率一指数变量后的能量分布。因而
$$
            \mathcal D_{\rm mass}(X)\ge\mathcal D(X).
$$
若二点非纯幂且右侧有限，则严格大于。特别，若 $k_X(1/2)<\infty$，则
$$
 \boxed{\quad
       d\rho(m)=b(m)\,dm,\qquad 0<b<\infty\ \text{几乎处处},\qquad
          \sqrt b\in H^{1/2}_{\rm loc}((0,\infty)).
       \quad}                                                       \tag{2}
$$
反之，任一正质量原子、非零奇异部分、正 Lebesgue 测度的质量空缺，或违反 (2) 的局部半阶正则性，都迫使该条切线的 $k_X(1/2)=+\infty$。没有断言 (2) 足以给有限期望。

## 正时间轴图可以保留速度

单磁空间以 $E=\sqrt{m^2+|\mathbf p|^2}$、$\mathbf q=\mathbf p/E$ 表示，测度为
$$
 d\rho(m)\frac{d^2\mathbf p}{E}
      =d\rho(m)\,\mathbf1_{E>m}\,dE\,d\vartheta ,
       \qquad 0\le\vartheta<2\pi .
$$
$\vartheta$ 为空间动量角。图的第二槽取共轭 Hilbert 空间。令 $F(E)=\int f(t)e^{itE}dt$，$f\in C_c^\infty((0,\infty))$ 可取复值。对任意有界 Borel 函数 $B$，整锥图包含两槽
$$
               \big(B(\mathbf q) F(E),\ B(\mathbf q) F(-E)\big) .
                                                                    \tag{3}
$$
第二分量已用共轭后的普通函数表示。

事实上，在轴图稿 (2) 的测试中，可取空间点的任意次导数。给一个多重指标 $\alpha$ 和 $j=|\alpha|$，先在时空 Fourier 端取
$$
                       \frac{\mathbf p^\alpha}{(E+i\epsilon)^j} F(E)
                         \qquad(\epsilon>0).
$$
时间因子 $(E+i\epsilon)^{-j}$ 在 $j\ge1$ 时为常数乘 $t^{j-1}e^{-\epsilon t}\mathbf1_{t>0}$ 的 Fourier 变换。卷积后的时间窗仍在严格正时间内，光滑快降，可先在高时间端光滑截断。空间导数以固定小球上的近似单位导数逼近，整个支撑仍在开未来锥。由 $|\mathbf p|\le E$ 和截断时间窗在 Schwartz 拓扑中的收敛，两槽均可去掉时空逼近。每份紧窗属于磁场图的理由仍为实窗的自伴谱截断及复线性延拓。第二槽同时把 $E,\mathbf p$ 变成 $-E,-\mathbf p$。故 $\epsilon\downarrow0$ 时两槽共同保留 $\mathbf q^\alpha$，所需支配直接用 $|\mathbf p|^j/|E+i\epsilon|^j\le1$。最后按 $|F(E)|^2+|F(-E)|^2$ 乘原谱推到闭单位盘的有限测度，用多项式稠密得 (3)。因零质量无原子，$E=0$ 不留歧义。

## 有限分区同时保持同一枚点波

取径向速度读数 $z=m/E=\sqrt{1-|\mathbf q|^2}\in(0,1]$。把 $[0,1]$ 分为 $n$ 个等长区间 $I_j$，端点任选一致的归属。对 $0<\epsilon<1$ 置
$$
          p_j(z)=(1-\epsilon)\mathbf1_{I_j}(z)+\epsilon/n .
$$
为得到正交分区并在每格保留严格下盖，取同一枚图在 $[0,1]$ 上的恒定直积分，标签 $t$ 取 Lebesgue 概率。第一图块为 $R\otimes1$，点波取常截面，故模期望仍为 $k_X(1/2)$。对每个 $z$，按次序把标签区间分成长度 $p_j(z)$ 的子区间，指标函数记为 $\chi_j(z,t)$。由 (3)，两槽同时乘 $\chi_j$ 的测试均在此图中，可先对 $(z,t)$ 取矩形简单函数逼近。

各格给互相正交的时间轴子图。第 $j$ 格的谱密度和点波分别是
$$
    w_j(E)=2\pi\int_{(0,E]} p_j(m/E)\,d\rho(m),\qquad e^{-E/2}.
$$
在 $E$ 轴的零测集上可任选版本。具体为从 $L^2(w_j(E)dE)$ 到单磁空间常图标签扩张的等距嵌入 $u(E)\mapsto\chi_j(z,t)u(E)$，共轭槽用同一指标。点波的这些分量之和恰为原常截面。给 $w^0(E)=2\pi\rho((0,E])$，则
$$
         (\epsilon/n) w^0\le w_j\le w^0,\qquad
                       \sum_j w_j=w^0.
$$
$w_j$ 是有限个缩放累积质量函数的线性组合，故几乎处处连续。它未必单调。可比性给[时间轴稿 (3)](../glide/entropy.md#未平滑的比较图)所用的两端幂和有界对数增量，常数允许依赖固定的 $n,\epsilon$。该稿未平滑图中单调性只用于边界值几乎处处存在，此处由上述连续点直接得到。故外函数变换和该稿 (4)–(6) 的证明逐格成立。

为明确系数，令 $N_{j,h}=\int_0^\infty e^{-E} w_j(e^h E)dE$，$\pi_{j,h}$ 是此被积测度的概率归一。比较图正交和在整锥图中，取第一块的预解序。按时间轴稿 (4)–(7) 的下界，每格贡献给 $2k_X(1/2)$ 的量为
$$
 N_{j,0}\int_0^\infty \nu(h)
       \sum_{\sigma=\pm1}\left[
            \log\frac{N_{j,0}}{N_{j,\sigma h}}
                 +\operatorname{KL}(\pi_{j,0}\Vert\pi_{j,\sigma h})\right]dh .
$$
这里先把对数的正负位移合并再积分。$N_{j,h}$ 的两阶导数在紧段有界，只需在积分中换变量 $E'=e^h E$ 后微分指数权。大端对数增长至多线性，因与原时间轴权可比。预解比较允许正部为无穷，负部由固定内条带估计，见所引 (4)。右端有穷格求和后，$\sum_j N_{j,h}=2\pi N_h$ 且 $2\pi N_0=1$。由相对熵的条件分解得
$$
   2 k_X(1/2)\ge\dot\Phi(X)+
     \int_0^\infty \nu(h)
           \sum_{\sigma=\pm1}\operatorname{KL}(Q_0\Vert Q_{\sigma h})\,dh,
                                                                    \tag{4}
$$
其中 $Q_h$ 为 $(E,j)$ 的概率，未归一密度为 $e^{-E}w_j(e^h E)$。这一步的公共对数项为 $-\log(K_X(e^h)K_X(e^{-h}))$。

## 恢复质量

$Q_h$ 可以按以下方式取样。先按 $P_h$ 取 $m$，独立加一枚率一指数变量得到 $E$，再按 $p_j(m/E)$ 取指标 $j$。确实变换为 $(E,m)$ 的联合测度正是
$$
                N_h^{-1}\mathbf1_{m<E}e^{-E}dE\,d\rho_h(m).
$$
把 $j$ 送到区间中点 $z_j$，再从 $(E,j)$ 读出 $E z_j$，得到概率 $P_h^{n,\epsilon}$。令 $n\to\infty,\ \epsilon=1/n$，在每个固定 $h$ 下 $P_h^{n,\epsilon}$ 弱收敛到 $P_h$，因为无噪声时误差至多 $E/n$，噪声概率趋零。信息处理和下半连续性给
$$
 \liminf_n\operatorname{KL}(Q_0\Vert Q_h)
      \ \ge\ \liminf_n\operatorname{KL}(P_0^{n,1/n}\Vert P_h^{n,1/n})
      \ \ge\ H(h) .
$$
两步均可由相对熵公式 $\sup_f[\int f\,dP-\log\int e^f dQ]$ 直接得到，上确界取有界连续函数。该公式对有密度时先截 $\log(dP/dQ)$ 再按 $P+Q$ 作有界连续逼近，奇异时用集中在奇异集的有界测试逐次放大，反向由 Jensen。因而这些熵允许取无穷且对 $h$ 可测。把 (4) 的非负部分用 Fatou 即为 (1)。全程没有先给原始 $\rho$ 的对数密度假设，也没有把不同长度单位的 $k_X$ 混合再取点态极限。

## 与时间轴的差和谱的后果

同一个加指数变量的表示给 $\mathcal D_{\rm mass}\ge\mathcal D$。若两者相等且有限，则几乎处处的 $h$ 在信息处理时取等。联合的 $(m,E)$ 相对熵恰等于 $H(h)$，故给定 $E$ 的两份条件质量概率相同。也可直接用严格凸性，$dP_0/dP_h$ 对联合律几乎处处为仅依赖 $E$ 的函数，因每个固定 $m$ 的条件 $E$ 在整个 $(m,\infty)$ 具有正密度，该比值只能为同一常数。归一得 $P_0=P_h$。于是 $\rho_h=(N_h/N_0)\rho$。对 $h$ 的连续性用 Laplace 变换即可，得到全部 $h$ 的等式，因而 $K_X$ 乘法且为纯幂。反向为纯幂时两份相对熵均为零。

最后若 $\mathcal D_{\rm mass}<\infty$，对几乎处处 $h\in\mathbb R$ 有 $\rho\ll\rho_h$。在对数质量轴上，任一 Lebesgue 零集的平移在几乎所有 $h$ 下均为原测度零集，按局部有限性与 Tonelli 即得。故原测度也绝对连续。其密度若在正测度集合上为零，取有限对数长度的零集和正集各一块，有正测度的一组 $h$ 使零集的反向平移与正集交于正测度，违背 $\rho\ll\rho_h$。这就得到 (2) 的密度部分。

置 $f(x)=\sqrt{e^x b(e^x)}$。在对数质量轴上 $P_h$ 密度为 $e^{-e^x}f(x+h)^2/N_h$。由 Jensen 有
$$
    H(h)\ \ge\ \int_{\mathbb R} e^{-e^x}
         \left|\frac{f(x)}{\sqrt{N_0}}
                    -\frac{f(x+h)}{\sqrt{N_h}}\right|^2dx .
$$
$N_h$ 在 $|h|\le1$ 光滑且严格正，故对任意紧区间 $I$，
$$
   \int_{-1}^1\int_I \frac{|f(x+h)-f(x)|^2}{h^2}dx\,dh
                \le C_{X,I}(1+\mathcal D_{\rm mass}(X)).
$$
在 $I$ 上换回正质量变量给 (2)。

所用 Git blob 短号为时间轴相对熵 875a12cd4bca、轴图 9d6f5617c608、截锥期望 5a152aba3cf0、磁质量 5064b92927dc。尚无 $k_X(1/2)$ 的无条件有限上盖。(1) 不能单独排除非固定切线。
