# 一个同心窄窗能否翻转多数

在[原格模型](../../../problem.md)的每个样本上，只看一次加权多数是否被一枚**同心、总质量趋零**的正高斯窗翻转。两窗均在原点。以下判据无需读出磁化大小，所用格点输入为[镜面序与滑动红外](curvature-mirror.md#镜面比较)、[Wick 和 FKG](absolute.md#格点输入与紧性)。

## 读数与结论

令 $p(x)=(4\pi)^{-3/2}e^{-|x|^2/4}$，宽窗 $f$ 取任意有限正有理混合
$$
 f(x)=\sum_j c_j e^{-a_j\cdot x^2},
 \qquad c_j\in\mathbb Q_{>0},\quad a_j\in([1,2]\cap\mathbb Q)^3 ,
$$
此外允许 $f=p$。取 $\ell=1,2,\ldots$，$\delta=2^{-\ell}$。在同一无限格上取 $U=M_{1/R}(f)$、$V=M_{1/(\delta R)}(p)$，只记录
$$
 P_R(f,\ell,c)=\Pr\{\operatorname{sgn}U\ne\operatorname{sgn}(U+cV)\}.
                                                                    \tag{1}
$$
取 $c$ 的等对数网
$$
 \mathcal C_\ell=\{2^{-j/\ell}:\lceil\ell^2/4\rceil\le j\le2\ell^2\}.
$$
故 $\delta^2\le c\le\delta^{1/4}$。固定 $\ell$ 先让 $R\to\infty$，两次投票皆可用原格自旋和，第一张权为 $f(x/R)$，第二张只加 $c\delta^{-3}p(x/(\delta R))$。这是缩小总质量而保持一个很高的中心峰。零点在每次固定格距的概率为零，见[反链论证](curvature-gaussian.md#强凸性的证明)。

记 $\operatorname{osc}_R$ 为当 $R\to\infty$ 时的上极限减下极限，
$$
 d_\ell(f)=\max_{g\in\{f,p\}}\max_{c\in\mathcal C_\ell}
               \operatorname{osc}_R P_R(g,\ell,c).
$$
则
$$
 \boxed{\qquad \mathrm C\quad\Longleftrightarrow\quad
        \forall f,\quad \liminf_{\ell\to\infty}d_\ell(f)=0.\qquad}   \tag{2}
$$
C 成立时每项振幅为零。如果 C 失败，则有一枚固定宽窗 $f$、两条固定格距列和 $\kappa>0$，使每个充分大的 $\ell$ 都存在 $g\in\{f,p\}$，在**至少 $\kappa\ell$ 个连续网点**上，沿两列所得极限概率之差同号且绝对值至少 $\kappa$。两条列不随 $\ell$ 改换。未用任何候选的连续场密度公式。

## 真格的解耦误差

只为证明方便，置 $a=E|U|,d=E|V|$，$X=U/a, Z=V/d$。当 $\delta R\ge2$，
$$
 c_f\delta^{3/2}\le a/d\le C_f\delta^{1/2},
 \qquad 0\le E[XZ]\le C_f\delta^{1/2}.                             \tag{3}
$$
见[高斯混合的同心估计](curvature-gaussian.md#高斯混合绝对矩的完备性)。$P_R$ 是关于 $c$ 非减的函数，其增量测量异号事件中的幅度比。具体地，对 $t\in\mathbb R$，
$$
 2\int_0^\infty c^{it}\,dP_R(f,\ell,c)
 =2E\big[1_{UV<0}(|U|/|V|)^{it}\big].
$$
由 (3) 与[高斯小值上盖](curvature-small.md)，在任意固定有界 $t$ 区间上一致有
$$
 \left|2\int_0^\infty c^{it}\,dP_R(f,\ell,c)
       -E|U|^{it}\ E|V|^{-it}\right|
 \le C_f\big[(1+\ell)^{-1}+(\delta R)^{-3/2}\big].               \tag{4}
$$
确实，取 $\eta=\delta^{1/8}$，将 $1_{\{\pm x>0\}}|x|^{it}$ 在 $|x|<\eta$ 处线性接至零。模至多一，Lipschitz 常数至多 $C(1+|t|)/\eta$。对 $X,Z$ 的这两类函数用[定量 FKG](absolute.md#由-fkg-得到独立性)，解耦误差 $O(\delta^{1/4})$。去截断的误差由小值界给出。独立后，两次符号相反的概率恰为一半，并且与各自幅度独立。两份量纲因子 $(a/d)^{it}$ 的模为一。

## 向切线传递

取同一固定球窗绝对矩为一的任意两条场切线 $T,S$。对每个固定 $\ell,c$ 以及每个允许的 $f$，(1) 在相应两列上都收敛到用 $T,S$ 直接计算的概率 $P_T,P_S$。这是因为 $U$ 和 $U+cV$ 都对应正高斯混合，[平移解析性](curvature-gaussian.md#由-c-返回梯度)排除零点原子。特别 C 立即给出所需的必要性。

为说明反向，设沿一列 $\ell\to\infty$ 对选定 $f$ 有 $d_\ell(f)\to0$。用 $D_\delta p(x)=\delta^{-3}p(x/\delta)$，记
$$
 W_T=T(D_\delta p),\quad d_T=E|W_T|,\qquad
 W_S=S(D_\delta p),\quad d_S=E|W_S|.
$$
由 (3)，$d_T,d_S$ 各在 $[c\delta^{-1/2},C\delta^{-3/2}]$ 中。再取子列使 $d_S/d_T\to\rho\in[0,\infty]$ 及 $W_T/d_T,W_S/d_S$ 分别收敛到 $Z_T,Z_S$。这些变量有绝对矩一，且无任何原子，后者由[小值估计 (1)](curvature-small.md)对窄窗自身宽度 $\delta R$ 使用，先送 $R\to\infty$ 得到同一上盖，再让 $\ell\to\infty$。对 $g=f,p$，在 $T$ 侧有
$$
 (T(g),W_T/d_T)\Longrightarrow (T(g),Z_T)\quad\text{且极限两项独立}.
$$
这是 (3) 的小协方差与 FKG 特征函数估计。$S$ 同理。因此对 $c_\ell d_T\to u\in[0,\infty]$，
$$
 P_T(g,\ell,c_\ell)\longrightarrow
 F_{T,g}(u)=\tfrac12\Pr\{|T(g)|/|Z_T|<u\},                         \tag{5}
$$
其中端点取 $0,1/2$。对 $0<u<\infty$，极限两项独立，翻号对称且无原子，故 (5) 关于 $u$ 连续。零端及无穷端分别按 $T(g)$ 及 $Z_T$ 无零原子直接得到。

因网点的对数间距趋零，且最小、最大 $c d_T$ 分别趋零、无穷，任一固定 $u\in(0,\infty)$ 都可在网点上逼近。比较两侧的 $g=p$ 即知 $\rho$ 不可能为零或无穷，否则会把整个非恒定函数 $F_{T,p}$ 压成常数。所以 $0<\rho<\infty$，并且
$$
 F_{T,g}(u)=F_{S,g}(\rho u)\quad(g=f,p,\ u>0).                    \tag{6}
$$
等价地，两份正随机比 $|T(g)|/|Z_T|$ 与 $|S(g)|/(\rho |Z_S|)$ 同律。

## 除去未知的窄窗

对 (6) 中的随机比取对数并作特征函数。两个窄窗因子在零附近不为零，对 $g=f,p$ 分别相除，得到
$$
 E|T(f)|^{it} E|S(p)|^{it}
   =E|S(f)|^{it} E|T(p)|^{it} \qquad(|t|<t_0).                     \tag{7}
$$
这一步不假定窄窗有任何负阶矩。两边对复 $t$ 在下半平面全纯，因为有任意正阶矩。在实轴连续，因为没有零原子且可用正阶矩支配。作差后函数在一段实区间上恒零，由 Schwarz 反射和恒等定理，下半平面上恒零。代入 $t=-2ki$，得到每一正偶阶矩之比与宽窗无关。

若对所有 $f$ 都有 (2) 右侧，虽可为各个 $f$ 另取 $\ell$ 子列，(7) 延拓后只涉及原有的 $T,S$。高斯混合参数的稠密性、极化、逐轴高斯参数延拓及[远距镜像](curvature-mirror.md#用远距镜像去掉未知因子)便得两场同律，详见[高斯混合完备性](curvature-gaussian.md#高斯混合绝对矩的完备性)。

若 C 失败，可固定两条不同的上述切线和一张有理表 $f$，使 (7) 的某一正偶阶矩等式不成立，故不可能满足 (6)。若文首所述连续网点结论不成立，取 $\kappa_j\downarrow0$ 和任意晚的反例 $\ell_j\to\infty$，仍可取出 (5) 的共同极限。若 $\rho=0$ 或 $\infty$，$g=p$ 的极限差在某个固定的正 $u$ 区间上以正余量定号。若 $0<\rho<\infty$，因 (6) 失败，至少一枚 $g$ 有同样的区间。取其内部紧区间，利用 (5) 对每个逼近的 $u$ 序列成立，差的同号余量可在该段上一致保留。该段含至少正常数倍 $\ell_j$ 个连续网点，矛盾。

## 剩余问题

(4) 已控制从相对窄窗到独立标尺的误差。还需要在同一相对宽度、同一票重下比较两次共同放大的翻转概率。这是 (2) 没有解决的跨格距问题。
