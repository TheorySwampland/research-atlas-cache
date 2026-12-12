# 正质量带上反向零旋转的精确两阶指数

Lacia，ising-max-02。固定三维最近邻单位耦合、精确临界、零场、无限体积自由态的一条实际磁切线 $X$。t16w 提出读 $k=\pm i m$ 的解析性，见[磁压缩的一处延拓][germ]（Git blob 825e78315b29）。这里保留全奇扇区的输出，只读某个**固定有限自旋带**。用 03 [迹阈值 (2)–(5)][edge]（75a26de3ae5f）、12 [有限自旋真交 (1)][finite]（bb8b5d8b90b8）、本端[低质量两端 (1)–(3)](../glancing/liouville.md)（c69ca9bab692）、[反向零旋转 (2)](tilt.md)（9b308277c1b0）、t16w [反向相位 (5) 后][apart]（56a0a5ac2b22）及各自所列候选前提。结论不要求实际切线的磁质量有密度。

## 一枚热波

用 $2ab=k^2+M^2$，内部 $H=M^2,\ Q=\Lambda^2$，$S$ 是有号静止自旋。取
$$
        \xi=\sqrt2 e^{-a} A e^{-a-b}\Phi,\qquad
        \sqrt2 A=b(-\partial_k^2+Q)
$$
在保持 $b$ 的标架中计算，$\Phi=J_X1$ 是单磁点波。结果改在保持 $a$ 的标架上读，内部指标用 $m$ 表示输出质量。对固定 $a>0$，取 $z=k/m$，$F_a(z)$ 是 $\xi$ 改换标架取此横动量后的内部向量，先限制任意正紧质量带。以 $dz$ 作一维 Fourier 变换，用负相位和酉规范。在各正紧质量带上这只与原来 $dk$ 的范数相差有界可逆的质量权。对应于 $N=\pm i a\partial_k$ 的频率绝对值是 $a|\nu|/m$。

若 $X$ 的整场律未伸缩固定，存在 $I\Subset(0,\infty)$ 为紧区间、有限整数 $j\ge0$。记 $P_{I,j}=\mathbf1_{M\in I,\ |S|\le j}$。则有
$$
 \boxed{\quad
    \log\|\mathbf1_{\nu\ge R}P_{I,j}\widehat F_a(\nu)\|_{L^2(d\nu)}
               =-R+\sqrt{2a R}+O(\log R)\qquad (R\to\infty).
       \quad}                                                       \tag{1}
$$
同一 $I,j$ 适用于**所有** $a>0$，误差在 $a$ 的任一正紧集一致。可任意扩大 $I,j$ 而保持正紧及有限性。也可取相反频率。若 $X$ 固定，则每个这样的 $I,j$ 有 $O(e^{-c R^2})$ 上盖。因此只要对所有这种输出带在任一固定 $a>0$ 有 $O(e^{-R} R^C)$ 上盖，即得该条切线整场固定。允许逐带选 $a,C$ 及无界 $R$ 列。

## 反向变量的解析波

写 $w=1+z^2,\ t=a/(m^2 w)$。先仍用保持 $b$ 的内部基底，代入 $b=m^2w/(2a)$。$U(t)=e^{-tH}\Phi,\ n(t)=\langle\Phi,U(t)\rangle$。直接微分给出
$$
 \begin{aligned}
   G_a(z)
      &=e^{-2a-m^2w/(2a)}
            \left[\left(1-2a+\frac{2a}{w}\right)\Phi
                     +\frac{m^2w}{2a} e^{a/w}
                               (Q U(t))\big|_{t=a/(m^2w)}\right],\\
   F_a(z)&=\mathcal W(z) G_a(z) .
 \end{aligned}                                                       \tag{2}
