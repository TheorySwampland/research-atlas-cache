# 对平均绝对磁化作完全单调定标

这里只取原格的一阶绝对矩，无需方差、独立副本、临界指数或振幅。记 $\mathcal P=C_c^\infty(\mathbb R^3)_+\setminus\{0\}$，
$$
 a_f(t)=\mathbb E\left|t^{-3}\sum_{i\in\mathbb Z^3}
                  f(i/t)\sigma_i\right|=A_{1/t}(f),\qquad t\ge1 .
$$
对 [C](../ATTEMPT.md) 采用[绝对矩判据 (1)–(2)](absolute.md)，并用[尺度比较](../../20261211-critical-magnetic-path/paper/scale.tex)的估计，保留后者的工作稿状态。目标是把单窗上正性较弱的跨尺度比较，转成两份各阶导数都有定号、还能还原场律的单位之间的比较。

## 单位与一个带号级数

每个 $f\in\mathcal P$ 定义
$$
 B_f(s)=\sum_{k=1}^\infty\frac{a_f(k)}{s+k},\qquad
 \theta_f(r)=\arctan\frac{\sum_{k\ge1}r\,a_f(k)/(k^2+r^2)}
                          {\sum_{k\ge1}k\,a_f(k)/(k^2+r^2)}
                 \in(0,\pi/2).                                    \tag{1}
$$
第一式是 Stieltjes 变换。$B_f(s)\asymp a_f(s)$ 在整个充分晚的区间成立。所有整数 $j\ge0$ 都有下式，其中比较用于充分大的 $s$，
$$
       (-1)^j\partial_s^j B_f(s)
          =j!\sum_{k\ge1}\frac{a_f(k)}{(s+k)^{1+j}}
           \asymp_{f,j} s^{-j}B_f(s) .                             \tag{2}
$$
在正实轴上导数严格交替，整数采样下每一阶前差分也严格交替。$B_f$ 对 $f$ 保序、正齐次、凸。对任意一枚固定的 $p\in\mathcal P$，有
$$
\boxed{
\begin{aligned}
  \mathrm C
    &\ \Longleftrightarrow\
       \forall f\in\mathcal P,\quad B_f(n)/B_p(n)\ \text{有极限}\\
    &\ \Longleftrightarrow\
       \forall f\in\mathcal P,\quad
           \sum_{n=1}^\infty\frac{\theta_f(n)-\theta_p(n)}n
               \ \text{收敛}.
\end{aligned}}                                                     \tag{3}
$$
只要求带号收敛。若 C 成立，尺度维数为 $\Delta$，则
$$
  \frac{B_f(s)}{a_f(s)}
            \longrightarrow\frac{\pi}{\sin(\pi\Delta)},\qquad
  \theta_f(s)\longrightarrow\frac\pi2\Delta .                     \tag{4}
$$
因此 $M_{1/s}/B_p(s)$ 依律和所有混合矩收敛到非零场，反向亦然。

还可把 C 升到纯幂条件。在 (3) 成立时，只需额外对一窗 $p$ 检验 $\sum_n(\theta_p(n)-\pi\Delta/2)/n$ 的带号收敛。等价地，当没有预选指数时，
$$
\boxed{
\begin{aligned}
 &\text{存在纯幂归一化下的非零全场极限，含全部混合矩}\\
 &\Longleftrightarrow\
   \forall f\in\mathcal P,\quad \exists\,c_f\in\mathbb R,\quad
          \sum_{n\ge1}\frac{\theta_f(n)-c_f}n\ \text{收敛}.
\end{aligned}}                                                     \tag{5}
$$
$c_f$ 自动相同。这里没有断言 $\Delta$ 严格大于 $1/2$ 或已得共形协变。

## 对两份原格正读数的比较

对任意 $1\le m\le M$，式 (3) 中从 $m$ 到 $M$ 的部分和由常数 $C_{f,p}$ 一致控制。因此只需其中一侧的正部或负部可和。特别地，令
$$
 T_n(f,p)=\sum_{1\le k<l}
      \frac{n(l-k)\,[a_f(k)a_p(l)-a_f(l)a_p(k)]}
           {(k^2+n^2)(l^2+n^2)}.                                  \tag{6}
$$
若对每个 $f$，$T_n(f,p)$ 最终非负或最终非正，则有 C。符号可以依赖 $f$。这两项均为原格绝对磁化的正权乘积和，未做方差校准。这里没有要求各对 $(k,l)$ 同号。只须检查
$$
          n/L(n)\le k<l\le n L(n),\qquad
          L(n)=\exp\big((\log\log(n+e^e))^2\big)
                                                                    \tag{7}
$$
内的截断版，结论照旧。更精确地，(3) 中两份 $\theta$ 对充分大的 $n$ 都可用该带内的有限和计算，早期可能没有正权格点时沿用全和。式 (6) 正是相应两份角的次序，由交叉相乘并将 $k,l$ 交换可见。

## 比较与反演

