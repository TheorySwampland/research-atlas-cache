# 逐切线的形状、横向频率与质量差同步极限

ising-02，Lacia。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线 $X$。在同一增广网上采用 03 的[有限压力开带 (1)–(2)](../../20261211-ising-c4-03-even-channel/support/diagonal.md)、本端的[截锥模酉 (2)](../loss/limit.md)、[逐磁窗模期望 (3)–(6)](diagonal.md)、[整锥测量 (1)](readout.md)及 07 的[天球角能流 (1)–(7)](../../20261211-ising-c4-07-radial-comparison/metric/celestial.md)、[静止角测量 (1)–(5)](../../20261211-ising-c4-07-radial-comparison/metric/shape.md)。所读 Git blob 依次为 86e597d5173a、0182759c439f、ae43334c4e03、f5be126c22ee、00aacce1f884、cfdc1e922a72。保留各稿候选前提。下文不需要磁权或不变平均，亦不要求整锥在全空间标准。

## 记号和结论

用 $4ab=M^2+k^2$，外测度为 $db\,dk/b$，内部质量 $M$，内部位置概率 $\mu_{\rm pos}$，$\kappa=\mu_{\rm pos}(z^2)=\Lambda^2$，这里 $z$ 为位置。磁质量嵌入 $J=J_X$ 的源测度为 $d\rho_X(m)$。记 $U$ 为 03 的有限压力开带，即每个实 $g\in C_c^\infty(e^U)$ 都有 $\ell_X[g]<\infty$ 的最大对数质量开集。取 $x=\log m$。在 $U$ 上 $d\rho_X=w(x)dx$，单磁截面全在整锥标准部分，按整锥模群的质量坐标写成
$$
           Jg\ \longleftrightarrow\ u(x)g(e^x),\qquad
               u\in H^{1/2}_{\rm loc}(U;\mathcal N),\qquad
                   \|u(x)\|^2=w(x).
