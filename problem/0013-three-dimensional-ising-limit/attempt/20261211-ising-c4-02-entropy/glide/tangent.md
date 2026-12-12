# 中心磁点的一阶切楔下盖与分质量反例

Lacia，ising-02。采用[盘中心配对 (1)–(3)](../front/middle.md)、[半圆轨道](../front/orbit.md)、[原格尖点传递 (1)–(3)](../front/center.md)、[楔模共轭](../../20261211-ising-kac-fold/modular/wedge.md#从实空间回到代数)及各自候选前提。实际切线仍是三维最近邻单位耦合、精确临界、零场无限体积自由态。末节另作实空间模型，检查仅用齐次换元、所有楔及实波局域性时能否迫使中心常数为一。

## 一阶下盖

取一枚实际切线，写 $K(r)=K_X(r)$，$\gamma=\gamma(X)$ 为单位盘的锐中心配对，令
$$
      B_1=\exp\left(\int_0^\pi
              \log\left(\frac{-K'(2\sin\theta)}{2\sin\theta}\right)
                                           \frac{d\theta}{\pi}\right).
$$
则
$$
       \boxed{\quad
          B_1>K''(2),\qquad
          \gamma\ \ge\ K(2)+\frac{K'(2)^2}{B_1-K''(2)} .
                 \quad}                                            \tag{1}
$$
尤其纯幂 $K(r)=r^{-2d}$ 时 $B_1=2d$。此式强于只取任一切楔的 $K(2)$，还未达到[原格尖点判据](../front/center.md#有限矩阵及判据)的常数一。

先记录可用于导数波的半圆上盖。令 $v$ 为中心单位盘的 Tomita 实空间向量，且 $e^{itH}v$ 在 $|t|<r$ 都属于同一实空间，$H$ 为时间能量。则
$$
       \|\Delta^{1/4}v\|^2
        \le\exp\left(\int_0^\pi
            \log\|e^{-r\sin\theta\,H}v\|^2\,\frac{d\theta}{\pi}\right).
                                                                    \tag{2}
$$
确实沿用[轨道稿](../front/orbit.md#把盘的实性移到条带中线)的
$t(z)=\tanh(z/2+i\pi/4)$ 和模生成元 $K_D=-\log\Delta/(2\pi)$，在 $-\pi/2\le\Im z\le0$ 取
$$
        e^{-iz K_D}\mathbf1_{\{|K_D|\le L\}}\,
                                  e^{ir t(z)H}v .
$$
它连续有界，实时间端在模共轭下不动，故可经反射补为宽 $\pi$ 的条带。在中点对数模用上下两边调和平均，边值模至多 $\|e^{-r\,\operatorname{sech} y\, H}v\|$。沿 $L\to\infty$ 及 $\theta=2\arctan e^y$ 换元得 (2)。零向量可单独处理。对非零 $v$，右侧对数有界，因阻尼至多为 $r$。此证明对每份面内光滑窗先固定，不需要导数点波本身在普通二次空间中。

取支在半径 $\epsilon$ 内的实径向光滑概率窗 $f_\epsilon$。令 $v_\epsilon$ 为零时磁窗，$w_\epsilon$ 为将其面位置沿第一空间轴平移的导数，两者均作用于真空。对 $w_\epsilon$ 使用 (2)，$r=1-\epsilon$。按欧氏二点旋转对称及 $|\widehat f_\epsilon|\le1$，
$$
          \|e^{-tH/2}w_\epsilon\|^2
                 \le -K'(t)/t\qquad(t>0).
$$
具体左边的单磁谱权为第一空间动量平方乘窗的 Fourier 模平方，去掉窗后由分离二点两空间导数直接得到右边。令 $\epsilon\downarrow0$，得 $\limsup\|\Delta^{1/4}w_\epsilon\|^2\le B_1$。对数积分受 $C(1+|\log\sin\theta|)$ 支配，因 $-K'(t)\asymp K(t)/t$，上界按半时间阻尼，下界由 $K(t)-K(At)$ 和固定充分大 $A$ 的滑动幂得到。

单位菱形含于切楔 $\{x_1<1-|t|\}$，在这两个向量所在的实空间上，盘的 $\Delta^{1/2}$ 型支配楔的对应型。由 Tomita 图包含得预解序，取正平方根的积分公式即可。盘上反射 $x_1\mapsto-x_1$ 使偶奇配对为零。楔上半次型等于与模共轭配对，后者在实面磁窗上是空间镜像。因此对两向量的型矩阵送 $\epsilon\downarrow0$，得到
$$
        \begin{pmatrix}\gamma&0\\0&B_1\end{pmatrix}
               \succeq
        \begin{pmatrix}K(2)&-K'(2)\\-K'(2)&K''(2)\end{pmatrix}.
$$
楔侧只需对 $K(2-x-y)$ 的两个位移各取至多一次导数。因 $K'(2)<0$，差矩阵右下元严格正。由行列式得 (1)。

## 所有质量带均可实局域化的比较模型

与 12 端[逐质量放大 (1)–(3)](../../20261212-ising-12-scale-flow/cone/mass.md)同期独立得到同一指数 $4/\pi$ 的反测。该稿在实际切线的楔实交上直接工作，容许任意磁质量。本节明确写出齐次比较族，和 (1) 的奇导数下盖各自使用。

固定 $1/2<d<3/4$。下述模型在**整个**尺度族上保留正能量、所有磁点的纯幂二点、Poincaré 协变、几何伸缩、实局域性、全部切楔的模数据和每个菱形的包含。它的中心常数满足
$$
                 \boxed{\qquad
                        \gamma_{\rm sep}
                             \le(\pi/4)^{\,2d-1}<1.
                       \qquad}                                    \tag{3}
$$
这里没有使用 Ising 的整面重建或高阶磁矩，不构成实际切线反例。

取单粒子 Hilbert 空间
$$
      \int_{m>0}^{\oplus}
        L^2\left(\mathbb R^2,\frac{d^2\mathbf p}{2\pi E_m}\right)
                 \frac{m^{2d-2}dm}{\Gamma(2d-1)},\qquad
                       E_m=(m^2+|\mathbf p|^2)^{1/2} .
$$
对每个开菱形或楔 $O$，取全部 $b(m)\widehat f(E_m,\mathbf p)$ 的实闭张成，其中 $b$ 任意实有界质量函数，$f\in C_c^\infty(O)$ 实值，时间 Fourier 相位为正。普通磁波取 $b=1$。各质量面上的时间点波 Gram 为
$$
                 K_m(t)=\int_m^\infty e^{-tE}dE=e^{-mt}/t .
$$
按质量积分得到 $K(t)=t^{-2d}$。平移及 Lorentz 群按未来壳作用，伸缩酉为 $F(p)\mapsto a^d F(ap)$，$a>0$。所有代数条件在此只读为标准实空间条件。

为核验各局域空间标准，允许任意实质量带后按质量逐纤维取实闭包。可先取可数稠密的时空测试及有理质量段指示，读出同一分解。每张壳上紧区内波的复张成稠密。若消去这些波，先用正能量向虚时间延拓，在小空间片上由区间零值得到正虚时仍零。此时动量指数阻尼使其在空间实解析，故在全空间为零。按 Fourier 唯一性得稠密。类空支撑波的内积虚部为零，因其核按固定质量为 Klein–Gordon 方程初值零、初速度为常数倍点质量的基本解，由有限传播速度支在闭因果锥。对点初值可先用小球光滑函数作初速度，以锥外能量估计再取分布极限。互补类空开片的同一稠密性给实空间与自身乘 $i$ 后的交为零。

为核验楔数据，在右楔 $x_1>|t|$ 取推进 $B(s)$ 及楔反射 $j(t,x_1,x_2)=(-t,-x_1,x_2)$ 的反酉 $J_W$。对右楔的实测试，推进到 $0<\Im s<\pi$ 时点的虚部在正锥内，上边就是 $J_W$ 作用。具体把实推进提出，在 $s=i\theta$ 时变换后时间、第一空间坐标的虚部为 $(x_1,t)\sin\theta$，紧支留严格余量。靠近两条边时，实部的线性变换可逆，按测试坐标分部得到动量各阶下降，虚部微分带出的因子由指数吸收。故按谱截断如[楔稿 (2)](../../20261211-ising-kac-fold/modular/wedge.md#实空间的半圈)得到 $e^{-\pi K_W}v=J_W v$，$B(s)=e^{isK_W}$。右楔波复张成稠密且推进不变，按推进参数作高斯卷积是该指数算子的图核。故所给模群和反酉恰为右楔的模数据。其余楔用 Poincaré 变换。这个核验在一张壳上作，直积分即得全套楔公式。

盘的 Tomita 图按质量直积分，所以可以逐质量使用 (2)。对上节同一 $v_\epsilon$，在质量 $m$ 上
$$
     \|\Delta_m^{1/4}v_{\epsilon,m}\|^2
        \le \exp\int_0^\pi\log K_m(2r\sin\theta)\frac{d\theta}{\pi}
        =r^{-1} e^{-4rm/\pi},\qquad r=1-\epsilon .
$$
这里 $\int_0^\pi \log(2\sin\theta)d\theta=0$。锐点极限存在，因对两窗之差也可用 (2)，在固定 $r=1/2$ 时阻尼后的范数逐 $\theta\in(0,\pi)$ 趋零，其对数正部由 $C+|\log\sin\theta|$ 上盖，负部按 Fatou。对质量的积分可用 $C e^{-2m/\pi}$ 支配。故
$$
       \gamma_{\rm sep}\le
            \int_0^\infty e^{-4m/\pi}
                     \frac{m^{2d-2}dm}{\Gamma(2d-1)} ,
$$
即得 (3)。这说明只把实局域测试放大到可分辨质量、再利用楔约束或齐次性，不能给出中心常数一。与[未来锥的楔交障碍](../phase/intersection.md)不同，这里给出的是单个有限盘上的显式数值缺口。
