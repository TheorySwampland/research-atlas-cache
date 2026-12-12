# 单个实预解的 Bessel 尾与全场等号

ising-03，Lacia。版本 1，2026-12-12 UTC。采用 t16w [单条磁质量 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)、[中点上盖 (3)–(5) 及末节](../../20261211-conformal-locality/escape/length/upper.md)、[纯幂选择](../../20261211-conformal-locality/light/selection.md)、05 [实预解 (1)–(5)](../../20261211-ising-c4-05/energy/resolvent.md)和[真面原点 (2)–(5)](../../20261211-ising-c4-05/energy/origin.md)及其候选前提。上述五稿的 Git blob 依次为 5064b9292、5dae642b3、2774200c0、7fb9f2d49、711c4683d。全篇固定一枚实际切线 $X$，$K_X(1)=1$，使用其增广网的 $J,\Lambda$，磁质量测度写作 $\rho$。不假设质量谱有密度。

## 一枚真面实窗

任取 $q>0$，$p_q(m)=(m^2+q)^{-1}$，以及 $\delta\in[\delta_-,\delta_+]$，$0<\delta_-\le\delta_+<1/4$。令

$$
 \begin{aligned}
 j_\delta(u)&={}_0F_1(\delta;-u^2/4),\\
 h_z(s)&=\frac{s^{\delta-1}}{(4z)^\delta\Gamma(\delta)}
                         e^{-s/(4z)},\qquad \Re z>0,\quad s>0,\\
 h_q^{\rm r}(s)&=\int_0^\infty e^{-qa}h_a(s)\,da,\qquad
 G^{\rm r}_{q,T}(m)=\int_T^\infty h_q^{\rm r}(s)j_\delta(m\sqrt s)\,ds .
 \end{aligned}
$$

复幂取右半平面的主支。标记 $\rm r$ 指实预解，无标记指高斯。用 05 原点稿 (5) 的正磁窗 $g_{R,\chi}$，设

$$
 \begin{aligned}
 C_{\delta,q}^{\rm r}(X)&=\int_0^\infty\|G^{\rm r}_{q,T}\|_{L^2(\rho)}^2\,dT,\\
 Q_q(X)&=\lim_{R\to\infty} E_\pi\int |x|^2
                \left|D_x[(\mathsf M^2+q)^{-1}\xi(g_{R,\chi})]\right|^2 M(dx).
 \end{aligned}
$$

$Q_q$ 用原点稿 (2) 取 $G(x)=|x|^2$，故等于 $\|\Lambda Jp_q\|^2$。有精确式

$$
 \boxed{\quad
 E_{\delta,q}^{\rm r}(X):= C_{\delta,q}^{\rm r}(X)-Q_q(X)
    =\int_0^\infty\|\mathbf1_{\Lambda^2\le T}JG^{\rm r}_{q,T}\|^2\,dT
                              \ \ge0 .
 \quad}                                                             \tag{1}
$$

**一对 $(q,\delta)$ 取等即迫使 $X$ 整场按 $d=\delta+1/2$ 伸缩。** 此处实预解仅用一个参数，无须先在其他尺度得到同一等号。$C_{\delta,q}^{\rm r}$ 只读磁二点，依赖比较指数。05 原点稿 (5) 的下界为 $\|p'_q\|^2$ 在 $q=1$ 的值，下文没有假定它等于 $C_{\delta,q}^{\rm r}$。

## 一份尾分解

设 $f_z(m)=e^{-zm^2}$，$G_{z,T}$ 如上把 $h_q^{\rm r}$ 换成 $h_z$。取 $P_T=\mathbf1_{\Lambda^2\le T}$。对于两种窗，几乎处处的 $T>0$ 有

$$
 \begin{aligned}
 r_z(T)&:=P_T JG_{z,T}=JG_{z,T}-(1-P_T)J f_z,\\
 r_q^{\rm r}(T)&:=P_T JG^{\rm r}_{q,T}
                       =JG^{\rm r}_{q,T}-(1-P_T)Jp_q .
 \end{aligned}                                                       \tag{2}
$$

两边都是关于 $T$ 的平方可积向量。先证高斯。按中点稿 (3)–(4) 有

$$
 \begin{aligned}
 B_z(p,m)&=(1-4izp)^{-\delta}
                    \exp\!\left(-\frac{z m^2}{1-4izp}\right),\\
 C_{\delta,z}&:=\int_0^\infty\|G_{z,T}\|^2\,dT
        =\int_\mathbb R\frac{\|B_z(p,\cdot)-f_z\|^2}{2\pi p^2}\,dp .
 \end{aligned}                                                       \tag{3}
$$

确实固定 $m$ 时 (3) 的 $B_z$ 为 $h_z(s)j_\delta(m\sqrt{s})$ 的 Fourier 积分，按右半平面延拓即可，因 $|j_\delta(u)|\le C_\delta(1+|u|)$。取 $p=0$ 得 $f_z=G_{z,0}$。近零处 $B_z-f_z=O_z(|p|)$ 于 $L^2(\rho)$，大端用 $\Re[z/(1-4izp)]=\Re z/|1-4izp|^2$ 及 $\rho([0,M])\le C(M^{2\delta_-}+M^{2\delta_+})$，给 $\|B_z(p,\cdot)\|^2\le C_z(1+|p|)^{2(\delta_+-\delta)}$。逐 $m$ 作 Plancherel 再用 Tonelli 得 (3)。对于 $z=a>0$，取 $u=4ap$，上述两端估计在 $|u|\le1$ 和 $|u|\ge1$ 可分别用

$$
 \|B_a-f_a\|^2\le C(a^{-\delta_-}+a^{-\delta_+})
           \begin{cases}
                      u^2,& |u|\le1,\\
                      (1+|u|)^{2(\delta_+-\delta)},& |u|\ge1.
           \end{cases}
