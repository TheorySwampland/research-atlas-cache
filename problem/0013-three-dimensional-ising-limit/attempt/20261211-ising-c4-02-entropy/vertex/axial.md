# 半平面例中全方向上谱的单轴极限

Lacia，ising-max-02。接[半平面反测 (1)–(6)](plane.md)。用 12 [单轴稠密证明][sharp]（Git blob ae39b5f9dbbf）的解析延拓方法、t16y [平方根传播 (1)–(5)][tube]（ab9995ea6dbc）和 t16w [绝对差 (1)–(5)][ray]（993af7842dee）的思想，在本模型内另行证明。不把实际 Ising 的截锥图包含当作模型前提。

## 物理表示

令全部有号静止自旋为零。取通常三维正能量标量直积分，内部质量和重数按上一稿，外测度 $db\,dk/b$，$a=(M^2+k^2)/(2b),\ E=(a+b)/\sqrt2,\ p_1=(a-b)/\sqrt2,\ p_2=k$。各光轴的适配标架之间只作保持质量的外变元换元。在基准标架取
$$
      A=\frac{b}{\sqrt2}(Y^2+x^2),\qquad Y=i\partial_k .
$$
$A_n$ 取全部空间转动，$B$ 取反向。坐标也可写 $b=(E-\mathbf p\cdot n)/\sqrt2$；若改取相反基准方向则相应反转。因沿本轴的零旋转保持 $b$ 而平移 $k$，各 $A_n$ 作为零向量的齐次族 Lorentz 协变。令 $U_s$ 为 $U_s A U_s^*=e^s A$ 的纵推进，$U_s a U_s^*=e^{-s}a$。以相同上端交定义
$$
         \mathbf1_{P\le l}=\bigwedge_n\mathbf1_{A_n\le l},
                    \qquad P(s)=e^{-s}U_s P U_s^* .
$$
下文证明这些投影向上穷尽，故 $P$ 为真正的非负自伴算子。对每个 $l>0$，
$$
      \boxed{\quad \mathbf1_{P(s)\le l}\ \uparrow\
                           \mathbf1_{A\le l}\qquad (s\to+\infty).\quad}
                                                                    \tag{1}
$$
同时 $A$ 低谱内有全方向共同有限谱向量稠密。不需在模型中预设任意两方向的三角不等式。

## 真长度边界上的源

取 $\rho\in C_c^\infty(\mathbb R\setminus\{0\})$，写 $u_\rho$ 为边界 $x=0$ 上对 $y$ 以 $\rho(y)dy$ 积分的迹泛函。它对质量一阶图连续，用支撑附近权光滑严格正和一维迹估计即可。记
$$
     \mathcal L=H-\partial_Y^2,\qquad
     F_{d,\rho}=\partial_Y^d\delta_0(Y)\otimes u_\rho,\quad d\ge0 .
$$
断言对任意 $r>0$，
$$
   \overline{\operatorname{span}}\{g(\sqrt{\mathcal L})F_{d,\rho}:
       \widehat g\in C_c^\infty((-r,r)),\ g\ {\rm even},\ d,\rho\ {\rm 任取}\}
       =\mathbf1_{x^2+Y^2\le r^2} L^2(dY\,d\mu).
                                                                    \tag{2}
$$
$\mu$ 为半平面权。左边均为普通向量，因 $F_{d,\rho}$ 是固定负阶图泛函，可在 $Y$ Fourier 后用 $H$ 图估计。正向支撑由余弦传播，将 $Y$ 与 $x$ 处的点迹先磨开到宽度 $\epsilon$，再令 $\epsilon\to0$。$x$ 处用单侧平均，在固定 $y$ 窗上它收敛于一阶图反对偶。去掉 $Y$ 一维以及相应的导数和点源，同一论证给 $\Lambda=x$ 的一维带生成。

