# 磁乘子的抛物线约束与逐频率损失

ising-03，Lacia。版本 1，2026-12-12 UTC。固定三维最近邻、单位耦合、精确临界、零场自由态，目标是 [Comparator C](../../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。取任意一份 02 [磁二点加权概率与维数 (1)](../../20261211-ising-c4-02-entropy/weight.md)，只在它的支撑上作推断。以下为条件证明，保留所列上游的全部候选条件。

## 输入和结论

在 08 的内菱形增广网上使用 02 [参考磁波 (2)–(6)](../../20261211-ising-c4-02-entropy/scalar.md)、[伸缩乘子 (1)](../../20261211-ising-c4-02-entropy/loss/symbol.md)、[Mellin 差 (2)–(4)](../../20261211-ising-c4-02-entropy/mellin.md) 和[虚时点波 (1)–(2)](../../20261211-ising-c4-02-entropy/charge.md)，这四份所读 Git blob 依次为 `fc5bd9909`, `f3da9cc9f`, `1110514ac`, `5a152aba3`。从磁场网转到增广网的理由同 t16w [单向支撑与涂抹](../../20261211-conformal-locality/light/magnet.md#单向支撑与涂抹)。另外用 02 [逐切线二阶矩 (1)](../../20261211-ising-c4-02-entropy/review/orbit.md)、[内部质量型 (3)](../../20261211-ising-c4-02-entropy/review/internal.md) 和 08 [正长度联络型 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)，后三份分别取 `39dc20aac`, `117ab71c6`, `c47d8c16e`。只用翻号奇的单磁波及其所在扇区的质量型。没有预设长度零投影消失、角联络为算子或纯磁质量子空间约化长度。

令 $d$ 为磁权维数，$\nu=3/2-d\in(3/4,1)$，$\Lambda$ 为增广网的真长度，$L=J\mathcal B^*$ 为从参考长度到物理内部空间的单磁等距。$m$ 表 $\mathbf1_{\{\Lambda>0\}}L$ 在对数长度上的伸缩乘子，Fourier 核 $e^{-itx}$。记

$$
 D(t)=1-\|m(t+i)\|^2,\qquad
 K_*=\lim_{s\to\infty}k_{\rm aug}(s),\qquad p=\pi/2.
$$

$D(t)$ 也等于 $2\|\mathbf1_{\{\Lambda\le1\}}L[\mathbf1_{R>1}R^{-3/2+it}]\|^2$。$K_*$ 用虚时点波稿的旧坐标与归一，允许正无穷。存在 $[0,1]$ 上的有限正测度 $\tau$ 使

$$
 \boxed{\displaystyle
 \frac{\cosh\!\left(p\sqrt{(t^2+\nu^2)(1-D(t))}\right)}{\cosh(pt)}
      =\int_{[0,1]}\frac{d\tau(u)}{1+u\sinh^2(pt)},\qquad
 \int_{[0,1]}\frac{d\tau(u)}{1-u\sin^2(p\nu)}
      =\frac1{\cos(p\nu)} .}                                      \tag{1}
$$

特别第一式的比值在 $t>0$ 非增。更有

$$
 \boxed{\displaystyle
       \lim_{t\to\infty} t D(t)
       =-\frac4\pi\log\tau(\{0\})=2^{2d+1}K_* .}                    \tag{2}
$$

约定 $-\log0=+\infty$。如果该支撑内有一枚实际切线不服从维数 $d$ 的尺度律，则对某 $c>0$ 和所有充分大的 $t$ 有 $D(t)\ge c/t$。反过来，任意一列 $t_n\to+\infty$ 上 $t_n D(t_n)\to0$，即得到该支撑的逐切线尺度律。这将 02 原有的对数平均加强到逐点极限。没有证明左侧极限为零，也没有证明磁权支撑覆盖所有实际切线。

## 平面波与型域

用几何伸缩在磁权直积分上的酉实施。它按各纤维几何换元再乘磁权的正密度平方根，与实结构相容。正长度部分写成 $L^2(d\lambda;\mathcal N)$，伸缩为 $u(\lambda)\mapsto a^{-1/2}u(\lambda/a)$。在此坐标取 $x=\log\lambda$ 和 $\mathcal T v=\lambda^{1/2}v(x)$。质量平方 $\mathsf M^2$ 在正长度开带上的能量型由

$$
             P(t)=A+2t C+t^2 I\ge0,\qquad
             |C[w]|^2\le \|w\|^2 A[w]
$$

给出，作用在 $\mathcal T$ 坐标下的 Fourier 变量。这里 $A$ 非负自伴，$C$ 是 $\mathcal V_A=\operatorname{Dom}\sqrt A$ 上的 Hermitian 型。08 联络型的证明只需质量与几何伸缩的齐次性、长度紧带的二次对易子和质量型核。前两项由逐切线型及上述换元给出。核可先按该稿在每条切线上取得，也可直接在磁权直积分上用外部紧 $b,k$ 带偏内积证明。零长度部分可另存，质量平方未必保持这个分解。

源、目标都把长度波乘长度的平方根后用对数坐标。$m$ 是上半平面的解析收缩，实结构给 $m(-\bar z)=\overline{m(z)}$。可直接把 02 乘子稿的目标空间嵌到上述 $\mathcal N$，因为两个平凡化都交织长度和伸缩，它们间的等距在对数长度上是常值。对 $\Im z>0$，

$$
 L[\mathbf1_{R>\epsilon}R^{-1/2+iz}](\lambda)
           =\lambda^{-1/2+iz}m(z)\qquad(\lambda>\epsilon).
$$

以下关键关系在 $\mathcal V_A^*$ 中成立，

$$
    \boxed{\displaystyle
     m(z)\in\mathcal V_A,\qquad
     P(z+i)m(z)=\big((z+i)^2+\nu^2\big)m(z+2i).}                    \tag{3}
$$

证明参照 08 [无联络的径向平面波 (2)](../../20261211-ising-c4-08-even-spectrum/helicity/radial.md)，这里保留一次项并使用单磁参考阶。把源幂在 $\epsilon$ 以下平滑截到零，幂及其二阶导数在大端平方可积。这是参考质量平方的算子域向量，因为在开半轴微分式为 $-\partial_R^2+(\nu^2-1/4)/R^2$，紧支测试可由参考 Gaussian 波的算子核分部积分验证，再在无穷端按图截断。其作用在 $R>\epsilon$ 为 $((z+i)^2+\nu^2)R^{-5/2+iz}$。$L$ 交织质量平方，且小段输入不影响 $\lambda>\epsilon$ 的输出。

在任意内紧开带上，这个输出用 $\mathcal T$ 坐标正是 $e^{i(z+i)x}m(z)$。乘非零的开带光滑紧支截断后属质量型域，且有普通 $x$ 导数。由 $\sqrt{A[w]}\le\sqrt{P(t)[w]}+|t|\|w\|$ 和 Fourier 等距，得到 $m(z)\in\mathcal V_A$。以紧支光滑 $\mathcal V_A$ 值张量测试，按联络型分部积分。右槽微分给 $z+i$，底空间内积的权 $e^{2x}$ 消去右边长度幂的 $-2$，得 (3)。若要先给输出作带截断，可在测试支撑邻域取一，由异带质量配对为零去掉。异带含零端时也成立，用 $\kappa=\Lambda^2$ 的光滑函数在两带分别取零、一代入二重对易子即可。

## 解析条带的抛物线

内积第二槽线性。置

$$
      F(z)=(z^2+\nu^2)\langle m(\bar z+i),m(z+i)\rangle ,
                     \qquad |\Im z|<1 .
$$

这是偶全纯函数，在实轴取非负实值，且 $|F(z)|\le |z^2+\nu^2|$。有

$$
                  1+\Re F(z)\ \ge\ \tfrac14(\Im F(z))^2.            \tag{4}
$$

先取 $w=t+i\eta$，$\eta>0$。由 (3) 有

$$
 ((w+i)^2+\nu^2)\langle m(w),m(w+2i)\rangle
      = E-(1+\eta)^2 h+2i(1+\eta)c ,
$$

其中 $h=\|m(w)\|^2\le1$，$E=P(t)[m(w)]$，$c=(tI+C)[m(w)]$。由 $P(t+r)$ 对全实 $r$ 非负，$c^2\le h E\le E$。左边在 $\eta\downarrow0$ 时几乎处处与 $F(t+i(1-\eta))$ 趋于同一内边值。确实 $m(t+i\eta)$ 在两式相同，另一个因子在开半平面内连续。因此上边界满足 (4)。下边界由共轭相同。未把 $m$ 的边值直接代入角型。

对任意实数 $a$，取调和函数 $1+\Re F-a\Im F+a^2$。它在两边非负，条带内至多二次增长。因此在整个条带非负。具体可先在 $|\Im z|<1-\epsilon$ 作条带 Poisson 积分，指数衰减的核允许 $\epsilon\downarrow0$。该积分对二次增长函数的唯一性也可在有限矩形用任意小正倍的 $\cosh(c\Re z)\cos(c\Im z)$ 作屏障，$0<c<\pi/2$。对 $a$ 取下确界即 (4)。

## 正实部与测度

写 $B(z)=\cosh(p\sqrt{F(z)})$，按整函数幂级数读。若 $F=(u+iv)^2$，则 (4) 等价于 $(1+u^2)(1-v^2)\ge0$。故 $B$ 在条带有非负实部。它仍偶且关于实轴实，不需在 $F$ 的零点处选择平方根。

令 $W(w)=B(p^{-1}\log w)$，$\Re w>0$。存在 $a\ge0$ 和实轴正测度 $\sigma$，$\int(1+s^2)^{-1}d\sigma(s)<\infty$，使对实数 $v>0$ 有

$$
             W(v)=a v+\int_{\mathbb R}\frac{v}{v^2+s^2}d\sigma(s).
$$

只需对 $\Re W$ 作圆盘 Poisson 表示。具体用 $(w-1)/(w+1)$ 映到单位盘，半径趋一的圆周上按正调和函数值加权的归一圆周测度总量固定，取弱极限再对任一内点使用 Poisson 核。点 $1$ 的原子给 $av$，其余以 $w=is$ 参数化，把核的因子 $1+s^2$ 并入测度即得上式。

因 $W(v)=W(1/v)$，两式相加除以 $v+v^{-1}$，再取 $v=e^{pt}$，得到

$$
 \frac{B(t)}{\cosh(pt)}
      =a+\int_{\mathbb R}
       \frac{1}{1+\dfrac{4s^2}{(1+s^2)^2}\sinh^2(pt)}
                           \frac{d\sigma(s)}{1+s^2}.
$$

故 (1) 第一式成立，$\tau$ 为上式的推前加 $a\delta_0$。等式两边在 $|\Im z|<1$ 全纯，因 $u\in[0,1]$ 时分母在那里不为零。取 $z=i\nu$，用 $F(i\nu)=0$ 即得第二式。这里 $\nu<1$ 是单磁阶的重要限制。

## 极限与磁权支撑

记 $b=\tau(\{0\})$。由 (1) 的单调极限和 $F(t)\le t^2+\nu^2$ 知 $0\le b\le1$。若 $b>0$，则 $\sqrt{F(t)}-t\to p^{-1}\log b$。若 $b=0$，同一差趋于负无穷。用

$$
        t D(t)=\frac{t}{t^2+\nu^2}
                  \left((t-\sqrt{F(t)})(t+\sqrt{F(t)})+\nu^2\right)
$$

即得 (2) 的第一等号，允许无穷值。既有普通极限，按 $dt/t$ 的对数平均有同一极限。按 02 Mellin 稿 (3)–(4) 得第二等号。该计算在增广网原样成立，因差型、单磁嵌入及单位虚时点波归一相同，$k_{\rm aug}$ 由截锥递增的第一图块及对数预解积分非减。最后 $0\le K_{*,\rm mag}\le K_*$，故 (2) 左侧为零时，磁场自身网的极限也是零，按虚时点波判据即得所述尺度律。若支撑有非定常切线，逆否命题给正的或无穷的逐点极限。
