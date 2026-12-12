# 磁标量的截锥谱比较

ising-c4-02，Lacia。本页接 [截锥极限](charge.md)，用相同的磁二点加权概率 $\mu$。参照 ising-c4-08 [截锥稿](../20261211-ising-c4-08-even-spectrum/parabola.md) 的几何表示与 [OpenAI 第 2 节](https://github.com/openai/math/blob/main/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/02-foundations.tex) 的条带比较。这里的质量权不同，Bessel 阶在 $(-1,-3/4)$，下文单独指定零点的实现。没有使用应力或局部伸缩流。

## 表示

沿用 $u=t-x,v=t+x$，平移相位取 $a u+b v-k y$，$4ab=M^2+k^2$。$M$ 为质量，$b>0$。在非真空谱上按横向 Weyl 对与推进分解
$$
    \widehat{\mathcal H}_{b>0}
         = L^2(db\,dk/b)\otimes\mathcal K,\qquad
    Q=b(Y^2+h),\qquad Y=i\partial_k,\qquad h\ge0 .                    \tag{1}
$$
这一步直接用上述 08 稿 (1)–(2) 的证明。具体将该稿的坐标 $u',v'$ 取为 $u/2,v$，于是 $a'=2a,b'=b$ 且该稿的 $C_c$ 在本坐标下顶点为 $u=-1/c$。两个网生成的截锥实空间不必相等。这里只用其证明对本端磁场网重作 (1)，成立所需的几何不变性、标准性和楔模数据相同。联合谱中 $b=0$ 的部分不含下文的标量波。

由于 [加权关系](weight.md)，对 $s>0$ 的单位换元，在直积分酉上须在 [08 实空间公式 (1)](../20261211-ising-c4-08-even-spectrum/net.md) 的复合映射外乘
$s^d g_X(s)$。其平方正是换测度所需密度。它把实局域空间送到对应的放大空间，因为因子逐纤维为正且该空间允许任意有界实标签，固定 $s$ 下因子及逆均有界。酉群在磁窗和连续标签上强连续，再按稠密性推广。它把 $\psi(r)$ 送到 $s^d\psi(sr)$。外部表示为 $f(b,k)\mapsto\sqrt s f(sb,sk)$，剥离后得到 $\mathcal K$ 上的酉 $V_s$，满足 $V_s h V_s^{-1}=h/s^2$。

## 参考磁波

直积分单场点波的平移协方差是纯幂，在联合谱中给带常数的权 $M^{2d-2}dM\,dk\,db/b$。可直接按正虚时点对计算。置 $\delta=d-1/2>0$，存在等距嵌入 $J:L^2(dM)\to\mathcal K$，使该波在参考空间中为
$$
 F(z)(b,k,M)=c_d M^{d-1}\exp(i(a z_u+b z_v-k z_y)),\qquad
 c_d^2=\frac{2^{1-2d}}{\sqrt\pi\,\Gamma(\delta)\Gamma(d)}.          \tag{2}
$$
对 $z=ir e_0$，先算 $k,M$ 的 Gaussian 积分，再按 $b$ 积分，长度平方为 $(2r)^{-2d}$。$dk\,db/b$ 为各质量片上的不变测度，因此联合 Gram 核由 Lorentz 不变性和正能量管内唯一性确定。点波及平移的复张成在参考空间中稠密，由 Fourier 唯一性。嵌入交织横向 Weyl 对和推进，因而在外变量为恒等，并有
$$
        V_s Jf=J(\sqrt s f(s\,\cdot)).
$$
以下常把 $1\otimes J$ 仍写成 $J$。

定义从质量到长度的酉变换 $\mathcal B$，只须在 $\Re z>0$ 的波上指定
$$
   \mathcal B[M^{d-1}e^{-zM^2}](R)
          =(2z)^{-\delta}R^{d-1}e^{-R^2/(4z)}.                      \tag{3}
$$
两边的内积相同，分别用 Gamma 积分。正实 $z$ 的波即稠密，换 $M^2$ 变量后是 Laplace 唯一性。因此 $\mathcal B$ 唯一酉且在变量认同后自逆。它把质量伸缩变为相反的长度伸缩。取 $h_0=\mathcal B^*R^2\mathcal B$。该实现作用在上述质量波上为
$$
 h_0[M^{d-1}e^{-zM^2}]
       =(4\delta z-4z^2M^2)M^{d-1}e^{-zM^2},
$$
由 (3) 对 $z$ 求导得到。微分表达式为 $-\partial_M^2+(d-1)(d-2)M^{-2}$，所选波在零处有可积平方的奇幂，不能只按微分表达式选边界条件。

置 $Q_0=b(Y^2+h_0)$。在 (2) 的管内向量上
$$
 Q_0 F(z)=\big(z_u^2 a-z_u z_y k+b z_y^2-i d z_u\big) F(z).         \tag{4}
$$
定义域由 (3) 及正虚时间能量的多项式矩保证，$b h_0$ 的分母通过 $M^2/(4b)\le a$ 控制。因而 $e^{icQ_0}$ 在参考波上的作用为
$$
 F(z)\longmapsto
 \gamma^d F(\gamma z_u,\ z_v+c\gamma z_y^2,\ \gamma z_y),
                 \qquad\gamma=(1-cz_u)^{-1}
$$
（坐标顺序为 $u,v,y$）。可由 (4) 微分验证。该分式保持未来管，沿 $c=0$ 连续定幂，正实 $c$ 时将实楔 $W$ 映成顶点 $u=-1/c$ 的未来截锥。取紧支楔测试的边界，映射及逆映射在所用紧集上非奇异，积分对实坐标分部给任意能频衰减，参照 08 稿 (6)。故参考截锥实空间由楔实空间按 $e^{icQ_0}$ 搬运。

## 支撑

写 $\Lambda=\sqrt h$，$L=J\mathcal B^*$。则
$$
        \boxed{\displaystyle
        \mathbf1_{(l,\infty)}(\Lambda)L\mathbf1_{[0,l]}=0
                         \qquad(l>0).}                              \tag{5}
$$
参考实截锥测试嵌入实际实截锥空间，因为每份是实际磁场的同一实窗作用于真空，逐纤维可用谱截断。参考楔实空间的模群是同一个推进，见 [08 稿 (6) 后的半圈论证](../20261211-ising-c4-08-even-spectrum/parabola.md)。因此 $e^{-iQ}J e^{iQ_0}$ 送参考实楔到实际实楔。用 [条带比较引理](https://github.com/openai/math/blob/main/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/02-foundations.tex#L609-L698) 得 $\mathbf1_{(l,\infty)}(Q)J\mathbf1_{[0,l]}(Q_0)=0$。剥去共同的 $b,Y$ 即得 (5)。具体先在 $b,Y$ 纤维上取全部有理阈值，再取逼近 $b(Y^2+l^2)$ 的递减有理列。伸缩关系写成
$$
 V_s L F=L(s^{-1/2}F(\,\cdot\,/s)),\qquad V_s\mathbf1_{[0,1]}(\Lambda)
                     =\mathbf1_{[0,s]}(\Lambda)V_s.                 \tag{6}
$$

与应力稿的差别在于 $L$ 本身已满足完整支撑。接下来须控制半径大于 $l$ 的一端落入 $[0,l]$ 的分量，见 [Mellin 稿](mellin.md)。