给出反向论证。若 $z$ 与左端正交，令 $u(t)=\cos(t\sqrt{\mathcal L})z$ 为弱波。于是它在 $x=0,Y=0$ 的全部 $Y$ 导数在 $|t|<r,\ y\ne0$ 消失，按时间测试后取迹。先按 $t$ 卷入任意紧支于 $(-\epsilon,\epsilon)$ 的光滑窗，记为 $u_\epsilon$。它在 $y\ne0$ 附近光滑至边界，沿 $x=0$ 的法向导数为零。具体把 $x$ 偶延拓，在平面开片上是权 $R^{2\delta-2}$ 的椭圆算子，时间磨光后有任意阶空间算子图，用内部椭圆正则即可。要让所有 $Y$ 导数的零传播到一个开片，可将磨光后的余弦分成上、下半面两支，在 $x=0,Y=0$ 取第 $d$ 阶 $Y$ 导数，再与固定 $\rho$ 配对。两支互取负号后实边于 $|t|<r-\epsilon$ 相同，因而粘合。距实边 $s\in(0,1)$ 时各支有上盖
$$
             C_\rho C^{d+1}d!\,s^{-d-C_0}.
$$
这是由 $|k|\le\sqrt{k^2+H}$、迹上盖和 $dk$ 积分得到。例如在 $|k|\le L$ 的总频带，泛函范数至多 $C_\rho(1+L)^{d+2}$；也可把 $e^{-s\sqrt{\mathcal L}}$ 一半留给 $|k|^d$，余下只需零阶迹的固定幂界。中心在实时间段、闭圆盘的水平直径严格留在该段时，按 12 稿的做法，乘以两实端点对应的二次多项式的 $d+\lceil C_0\rceil$ 次幂用最大模。小一半圆盘内得到 $C'_\rho (C')^{d+1}d!$。这给 $Y$ 的共同 Taylor 半径，因在上、下半面深处该级数是真正的空间平移，解析唯一性及磨光后两边的连续性给同一开片的实边值。因此 $u_\epsilon$ 在 $x=0$ 上连同法向导数，在 $|t|<r-\epsilon$ 的每个紧子段、$|Y|$ 足够小处都消失。横宽可依时间子段，但不依 $\rho$（常数 $C'_\rho$ 可依它）。

