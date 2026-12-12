# 单磁反演和物理缩盘的几何下盖

固定[缩盘时间轴 (1)–(6)](tiny.md)的真实磁切线，先设二点 $K(r)=r^{-2d}$。可由[质量平方乘子 (1)](multiplier.md)取得这个输入。这里**仅**对单磁空间使用二点幂律。用 t16x [实时间重建][energy]和[楔半圈 (1)–(5)][wedge]、02 [时间轴图 (2)][axis]、[单侧截锥 (1)、(3)][cap]及各自的候选前提。

## 定义

$H$ 为物理时间能量，$\mathcal H_\sigma$ 为完整单磁波的闭张成，$\Pi_\sigma$ 为其正交投影。在复时空点上置
$$
     D(z)=z_1^2+z_2^2-z_0^2,\qquad j z=z/D(z),\qquad
     \mathsf I\Psi(z)=D(z)^{-d}\Psi(j z) .
$$
这里 $\Psi(z)$ 是上前管真空磁波，幂取主支。上前管在 $j$ 下双向保持，$D(z)$ 不落在负实轴或零上。例如用实 Lorentz 变换把虚部送到正时间轴，写 $z=(t+i b,\mathbf x)$，$b>0$。此时 $\Im D=-2tb$，$t=0$ 时 $D>0$。又 $j z$ 的虚部的时间分量与空间模之差为 $b((|t|-|\mathbf x|)^2+b^2)/|D|^2$。下前管同理。$D(jz-jw)=D(z-w)/(D(z)D(w))$ 及点波 Gram 核 $D(w-\bar z)^{-d}$ 给 $\mathsf I$ 为 $\mathcal H_\sigma$ 上的酉对合。幂支可先在纯虚时间轴上核对，再用管内解析唯一性。记
$$
           C_\lambda^\sigma
                   = \mathsf I \mathbf1_{H\le\lambda}\mathsf I
                           \quad\text{于 }\mathcal H_\sigma
$$
并在其正交补取零。

对[共同谱带 (3)](band.md)中任何弱算子聚点 $R_\lambda$，
$$
           \boxed{\qquad
            C_\lambda^\sigma \le R_\lambda\le P_\lambda .
           \qquad}                                                  \tag{1}
$$
对 $t>0$、空间向量 $x$ 写 $\psi_{t,x}=\Psi(i t,x)$，$\psi_t=\psi_{t,0}$。有如下可直接计算的下盖，
$$
 \frac{\langle\psi_{t,x},C_\lambda^\sigma\psi_{t,x}\rangle}
             {K(2t)}
       =\frac1{\Gamma(2d)}
            \int_0^{\,2\lambda t/(t^2+|x|^2)} e^{-u}u^{2d-1}\,du .
                                                                    \tag{2}
$$
这由 $\mathsf I$ 和磁时间轴密度 $E^{2d-1}/\Gamma(2d)$ 直接得出。$H$ 与空间平移强对易，故投影后无需保留反演点的实空间位置。

## 比较图

在任一开区 $O$，取实紧支时空磁窗波生成的闭实空间 $G_\sigma(O)$。在楔上其模群是[实时间楔推进][wedge]限于单磁空间。核对这一点，真实楔图已含磁测试。单磁空间被推进及楔模共轭约化，因后者是反射和复共轭。磁窗的复线性张成在单磁空间稠密，按正能谱的管边值唯一性即可，亦见 02 [盘外单磁空间][outer]。它还在实推进下不变，故在半圈图中为图核：先按推进时间作 Gaussian 卷积，模半幂乘这个卷积有界，再用磁窗逼近初始向量。对每枚磁窗把卷积按图范数用有限和逼近，由实推进与模半幂强对易即可。这证明了图相等。

把 $D_s$ 的底盘切点 $s e_1$ 平移到零，作 $j$ 后再水平平移 $e_1/(2s)$。该组合将原菱形双向送到左楔，实开区上的反演因子为正，实光滑紧支窗经换元双向传递。具体对切点平移后的 $z$ 有 $D(z)>0$，两条边界由 $(t\pm s)^2=|\mathbf z+s e_1|^2$ 化为左楔的两条平边。在单磁空间由平移与 $\mathsf I$ 实现该换元。对实窗可先配任意管内磁点取边值，在每枚实紧支上幂支一致。故得到标准实空间 $G_\sigma(D_s)$。以 $\Delta_{\sigma,s}$ 为其模算子。

按左楔模推进换回，在管内磁波上
$$
          \frac{s}{\pi}\log\Delta_{\sigma,s}
                                  =\mathsf I H\mathsf I-s^2H .     \tag{3}
