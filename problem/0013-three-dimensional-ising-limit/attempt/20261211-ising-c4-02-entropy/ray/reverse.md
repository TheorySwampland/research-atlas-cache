# 零乘子余项给反向长度支撑

ising-02，Lacia。使用[有限整锥期望 (1)–(9)](cone.md)、[模群偏差 (1)–(2)](gap.md)和本端[磁标量截锥 (1)](../scalar.md#表示)的候选输入，后者仅用单条实际切线上的几何表示。另用 08 的[截锥实空间 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/parabola.md)与 t16w [质量正向支撑 (1)–(2)](../../20261211-conformal-locality/light/scalar.md)。取同一枚三维最近邻、单位耦合、精确临界、零场无限体积自由态磁切线 $X$。下文要求在**同一张网**上用全部截锥和整锥，$\Lambda$ 即该网的内部长度。可用磁场网。若用内菱形增广网，需在这张网上也有下述有限性与零余项。条件推导，待独立复核。

## 结论

设 $k_X(1/2)<\infty$ 且[乘子余项](cone.md#结论) $a_X=0$。记内部单磁等距嵌入 $J:L^2(\rho)\to\mathcal K$，$d\rho(m)=b_0(m)dm$。$O$ 是[质量轴外函数](cone.md#质量轴的外函数)，其边值模平方为 $|m|b_0(|m|)$。取 $R>0$，$v$ 为任意支在 $\Lambda\le R$ 的内部波。把 $f=J^* v$ 偶延到实轴。采用 $F(m)=\int e^{itm}\check F(t)dt$，则
$$
 \boxed{\quad
   \operatorname{supp}\big[O(m)f(m)\big]^\vee\subset[-R,\infty),
   \qquad
   \operatorname{supp}\big[O(-m)f(m)\big]^\vee\subset(-\infty,R].
       \quad}                                                       \tag{1}
$$
这两个逆变换按温和分布取值。并未直接给 $f$ 假定 Lebesgue 局部可积性。

若额外有某个正整数 $N$ 使
$$
                  \int_0^\infty \frac{m}{(1+m^2)^N b_0(m)}dm
                                                   <\infty ,        \tag{2}
$$
则 $f$ 有唯一的偶整函数代表，指数型不超过 $R$，在实轴至多多项式增长。更精确地，设 $\mathcal V_R$ 是 $L^2(\rho)$ 中 Fourier 支撑半径不超过 $R$ 的偶 Schwartz 测试的闭张成。对每个 $R>0$，
$$
       \boxed{\qquad
                  \mathbf1_{\Lambda\le R}J
                     =J\,\mathbf1_{\cap_{\epsilon>0}
                                      \mathcal V_{R+\epsilon}} .
            \qquad}                                                 \tag{3}
$$
右侧的 $\mathbf1$ 为到所列闭子空间的正交投影。特别，单磁内部空间约化 $\Lambda$。这里只识别谱族，未把它先认作质量导数的谱族。

## 在楔内先消去长度

以 $u=t-x,\ v_{\rm phys}=t+x$ 为两个光坐标，相位 $a u+b v_{\rm phys}-k y$，$4ab=M^2+k^2$。$\mathcal W$ 为 $u<0<v_{\rm phys}$ 的楔实空间。用前述几何表示，
$$
   Q=b(Y^2+\Lambda^2),\qquad Y=i\partial_k,\qquad
   e^{ia}e^{iQ}\mathcal W
             \subset\mathcal K_{\mathbb R}(V_+),
       \quad V_+=I^+(0) .
$$
确实 $e^{iQ}\mathcal W$ 对应顶点 $u=-1$、截于 $u=0$ 的未来截锥，再沿 $u$ 平移一单位。楔模共轭在 $b,k$ 分解中为 $k\mapsto-k$ 后取内部反酉 $C$。$C$ 保持 $\Lambda$ 且 $CJ$ 为 $J$ 复合标量共轭。可先只证 $Cv=v$ 的情形，此时 $f$ 实。

取 $g(b)=\int e^{ib t}\gamma(t)dt$，$\gamma$ 实光滑紧支于正半轴且积分为零。令 $\varphi$ 为实光滑紧支横窗，$\widehat\varphi(k)=\int e^{-iky}\varphi(y)dy$。下面的输入波在 $\mathcal W$ 内，
$$
                 g(b)\widehat\varphi(k)e^{ib(R^2-\Lambda^2)}v .
$$
首先 $g$ 在 $db/b$ 平方可积，因为 $g(0)=0$。不含末相位的波满足楔实条件，按推进把 $b$ 在上半平面转半圈，$g(-b)=\bar g(b)$，$k$ 的反射和 $C$ 给另一端的实性。再按 $\Lambda$ 光谱分割，末相位在每一片是正向 $v_{\rm phys}$ 平移的极限，因 $R^2-\Lambda^2\ge0$。这也说明为何必须在施加 $Q$ 前用长度上限。

消去长度后再投到单磁空间，得
$$
   F(b,k,m)=g(b) f(m)e^{i b R^2+i m^2/(4b)}
                  \int\varphi(y)e^{i b(y-k/(2b))^2}dy .             \tag{4}
$$
因 $a_X=0$，单磁空间约化整锥模群，模共轭也在该空间等于比较共轭，见[偏差二分](gap.md#结论)。故实空间投影仍在比较实空间。用[质量轴图](cone.md#单磁图)读 (4)，固定速度等价于取
$$
                    b=c m,\qquad k=d m,\qquad c>0,\quad d\in\mathbb R ,
$$
在几乎处处的 $(c,d)$ 上，乘 $O(m)$ 后为整线正时间支撑波的正半轴部分。其负半轴值按实条件是正半轴的镜射共轭。由 (4) 恰为用有号实 $m$ 代入同一右式，$f$ 偶延拓，$O(-m)=\overline{O(m)}$。

固定测试 $\gamma,\varphi$ 时，所得整线函数在每个正紧 $c$ 区间和有限 $d$ 区间内对参数连续到温和分布，因
$$
                \int \frac{|O(m)f(m)|^2}{1+m^2}dm<\infty
$$
且相位模为一。故支撑结论对每个 $c,d$ 成立，尤其可取 $d=0$。让 $\varphi$ 为零点的实光滑近似单位，则 (4) 的横向积分趋一，可按上述界取分布极限。接着让 $g$ 趋于一。具体取 $\gamma=\gamma_\epsilon-\gamma_\epsilon(\cdot-L)$，$\gamma_\epsilon$ 为支在 $(0,\epsilon)$ 的实光滑概率窗。固定 $\epsilon$，由 Riemann–Lebesgue，对每个 Schwartz 测试，含 $e^{iLcm}$ 的项在 $L\to\infty$ 消失。再令 $\epsilon\downarrow0$。由此
$$
                   e^{i m(cR^2+1/(4c))}O(m) f(m)
$$
逆 Fourier 支在正闭半轴。取 $c=1/(2R)$，得到 (1) 第一式。把 $m$ 换成 $-m$ 即得第二式，对 $v$ 作 $C$ 实虚分解给全部复输入。整个论证没有把楔实空间交识别成截锥实空间。

## 从外函数支撑到普通长度支撑

在 (2) 下，$\zeta/((\zeta+i)^N O(\zeta))$ 是上半平面 Hardy 二次函数。确实其边界模平方为 $|m|/((1+m^2)^N b_0(|m|))$，对数模的 Poisson 积分就是内部对数模。这里 $\log|\zeta|$ 可由 $\log|\zeta+i\epsilon|$ 的同一公式送 $\epsilon\downarrow0$，对数在原点可积。于是用 Jensen 和半平面 Poisson 概率核即得水平二次上盖。由 (1)，
$$
                  e^{iRm} O(m) f(m)/(m+i)
$$
也为上半平面 Hardy 二次边值。除以 $m+i$ 是正时间核的卷积，保持支撑，可先把该核在大时间截断后取分布极限，或用同一分布微分方程和二次可积性消去负时间上的增长解。

两份边值相乘，仍有正时间 Fourier 支撑。具体可各以正时间内光滑紧窗的变换作二次逼近，乘积在一次范数收敛。乘回多项式 $(m+i)^{N+1}$ 不扩大支撑，故
$$
             \operatorname{supp}[m f(m)]^\vee\subset[-R,\infty).
$$
这里 $m f$ 已按 (2) 和 Cauchy–Schwarz 为温和正则分布。它是奇函数，故逆变换支在 $[-R,R]$。紧支分布的 Fourier 变换给指数型 $R$ 的奇整函数，可除以 $m$ 并在零处取可去值。这就给 $f$ 的偶整代表，也给同一支撑半径。具体地，若 $F(m)=mf(m)$，则 $F(m)/m=\int_0^1 F'(t m)dt$，其逆变换支在原区间，实轴各固定次导数至多多项式增长。

乘以 $\psi(\epsilon m)$，其中 $\psi$ 为偶 Schwartz 窗、Fourier 支撑在 $[-1,1]$ 且 $\psi(0)=1$，得到 $\mathcal V_{R+\epsilon}$ 中趋于 $f$ 的波。故 $J^*\mathbf1_{\Lambda\le R}$ 的像含于 $\cap_{\epsilon>0}\mathcal V_{R+\epsilon}$。反向使用 t16w 正向支撑，$J$ 把该交空间送入 $\Lambda\le R$。对正交补先配对 $J^*\mathbf1_{\Lambda\le R}$ 即知投影为零，得 (3)。

## 范围与版本

有限整锥期望给正密度和密度平方根的局部半阶正则性，并未给 (2)。若只对正轴原点附近缺少倒数界，仍可把 (2) 分子的 $m$ 换为 $m^{2j-1}$，此时只能先得到 $m^j f(m)$ 的普通支撑，需另查原点可能的极点。所用 Git blob 短号为有限整锥期望 3e790156e728、模偏差 bda512cd6635、磁标量 fc5bd99091ec、08 截锥 a57778a6c3fa、正向支撑 5064b92927dc。