由 $\chi_r/\chi_t\lesssim(r/t)^{1+\eta}$、$\chi_t/\chi_r\lesssim(t/r)^2$ 和 $a_f(t)\asymp_f(t^{-3}\chi_t)^{1/2}$，有某个 $\beta<1$ 满足
$$
 c_f(t/r)^{1/2}
 \le\frac{a_f(r)}{a_f(t)}
 \le C_f(t/r)^\beta,\qquad t\ge r\gg_f1 .                         \tag{8}
$$
上盖在 $1\le r\le t$、$t$ 充分大时也成立，只需调常数。由 $k\in[s,2s]$ 的下盖及 (8) 的两个可积幂，得到 (2)。在 $r$ 大时，(1) 的两份实和各自与 $a_f(r)$ 可比。只取 $k$ 在 $[r/L,rL]$ 外的绝对贡献至多
$$
         C_f a_f(r)\,[L^{-(1-\beta)}+L^{-1/2}]
$$
并可取 $L=L(r)$。对数尺度可积的误差即给 (7)。

沿任意 $s_j\to\infty$，以 $a_p(s_j)$ 为场单位抽出一枚场律及矩切线 $X$。对 $t>0$ 记 $D_t f(x)=t^{-3}f(x/t)$，则
$$
  \frac{a_f(s_jt)}{a_p(s_j)}
          \longrightarrow F_f(t)=\mathbb E|X(D_t f)|
                                                                    \tag{9}
$$
局部一致。这来自光滑测试的连续伸缩、统一半范数界和一致可积性。Riemann 和及 (8) 给出
$$
 \frac{B_f(s_j z)}{a_p(s_j)}
          \longrightarrow U_f(z)=\int_0^\infty\frac{F_f(t)}{t+z}\,dt
                                                                    \tag{10}
$$
在 $\operatorname{Re}z\ge0,\ z\ne0$ 的紧集上一致。这里 $B_f(z)$ 取 (1) 的同一复级数。对正实 $z$，$U_f(z)>0$。不同窗的 $F_f,F_p$ 之比在全体 $t>0$ 上有固定正上下界，因在每个足够大的实际半径都有这种比较。

若 $B_f(n)/B_p(n)$ 收敛到 $b_f$，由 (2) 也有正实半径收敛。于是 $U_f(z)=b_fU_p(z)$ 对每个正实 $z$ 成立。将 $1/(t+z)$ 写成 $\int_0^\infty e^{-u(t+z)}du$，两次用 Laplace 变换唯一性得 $F_f=b_f F_p$。交换积分由 (8) 的绝对收敛保证，唯一性可在乘指数权变成有限测度后应用。取 $t=1$ 得 $\mathbb E|X(f)|=b_f$，与场列无关。[绝对矩判据](absolute.md)给出 C。

反向若 C 成立，$a_f(st)/a_f(s)\to t^{-\Delta}$，由换格距、乘法性及连续性得到，(8) 保证 $1/2\le\Delta\le\beta<1$。式 (10) 给
$$
             U_f(z)=F_f(1)\,\frac{\pi z^{-\Delta}}{\sin(\pi\Delta)} ,
                                                                    \tag{11}
$$
正轴由 Euler 积分求值，右半平面取连续主支。式 (4) 随即成立。

## 对数尺度上的积分恒等式

$B_f(z)$ 在第一象限不为零。事实上 $s=|z|$ 时，所有求和项都在宽不超过 $\pi/2$ 的扇形，故
$$
       2^{-1/2} B_f(s)\le |B_f(z)|\le \sqrt2 B_f(s).
$$
取主支 $\log B_f$。置
$$
      J_f(s)=\int_0^{\pi/2}\log|B_f(se^{i\alpha})|\,d\alpha.
$$
由 $\partial_{\log s}\operatorname{Re}\log B_f=
     \partial_\alpha\operatorname{Im}\log B_f$，
$$
       J_f(S)-J_f(R)=-\int_R^S\theta_f(r)\frac{dr}{r}.               \tag{12}
$$
$J_f-J_p$ 一致有界，由上面的扇形界及 $B_f\asymp B_p$。又 $|r\,\theta'_f(r)|\lesssim1$，直接对 (1) 的复级数求导并用同一扇形界即可。故把积分分到 $[n,n+1]$ 并换成左端点求和只差绝对可和的 $O(n^{-2})$，这就证明 (3) 中部分和的一致上盖。若 C 成立，(10)–(11) 给
$$
     J_f(s)=\frac\pi2\log a_f(s)
             +\frac\pi2\log\frac{\pi}{\sin(\pi\Delta)}+o(1).
                                                                    \tag{13}
$$
由绝对矩比的收敛得到所需带号收敛。

反之，若 (3) 的级数收敛，由 (12) 得到 $J_f(s)-J_p(s)\to d_f$。且 $\theta_f(s)-\theta_p(s)\to0$，因为该差关于 $\log s$ 一致 Lipschitz，若其绝对值有正下界的点无限远，就能在任意晚处找到固定长度、同号且绝对积分有正下界的对数区间，与积分 Cauchy 性矛盾。

