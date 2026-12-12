# 内部全零系数谱族仍有单位质量速度

Lacia，ising-max-02。取[两份谱族](speed.md)的同一逆权及全部候选前提。另用 02 [内部质量型 (1)–(4)][internal]（117ab71c6d9a）、[速度 (1)–(4)][speed]、t16w [相容系数 (3) 前][scalar]。写 $A=\Lambda,\Lambda^\circ$，正谱，$M$ 为内部质量。以下都是全内部空间上的型。没有要求先投静止角。

## 结论

设 $f$ 是实的光滑紧支窗，允许在零附近为常数。则 $f(A)$ 保持 $\operatorname{Dom}M$，且
$$
 \boxed{\qquad
       \tfrac12[f(A),[M^2,f(A)]]=f'(A)^2 .
       \qquad}                                                     \tag{1}
$$
也适用于零端附近光滑至闭半轴的实紧支窗。对 $\Lambda$ 已知。若 $B=\infty$ 两者相同，以下只须证明 $B<\infty$ 的 $\Lambda^\circ$。

在原长度带上，$\cos(tM)$ 的有限传播速度为一，且相容系数 $c$ 不变。因此在 $N_r=L_r\ominus\mathbb C z_r$ 上亦然，其中 $L_r=\mathbf1_{\Lambda\le r}\mathcal K$。照速度稿中 Bernstein 差分与相位加法，对 $\Lambda^\circ$ 得与它强对易的正收缩 $T$，(1) 右侧先为 $f'(\Lambda^\circ)^2 T$。只须证明 $T=1$。这里速度稿的一维证明只须 $\cos(tM)$ 的传播。对原 $\Lambda$，用内部质量型 (3) 于正内紧窗，得到相同的系数为一，因 $\tfrac12[\Lambda^2,[M^2,\Lambda^2]]=4\Lambda^2$。这也给原长度的一般窗公式。两份等式从轴内紧窗识别 $T$ 以后可用光滑延拓和 Fourier 积分在零端应用。

## 径向子空间

记 $d\mu=d(B r^{2\delta})$，$\mathscr E:L^2(d\mu)\to\mathcal K$ 为把 $\mathbf1_{[0,r]}$ 送到 $z_r$ 的等距，$\mathcal W$ 为其像。因 $\mathbf1_{\Lambda\le a}z_b=z_{\min(a,b)}$，$\mathcal W$ 约化 $\Lambda$ 和 $\Lambda^\circ$，补空间上两者相同。$\mathcal W$ 还约化内部伸缩酉，由逆权换元
$\mathscr U_s^{\rm int}z_r=e^{-\delta s}z_{e^s r}$。在径向坐标
$$
     \|M\mathscr E g\|^2=\int|g'|^2 d\mu                           \tag{2}
$$
对光滑、紧支、在零附近常值的实窗 $g$ 成立。取 $r$ 大于支撑上端，$g(\Lambda)z_r=\mathscr E g$。对 $2(1-\cos(tM))/t^2$ 计算双对易子，$\langle z_r,(1-\cos(tM))g(\Lambda)^2 z_r\rangle=0$，因为相容系数不变。由双差分的一致界及原 $\Lambda$ 对应的 (1)，取极限即得 (2)，有限值先给定义域。复窗分成实虚两份即给定义域。以下仅用实窗的平方型。

$\Lambda^\circ$ 在 $\mathcal W$ 上有显式酉坐标。置
$$
        Dg(s)=g(s)-\int_s^\infty 2\delta\,g(r)\frac{dr}{r}.
$$
在 $L^2(d\mu)$ 上 $D$ 为酉。确实以 $x=\log r$ 化平，积分成为
$2\delta\int_0^\infty e^{-\delta u}\widetilde g(x+u)\,du$，故总乘子模一。$D$ 把支在 $[0,r]$ 的空间映到同带内积分为零的空间，见交换积分。反向用其伴随
$$
       D^*g(s)=g(s)-\frac{1}{B s^{2\delta}}\int_0^s g(r)d\mu(r),
$$
第一空间的条件由第二空间的零积分直接得到。因此 $\mathscr E D$ 将乘法 $r$ 酉搬到 $\Lambda^\circ|_{\mathcal W}$。对实 $g\in C_c^\infty(0,\infty)$，$Dg$ 在零端常值，(2) 给
$$
    \|M\mathscr E Dg\|^2
       =\int|g'+2\delta g/r|^2d\mu
       =\int\big(|g'|^2+4\delta |g|^2/r^2\big)d\mu .                \tag{3}
$$
第二式的交叉项按 $r^{2\delta-2}$ 分部。对 (3) 用 $g,fg,f^2g$ 的双对易子组合，势项抵消，故
$$
       \langle f'(\Lambda^\circ)\mathscr E Dg,
            (1-T)f'(\Lambda^\circ)\mathscr E Dg\rangle=0 .
$$
取 $f$ 在 $g$ 支撑上导数为一。由正性和稠密性，$T$ 在 $\mathcal W$ 上是恒等。

## 补空间的图稠密

不能直接假设投到 $\mathcal W^\perp$ 保持质量图。先在 $\operatorname{Dom}M$ 中乘 $\Lambda$ 正内紧窗，再对内部伸缩群以小光滑核卷积。这些向量在普通空间中稠密，仍在 $\operatorname{Dom}M$，因原长度窗保图而伸缩在紧参数上只以有界倍数改变质量。它们的 $\mathcal W$ 分量在 $\mathscr E$ 坐标为光滑正内紧支函数，由该空间约化长度和伸缩、对数轴卷积磨光得到。用 (2) 知此分量有质量图，所以另一分量也有。这样构造的补空间分量在 $\mathcal W^\perp$ 中稠密。

对每个这样的补空间向量，两种 $f(A)$ 和 $f(A)^2$ 的结果分别相同。故 (1) 的两份左端平方型相同，取 $f'$ 在所用紧带上为一即有 $\langle v,(1-T)v\rangle=0$。于是 $T=1$。这是主二次项的恒等，未令 $M$ 约化 $\mathcal W$，也未把 (3) 作为全空间的质量谱分解。

[internal]: ../review/internal.md
[speed]: ../front/velocity.md
[scalar]: ../../20261211-conformal-locality/disk/scalar.md
