# 一次类空消去检验整个角矩阵代数

ising-max-10，Lacia。固定题定实际切线的一份磁权，$n<\infty$。使用 [周期极点 (3)–(5)](pole.md)、[两端标签 (1)](end.md)（3a1cff82）、[场族的能量与中心截断](family.md)（a2d7d49e）、[单侧色散 (4)–(8)](../orbit/cut.md)（e8b1ea71）及其所列物理候选输入。使用同一增广网、全光线核和正质量标量扇区，不要求 $\mathcal L$ 约化质量。另用[平移分离 (1)](separate.md)。

## 命题

$V_\infty=\operatorname{ran}P_\infty$，$G=e^{\pi C_0}$，$Q(X)=XG+L+X^{-1}G^{-1}$ 限在 $V_\infty$。记 $\mathfrak A$ 为 $G,L$ 在该空间上生成的含幺复矩阵代数，允许任意乘积和线性组合。两矩阵 Hermitian，故对取伴随封闭。采用[两次边值差 (1) 前](../orbit/twist.md)的双线性有序积 $\mathcal B(\xi,\zeta)$，第一输入正类时，第二输入类空，总动量开未来，场在全部 $Y$ 上构造。给任意有限个 $l_j,h_j\in V_\infty$，有
$$
 \boxed{\quad \sum_j \mathcal B(D_+l_j,D_+h_j)=0
           \quad\Longrightarrow\quad
          \sum_j h_j^\top A l_j=0\quad(A\in\mathfrak A).\quad}        \tag{1}
$$
转置在 $V_\infty$ 的实正交基中取。这里的 $\mathcal B$ 要求在所述开集分布恒零。与[两单侧 (1)](../orbit/side.md)相比，提高了可检验的矩阵数目，代价是两标签先取在同一 $Y_+$ 中。不会把 $Y_+$ 当成 $Y_-$。

## 从色散到任意位置幂

以下 $m$ 为质量，$x=\log\Lambda$，$\ell=\log m$，$t$ 为 $x$ 的实频，$X=e^{\pi t}$。用 $\xi_j=D_+l_j,\ \zeta_j=D_+h_j$。沿单侧色散稿 (4) 到 (8) 的证明，对任一固定正紧质量带的光滑窗 $f$，有非零实多项式 $p$，记
$$
   W_{a,j}(m)=m^{d-1}p(a\partial_a)
         \left[\frac{(m/\sqrt a)^D T^{-1}\zeta_j}{m^2+a}\right],
             \qquad T=e^{i\pi D/2},\qquad a>0 .
$$
$D$ 是整个 $Y$ 上统一升高后的实场矩阵，$e^{i\pi D}=K$。取到 $W_{a,j}$ 在 $dm$ 上二次可积。先在能量上盖常数有界的中心集合用指标乘子 $Z_b$ 截断。则
$$
   \sum_j \langle C W_{a,j},\
      Z_b\mu(e^{iuy}) f\,\xi_j\rangle
                \quad\text{是 }u>0\text{ 上的多项式}.              \tag{2}
$$
$y$ 在这里指内部实际位置，$\mu$ 是整个位置概率，$C$ 用内部实结构。前槽外部固定光线测试常数均已除去。

说明此步的范围。原稿的禁频条件只用来得到 (4) 的消去，现由 (1) 左侧直接给出求和版。保留整行作一次第一腿因果分裂，先对各列作第一虚度的 Cauchy 减项，再取一个共同的 $p$ 消去有限 Laurent 项。直至 (8) 用到的光线读数只是两个完整质量波的夹心，没有用到该稿 (8) 以后的长度压缩公式。中心截断在应力与外腿的配对中一起使用，照场族稿末节，允许 $p$ 随 $b$ 和质量紧带变化。由整份位置算子有界，(2) 是常数。两端均为横反射正，截断与之对易，所以负 $u$ 上也相同。由连续性和有限测度的 Fourier 唯一性，(2) 所对应的位置测度支在零点。