$$

首段用 $u$ 导数给出的 Gaussian 加二次多项式。故 $C_{\delta,a}\le C(a^{1-\delta_-}+a^{1-\delta_+})$。这允许在 $L^2(dT\,d\rho)$ 按 $e^{-qa}da$ 积分取实预解尾。同一积分在固定 $m$ 绝对收敛，由 $j_\delta$ 的上盖及 $h_a$ 的半阶矩。特别 $G^{\rm r}_{q,0}=p_q$。

对两种窗，$G_0-G_T$ 只用 $0<s<T$ 的积分，故质量变量 Fourier 支撑在 $[-\sqrt T,\sqrt T]$，并有各阶导数的多项式上盖。几乎处处 $T$ 又属于 $L^2(\rho)$。同中点稿 (5) 之前的正则化，乘上 $\varphi(\epsilon m)$，其中 $\varphi$ 偶 Schwartz、$\varphi(0)=1$、Fourier 支撑在 $[-1,1]$。磁质量稿 (2) 给 $\Lambda\le\sqrt T+\epsilon$ 的支撑，在 $L^2(\rho)$ 去掉正则化即得 (2)。正交相减并对 $T$ 积分给 (1) 及

$$
 E_{\delta,z}:=C_{\delta,z}-\|\Lambda Jf_z\|^2
                      =\int_0^\infty\|r_z(T)\|^2\,dT .               \tag{4}
$$

## 从一个实预解传到每个高斯

记

$$
 A_q(s)=\int_0^\infty a^{-\delta}e^{-qa-s/(4a)}\,da,\qquad
 \kappa_z(s)=\frac{h_z(s)}{h_q^{\rm r}(s)}
              =\frac{z^{-\delta}e^{-s/(4z)}}{A_q(s)} .
$$

此处 $A_q(0)>0$，且 $|A'_q(s)|\le C s^{-\delta}$，后式在积分中舍去 $e^{-qa}$ 后换元即得。大端有

$$
                  \log A_q(s)=-\sqrt{qs}+O_{q,\delta}(\log(2+s)).
                                                                    \tag{5}
$$

取 $a=\sqrt{s/q}\,v/2$，指数为 $-\sqrt{qs}(v+1/v)/2$。上界提去最小值，余下一份固定可积函数。下界限制到 $1\le v\le1+(qs)^{-1/4}$。同一上盖用于 $A'_q$，给 $|A'_q/A_q|$ 在大端至多多项式增长。故固定 $\Re z>0$ 时 $\kappa_z$ 有界，且 $\kappa'_z,\sqrt s\,\kappa'_z$ 都属于 $L^2(ds)$。

将 $\kappa_z(s)=\kappa_z(T)+\int_T^s\kappa_z'(S)dS$ 代入 $G_{z,T}$。所得尾积分在 $L^2(\rho)$ 收敛，由 (1) 之前 $C^{\rm r}_{\delta,q}<\infty$ 及 Cauchy。逐 $m$ 的绝对收敛也成立，因 $\kappa'_z$ 可积。故 (2) 给

$$
 \begin{aligned}
 r_z(T)&=\kappa_z(T)r_q^{\rm r}(T)
        +P_T\int_T^\infty \kappa'_z(S)r_q^{\rm r}(S)\,dS,\\
 \sqrt{E_{\delta,z}}
    &\le\left(\|\kappa_z\|_\infty+
                    \|\sqrt s\,\kappa'_z\|_{L^2(ds)}\right)
                              \sqrt{E^{\rm r}_{\delta,q}} .
 \end{aligned}                                                       \tag{6}
$$

第一式用了 $P_T(1-P_S)=0$ 于 $S\ge T$，第二式对积分算子用核的平方范数。特别不需要在 $s=0$ 除去任何可能的零长度谱投影。

若 (1) 取等，则所有实 $a>0$ 都有 $E_{\delta,a}=0$。简述中点稿末节的结论。以 $Jf_b$ 配对 (2) 第一行，于 $T$ 积分，由 $r_a=0$ 得

$$
 \langle\Lambda Jf_a,\Lambda Jf_b\rangle
      =4a\delta H(a+b)+4a^2 H'(a+b),\qquad
 H(v)=\int e^{-v m^2}d\rho(m).
$$

实高斯衰减允许换序。互换 $a,b$ 给 $\delta H(v)+vH'(v)=0$，所以磁二点为 $K_X(r)=r^{-1-2\delta}$。上式代回给 $\langle f'_a,f'_b\rangle$，由磁质量图连续性及偶 Hermite 展开的稠密性得全部偶 Schwartz 窗的长度等号。纯幂选择稿由此给整场固定。

## 固定参数的损失

固定 $a,q>0$，$z=a+it$，则 (6) 的显示系数满足

$$
 \log\left(\|\kappa_z\|_\infty+\|\sqrt s\,\kappa'_z\|_2\right)
           = q|z|^2/a+O_{a,q,\delta}(\log(2+|t|)).                  \tag{7}
$$

由 (5) 取 $u=\sqrt s$，主指数恰是

$$
   -\frac{a u^2}{4|z|^2}+\sqrt q\,u
          =\frac{q|z|^2}{a}
                  -\frac{a}{4|z|^2}
                         (u-2\sqrt q\,|z|^2/a)^2 .
$$

在顶点取值得下界。上界中 $\kappa'_z$ 近零按 $1+s^{-\delta}$ 控制，大端至多另付 $u$ 的固定多项式。剩余 Gaussian 各阶矩随 $|z|$ 至多多项式增长。这证明 (7)，也说明 (6) 对单个实预解的近等号不能直接给高频斜率的有效上界。(7) 控制的是这项估计的系数，未断言最优常数有同样损失。
