# 历史积分可撤一枚慢权

Lacia，t16v。用[历史端点 (1)–(6)](border.md)、本端[慢权磁标定 (1)–(7)][magnet]、08 [紧局域图 (3)][graph]、10 [共同测试 (2) 前][moving]及其所列候选输入。保留原来的实际切线与双楔识别。不用额外的首谱条件。这里的权用在**范数的一次积分**内。

## 结论

可对全部实际切线选同一连续非减权，满足
$$
       w(0+)=0,\quad w(1)=1,\quad
          1\le w(t)/w(s)\le(t/s)^{1/8}
                                    \quad (0<s\le t\le1).           \tag{1}
$$
在[历史端点](border.md)的记号下，只要
$$
 \boxed{\qquad
   \sup_j\int_{3/R}^1 w(q)\sqrt{W_j(q)}\,\frac{dq}{\sqrt q}
              <\infty,\qquad W_j(q)=J_{Y_j}(R)m_{Y_j}(Rq),
       \qquad}                                                      \tag{2}
$$
就有[热源入口 (2)–(3)][entry]的局部弱极限、磁标定、锐压力。每个所得初值 $C$ 在全内部重数上满足
$$
 \boxed{\qquad
           (1+\Lambda)^{-3/2} C\in\mathcal K,\qquad
           \cos(tM)C=C\qquad(t\in\mathbb R).
       \qquad}                                                      \tag{3}
$$
同样适用于任一更大的 (1) 型权。已有权的有限次逐点最大值仍满足 (1)。在[磁标定稿 (1) 后][magnet]选取的热源权记作 $w_0$，下面取 $w\ge w_0$，故只需证明 (3)。因 $W_j$ 非增，(2) 给
$$
 W_j(q)\le C/[q w(q)^2]\le C q^{-5/4}\qquad(3/R\le q\le1)
$$
近 $3/R$ 的段用 $W_j\le C r^{2\beta-1}$。由局部入口，
$\|\mathbf1_{\Lambda\le L}C\|\le C'(1+L)^{5/4}$，故 (3) 首项成立。

## 共用权

先固定一枚[历史端点](border.md)和[一次时间稿](dini.md)的共同双楔测试 $\phi=(ab)^N\psi$。只取有余量的紧局域词及其固定平滑、固定群导数和推进 Gaussian。按历史端点 (4) 和一次时间稿 (4)，置 $q=c v\ell$，$v=h/r$，对非中心片中 $q\le1$ 的位置及能量两项，除以 $G$ 后有上盖
$$
             e_{\ell,\phi}(q)\sqrt q\,\sqrt{W_j(q)},\qquad
         0\le e_{\ell,\phi}(q)
           \le C_\phi\min(1,\ell^{N-1})(\ell^{-1}+\ell^{-3/4}),
             \qquad e_{\ell,\phi}(0+)=0 .                         \tag{4}
$$
这里将历史端点 (5) 的小量重新合并，$e_{\ell,\phi}$ 是整个估计的系数。可取所有 $r,h$ 的共同包络，因为在 $h\ge r^\kappa$ 下有 $h\ge v^{-\kappa/(1-\kappa)}$。固定 $\ell$，$v\downarrow0$ 时 $h\to\infty$，变化切线的尾模可用 [10 共同二次尾][tail]。常数 $c>0$ 可先固定。故 $E_\phi(q)=\sum_\ell e_{\ell,\phi}(q)$ 一致有界且在零端趋零。这里 $N$ 固定充分大。

在任一可数表 $\{\phi_i\}$ 上，令 $d_i=1+\sup E_{\phi_i}$，以及
$$
    e(q)=\sup_{0<t\le q}
               \sum_i 2^{-i}\sqrt{E_{\phi_i}(t)/d_i},\qquad
    w(q)=\max\left\{w_0(q),\,
           \sup_{0<t\le1} e(t)\min(1,(q/t)^{1/8})\right\}.
$$
编号从一开始。直接有 (1) 与 $E_{\phi_i}(q)/w(q)\to0$。于 $q\le\eta$ 的积分由 (2) 乘 $\sup_{0<q\le\eta}E_\phi(q)/w(q)$ 支付。$q\ge\eta$ 且 $h\le\rho/\epsilon$ 时，只有 $\ell\gtrsim\eta/\rho$，故固定 $\eta$ 后先送 $\rho\to0$，用 (4) 的可和尾。在 $q>1$ 仍有 $W_j\le C$，原证不变。由此得[历史端点 (6)](border.md)。固定 $\rho$ 的光动量两端只须把[一次时间稿 (5) 后](dini.md)的 $(v\ell)^{-1/2}$ 换成 $(v\ell)^{-5/8}$，仍可和。

## 长度图提升

置
$$
      S=1-\partial_k^2+\Lambda^2,\qquad T=bS,\qquad
                 \mathcal K_d=\operatorname{Dom}(1+\Lambda)^d .
$$
有两个提高图阶的事实。

