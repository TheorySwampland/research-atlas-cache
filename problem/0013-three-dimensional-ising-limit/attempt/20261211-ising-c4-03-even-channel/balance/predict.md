# 只取对易侧的一次实投影

本端 ising-03，Lacia。2026-12-12 UTC。取[真实点的配对 (1)–(5)](join.md)、[热波的全纯向量 (6)–(9)](thermal.md)、[单热判据](criterion.md)和[实时单点 (1)](point.md)及各自候选输入。在题定的内菱形增广网上工作。用真实整锥模群平凡化标准部分的正质量，见 02 [质量坐标](../../20261211-ising-c4-02-entropy/ray/speed.md#用整锥模群平凡化正质量谱)。本页的 Hilbert 积分核与[正磁源稿](../support/source.md#中线表示)相同，使用实时间点上的对易侧投影。

## 判据

记 $S_X(l)=2\pi\rho_X((0,l])$，$K_X(1)=1$。只用二点定义
$$
       D_X=\frac1\pi\int_0^\infty\int_0^\infty
               \frac{e^{-l-r}\sqrt{S_X(l)S_X(r)}}{l+r}\,dl\,dr .
$$
令 $H_T$ 为 $V_+\cap\{u<T\}$ 的闭实空间，$P_T'$ 为到辛正交补 $H_T'$ 的实正交投影。$T=\infty$ 时使用整个未来锥。$x_\epsilon=X(f_\epsilon)\Omega$ 取实时间点 $e_0$ 的实非负光滑近似单位。置
$$
        s_T(X)=\lim_{\epsilon\downarrow0}\|P_T'x_\epsilon\|^2 .
$$
这正是配对稿 (1) 的第零层。对纯幂二点 $K_X(t)=t^{-1-2\delta}$，
$$
      D_X/K_X(2)=\frac{\Gamma(1+\delta)}
                             {\sqrt\pi\,\Gamma(3/2+\delta)} .
$$
用 $S_X(l)=C l^{2\delta}$，换元 $l+r,l/(l+r)$ 即得。

在上述输入下，
$$
 \boxed{\quad
       s_\infty(X)\ge D_X\quad\text{对每条实际切线成立}
                       \quad\Longrightarrow\quad
                          \text{完整 Comparator C}.
       \quad}                                                       \tag{1}
$$
还可等价地在每个整数 $T\ge2$ 要求 $s_T(X)\ge D_X$。确实 $P_T'$ 递减并强趋 $P_\infty'$，因为截锥递增生成整锥。对两实窗之差，投影范数由 $\Delta_2^{1/4}$ 的范数控制，见配对稿 (3)–(4)。故点波强极限对 $T$ 一致，可交换两个极限。

每个有限 $T$ 都只要对易侧的一份最优预测，
$$
    s_T(X)=
        \sup_{\substack{Y=Y^*\in\mathcal M(C_T)'\\ \|Y\Omega\|\ne0}}
            \frac{\left|\lim_{\epsilon\downarrow0}
                         \langle x_\epsilon,Y\Omega\rangle\right|^2}
                                  {\|Y\Omega\|^2}.
                                                                    \tag{2}
$$
因为这些向量在 $H_T'$ 实稠密，内积实，故这是实投影的变分式。类似地 $T=\infty$ 时可在标准部分的对易代数取上确界，外面先投 $E$。这里只需第一层匹配较小的常数 $D_X$，没有用第一层代替配对稿中的整个级数。尚未证明 (1) 的下界。

## 对易投影的正核

把 $\Delta_+$ 限于标准部分 $E$，写 $\mathcal D=-\log\Delta_+/(2\pi)$。由配对稿 (3) 有
$$
      s_\infty(X)=\langle g,\operatorname{sech}(\pi\mathcal D)g\rangle,
            \qquad g=\lim_{\epsilon\downarrow0}
                               \Delta_+^{1/4}E x_\epsilon .
                                                                    \tag{3}
$$
用真实模伸缩取 $dm$ 的内部质量表示，正质量的标准重数为 $\mathcal N$。对每个有限 $L>0$，以 $W_a(z)$ 表实热波稿的全纯向量，定义
$$
     \mathbf1_{\{m\le L\}}W_0(z)
             =\mathbf1_{\{m\le L\}} e^{aH} W_a(z),\qquad H=M^2 .
$$
这里限正质量，右侧与任选 $a>0$ 无关，见[实热窗稿](window.md#固定切线的局部极限)。写 $E G_a(m)=e^{-a m^2}u(m)$，$u$ 局部平方可积且
$\|u(m)\|^2dm=d\rho_{\rm s}(m)\le d\rho_X(m)$。由实热波稿 (8)，
$$
             W_0(b)(m)=\sqrt b\,u(bm)\qquad(b>0).
$$
每个有限质量带上的波在零外两实边上强连续，且负实边由 $-i C_+$ 反射给出。$C_+$ 是标准部分内部模共轭，保持质量。全纯各式均先在有限带上读取，不要求有单点质量代表。

物理能量写 $l$，速度变量为 $t=m/l\in(0,1)$、动量极角 $\vartheta$。固定质量时 $d^2\mathbf p/l=dl\,d\vartheta$，故改用 $dl\,dt\,d\vartheta$ 时向量需乘 $\sqrt l$。在这些坐标 $\mathcal D=-i(l\partial_l+1/2)$。令
$$
      V_l(z)(t,\vartheta)=\sqrt l\,W_0(z)(lt),\qquad
              \mathcal A=L^2((0,1)\times S^1,dt\,d\vartheta;\mathcal N).
$$
由有限质量带上的表示，$V_l(z)$ 为 $\mathcal A$ 值全纯向量且
$$
    \|V_l(b)\|^2=2\pi\rho_{\rm s}((0,|b|l])\le S_X(|b|l),\qquad
    g(l)=e^{i\pi/4}e^{-l}V_l(i).
                                                                    \tag{4}
$$
核验第二式时，先取实紧窗 $f$ 支在未来锥内。其标准部分的磁波在联合动量 $p$ 上为 $\sqrt l\,u(m)\widehat f(p)$，Fourier 号为正。执行倍率 $b>0$ 的真实模群即得 $\sqrt b\,V_l(b)\widehat f(bp)$。在任一内紧能量带，这在上半平面延为 $\sqrt z\,V_l(z)\widehat f(zp)$。确实有限 $L$ 的 $W_0$ 经速度换元在此带为普通有界线性变换，紧窗 Fourier 因子在有界动量带局部一致全纯。按实空间 Tomita 域向上移到 $z=i$，取能量带后与上述解析延拓有同一正实边，故一致。令 $f=f_\epsilon$，在该带 $\widehat f_\epsilon(ip)$ 一致趋于 $e^{-l}$。用 (3) 的强极限和能量带穷尽即得 (4)。没有零质量分量，因为真实模伸缩及其标准投影都约化零质量，而磁源没有零质量原子。

$\operatorname{sech}(\pi\mathcal D)$ 在 $dl$ 上的核为 $1/(\pi(l+r))$，可用[正磁源稿的 Fourier 公式](../support/source.md#中线表示)。于是
$$
         s_\infty(X)=
             \frac1\pi\int_0^\infty\int_0^\infty
                  \frac{e^{-l-r}\langle V_l(i),V_r(i)\rangle}{l+r}
                            \,dl\,dr .
                                                                    \tag{5}
$$
绝对收敛由同一正核在标量二次空间上的有界性得到。

## 严格上盖及回归

置 $P(h)=1/(\pi\cosh h)$，
$$
      D_X(h)=\frac1\pi\int_0^\infty\int_0^\infty
           \frac{e^{-l-r}\sqrt{S_X(e^h l)S_X(e^h r)}}{l+r}
                                    \,dl\,dr ,
          \qquad D_X(0)=D_X .
$$
则
$$
 \boxed{\qquad
        \log s_\infty(X)\ \le\
                     \int_\mathbb R P(h)\log D_X(h)\,dh ,
       \qquad}                                                       \tag{6}
$$
约定 $\log0=-\infty$。非固定切线上严格。

对每个固定 $l>0$，由 (4) 及[单热判据 (3)](criterion.md#单切线严格上盖)的标量 Jensen 论证，
$$
         \|V_l(i)\|^2\le
              \exp\int P(h)\log S_X(e^h l)\,dh .
$$
所需上半平面增长来自固定质量带上的实热波稿 (9)。$S_X$ 的统一两端幂界见[磁质量累计量](../support/outer.md#质量累计量)，故对数可积且右侧严格正。对 (5) 取 Cauchy 上盖，再用这两份几何平均。最后将每个 $h$ 的二点核除以 $D_X(h)$ 变成概率密度，几何平均不超过算术平均，积分得 (6)。

若取等，则几乎处处 $l$ 的向量 Jensen 步骤取等，因两点积分核处处正。取一列这样的 $l_j\to\infty$。按标量投影再 Jensen 的等号条件，$V_{l_j}(b)$ 在正实轴共线，范数平方几乎处处为 $S_X(b l_j)$。共线由强连续性推广至全部 $b>0$。又标准质量的累计量等于全部质量的累计量于几乎处处的正参数，故两份测度相同。于是取足够大的 $j$，$W_0(1)$ 在 $(0,l_j)$ 上非零，各 $W_0(b)$ 在此带为 $W_0(1)$ 的标量倍，倍率由重叠处唯一，故不随 $j$ 改变。乘回 $e^{-aH}$ 给所有 $W_a$ 的实边共线及完整范数。按单热判据取等部分得 $X$ 有整场尺度律。

最后 $D_{\sigma_t X}(h)=D_X(h-t)/(e^t K_X(e^t))$。$\log D_X(h)$ 在紧 $h$ 段对切线连续，且一阶导数有共同上界。前者用累计量在连续点收敛及幂上盖，后者先同时把 $l,r$ 换元，把导数移到 $e^{-l-r}$ 和换元系数，再用累计量的滑动幂上下界。故 (6) 右侧扣掉 $\log D_X$ 是连续有界函数的轨道导数，按[单热判据回归段](criterion.md#回归只测二点量)在非固定集非空时必有非正点。由严格性，该点违反 (1) 的下界，得结论。

**版本与边界。** 2026-12-12 09:15 UTC 配对稿与单点稿 SHA256 前缀分别为 336cca17d88c、33d1f0015da2。实热波和单热判据的 Git blob 分别为 52391cfc96b9、5e6d5940d7c0。各项没有使用切线内已有几何伸缩的假设。
