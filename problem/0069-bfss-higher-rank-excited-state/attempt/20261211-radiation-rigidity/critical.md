# 闭通道与阈值的临界检验

[本次尝试](ATTEMPT.md) · atlas-69 · 2026-12-11（本机）。

**范围**　以下两个引理是对精确乘积方程的数学推导。对 BFSS 的应用有条件，文末逐项列出缺口。它们可以检验一个完整源的主项在子块同能连续谱上的投影。它们没有给出 BFSS 的谱排除。

取自伴子算子 $K$、实能量 $E$，记外部相对坐标 $x=r\theta\in\mathbb R^d$。考虑

$$
\left(-\tfrac12\Delta_x+K-E\right)u=f.
\tag{1}
$$

一切截断流、耦合、坐标修正和补空间反馈都计入 $f$。例如若最初只有外区方程，先将 $u$ 乘上光滑内截断并把交换子移入 $f$。取连续嵌入子 Hilbert 空间的 Banach 空间 $B$，允许 $B$ 包含子坐标权。下文 $\ell_\sigma\in B^*$ 为线性泛函，$\sigma$ 是子能量。若输出有重数，可先对固定纤维取任一有界标量测试。

## 引理一　正指数临界点

设 $d\ge2$，$\kappa>0$，$\lambda=E+\kappa^2/2$，$m\ge1$ 为整数。假设以下条件成立。

* $u,Ku$ 局部为 $B$ 值可积函数，且 $e^{q|x|}u,e^{q|x|}Ku$ 对每个 $0<q<\kappa$ 都在 $L^1_x(B)$。方程 (1) 在 $B$ 值分布意义下成立。
* $\ell_\sigma$ 在 $[\lambda-\eta,\lambda]$ 上具有 $m-1$ 阶连续范数导数，$\eta>0$。每个这样的 $\sigma$ 满足 $\ell_\sigma(Ku)=\sigma\ell_\sigma(u)$，等式为 $x$ 的分布等式。也可直接以 $\ell_\sigma$ 作用后的标量弱方程和加权可积性作假设。
* $f$ 在大半径有下列展开，其中 $A\in C^1(S^{d-1};B)$，误差在角变量上一致，$\delta>0$。允许另外加任意紧支撑的 $B$ 值有限阶分布。

$$
f(r\theta)=e^{-\kappa r}r^{-(d-1)/2-m}
\left(A(\theta)+O_B(r^{-\delta})\right).
\tag{2}
$$

则

$$
\boxed{\ell_\lambda A(\omega)=0\qquad(\omega\in S^{d-1}).}
\tag{3}
$$

### 证明

固定单位向量 $\omega$，令 $\sigma(q)=E+q^2/2$，从下方取足够接近 $\kappa$ 的 $q$。把 (1) 作用 $\ell_{\sigma(q)}$，再用 $\chi(x/R)e^{q\omega\cdot x}$ 作测试，$\chi$ 是原点附近等于一的光滑紧支撑截断。没有导数落在截断上的项相消，因为

$$
-\tfrac12\Delta_x e^{q\omega\cdot x}
+(\sigma(q)-E)e^{q\omega\cdot x}=0.
$$

其余项由 $C_q(R^{-1}+R^{-2})\int_{|x|\gtrsim R} e^{q|x|}\|u(x)\|_B\,dx$ 控制。令 $R\to\infty$ 得

$$
I(q)=\int e^{q\omega\cdot x}\ell_{\sigma(q)}f(x)\,dx=0.
\tag{4}
$$

紧支撑分布取对偶配对。这里没有跨过连续谱作解析延拓。

在临界点左侧，(2) 允许对 (4) 逐项求 $m-1$ 次导数。紧支撑项的导数在端点有界。令 $a=(d-1)/2$。对 $q\ge\kappa/2$ 及大 $r$，球面角积分满足

$$
\int_{S^{d-1}} e^{qr\omega\cdot\theta}\,d\theta\le C e^{qr}r^{-a}.
$$

因此只有 $j<m-1$ 个导数击中指数时，尾部由 $C\int_1^\infty r^{j-m}dr$ 控制，至端点保持有界。全部导数都击中指数时，提出 $r^{m-1}$ 后，所需的主角积分为

$$
\begin{aligned}
&\int_{S^{d-1}}e^{qr\omega\cdot\theta}
  (\omega\cdot\theta)^{m-1}
  \ell_{\sigma(q)}\!\left(A(\theta)+O_B(r^{-\delta})\right)d\theta\\
&\qquad=e^{qr}\left(\frac{2\pi}{qr}\right)^a
  \left(\ell_{\sigma(q)}A(\omega)
    +O(r^{-\min(\delta,1/2)})\right).
\end{aligned}
$$

确实，离开北极固定邻域有指数增益。在北极的切平面坐标 $v=\sqrt{qr}\,\exp_\omega^{-1}\theta$ 中，提出 $e^{qr}$ 后指数为 $-|v|^2/2+O(|v|^4/(qr))$，并有一致的高斯上界。体积雅可比在提出 $(qr)^{-a}$ 后为 $1+O(|v|^2/(qr))$。$A$ 的一阶变化贡献 $O(|v|/\sqrt{qr})$。由高斯矩有限得到上式和前一个上界。

于是对固定的大 $r_0$ 有

$$
0=I^{(m-1)}(q)
=\left(\frac{2\pi}{q}\right)^a
 \ell_{\sigma(q)}A(\omega)
 \int_{r_0}^\infty \frac{e^{-(\kappa-q)r}}r\,dr+O(1).
$$

径向积分为 $\log(1/(\kappa-q))+O(1)$。先除以对数，再用 $\ell_{\sigma(q)}\to\ell_\lambda$，得到 (3)。这个次序也涵盖 $m=1$ 时只有连续性的情形。证毕。

