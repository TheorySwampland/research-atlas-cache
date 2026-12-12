# 反相位、模共轭与两侧平方差

本端 ising-03，Lacia。2026-12-12 UTC。采用[临界热核 (1)–(9)](analytic.md)、[外部预解 (1)–(4)](external.md)及各自候选输入。固定一枚实际磁切线，在磁场原网或内菱形增广网内工作，所有算子取自同一张网。光向归一 $4ab=H+k^2$，$H=M^2$，$\kappa=\Lambda^2$。另用 08 [截锥实空间 (1)](../../20261211-ising-c4-08-even-spectrum/parabola.md#几何生成元)、02 [原网换元](../../20261211-ising-c4-02-entropy/scalar.md#表示)及[两份模共轭](../../20261211-ising-c4-02-entropy/ray/speed.md#用整锥模群平凡化正质量谱)的几何输入。后者对整锥只在标准部分使用。最后一节才转至伸缩不变直积分。

## 结论

在 $b>0$ 上令 $C_W$ 为楔模共轭抽去 $k\mapsto-k$ 后的内部反酉，$C_+$ 为整锥标准部分的内部模共轭。$E$ 投到该标准部分，$D$ 是其内部模生成元。记
$$
      \xi_t=e^{-i\kappa/(4t)} e^{-itH},\qquad
      A_s(b)=e^{i\log b\,D}E\xi_{s/(4b)}^*,\qquad b>0 .
$$
$A_s(z)$ 是临界热核稿的上半平面全纯收缩，$s>0$。有
$$
 \boxed{\quad
      A_s(-\bar z)=-i C_+ A_s(z) C_W,\qquad
      i C_W A_s(i)^*=A_s(i)^* C_+ .
       \quad}                                                       \tag{1}
$$
边值延伸到整个负实轴，除零点外均为余等距，即 $A_s(b)A_s(b)^*=1$ 于 $E\mathscr K$。设
$P_z(b)=(\Im z)/(\pi |b-z|^2)$。在任意固定上半平面点 $z$，对每个 $v\in E\mathscr K$ 有
$$
 \boxed{\begin{aligned}
    \int_\mathbb R P_z(b)\|A_s(b)^*v-A_s(z)^*v\|^2 db
         &=\|v\|^2-\|A_s(z)^*v\|^2\longrightarrow0,\\
    A_s(z)A_s(z)^*v&\longrightarrow v
                                  \qquad(s\to\infty).
 \end{aligned}}                                                     \tag{2}
$$
这两式不要求有限模期望。

若 $v$ 在[外部稿 (2)](external.md#两个截口的正定核)无穷端的测试域内，令
$$
    \delta_v(t)=\langle v,Dv\rangle-t\|Mv\|^2+
                             \frac{\|\Lambda e^{-itH}v\|^2}{4t}.
$$
有精确等式及上盖
$$
 \boxed{\begin{aligned}
  2\pi\delta_v(t)
      &=\int_\mathbb R
                 \frac{\|A_{4t}(b)^*v-\xi_t v\|^2}{(b-1)^2}\,db,\\
  \|A_{4t}(i)^*v-\xi_t v\|&\le 2\sqrt{\delta_v(t)} .
 \end{aligned}}                                                     \tag{3}
$$
例如对满足 02 [磁压力对角](../../20261211-ising-c4-02-entropy/ray/diagonal.md)条件的 $v=J f$，$f$ 为实的正质量内紧光滑测试，第一行左侧为 $2\pi(\mathfrak p_X[f^2]-k_t(v,v))$，而且随 $t\to\infty$ 趋零。对任一上列测试域向量，若 $C_+v$ 也在该域，则
$$
     \|i C_W\xi_t v-\xi_t C_+v\|
         \le 2\sqrt{\delta_v(t)}+2\sqrt{\delta_{C_+v}(t)} .
                                                                    \tag{4}
$$
不要求 $C_W$ 保持 $E$。不能由 $v$ 的共同图域自动推断 $C_+v$ 的共同图域。

## 负实轴边值

照外部稿用 $\mathscr S\psi(b,k)=b^{-1/2}\psi(b,k/b)$ 换外部坐标，$x=\log b$，$B_0=-i\partial_x$，$Y=i\partial_k$。记
$$
       W'_s=e^{iY^2/(sb)}\Xi_s,\qquad
             (\Xi_s\psi)(x,k)=\xi_{s/(4e^x)}\psi(x,k).
$$
在换元后的空间，截锥模生成元及模共轭依次为
$$
          (W'_s)^* B_0 W'_s,\qquad (W'_s)^* i C_W W'_s .
$$
确实截锥实空间是 $e^{isa}e^{iQ/s}$ 作用于楔实空间所得，故模共轭也按同一酉搬运。按[外部稿 (1) 的计算](external.md#外部预解序)，
$e^{-iQ/s}e^{-isa}\mathscr S=\mathscr G_s W'_s$，
$\mathscr G_s$ 是核 $e^{-i\pi/4}\sqrt{s/(4\pi)}e^{-iskp/2}$ 的横向酉。令 $J_W$ 在内部取 $C_W$，并将 $k$ 反向。则 $J_W\mathscr G_s=\mathscr G_s i C_W$，因反酉把 Fourier 核共轭，反向又恢复核，留下 $e^{i\pi/2}$。右边的 $C_W$ 在 $k$ 上只逐点作用。整锥的模共轭在换元后仍为 $C_+$，模生成元为 $B_0+D$。$C_+$ 与 $e^{itD}$ 对易。以上的整锥几何只用标准直和项，因该项被平移和 Lorentz 群约化，实空间上的模共轭与模群关系在该项内成立。

在整锥 Tomita 图的两个槽同时投 $E$ 即给标准部分的图。由截锥图包含于整锥图，对 $f\in\operatorname{Dom}e^{-\pi B_0}$ 取第一槽 $(W'_s)^*f$，可得
$$
    e^{-\pi B_0}\mathcal A_s f
           =-i C_+\mathcal A_s C_W e^{-\pi B_0}f,\qquad
    \mathcal A_s=e^{ixD}E(W'_s)^*=A_s(e^x)e^{-iY^2/(sb)} .
$$
这里用 $e^{-\pi(B_0+D)}=e^{-ixD}e^{-\pi B_0}e^{ixD}$，反酉将 $i$ 变为 $-i$。在输入取横向实偶单位波，使 $Y$ 谱支撑缩到零，并在输出投回该波。两侧有界乘子在固定输入及固定 $e^{-\pi B_0}f$ 上强趋去掉横向相位的乘子，按 $e^{-\pi B_0}$ 的闭性得到
$$
         e^{-\pi B_0} A_s(e^x) f
             =-i C_+ A_s(e^x) C_W e^{-\pi B_0}f
                                             \quad\text{于内部直积分}.
                                                                    \tag{5}
$$

取 $f(x)=e^{-x^2}v$。$A_s(e^w)e^{-w^2}v$ 在 $0<\Im w<\pi$ 全纯，有一致水平二次界。由 Fourier 变换，内高 $\theta$ 上的波为 $e^{-\theta B_0}$ 作用于底边值，确实 Cauchy–Riemann 方程在紧频率带上就是该常系数方程。由 (5) 在 $\theta\uparrow\pi$ 有强二次边值。故顶边值为 $-i C_+ A_s(e^x) C_W v$ 乘 $e^{-(x+i\pi)^2}$。比较 $A_s(z)$ 和 $-i C_+ A_s(-\bar z) C_W$，两者乘同一条带 Gaussian 后在底边一致，由上述 Fourier 高度公式得 (1) 首式，再取伴随得第二式。这里第二个函数的边值可逐向量取，因为两端的反酉本身有界。由正实轴的强连续性也得到负实轴的强连续性。

## 内部收缩在无穷截口的范数

沿用临界热核稿的负频投影 $P_-$，另写 $P_+=1-P_-$。在整线将 $A_s$ 读成边值乘子。它保持正频平方可积空间，因其为上半平面有界全纯函数。具体在上半平面取正频波的 Hardy 延拓，乘后仍有一致水平二次界，Fourier 高度公式排除负频并给出边值。因此
$$
        T_{\infty,s}=P_- A_s|_{H_-^2},\qquad
        T_{\infty,s}^* = A_s^*|_{H_-^2(E\mathscr K)} .
$$
第一式在支于正半轴的 $\Psi$ 所给的 $P_-\Psi$ 上与[临界热核稿 (5)](analytic.md#负频空间)相同，故由稠密性成立。第二式的定义域按目标空间读。

取 $\Phi\in L^2(\mathbb R,db;E\mathscr K)$ 支在正半轴。记
$h_s=P_-(A_s^*\Phi)$，则 $T_{\infty,s} h_s=P_-\Phi$。并且
$$
                   \|h_s\|^2\longrightarrow\|P_-\Phi\|^2 .
$$
实际上 $A_s^*\Phi$ 对应到 $dx$ 轴为 $\Xi_s\psi$，其中
$\psi(x)=e^{-ixD}e^{x/2}\Phi(e^x)$ 与 $s$ 无关。左侧等于 $\langle\psi,(1-P_s(0))\psi\rangle$，用外部稿 (1) 即得。于是
$$
     \|P_- A_s^*P_+\Phi\|^2
        =\|h_s-T_{\infty,s}^*P_-\Phi\|^2
        \le \|h_s\|^2-\|P_-\Phi\|^2\longrightarrow0 .
$$
这类 $P_+\Phi$ 在全部正频 $E$ 值空间稠密，见临界热核稿 (5) 后的唯一性。故取 $(b-\bar z)^{-1}v$ 为正频输入，也有同一极限。它乘 $A_s^*$ 后的正频分量是 $(b-\bar z)^{-1} A_s(z)^*v$，因减去该函数所得的商在下半平面全纯，分子在 $\bar z$ 消失，远端有一次逆幂衰减，故有一致水平二次界。于是负频分量的平方范数乘 $\Im z/\pi$ 正是 (2) 的积分。再由实边界上的余等距性及两频率正交，得到 (2) 的等式和极限。第二行由 $A_s(z)A_s(z)^*$ 为正收缩得到。

## 一阶边界导数

取
$$
       \varphi(z)=\langle v,A_{4t}(z)\xi_t v\rangle,\qquad
       q(z)=\|v\|^2-\Re\varphi(z)\ge0 .
$$
对 $b>0$，
$$
       \varphi(b)=\langle \xi_{t/b}e^{-i\log b\,D}v,\xi_t v\rangle .
$$
在 $b=1$ 处有 $\varphi(1)=\|v\|^2$ 且 $\varphi'(1)=i\delta_v(t)$。确实只变 $\xi_{t/b}$ 时，由外部稿 (2) 后的微分在第一槽给 $-ik_t(v,v)$。只变 $D$ 的因子时给 $i\langle v,Dv\rangle$。混合项至多为
$$
       \|(e^{-i\log b\,D}-1)v\|\,\|(\xi_t-\xi_{t/b})v\|
                                                = o(|b-1|).
$$
两个增量都是 $o(\sqrt{|b-1|})$，第一项由绝对一阶谱矩，第二项可把两次相位分别在固定向量 $v$ 与 $e^{-itH}v$ 上取增量，使用 $Mv,\Lambda e^{-itH}v$ 有限。

有界调和函数 $q$ 有 Poisson 公式。此处可直接搬到圆盘在内圆取均值，除至多两个端点外均有连续边值。对 $\Im\varphi$ 的 Poisson 积分取切向导数，得
$$
        \partial_y q(1+iy)=\partial_x\Im\varphi(1+iy)
                      \longrightarrow \delta_v(t)\qquad(y\downarrow0).
$$
为核实最后一步，在实轴上减去 $b=1$ 的一次 Taylor 式，余项局部为 $o(|b-1|)$，远端至多线性。Poisson 核对横坐标的导数模乘 $|b-1|$ 有一致一次积分，且固定邻域外的该积分趋零。常数项导数为零，一次项在导数积分中恰给斜率。故
$$
     \delta_v(t)=\lim_{y\downarrow0} q(1+iy)/y
         =\frac1\pi\int_\mathbb R\frac{q(b)}{(b-1)^2}\,db .
$$
第二步利用非负性和单调收敛。除零点外的实轴上
$2q(b)=\|A_{4t}(b)^*v-\xi_t v\|^2$。由 $(b-1)^2\le2(1+b^2)$ 得 $q(i)\le2\delta_v(t)$，且收缩性给 (3) 第二行左侧的平方至多 $2q(i)$。最后 (1) 与 (3) 给 (4)。

## 伸缩不变直积分上的两种相位

采用[二次相位 (1)](../chirp.md)的伸缩不变直积分、正质量偶扇区和候选输入。允许总量无穷。上一节之前的 (1)–(2) 逐纤维成立，(2) 的范数极限按支配收敛传到直积分。记
$$
     T_t=e^{i\pi/4}\mathcal U_{2t}^{-1}\xi_t,\qquad
     e^{i\tau D}=\mathcal U_{e^\tau} W(\tau)
                               \quad\text{在标准部分}.
$$
则对每个 $v\in E\mathscr K$，
$$
 \boxed{\qquad
         \|A_{4t}(i)^*v-\xi_t v\|\longrightarrow0,\qquad
         T_t^* C_W T_t v\longrightarrow- C_+v
                                  \qquad(t\to\infty).
         \qquad}                                                    \tag{6}
$$
对固定 $b>0$，用 $T_x\mathcal U_a=\mathcal U_{1/a}T_{x/a^2}$ 得
$$
      A_{4t}(b)^*v
           =\xi_{t/b}e^{-i\log b\,D}v
           = e^{-i\pi/4}\mathcal U_{2t} T_{bt} W(-\log b)v .
$$
由二次相位稿 (1)，它与 $\xi_t v$ 相差 $o(1)$。对正半轴用 $P_i(b)db$ 支配积分，并用 (2)，即得 (6) 第一式。再对 $v,C_+v$ 同时使用该式和 (1)，得到 $i\xi_t^* C_W\xi_t v\to C_+v$。楔模共轭与几何伸缩对易，因几何伸缩保持楔及其真实标准实空间。外部伸缩与 $k\mapsto-k$ 对易，故 $C_W$ 与 $\mathcal U_a$ 对易。由反酉共轭标量，$T_t^* C_W T_t=-i\xi_t^* C_W\xi_t$，即 (6) 第二式。

**范围。** 单切线的 (2) 是平均意义的结论，(4) 使用两个测试域条件。未对任意单切线的全部标准向量断言点态反相位极限。(6) 允许重数方向逃逸。

**版本。** 临界热核、二次相位、08 截锥实空间及 02 原网换元的 Git blob 依次为 f0522747e216、62894ff861ae、a57778a6c3fa、fc5bd99091ec。02 速度稿与压力对角稿使用外部稿中注明的 2026-12-12 08:08 UTC 版本。