在 (10) 的任意切线中，$U_f(iy)/U_p(iy)$ 因此对全部 $y>0$ 为正实数。商在右半平面解析，实轴对称，在虚轴除零外连续且实。扇形界和 $F_f\asymp F_p$ 保证商在整个右半平面有界。跨虚轴作 Schwarz 反射得到穿孔复平面上的有界全纯函数，原点可去，故商为常数。由 $J_f-J_p$ 的极限取值，常数必为 $\exp(2d_f/\pi)$，与切线无关。取 $z=1$，证 (3)。

最后若 (5) 的级数都收敛，(12) 给 $J_f(s)+c_f\log s$ 有有限极限。$J_f-J_p$ 有界迫使所有 $c_f$ 相同，再由 (3) 得到 C。此时 (4) 迫使 $c_f=\pi\Delta/2$，(13) 便给 $s^\Delta a_f(s)$ 收敛到有限正数。反向由 (13) 立即得到。

## 可检测的两种失配

上述证明把两种现象分开了。若所有 $\theta_f-\theta_p$ 都趋于零，即使尚不知级数是否收敛，对每枚切线仍可用 (10)、反射延拓及 Laplace 唯一性得到
$$
         F_f(t)=F_f(1)\,F_p(t),\qquad t>0 .
$$
所以 $F_p$ 连续且乘法，$F_p(t)=t^{-\Delta_X}$，指数允许依赖切线。每枚切线都有自己的场律伸缩协变，理由如下。$t^{\Delta_X}X(D_t\,\cdot)$ 与 $X$ 有相同绝对矩泛函。由[格点二点比较 (4)](majority.md#估计与取整)，互相远离的固定正窗协方差趋零，FKG 使任意固定个数的远移窗渐近独立。于是可按[绝对矩稿](absolute.md)的远窗证明恢复两者的完整场律。反向若每枚切线都有伸缩协变，由 (10)–(11) 得到全部角差趋零。

若此时 C 仍失败，则有一窗的带号级数有界而不收敛，其固定相对长度区间上的增量却都趋零。不排除漂移跨越无界的倍率。本文没有证明 (6) 在题定模型最终定号，也没有证明 (3) 的实际级数收敛。

## 只用滑动红外上界的二阶核

可去掉 (8) 中短距指数严格小于一的要求，同时保留对普通半径的完全单调性。用于尺度比较的仅是 $\chi$ 非减和[滑动上界](../../20261211-critical-magnetic-path/paper/scale.tex) $\chi_t/\chi_r\lesssim(t/r)^2$，无需 $q_r\asymp\chi_r/r^3$ 或 $\eta>0$。由同一固定倍数比较和 Wick 界，$a_f(t)\asymp_f(\chi_t/t^3)^{1/2}$。故 (8) 右端可取 $\beta=3/2$。改用
$$
 \widetilde B_f(s)=\sum_{k\ge1}\frac{k\,a_f(k)}{(k+s)^2},
 \qquad
 \widetilde\theta_f(r)=-\arg\widetilde B_f(ir)\in(0,\pi).          \tag{14}
$$
(2) 中的导数级数相应换成 $(j+1)!\sum_{k\ge1}k\,a_f(k)/(k+s)^{2+j}$，所有双边比较、(3)、(5)、(7) 直接保留。(4) 的比值常数改为 $\Gamma(2-\Delta)\Gamma(\Delta)$，角的极限仍是 $\pi\Delta/2$。式 (6) 改用
$$
 \sum_{k<l}
 \frac{2nkl(l-k)(kl+n^2)}
 {(k^2+n^2)^2(l^2+n^2)^2}
 \,[a_f(k)a_p(l)-a_f(l)a_p(k)].                                   \tag{15}
$$
它是 $\operatorname{Im}(\overline{\widetilde B_f(in)}\,\widetilde B_p(in))$，因两角之差严格在 $(-\pi,\pi)$ 中，仍与角差同号。

说明所需的改动。令 $z=s e^{i\alpha}$、$0\le\alpha\le\pi/2$。则
$$
 \operatorname{Re}\frac{e^{i\alpha}}{(k+z)^2}
    =\frac{(k^2+s^2)\cos\alpha+2ks}{|k+z|^4}>0 .
$$
保留 $s\le k\le2s$ 即得模下盖 $c_f a_f(s)$，对模求和得上盖。此时 (7) 带外两端相对误差都是 $O_f(L^{-1/2})$。极限变换换成
$$
       \widetilde U_f(z)
                   =\int_0^\infty\frac{t F_f(t)}{(t+z)^2}\,dt .
$$
前端与尾端的可积包络分别为 $C_z t^{-1/2}$ 和 $C_z t^{-3/2}$。用 $1/(t+z)^2=\int_0^\infty u e^{-u(t+z)}du$，正实轴上仍可两次作 Laplace 唯一性反演。沿正轴 $F_f(t)=F_f(1)t^{-\Delta}$ 时直接用 Beta 积分，$\Delta$ 允许等于一。其余复反射与 (12) 的论证保持不变。末节前的逐切线伸缩判据也保留，因为 $F_p(t)=t^{-\Delta_X}$ 且 $\Delta_X\ge1/2$，可直接用[稀疏平移副本](absolute.md#只用红外界得到稀疏副本)恢复律。