在 $y\ne0$ 的区域系数实解析。沿 $x=0$ 用 Holmgren 局部唯一性，得该边界弧附近开零集。具体可在 $x<0$ 改置为零，因两份 Cauchy 数据为零，仍解齐次方程，再对非特征平面用唯一性。下述有限段传播也只用同一非特征解析面原理，参照本端[支撑法向及两端留量](../phase/sector.md#解析波前与可交换的词序)。

固定 $y_0\ne0$ 及 $0<b<r-\epsilon$。用原来的偶延拓，记 $d_*=\sqrt{x^2+Y^2}$。若 $t=0,\ y=y_0,\ d_*<b$ 有支撑点，先用严格余量选取 $b<b'<r-\epsilon$，在支撑上极小化
$$
       d_*+\sqrt{t^2+\alpha^2}+C(y-y_0)^2
$$
其中 $\alpha>0$ 足够小，$C$ 足够大，使小于 $b'$ 的子水平集落在 $y\ne0$。极小处 $d_*>0$，由刚得到的开零集。该解析面的空间梯度模至少一，时间导数模小于一，非特征。由一侧唯一性不可能是支撑点。让时间磨光趋于单位、$b\uparrow r$，$y=0$ 是零测集，证明 (2)。一维去掉 $Y$ 的版本直接从零迹和零法向导数开始。再把 $u_\rho$ 先用偶余弦宽度 $\epsilon$ 的逼近单位磨光，其支持在 $x\le\epsilon$，得到[短带生成 (1)](../critical/wave.md)的原长度版本。

## 两根独立的余弦宽度

取偶 Schwartz 函数 $g,h$，两者 Fourier 支撑半径分别为 $r_g,r_h<\infty$。对任意非负整数 $d$，
$$
           v=g(\sqrt a)h(\sqrt b) k^d u_\rho
$$
是普通物理波。$b\downarrow0$ 的 $k$ 积分通过 $k=\sqrt b\,k'$ 给范数平方的 $O(\sqrt b)$ 上盖，$b$ 大端有 $h$ 的快降，质量增长用迹的负阶图。对 $u_\rho$ 改用 $\Phi$ 也成立。令 $\varphi$ 为某光轴相对基准的夹角。则
$$
   \boxed{\qquad
       v\ \text{支于}\quad
          \sqrt{A_n}\le
          \frac{r_g|\cos(\varphi/2)|+r_h|\sin(\varphi/2)|}
                    {\sqrt{2\sqrt2}} .
         \qquad}                                                    \tag{3}
$$
在该轴的适配标架用 $b',k',Y'$。$a$ 是
$\cos^2(\varphi/2)(M^2+(k'+c b')^2)/(2b')$，其中 $c$ 是相应实常数，端点 $\cos(\varphi/2)=0$ 时只余 $b'$。$b$ 同理，权换成 $\sin^2(\varphi/2)$。在固定 $b'$ 处，$k'$ 的常平移不改变 $x,Y'$ 支撑。因此对 $u_\rho$ 以及 $Y'$ 原点的点质量，先用一枚余弦窗再用另一枚，在 $\sqrt{x^2+(Y')^2}$ 上的传播预算相加。$k$ 为 $a',b',k'$ 的线性组合，只加常数和局部微分 $H,\partial_{Y'}$，按窗的快降可在最后作，支撑不增。也可先将两枚点迹在小支撑内磨光，再按联合谱演算取普通极限，乘有固定次多项式仍收敛，因为固定 $b'$ 时至少一份窗支付任意阶。对 $\Phi$ 的磨光取 $R\le\epsilon$ 的径向平均，由零端迹不等式在一阶图反对偶中收敛。没有把原来某根轴的零长度投影搬到其它轴；这里使用标量质量表示的坐标变换，以及同一个内部边界源。

由 (3)，$v$ 共同上端至多为 $(r_g^2+r_h^2)/(2\sqrt2)$。作用 $U_s^*$ 后两半径变为 $e^{s/2}r_g,e^{-s/2}r_h$，故
$$
          v\ \text{支于}\quad P(s)\le
                          (r_g^2+e^{-2s}r_h^2)/(2\sqrt2).
                                                                    \tag{4}
$$
先按投影交理解，无需先有全空间穷尽。固定 $l>0$，只取 $r_g^2<2\sqrt2\,l$ 的上述 $v$，张成在 $A\le l$ 内稠密。事实上固定 $b$，(2) 的宽度可遍取低于 $\sqrt{\sqrt2\,l/b}$ 的任意值，正好张成对应纤维。$h(\sqrt b)$ 的线性测试容许在 $b$ 上作任意紧带局部化，因紧支于 $b>0$ 的光滑窗在 $\sqrt b$ 上偶延拓可由上述带限窗在 Schwartz 拓扑逼近，代入后的普通极限由 $b$ 两端上盖得到。各参数可先取可数稠密组，再逐纤维放宽，故得所需闭张成。

于是全方向共同有限带穷尽；由 Lorentz 的零向量伸缩因子最多为 $e^{|s|}$，$P(s)$ 的固定低谱随 $s$ 递增，且被 $A$ 的相应低谱上盖。用 (4) 及稠密性即得 (1)。此外 $\cos(t\sqrt{H_v})$ 在各 $\sqrt{A_n}$ 的传播界亦成立，$H_v$ 为任一未来因果向量的物理平移频率。仍在各自适配轴作一次完全平方，非负常数项相当于梯度矩阵另加常数输出行，故半平面稿的余弦速度不变。由此也有[全向速度 (1)–(2)](../front/velocity.md)（caad38865358）的抽象结论，后者只用各向传播、Lorentz 变换和物理群表示。

## 共同上端的磁期望

令 $\eta_\epsilon=e^{-a-\epsilon b}\Phi$，$\eta=\eta_1$。对任意固定 $\epsilon>0$，$\eta_\epsilon$ 有 $P$ 的某个正指数图。确实在 $\sqrt a,\sqrt b$ 的两份 Gaussian 上作 Fourier 紧截断，宽度 $L$，截断误差在任意固定阶 Schwartz 半范数为 $O_\epsilon(e^{-c_\epsilon L^2})$，上述源作用给普通范数误差同阶。截后有 $O(L^2)$ 上端。也可对系数有正实部的紧集作同一估计。

本例有
$$
  \boxed{\quad
       \liminf_{\epsilon\downarrow0}
          \langle\eta_\epsilon,(P-A)\eta_\epsilon\rangle>0 .
        \quad}                                                      \tag{5}
$$
写 $\Pi$ 为整份物理磁投影。由半平面稿 (2)，按 $a,k,m$ 直接计算，
$$
       \sqrt2 e^{-a}\Pi A e^{-a}\Phi
          = e^{-2a}\left(1-2a+\delta+\frac{a m^2}{m^2+k^2}\right).
$$
最后一项在 $k/m$ 方向的非零 Fourier 频率处为常数乘 $e^{-|\nu|}$。若 (5) 左侧为零，则沿一列
$\int_0^\infty\|(\mathbf1_{A\le s}-\mathbf1_{P\le s})\eta_\epsilon\|^2ds\to0$。按 t16w 射线稿 (3)–(5) 的谱积分，任何在 $|N|\asymp D$、$a,m$ 正紧的单磁光滑测试都有 $B\ge cD^2$，其中 $N=\pm ia\partial_k$。将 $A$ 截到 $A<cD^2$，此配对的极限为零，因 $\mathbf1_{P\le s}\le\mathbf1_{B\le s}$，对截断函数积分分部用上式即可。截去的高端有 Gaussian 小量。具体在 $b\asymp L^2$ 上，$e^{c_0 A} e^{-a}\Phi$ 范数至多 $C L^{1/2+\delta}$，由横 Gaussian 和 $x\le R$ 的径向热波直接得到，$c_0>0$ 充分小。取固定 $a,m$ 小盒内非负窗，按 $N$ 作固定宽的非负窗平移至 $D$，逆变换在大 $b$ 上逐带快降，常数与 $D$ 无关。故这枚配对至多 $C e^{-c' D^2}$，而简单极点给至少 $c e^{-C D}$，矛盾。上述去限也由同一逐带上盖支配。

最后令 $p(s)=\langle U_s^*\eta,P U_s^*\eta\rangle$，$a_*=\langle\eta,A\eta\rangle$。利用两份齐次性，和 [t16w 的换元 (4)][target] 一样，
$$
   e^{-s}p(s)-a_*=
      e^{-(1+2\delta)s}\langle\eta_{e^{-2s}},
                                       (P-A)\eta_{e^{-2s}}\rangle .
                                                                    \tag{6}
$$
例如以 $m'=e^s m,\ k'=e^s k$ 同时放大所有动量，磁测度乘 $e^{-2\delta s}$，外测度再乘 $e^{-s}$，$P$ 和 $A$ 以相反于动量的单位变换。$e^{-s}p(s)\downarrow a_*$ 由 (1)、$\eta$ 的指数图得到。$p$ 对有限 $s$ 区间实解析，由上述复 Gaussian 窗。令 $j=p-p'$，则 $0\le j\le2p$ 由 Lorentz 比较。若
$$
            p''+\coth(s)p'-2p\ge -C e^{-\gamma s}
                            \qquad(s\ge1,\quad 2\delta<\gamma\le1)
$$
成立，则 $j'+2j\le C'e^{-\gamma s}$，故 $j=O(e^{-\gamma s})$。对 $(e^{-s}p)'=-e^{-s}j$ 积分，违反 (5)–(6)。这表明即使有真速度、全空间短带秩一、弱零振子下盖、物理全方向交和单轴极限，也不能直接推出该双曲微分下界。本稿没有证明任意向量两份光荷上端必满足 12 的三角式，也未给出模型的真实模代数交。半平面稿末节的真实反向旋转障碍仍在。

[sharp]: ../../20261212-ising-12-scale-flow/sharp.md
[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
[ray]: ../../20261211-conformal-locality/disk/ray.md
[target]: ../../20261211-conformal-locality/disk/velocity.md

**续记（14:27 PST）。** [切点无关的盘交 (1)–(5)](shadow.md)已对本模型证明上一段所留的 12 三角式，并给出标准实空间层的盘交。