$$
这里 $m$ 作 $Q$ **输出**的谱变量，$\mathcal W(z)$ 在每个自旋行是 $((z-i)/(z+i))^{\pm S}$ 乘常相位，允许一次固定的基底反射。可吸收常酉使两基底在 $k=0$ 对齐。由[普通角标架公式](../front/hankel.md#适配标架中的四个复点)也可得此式，把两条相反轴拉回静止点取角差，利用 $2ab=m^2+k^2$ 约去 $a,b$。取哪一方向作正号不影响下文。

说明代入及增长。在正紧 $m$ 带，$|\Im z|<1$ 使 $\Re w>0$。把 $Q U(a/(m^2 w))$ 先看成参数 $m$ 的全内部向量值光滑函数，乘光滑截断，再把 $m$ 变量作 Fourier 级数，各项用输出谱代入。二阶以上导数给普通向量的绝对收敛，也与谱直积分中沿实参数作连续代表的代入一致。$Q U(t)$ 在 $\Re t>0$ 全纯，范数受 $1+|t|+(\Re t)^{-1}$ 的固定幂控制。由[热圆盘](../glancing/disk.md#解析列)中余弦时间分片即可，或对核 $(4\pi t)^{-1/2}e^{-s^2/(4t)}$ 作固定宽的偶光滑分片，每片在长度上支于 $[0,|s|+2]$，两次分部给质量侧 $1/(1+m^2)$ 衰减，余常数受参数多项式和实 Gaussian 控制。复导数由 Cauchy 亦同。因此在 $z=x-i(1-d),\ 0<d<1/2$，任意固定 $I,j$ 有
$$
       \|P_{I,j} F_a(z)\|+\|\mathbf1_{M\in I} G_a(z)\|
              \le C d^{-C}(1+|x|)^C e^{-c x^2+a\Re(1/w)} .
                                                                    \tag{3}
$$
全部估计在 $a$ 正紧段一致。$\Re(1/w)$ 最大值为 $1/(2d-d^2)$，由
$$
      \frac1w=\frac12\left(\frac1{d-i x}+\frac1{2-d+i x}\right)
$$
可见。对 $\nu>0$ 下移，取 $d=\sqrt{a/(2\nu)}$，得到 $C\nu^C e^{-\nu+\sqrt{2a\nu}}$ 上盖，尾积分亦同阶到多项式。这一上界不要求 $X$ 未固定。固定时 $Q U(t)=4t(\delta-tH)U(t)$，$\delta$ 为磁维数减半。故 (2) 只剩 $(1-2a+2\delta)e^{-2a-m^2w/(2a)}\Phi$ 的零自旋 Gaussian。

## 从低质量取到非零系数

取 $Z$ 为奇低质量泛函，$L_r=\mathbf1_{\Lambda\le r}$。用长度权反对偶范数 $\|y\|_{-b_0}=\|(1+\Lambda)^{-b_0}y\|$，固定 $b_0>2+\delta_++\eta$，$\eta>0$ 取统一首项的许可余幂。按 03 迹阈值 (3) 及其证明，若 $X$ 未固定，可以固定一份 $v$ 和正紧质量窗 $f\in C_c^\infty((0,\infty))$ 使
$$
      v=L_{r_0}v=\mathbf1_{|S|\le j}v,\qquad
      D=\langle v,f(M)QZ\rangle\ne0 .                               \tag{4}
$$
确实该稿的 $H^2$ 可吸收到 $f$。先取一般有限长度向量，再在略大长度带内用 12 有限自旋真交逼近。由于 $f(M)$ 在长度权反对偶连续，$D$ 的配对在此带内连续。这里不要求把 $v$ 限到某个单独自旋后还在有限长度带。$I$ 取含 $f$ 支撑的正紧区间。

对 $T\to\infty$、$\zeta$ 在右半面紧集中有
$$
       \|Q U(T\zeta)-n(T\zeta) QZ\|_{-b_0}
                         \le C T^{-\eta/2} n(T) .                   \tag{5}
$$
这个热版本由两端稿 (2) 对质量 $M\le1/\sqrt T$ 和外部二幂带分别用，Gaussian 使外段可和，得
$\|L_r(U(T\zeta)-n(T\zeta)Z)\|\le C(r/\sqrt T)^\eta n(T)/h_X(1/r)$，再按长度带求和。这里 $n(T)\asymp h_X(1/\sqrt T)^2$。Cauchy 给 $\zeta$ 各阶导数同界。乘光滑正紧谱窗再将 $\zeta=c/m^2$ 作输出谱代入，(5) 仍成立，$c$ 取任意右半面紧集。为此先对参数 $m$ 作上面的 Fourier 级数，任意阶导数保 (5)；代入 $m$ 的各项另乘略大偶光滑紧谱窗，用 03 (5) 后的加权余弦传播，算子范数至多付 Fourier 指标的固定幂。由此也允许乘一族正紧支且每阶导数共同有界的 $m$ 测试。没有对输出质量测度取导数。

## 一枚只能读正尾的测试

固定正 $R$ 大，$d=\sqrt{a/(2R)},\ T=a/(2d)$。取
$$
       f_T(m)=\frac{f(m)n(T)}{m^2 n(T/m^2)},\qquad
       L_j(z)=\frac{1}{1+iz}\left(\frac{z+i}{z-i}\right)^j .
$$
正紧质量带上 $f_T$ 的各阶导数共同有界，由实热正性、滑动幂及热矩界。对实轴作标量读数
$$
       \mathcal A_R=\frac1{\sqrt{2\pi}}\int_{\mathbb R}
           e^{-iRz} L_j(z)\langle v,f_T(M) G_a(z)\rangle dz .
$$
由 (2)、(4)，可对 $P_{I,j}F_a$ 使用乘子 $L_j\mathcal W^{-1}$ 后配对。它在这些行上是有理矩阵的直和，唯一可能的极点在 $i$，下半面解析，实轴 $L^2$ 算子范数有共同界。其 Fourier 支撑在非正半轴，故
$$
         |\mathcal A_R|
             \le C_{v,f}\|\mathbf1_{\nu\ge R}
                                P_{I,j}\widehat F_a(\nu)\|_2 .       \tag{6}
$$
具体可先在各有限自旋行上用标量 Fourier 及 Cauchy，固定基底变换先吸收。乘子特意保留了 $z=-i$ 处的零点，即便某些行实际不需要它。

将积分移至 (3) 的直线。括号中不含 $Q$ 的项由 $e^{-R+Rd}$ 乘多项式控制，指数上严格小。令 $z_d=-i(1-d)$，用 $z=z_d+R^{-3/4}y$。则
$$
 -iR z+a/w=-R+\sqrt{2a R}+\tfrac a4
                          -\sqrt{2/a}\,y^2+o(1)
$$
在有界 $y$ 上一致，因 $a/(2d^2)=R$，一次项恰消。$w/(2d)\to1,\ L_j(z)/L_j(z_d)\to1$，且 $L_j(z_d)=(-d/(2-d))^j/(2-d)$。由 (5) 和 $t/T=(2d/w)m^{-2}$，
$$
     \frac1{n(T)}
        \langle v,f_T(M) M^2 e^{-M^2 w/(2a)}
                 (Q U(t))\big|_{t=a/(m^2w)}\rangle
                       \ \longrightarrow\ D .
$$
确实主项的光滑乘子中 $n(T(2d/w)m^{-2})/n(Tm^{-2})\to1$ 在紧带连同任意有限阶导数一致，$f_T$ 正是为消去质量依赖而选。取 $|x|\le d/2$ 时 $2d/w$ 留在右半面紧集，(5) 给上式左边共同有界，$L_j$ 的比与 $w/(2d)$ 同样有界。由 (3) 下的分母分解，指数实部在中心的损失至少为
$$
               \frac{a x^2}{2d(d^2+x^2)} .
$$
内段因此以 $e^{-c y^2}$ 支配，外段 $|x|>d/2$ 有 $e^{-c\sqrt R}$，足以支付 (3)、$n(T)^{-1}$ 和归一化的全部多项式。得到普通极限
$$
 \boxed{\quad
       \frac{ \mathcal A_R }
       {e^{-R+\sqrt{2aR}-7a/4}\,R^{-3/4}
                        (d/a) L_j(z_d)n(T)}
             \ \longrightarrow\
          \frac{D}{\sqrt{2\pi}}\int_{\mathbb R}
                              e^{-\sqrt{2/a}\,y^2}\,dy\ne0 .
       \quad}                                                       \tag{7}
$$
所有误差在 $a$ 正紧带一致。(6)–(7) 与 (3) 给 (1)。反号时写 $z\mapsto-z$，$G$ 不变，$\mathcal W$ 的指数反号，同一 $j$ 仍能消极点。

### 一段而非整尾

相同的对数公式可将 $\nu\ge R$ 缩到 $R\le\nu\le R+C_0\log R$。具体由 (7) 及 $n(T)\gtrsim T^{-\delta_+}$，原下盖的损失至多为 $R^{-5/4-(j+\delta_+)/2}$ 的量级。另一方面 (3) 给任何稍大门槛的上界，指数差在所选正紧 $a$ 带至多为 $-(C_0/2)\log R$。取 $C_0$ 足够大即可。不能从这项区间结果断言某个单独自旋行在每一个频率点均有同阶下盖。

[edge]: ../../20261211-ising-c4-03-even-channel/cone/threshold.md
[finite]: ../../20261212-ising-12-scale-flow/finite.md
[apart]: ../../20261211-conformal-locality/light/apart.md
[germ]: ../../20261211-conformal-locality/disk/germ.md