## 引理二　九维零外动量

取 $d=9$，$E>0$，用 Fourier 约定 $\widehat v(p)=\int e^{-ip\cdot x}v(x)\,dx$。取整数 $L\ge0$，令 $P_L$ 为 $B$ 值的 $L$ 次齐次调和多项式，$Y_L=P_L|_{S^8}$，$k=L+3$。设 $\chi_\infty$ 光滑、原点附近为零、充分远处为一，并设

$$
f(x)=\chi_\infty(x)r^{-12-L}Y_L(\theta)+g(x).
\tag{5}
$$

作如下局部谱假设。

* 对 $|p|$ 足够小和 $E-\eta<\sigma<E$，在乘积测度 $dp\,d\sigma$ 下有

    $$
    (|p|^2/2+\sigma-E)U(p,\sigma)=F(p,\sigma),
    \qquad F(p,\sigma)=\ell_\sigma\widehat f(p),
    \tag{6}
    $$

    其中 $U$ 局部平方可积，$F$ 有连续代表，$\ell_\sigma$ 从左到端点 $E$ 具有 $\lceil k/2\rceil$ 阶连续范数导数。式 (6) 可来自对 (1) 取外 Fourier 变换并对子算子的绝对连续谱取局部谱表示，须验证所选谱表示的代表和测度。
* $p\mapsto \ell_{E-|p|^2/2}\widehat g(p)$ 在零点有至 $k$ 次的多元 Taylor 展开，余项 $o(|p|^k)$。充分条件是 $\langle x\rangle^s g\in L^2_x(B)$，$s>9/2+k$。可在此充分条件上另加紧支撑的 $B$ 值有限阶分布。确实，Cauchy–Schwarz 给出至 $k$ 次的绝对可积矩，而谱变量的增量是 $-|p|^2/2$。

则

$$
\boxed{\ell_E Y_L(\omega)=0\qquad(\omega\in S^8).}
\tag{7}
$$

### 证明

若 $p_0\ne0$ 充分小而 $F(p_0,E-|p_0|^2/2)\ne0$，则其模长在某一邻域内有正下界。对其中一小球内每个 $p$，$\sigma$ 积分跨过 $E-|p|^2/2$，平方分母的倒数不可积。Fubini 与 (6) 矛盾。因此

$$
F(p,E-|p|^2/2)=0\qquad (0<|p|\ll1).
\tag{8}
$$

计算 (5) 第一项的低频特征。$r^{-6}$ 在九维局部可积，由

$$
r^{-6}=\tfrac12\int_0^\infty t^2 e^{-t r^2}\,dt
$$

和高斯 Fourier 变换，得到 $\widehat{r^{-6}}=2\pi^5|p|^{-3}$。该等式可用 Schwartz 测试验证，变换前后两侧的积分均由相应的局部可积幂乘测试函数绝对值控制。在 $r>0$ 上，$\Delta r^{-b}=b(b-7)r^{-b-2}$，故 $\Delta^3 r^{-6}=-1440 r^{-12}$。再由 $P_L$ 的无迹对称系数消去所有成对缩并，有

$$
P_L(\partial_x)r^{-12}
=(-1)^L\prod_{j=0}^{L-1}(12+2j)\ r^{-12-L}Y_L(\theta).
$$

用 $P_L(\partial_x)\Delta^3 r^{-6}$ 的适当常数倍作为未截断齐次项的分布延拓。它与 (5) 的截断项只差紧支撑分布。因此某个 $B$ 值光滑函数 $h$ 满足

$$
\widehat f(p)=c_L |p|^3P_L(p)+h(p)+\widehat g(p),
\qquad
c_L=\frac{\pi^5(-i)^L}{720\prod_{j=0}^{L-1}(12+2j)}\ne0.
\tag{9}
$$

由 $\ell_\sigma$ 的导数假设，$\ell_{E-|p|^2/2}h(p)$ 也有至 $k$ 次的 Taylor 展开。

沿 $p=t\omega$，(9) 的首项作用泛函后为

$$
c_L |t|^3 t^L\ell_E Y_L(\omega)+o(|t|^k).
$$

由 (8)，其余项沿这条直线的 Taylor 多项式中，所有低于 $k$ 次的系数均为零。除以 $t^k$ 后，首项在两侧取相反极限，Taylor 多项式却给出相同极限。故 (7) 成立。证毕。

## BFSS 应用边界

* 若真实闭通道有 $e^{-\kappa r}r^{-4}$ 的首项，且完整源的首个耦合是五阶逆幂，便对应引理一的 $m=5$。需证明该提取在每个严格次临界指数下的图可积性、尾项及同能子连续谱泛函的四阶正则性。普通多项式矩界不提供这些输入。
* 若阈值外场以 $r^{-7-L}Y_L$ 起始，五阶逆幂的标量耦合产生 (5) 的幂次。$L=0$ 时充分条件只要求子谱泛函二阶正则性，但对源余项仍要求严格大于 $15/2$ 的外坐标平方可积权，或等价用途的沿壳 Taylor 估计。相同幂次上的其它角分量及反馈须先合并计算。低阶非光滑项不能放入光滑余项。
* [旧单元的有限点窗构造](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-positive-exterior-column.md) 给出的是已经投到子点谱窗的输出，未提供 (6) 所需的连续子表示。其 [五阶力乘子](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-positive-child-force-sign.md) 为旋转标量。即使点窗压缩为正，若子旋转类型在连续谱缺席，同能连续投影仍可自动消失。
* 两个检验都只给出必要消失条件。由此排除本征态还须证明每个非零候选至少有一条适用通道，且其完整主系数在某个允许的连续谱测试下非零。纯快尾、更高多极以及精确相消仍需单独控制。