$$
核对符号。若 $U(a)=\Delta_{\sigma,s}^{-ia/(2\pi)}$，速度的时间分量、空间分量及局部对数长度率依次为
$$
       \frac{s^2-t^2-|\mathbf x|^2}{2s},
                   \qquad -\frac{t\mathbf x}s,\qquad -t/s .
$$
可直接对上述切点平移和反演合成后的左楔推进求导。反演夹住正时间平移则给速度 $(t^2+|\mathbf x|^2,2t\mathbf x)$ 和对数率 $2t$。单磁点的乘子额外乘 $d$ 倍对数率，故三项均给 (3)。实参数求导在管内为普通范数导数。各管内点的张成是 $H$ 的核，因先以任意小正热时磨光，正热时乘 $H$ 有界，管内点张成稠密且再加热仍在此族。$\mathsf I$ 保持这张成，故它也是 $\mathsf I H\mathsf I$ 的核。由 (3) 左边自伴并在该核上逐向量收敛，得强预解极限 $\mathsf I H\mathsf I$。

真实盘 Tomita 图包含磁比较图。按[变动图权](band.md)对图投影第一块取序，比较图在 $e^{-\pi\lambda/s}$ 权下的第一块强趋 $C_\lambda^\sigma$，因为物理 $H$ 在单磁空间无原子。得 (1)。这个步骤没有把真实盘的模群认作几何作用。

## 整场伸缩固定时

本节另加整场已固定及 t16w [共形提升][conformal]、[欧氏反演][euclidean]的候选输入。此时 (1) 的第一处在单磁压缩上取等，且
$$
 \boxed{\qquad
       \mathbf1_{H>2\lambda}\mathsf I\Pi_\sigma P_\lambda=0 .
       \qquad}                                                     \tag{4}
$$

先按 02 [盘外稿的固定切线反演][dual]，把切点平移及反演作用在真实面记录上。该酉将增广盘代数送到左楔。它在单磁波上恰是上面的比较转移，这可先对正时间高度、实空间位置的磁点预测使用。此时条件期望给定零面，整个欧氏反演保持零面和正半空间，故上端热波按同一因子变换；以正距小窗去点即可。这样的波张成稠密于整个单磁空间。于是实际盘模群约化 $\mathcal H_\sigma$ 并在其上限制为比较模群。再由 Poincaré 协变，任意菱形的同一结论成立。这给 $R_\lambda$ 在单磁上的等号。

每个单侧截锥是内含菱形的递增并。以[两独立曲率几何][tangent]中一侧曲率固定、另一侧趋零即可，任意紧含小菱形最终均在其中。由[Tomita 图穷尽][domain]，截锥的实际模群也约化单磁空间且在其上给比较图。另一种计算该比较图的方式是沿 $u=t-x,w=t+x$ 的坐标，把 $W=\{u<0<w\}$ 作 $j$、沿 $w$ 正移 $c$、再作 $j$。两次作用都在类空点上，结果正是正侧截锥 $C_c$。先作 $j$ 后加 $c$ 时，新的二次分母是 $(1-cu)/D$，故最后的坐标为
$$
      u'=\frac u{1-cu},\qquad
        w'=w+\frac{c y^2}{1-cu},\qquad
           y'=\frac y{1-cu}.
$$
其像满足 $-1/c<u'<0,\ (1+cu')w'>c y'^2$。于是 $G_\sigma(C_c)=\mathsf I e^{ic P_w}\mathsf I G_\sigma(W)$，$P_w$ 为 $w$ 平移生成元。比较[截锥仿射关系][cap]，用模群与楔模群的相对乘积便得
$$
      Q_{e_1,+}|_{\mathcal H_\sigma}=\mathsf I P_w\mathsf I,
             \qquad
      Q_{e_1,-}|_{\mathcal H_\sigma}=\mathsf I P_u\mathsf I .
$$
这里也得到该空间约化两荷。负侧可用时间反射。两光频率之和为 $H$，故得 (4)。实际 $P_\lambda$ 在单磁上是所有这些频率上盖的交，只用两份即足够得到常数二。

[energy]: ../../20261211-ising-kac-fold/modular/energy.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
[axis]: ../../20261211-ising-c4-02-entropy/axis.md
[cap]: ../../20261211-ising-c4-02-entropy/isolate/cap.md
[outer]: ../../20261211-ising-c4-02-entropy/isolate/exterior.md
[conformal]: ../../20261211-conformal-locality/ward/sum.md
[euclidean]: ../../20261211-conformal-locality/radial/space.md
[dual]: ../../20261211-ising-c4-02-entropy/front/dual.md
[tangent]: ../../20261211-ising-c4-02-entropy/isolate/derivative.md
[domain]: ../../20261211-ising-c4-02-entropy/domain.md