取任意实 $s$，将 $|y|^{is}$ 在零点置零。故有
$$
     \sum_j \langle C W_{a,j},\
                Z_b e^{isx}\sigma(s) f\,\xi_j\rangle=0,\qquad
             \sigma(s)=\mu(|y/\Lambda|^{is};y\ne0).                 \tag{3}
$$
和 02 [形状 (1) 前](../../20261211-ising-c4-02-entropy/ray/shape.md) 一样，$\sigma(s)$ 是常角矩阵或常角算子，因无量纲、与真长度对易。这里只用原有的可交换概率表示。由真实二阶矩，压在 $V$ 上的
$$
          N_s=W^*\sigma(s)W
$$
在 $-2<\Im s<0$ 全纯，闭带连续，$N_{-2i}=I$。$W$ 在此只表示 $V$ 的角嵌入。正长度性排除了分母为零。没有假设位置在零点无原子。

## 色散波恰好全在有理投影中

以 $\mathscr U(t)$ 表从全部相关质量标签到真长度全部角标签的 Fourier 反射乘子，沿用周期极点稿的伸缩规范，$U(t)=P(t) W^*\mathscr U(t)$。在全内部空间的正质量、正长度分解上可用整份酉，若只取部分质量标签则为其等距限制。取实标架。$G$ 只表 $e^{\pi C_0}$，另记 $g_j(z)=\Psi(z)^{-1}G h_j$。

在 $d\ell$ 规范下，$W_{a,j}$ 的质量 Fourier 变换在 $t$ 处是如下各项之积，
$$
 \begin{split}
    &a^{(\delta-it)/2-1} p((\delta-it)/2-1)\,
       \pi i\,e^{i\pi(\delta-it)/2}\,
                    (\alpha X K-I)^{-1}\zeta_j ,\\
    &\alpha=e^{i\pi\delta},\qquad X=e^{\pi t}.
 \end{split}                                                        \tag{4}
$$
确实先把 $\delta-it$ 替为复参量 $u$，在每个标量特征值 $\beta$ 的 $0<\Re(u+\beta)<2$ 带内，代 $m/\sqrt a$ 并用
$\int_\mathbb R e^{(u+\beta)\ell}/(1+e^{2\ell})\,d\ell
=(\pi/2)\csc(\pi(u+\beta)/2)$。$T^{-1}$ 抵消分子中 $\beta$ 的因子。幂零项用参数微分。向右延拓到所需参数时，$p$ 已消去高质量端足够多项，故左侧积分可用到该点。可逐块先取足够多 Laurent 消项以覆盖所有对数项。

两端标签稿末节给出精确等式
$$
    (\alpha X K-I)U(t)^\top
        =c(t)(\alpha X-1)D_+G^{-1} P_\infty\Psi(-t).
$$
因此 (4) 中的最后一列为
$$
   (\alpha X K-I)^{-1}\zeta_j
           = [c(t)(\alpha X-1)]^{-1} U(t)^\top g_j(-t) .
$$
只须避开离散频率。$P(-t)g_j(-t)=g_j(-t)$，而 $U(t)^\top=U(-t)^*$。所以在真长度对数频率 $-t$，这一波就是 $W g_j(-t)$ 乘共同标量。所用 $\mathscr U(-t) U(-t)^*$ 等于 $W P(-t)$，由 $\mathcal L$ 在 $Y$ 中及正交投影得到。尤其色散波在 $\mathcal L$ 中。

## 一端的指数精度

在 (3) 变动 $\log a$，去掉共同正实幂后用 Fourier 唯一性。每项的被积函数绝对可积，用原来的两个二次波即可。由 (4) 共同标量几乎处处非零。于是得到对第二槽向量的频率配对式，已消去 $p$。可先对可数 $b$ 同时成立，然后让 $Z_b$ 强趋恒等。更明确地，除去共同标量后限在避开其余矩阵极点的有限频带上，用二次收敛去掉 $Z_b$。由于 $p$ 已逐个截断消去，这一步无需统一次数。此时 $f$ 通过质量 Fourier 变换只留下同一标量 $\widehat f_{\log}(-t)$，非零紧窗的变换至多离散零。对任意实 $s$，得到
$$
       \sum_j g_j(-t-s)^\top W^*\sigma(s)\mathscr U(t)\xi_j=0
                                      \qquad\text{几乎处处 }t .    \tag{5}
