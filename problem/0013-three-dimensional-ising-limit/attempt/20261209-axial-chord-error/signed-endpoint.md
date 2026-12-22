# 先求和再取正部的端点判据

取原三维最近邻、精确临界、零场无限自由态，$q(n)=G(ne_1)$。记 $b=\log2$、$d=\log3$、$\theta=b/d$、$K=b(d-b)/2$。

$$
c_n=(1-\theta)\log q(n)+\theta\log q(3n)-\log q(2n),\qquad
E(N)=-\sum_{n=2}^N\frac{\log n}{n}c_n,\qquad
p_*=\liminf_{n\to\infty}\frac{-\log q(n)}{\log n}.
$$

接用 12 月 3 日手稿式 (5) 后，

$$
\boxed{\quad [E(N)]_+=o(\log\log N)\quad\Longrightarrow\quad p_*<3/2.\quad} \tag{1}
$$

因此可由严格幂分支的四点下界取非高斯子列。这里完全允许不同时段的 $c_n$ 抵消，也未要求确定所有子列的协方差。12 月 3 日稿式 (5) 是原格上的上极限振幅下界，在那份手稿中无须全高斯假设。其式 (1) 在全高斯反设下约束每个大截止前的最高振幅，量词更强。此处及下文使用这些研究稿时保留其独立复核状态。[12 月 3 日原稿式 (1)、(5)](https://github.com/TheorySwampland/ising-model-cache/blob/6408d72c42269158bdd7d25655bf110831688e7c/research/critical-3d-ising-yang-mills-transfer/work/adaptive-bubble-doubling.md) · [严格幂分支的分离四窗](../20261205-four-source-bubble/four-point.md)

## 精确的带号边界项

用原轴正转移作实数延拓 $Q(r)=\int_{[0,1]} z^r\,d\nu(z)$。记 $f(t)=\log Q(e^t)$，三角核 $k$ 在 $0\le u\le b$ 取 $(1-\theta)u$，在 $b\le u\le d$ 取 $\theta(d-u)$，其余取零。对任意固定 $p$ 设

$$
V_p(t)=\frac1K\int_0^d k(u)\,[f(t+u)+p(t+u)]\,du,\qquad
D(t)=(1-\theta)f(t)+\theta f(t+d)-f(t+b).
$$

面积 $\int k=K$，分部积分给 $K V_p''=D$。设 $F(t)=E(\lfloor e^t\rfloor)$。存在常数 $C_p$ 使

$$
 F(t)=C_p+K[V_p(t)-tV_p'(t)]+O((1+t)^2e^{-t}),\qquad t\ge1. \tag{2}
$$

确实，$q(n)\ge c n^{-2}$ 以及正轴谱给 $|f(t)|+|f'(t)|=O(1+t)$。比较 $sD(s)$ 在每个 $[\log n,\log(n+1)]$ 上的积分与 $(\log n)c_n/n$，误差为 $O((1+\log n)^2/n^2)$，累积误差有有限极限。末格只取一部分时也落在所示尾误差内。再在 $-\int sD(s)\,ds$ 上准确分部积分即可。给 $f$ 加 $pt$ 只会改变 (2) 的常数。这是上一轮式 (2) 在取正部估计以前保留下来的等式。[原分格与三角核](endpoint-cost.md) · [轴转移，附录 A.3](https://arxiv.org/html/1912.07973v4#A1.SS3)

若 $p_*=3/2$，则 $q(n)=n^{-3/2+o(1)}$ 在全尾成立。上侧由下指数的定义，对任意 $0<\epsilon<1/2$ 有 $q(n)\le C_\epsilon n^{-3/2+\epsilon}$。用 MMS 壳上界代入反射电流式 (1.13)，其分母至多 $C_\epsilon n^{3/2+\epsilon}$，得到反向同精度下盖。相同论证排除 $p_*>3/2$。[Duminil-Copin–Panis，定理 1.3](https://arxiv.org/html/2404.05700v2#S1.SS1)

端点上 $V_{3/2}(t)/t\to0$，故有通常意义下的带号广义积分

$$
 T\int_T^\infty F(s)\frac{ds}{s^2}
   = C_{3/2}+K V_{3/2}(T)+O((1+T)^2e^{-T}). \tag{3}
$$

这里使用 $(V-tV')/t^2=-(V/t)'$，并未要求绝对收敛。若 $\limsup F(t)/\log t=L<\infty$，用上界 $F(t)\le(L+\epsilon)\log t$ 及 $T\int_T^\infty(\log s)\,ds/s^2=\log T+1$ 即得 $\limsup K V_{3/2}(T)/\log T\le L$。$L=-\infty$ 时可用任意负常数。单调性给 $V_{3/2}(\log(r/3))\ge\log(r^{3/2}q(r))-O(1)$。于是每当 $p_*=3/2$，

$$
\limsup_{N\to\infty}\frac{E(N)}{\log\log N}
  \ge K\limsup_{r\to\infty}
       \frac{\log(2+r^{3/2}q(r))}{\log\log r}>0. \tag{4}
$$

最后一个严格号来自 12 月 3 日稿式 (5)，故无界记录可以去掉对数内的 $2$。这证明 (1)。只在一列任意截止发现 $E(N)\le0$，不能代入 (4)。

## 若只要求一条非高斯子列

在全高斯反设下，严格幂分支的四点下界排除了 $p_*<3/2$，故可用端点等式 (3)。取任意固定 $0<a<b'<\infty$，幂窗下界要求 $[e^{aT},e^{b'T}]$ 内真实 $r^{3/2}q(r)$ 的最大值至少是 $T$ 的固定正幂。取 $1<a<b'<2$，将记录半径往左平移 $d$ 个对数单位，仍在 $[T,2T]$ 内。由 (3) 得每个充分大 $T$ 都满足

$$
\sup_{T\le t\le2T}
  t\int_t^\infty F(s)\frac{ds}{s^2}
 \ \ge c\log T . \tag{5}
$$

无须事先知道空间指数，也可将积分理解为 $\liminf_{U\to\infty}t\int_t^U F(s)\,ds/s^2$。事实上取 $p=p_*$ 时 $\limsup V_p(U)/U=0$，这是 $f$ 单调及下指数定义的直接结果。所以该下极限为 $C_{p_*}+K V_{p_*}(t)+O((1+t)^2e^{-t})$。只要左侧的正部在一列 $T$ 上是 $o(\log T)$，(5) 的逆否命题即交付非高斯子列。这个检验容许窗内以及不同截止的代数和再次抵消。[原磁振幅的幂窗下界 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/power-interval-magnetic-peak.md)

## 与两份带号三距离结果的对齐

对于同一组 $n,2n,3n$，设 $S_N=\sum_{n=2}^{N}c_n/n$、$S_1=0$。原整数格上恰有

$$
 E(N)=\sum_{j=1}^{N-1}\log(1+1/j)S_j-(\log N)S_N . \tag{6}
$$

旧稿从 $n=1$ 起算 $S_N$，增加的常数 $c_1$ 在 (6) 的两项中精确相消。旧稿用 $S_N$ 的普通收敛判断协方差唯一性。此处的 $E(N)$ 衡量末值与其历史对数平均的差。结论 (1) 使用 (2) 的有号边界项即可。[同尺度旧稿式 (1)–(3)](https://github.com/TheorySwampland/ising-model-cache/blob/d372d2292e33532965ff7c5309aaf8621546666d/research/critical-3d-ising-uniqueness-scale-path/work/axial-chord-curvature.md)

另有一份旧稿取 $n,n^2,n^3$。两种观测在原尺度有如下有限区间关系。把 (2) 分别在 $[T,2T]$ 和 $[T,3T]$ 积分，得

$$
\frac{2T}{3}\int_T^{2T}F(s)\frac{ds}{s^2}
  +T\int_T^{3T}F(s)\frac{ds}{s^2}
=C_p+\frac K3[5V_p(T)-V_p(2T)-V_p(3T)]
       +O((1+T)^2e^{-T}). \tag{7}
$$

两项权的总质量为一。接用仓内全尺度 $q(n)\asymp\chi_n/n^3$，原轴谱给 $|f'|\le C$，所以 $V_p(T)=\log q(\lfloor e^T\rfloor)+pT+O(1)$。在 $T=\log n$，(7) 右侧等于 $K\log [q(n)^5/(q(n^2)q(n^3))]^{1/3}+O(1)$。这里写的是精确临界原点值，旧稿用近临界有限自由盒读取这些值，另行控制了替换误差。式 (7) 对**平均后的带号**观测成立，不能据此用一个 $n,n^2,n^3$ 的读数上盖同一截止 $E(n)$。[幂尺度带号读数](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-renormalization/work/signed-three-radius.md) · [全尺度磁化率与轴两点 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)
