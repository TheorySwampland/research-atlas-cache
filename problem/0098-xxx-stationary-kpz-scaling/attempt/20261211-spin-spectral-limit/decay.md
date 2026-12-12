# 由 Galilei 关系得到两点极限的密度

端名 `atlas-98`，Lacia，2026-12-11。新纸面推导，待独立复核。使用 [涨落流](flow.md) 和 [旋转不变量的 Galilei 关系](boost.md)。后者只控制旋转不变量。为得到向量两点函数，本文在两个时刻各加一组低空间频率的向量，用一端的对偶基矩阵消去它们。该消元不需要低频场与高频场在不同时刻独立。

## 结论

沿用 [方差极限](variance.md) 式 (1)–(3) 的 $\mathcal F$、时间频率律 $\mathcal L_*$ 和 $D_*$。对每个 $\epsilon>0$ 存在 $C_\epsilon<\infty$ 使
\[
 \boxed{\displaystyle
 |\mathcal F(k)|\le C_\epsilon(1+|k|)^{-2+\epsilon}.}
 \tag{1}
\]
故频率律 $\mathcal L_*$ 有有界连续密度，且原题的 $a=1$ 空间极限有一个实偶的有界连续密度
\[
 f_*(x)=\frac1{2\pi}\int e^{ikx}\mathcal F(k)\,dk .
\]
还满足
\[
 \boxed{\begin{aligned}
 &f_*\in C^{0,\beta}(\mathbb R)\quad (0<\beta<1),\qquad
   \int (1+|x|)^\gamma |f_*(x)|\,dx<\infty\quad (0\le\gamma<1/4),\\
 &\int f_*(x)dx=1,\qquad f_*(0)>0 .
 \end{aligned}}
 \tag{2}
\]
这里不主张 $f_*$ 处处非负。尤其不能由 (2) 直接交换二阶矩极限。$D_*$ 的存在和正性来自此前的独立证明。

## 标量化