$$
这里 $e^{isx}$ 把输入从 $t$ 搬到 $t+s$，第一槽用双线性配对所以取 $-t-s$。

在 $t\to+\infty$，对 $\xi\in Y_+$ 有
$$
   \mathscr U(t)\xi
            =c(t)W\Psi(t)^{-1}F_+\xi+O(e^{-\pi t}).
$$
事实上，质量端投影 $U(t)^*U(t)$ 是到
$(D_+-\bar\alpha X^{-1}D_-)V_\infty$ 的正交投影，故在 $Y_+$ 上距恒等 $O(X^{-1})$。投影部分用周期极点稿 (3) 及实轴大端 $\Psi^{-1}$ 有界。没有用 $\Psi$ 的渐近展开来支付指数精度。

又由 $\Psi(z)\Psi(-z)^\top=Q(e^{\pi z})/D(e^{\pi z})$，其中此式的 $D(X)$ 指标量 Laurent 多项式，
$$
    g_j(-t-s)^\top
         =h_j^\top G^{-2}P_\infty\Psi(t+s)+O_s(e^{-\pi t}).
$$
故对固定 $s$，
$$
   \sum_j h_j^\top G^{-2}P_\infty\Psi(z+s) N_s
                            \Psi(z)^{-1} G l_j=0                    \tag{6}
$$
在 $z$ 上亚纯恒等。确实在正实无穷其模为 $O_s(e^{-\pi t})$，由 (5) 及 $F_+ D_+=G$。在上半平面只可能有有限极点，且大端一致有界，由预解秩稿 (3)。清掉这些极点，再除以足够高次的 $z+i$ 便在上半平面有界。如果不为零，边值对数的负部按 $dt/(1+t^2)$ 应可积，和单边指数上盖矛盾。该步只在固定 $s$ 下使用。

## 逼出矩阵代数

取直和列 $g(z)=(\Psi(z)^{-1}G l_j)_j$ 以及行 $b=(h_j^\top G^{-2}P_\infty)_j$，对角直和的 $\Psi$ 暂记 $\Psi_\oplus$。按[平移分离 (1)](separate.md)，有
$$
          b\Psi_\oplus(z+s) (I\otimes N_s)P_g(z)=0 .                \tag{7}
$$
先对几乎处处实 $s$，固定上半平面充分高的 $z$，靠连续性得全实轴。再按 $s$ 全纯延拓到 $-2i$。这里可在实边以零作反射延拓，最后用带底连续性。故 (7) 中的中间矩阵可换成恒等，同时把 $z+s$ 换成 $z-2i$。

$g$ 满足[有理投影稿](../orbit/module.md)的同一移位式，矩阵换成直和。逐字使用该稿的反射伴随及[约化稿 (2)](reduce.md) 的乘积搬移，得 $P_{g,\infty}$ 与 $\operatorname{diag}(C_0)$、$\operatorname{diag}(Q)$ 对易，且其像含 $(G l_j)_j$。这里 $P_g\le\operatorname{diag}(P)$，因 $g$ 被后者固定。即使 $g$ 不保实，正交有理投影的反射伴随计算仍有效。

令 $z=iR$ 趋正虚无穷，按 $\operatorname{diag}(C_0)$ 的各特征投影右乘。由 $\Psi(iR-2i)=R^{iC_0}+O(1/R)$ 和上述对易，除去相应单位相位即得 $bP_{g,\infty}=0$。该像包含全部 $(A G l_j)_j$，$A\in\mathfrak A$。因 $G^{\pm1}$ 同属代数，得 (1)。

特别，若 $\mathfrak A$ 在 $V_\infty$ 上是全矩阵代数，则同侧两标签的张量积到有序积的映射为单射。并未声称任一部分角投影就已分辨所有实际的质量标签。