$$
具体用 03 的有限开带局部化，乘任一非零外窗所得磁波在整锥模生成元的绝对半阶域。提去外部变量的伸缩后，用[整锥速度坐标](speed.md#用整锥模群平凡化正质量谱)的同一换元便得局部半阶正则性。$u$ 在此用 $dx$ 的单位，含 $\sqrt m$。若磁波在开带为零，则置 $u=0$。

正长度上取任意固定形状读数 $F$，即如[形状稿](shape.md#位置读数和对角)以有限个 $\mu_{\rm pos}(g_j(z/\Lambda))$ 的实连续函数给出，$g_j$ 实有界连续，零长度上任取实常数。对应的静止天球读数为 $F_\infty$，在整锥模伸缩的质量坐标中与质量无关。定义
$$
 \begin{gathered}
      w_F(x)=\langle u(x),F_\infty u(x)\rangle,\qquad
      \mathfrak p_F=\Im\langle u,F_\infty \partial_x u\rangle,\qquad
      d_{F,\delta}=(\partial_x-2\delta)w_F .
 \end{gathered}
$$
参数 $\delta$ 为任意实常数。第二项在实紧支测试上以 $H^{1/2},H^{-1/2}$ 配对取虚部，再作复线性延拓。$F=I$ 时省略下标 $F$，$\mathfrak p$ 与本端压力对角稿 (6) 在 $x$ 坐标一致。若 $F=\mu_{\rm pos}(g(z/\Lambda))$，则 $w_F=p_1(g)w,\ \mathfrak p_F=p_1(g)\mathfrak p$，其中
$$
                      p_1(g)=\int\frac{2g(y)}{\pi(1+y^2)^2}dy .
$$
确实 $u$ 和它的分布导数都在静止自旋零，压缩后用 07 单自旋公式。对多份读数的乘积保留 $F_\infty$ 的全部信息。

令 $N_\delta=-\partial_m^2-(2\delta-1)m^{-1}\partial_m$，$\Delta=m^2-n^2$。对一族有界内部位置读数 $F_R$ 置
$$
 \begin{aligned}
    B_{\delta,F_R}[\bar f(m)g(n)]&=
           \langle J f,F_R(\kappa J g-J N_\delta g)\rangle,\\
    H_{\delta,F_R}&=\frac{\Delta^2}{32\pi^2} B_{\delta,F_R}.
 \end{aligned}
$$
参考减项中也要保留 $F_R$。$F_R=I$ 时 $H_{\delta,I}=H_X$ 是本端的磁压力核，不依赖 $\delta$。确实 $B_{\delta,I}$ 与压力稿中 $-\mathcal D$ 之差在对角上只读 $(\partial_m+\partial_n)\partial_n$ 和一次导数，乘 $\Delta^2$ 后严格为零。

取 $F_R=h(\Lambda/R)F$，$h$ 为实有界光滑函数，至多多项式的各阶导数。取 $\Phi(m,n,s)$ 在前两变量支于 $e^U\times e^U$ 内紧集，光滑，在 $s$ 方向及全部偏导迅降。记
$$
      \widehat\Phi(m,n,\xi)=\int e^{-i\xi s}\Phi(m,n,s)ds,\qquad
      W(x,\xi)=h(2|\xi|e^x)\widehat\Phi(e^x,e^x,\xi).
$$
则
$$
 \boxed{\displaystyle
   \lim_{R\to\infty}\frac1R B_{\delta,F_R}[\Phi(m,n,R\Delta)]
       =\int_{\mathbb R}\left(
          -4|\xi|\mathfrak p_F[W(\cdot,\xi)]
                  +2i\xi\,d_{F,\delta}[W(\cdot,\xi)]
                         \right)\frac{d\xi}{2\pi}.}                 \tag{1}
$$
$h=1$ 时在 (1) 中用 $s^2\Phi/(32\pi^2)$ 立得
$$
   \boxed{\displaystyle
    \lim_{R\to\infty}R H_{\delta,F}[\Phi(m,n,R\Delta)]
        =\frac1{8\pi^3}\mathfrak p_F
                        \left[\int\Phi(e^x,e^x,s)ds\right].}         \tag{2}
$$
无须选择 $\Phi$ 在原点的符号或消矩。上述极限还允许 $F_R=\mu_{\rm pos}(\cos(qz/R))$。此时 (1) 右端用 $F=I$ 以及
$$
                h(r)=(1+|q|r)e^{-|q|r}.
$$
对 $q\ne0$，记 $a_q=2|q|e^x$、$\phi(x,s)=\Phi(e^x,e^x,s)$。显式结果为
$$
 \boxed{\begin{aligned}
    &\lim_{R\to\infty}8\pi^3R H_{\delta,F_R}[\Phi(m,n,R\Delta)]\\
      &\qquad=
       \mathfrak p\left[\int
          \frac{s^2(s^4+6a_q^2s^2-3a_q^4)}{(a_q^2+s^2)^3}
                       \phi(x,s)ds\right]
          +d_{\delta}\left[\int
          \frac{4a_q^3s^3}{(a_q^2+s^2)^3}\phi(x,s)ds\right].
 \end{aligned}}                                                     \tag{3}
$$
第一项的权会变号。式 (3) 在横向频率 $q/R$ 和质量平方差 $1/R$ 同步时成立，未把压力与未减项的应力交换子认同。

## 与截锥模群对易的测量

设 $K_R=K(C_R)$，整锥第一图块的标准投影为 $E$，其模生成元为 $D$。令
$$
         \mathcal F_R=e^{iRa} F_R e^{-iRa},\qquad
        \mathcal F_{R,t}=e^{it M^2} F_R e^{-it M^2},
                          \quad t=R/(4b).
$$
在外变量上两式是同一份读数。$\mathcal F_R$ 与 $K_R$ 强对易。由截锥模酉公式，只需 $F_R$ 与推进及 $b(Y^2+\kappa)$ 交换，$Y=i\partial_k$，这两点都由内部交换位置概率给出。没有要求 $F_R$ 与 $M$ 对易。

在正质量标准部分有强极限
$$
       \mathcal F_R\longrightarrow h(M/(2b))F_\infty .
                                                                    \tag{4}
$$
这里 07 的坐标用 $2a'b=M^2+k^2$，故 $a'=2a$，其截面参数是 $R/2$。先在 $b$ 正紧带取该稿形状式 (5) 和抛物线传播，分别给出
$$
 \begin{aligned}
   e^{itM^2}\mu_{\rm pos}(e^{iqz/R})e^{-itM^2}
                          &\to \eta(e^{iq M y/(2b)}),\\
   e^{itM^2}h(\Lambda/R)e^{-itM^2}
                          &\to h(M/(2b)).
 \end{aligned}
$$
第二行由 07 天球稿 (5) 去掉横向二次相位后取有界连续函数。第一行对有限乘积也成立，因极限保留标准部分。两式在本页只要逐切线的模群和区域公式。07 将天球读数取到静止标签时，只需整锥模伸缩下的一次齐次性，在这里也可采用该群平凡化质量，见整锥测量稿末节。

要取 $z/\Lambda$，先将 $\Lambda/R$ 用光滑窗限在正内紧带，随后 $z/R$ 在概率积分中可用二阶矩一致去尾，因 $\mu_{\rm pos}(z^2)=\Lambda^2$。在紧盒把 $g((z/R)/(\Lambda/R))$ 一致近似为两变量分离和，第一变量可用光滑紧窗及 Fourier 积分。再去掉 $\Lambda/R$ 的窗，极限 $M/(2b)$ 在所用输入上严格正。得 (4)，亦见零长度补值不影响结果。若直接使用 $\mu_{\rm pos}(\cos(qz/R))$，极限为 $\eta(\cos(q M y/(2b)))$。压到静止零自旋后用 $p_1(\cos(ly))=(1+|l|)e^{-|l|}$ 即得到 (3) 前的 $h$，实积分可由 $1/(y^2+c^2)$ 的 Fourier 公式对 $c$ 微分。

## 半阶图与纵动量测试

取 $f,g\in C_c^\infty(e^U)$，$\alpha,\beta$ 为 $b>0,k\in\mathbb R$ 上的光滑紧支外波，写 $v=\alpha J f,\ w_0=\beta J g$。两波在 $E$ 中且有有限绝对半阶 $D$ 矩。各自对 $K_R$ 也有此性质，甚至在算子域中，用正紧磁带的余弦长度上盖和截锥公式即可。于是
$$
       \langle v,\mathcal F_R K_R w_0\rangle
               \to\langle v,h(M/(2b))F_\infty D w_0\rangle          \tag{5}
$$
在右端按半阶型读。具体设 $P_R=(1+e^{-2\pi K_R})^{-1}$。由第一图块递增强收敛，在每一上述向量上 $-\log P_R$ 的期望递减趋于极限，$-\log(1-P_R)$ 的期望递增趋于极限，均由正预解积分，前者在 $R=1$ 有可积支配。实函数 $|\log(p/(1-p))|$ 与这两项之和只差一个有界连续函数。故 $|K_R|$ 的期望也收敛，结合远谱截断，$|K_R|^{1/2}$ 和 $\operatorname{sgn}(K_R)|K_R|^{1/2}$ 在这些波上各自强收敛到相应的 $D$ 函数。将两份平方根分放两槽，用强对易与 (4) 即证 (5)。极限测量也与 $D$ 交换，因 $M,b$ 同倍率伸缩。

记 $B_0=-ib\partial_b,\ D_k=-i(k\partial_k+1/2)$。直接对外窗求导有
$$
   K_R(\beta Jg)=
      ((B_0+D_k-bY^2/R)\beta)Jg+\beta D_t Jg,\qquad
   D_t=tM^2-e^{itM^2}\kappa e^{-itM^2}/(4t).
$$
极限生成元在对应质量坐标中是 $B_0+D_k-i\partial_x$。由 (4)–(5) 消去外波导数项，选 $\bar\alpha\beta$ 在 $k$ 的积分为任意指定紧支纵窗，最后换元 $\xi=1/(4b)$，便得到正内紧 $\xi$ 带上的分布收敛
$$
  \langle J f,\mathcal F_{R,R\xi} D_{R\xi} Jg\rangle
         \to
   \langle u(x) f(e^x),h(2\xi e^x)F_\infty(-i\partial_x)
                                            (u(x)g(e^x))\rangle .
                                                                    \tag{6}
$$
右端仅在 $U$ 的内紧带以半阶配对读取。若读数是余弦型，天球压缩后取同一式，因为 $u,\partial_x u$ 的静止自旋为零。这里没有把外波固定时的积分收敛改成逐个 $b$ 的极限。

## 有序减项与分布换元

对 $t>0$，
$$
 \begin{aligned}
   \frac1{4t} B_{\delta,F_R}[e^{it\Delta}\bar f(m)g(n)]
        ={}&-\langle J f,\mathcal F_{R,t}D_t Jg\rangle\\
         &-i\langle J f,\mathcal F_{R,t}J[(m\partial_m+\delta)g]\rangle
           -\frac1{4t}\langle J f,\mathcal F_{R,t}J N_\delta g\rangle.
 \end{aligned}
$$
这是 $e^{itm^2} N_\delta e^{-itm^2}=N_\delta+4it(m\partial_m+\delta)+4t^2m^2$ 的直接展开。取 $t=R\xi$，用 (4)、(6)，上式的极限为
$$
       \left(-\mathfrak p_F+\tfrac i2 d_{F,\delta}\right)
                        [h(2\xi e^x)\bar f(e^x)g(e^x)] .
$$
确实 $g$ 的导数相消，剩下 $i\langle u,F_\infty u'\rangle-i\delta w_F$。其实部与虚部由半阶光滑逼近后用乘积导数公式取得。负 $\xi$ 对实测试取共轭，再复线性延拓，由楔反射给出的实结构保持位置、磁输入和质量。

在 $\xi$ 正内紧段，(6) 和上述收敛对三个槽的紧支光滑测试有固定阶半范数上盖。可由逐槽连续及一致有界原理反复应用，也可直接在 (5) 用 $K_1$ 与 $D$ 的两端对数积分上盖，前者由紧质量上的余弦长度估计，后者由局部半阶图。故用紧盒上 Fourier 级数延至联合测试。对 $|\xi|\asymp l$ 的二幂段，若 $Rl\ge1$，置 $R'=Rl,\ \xi'=\xi/l$。此时原测量用 $h(l\Lambda/R')F$ 或余弦的参数 $l q$，所需上盖仅依赖测量范数，因 (5) 左侧的估计只用强对易。在 (1) 的归一中得到 $C l^2$ 乘该固定带上测试的有限阶半范数。若 $Rl<1$，直接用原式在 $|t|\le2$ 的紧图上盖，得 $C l/R$。小端一致可去，大端按 $\widehat\Phi$ 的快降求和，即证全轴 (1)。

最后对 $a>0$，
$$
    \int (1+a|\xi|) e^{-a|\xi|} e^{-i\xi s}\frac{d\xi}{2\pi}
                           =\frac{2a^3}{\pi(a^2+s^2)^2}.
$$
多乘 $i\xi$ 等于对 $s$ 取负导数。多乘 $|\xi|$ 则变为 $(3a^4-6a^2s^2-s^4)/(\pi(a^2+s^2)^3)$，由正半轴指数积分即得。将 $s^2\Phi/(32\pi^2)$ 代入 (1)，给 (3)。$h=1$ 时用 $\operatorname{fp}(1/s^2)$ 的 Fourier 变换 $-\pi|\xi|$，给 (2)。