固定 $k>1$，取 $R\ge1$。选实 $\psi\in C_c^\infty(1,2)$，$\|\psi\|_2=1$，以及 $m$ 个实正交归一 $\rho_j\in C_c^\infty(3,4)$。$m$ 在下文依所需的有限求导阶数选得充分大。置
\[
 f(r)=R^{-1}\psi(r/R^2)e^{-ikr},\qquad
 g_j(r)=R^{-1}\rho_j(r/R^2),\qquad
 A=W(f),\qquad M=(W(g_1),\ldots,W(g_m)).
\]
$A$ 是三维复列，$M$ 为 $3\times m$ 实矩阵，各元素独立标准正态。引入
\[
 L=(MM^{\mathsf T})^{-1}M,\qquad
 F_j=(L^{\mathsf T}A)_j,\qquad G_j=(M^{\mathsf T}A)_j .
\]
$MM^{\mathsf T}$ 几乎处处可逆，$F_j,G_j$ 属于 [旋转不变量空间](boost.md) $\mathscr L$。用 $'$ 表示作用 $\mathcal T_1$ 后的变量，内积为 $\langle X,Y\rangle=\mathbb E\bar X Y$。由于 $LM^{\mathsf T}=I$，
\[
 \begin{aligned}
 \sum_j\langle F_j,\mathcal T_1 G_j\rangle
 &=\mathbb E[A^\dagger L(M')^{\mathsf T} A']\\
 &=\mathbb E[A^\dagger A']+
    \mathbb E[A^\dagger L(M'-M)^{\mathsf T} A'] .
 \end{aligned}
 \tag{3}
\]
由 [涨落流](flow.md) 式 (9) 和 $\|g_j'\|_2=R^{-2}\|\rho_j'\|_2$（此处 $g_j'$ 表示空间导数），
$\|M'-M\|_{L^2}\le C_m R^{-2}$。各时刻 $A$ 的任意固定阶矩一致有界。$L$ 有所需的有限高阶矩，见下一段。于是最后的误差绝对值至多 $C_m R^{-2}$，使用 Cauchy–Schwarz 和 Hölder 即可，无任何跨时独立要求。

以下采用矩阵 Frobenius 范数。给定任意有限 $q$，当 $m$ 充分大时 $\mathbb E\|(MM^{\mathsf T})^{-1}\|^q<\infty$。事实上 $\det(MM^{\mathsf T})$ 是三行逐次投影到先前各行正交补后的长度平方的乘积。三因子相互独立，服从自由度 $m,m-1,m-2$ 的卡方分布，因各新行在给定前面各行时仍为标准正态。这给出任意预定有限阶的行列式负矩，只须把 $m$ 取大。伴随矩阵的多项式矩配合 Hölder 即得所需逆矩阵界。

## 静态谱的集中

以 $K,P$ 记 [旋转不变量](boost.md) 式 (7) 的两个生成元。对任意给定整数 $n\ge1$，取 $m=m(n)$ 充分大，$H$ 为各 $F_j,G_j$ 中的任一个，均有
\[
 \boxed{\displaystyle
 \|H\|_2\le C_n,\qquad
 \|K^n H\|_2\le C_n R^n,\qquad
 \|(P-k)H\|_2\le C_n R^{-2}.}
 \tag{4}
\]
常数允许依赖已固定的光滑函数。接下来说明求导与定义域。

由 [布朗规范](boost.md) 式 (2)，$B_u H$ 可用同一个旋转积分作用于 $A,M$ 后代入原公式。在 $s=R^2 v$ 作布朗缩放，参数变为 $Ru$，被积函数的包络和支撑固定。振荡项 $e^{-ik R^2 v}$ 不随 $u$ 变化且模为一。故 $A(u)=W_u(f)$ 和 $M(u)=(W_u(g_j))$ 对 $u$ 作 $l$ 阶导数，在 $|u|\le1/R$ 及任意固定 $2\le q<\infty$ 下满足
\[
 \|\partial_u^l A(u)\|_q+\|\partial_u^l M(u)\|_q
       \le C_{l,q,m} R^l .
 \tag{5}
\]
一个直接的验证是在缩放后对参数 $Ru$ 取稍大的复盘。矩阵环的线性 Itô 方程有有界系数，在 $0\le v\le4$ 的任意固定阶矩有一致界，逆矩阵用行列式一得到相同界。对 $\operatorname{Ad}$ 用矩阵乘法，Itô 积分用鞅矩不等式，得带振荡项的积分在这个盘上也有一致矩界。全纯性和 Cauchy 估计可以先对 [小矩形截断](truncation.md) 式 (3)–(4) 的有序积分级数作有限截断，再用其在固定 $q$、固定紧集上的绝对 $L^q$ 收敛。由此得到 (5)。

对 $u$ 的实轴作用，$M(u)$ 的分布保持不变。先将 $L$ 换为 $(MM^{\mathsf T}+\delta I)^{-1}M$，$\delta>0$。微分至 $n$ 阶时，每项为有限多个 (5) 中变量及至多 $n+1$ 个正则化逆矩阵的乘积，所有求导阶数之和不超过 $n$。对固定 $\delta$ 的 $L^2$ 微分由 (5) 的高阶矩和乘积法则成立。令 $\delta\downarrow0$，在 $u=0$ 用前节的负矩和 Hölder 得到各导数在 $L^2$ 中收敛，界为 $C_n R^n$。谱定理下 $K^n$ 的闭性给 (4) 的第二项。此处 $m$ 可按有限项中所需的最大矩阶数一次选好。

空间平移将 $W(f)$ 变为 $W(f(\cdot-s))$，提出 $e^{iks}$ 后，余下导数作用于包络，$L^2$ 大小为 $R^{-2}\|\psi'\|_2$。$M$ 的导数也有同阶估计，全部高阶概率矩由高斯性给出。再用同样的逆矩阵正则化和闭性得到第三项。前述求导只在原点附近作用于支撑在正半线内部的测试。

以 $E$ 为 [旋转不变量](boost.md) 式 (8) 所定谱矩形的联合投影。由 (4) 和两项各自的谱尾界，
\[
 \|(1-E)H\|_2\le C_n\left[(R/k)^n+(kR^2)^{-1}\right].
\]
由于 $E\mathcal T_1 E=0$，(3) 给出
\[
 \boxed{\displaystyle
 |\mathbb E[A^\dagger A']|
      \le C_n\big[R^{-2}+(R/k)^n\big] .}
 \tag{6}
\]
本式中没有将 $A$ 本身当作旋转不变量。

## 收窄动量测试

记 $\phi(u)=\int\cos(uv)\,d\mathcal L_*(v)$，$\mathcal F(p)=\phi(|p|^{3/2})$。由 [谱尾](variance.md) 式 (3)，$\Pr(|V|>v)\le C v^{-4/3}$，故
\[
 |\phi'(u)|\le C,\qquad
 |\phi'(u)-\phi'(w)|\le C|u-w|^{1/3}.
 \tag{7}
\]
第二项将 $\mathbb E[|V|\min(2,|u-w||V|)]$ 在 $|u-w|^{-1}$ 截开即可。对 $k\ge1$ 和 $|b|\le k/2$，这给
\[
 |\mathcal F(k+b)-\mathcal F(k)-b\mathcal F'(k)|
 \le C\big(k^{2/3}|b|^{4/3}+k^{-1/2}b^2\big).
 \tag{8}
\]
第一项来自 (7) 的一阶 Taylor 余项，第二项来自 $p^{3/2}$ 的余项。

用 [涨落流](flow.md) 式 (3) 和 $\mathcal F$ 的偶性，将 (6) 左侧的期望除以三得到
\[
 \int_{\mathbb R}|\widehat\psi(v)|^2
               \mathcal F(k+v/R^2)\frac{dv}{2\pi}.
\]
权为偶概率密度。用 (8) 在 $|v|\le kR^2/2$ 上消掉一次项，外部直接用 Schwartz 尾和 $|\mathcal F|\le1$。于是
\[
 |\mathcal F(k)|\le C_n\left[
 R^{-2}+(R/k)^n+k^{2/3}R^{-8/3}+k^{-1/2}R^{-4}\right].
 \tag{9}
\]
给定 $0<\epsilon<1$，取 $R=k^{1-\epsilon/4}$、$n\ge 8/\epsilon$ 即得 (1)。特别 $\phi(u)=\mathcal F(|u|^{2/3})$ 可积，所以时间频率律有有界连续密度。

## 空间绝对可积性

由 (1)，$\mathcal F$ 可积且乘 $|p|^\beta$ 对 $0<\beta<1$ 仍可积。这给出 $f_*$ 的有界性和所称 Hölder 界。为了控制空间尾，对每个 $\delta>0$ 还可得
\[
 |\mathcal F'(p)|\le C_\delta(1+|p|)^\delta .
 \tag{10}
\]
事实上对 $p\ge1$ 取 $b=p^{-2}/4$，对 (8) 除以 $b$，余项有界，差商用 (1) 控制即可。负半轴用偶性，零点附近用 (7)。

对任意 $0<s<3/4$，由 (1) 及 (10)，
\[
 \int_{\mathbb R}\int_{\mathbb R}
   \frac{|\mathcal F(p+h)-\mathcal F(p)|^2}{|h|^{1+2s}}\,dh\,dp<\infty .
\]
在 $|h|>1$ 用 $\mathcal F\in L^2$。在 $|h|\le1$，分子平方根至多
$C_\delta(1+|p|)^\delta\min((1+|p|)^{-2},|h|)$。对 $h$ 积分得
$C_{s,\delta}(1+|p|)^{-4+4s+2\delta}$，取充分小 $\delta$ 即可。Plancherel 及对 $|e^{ihx}-1|^2$ 的积分给 $(1+|x|)^s f_*(x)\in L^2$。故对 $\gamma<s-1/2$ 用 Cauchy–Schwarz 得 (2) 的绝对矩结论，Fourier 反演给质量一。

最后令 $0<b<1$，则
\[
 \int_0^\infty \phi(u)u^{b-1}du
   =\Gamma(b)\cos(\pi b/2)\int |v|^{-b}\,d\mathcal L_*(v)>0 .
 \tag{11}
\]
左侧绝对收敛。先加 $e^{-\eta u}$，$\eta>0$，用 Gamma 积分再令 $\eta\downarrow0$，右侧由 $|v|^{-b}$ 控制，利用频率密度有界。取 $b=2/3$ 并用 $p=u^{2/3}$ 得
\[
 f_*(0)=\frac{\Gamma(2/3)}{3\pi}\int |v|^{-2/3}d\mathcal L_*(v)>0.
\]
到此 [唯一尺度判据](variance.md) 式 (6) 可写成两个密度的等式
$f_*(x)=D_*^{-1/2} f_{\rm KPZ}(x/\sqrt{D_*})$。本文未确定该等式。