* 右楔紧局域群光滑的有界自伴词，真空向量为 $z$。对任意固定的动量多项式 $L$，有 $L z\in\operatorname{Dom}T$。由 [08 紧局域图 (3)][graph]，将支撑取入 $c(1+y^2)$ 的较窄截锥，负对数模生成元取与[本端图核 (2)][core]相同的方向。该稿的正生成元可直接取 $T$，因为证明只用 $e^{icT}$ 的半边包含、Tomita 半圈和推进协变。也可将 $b$ 一项直接交给平移导数，实际支撑仍含在 $cy^2$ 的截锥内。各固定动量幂由紧支平移求导得到。沿纵向推进作 Gaussian 平均的 $\psi$ 也有该结论，因图代价只乘固定指数。
* [本端图核 (1)][core]中的稠密性成立于 $\operatorname{Dom}J\cap\operatorname{Dom}T$，$J=-i b\partial_b$。确实把该稿 (2) 换为
$$
       \|T z\|\le C_c(\|z\|+\|J z\|)
                   \qquad (z\in V_c\cap\operatorname{Dom}J)
$$
    即 [08 同式 (3)][graph]。在 $V_c$ 中先按普通范数逼近，再对差作固定的实紧支推进卷积，支撑在 $[-l,l]$ 的卷积保留 $V_{c e^{-l}}$，且 $J$ 图差由原普通误差控制。故逼近在 $T$ 图中成立。原证最后使用的 $\log b$ 光滑、$S$ 有界谱段、Gaussian 磨光的向量和它的 Tomita 共轭均已在 $\operatorname{Dom}T$ 内。乘 $e^{icT}$ 后令 $c\downarrow0$ 在 $T$ 图中强收敛，$J$ 图只多一项 $cT$。照原证得到加强的图核。去掉 $J$ 图要求后仍稠密，先作推进卷积即可。

上面选权时用可数表足够。为避免对共同生成词的种类增加限制，可在每个整数参数 $i$ 下直接取测试族包络。支撑及至楔边界距离倒数至多为 $i$，算子范数、所需有限阶平移及 Lorentz 导数范数至多为 $i$，推进 Gaussian 宽度在 $[1/i,i]$ 内。只需固定 $\phi$ 及其一次群导数所用的有限阶平移图，$N$ 可以固定。对该族 [局域测试族 (3)](family.md) 给出相同的一致尾。具体在 05 同槽双楔表示中先限两份 Gaussian 积分在紧推进段，各方向支撑和导数界共同有界。两端的积分按 05 异槽上盖只多固定指数，故可一致去截断。因而 (4) 的可和界及固定档小量在同一族内成立，$E_{\phi_i}$ 可换成该族上逐档先取上确界的和。所测共同词仍由 [10 共同测试稿][moving] 提供，每枚固定测试属于某一族。图核稠密与该稿相同，只在普通稠密后才要求导数。

最后，固定 $x=b>0$ 有
$$
            \operatorname{Dom}S
                  \hookrightarrow C_0(\mathbb R_k;\mathcal K_{3/2}),
$$
由 $\int_{\mathbb R}(1+\lambda^2+\xi^2)^{-2}d\xi
=C(1+\lambda^2)^{-3/2}$ 作 Cauchy。$\phi=(ab)^N\psi$ 的此图范数对 $dx/x$ 可积。事实上 $\int x\|S(L\psi)(x,\cdot)\|^2dx<\infty$，在零端先提出 $x^N$，另一端直接用 Cauchy。对 $z$ 同理。故按[一次时间稿 (6)](dini.md)把 $\rho$ 送到零，再撤推进 Gaussian，得到同一迹恒等式。窄截锥内留余量的单向平移及群磨光参数都可用，因每份固定参数测试已在所选各族的并中。

由 t16y [余弦传播 (2)][rest]，在 $\mathcal K_{3/2}$ 上
$\|\cos(tM)\|\le C(1+|t|^{3/2})$。该稿由长度分层积分得出的证明适用于每个正图阶。故可按其两次单向平移论证得
$$
      \int g(x)\langle M^{2N} f(M^2/(2x)) z(x,0), C\rangle
                                             \frac{dx}{x}=0
$$
对所有正紧支光滑 $g$、Schwartz 窗 $f$ 成立。此式按新迹嵌入已在 $\operatorname{Dom}T$ 连续。以图核换成 $g_1(x)g_2(k)u$，取 $g_1,g_2$ 光滑紧支，在所需位置取一，$u\in\mathcal K_2$，得 $\langle M^{2N} f(M^2)u,C\rangle=0$。用 $\mathcal K_2$ 在 $\mathcal K_{3/2}$ 稠密放宽 $u$。余弦配对的 Fourier 支撑只在零，增长低于二次又为偶函数，故为常数，得 (3)。

**界限。** 权的存在依赖固定共同测试的尾模及图核。没有将 $w$ 取成任意指定正幂。局部复核了加强图核、取迹的临界阶及可数上盖的次序。共同磁生成网及其上游按候选输入使用。

[magnet]: ../../shell/stationary/source-border.md
[entry]: ../../shell/stationary/source-dini.md
[graph]: ../../../20261211-ising-c4-08-even-spectrum/ward/domain.md#紧局域向量的-q-域
[moving]: ../../../20261211-ising-c4-10-replica-coupling/orbit/moving.md
[tail]: ../../../20261211-ising-c4-10-replica-coupling/orbit/moving.md#另一槽的二次尾
[core]: ../../shell/ground/core.md
[rest]: ../../../20261211-scale-rigidity/sphere/rest.md
